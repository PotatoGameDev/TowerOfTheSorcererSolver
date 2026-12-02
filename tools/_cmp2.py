import os, sys, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import polish as P
from sim import MON
start, route, i0, i1, save = sys.argv[1:6]; i0, i1 = int(i0), int(i1)
g = P.make_start(start); R = P.load(route)[i0:i1]; R[0] = R[0].replace('up ; ', '', 1)
for mac in R:
    n = g.clone(); n.out = []; n.run(mac.split(' ; ')); P.S.closure(n); g = n
v = struct.unpack('<12i', open(save, 'rb').read()[6273:6273 + 48])
print('model', g.st()); print('real  HP', v[0], 'A', v[1], 'D', v[2], 'G', v[3], 'Y', v[8], 'R', v[9], 'B', v[10], 'floor', v[4])
b = open(save, 'rb').read(); real = [b[2 + f * 123:2 + f * 123 + 121] for f in range(51)]
NAME = {0x1d:'Ykey',0x1e:'Rkey',0x1f:'Bkey',0x20:'red potion',0x21:'blue potion',0x22:'red crystal',0x23:'blue crystal',1:'yellow door',2:'blue door',3:'red door',6:'floor',8:'wall',9:'secret',0x0b:'up',0x0c:'down'}
nm = lambda t: MON.get(t) or NAME.get(t) or hex(t)
for f in range(1, 51):
    for p in range(121):
        x, y = g.maps[f][p], real[f][p]
        if x != y: print(f'F{f} ({p//11+1},{p%11+1}): model {nm(x):14s} real {nm(y)}')
