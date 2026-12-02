"""Rebuild a route from two saves of the same run and replay it on the model.

usage: python -I tools/replaydiff.py A.dat B.dat [C.dat ...]     (each step continues from the replayed state)
       env  START=save.dat (replay from another save), SPLIT=1 (route = one action per line)
            ALTAR=def,def,atk,...   choices for the altar uses, in order (default: guessed from the stat gap)
            ROUTE=file              also write the rebuilt route (one macro per save pair)

For every pair: targets = monsters killed, doors opened, items taken, events/hidden squares triggered, one-time
merchants used (inventory slots) and altar uses. They are executed greedily: free pickups first, then doors, then
the cheapest fight, events last; each one only once it is reachable. The real order is unknown, so small HP
differences are normal; large ones point at a modelling error. Prints model vs real stats after each pair.
"""
import os, struct, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import model, sim
os.environ.setdefault("LATEFREE", "0")
import solve2
from sim import Dead, MON

ITEMS = set(range(0x1d, 0x24)) | set(sim.SWORD) | set(sim.SHIELD) | set(sim.SPECIAL)
LOG = []
STEPS = []
SLOTSHOP = {k: v for k, v in model.SHOPSLOT.items()}


def stats(path):
    v = struct.unpack('<171i', open(path, 'rb').read()[6273:6273 + 684])
    return v


def targets(a, b):
    ma = [bytes(a[2 + f * 123:2 + f * 123 + 121]) for f in range(51)]
    mb = [bytes(b[2 + f * 123:2 + f * 123 + 121]) for f in range(51)]
    out = []
    for f in range(1, 51):
        for p in range(121):
            x, y = ma[f][p], mb[f][p]
            if x == y: continue
            if x in MON and f != 2 or x in MON and f == 2: out.append(('kill', f, p))
            elif x in (1, 2, 3): out.append(('open', f, p))
            elif x in ITEMS: out.append(('go', f, p))
            elif x == 7 and y != 8: out.append(('event', f, p))
            elif x == 0x0a: out.append(('hidden', f, p))
    return out


def cmd(kind, f, p):
    return f'{kind} {p // 11 + 1},{p % 11 + 1}'


def goto(g, f):
    '''commands to get to floor f: Orb of Flying to visited floors, stairs up beyond the highest one'''
    if f == g.f: return []
    if f <= g.top: return [f'fly {f}']
    return ([f'fly {g.top}'] if g.f != g.top else []) + ['up'] * (f - g.top)


def try_run(g, cmds):
    n = g.clone(); n.out = []
    n.run(cmds); solve2.closure(n)
    return n


LOOKAHEAD = int(os.environ.get('LOOKAHEAD', '8'))


def ranked(g, todo):
    '''the reachable targets as (score, target, cmds, state after), best first; (-1, t) = already gone'''
    out = []
    for t in todo:
        kind, f, p = t
        if g.maps[f][p] in (6, 0x0b, 0x0c) and kind != 'event':   # already gone (gate, boss event, closure ...)
            return [(-1, t, None, None)]
        pre = goto(g, f)
        c = [cmd(kind, f, p)]
        if kind == 'kill' and g.maps[f][p] in model.OCTO: c = ['octo']
        try:
            n = try_run(g, pre + c)
        except Dead:
            continue
        rank = {'go': 0, 'hidden': 0, 'open': 1, 'kill': 1, 'event': 3}[kind]
        unlock = 0
        if rank == 1:      # doors/fights: prefer the ones that open the way to more of this step's items
            for k2, f2, p2 in todo:
                if k2 == 'go' and f2 == f and n.maps[f2][p2] not in (6,) and n.path({p2}) is not None: unlock += 3 if n.maps[f2][p2] in (0x1d, 0x1e, 0x1f) else 1
        out.append(((rank, -unlock, f != g.f, g.hp - n.hp), t, pre + c, n))
    out.sort(key=lambda x: x[0])
    return out


