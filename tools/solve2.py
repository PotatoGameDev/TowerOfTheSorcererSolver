import os
"""Whole-game route search (F31 -> F49) on the exact model (model.py).

Moves ("macros") are generated automatically:
  * chain: cheapest sequence of doors/monsters/event tiles leading to an item (or to the upstairs of the top floor)
  * specials: merchants, altars, F2 gifts, F37 mattock, F38 shield trap, F39 riddle, F40 boss, warps, Magic Key
Search: beam over macro sequences, valued by resources.
usage: python -I solve2.py START.dat [beam] [maxdepth]     env W="y=200,..." weights, OUT=file for the best route
"""
import os, sys, heapq, time, pickle
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import model, sim
from sim import Dead, pos, MON, M

W = dict(threat=0.3, hp=1.0, a=60, d=40, y=180, b=450, r=900, g=0.4, staff=500, mattock=1200, mk=900, top=700, wing=500,
         cross=2500, elixir=1500, AMB=1.0, access=2000, prep=400, tollA=400, tollB=200, tollS=0.15, ball=1500, smattock=3000, lucky=1500, immune=2500, wingdown=800, clear41=300, shopg=0, gate48=600)
for kv in os.environ.get('W', '').split(','):
    if '=' in kv: k, v = kv.split('='); W[k] = float(v)
DOORW = {1: W['y'] * 0.9, 2: W['b'] * 0.9, 3: W['r'] * 0.9}
SKIP_FLOORS = {0, 44}
PREP = set(os.environ.get('PREP', 'life45,mattock47').split(','))
GOAL = int(os.environ.get('GOAL', '49'))

def item_value(x, f):
    rp, bp = sim.potv(f); t = sim.tier(f)
    return {0x1d: W['y'], 0x1e: W['r'], 0x1f: W['b'], 0x20: rp, 0x21: bp, 0x22: W['a'] * t, 0x23: W['d'] * t,
            0x29: W['mattock'], 0x30: W['mk'], 0x2c: W['wing'], 0x2a: W['ball'], 0x3c: W['d'] * 100 + W['immune'],
            **{k: W['a'] * v for k, v in sim.SWORD.items()}, **{k: W['d'] * v for k, v in sim.SHIELD.items()}}.get(x)

EVENTS = {(33, 4 * 11 + 9), (15, 7 * 11 + 5), (10, model.EVENT10), (20, model.EVENT20), (30, model.EVENT30)}
HIDDEN = {(19, 2 * 11 + 5): 'cross', (16, 10 * 11 + 10): 'elixir'}   # F12 (1,11) key merchant: the shop works without it

def boss_value(g, f):
    '''value of triggering an early boss event: its loot + the way up - the forced fights (None if it kills)'''
    if f == 10: names, loot = ['Skeleton A'] + ['Skeleton B'] * 2 + ['Skeleton C'] * 6, model.LOOT10
    elif f == 20: names, loot = ['Vampire'], model.LOOT20
    else:
        m = g.maps[30]; names, loot = [MON[m[4 * 11 + c]] for c in (2, 3, 4, 6, 7, 8) if m[4 * 11 + c] in MON], {}
    cost = gold = 0
    for nm in names:
        c = g.fcost(nm)
        if c is None: return None
        cost += c[0]; gold += c[1]
    if cost >= g.hp: return None
    return sum(item_value(x, f) or 0 for x in loot.values()) + W['top'] + W['g'] * gold - cost   # F38 shield trap only via specials (needs an exit)

def arrival(g, f):
    m = g.maps[f]; code = 0x0c if f > g.f else 0x0b
    sp = [p for p in range(121) if m[p] == code]
    if not sp: return None
    old = g.f; g.f = f
    cand = [q for q in g.nb(sp[0]) if g.passable(q)]
    g.f = old
    return cand[0] if cand else None

