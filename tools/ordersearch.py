"""Best ORDER for a fixed set of actions (beam search on the exact model).

usage: python -I tools/ordersearch.py START.dat FIRST.dat LAST.dat [beam]
  The actions = everything that differs between FIRST and LAST (kills, doors, items, events, hidden squares,
  one-time merchants, altar uses) - e.g. two saves of an earlier run. They are replayed from START (which may
  already have some of them done). Altar choices come from env ALTAR=def,def,atk (in order of use).
  Every partial order is simulated exactly; states with the same done-set and floor keep the best HP.
env  OUT=route file (one action per line, for trace.py / polish.py), LATEFREE=0 by default
"""
import os, sys, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
os.environ.setdefault('LATEFREE', '0')
import model, sim, solve2
import replaydiff as R
from sim import Dead, MON


def actions_of(g, t):
    kind, f, p = t
    pre = R.goto(g, f)
    c = 'octo' if kind == 'kill' and g.maps[f][p] in model.OCTO else R.cmd(kind, f, p)
    return pre + [c]


def future(n):
    '''HP the remaining kills would cost at the current stats (the set of actions is fixed, so this is what an
    early sword/shield/altar saves); unbeatable ones count 5000'''
    tot = 0
    for i in n.left:
        kind, f, p = TG[i]
        x = n.maps[f][p]
        if kind == 'kill' and x in MON:
            c1 = n.fcost(MON[x])                                                       # at the current stats
            a0, d0 = n.a, n.d; n.a, n.d = max(n.a, FINAL[0]), max(n.d, FINAL[1])   # at the stretch's end stats
            c2 = n.fcost(MON[x]); n.a, n.d = a0, d0
            c1 = 5000 if c1 is None else c1[0]; c2 = 5000 if c2 is None else c2[0]
            tot += MIX * c1 + (1 - MIX) * c2
    return tot


def region(g, f):
    '''squares reachable for free on floor f: from where you stand (current floor) or from its stairs'''
    m = g.maps[f]
    if f == g.f: seeds = [g.p]
    elif f <= g.top: seeds = [q for p in range(121) if m[p] in (0x0b, 0x0c) for q in g.nb(p)]
    else: seeds = [q for p in range(121) if m[p] == 0x0c for q in g.nb(p)]   # next floor: arrive at its downstairs
    old = g.f; g.f = f
    seen = set(q for q in seeds if g.passable(q)); st = list(seen)
    while st:
        p = st.pop()
        for q in g.nb(p):
            if q not in seen and g.passable(q): seen.add(q); st.append(q)
    g.f = old
    return seen


TG = []
MIX = float(os.environ.get('MIX', '0.5'))
FINAL = [0, 0]
LOWHP = int(os.environ.get('LOWHP', '300'))
def main():
    start, first, last = sys.argv[1:4]
    BEAM = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    a, b = open(first, 'rb').read(), open(last, 'rb').read()
    va, vb = R.stats(first), R.stats(last)
    tg = R.targets(a, b); TG.extend(tg); FINAL[:] = [vb[1], vb[2]]
    shops = tuple(nm for k, nm in R.SLOTSHOP.items() if not va[12 + k] and vb[12 + k])
    altar = [x for x in os.environ.get('ALTAR', '').split(',') if x]
    n_alt = vb[11] - va[11]
    altar = (altar + ['life'] * n_alt)[:n_alt]
    g0 = model.G(start); g0.out = []; solve2.closure(g0)
    g0.hist = (); g0.left = frozenset(range(len(tg))); g0.alt = 0; g0.shops = frozenset(shops)
    beam = [g0]; done_states = []; t0 = time.time(); step = 0
    while beam:
        pool = {}
        for g in beam:
            # drop targets that vanished on their own (gates, boss events, free kills)
            left = frozenset(i for i in g.left if not (g.maps[tg[i][1]][tg[i][2]] in (6, 0x0b, 0x0c) and tg[i][0] != 'event'))
            if not left and g.alt >= n_alt and not g.shops:
                done_states.append(g); continue
            moves = []
            regs = {}
            for i in left:
                kind, f, p = tg[i]
                if f > g.top + 1: continue
                if f not in regs: regs[f] = region(g, f)
                rg = regs[f]
                if p in rg or any(q in rg for q in g.nb(p)): moves.append((i, actions_of(g, tg[i])))
            free = [(i, c) for i, c in moves if tg[i][0] in ('go', 'hidden')]
            if free: moves = free[:1]          # items are never worth delaying: take one now, decide the rest after
            if g.alt < n_alt and g.g >= 20 + 10 * g.altar * (g.altar + 1):
                f = 4 if g.top < 12 else 12 if g.top < 32 else 32
                if f <= g.top: moves.append(('altar', R.goto(g, f) + [f'altar {altar[g.alt]}']))
            for nm in g.shops:
                f = model.SHOPS[nm][0] if nm in model.SHOPS else 2
                if f <= g.top: moves.append((nm, R.goto(g, f) + (['talk2'] if nm == 'gifts2' else [f'shop {nm}'])))
            for key, cmds in moves:
                n = g.clone(); n.out = []
                try:
                    n.run(cmds); solve2.closure(n)
                except Dead:
                    continue
                n.hist = g.hist + (' ; '.join(cmds),)
                n.left = left - {key} if isinstance(key, int) else left
                n.alt = g.alt + (key == 'altar')
                n.shops = g.shops - {key} if isinstance(key, str) and key != 'altar' else g.shops
                k = (n.left, n.f, n.alt, n.shops, n.p)
                v = (n.hp, n.g, n.y)
                if k not in pool or v > pool[k][0]: pool[k] = (v, n)
        cand = [n for _, n in pool.values()]
        # value: HP now, plus progress (fewer actions left), so long and short orders compete fairly
        cand.sort(key=lambda n: n.hp - future(n) - 2 * max(0, LOWHP - n.hp) + 150 * n.y + 400 * n.b, reverse=True)
        beam = cand[:BEAM]; step += 1
        if beam:
            b0 = beam[0]
            print(f'step {step} {time.time() - t0:.0f}s states {len(cand)} best {b0.st()} left {len(b0.left)}', flush=True)
            if os.environ.get('DEBUG') and step % 5 == 0: print('   ', ' | '.join(b0.hist[-5:]))
    if not done_states:
        sys.exit('no order completes all actions')
    best = max(done_states, key=lambda n: (n.hp, n.g, n.y))
    print('BEST:', best.st(), 'top', best.top)
    out = os.environ.get('OUT')
    if out:
        with open(out, 'w') as fh:
            fh.write(f'ORDERSEARCH {os.path.basename(first)} -> {os.path.basename(last)} from {os.path.basename(start)}\n'
                     f'best: {best.st()}\n' + '\n'.join(best.hist) + '\n')


if __name__ == '__main__':
    main()
