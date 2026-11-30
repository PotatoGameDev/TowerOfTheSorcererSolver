"""Replay the old F31-40 route (solver_best_route.txt) in the exact region model, with edits,
then do the F40 boss, and hand the result to the F41-48 macro search.

usage: python -I variant.py [edits...]
edits:  nosell          skip every 'F28 sell a yellow key'
        nosellN         keep at most N key sales
        skip:IDX        skip route line IDX (0-based, see --list)
        altar:IDX=k     at route line IDX use altar choice k (0 life, 1 ATK, 2 DEF)
        --list          print the route with indices and stop
        --boss=red|staff  how to get into the F40 boss room (default: red if R>0 else staff)
"""
import sys, os, re, struct
D = os.path.dirname(os.path.abspath(__file__))
sys.argv, ARGS = ['solver.py', '', '10'], sys.argv[1:]
src = open(os.path.join(D, 'solver.py')).read().split("if __name__ == '__main__':")[0]
src = src.replace("os.path.dirname(os.path.abspath(__file__))", repr(D))
exec(src)

ROUTE = os.path.join(ROOT, 'solver_best_route.txt')
LINE = re.compile(r'^\s+F(\d+) (.*?)\s+HP\s')

def parse():
    out = []
    for ln in open(ROUTE).read().splitlines()[1:]:
        m = LINE.match(ln)
        if m: out.append((int(m.group(1)), m.group(2).strip()))
    return out

def find(s, f, txt):
    """map a route line to an action of the model"""
    m = re.search(r'\((\d+),(\d+)\)', txt)
    p = (int(m.group(1)) - 1) * 11 + int(m.group(2)) - 1 if m else None
    acts = actions(s)
    if txt.startswith('fight') or txt.startswith('open') or txt.startswith('step onto') or txt.startswith('use mattock') or 'trap' in txt:
        kind = 'fight' if txt.startswith('fight') else 'door' if txt.startswith('open') else 'mattock' if txt.startswith('use') else 'event'
        if 'sword trap' in txt: p = 4 * 11 + 9; kind = 'event'
        if 'F38 trap' in txt or 'shield' in txt: p = 5 * 11 + 1; kind = 'event'
        for a in acts:
            if a[0] == kind and a[1] == f and a[2] == p: return a
        if kind == 'fight' and 'Octopus' in txt:
            for a in acts:
                if a[0] == 'octopus' and a[1] == f: return a
        return None
    if 'merchant' in txt or 'sell' in txt:
        for a in acts:
            if a[0] == 'merchant' and a[1] == f and (f != 12 or a[2] == 0): return a
    if 'altar' in txt:
        for a in acts:
            if a[0] == 'altar' and a[1] == f: return a
    return None

AUTO = ('forced Golden Knight', 'prison opens', 'merchant +1000g', 'pick up Magic Mattock', 'free kills', 'riddle solved', 'F38 trap')