SHOPAT = {(f, p): nm for nm, (f, p, once) in model.SHOPS.items()}
# ALTARSEQ="7:atk,atk,life" = the altar choices to use from use number 8 on (e.g. to imitate a real run); later uses are free
_aq = os.environ.get('ALTARSEQ', '')
ALTAR0, ALTARSEQ = (int(_aq.split(':')[0]), _aq.split(':')[1].split(',')) if _aq else (0, [])
def altar_kinds(g):
    i = g.altar - ALTAR0
    return (ALTARSEQ[i],) if 0 <= i < len(ALTARSEQ) else ('life', 'atk', 'def')

def deals(g, f, q):
    """merchant / altar at (f, q) -> list of (value, command)"""
    x = g.maps[f][q]; out = []
    nm = SHOPAT.get((f, q))
    if nm and x == 0x13 and not (model.SHOPS[nm][2] and nm in g.flags):
        G = W['g']
        v = {'life45': (1000, 2000 * W['hp']), 'm39': (2000, 3 * W['b']), 'mattock47': (4000, W['smattock']),
             'keys12': (1000, W['y']), 'red12': (800, W['r']), 'm31': (1000, 4 * W['y'] + W['b']), 'm38': (200, 3 * W['y']),
             'sell28': (-100, -W['y']), 'm6': (50, W['b']), 'm7': (50, 5 * W['y']), 'm15': (200, W['b'])}.get(nm)
        if v and g.g >= v[0] and not (nm == 'sell28' and g.y <= 0): out.append((v[1] - G * v[0], f'shop {nm}'))
        elif v and nm in PREP: out.append((W['prep'], None))   # open the way now, buy later
    if x in sim.ALTAR and f in (4, 12, 32, 46):
        pr = 20 + 10 * g.altar * (g.altar + 1)
        if g.g >= pr:
            ka = 2 if f <= 10 else 4 if f <= 20 else 8 if f <= 40 else 10
            for k, v in (('life', 100 * (g.altar + 1) * W['hp']), ('atk', ka * W['a']), ('def', 2 * ka * W['d'])):
                if k in altar_kinds(g): out.append((v - W['g'] * pr + 150, f'altar {k}'))
    return out