def rollout(g, todo):
    '''plain greedy from g: how many targets stay unreachable'''
    g = g.clone(); todo = list(todo)
    while todo:
        c = ranked(g, todo)
        if not c: return len(todo)
        todo.remove(c[0][1])
        if c[0][0] != -1: g = c[0][3]
    return 0


def replay_pair(g, pa, pb, altar_choices):
    a, b = open(pa, 'rb').read(), open(pb, 'rb').read()
    va, vb = stats(pa), stats(pb)
    todo = targets(a, b)
    shops = [nm for k, nm in SLOTSHOP.items() if not va[12 + k] and vb[12 + k]]
    n_altar = vb[11] - va[11]
    # the altar the real run used: the best one on a floor it had reached by save B (don't spend gold on a weaker one)
    alt_f = max([f for f in (4, 12, 32, 46) if f <= vb[5]] or [4])
    done = []

    def guess():
        '''altar choice from the stats the real save still has over the model: a full ATK or DEF step if the gap
        holds one (ATK first), else whichever gap is bigger relative to its step, else life'''
        ka = 2 if alt_f <= 10 else 4 if alt_f <= 20 else 8 if alt_f <= 40 else 10
        ga, gd = vb[1] - g.a, vb[2] - g.d
        if ga >= ka: return 'atk'
        if gd >= 2 * ka: return 'def'
        if max(ga / ka, gd / (2 * ka)) >= 0.5: return 'atk' if ga / ka >= gd / (2 * ka) else 'def'
        return 'life'

    def apply(c):
        n = try_run(g, c); LOG.extend(n.out); g.__dict__.update(n.__dict__); done.extend(c); STEPS.append(' ; '.join(c))

    def early():
        """altar uses and one-time merchants as soon as they are affordable and reachable (players do that)"""
        nonlocal n_altar
        while n_altar > 0 and g.g >= 20 + 10 * g.altar * (g.altar + 1) and g.top >= alt_f:
            k = altar_choices[0] if altar_choices else guess()
            f = alt_f
            try: apply(goto(g, f) + [f'altar {k}'])
            except Dead: break
            if altar_choices: altar_choices.pop(0)
            n_altar -= 1
        for nm in list(shops):
            f = model.SHOPS[nm][0] if nm in model.SHOPS else 2
            if f > g.top: continue
            try: apply(goto(g, f) + (['talk2'] if nm == 'gifts2' else [f'shop {nm}'])); shops.remove(nm)
            except Dead: pass

    while todo:
        early()
        cands = ranked(g, todo)
        if cands and cands[0][0] == -1:
            todo.remove(cands[0][1]); continue
        best = None
        if len(cands) > 1 and LOOKAHEAD:
            # a greedy step can strand later targets (e.g. spend the last key on the wrong door): roll each candidate
            # out greedily and keep the first one (in score order) that leaves the fewest targets unreachable
            res = []
            for c in cands[:LOOKAHEAD]:
                left = rollout(c[3], [t for t in todo if t != c[1]])
                res.append((left, c))
                if left == 0: break
            best = min(res, key=lambda r: r[0])[1]
        elif cands:
            best = cands[0]
        if best is None:
            print('   cannot reach:', ', '.join(f'F{f} {kind} {sim.pos(p)}' for kind, f, p in todo[:12]))
            break
        todo.remove(best[1])
        cmds, n = best[2], best[3]; LOG.extend(n.out); g.__dict__.update(n.__dict__); done += cmds; STEPS.append(' ; '.join(cmds))
        continue
        for t in todo:
            kind, f, p = t
            if g.maps[f][p] in (6, 0x0b, 0x0c) and kind != 'event':   # already gone (gate, boss event, closure ...)
                best = (-1, t, None); break
            pre = goto(g, f)
            c = [cmd(kind, f, p)] if kind != 'event' or f != 15 else [cmd(kind, f, p)]
            if kind == 'kill' and g.maps[f][p] in model.OCTO: c = ['octo']
            try:
                n = try_run(g, pre + c)
            except Dead:
                continue
            rank = {'go': 0, 'hidden': 0, 'open': 1, 'kill': 1, 'event': 3}[kind]
            unlock = 0
            if rank == 1:      # doors/fights: prefer the ones that open the way to more of this step's items
                for k2, f2, p2 in todo:
                    if k2 == 'go' and f2 == f and n.maps[f2][p2] not in (6,) and n.path({p2}) is not None: unlock += 3 if n.maps[f2][p2] in (0x1d, 0x1e, 0x1f) else 1
            score = (rank, -unlock, f != g.f, g.hp - n.hp)
            if best is None or score < best[0]: best = (score, t, (pre + c, n))
        if best is None:
            print('   cannot reach:', ', '.join(f'F{f} {kind} {sim.pos(p)}' for kind, f, p in todo[:12]))
            break
        todo.remove(best[1])
        if best[2]:
            cmds, n = best[2]; LOG.extend(n.out); g.__dict__.update(n.__dict__); done += cmds; STEPS.append(' ; '.join(cmds))
    # shops (one-time merchants the inventory says were used)
    for nm in shops:
        f = model.SHOPS[nm][0] if nm in model.SHOPS else 2
        c = ['fly 2', 'talk2'] if nm == 'gifts2' else [f'fly {f}', f'shop {nm}']
        try:
            n = try_run(g, c); LOG.extend(n.out); g.__dict__.update(n.__dict__); done += c; STEPS.append(' ; '.join(c))
        except Dead as e:
            print('   shop failed:', nm, e)
    # altar uses: choose by the remaining stat gap unless given
    for _ in range(n_altar):
        if altar_choices: k = altar_choices.pop(0)
        else:
            k = guess()
        f = alt_f if g.top >= alt_f else max(x for x in (4, 12, 32, 46) if x <= g.top)
        try:
            n = try_run(g, [f'fly {f}', f'altar {k}']); LOG.extend(n.out); g.__dict__.update(n.__dict__); done += [f'fly {f}', f'altar {k}']
            STEPS.append(f'fly {f} ; altar {k}')
        except Dead as e:
            print('   altar failed:', e)
    # the Magic Elixir: drink it in this pair if the real save no longer holds it
    if g.elixir > vb[12 + 9]:
        try: apply(['elixir'])
        except Dead as e: print('   elixir failed:', e)
    # finally go where the real save stands (floor only)
    if vb[4] != g.f:
        try: apply(goto(g, vb[4]))
        except Dead: pass
    real = f'HP{vb[0]:5d} A{vb[1]} D{vb[2]} G{vb[3]:4d} Y{vb[8]} B{vb[10]} R{vb[9]}'
    gap = f'dHP {g.hp - vb[0]:+d} dA {g.a - vb[1]:+d} dD {g.d - vb[2]:+d} dG {g.g - vb[3]:+d} dY {g.y - vb[8]:+d}'
    print(f'{os.path.basename(pb)[:44]:44s} model {g.st()} | real {real} | {gap}')
    return done


def main():
    paths = sys.argv[1:]
    altar = [x for x in os.environ.get('ALTAR', '').split(',') if x]
    g = model.G(os.environ.get('START', paths[0])); g.out = []; solve2.closure(g)   # START: replay from another save
    route = []
    for pa, pb in zip(paths, paths[1:]):
        route.append(' ; '.join(replay_pair(g, pa, pb, altar)))
    if os.environ.get('ROUTE'):
        with open(os.environ['ROUTE'], 'w') as fh:
            body = STEPS if os.environ.get('SPLIT') else route          # SPLIT=1: one action per line (for polish.py)
            fh.write(f'REPLAY of the real run from {os.path.basename(paths[0])}\n-\n' + '\n'.join(body) + '\n')


if __name__ == '__main__':
    main()
