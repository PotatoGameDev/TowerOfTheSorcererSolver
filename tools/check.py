"""Backup checker: test the game model against every pair of real saves.

usage: python -I check.py [-v] [file_glob]
For every backup B (by time) find its most likely parent A (an earlier save B can descend from: the fewest tiles that
'reappear'). From the tiles that changed between A and B, predict what B's stats should be and report the residuals:
  keys   Y/B/R : A + picked keys - opened doors                       (exact, except merchants)
  gold         : A + monster gold - altar prices                      (exact, except merchants / gifts)
  ATK/DEF      : A + crystals/swords/shields                          (rest must be altar gains: 8/16 F32, 10/20 F46 ...)
  HP           : A + potions - fights, fights bounded between the cost at A's and at B's stats; magic tolls,
                 halving, altar life and merchants come on top
Unexplained tile changes (walls opening, things appearing) are listed as EVENTS.
A residual that no known merchant/altar/event explains points at a model error.
"""
import os, sys, glob, struct
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import sim
from sim import MON, M

ROOT = os.path.dirname(D)
KEYS = {0x1d: 'y', 0x1e: 'r', 0x1f: 'b'}
DOORS = {1: 'y', 2: 'b', 3: 'r'}
CROSS_X2 = ('Zombie', 'Zombie Knight', 'Vampire')
STAIRS = {0x0b, 0x0c}

def load(p):
    b = open(p, 'rb').read()
    maps = [bytes(b[2 + f * 123:2 + f * 123 + 121]) for f in range(51)]
    v = struct.unpack('<171i', b[6273:6273 + 684])
    return dict(path=p, name=os.path.basename(p), t=os.path.getmtime(p), maps=maps,
                hp=v[0], a=v[1], d=v[2], g=v[3], f=v[4], top=v[5], y=v[8], r=v[9], b=v[10], altar=v[11])

def has_cross(s):
    return all(0x27 not in m for m in s['maps']) and s['top'] >= 19

def lucky(s):
    return s['maps'][0][5 * 11 + 5] != 0x32