def chains(g, f, K=int(os.environ.get('K', '8'))):
    """cheapest obstacle chains on floor f to valuable targets -> list of (score, [commands])"""
    old = g.f
    start = g.p if f == g.f else arrival(g, f)
    if start is None: return []
    g.f = f; m = g.m()
    dist = {start: 0.0}; prev = {}; pq = [(0.0, start)]; term = {}
    while pq:
        c, p = heapq.heappop(pq)
        if c > dist.get(p, 1e18) or p in term: continue
        for q in g.nb(p):
            x = m[q]
            if x == 0x0a and (f, q) in HIDDEN:
                if c < dist.get(q, 1e18):
                    dist[q] = c; prev[q] = p; term[q] = [(W[HIDDEN[(f, q)]], f'hidden {q // 11 + 1},{q % 11 + 1}')]
                continue
            if x in (0x13, 0x0f, 0x10, 0x11):
                d = deals(g, f, q)
                if d and c < dist.get(q, 1e18): dist[q] = c; prev[q] = p; term[q] = d
                continue
            if g.passable(q): w = g.stepcost(q, g.hp)
            elif x in (1, 2, 3):
                if x == 2 and f != 39 and 'staff' not in g.flags and 'm31' in g.flags and g.b <= 1 and os.environ.get('KEEPB', '1') == '1': continue  # keep 1 Bkey for the F39 riddle
                w = DOORW[x] + g.stepcost(q, g.hp)
            elif x in MON:
                cc = g.fcost(MON[x])
                if cc is None or cc[0] >= g.hp: continue
                w = cc[0] - 0.3 * cc[1] * W['g'] / 0.4 + g.stepcost(q, g.hp)
            elif x == 7 and (f, q) in EVENTS: w = 0
            elif x in model.OCTO:
                cc = g.fcost('Giant Octopus')
                if cc is None: continue
                w = cc[0]
            elif x in (0x0b,) and f == g.top: w = 0
            else: continue
            w = max(w, 0.0)
            if c + w < dist.get(q, 1e18): dist[q] = c + w; prev[q] = p; heapq.heappush(pq, (c + w, q))
    out = []
    for q, c in dist.items():
        x = m[q]
        if q in term:
            path = []; p = q
            while p != start: path.append(p); p = prev[p]
            path.reverse()
            base = [] if f == old else [f'fly {f}']
            for p in path[:-1]:
                y = m[p]
                if y in (1, 2, 3): base.append(f'open {p // 11 + 1},{p % 11 + 1}')
                elif y in MON: base.append(f'kill {p // 11 + 1},{p % 11 + 1}')
                elif y == 7: base.append(f'event {p // 11 + 1},{p % 11 + 1}')
            for v, cmd in term[q]:
                if cmd is None:
                    if len(base) > (0 if f == old else 1): out.append((v - c, base))
                else: out.append((v - c, base + [cmd]))
            continue
        if x == 0x0b and f == g.top: v = W['top'] * (2 if f == 43 else 1)
        elif x == 7 and f in (10, 20, 30) and q in (model.EVENT10, model.EVENT20, model.EVENT30):
            v = boss_value(g, f)
            if v is None: continue
        elif x in MON and q != start:
            if x == sim.SERG and f == 48 and q == model.EVENT48: v = W['gate48']   # the F48 gate keeper
            elif f == 41 and 'wingdown' not in g.flags and q in (model.LEFT41, model.MIRROR41): v = W['wingdown']
            else:
                v = 0.5 * W['g'] * M[MON[x]][3] * g.gmul
                nm = MON[x]   # removing a toll source is worth the future hits it would cause
                if nm == 'Magician A': v += W['tollA']
                elif nm == 'Magician B': v += W['tollB']
                elif x == sim.SERG: v += W['tollS'] * min(g.hp, 4000)
        else:
            v = item_value(x, f)
            if v is None: continue
        # rebuild path
        path = []; p = q
        while p != start: path.append(p); p = prev[p]
        path.reverse()
        cmds = [] if f == old else [f'fly {f}']
        for p in path[:-1] if x != 0x0b else path[:-1]:
            y = m[p]
            if y in (1, 2, 3): cmds.append(f'open {p // 11 + 1},{p % 11 + 1}')
            elif y in MON: cmds.append(f'kill {p // 11 + 1},{p % 11 + 1}')
            elif y == 7: cmds.append(f'event {p // 11 + 1},{p % 11 + 1}')
            elif y in model.OCTO:
                if 'octo' not in cmds: cmds.append('octo')
        cmds.append('up' if x == 0x0b else f'kill {q // 11 + 1},{q % 11 + 1}' if x in MON
                    else f'event {q // 11 + 1},{q % 11 + 1}' if x == 7 else f'go {q // 11 + 1},{q % 11 + 1}')
        out.append((v - c, cmds))
    g.f = old
    out.sort(key=lambda t: -t[0])
    return out[:K]

