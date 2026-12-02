"""Staged whole-game search: the beam of solve2.py, driven through an ordered list of milestones.

usage: python -I solve3.py START.dat [beam] [max_depth_per_stage]
env  PLAN="mattock47,f37,wing,shield,lucky,dk,f49"   milestone order (see STAGES)
     FLAGS=..., STAFF=n, W=..., LIFE45=once|repeat, IMMUNE=2|1, LATEFREE=1|0, K=8 (chains per floor)
     OUT=file (default ../solve3_best.txt)
Each stage: beam search where the value = solve2.val + a large bonus once the milestone holds + shaping toward it.
States that reach the milestone are collected; the best BEAM of them (diverse) seed the next stage.
"""
import os, sys, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import solve2 as S, model, sim
from sim import MON, M

STAGES = {  # name: (done(g), shaping(g))
    'access40':  (lambda g: g.staff > 0 or 'boss40' in g.flags,
                  lambda g: 1500 * (g.b > 0 and 'staff' not in g.flags) + 0.8 * min(g.g, 1000) * ('m31' not in g.flags)),
    'boss40':    (lambda g: 'boss40' in g.flags, lambda g: -1.0 * max(0, S.ambush(g) + 200 - g.hp) + 5000 * (g.staff > 0)),
    'f41':       (lambda g: g.top >= 41, lambda g: 0),
    'mattock47': (lambda g: 'mattock47' in g.flags or g.smattock > 0 or 8 not in g.maps[37],
                  lambda g: float(os.environ.get('GS', '1.2')) * min(g.g, 4000) + 1500 * (g.top >= 47)),
    'f37':       (lambda g: 8 not in g.maps[37], lambda g: 0),
    'wing':      (lambda g: g.wingup > 0 or g.immune > 0, lambda g: 800 * g.r),
    'shield':    (lambda g: g.immune > 0, lambda g: 0),
    'lucky':     (lambda g: g.gmul > 1, lambda g: 3000 * g.wingdown + 1500 * ('wing41' in g.flags)
                  + 800 * ('mirror41' in g.flags) + 400 * (g.maps[41][model.LEFT41] not in MON)),
    'dk':        (lambda g: g.maps[42][1 * 11 + 5] != 0x1e, lambda g: 100 * min(g.a, 211)),
    'f49':       (lambda g: g.top >= 49, lambda g: 1500 * g.top),
    'r49':       (lambda g: g.maps[49][10 * 11 + 2] != 3, lambda g: 1500 * g.top + 800 * g.r),
    'mkey':      (lambda g: g.magickey > 0 or 1 not in g.maps[41], lambda g: 1500 * g.top),
    'mk41':      (lambda g: 1 not in g.maps[41], lambda g: 0),
    'sword48':   (lambda g: g.maps[48][9 * 11 + 7] != 0x36, lambda g: 1000 * g.y + 1500 * g.b),
    'life45':    (lambda g: 'life45' in g.flags, lambda g: 1.0 * min(g.g, 1000)),
    # endgame (model.py): F49 Zeno -> F35 Dragon -> F13 Sacred Sword -> F25 Great Magic Master -> F26/F24 -> F50
    'zeno49':    (lambda g: 'zeno49' in g.flags and ZENO_GONE(g), lambda g: 1500 * g.top + 800 * g.r),
    'dragon':    (lambda g: 'dragon' in g.flags, lambda g: 2000 * g.slayer),
    'sacred':    (lambda g: g.maps[13][4 * 11 + 5] != 0x37, lambda g: 2000 * g.snow + 1000 * min(g.y, 1)),
    'gmm':       (lambda g: 'gmm' in g.flags, lambda g: 2.0 * min(g.hp, S.gmmcost(g)) - 50 * max(0, 311 - g.a)),
    'end':       (lambda g: 'ending' in g.flags, lambda g: 2000 * ('princess' in g.flags) + 500 * g.r),
}
ZENO_GONE = lambda g: model.ZENO not in g.maps[49]
BONUS = 1e6
WPINFO = {}
WPALLOW = {}
WPALTAR = {}
ALTARMAX = [99]
WPTH = float(os.environ.get('WPTH', '0.9'))
WPFLAGS = {'m31', 'm38', 'm39', 'red12', 'gifts2', 'life45', 'mattock47'}