def fcost(name, a, d, cross):
    mh, ma, md, g = M[name]
    if cross and name in CROSS_X2: a *= 2
    if a <= md: return None
    return (-(-mh // (a - md)) - 1) * max(0, ma - d)

def consumed(x):
    """tile kinds that disappear when used"""
    return x in KEYS or x in DOORS or x in MON or x in (0x20, 0x21, 0x22, 0x23) or x in sim.SWORD or x in sim.SHIELD or x in sim.SPECIAL

def reverse_count(A, B):
    """tiles that are 'back' in B although consumed in A -> B cannot descend from A"""
    n = 0
    for f in range(51):
        ma, mb = A['maps'][f], B['maps'][f]
        if ma == mb: continue
        for p in range(121):
            if ma[p] != mb[p] and consumed(mb[p]) and ma[p] in sim.FREE: n += 1
    return n

def ndiff(A, B):
    return sum(1 for f in range(51) for p in range(121) if A['maps'][f][p] != B['maps'][f][p])

def compare(A, B):
    pred = dict(y=A['y'], b=A['b'], r=A['r'], g=A['g'], a=A['a'], d=A['d'])
    hp_items = 0; fights_hi = 0; fights_lo = 0; nfights = 0; events = []; picks = []; cant = []
    cross = has_cross(A); gm = 2 if lucky(A) else 1
    for f in range(51):
        ma, mb = A['maps'][f], B['maps'][f]
        if ma == mb: continue
        if f == 40 and ma[6 * 11 + 5] == 7 and mb[6 * 11 + 5] != 7:     # F40 boss ambush (exact model)
            import model
            amb = 0; a_, d_ = A['a'], A['d']
            for nm in model.AMBUSH:
                mh, mA, md, gg = M[nm]
                amb += (-(-mh // (a_ - md))) * max(0, mA - d_); pred['g'] += gg * gm
            fights_lo += amb; fights_hi += amb; nfights += 13; events.append(f'F40 ambush -{amb}')
            ma = bytearray(ma)
            for p in range(121):
                if ma[p] in MON and p // 11 in (1, 3) or p in (6 * 11 + 5, 7 * 11 + 5, 5): ma[p] = mb[p]
                elif ma[p] in MON and p // 11 in (1, 3): ma[p] = mb[p]
            for p in range(121):
                if p // 11 in (1, 3) and mb[p] in (0x1d, 0x20, 0x21, 0x22, 0x23) and A['maps'][40][p] in MON: ma[p] = mb[p]
            ma = bytes(ma)
        if f == 42 and ma[7 * 11 + 5] == 0x85 and mb[7 * 11 + 5] in sim.FREE:  # Zeno kills the Golden Knight
            ma = bytearray(ma); ma[7 * 11 + 5] = mb[7 * 11 + 5]; ma = bytes(ma); events.append('F42 Zeno kills GK')
        moved = {x for x in set(mb) if x in MON and mb.count(x) > 0 and ma.count(x) == mb.count(x)}
        rp, bp = sim.potv(f); t = sim.tier(f)
        for p in range(121):
            x, z = ma[p], mb[p]
            if x == z: continue
            P = f'F{f}{sim.pos(p)}'
            if z in sim.FREE or z == 0x0a:
                if x in KEYS: pred[KEYS[x]] += 1
                elif x in DOORS: pred[DOORS[x]] -= 1
                elif x == 0x20: hp_items += rp
                elif x == 0x21: hp_items += bp
                elif x == 0x22: pred['a'] += t
                elif x == 0x23: pred['d'] += t
                elif x in sim.SWORD: pred['a'] += sim.SWORD[x]; picks.append(f'sword{x:02x}+{sim.SWORD[x]}@{P}')
                elif x in sim.SHIELD: pred['d'] += sim.SHIELD[x]; picks.append(f'shield{x:02x}+{sim.SHIELD[x]}@{P}')
                elif x in sim.SPECIAL: picks.append(f'{sim.SPECIAL[x]}@{P}')
                elif x in MON and x in moved: events.append(f'{MON[x]} moved from {P}')
                elif x in MON:
                    nm = MON[x]; nfights += 1
                    pred['g'] += M[nm][3] * gm
                    hi = fcost(nm, A['a'], A['d'], cross); lo = fcost(nm, max(A['a'], B['a']), max(A['d'], B['d']), cross or has_cross(B))
                    if lo is None: cant.append(f'{nm}@{P}'); continue
                    fights_lo += lo; fights_hi += hi if hi is not None else lo
                elif x == 7: events.append(f'event-tile@{P}')
                else: events.append(f'{x:02x}->{z:02x}@{P}')
            elif x in DOORS and z == 8:              # door opened, then a trap walled it (F43)
                pred[DOORS[x]] -= 1; events.append(f'door opened then walled @{P}')
            else:
                events.append(f'{x:02x}->{z:02x}@{P}')
    # altar: price of each use is 20 + 10*u*(u+1) for u = uses before
    paid = sum(20 + 10 * u * (u + 1) for u in range(A['altar'], B['altar']))
    pred['g'] -= paid
    res = {k: B[k] - pred[k] for k in pred}
    hp_hi = A['hp'] + hp_items - fights_lo           # best case (before tolls/halving/altar life/merchants)
    hp_lo = A['hp'] + hp_items - fights_hi
    return dict(res=res, hp_hi=hp_hi, hp_lo=hp_lo, events=events, picks=picks, cant=cant, nfights=nfights,
                alt=B['altar'] - A['altar'], paid=paid)

# known deals / scripted gifts: name: (y, b, r, gold, atk, def, hp, max count)
DEALS = {'F2 gifts': (0, 0, 0, 1000, 4, 2, 0, 1), 'F6 Bkey': (0, 1, 0, -50, 0, 0, 0, 1), 'F7 5 keys': (5, 0, 0, -50, 0, 0, 0, 1),
         'F15 Bkey': (0, 1, 0, -200, 0, 0, 0, 1), 'F12 Rkey': (0, 0, 1, -800, 0, 0, 0, 1), 'F12 Ykey': (1, 0, 0, -1000, 0, 0, 0, 3),
         'F28 sell': (-1, 0, 0, 100, 0, 0, 0, 10), 'F31 4Y+B': (4, 1, 0, -1000, 0, 0, 0, 1), 'F38 3Y': (3, 0, 0, -200, 0, 0, 0, 1),
         'F39 3B': (0, 3, 0, -2000, 0, 0, 0, 1), 'F45 life': (0, 0, 0, -1000, 0, 0, 2000, 3), 'F47 mattock': (0, 0, 0, -4000, 0, 0, 0, 1),
         'Golden Knight F32': (0, 0, 0, 100, 0, 0, 0, 1), 'Giant Octopus': (0, 0, 0, 100, 0, 0, 0, 1),
         'F14 hidden red key': (0, 0, 1, 0, 0, 0, 0, 1)}
ALTAR_GAIN = ((2, 4), (4, 8), (8, 16), (10, 20))   # (atk, def) per use at F4 / F12 / F32 / F46 (F4, F12 assumed)

def explain_deals(A, B, c):
    """find deals + altar choices that explain keys/gold/ATK/DEF exactly; return (text, extra_hp_allowed) or None"""
    r = c['res']; k = c['alt']; names = list(DEALS)
    best = None
    def rec(i, acc, used):
        nonlocal best
        if best is not None and len(best[0]) <= len(used): return
        if i == len(names):
            y, b, rr, g, a, d, hp = acc
            if (y, b, rr, g) != (r['y'], r['b'], r['r'], r['g']): return
            ga, gd = r['a'] - a, r['d'] - d
            for sa, sd in ALTAR_GAIN:
                for ia in range(k + 1):
                    for idf in range(k + 1 - ia):
                        if ga == ia * sa and gd == idf * sd:
                            nl = k - ia - idf
                            life = sum(100 * (u + 1) for u in range(B['altar'] - nl, B['altar']))
                            alt = f'altar {ia}xATK {idf}xDEF {nl}xLIFE(+{life})' if k else ''
                            cand = (used + ([alt] if alt else []), hp + life)
                            if best is None or len(cand[0]) < len(best[0]): best = cand
                            return
            return
        nm = names[i]; dv = DEALS[nm]
        fl = int(nm.split()[0][1:]) if nm[0] == 'F' and nm.split()[0][1:].isdigit() else 0
        for n in range((dv[7] if fl <= B['top'] else 0) + 1):
            acc2 = tuple(x + n * v for x, v in zip(acc, dv[:7]))
            if abs(acc2[2]) > 2 or acc2[1] > r['b'] + 4: break
            rec(i + 1, acc2, used + ([f'{nm}' + (f' x{n}' if n > 1 else '')] if n else []))
    rec(0, (0,) * 7, [])
    return best

def explain(A, B, c):
    """list of human-readable flags that known merchants/altars cannot explain"""
    r = c['res']; flags = []
    k = c['alt']
    ex = explain_deals(A, B, c)
    if ex is not None:
        c['why'] = ex[0]; extra = ex[1]
        if B['hp'] > c['hp_hi'] + extra:
            elix = any('->19@F16' in e for e in c['events'])
            flags.append(f'HP {B["hp"]} above best case {c["hp_hi"] + extra} by {B["hp"] - c["hp_hi"] - extra}' + (' (Magic Elixir?)' if elix else ''))
        if c['cant']: flags.append('killed monsters the model says cannot be hurt: ' + ', '.join(c['cant']))
        return flags
    c['why'] = ['UNEXPLAINED']
    # altar gains: each use gives one of life / atk / def
    ga = r['a']; gd = r['d']
    if ga < 0 or gd < 0: flags.append(f'ATK/DEF lower than predicted (a{ga:+d} d{gd:+d})')
    if k == 0 and (ga or gd): flags.append(f'ATK/DEF change without altar (a{ga:+d} d{gd:+d})')
    if k > 0:
        ok = any(ga == ia * s_a and gd == idf * s_d for s_a, s_d in ((1, 2), (2, 4), (4, 8), (8, 16), (10, 20), (3, 6), (5, 10), (6, 12))
                 for ia in range(k + 1) for idf in range(k + 1 - ia)) or (ga == 0 and gd == 0)
        if not ok: flags.append(f'ATK/DEF gain a{ga:+d} d{gd:+d} not a combination of {k} altar uses')
    keys = (r['y'], r['b'], r['r'])
    if any(keys) or r['g']:
        flags.append(f'keys y{r["y"]:+d} b{r["b"]:+d} r{r["r"]:+d} gold{r["g"]:+d} -> merchant/gift/model?')
    if B['hp'] > c['hp_hi']:
        flags.append(f'HP {B["hp"]} above best case {c["hp_hi"]} by {B["hp"] - c["hp_hi"]} (altar life / merchant / elixir / model?)')
    if c['cant']: flags.append('killed monsters the model says cannot be hurt: ' + ', '.join(c['cant']))
    return flags

def main():
    v = '-v' in sys.argv
    pat = [a for a in sys.argv[1:] if a != '-v']
    files = sorted(glob.glob(os.path.join(ROOT, pat[0] if pat else '*.dat')), key=os.path.getmtime)
    S = [load(p) for p in files]
    stats = dict(pairs=0, clean=0)
    for i, B in enumerate(S):
        cands = []
        for A in S[:i]:
            if A['hp'] <= 0: continue                      # a dead save is never a parent
            if A['maps'] == B['maps'] and (A['hp'], A['g']) == (B['hp'], B['g']): cands.append((0, 0, -A['t'], A)); continue
            rc = reverse_count(A, B)
            if rc <= 2: cands.append((rc, ndiff(A, B), -A['t'], A))
        if not cands:
            print(f'{B["name"]}: no parent found'); continue
        cands.sort(key=lambda t: t[:3])
        if cands[0][1] == 0: continue
        # among the closest candidates take the one the model explains best (reloads make several saves look alike)
        top = [t for t in cands if t[0] == cands[0][0] and t[1] <= cands[0][1] + 3][:8]
        scored = []
        for rc, nd, _, A in top:
            c = compare(A, B); fl = explain(A, B, c)
            scored.append((len(fl), max(0, B['hp'] - c['hp_hi']), nd, rc, A, c, fl))
        nfl, _, nd, rc, A, c, fl = min(scored, key=lambda t: t[:3])
        if B['hp'] <= 0: fl = ['(dead save)']
        stats['pairs'] += 1; stats['clean'] += not fl
        mark = 'OK ' if not fl else '!! '
        print(f'{mark}{B["name"][:22]} <- {A["name"][:22]}  diffs {nd} rev {rc} fights {c["nfights"]} altar+{c["alt"]} '
              f'HP {B["hp"]} (pred {c["hp_lo"]}..{c["hp_hi"]})')
        if c.get('why'): print('      = ' + ', '.join(c['why']))
        if fl or v:
            for x in fl: print('      ' + x)
            if c['picks']: print('      picked: ' + ', '.join(c['picks']))
            if c['events']: print('      events: ' + ', '.join(c['events'][:12]) + (' ...' if len(c['events']) > 12 else ''))
    print(f"\n{stats['pairs']} save pairs, {stats['clean']} fully explained by the model")

if __name__ == '__main__': main()