def specials(g):
    L = []
    vis = lambda f: f <= g.top and f not in SKIP_FLOORS
    if 'prison' in g.flags and 'gifts2' not in g.flags: L.append('fly 2;talk2')
    if 'prison' not in g.flags: L.append('fly 2;open 1,3;kill 2,6;kill 2,8')
    for nm, (f, p, once) in model.SHOPS.items():
        if not vis(f) or (once and nm in g.flags): continue
        if nm == 'sell28' and g.y <= 0: continue
        if nm == 'mattock47' and g.g < 4000: continue
        L.append(f'fly {f};shop {nm}')
    pr = 20 + 10 * g.altar * (g.altar + 1)
    if g.g >= pr:
        for f in (4, 12, 32, 46):
            if vis(f):
                for k in altar_kinds(g): L.append(f'fly {f};altar {k}')
    if g.mattock > 0 and vis(37): L.append('fly 37;mattock 10,4')
    for gf, gates, guards in model.GATELIST:   # gate guards: loot behind the gate is invisible to chains
        if vis(gf) and gf != 44 and any(g.maps[gf][q] in MON for q in guards):
            L.append(';'.join([f'fly {gf}'] + [f'kill {q // 11 + 1},{q % 11 + 1}' for q in guards if g.maps[gf][q] in MON]))
    if vis(15) and any(x in model.OCTO for x in g.maps[15]):
        L.append('fly 15;event 8,6;octo;go 5,6' if g.maps[15][7 * 11 + 5] == 7 else 'fly 15;octo;go 5,6')
    if vis(38) and 'shield38' not in g.flags and g.maps[38][5 * 11 + 1] == 7:
        if g.staff > 0: L.append('fly 38;event 6,2;go 7,2;go 6,1;warp')
        if g.b >= 3: L.append('fly 38;event 6,2;go 7,2;open 6,4;open 6,5;open 5,5')
    if vis(39) and 'staff' not in g.flags:
        L.append('fly 39;open 8,2;open 2,4;open 4,6')
        m = g.maps[39]; pre = []
        if m[9 * 11 + 3] == 1: pre.append('open 10,4')
        if m[9 * 11 + 1] in MON: pre.append('kill 10,2')
        if pre: L.append(';'.join(['fly 39'] + pre + ['open 8,2', 'open 2,4', 'open 4,6']))
    if vis(40) and 'boss40' not in g.flags:
        if g.r > 0: L.append('fly 40;boss40')
        if g.staff > 0: L.append('fly 40;go 9,6;warp;boss40')
    if vis(41) and g.staff > 0: L.append('fly 40;fly 41;go 2,6;warp')
    if g.f == 43 and g.staff > 0: L.append('go 1,8;warp')
    if vis(41) and 'mirror41' not in g.flags and g.maps[41][model.LEFT41] not in MON:
        L.append('fly 41;mirror41;kill 2,10')                                   # F41 mirror event -> wing at (5,6)
    if 0x2d in g.maps[41] and g.gmul == 1: L.append('fly 40;fly 41;go 5,6')   # Wing to fly down behind the Sergeants
    # ---- endgame ----
    m49 = g.maps[49]
    if vis(49) and m49[model.EVENT49] == 7 and m49[8 * 11 + 5] == 6:            # F49 Zeno (dice-5 seal)
        base = ['fly 49'] + [f'kill {q // 11 + 1},{q % 11 + 1}' for q in model.DK49 if m49[q] in MON]
        base += ['event 6,6', 'kill 4,6', 'kill 3,5', 'kill 3,7', 'kill 2,6']
        L.append(';'.join(base + ['kill 3,6']))
        L.append(';'.join(base + ['kill 2,5', 'kill 2,7', 'kill 4,5', 'kill 4,7', 'kill 3,6']))
    if vis(35) and g.slayer and any(x in model.DRAGON for x in g.maps[35]):
        L.append('fly 34;fly 35;dragon' if vis(34) else 'fly 35;dragon')
    if vis(13) and g.snow:
        L.append('fly 13;snow;open 10,6;go 5,6' if g.y > 0 or g.maps[13][9 * 11 + 5] != 1 else 'fly 13;snow')
    m25 = g.maps[25]
    if vis(25) and m25[model.GMM25] == 0x91 and S_gmm_ok(g):
        L.append(';'.join(['fly 25'] + (['open 10,6'] if m25[9 * 11 + 5] == 3 else [])
                          + (['event 9,6'] if m25[8 * 11 + 5] == 7 else []) + ['kill 6,6']))
    m26 = g.maps[26]
    if 'gmm' in g.flags and 'princess' not in g.flags and vis(26):
        doors = [f'open {r},6' for r in (10, 9, 8, 7) if m26[(r - 1) * 11 + 5] == 3]
        L.append(';'.join(['fly 26'] + doors + ['princess']))
    if 'princess' in g.flags and 'ending' not in g.flags:
        L.append(';'.join(['fly 24'] + (['open 8,6'] if g.maps[24][7 * 11 + 5] == 3 else []) + ['ending']))
    m48 = g.maps[48]
    if vis(48) and m48[model.EVENT48] == 7:                                     # F48 gate keeper event
        pre = (['open 4,2'] if m48[3 * 11 + 1] == 2 else []) + (['kill 3,2'] if m48[2 * 11 + 1] in MON else [])
        L.append(';'.join(['fly 48'] + pre + ['event 1,1', 'kill 1,1']))
    if g.wingdown > 0 and g.gmul == 1: L.append('lucky')
    if g.elixir > 0: L.append('elixir')
    if g.wingup > 0 and vis(43): L.append('fly 43;wingup')
    if g.f == 44 and g.ball > 0 and g.maps[44][8 * 11 + 4] in MON: L.append('ball 9,6')
    if g.smattock > 0 and 8 in g.maps[37]: L.append('fly 37;smattock')
    if g.magickey > 0:
        for f in (41, 45, 47, 48):
            if vis(f) and 1 in g.maps[f]: L.append(f'fly {f};magickey')
    return L