def run(edits, verbose=False):
    s = load_start(START); closure(s)
    route = parse()
    nosell = None
    for e in edits:
        if e == 'nosell': nosell = 0
        elif e.startswith('nosell'): nosell = int(e[6:])
    skips = {int(e[5:]) for e in edits if e.startswith('skip:')}
    alt = {int(e.split(':')[1].split('=')[0]): int(e.split('=')[1]) for e in edits if e.startswith('altar:')}
    lenient = 'lenient' in edits
    ins = {}
    for e in edits:            # ins:IDX=F/kind/r/c  -> extra action before route line IDX (kind: fight door)
        if e.startswith('ins:'):
            i, spec = e[4:].split('=')
            f, kind, r, c = spec.split('/')
            ins.setdefault(int(i), []).append((int(f), f'{"fight" if kind == "fight" else "open"} x ({r},{c})'))
    sold = 0; log = []
    seq = []
    for i, (f, txt) in enumerate(route):
        for x in ins.get(i, []): seq.append((f'{i}+', x[0], x[1]))
        seq.append((i, f, txt))
    for x in ins.get(len(route), []): seq.append((f'{len(route)}+', x[0], x[1]))
    for i, f, txt in seq:
        if any(k in txt for k in AUTO) and not txt.startswith('fight Giant'): continue
        if i in skips: continue
        if 'sell a yellow key' in txt:
            if nosell is not None and sold >= nosell: continue
            sold += 1
        a = find(s, f, txt)
        if a is None:
            if 'altar' in txt or 'merchant' in txt or 'sell' in txt or lenient:
                log.append(f'  [{i}] SKIPPED (not available): F{f} {txt}  (HP {s.hp} Y{s.y} B{s.b} R{s.r} G{s.g})'); continue
            return None, f'line {i} F{f} {txt}: not available (HP {s.hp} Y{s.y} B{s.b} R{s.r} G{s.g})', log
        kids = apply(s, a)
        if not kids:
            if a[0] in ('altar', 'merchant') or lenient: log.append(f'  [{i}] SKIPPED (cannot afford/fatal): F{f} {txt}'); continue
            return None, f'line {i} F{f} {txt}: fatal', log
        if a[0] == 'altar':
            want = alt.get(i, 0 if 'life' in txt else 1 if 'ATK' in txt else 2)
            s = kids[want]
        elif a[0] == 'merchant':
            want = [k for k in kids if ('sell' in txt) == ('sell' in k.log[-1][1] if k.log else False)]
            if 'sell' not in txt:
                want = [k for k in kids if 'sell' not in k.log[-1][1]]
            if not want: log.append(f'  [{i}] merchant option missing: {txt}'); continue
            s = want[0]
        else: s = kids[0]
        if verbose: log.append(f'  [{i:3d}] F{f} {txt:50s} HP {s.hp:5d} A{s.a} D{s.d} G{s.g} Y{s.y} B{s.b} R{s.r} staff{s.staff}')
    return s, None, log

def boss(s, how=None):
    """F40: enter boss room by red key or warp, ambush, then the hall loot. returns dict or error"""
    reg, adj = region(s.maps[40], 40, s.top)
    if 7 * 11 + 5 not in adj: return None, 'F40 door not reached'
    how = how or ('red' if s.r > 0 else 'staff')
    r, staff = s.r, s.staff
    if how == 'red':
        if r <= 0: return None, 'no red key'
        r -= 1
    else:
        if staff <= 0: return None, 'no staff charge'
        staff -= 1
    hp = s.hp - ambush(s.a, s.d)
    if hp <= 0: return None, f'ambush kills ({ambush(s.a, s.d)} >= {s.hp})'
    return dict(hp=hp + 2400, a=s.a + 12, d=s.d + 12, g=s.g, y=s.y + 3, b=s.b, r=r, staff=staff, altar=s.altar, maps=s.maps), None

def to_sim(res, template=os.path.join(ROOT, '1121-0101_save5_F41_HP2724_A178_D122_G1015_Y5.dat')):
    """build a sim.G at the F41 arrival from a boss() result; floors 41+ and F40 come from the real F41 save."""
    sys.path.insert(0, D); import sim
    g = sim.G(template)
    tm = [bytearray(x) for x in g.maps]
    g.maps = [bytearray(res['maps'][f]) if f <= 39 else tm[f] for f in range(51)]
    g.hp, g.a, g.d, g.g, g.y, g.b, g.r, g.staff, g.altar = res['hp'], res['a'], res['d'], res['g'], res['y'], res['b'], res['r'], res['staff'], res['altar']
    g.f = 41; g.top = 41; g.p = 1 * 11 + 5
    return g

if __name__ == '__main__':
    if '--list' in ARGS:
        for i, (f, t) in enumerate(parse()): print(i, f, t)
        raise SystemExit
    how = next((a.split('=')[1] for a in ARGS if a.startswith('--boss=')), None)
    s, err, log = run([a for a in ARGS if not a.startswith('--')], verbose='-v' in ARGS)
    print('\n'.join(log))
    if err: print('FAILED:', err); raise SystemExit
    print(f'F40 door: HP {s.hp} A{s.a} D{s.d} G{s.g} Y{s.y} B{s.b} R{s.r} staff{s.staff} altar{s.altar} ambush {ambush(s.a, s.d)}')
    res, err = boss(s, how)
    if err: print('BOSS FAILED:', err); raise SystemExit
    print(f"after F40 hall: HP {res['hp']} A{res['a']} D{res['d']} G{res['g']} Y{res['y']} B{res['b']} R{res['r']} staff{res['staff']}")
