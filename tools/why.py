import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import polish as P
from sim import Dead
g = P.make_start(sys.argv[1]); route = P.load(sys.argv[2])
for i, mac in enumerate(route):
    n = g.clone(); n.out = []
    try:
        n.run(mac.split(' ; ')); P.S.closure(n)
    except Dead as e:
        print('FAIL macro', i, mac, '->', e); print('\n'.join(n.out[-6:])); print('state', g.f, g.p, g.hp, g.y, g.b); break
    g = n
else: print('ok', g.hp)
