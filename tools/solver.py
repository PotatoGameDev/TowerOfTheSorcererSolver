"""Tower of the Sorcerer route solver (floors 1-40, goal: survive the floor-40 ambush).

usage: python -I solver.py [start_save.dat] [beam_width]

Model (built from real save data + things learned while playing):
- Floors are read from the save. Reachable area of a floor = flood fill from its stairs
  (floor <= highest visited: downstairs; floor < highest visited: also upstairs, i.e. Orb of Flying
  lands at the downstairs when flying up and at the upstairs when flying down - ASSUMPTION for the latter).
- Items and 0-damage monsters in reach are taken automatically. Choices: fight a monster, open a door,
  merchant deals, altar purchases, selling keys, scripted events.
- Fight cost: hero strikes first, damage = (ceil(mHP/(ATK-mDEF))-1)*(mATK-DEF); Cross doubles ATK vs zombies/vampire.
- Floor-40 ambush (touching red door 8,6): 3 Ghost Soldiers, 3 Soldiers, 3 Swordsmen, 3 Knights, MONSTERS STRIKE FIRST.
"""
import struct, sys, os, heapq, time
D = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D, 'tsw.py')).read().split("if __name__")[0])

ROOT = os.path.dirname(D)
START = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else os.path.join(ROOT, '1120-0257_save1_F31_HP1642_A80_D82_G585_Y6.dat')
BEAM = int(sys.argv[2]) if len(sys.argv) > 2 else 150
PER = int(sys.argv[3]) if len(sys.argv) > 3 else 4
F35_AFTER = os.path.join(ROOT, '1120-1144_save1_F2_HP692_A142_D90_G1242_Y6.dat')  # F35 with the thief tunnel dug

FLOORS = range(1, 41)
FREE = {0x06, 0x09}
GK = {0x49, 0x4b, 0x9d}
CROSS = {'Zombie', 'Zombie Knight', 'Vampire'}
OCTO = set(range(0x61, 0x6a))

def tier(f): return 1 if f <= 10 else 2 if f <= 20 else 3 if f <= 30 else 4

def item_effect(code, f):
    t = tier(f)
    return {0x1d: ('y', 1), 0x1e: ('r', 1), 0x1f: ('b', 1),
            0x20: ('hp', 50 * t), 0x21: ('hp', 200 * t), 0x22: ('a', t), 0x23: ('d', t),
            0x33: ('a', 10), 0x34: ('a', 20), 0x35: ('a', 40), 0x36: ('a', 50), 0x37: ('a', 100),
            0x38: ('d', 10), 0x39: ('d', 20), 0x3a: ('d', 40), 0x3b: ('d', 50), 0x3c: ('d', 100),
            0x29: ('mattock', 1)}.get(code)

