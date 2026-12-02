"""Route polisher: local search over the ORDER of a solver route's macros (exact simulation of every candidate).

usage: python -I polish.py START.dat ROUTE.txt [from_floor] [rounds]
  ROUTE.txt = a solve2/solve3 output (lines after the 2 header lines, up to '--- log ---'; macros joined by ' ; ')
  from_floor: only macros at/after the first one that reaches this top floor are changed (default 41)
env  FLAGS=..., STAFF=n, LIFE45=..., OBJ=val|hpg (objective), OUT=file (default ROUTE_polished.txt)
Moves tried each round (first improvement is kept, repeat until no move helps):
  * move one macro up to 8 places earlier/later      * swap neighbours      * delete a macro
  * insert 'kill R,C' of a Magician / Magic Sergeant (pre-killing a toll or halving source) before a macro
  * split a macro (commands separated) so later moves can interleave its parts
Objective: solve2.val of the final state (OBJ=hpg: HP + 2*gold + 300*keys); a candidate must survive the whole route.
"""
import os, sys, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import model, sim, solve2 as S
from sim import Dead, MON

TOLL = {x for x, n in MON.items() if n in ('Magician A', 'Magician B', 'The Magic Sergeant')}

def load(path):
    txt = open(path).read().split('--- log ---')[0].splitlines()
    return [l.strip() for l in txt[2:] if l.strip()]

def make_start(save):
    g = model.G(save); g.staff = int(os.environ.get('STAFF', '0'))
    for fl in os.environ.get('FLAGS', '').split(','):
        if fl: g.flags.add(fl)
    g.out = []; S.closure(g); g.prelog = list(g.out); g.out = []; return g

FAILST = {}
def done_cmds(route, i):   # real commands (not 'fly' prefixes) completed before macro i
    return sum(sum(1 for c in m.split(' ; ') if not c.startswith('fly')) for m in route[:i])
def sim_route(start, route, k=0, prev=None):
    """returns (final state, list of states before each macro) or (None, failing index); k>0 reuses prev[:k]
    (on failure FAILST['states'] holds the states before each macro up to the failing one)"""
    if k and prev: g = prev[k]; states = list(prev[:k])
    else: g = start.clone(); g.out = []; states = []; k = 0
    for i, mac in enumerate(route[k:], k):
        states.append(g)
        n = g.clone(); n.out = []
        try:
            n.run(mac.split(' ; ')); S.closure(n)
        except Dead:
            FAILST['states'] = states; return None, i
        g = n
    return g, states

REF = []
def obj(g):
    if g is None: return -1e18
    if os.environ.get('OBJ') == 'same':   # HP, but every tile must end as in the original route (pure reordering)
        if not REF: REF.append([bytes(m) for m in g.maps])
        diff = sum(1 for f in range(1, 50) for a, b in zip(REF[0][f], g.maps[f]) if a != b and not (a in (6, 9) and b in (6, 9)))
        return g.hp + 0.5 * g.g + 300 * g.y + 800 * g.b + 50 * (g.a + g.d) - 5000 * diff
    if os.environ.get('OBJ') == 'hp':   # final HP; gold only as tie-break; must keep the F49 red door progress
        return g.hp + 0.01 * g.g + 300 * g.y + 50 * (g.a + g.d) + 2000 * g.top + 20000 * (g.maps[49][10 * 11 + 2] != 3)
    if os.environ.get('OBJ') == 'score':  # the game's final score (HP + ATK + DEF + keys); the ending must be reached
        return g.hp + g.a + g.d + 0.001 * g.g + 1e6 * ('ending' in g.flags)
    if os.environ.get('OBJ', 'val') == 'hpg': return g.hp + 2 * g.g + 300 * g.y + 800 * g.b + 50 * (g.a + g.d) + 2000 * g.top
    return S.val(g)

def floor_of(mac, cur):
    w = mac.split(' ; ')[0].split()
    return int(w[1]) if w[0] == 'fly' else cur