def add_waypoint(name, start):
    """stage 'wp:SAVE' = imitate the real route: the tiles that changed between START and SAVE must change in g too."""
    path = name[3:]
    if not os.path.isabs(path): path = os.path.join(os.path.dirname(D), path)
    w = model.G(path)
    tgt = [(f, p) for f in range(1, 50) for p in range(121)
           if start.maps[f][p] != w.maps[f][p] and start.maps[f][p] not in (0x0b, 0x0c, 0, 0x15) and start.maps[f][p] not in sim.FREE
           and not (start.maps[f][p] == 7 and w.maps[f][p] == 8)]   # F23 invisible walls show up once bumped
    # monsters that cost 0 HP at the waypoint's stats: the closure takes them later (after Lucky Gold with LATEFREE=1)
    def free_then(x):
        if x not in MON: return False
        c = w.fcost(MON[x]); return c is not None and c[0] == 0
    tgt = [(f, p) for f, p in tgt if not free_then(start.maps[f][p])]
    def frac(g): return sum(1 for f, p in tgt if g.maps[f][p] != start.maps[f][p]) / max(1, len(tgt))
    def miss(g): return ' '.join(f'F{f}({p // 11 + 1},{p % 11 + 1})' for f, p in tgt if g.maps[f][p] == start.maps[f][p])
    # one-time merchant deals the real run had made by then must be made too (they change no tile)
    need = (w.flags - start.flags) & WPFLAGS
    def miss(g): return ' '.join([f'F{f}({p // 11 + 1},{p % 11 + 1})' for f, p in tgt if g.maps[f][p] == start.maps[f][p]]
                                 + sorted(need - g.flags))
    WPINFO[name] = (frac, miss)
    WPALTAR[name] = w.altar
    WPALLOW[name] = {(f, p) for f in range(1, 50) for p in range(121) if start.maps[f][p] != w.maps[f][p]}
    # keys are the scarce resource (sold for the Super Mattock later): every key the real run picked up must be taken
    KT = (0x1d, 0x1e, 0x1f) + (tuple(range(0x20, 0x24)) if os.environ.get('WPITEMS') == '1' else ())   # + potions, crystals
    kt = [(f, p) for f, p in tgt if start.maps[f][p] in KT] if os.environ.get('WPKEYS', '1') == '1' else []
    keys_ok = lambda g: sum(1 for f, p in kt if g.maps[f][p] == start.maps[f][p]) <= int(os.environ.get('WPKEYSLACK', '0'))
    must = [(int(t.split('/')[0]), (int(t.split('/')[1].split('.')[0]) - 1) * 11 + int(t.split('/')[1].split('.')[1]) - 1)
            for spec in os.environ.get('WPMUST', '').split(';') if spec and spec.split(':')[0] in name for t in spec.split(':')[1].split('+')]
    if must: print(f'   waypoint must change {must}', flush=True)
    must_ok = lambda g: all(g.maps[f][p] != start.maps[f][p] for f, p in must)
    th = 1.0 if any(k and k in name for k in os.environ.get('WPFULL', '').split(',')) else WPTH   # WPFULL=1130-1034: all tiles
    STAGES[name] = (lambda g: frac(g) >= th and need <= g.flags and keys_ok(g) and must_ok(g),
                    lambda g: float(os.environ.get('WPW', '3000')) * frac(g) + 1500 * len(need & g.flags))
    if need: print(f'   waypoint also needs {sorted(need)}', flush=True)
    print(f'waypoint {os.path.basename(path)}: {len(tgt)} target tiles; real state {w.st()}', flush=True)

ALLOWED = None
START = []
def strict_setup(start):
    """STRICT=SAVE.dat: only tiles the real run changed by SAVE may change (plus 0-damage kills and cosmetic tiles)"""
    global ALLOWED
    path = os.environ.get('STRICT')
    if not path: return
    if not os.path.isabs(path): path = os.path.join(os.path.dirname(D), path)
    w = model.G(path)
    ALLOWED = {(f, p) for f in range(1, 50) for p in range(121) if start.maps[f][p] != w.maps[f][p]}
    print(f'STRICT: {len(ALLOWED)} tiles may change (from {os.path.basename(path)})', flush=True)