def cost(name, a, d, first=False):
    mh, ma, md, g = M[name]
    if name in CROSS: a *= 2
    if a <= md: return None
    hits = -(-mh // (a - md))
    return (hits - (0 if first else 1)) * max(0, ma - d), g

AMBUSH = ['Ghost Soldier'] * 3 + ['Soldier'] * 3 + ['Swordsman'] * 3 + ['Knight'] * 3
def ambush(a, d):
    t = 0
    for n in AMBUSH:
        c = cost(n, a, d, True)
        if c is None: return 10 ** 6
        t += c[0]
    return t

def altar_price(u): return 20 + 10 * u * (u + 1)

class S:
    __slots__ = ('maps', 'hp', 'a', 'd', 'g', 'y', 'b', 'r', 'top', 'altar', 'flags', 'staff', 'mattock', 'log')
    def copy(s):
        n = S(); n.maps = list(s.maps); n.hp, n.a, n.d, n.g, n.y, n.b, n.r = s.hp, s.a, s.d, s.g, s.y, s.b, s.r
        n.top, n.altar, n.flags, n.staff, n.mattock, n.log = s.top, s.altar, s.flags, s.staff, s.mattock, s.log
        return n
    def key(s): return (tuple(s.maps[31:41]), hash(tuple(s.maps[1:31])), s.hp, s.a, s.d, s.g, s.y, s.b, s.r, s.top, s.altar, s.flags, s.staff, s.mattock)

def pos(p): return f'({p // 11 + 1},{p % 11 + 1})'
def nb(p):
    r, c = divmod(p, 11)
    if r > 0: yield p - 11
    if r < 10: yield p + 11
    if c > 0: yield p - 1
    if c < 10: yield p + 1

_rc = {}
def region(m, f, top):
    k = (m, f, top >= f, top > f)
    if k in _rc: return _rc[k]
    seeds = [p for p in range(121) if (m[p] == 0x0c and f <= top) or (m[p] == 0x0b and f < top)]
    seen = set(); st = []
    for s in seeds:
        for q in nb(s):
            if (m[q] in FREE or item_effect(m[q], f)) and q not in seen: seen.add(q); st.append(q)
    while st:
        p = st.pop()
        for q in nb(p):
            if q not in seen and (m[q] in FREE or item_effect(m[q], f)): seen.add(q); st.append(q)
    adj = set()
    for p in seen:
        for q in nb(p):
            if q not in seen: adj.add(q)
    _rc[k] = (frozenset(seen), frozenset(adj)); return _rc[k]

def setm(s, f, changes):
    m = bytearray(s.maps[f])
    for p, v in changes: m[p] = v
    s.maps[f] = bytes(m)

def add_log(s, txt): s.log = s.log + ((s.top, txt, s.hp, s.a, s.d, s.g, s.y, s.b, s.r),)

def closure(s, floors=None):
    """apply all free actions until nothing changes"""
    changed = True
    floors = set(floors) if floors is not None else set(f for f in FLOORS if f <= s.top)
    while changed:
        changed = False
        for f in sorted(floors):
            if f > s.top: continue
            m = s.maps[f]
            reg, adj = region(m, f, s.top)
            ch = []
            for p in reg:
                e = item_effect(m[p], f)
                if e:
                    k, v = e
                    if k == 'hp': s.hp += v
                    elif k == 'a': s.a += v
                    elif k == 'd': s.d += v
                    elif k == 'y': s.y += v
                    elif k == 'b': s.b += v
                    elif k == 'r': s.r += v
                    elif k == 'mattock': s.mattock += 1; add_log(s, f'F{f} pick up Magic Mattock')
                    ch.append((p, 6))
            fk = []
            for p in adj:
                x = m[p]
                if x in MON:
                    c = cost(MON[x], s.a, s.d)
                    if c is not None and c[0] == 0: s.g += c[1]; ch.append((p, 6)); fk.append(f'{MON[x]} {pos(p)}')
            if fk: add_log(s, f'F{f} free kills (0 HP): ' + ', '.join(fk))
            if ch:
                setm(s, f, ch); changed = True; continue
            m = s.maps[f]
            # gates open when no gate-keeper left on the floor
            if any(c in (4, 5) for c in m) and not any(c in GK for c in m) and f not in (15, 35):
                setm(s, f, [(p, 6) for p in range(121) if m[p] in (4, 5)]); changed = True
                if f == 2 and 'thief' not in s.flags:
                    s.flags = s.flags | {'thief'}
                    s.maps[35] = F35T; floors.add(35); add_log(s, 'F2 prison opens -> thief digs F35 tunnel')
                continue
            # scripted NPCs that just give stuff
            if f == 2 and 'f2gifts' not in s.flags and (6 * 11 + 10) in adj and (3 * 11 + 10) in adj:
                s.flags = s.flags | {'f2gifts'}; s.g += 1000; s.a += 4; s.d += 2
                add_log(s, 'F2 merchant +1000g, old man +4 ATK +2 DEF'); changed = True; continue
            # going up
            if f == s.top and any(m[p] == 0x0b for p in adj) and s.top < 40:
                s.top += 1; floors.add(s.top); changed = True
                if s.top == 32:
                    c = cost('Golden Knight', s.a, s.d)
                    s.hp -= c[0]; s.g += c[1]; add_log(s, f'F32 forced Golden Knight event (-{c[0]})')
                    if s.hp <= 0: s.hp = -1; return
                continue
            # F39 riddle: top-middle + middle-right doors open -> Warp Staff
            if f == 39 and 'staff' not in s.flags and m[1 * 11 + 3] == 6 and m[3 * 11 + 5] == 6 and (3 * 11 + 5) in reg:
                s.flags = s.flags | {'staff'}; s.staff += 3; add_log(s, 'F39 riddle solved -> Warp Staff (3 uses)'); changed = True

def actions(s):
    out = []
    for f in FLOORS:
        if f > s.top: continue
        m = s.maps[f]
        reg, adj = region(m, f, s.top)
        octo_done = False
        for p in adj:
            x = m[p]
            if x in MON:
                c = cost(MON[x], s.a, s.d)
                if c and 0 < c[0] < s.hp: out.append(('fight', f, p, c[0]))
            elif x in (1, 2, 3):
                if (x == 1 and s.y) or (x == 2 and s.b) or (x == 3 and s.r): out.append(('door', f, p, 0))
            elif x in OCTO and not octo_done:
                c = cost('Giant Octopus', s.a, s.d)
                if c and c[0] < s.hp: out.append(('octopus', f, p, c[0])); octo_done = True
            elif x == 7:
                out.append(('event', f, p, 0))
            elif x == 0x13:
                out.append(('merchant', f, p, 0))
            elif x in (0x0f, 0x10, 0x11) and f == 32:
                out.append(('altar', f, p, 0))
            elif x == 8 and f == 37 and s.mattock and 1 <= p // 11 <= 9:
                out.append(('mattock', f, p, 0))
    seen = set(); res = []
    for a in out:
        k = (a[0], a[1], a[2] if a[0] not in ('altar',) else 0)
        if k not in seen: seen.add(k); res.append(a)
    return res

def apply(s, act):
    """returns list of child states"""
    kind, f, p, _ = act
    m = s.maps[f]; kids = []
    if kind == 'fight':
        n = s.copy(); name = MON[m[p]]; c = cost(name, n.a, n.d)
        n.hp -= c[0]; n.g += c[1]; setm(n, f, [(p, 6)]); add_log(n, f'F{f} fight {name} {pos(p)} -{c[0]}')
        kids.append(n)
    elif kind == 'door':
        n = s.copy(); x = m[p]
        if x == 1: n.y -= 1
        elif x == 2: n.b -= 1
        else: n.r -= 1
        setm(n, f, [(p, 6)]); add_log(n, f'F{f} open {"YBR"[x - 1]} door {pos(p)}'); kids.append(n)
    elif kind == 'octopus':
        n = s.copy(); c = cost('Giant Octopus', n.a, n.d); n.hp -= c[0]; n.g += c[1]
        setm(n, f, [(q, 0x29 if m[q] == 0x65 else 6) for q in range(121) if m[q] in OCTO])
        add_log(n, f'F{f} fight Giant Octopus -{c[0]}'); kids.append(n)
    elif kind == 'mattock':
        n = s.copy(); n.mattock -= 1; n.flags = n.flags | {'mattockused'}
        setm(n, f, [(p, 6)]); add_log(n, f'F37 use mattock on wall {pos(p)}'); kids.append(n)
    elif kind == 'event':
        if f == 33 and p == 4 * 11 + 9:      # sword trap: 2 Ghost Soldiers + 2 Soldiers
            n = s.copy(); tot = 0
            for nm in ['Ghost Soldier', 'Ghost Soldier', 'Soldier', 'Soldier']:
                c = cost(nm, n.a, n.d)
                if c is None: return []
                tot += c[0]; n.g += c[1]
            n.hp -= tot
            setm(n, f, [(q, 6) for q in (4 * 11 + 9, 4 * 11 + 8, 4 * 11 + 10, 6 * 11 + 8, 6 * 11 + 10)] + [(9 * 11 + 8, 8)])
            add_log(n, f'F33 sword trap (2 Ghost + 2 Soldier) -{tot}'); kids.append(n)
        elif f == 38 and p == 5 * 11 + 1 and 'shield' not in s.flags:   # shield pocket
            if s.staff >= 1:
                n = s.copy(); n.staff -= 1; n.d += 40; n.flags = n.flags | {'shield'}
                setm(n, f, [(6 * 11 + 1, 6), (4 * 11 + 1, 8), (4 * 11 + 0, 8)])
                add_log(n, 'F38 trap -> shield +40 DEF, warp out (staff -1)'); kids.append(n)
            if s.b >= 3:
                n = s.copy(); n.b -= 3; n.d += 40; n.flags = n.flags | {'shield'}
                setm(n, f, [(6 * 11 + 1, 6), (5 * 11 + 1, 6), (5 * 11 + 3, 6), (5 * 11 + 4, 6), (4 * 11 + 4, 6), (4 * 11 + 1, 8), (4 * 11 + 0, 8)])
                add_log(n, 'F38 trap -> shield +40 DEF, exit through 3 blue doors'); kids.append(n)
        elif f == 15 and p == 7 * 11 + 5:       # octopus room entrance (event tile is just a cutscene)
            n = s.copy(); setm(n, f, [(p, 6)]); add_log(n, 'F15 step onto event tile (8,6)'); kids.append(n)
        elif f == 40 and p == 6 * 11 + 5:
            pass  # handled as goal via red door
    elif kind == 'merchant':
        fl = s.flags
        if f == 31 and 'm31' not in fl and s.g >= 1000:
            n = s.copy(); n.g -= 1000; n.y += 4; n.b += 1; n.flags = fl | {'m31'}; add_log(n, 'F31 merchant: 4 keys + blue key (-1000g)'); kids.append(n)
        if f == 38 and 'm38' not in fl and s.g >= 200:
            n = s.copy(); n.g -= 200; n.y += 3; n.flags = fl | {'m38'}; add_log(n, 'F38 merchant: 3 keys (-200g)'); kids.append(n)
        if f == 39 and 'm39' not in fl and s.g >= 2000:
            n = s.copy(); n.g -= 2000; n.b += 3; n.flags = fl | {'m39'}; add_log(n, 'F39 merchant: 3 blue keys (-2000g)'); kids.append(n)
        if f == 12 and p == 0 and 'm12' not in fl and not os.environ.get('TSW_M12_USED') and s.g >= 800:
            n = s.copy(); n.g -= 800; n.r += 1; n.flags = fl | {'m12'}; add_log(n, 'F12 merchant: red key (-800g)'); kids.append(n)
        if f == 28 and s.y > 0:
            n = s.copy(); n.y -= 1; n.g += 100; add_log(n, 'F28 sell a yellow key (+100g)'); kids.append(n)
    elif kind == 'altar':
        pr = altar_price(s.altar)
        if s.g >= pr:
            for txt, dh, da, dd in ((f'life +{100 * (s.altar + 1)}', 100 * (s.altar + 1), 0, 0), ('ATK +8', 0, 8, 0), ('DEF +16', 0, 0, 16)):
                n = s.copy(); n.g -= pr; n.altar += 1; n.hp += dh; n.a += da; n.d += dd
                add_log(n, f'F32 altar {txt} (-{pr}g)'); kids.append(n)
    res = []
    for n in kids:
        i0 = len(n.log) - 1
        closure(n, [f] if kind not in ('merchant', 'altar') else [])
        if i0 >= 0:   # show stats after the automatic pickups that this action unlocked
            e = n.log[i0]; n.log = n.log[:i0] + ((e[0], e[1], n.hp, n.a, n.d, n.g, n.y, n.b, n.r),) + n.log[i0 + 1:]
        if n.hp > 0: res.append(n)
    # F40 crew farm with staff (2 uses): warp in from (9,6), kill Golden Knight + 12 guards, warp out
    return res

def special(s):
    kids = []
    if s.top >= 40 and 'farm' not in s.flags and s.staff >= 2:
        reg, adj = region(s.maps[40], 40, s.top)
        if 8 * 11 + 5 in reg:
            n = s.copy(); tot = 0
            for nm in ['Golden Knight'] + AMBUSH:
                c = cost(nm, n.a, n.d)
                if c is None: tot = None; break
                tot += c[0]; n.g += c[1]
            if tot is not None and tot < n.hp:
                n.hp -= tot; n.staff -= 2; n.flags = n.flags | {'farm'}
                add_log(n, f'F40 warp in, kill Golden Knight + crew -{tot}, warp out (staff -2)'); kids.append(n)
    return kids

def goal(s):
    if s.top < 40: return None
    reg, adj = region(s.maps[40], 40, s.top)
    if 7 * 11 + 5 in adj:
        return s.hp - ambush(s.a, s.d)
    return None

def soft(name, a, d, first=False):
    mh, ma, md, g = M[name]
    if name in CROSS: a *= 2
    if a <= md: return 2500 if not first else 6000
    hits = -(-mh // (a - md))
    return (hits - (0 if first else 1)) * max(0, ma - d)

THREAT = []   # monsters on floors 31-40 in the start save (reference set for valuing ATK/DEF)
_tc = {}
def threat(a, d):
    k = (a, d)
    if k not in _tc:
        _tc[k] = sum(soft(n, a, d) for n in THREAT) + sum(soft(n, a, d, True) for n in AMBUSH) * 1.5
    return _tc[k]

W = dict(g=0.85, y=90, b=450, r=300, staff=350, mattock=600, top=250, thief=500, shield=0, threat=0.35)
for kv in os.environ.get('TSWW', '').split(','):
    if '=' in kv: k, v = kv.split('='); W[k] = float(v)
def mcost(names, a, d, first=False):
    t = 0
    for n in names:
        c = cost(n, a, d, first)
        t += 8000 if c is None else c[0]
    return t

def remaining(s):
    """HP still needed for the big mandatory fights, evaluated at projected stats (sword/shield assumed later)."""
    t = 0
    nosword = s.maps[33][9 * 11 + 9] == 0x35
    noshield = 'shield' not in s.flags
    a2 = s.a + 40 * nosword; d2 = s.d + 40 * noshield
    if nosword: t += mcost(['Ghost Soldier', 'Ghost Soldier', 'Soldier', 'Soldier'], s.a, s.d)
    if 'thief' not in s.flags: t += mcost(['Gate-Keeper B', 'Gate-Keeper B'], a2, s.d)
    if not s.mattock and 'mattockused' not in s.flags and any(c in OCTO for c in s.maps[15]): t += mcost(['Giant Octopus'], a2, s.d)
    t += min(ambush(a2, d2), 30000)
    # cost of the obstacles between here and the floor-40 boss door
    path = 0
    for f in range(s.top, 41):
        items, up = floor_pot(s.maps[f], f, max(s.top, f), s.a, s.d)
        path += up
        if path > 1e9: break
    t += min(path, 20000)
    return t

ITEMV = dict(hp=1.0, a=170, d=110, y=100, b=500, r=300, mattock=1500)
_pc = {}
def floor_pot(m, f, top, a, d):
    """(list of (item value, obstacle cost to reach)), cheapest cost to reach an upstairs"""
    k = (m, f, top, a, d)
    if k in _pc: return _pc[k]
    reg, adj = region(m, f, top)
    dist = {}; pq = []
    for p in reg: dist[p] = 0; pq.append((0, p))
    heapq.heapify(pq); up = 1e18
    while pq:
        c0, p = heapq.heappop(pq)
        if dist.get(p, 1e18) < c0: continue
        for q in nb(p):
            x = m[q]
            if x == 0x0b: up = min(up, c0); continue
            if f == 40 and q == 7 * 11 + 5: up = min(up, c0); continue
            if x in FREE: w = 0
            elif x == 1: w = ITEMV['y']
            elif x == 2: w = ITEMV['b']
            elif x == 3: w = ITEMV['r']
            elif x in MON:
                cc = cost(MON[x], a, d); w = None if cc is None else cc[0] - 0.8 * cc[1]
            elif item_effect(x, f): w = 0
            elif f == 33 and x == 7 and q == 4 * 11 + 9:
                w = mcost(['Ghost Soldier', 'Ghost Soldier', 'Soldier', 'Soldier'], a, d)
            elif f == 15 and x == 7: w = 0
            elif x in OCTO:
                cc = cost('Giant Octopus', a, d); w = None if cc is None else cc[0]
            else: w = None
            if w is None: continue
            nc = c0 + max(w, 0)
            if nc < dist.get(q, 1e18):
                dist[q] = nc; heapq.heappush(pq, (nc, q))
    items = []
    for q, c0 in dist.items():
        if q in reg: continue
        e = item_effect(m[q], f)
        if e and m[q] not in (0x35, 0x3a, 0x29):   # sword/shield/mattock already projected in remaining()
            kk, v = e; iv = ITEMV[kk] * v
            items.append((iv, c0))
    _pc[k] = (items, up); return _pc[k]

def potential(s):
    tot = 0; base = 0
    for f in range(1, 41):
        if f <= s.top:
            items, up = floor_pot(s.maps[f], f, s.top, s.a, s.d)
            if f == s.top: base = up
        else:
            if base >= 5000: break
            items, up = floor_pot(s.maps[f], f, f, s.a, s.d)
        b0 = base if f > s.top else 0
        tot += sum(iv - c0 - b0 for iv, c0 in items if iv > c0 + b0) * (W.get('disc', 0.85) ** max(0, f - s.top))
        if f > s.top: base += up
    return tot

def value_m(s):
    return (s.hp - remaining(s) + W.get('pot', 0.5) * potential(s) - W['threat'] * threat(s.a, s.d) + W['g'] * s.g + W['y'] * s.y + W['b'] * s.b + W['r'] * s.r
            + W['staff'] * s.staff + W['mattock'] * s.mattock + W['top'] * s.top)

def value(s):
    return (s.hp - W['threat'] * threat(s.a, s.d) + W['g'] * s.g + W['y'] * s.y + W['b'] * s.b + W['r'] * s.r
            + W['staff'] * s.staff + W['mattock'] * s.mattock + W['top'] * s.top + (W['thief'] if 'thief' in s.flags else 0)
            + W.get('sword', 0) * (s.a >= 120) + W.get('shieldb', 0) * ('shield' in s.flags))

def load_start(path):
    b = open(path, 'rb').read()
    v = struct.unpack('<171i', b[6273:6273 + 684])
    s = S(); s.maps = [b[2 + f * 123:2 + f * 123 + 121] for f in range(51)]
    s.hp, s.a, s.d, s.g = v[0], v[1], v[2], v[3]; s.top = v[5]; s.y, s.r, s.b = v[8], v[9], v[10]; s.altar = v[11]
    s.flags = frozenset(); s.staff = 0; s.mattock = 0; s.log = ()
    if not any(c in (4, 5) for c in s.maps[2]) and not any(c in GK for c in s.maps[2]):
        s.flags = frozenset({'thief', 'f2gifts'})      # floor-2 prison already opened in this save
    if s.maps[15][5 * 11 + 5] not in OCTO and not any(c in OCTO for c in s.maps[15]):
        s.flags = s.flags | {'octodone'}
    THREAT.clear()
    for f in range(31, 41):
        THREAT.extend(MON[c] for c in s.maps[f] if c in MON)
    # merchants already used before the floor-31 save: F6, F7, F15. F12 red key still for sale.
    return s

F35T = open(F35_AFTER, 'rb').read()[2 + 35 * 123:2 + 35 * 123 + 121]

def main():
    s = load_start(START)
    print(f'start: HP {s.hp} ATK {s.a} DEF {s.d} gold {s.g} Y{s.y} B{s.b} R{s.r} top floor {s.top} altar uses {s.altar}')
    closure(s)
    beam = [s]; best = None; seen = {s.key()}; expanded = set(); t0 = time.time(); step = 0
    vf = value_m if os.environ.get('TSWM') else value
    while True:
        step += 1; kids = []; newx = 0
        for st in beam:
            g = goal(st)
            if g is not None and (best is None or g > best[0]): best = (g, st)
            k0 = st.key()
            if k0 in expanded: continue
            expanded.add(k0); newx += 1
            for act in actions(st):
                for n in apply(st, act):
                    k = n.key()
                    if k not in seen: seen.add(k); kids.append(n)
            for n in special(st):
                k = n.key()
                if k not in seen: seen.add(k); kids.append(n)
        if newx == 0: break
        pool = beam + kids
        pool.sort(key=vf, reverse=True)
        per = {}; beam = []
        for n in pool:                      # diversity: at most PER states per bucket
            bk = (n.top, n.flags, n.a, n.d, n.staff, n.mattock, n.y, n.b, n.r, n.g // 300, n.hp // 300)
            if per.get(bk, 0) < PER:
                per[bk] = per.get(bk, 0) + 1; beam.append(n)
                if len(beam) >= BEAM: break
        if step % 10 == 0:
            b0 = beam[0]
            print(f'step {step}: {len(kids)} new, {time.time() - t0:.0f}s top: F{b0.top} HP {b0.hp} A{b0.a} D{b0.d} G{b0.g} Y{b0.y} B{b0.b} R{b0.r} staff{b0.staff} flags{sorted(b0.flags)}',
                  '' if not best else f'| best margin {best[0]}', flush=True)
    if not best:
        print('No state reached the floor-40 door. Top state:')
        b0 = beam[0]
        print(f'  HP {b0.hp} A{b0.a} D{b0.d} G{b0.g} Y{b0.y} B{b0.b} R{b0.r} top {b0.top} flags {sorted(b0.flags)} mattock {b0.mattock} staff {b0.staff}')
        print('  actions:', [(k, f, pos(p), c) for k, f, p, c in actions(b0)])
        for top, txt, hp, a, d, gold, y, b, r in b0.log:
            print(f'  {txt:60s} HP {hp:5d} A{a} D{d} G{gold} Y{y} B{b} R{r}')
        return
    g, st = best
    print(f'\nBEST: margin {g} (HP {st.hp} vs ambush {ambush(st.a, st.d)}) ATK {st.a} DEF {st.d}')
    for top, txt, hp, a, d, gold, y, b, r in st.log:
        print(f'  {txt:60s} HP {hp:5d} A{a} D{d} G{gold} Y{y} B{b} R{r}')

if __name__ == '__main__':
    main()