def candidates(route, states, lo):
    n = len(route)
    for i in range(lo, n):                                       # split
        parts = route[i].split(' ; ')
        if len(parts) > 2:
            fl = parts[0] if parts[0].startswith('fly') else None
            body = parts[1:] if fl else parts
            for k in range(1, len(body)):
                a = ([fl] if fl else []) + body[:k]; b = ([fl] if fl else []) + body[k:]
                yield 'split', i, route[:i] + [' ; '.join(a), ' ; '.join(b)] + route[i + 1:]
    for i in range(lo, n):                                       # pre-kill toll sources
        g = states[i]
        if g is None: continue
        for f in sorted({states[i].f, floor_of(route[i], states[i].f)}):
            if f < 41: continue
            for p, x in enumerate(g.maps[f]):
                if x in TOLL:
                    mac = (f'fly {f} ; ' if f != g.f else '') + f'kill {p // 11 + 1},{p % 11 + 1}'
                    yield 'prekill', i, route[:i] + [mac] + route[i:]
    for i in range(lo, n):                                       # move
        for j in range(max(lo, i - 8), min(n, i + 9)):
            if j == i: continue
            r = route[:i] + route[i + 1:]; r.insert(j, route[i])
            yield 'move', min(i, j), r
    for i in range(lo, n):                                       # delete
        yield 'delete', i, route[:i] + route[i + 1:]

def main():
    start = make_start(sys.argv[1]); route = load(sys.argv[2])
    from_floor = int(sys.argv[3]) if len(sys.argv) > 3 else 41
    rounds = int(sys.argv[4]) if len(sys.argv) > 4 else 50
    out = os.environ.get('OUT', sys.argv[2].replace('.txt', '_polished.txt'))
    best, states = sim_route(start, route)
    while best is None:                       # REPAIR: route dies -> accept any change that survives further
        fail = states; states = FAILST['states'] + [None] * (len(route) - len(FAILST['states']))
        print(f'REPAIR: route fails at macro {fail}: {route[fail]}', flush=True)
        lo = max(0, fail - 25); fixed = None
        for kind, k, r in candidates(route, states, lo):
            if k > fail: continue
            g, st = sim_route(start, r, min(k, fail))
            if g is not None: fixed = (kind, r, g, st); break
            if done_cmds(r, st) > done_cmds(route, fail): fixed = (kind, r, None, st); break
        if not fixed: sys.exit('no repair found')
        kind, route, best, states = fixed
        print(f'  repaired by {kind}', flush=True)
    lo = next((i for i, s in enumerate(states) if s.top >= from_floor), len(route))
    print(f'start: {best.st()} top{best.top} obj {obj(best):.0f}; polishing macros {lo}..{len(route) - 1}', flush=True)
    t0 = time.time()
    for rd in range(rounds):
        cur = obj(best); found = None; tried = 0
        for kind, k, r in candidates(route, states, lo):
            tried += 1
            g, st = sim_route(start, r, k, states)
            if g is not None and obj(g) > cur + 1e-6:
                found = (kind, r, g, st); break
        if not found:
            print(f'round {rd}: no improving move ({tried} tried) - local optimum', flush=True); break
        kind, route, best, states = found
        print(f'round {rd} {time.time() - t0:.0f}s {kind}: {best.st()} top{best.top} obj {obj(best):.0f} ({tried} tried)', flush=True)
        write(out, start, route, best)
    write(out, start, route, best)
    print('final:', best.st(), 'top', best.top, '->', out)

def write(out, start, route, best):
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(f'polished from {os.path.basename(sys.argv[2])}\nbest: {best.st()} top{best.top} staff{best.staff}\n')
        fh.write('\n'.join(route) + '\n\n--- log ---\n')
        g = start.clone(); g.out = list(getattr(start, 'prelog', []))
        for mac in route: g.run(mac.split(' ; ')); S.closure(g)
        fh.write('\n'.join(g.out))

if __name__ == '__main__': main()