NOSHOP = {x for x in os.environ.get('NOSHOP', '').split(',') if x}
def strict_ok(n, start):
    if NOSHOP & n.flags: return False   # merchants the real run used only later
    if n.altar > ALTARMAX[0]: return False     # no more altar uses than the real run had made by the next waypoint
    if os.environ.get('MKFIRST') == '1' and not (n.maps[46][7 * 11 + 2] != 0x30 and n.magickey == 0):
        # F41's yellow doors are for the Magic Key: never open one by hand before it has been used
        if any(start.maps[41][p] == 1 and n.maps[41][p] != 1 for p in range(121)): return False
    if ALLOWED is None: return True
    for f in range(1, 50):
        a, b = start.maps[f], n.maps[f]
        if a == b: continue
        for p in range(121):
            x = a[p]
            if x == b[p] or (f, p) in ALLOWED or x in sim.FREE or x in (0x0b, 0x0c, 0, 0x15, 7): continue
            if os.environ.get('STRICTWHAT') == 'doors' and x not in (1, 2, 3): continue   # only door timing is imitated
            if x in MON:
                c = n.fcost(MON[x])
                if c is not None and c[0] == 0: continue
            return False
    return True

def run_stage(seeds, name, BEAM, DEPTH, t0):
    done, shape = STAGES[name]
    v = lambda n: S.val(n) + (BONUS if done(n) else shape(n))
    fin = [n for n in seeds if done(n)]
    if fin: return fin
    beam = seeds; seen = set(S.key(n) for n in seeds); front = {}
    for depth in range(DEPTH):
        pool = []
        for g in beam:
            for n in S.expand(g):
                k = S.key(n)
                if k in seen: continue
                seen.add(k)
                if not strict_ok(n, START[0]): continue
                sk, rv = S.skey(n), S.rvec(n); fr = front.setdefault(sk, [])
                if S.dominated(rv, fr): continue
                fr[:] = [o for o in fr if not all(x >= y for x, y in zip(rv, o))] + [rv]
                if done(n): fin.append(n)
                else: pool.append(n)
        if len(fin) >= BEAM or not pool: break
        pool.sort(key=v, reverse=True)
        per = {}; beam = []
        for n in pool:
            bk = (n.top, n.a // 10, n.d // 10, n.y // 3, n.b, n.r, n.staff, n.hp // 1000, n.gmul, n.immune, n.ball, n.smattock, n.wingup, n.g // 1000)
            if per.get(bk, 0) < 3:
                per[bk] = per.get(bk, 0) + 1; beam.append(n)
                if len(beam) >= BEAM: break
        b0 = beam[0]
        print(f'  [{name}] d{depth} {time.time() - t0:.0f}s pool {len(pool)} fin {len(fin)} best: F{b0.top} {b0.st()} f41left {S.f41left(b0)} min {min(S.f41left(n) for n in beam)}', flush=True)
        if name in WPINFO:
            fr, ms = WPINFO[name]; bb = max(beam, key=fr)
            print(f'      wp frac best {fr(bb):.2f} missing: {ms(bb)}', flush=True)
    return fin

def main():
    start = model.G(sys.argv[1]); start.hist = (); start.logs = ()
    start.staff = int(os.environ.get('STAFF', '0'))
    for fl in os.environ.get('FLAGS', '').split(','):
        if fl: start.flags.add(fl)
    BEAM = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    DEPTH = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    plan = os.environ.get('PLAN', 'mattock47,f37,wing,shield,lucky,dk,f49').split(',')
    S.closure(start)
    START.append(start); strict_setup(start)
    for f in range(31, 49):
        for x in start.maps[f]:
            if x in MON and MON[x] not in ('Dark Knight', 'Gate-Keeper A', 'Dragon', 'The Magic Sergeant, Zeno', 'Great Magic Master'):
                S.THREAT.append(M[MON[x]][:3])
    for name in plan:
        if name.startswith('wp:'): add_waypoint(name, start)
    if os.environ.get('PRE'):   # PRE=route.txt: replay a fixed prefix first; PRESKIP=n plan stages count as done
        import polish as P
        g = start
        for mac in P.load(os.environ['PRE']):
            n = g.clone(); n.out = []; n.run(mac.split(' ; ')); S.closure(n); n.hist = g.hist + (mac,); n.logs = g.logs; g = n
        start = g; plan = plan[int(os.environ.get('PRESKIP', '0')):]
        print('PRE replayed:', start.st(), 'top', start.top, '; plan now starts at', plan[0][:40], flush=True)
    seeds = [start]; t0 = time.time(); best = None
    if os.environ.get('LOAD'):
        import pickle; seeds, done_stages = pickle.load(open(os.environ['LOAD'], 'rb'))
        plan = [p for p in plan if p not in done_stages]; print('loaded', len(seeds), 'seeds; skipping', done_stages, flush=True)
    finished = []
    global ALLOWED
    final_allowed = ALLOWED
    for i, name in enumerate(plan):
        if os.environ.get('STRICTMODE') == 'stage':
            # only what the real run had done by the next waypoint (this stage's own, or the next one's)
            nxt = [p for p in plan[i:] if p in WPALLOW]
            ALLOWED = WPALLOW[nxt[0]] if nxt else final_allowed
            # NONWP=k: a named stage (boss40, shield ...) may also do what the real run did up to k waypoints later
            if name not in WPALLOW and nxt and int(os.environ.get('NONWP', '0')): ALLOWED = WPALLOW[nxt[min(len(nxt) - 1, int(os.environ['NONWP']))]]
            if os.environ.get('ALTARCAP') == '1': ALTARMAX[0] = WPALTAR[nxt[0]] if nxt else 99
            if os.environ.get('ALTARMAXFIX'): ALTARMAX[0] = int(os.environ['ALTARMAXFIX'])   # a fixed cap instead
        fin = run_stage(seeds, name, BEAM, DEPTH, t0)
        if not fin:
            print(f'STAGE {name} FAILED'); break
        fin.sort(key=S.val, reverse=True)
        per = {}; seeds = []
        for n in fin:
            bk = (n.a // 10, n.d // 10, n.hp // 1000, n.g // 500, n.y // 2, n.b, n.r)
            if per.get(bk, 0) < 2:
                per[bk] = per.get(bk, 0) + 1; seeds.append(n)
                if len(seeds) >= BEAM: break
        best = seeds[0]; finished.append(name)
        if os.environ.get('SAVEALL'):
            import pickle; pickle.dump((seeds, list(finished)), open(f"{os.environ['SAVEALL']}_{len(finished):02d}.pkl", 'wb'))
        if os.environ.get('SAVEAT') == name:
            import pickle; pickle.dump((seeds, finished), open(os.environ.get('SAVEFILE', 'seeds.pkl'), 'wb'))
            print('seeds saved after', name, flush=True)
        if os.environ.get('LATEFREE_AFTER') == name:   # recorded in the route as a 'latefree 1' command
            for n in seeds: n.latefree = True; n.hist = n.hist + ('latefree 1',)
            print('LATEFREE=1 from here on', flush=True)
        print(f'STAGE {name} done ({len(fin)} states): best {best.st()} F{best.f} top{best.top} staff{best.staff}', flush=True)
        for n in seeds[:5]: print(f'     {n.st()} top{n.top} gmul{n.gmul} imm{n.immune} ball{n.ball} wing{n.wingup}')
    if best is None: return
    out = os.environ.get('OUT', os.path.join(os.path.dirname(D), 'solve3_best.txt'))
    with open(out, 'w') as fh:
        fh.write(f'plan {",".join(plan)}\nbest: {best.st()} top{best.top} staff{best.staff}\n')
        for h in best.hist: fh.write(h + '\n')
        fh.write('\n--- log ---\n' + '\n'.join(best.logs))
    print('route written to', out)

if __name__ == '__main__': main()
