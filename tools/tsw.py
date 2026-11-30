"""TSW helper: monster table from TSW.exe, battle calc, save reader, per-floor route planner.
usage: python -I tsw.py calc HP ATK DEF
       python -I tsw.py stats [slot]
       python -I tsw.py plan SLOT FLOORS [HP,ATK,DEF] [first_unvisited_floor]
       python -I tsw.py grid SLOT FLOOR"""
import struct, sys, heapq, os, glob
EXE = r"C:\Program Files (x86)\Tower of the Sorcerer\TSW.exe"
SAVES = os.path.expandvars(r"%LOCALAPPDATA%\VirtualStore\Program Files (x86)\Tower of the Sorcerer\Savedat")
d = open(EXE, 'rb').read()
NAMES = []; i = 0x12572b
while True:
    n = d[i]; s = d[i+1:i+1+n]
    if n == 0 or any(c < 32 or c > 126 for c in s): break
    NAMES.append(s.decode()); i += 1 + n
    if d[i] == 6: i += 1
M = {nm: struct.unpack('<4i', d[0x88d10+16*k:0x88d10+16*k+16]) for k, nm in enumerate(NAMES)}
MON = {0x3d:'Green Slime',0x3f:'Red Slime',0x41:'Big Slime',0x43:'Bat',0x45:'Priest',0x47:'Superion Priest',
       0x49:'Gate-Keeper C',0x4b:'Gate-Keeper B',0x4d:'Skeleton C',0x4f:'Skeleton B',0x51:'Skeleton A',0x53:'Big Bat',
       0x55:'Zombie',0x57:'Zombie Knight',0x59:'Rock',0x5d:'The Magic Sergeant',0x5f:'Vampire',
       0x85:'Golden Knight',0x87:'Knight',0x89:'Swordsman',0x8b:'Soldier',0x8d:'Ghost Soldier',0x8f:'Slime Man',
       0x91:'Great Magic Master',0x93:'Vampire Bat',0x95:'SlimeLord',0x97:'Magician A',0x99:'Magician B',0x9b:'Dark Knight',0x9d:'Gate-Keeper A'}
ITEM = {0x0a:"HIDDEN?",0x0b:'UPSTAIRS',0x1d:'Ykey',0x1e:'Rkey',0x1f:'Bkey',0x20:'RedPot',0x21:'BluePot',0x22:'RedCrys',0x23:'BlueCrys',
        0x25:'Orb',0x26:'Orb2',0x27:'Cross',0x29:'Mattock',0x2a:'Item2a',0x2c:'Wing',0x30:'Item30',0x32:'LuckyGold',
        0x33:'Sword33',0x34:'Sword34',0x35:'Sword35',0x36:'Sword36',0x37:'Sword37',0x38:'Shield38',0x39:'Shield39',
        0x3a:'Shield3a',0x3b:'Shield3b',0x3c:'Shield3c',0x13:'Merchant',0x19:'OldMan',0x15:'Thief',0x0f:'Altar',0x10:'Altar',0x11:'Altar'}
WALL = {8, 5, 4, 3, 0x0d}   # 9 = secret wall (passable); 0d lava

def fight(hp, atk, dfn, m):
    mh, ma, md, g = m
    if atk <= md: return None
    return (-(-mh // (atk - md)) - 1) * max(0, ma - dfn), g

def load(slot):
    p = os.path.join(SAVES, f'save{slot}.dat') if slot is not None else max(glob.glob(os.path.join(SAVES, 'save*.dat')), key=os.path.getmtime)
    b = open(p, 'rb').read()
    return b, struct.unpack('<171i', b[6273:6273+684])

def floor(b, f): return b[2+f*123:2+f*123+121]

def plan(b, f, HP, ATK, DEF, fresh):
    t = floor(b, f)
    def cost(c):
        if c in WALL: return None
        if c == 1: return (0, 1, 0)
        if c == 2: return (0, 0, 1)
        if c in MON:
            r = fight(HP, ATK, DEF, M[MON[c]]); return None if r is None else (r[0], 0, 0)
        return (0, 0, 0)
    src = [p for p in range(121) if t[p] in ((0x0c,) if fresh else (0x0b, 0x0c))]
    dist = {}; pq = [(0, (0, 0, 0), s, []) for s in src]; heapq.heapify(pq)
    while pq:
        w, c3, p, path = heapq.heappop(pq)
        if p in dist: continue
        dist[p] = (c3, path)
        r, c = divmod(p, 11)
        for q, ok in ((p-11, r > 0), (p+11, r < 10), (p-1, c > 0), (p+1, c < 10)):
            if not ok or q in dist: continue
            k = cost(t[q])
            if k is None: continue
            n = tuple(a+b_ for a, b_ in zip(c3, k))
            lab = MON.get(t[q], {1:'Ydoor', 2:'Bdoor'}.get(t[q]))
            obs = path + ([f'{lab}@{q//11+1},{q%11+1}({k[0]})' if t[q] in MON else f'{lab}@{q//11+1},{q%11+1}'] if k != (0,0,0) or t[q] in MON else [])
            heapq.heappush(pq, (n[0] + 40*n[1] + 150*n[2], n, q, obs))
    print(f'== Floor {f}  (stats {HP}/{ATK}/{DEF})')
    for p in range(121):
        if t[p] in ITEM:
            if p in dist:
                (h, y, bl), path = dist[p]
                print(f'  {ITEM[t[p]]:9s} r{p//11+1},c{p%11+1}: {h:5d}HP {y}Y {bl}B via {", ".join(path) or "-"}')
            else: print(f'  {ITEM[t[p]]:9s} r{p//11+1},c{p%11+1}: unreachable')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'calc':
        hp, atk, dfn = map(int, a[1:4])
        for nm, m in M.items():
            r = fight(hp, atk, dfn, m)
            print(f"{nm:26s} " + ('CAN NOT HIT' if r is None else f"lose {r[0]} HP{'  <-- DEATH' if r[0] >= hp else ''} (+{r[1]}g)"))
    elif a[0] == 'stats':
        b, v = load(a[1] if len(a) > 1 else None)
        print(f'HP {v[0]} ATK {v[1]} DEF {v[2]} gold {v[3]} floor {v[4]} Ykeys {v[8]} Rkeys {v[9]} Bkeys {v[10]} altar_uses {v[11]}')
    elif a[0] == 'plan':
        b, v = load(a[1])
        hp, atk, dfn = map(int, a[3].split(',')) if len(a) > 3 and a[3] != '-' else v[:3]
        fresh_from = int(a[4]) if len(a) > 4 else 99
        for f in map(int, a[2].split(',')): plan(b, f, hp, atk, dfn, f >= fresh_from)
    elif a[0] == 'grid':
        b, v = load(a[1]); t = floor(b, int(a[2]))
        for y in range(11): print(' '.join(('%-4s' % (MON.get(t[y*11+x], ITEM.get(t[y*11+x], '%02x' % t[y*11+x]))[:4])) for x in range(11)))
