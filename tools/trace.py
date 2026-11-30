import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import polish as P
from sim import Dead
g = P.make_start(sys.argv[1]); route = P.load(sys.argv[2]); n0 = int(sys.argv[3]) if len(sys.argv) > 3 else 999
for i, mac in enumerate(route[:n0]):
    n = g.clone(); n.out = []
    try:
        n.run(mac.split(' ; ')); P.S.closure(n)
    except Dead as e:
        print('\n'.join(n.out)); print('FAIL macro', i, mac, '->', e); break
    print(f'--- [{i}] {mac}'); print('\n'.join(n.out)); g = n