SWEEP = [float(x) for x in os.environ.get('SWEEP', '0.6,1.2').split(',') if x]
def reach(g):
    """squares reachable from g.p on the current floor without doors/fights"""
    seen = {g.p}; st = [g.p]
    while st:
        p = st.pop()
        for q in g.nb(p):
            if q not in seen and g.passable(q): seen.add(q); st.append(q)
    return seen

def sweeps(g):
    """per floor: kill every reachable monster whose damage <= ratio * gold, cheapest first, as ONE macro (gold farming)."""
    out = []
    for f in range(1, min(g.top, 43) + 1):
        if f in SKIP_FLOORS: continue
        for ratio in SWEEP:
            n = g.clone(); n.out = []
            cmds = [] if f == g.f else [f'fly {f}']
            try: n.run(cmds)
            except Dead: break
            kills = 0
            while True:
                R = reach(n); m = n.m(); best = None
                for p in R:
                    for q in n.nb(p):
                        x = m[q]
                        if x not in MON or q in R: continue
                        cc = n.fcost(MON[x])
                        if cc is None or cc[1] <= 0 or cc[0] > ratio * cc[1] or cc[0] >= n.hp - 1: continue
                        if best is None or cc[0] / cc[1] < best[0]: best = (cc[0] / cc[1], q)
                if best is None: break
                q = best[1]; c = f'kill {q // 11 + 1},{q % 11 + 1}'
                t = n.clone()
                try: t.run([c])
                except Dead: break
                n = t; cmds.append(c); kills += 1
                if kills > 40: break
            if kills >= 2: out.append(cmds)
    return out

def closure(g):
    """free stuff: on floors <= 40 everything reachable from the stairs without paying (0-cost monsters included)."""
    changed = True
    old = g.f
    while changed:
        changed = False
        for f in range(1, min(g.top, 40) + 1):
            g.f = f; m = g.m()
            seen = set(); st = []
            # the top floor's upstairs is no entry point (you can only arrive there from above)
            ent = (0x0b, 0x0c) if f < g.top else (0x0c,)
            for s0 in [p for p in range(121) if m[p] in ent]:
                for q in g.nb(s0):
                    if q not in seen: seen.add(q); st.append(q)
            while st:
                p = st.pop(); x = m[p]
                if g.passable(p):
                    if x not in sim.FREE:
                        g.pick(p); changed = True
                elif x in MON:
                    cc = g.fcost(MON[x])
                    if cc is None or cc[0] > 0: continue
                    lf = getattr(g, 'latefree', None)   # a 'latefree 0/1' route command overrides env LATEFREE
                    if (os.environ.get('LATEFREE', '1') == '1' if lf is None else lf) and g.gmul == 1 and g.maps[0][5 * 11 + 5] == 0x32: continue   # wait for Lucky Gold
                    g.g += cc[1]; m[p] = 6; changed = True
                    g.out.append(f'F{f:<2d} FREE (0 damage, anytime): kill {MON[x]} {sim.pos(p)} +{cc[1]}g'.ljust(56) + g.st())
                else: continue
                for q in g.nb(p):
                    if q not in seen: seen.add(q); st.append(q)
    g.f = old
    g.after()

