"""Beam search over macro moves for floors 41-47 using sim.py (exact map simulation).
usage: python -I search41.py START.dat [beam] [prefix-file]
env W="top=400,y=200,..." to change the value weights, STAFF=n warp staff charges.
"""
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import sim

MAC = {
 'to45':   'fly 43\nopen 8,1\nup',
 'to46':   'fly 45\nup',
 'to47':   'fly 46\nopen 3,11\nopen 5,11\nopen 8,11\nup',
 'F42BL1': 'fly 42\nopen 6,1\nkill 8,3\ngo 9,3\ngo 9,2',
 'F42BL2': 'fly 42\ngo 9,1\nkill 10,1\ngo 11,1\ngo 11,2\ngo 11,3',
 'F42BR':  'fly 42\ngo 7,10\ngo 8,10\nkill 8,9\ngo 10,9\ngo 10,10\ngo 10,11\ngo 11,11\ngo 11,10\ngo 11,9',
 'F41doors': 'fly 41\nopen 9,6\nopen 8,6\nopen 7,6',
 'F45room': 'fly 45\nopen 2,6\nopen 6,6\nkill 7,7\ngo 7,11',
 'F45pot':  'fly 45\nopen 9,11\ngo 11,11',
 'F45BC':   'fly 45\nopen 7,4\nopen 6,1\ngo 5,1\ngo 5,2',
 'F45RC':   'fly 45\nopen 4,1\ngo 3,1\ngo 3,2',
 'F46MK':   'fly 46\nopen 3,11\nopen 5,11\nopen 8,11\nopen 11,9\nopen 11,6\nkill 11,4\nkill 11,2\nkill 10,1\nkill 8,1\nkill 6,1\nkill 6,3\nkill 6,5\nkill 8,5\nkill 9,4\ngo 8,3',
 'F46L':    'fly 46\nopen 1,3\nkill 1,2\ngo 2,1\ngo 3,1',
 'alt_life': 'fly 46\nopen 1,9\ngo 1,8\naltar life',
 'alt_atk':  'fly 46\nopen 1,9\ngo 1,8\naltar atk',
 'alt_def':  'fly 46\nopen 1,9\ngo 1,8\naltar def',
 'buy12':   'buy12 1',
 'MK45':    'fly 45\nmagickey',
 'MK47':    'fly 47\nmagickey',
 'F47mid':  'fly 47\nopen 11,7\ngo 10,6\ngo 10,4',
 'F47upL':  'fly 47\nopen 11,3\nkill 9,1\nup',
 'F47right': 'fly 47\nkill 9,8\nopen 7,11\nkill 6,11\ngo 6,8',
 'F47top':  'fly 47\nopen 4,8\nkill 3,9\ngo 3,11\ngo 2,11\ngo 1,11',
 'F47topL': 'fly 47\nopen 1,7\nopen 1,3\nup',
 'F45life': 'fly 45;open 2,6;open 6,6;kill 7,7;open 5,11;kill 4,11;go 3,10;buy45',
 'F48cross': 'fly 48;kill 5,11;go 4,5;kill 5,3;kill 7,1;kill 9,1;up',
 'F48serg': 'fly 48;kill 5,11;go 4,9;kill 3,9;go 4,7;kill 3,7',
 'F48mid':  'fly 48;kill 5,11;open 6,4;kill 7,4;go 8,3;go 8,5',
 'F48pots': 'fly 48;kill 5,11;open 2,11;go 1,10;go 1,9;go 1,8;go 1,7',
 'F47inB':  'fly 47\nopen 6,2\nopen 8,4\ngo 8,5\ngo 8,6\ngo 7,5\ngo 7,6',
}
AREA41 = {
 'R':  'open 6,7\nkill 7,8\nopen 8,8\ngo 9,9\ngo 10,8\ngo 10,9\ngo 11,9\ngo 11,8',
 'RB': 'open 6,7\nkill 5,9\nopen 4,9\ngo 1,8',
 'RP': 'open 6,7\nkill 6,11\nopen 8,11\nopen 9,11\nopen 10,11\ngo 11,11',
 'L':  'open 6,5\nkill 7,4\nopen 8,4\ngo 9,3\ngo 10,3\ngo 10,4\ngo 11,3\ngo 11,4',
 'LP': 'open 6,5\nkill 6,1\nopen 8,1\nopen 9,1\nopen 10,1\ngo 11,1',
 'LB': 'open 6,5\nkill 5,3\nopen 4,3\ngo 1,4',
}
for k, v in AREA41.items():
    MAC['F41' + k] = 'fly 41\n' + v
    MAC['F41' + k + '_top'] = 'fly 40\nfly 41\n' + v
REPEAT = {'alt_life', 'alt_atk', 'alt_def', 'buy12'}
W = dict(hp=1, y=220, b=700, a=70, d=45, g=0.35, mk=1300, top=2500)
for kv in os.environ.get('W', '').split(','):
    if '=' in kv: k, v = kv.split('='); W[k] = float(v)
def val(g):
    return g.hp + W['y'] * g.y + W['b'] * g.b + W['a'] * g.a + W['d'] * g.d + W['g'] * g.g + W['mk'] * g.magickey + W['top'] * g.top

def main():
    start = sim.G(sys.argv[1]); start.staff = int(os.environ.get('STAFF', '0'))
    BEAM = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    if len(sys.argv) > 3: start.run(open(sys.argv[3]).read().splitlines())
    beam = [(start, ())]; best = {}
    seen = set()
    for depth in range(40):
        nxt = []
        for g, hist in beam:
            done = set(h.replace('_top', '') for h in hist if h not in REPEAT)
            for name, txt in MAC.items():
                base = name.replace('_top', '')
                if base in done: continue
                if name in REPEAT and hist.count(name) >= 3: continue
                n = g.clone()
                try: n.run(txt.replace(';', chr(10)).splitlines())
                except sim.Dead: continue
                h2 = hist + (name,)
                key = (frozenset(x.replace('_top', '') for x in h2 if x not in REPEAT), tuple(sorted(x for x in h2 if x in REPEAT)), n.f)
                if key in seen: continue
                seen.add(key)
                nxt.append((val(n), n, h2))
        if not nxt: break
        nxt.sort(key=lambda t: -t[0])
        beam = [(n, h) for v, n, h in nxt[:BEAM]]
        for v, n, h in nxt[:BEAM]:
            t = n.top
            if t not in best or v > best[t][0]: best[t] = (v, n, h)
    for t in sorted(best):
        v, n, h = best[t]
        print(f'top {t}: value {v:.0f}  {n.st()}  MK{n.magickey}\n   ' + ' -> '.join(h))

if __name__ == '__main__': main()