THREAT = []
_tc = {}
def threat(a, d):
    k = (a, d)
    if k not in _tc:
        t = 0
        for mh, ma, md in THREAT:
            if a <= md: t += 4000
            else: t += min(4000, (-(-mh // (a - md)) - 1) * max(0, ma - d))
        _tc[k] = t
    return _tc[k]

def remgold(g, lo=42):
    return sum(M[MON[x]][3] for f in range(lo, 50) for x in g.maps[f] if x in MON and MON[x] != 'Gate-Keeper A')

def gmmcost(g):
    """HP cost of the F25 Great Magic Master (4500/560/310) at the current stats; 10**7 if he cannot be hurt."""
    mh, ma, md, _ = M['Great Magic Master']
    return 10 ** 7 if g.a <= md else (-(-mh // (g.a - md)) - 1) * max(0, ma - g.d)

def S_gmm_ok(g):
    return gmmcost(g) < g.hp

def f41left(g):
    return sum(1 for x in g.maps[41] if x in MON and x != sim.SERG)

def ambush(g):
    """HP the F40 boss ambush would cost now (all 13 strike first); 1e5 if one cannot be hurt"""
    t = 0
    for nm in model.AMBUSH:
        c = g.fcost(nm, True)
        if c is None: return 1e5
        t += c[0]
    return t

def val(g):
    if 'boss40' not in g.flags and 'AMB' in W:
        short = max(0, ambush(g) + 200 - g.hp)
        acc = 1.0 if (g.r > 0 or g.staff > 0) else 0.5 if (g.b > 0 and 'staff' not in g.flags) else 0.0
        return val0(g) - W['AMB'] * short + W['access'] * acc
    return val0(g)

def val0(g):
    pot = W['g'] * remgold(g) * (g.gmul - 1) if g.gmul > 1 else W['g'] * remgold(g) - W['clear41'] * f41left(g)
    return (pot - W['shopg'] * ('mattock47' not in g.flags) * 0 +-W['threat'] * threat(g.a, g.d) + g.hp * W['hp'] + W['a'] * g.a + W['d'] * g.d + W['y'] * g.y + W['b'] * g.b + W['r'] * g.r + W['g'] * g.g
            + W['staff'] * g.staff + W['mattock'] * g.mattock + W['mk'] * g.magickey + W['top'] * g.top
            + W['wing'] * g.wingup + W['ball'] * g.ball + W['smattock'] * g.smattock + W['lucky'] * (g.gmul - 1)
            + W['immune'] * (g.immune > 0) + W['wingdown'] * g.wingdown + W['cross'] * g.cross + W['elixir'] * g.elixir)

def key(g):
    return (hash(b''.join(bytes(x) for x in g.maps[1:50])), g.hp, g.a, g.d, g.g, g.y, g.b, g.r, g.staff, g.f, g.p, g.top, g.mattock, g.magickey)

def skey(g):
    """structural key: what has been taken/opened + items + flags (resources compared by dominance)"""
    return (hash(b''.join(bytes(x) for x in g.maps[1:50])), g.f, g.top, frozenset(g.flags), g.gmul, g.immune, g.cross)

def rvec(g):
    return (g.hp, g.a, g.d, g.g, g.y, g.b, g.r, g.staff, g.mattock, g.magickey, g.ball, g.smattock, g.wingup, g.wingdown, -g.altar,
            g.cross, g.elixir)

def dominated(v, others):
    return any(all(x >= y for x, y in zip(o, v)) for o in others)

def expand(g):
    moves = []
    for f in range(1, g.top + 1):
        if f in SKIP_FLOORS and f != g.f: continue
        for sc, cmds in chains(g, f):
            moves.append(cmds)
    for sp in specials(g): moves.append(sp.split(';'))
    moves.extend(sweeps(g))
    kids = []
    for cmds in moves:
        n = g.clone()
        try:
            n.run(cmds)
            closure(n)
        except Dead:
            continue
        n.hist = g.hist + (' ; '.join(cmds),)
        n.logs = g.logs + tuple(n.out); n.out = []
        kids.append(n)
    return kids

def main():
    start = model.G(sys.argv[1]); start.hist = (); start.logs = ()
    start.staff = int(os.environ.get('STAFF', '0'))
    for fl in os.environ.get('FLAGS', '').split(','):
        if fl: start.flags.add(fl)
    BEAM = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    DEPTH = int(sys.argv[3]) if len(sys.argv) > 3 else 400
    closure(start)
    lo, hi = (int(x) for x in os.environ.get('THREATF', '31-48').split('-'))   # floors whose monsters drive ATK/DEF value
    for f in range(lo, hi + 1):
        for x in start.maps[f]:
            if x in MON and MON[x] not in ('Dark Knight', 'Gate-Keeper A', 'Dragon', 'The Magic Sergeant, Zeno', 'Great Magic Master'):
                THREAT.append(M[MON[x]][:3])
    beam = [start]; seen = {key(start)}; best = {}; t0 = time.time(); front = {}; fin = []
    for depth in range(DEPTH):
        pool = []
        for g in beam:
            for n in expand(g):
                k = key(n)
                if k in seen: continue
                seen.add(k)
                sk, v = skey(n), rvec(n); fr = front.setdefault(sk, [])
                if dominated(v, fr): continue
                fr[:] = [o for o in fr if not all(x >= y for x, y in zip(v, o))] + [v]
                pool.append(n)
                if n.top >= GOAL and (n.r > 0 or n.maps[49][10 * 11 + 2] == 6): fin.append(n)
        if not pool: break
        pool.sort(key=val, reverse=True)
        per = {}; beam = []
        for n in pool:
            bk = (n.top, n.a // (10 if n.top > 20 else 3), n.d // 10, n.y // 3, n.b, n.r, n.staff, n.hp // 1000, n.gmul, n.immune, n.ball, n.smattock, n.wingup, n.g // 1000)
            if per.get(bk, 0) < 3:
                per[bk] = per.get(bk, 0) + 1; beam.append(n)
                if len(beam) >= BEAM: break
        for n in beam:
            if n.top not in best or val(n) > val(best[n.top]): best[n.top] = n
        b0 = beam[0]
        print(f'd{depth} {time.time() - t0:.0f}s pool {len(pool)} best: F{b0.top} {b0.st()} staff{b0.staff} mk{b0.magickey} flags {sorted(b0.flags)}', flush=True)
    if fin:
        print(f'=== {len(fin)} states reach F{GOAL} with a red key; Pareto front (HP, ATK, DEF, gold, Y, B):')
        pf = []
        for n in sorted(fin, key=lambda n: -val(n)):
            v = (n.hp, n.a, n.d, n.g, n.y, n.b)
            if any(all(x >= y for x, y in zip(o.v, v)) for o in pf): continue
            n.v = v; pf.append(n)
        for n in pf[:25]: print(f'  {n.st()} staff{n.staff} lucky{n.gmul > 1} immune{n.immune} val {val(n):.0f}')
        n = pf[0]
        with open(os.environ.get('OUT', os.path.join(os.path.dirname(D), 'solve2_best.txt')).replace('.txt', '_goal.txt'), 'w') as fh:
            fh.write(f'goal F{GOAL}: {n.st()}\n' + '\n'.join(n.hist) + '\n\n--- log ---\n' + '\n'.join(n.logs))
    for t in sorted(best):
        n = best[t]; print(f'top {t}: {n.st()} staff{n.staff} val {val(n):.0f}')
    tb = max(best); n = best[tb]
    out = os.environ.get('OUT', os.path.join(os.path.dirname(D), 'solve2_best.txt'))
    with open(out, 'w') as fh:
        fh.write(f'best top {tb}: {n.st()} staff{n.staff}\n')
        for h in n.hist: fh.write(h + '\n')
        fh.write('\n--- log ---\n' + '\n'.join(n.logs))
    pickle.dump({t: (best[t].hist,) for t in best}, open(out + '.pkl', 'wb'))
    print('route written to', out)

if __name__ == '__main__': main()
