"""TSW route simulator on real save maps (any floor), with Magician tolls and Sergeant halving.

usage: python -I sim.py SAVE.dat ROUTE.txt [-q]
Route lines (coordinates are (row,col) 1-based, '#' = comment):
  go R,C        walk to square (cheapest path: magic tolls / halving avoided when possible)
  kill R,C      walk next to the monster (cheapest) and fight it (you stay where you were)
  open R,C      walk next to the door and open it
  up | down     walk to this floor's up/down stairs and take them
  fly F         (must be standing next to a staircase) Orb of Flying to floor F
  warp          Warp Staff: (r,c) -> (12-r,12-c)
  altar life|atk|def      (must be next to an altar)
  buy12 N       F12 merchant: N yellow keys for 1000 gold each
  sell28 N      F28 merchant: sell N yellow keys for 100 each
  set KEY=VAL   override (hp, a, d, g, y, b, r, staff, altar)
  assert hp>N   sanity check
Model: magician A hits 200 / B hits 100 when you ENTER a square orthogonally next to it.
Entering a square with Magic Sergeants on both sides (left+right or up+down) halves HP.
Items are picked up when stepped on. Event tiles (07) and hidden walls (0a) are treated as walls.
Potions/crystals: F41+ red 250 / blue 1000 / crystal 5; F31-40 200/800/4; F21-30 150/600/3; F11-20 100/400/2; F1-10 50/200/1.
"""
import struct, sys, os, heapq
D = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D, 'tsw.py')).read().split("if __name__")[0])

MAGIC = {0x97: 200, 0x99: 100}
SERG = 0x5d
FREE = {0x06, 0x09}
SWORD = {0x33: 10, 0x34: 20, 0x35: 40, 0x36: 50, 0x37: 100}
SHIELD = {0x38: 10, 0x39: 20, 0x3a: 40, 0x3b: 50, 0x3c: 100}
SPECIAL = {0x24: 'Orb of the Hero', 0x25: 'Orb of Wisdom', 0x26: 'Orb of Flying',   # 0x26 = Flying (readme: F1 behind Skeleton B)
           0x27: 'Cross', 0x28: 'Magic Elixir',
           0x29: 'Magic Mattock', 0x2a: 'Destructible Ball', 0x2b: 'Warp Staff', 0x2c: 'Wing to fly up',
           0x2d: 'Wing to fly down', 0x2e: 'Dragon Slayer', 0x2f: 'Snow Crystal', 0x30: 'Magic Key',
           0x31: 'Super Magic Mattock', 0x32: 'Lucky Gold'}
ALTAR = {0x0f, 0x10, 0x11}

def tier(f): return 1 if f <= 10 else 2 if f <= 20 else 3 if f <= 30 else 4 if f <= 40 else 5
def potv(f): return {1: (50, 200), 2: (100, 400), 3: (150, 600), 4: (200, 800), 5: (250, 1000)}[tier(f)]

class Dead(Exception): pass

class G:
    def __init__(s, path):
        b = open(path, 'rb').read()
        s.maps = [bytearray(b[2 + f * 123:2 + f * 123 + 121]) for f in range(51)]
        v = struct.unpack('<171i', b[6273:6273 + 684])
        s.hp, s.a, s.d, s.g, s.f = v[0], v[1], v[2], v[3], v[4]
        s.p = v[7] * 11 + v[6]
        s.y, s.r, s.b, s.altar = v[8], v[9], v[10], v[11]
        s.staff = 0; s.items = []; s.out = []; s.magickey = 0; s.top = v[5]
        s.inv = v[12:60]; s.cross = v[12 + 8] > 0     # inventory slot 8 = Cross (doubles ATK vs Zombies/Vampires)
    def clone(s):
        n = type(s).__new__(type(s)); n.__dict__.update(s.__dict__)
        n.maps = [bytearray(x) for x in s.maps]; n.items = list(s.items); n.out = []
        return n
    def st(s): return f'HP{s.hp:5d} A{s.a} D{s.d} G{s.g:4d} Y{s.y} B{s.b} R{s.r}'
    def log(s, t): s.out.append(f'F{s.f:<2d} {t:52s} {s.st()}')
    def m(s): return s.maps[s.f]

    # ---- geometry
    @staticmethod
    def nb(p):
        r, c = divmod(p, 11)
        if r > 0: yield p - 11
        if r < 10: yield p + 11
        if c > 0: yield p - 1
        if c < 10: yield p + 1
    def passable(s, q):
        x = s.m()[q]
        return x in FREE or x in (0x1d, 0x1e, 0x1f, 0x20, 0x21, 0x22, 0x23) or x in SWORD or x in SHIELD or x in SPECIAL
    def magic(s, q):
        if getattr(s, 'immune', 0): return 0
        m = s.m(); return sum(MAGIC.get(m[n], 0) for n in s.nb(q))
    def halving(s, q):
        if getattr(s, 'immune', 0) >= 2: return False
        m = s.m(); r, c = divmod(q, 11)
        lr = c > 0 and c < 10 and m[q - 1] == SERG and m[q + 1] == SERG
        ud = r > 0 and r < 10 and m[q - 11] == SERG and m[q + 11] == SERG
        return lr or ud
    def stepcost(s, q, hp):
        return s.magic(q) + (hp // 2 + 1 if s.halving(q) else 0)
    def path(s, targets):
        """cheapest path from s.p to any of targets (set of squares, must be passable)."""
        dist = {s.p: (0, 0)}; prev = {}; pq = [(0, 0, s.p)]
        while pq:
            c, n, p = heapq.heappop(pq)
            if (c, n) != dist[p]: continue
            if p in targets:
                out = []
                while p != s.p: out.append(p); p = prev[p]
                return out[::-1]
            for q in s.nb(p):
                if not s.passable(q): continue
                k = (c + s.stepcost(q, s.hp), n + 1)
                if q not in dist or k < dist[q]: dist[q] = k; prev[q] = p; heapq.heappush(pq, (k[0], k[1], q))
        return None
    def walk(s, targets, what):
        if s.p in targets: return
        pth = s.path(targets)
        if pth is None: raise Dead(f'no path to {what}')
        for q in pth: s.enter(q)
    def enter(s, q):
        mg = s.magic(q)
        if mg: s.hp -= mg; s.log(f'  magic hit at {pos(q)} -{mg}')
        if s.halving(q): s.hp -= s.hp - s.hp // 2; s.log(f'  HALVED at {pos(q)}')
        if s.hp <= 0: raise Dead(f'killed by magic at {pos(q)}')
        s.p = q; s.pick(q)
        s.trap(q)
    def pick(s, q):
        m = s.m(); x = m[q]; rp, bp = potv(s.f); t = tier(s.f)
        e = None
        if x == 0x1d: s.y += 1; e = 'Ykey'
        elif x == 0x1e: s.r += 1; e = 'Rkey'
        elif x == 0x1f: s.b += 1; e = 'Bkey'
        elif x == 0x20: s.hp += rp; e = f'red potion +{rp}'
        elif x == 0x21: s.hp += bp; e = f'blue potion +{bp}'
        elif x == 0x22: s.a += t; e = f'red crystal +{t}'
        elif x == 0x23: s.d += t; e = f'blue crystal +{t}'
        elif x in SWORD: s.a += SWORD[x]; e = f'SWORD +{SWORD[x]}'
        elif x in SHIELD: s.d += SHIELD[x]; e = f'SHIELD +{SHIELD[x]}'
        elif x in SPECIAL:
            s.items.append(SPECIAL[x]); e = SPECIAL[x]
            if x == 0x30: s.magickey += 1
            if x == 0x2b: s.staff += 3
            if x == 0x27: s.cross = True
        if e: m[q] = 6; s.log(f'  take {e} {pos(q)}')
    def trap(s, q):
        m = s.m()
        # F43 shield trap: entering (1,8) with the Sergeant at (1,9) -> he flees to (1,11), walls (1,7),(1,10)
        if s.f == 43 and q == 7 and m[8] == SERG:
            m[8] = 6; m[10] = SERG; m[6] = 8; m[9] = 8; s.log('  !! F43 trap: Sergeant flees, walls close (1,7),(1,10)')

    # ---- actions
    def adj_targets(s, p):
        return {q for q in s.nb(p) if s.passable(q)}
    def retreat(s, p):
        # Magicians (A/B) step straight away from you when attacked, while the square behind them is empty
        # floor; you follow and take the magic hit again. Seen 2026-11-30 F47 (9,1)->(2,1): 8x200 + 492.
        m = s.m()
        while True:
            d = p - s.p; n = p + d
            if not (0 <= n < 121) or (abs(d) == 1 and n // 11 != p // 11) or m[n] != 0x06: return p
            m[n] = m[p]; m[p] = 6; s.log(f'  {MON[m[n]]} retreats {pos(p)} -> {pos(n)}')
            s.enter(p); p = n
    def fight(s, p):
        x = s.m()[p]
        if x not in MON: raise Dead(f'no monster at {pos(p)}')
        if x == 0x97 and s.f == 47 and not getattr(s, 'noretreat', 0):   # retreat seen only on F47 (9,1); F46 MagB (9,4) and F41 MagA (2,2) did not
            best = None
            for q in sorted(s.adj_targets(p) | ({s.p} if p in set(s.nb(s.p)) else set())):
                c = s.clone(); c.noretreat = 0
                try:
                    c.walk({q}, 'x'); pp = c.retreat(p); c.noretreat = 1; c.fight(pp)
                except Dead: continue
                if best is None or c.hp > best[0]: best = (c.hp, q)
            if best is None: raise Dead(f'cannot kill {MON[x]} {pos(p)}')
            s.walk({best[1]}, f'monster {pos(p)}'); p = s.retreat(p)
            s.noretreat = 1
            try: return s.fight(p)
            finally: s.noretreat = 0
        s.walk(s.adj_targets(p) | ({s.p} if p in set(s.nb(s.p)) else set()), f'monster {pos(p)}')
        mh, ma, md, g = M[MON[x]]
        a = s.a * (2 if s.cross and MON[x] in ('Zombie', 'Zombie Knight', 'Vampire') else 1)
        if a <= md: raise Dead(f'cannot hurt {MON[x]} {pos(p)}')
        dmg = (-(-mh // (a - md)) - 1) * max(0, ma - s.d)
        if dmg >= s.hp: raise Dead(f'{MON[x]} {pos(p)} costs {dmg} >= HP {s.hp}')
        s.hp -= dmg; s.g += g * getattr(s, 'gmul', 1); s.m()[p] = 6
        s.log(f'kill {MON[x]} {pos(p)} -{dmg} +{g}g')
    def opendoor(s, p):
        x = s.m()[p]
        if x in FREE: return
        if x not in (1, 2, 3): raise Dead(f'no door at {pos(p)} (tile {x:02x})')
        s.walk(s.adj_targets(p) | ({s.p} if p in set(s.nb(s.p)) else set()), f'door {pos(p)}')
        k = 'yrb'[[1, 3, 2].index(x)] if False else {1: 'y', 2: 'b', 3: 'r'}[x]
        if getattr(s, k) <= 0: raise Dead(f'no {k} key for door {pos(p)}')
        setattr(s, k, getattr(s, k) - 1); s.m()[p] = 6
        s.log(f'open {"yellow" if x == 1 else "blue" if x == 2 else "red"} door {pos(p)}')
    def stairs(s, code):
        m = s.m(); sp = [p for p in range(121) if m[p] == code]
        if not sp: raise Dead('no such stairs')
        t = set()
        for p in sp: t |= s.adj_targets(p)
        s.walk(t, 'stairs')
        return sp[0]
    def arrive(s, f, code):
        s.f = f; m = s.m(); sp = [p for p in range(121) if m[p] == code][0]
        cand = [q for q in s.nb(sp) if s.passable(q)]
        s.p = cand[0]
    def run(s, lines, quiet=False):
        for ln in lines:
            ln = ln.split('#')[0].strip()
            if not ln: continue
            w = ln.split(); cmd = w[0]
            rc = lambda t: (int(t.split(',')[0]) - 1) * 11 + int(t.split(',')[1]) - 1
            if cmd == 'go':
                q = rc(w[1]); s.walk({q}, pos(q)); s.log(f'at {pos(q)}')
            elif cmd == 'kill': s.fight(rc(w[1]))
            elif cmd == 'open': s.opendoor(rc(w[1]))
            elif cmd == 'up':
                s.stairs(0x0b); s.arrive(s.f + 1 if s.f != 43 else 45, 0x0c); s.top = max(s.top, s.f); s.log(f'== up, arrive {pos(s.p)}')
            elif cmd == 'down': s.stairs(0x0c); s.arrive(s.f - 1 if s.f != 45 else 43, 0x0b); s.log(f'== down, arrive {pos(s.p)}')
            elif cmd == 'fly':
                f = int(w[1]); m = s.m()
                if f > s.top or f == 44: raise Dead(f'floor {f} not visited yet')
                if f == s.f: continue
                if not any(m[q] in (0x0b, 0x0c) for q in s.nb(s.p)):
                    t = set()
                    for p in range(121):
                        if m[p] in (0x0b, 0x0c): t |= s.adj_targets(p)
                    s.walk(t, 'stairs')
                s.arrive(f, 0x0c if f > s.f else 0x0b); s.log(f'== fly, arrive {pos(s.p)}')
            elif cmd == 'warp':
                if s.staff <= 0: raise Dead('no staff charge')
                r, c = divmod(s.p, 11); q = (10 - r) * 11 + (10 - c)
                if not s.m()[q] in FREE: raise Dead(f'warp target {pos(q)} blocked')
                s.staff -= 1; s.p = q; s.log(f'warp -> {pos(q)}')
            elif cmd == 'altar':
                pr = 20 + 10 * s.altar * (s.altar + 1)
                if s.g < pr: raise Dead(f'altar costs {pr}, have {s.g}')
                # F4 altar +2/+4, F12 +4/+8, F32 +8/+16, F46 +10/+20 (life is +100 x uses on every altar)
                ka = 2 if s.f <= 10 else 4 if s.f <= 20 else 8 if s.f <= 40 else 10
                s.g -= pr; s.altar += 1
                if w[1] == 'life': s.hp += 100 * s.altar
                elif w[1] == 'atk': s.a += ka
                else: s.d += 2 * ka
                s.log(f'altar {w[1]} (-{pr}g)')
            elif cmd == 'buy12':
                n = int(w[1])
                if s.g < 1000 * n: raise Dead('not enough gold')
                s.g -= 1000 * n; s.y += n; s.log(f'buy {n} yellow keys (F12)')
            elif cmd == 'buy45':
                if s.g < 1000: raise Dead('not enough gold')
                s.g -= 1000; s.hp += 2000; s.log('F45 merchant: life +2000 (ASSUMED offer)')
            elif cmd == 'buy39':
                if s.g < 2000: raise Dead('not enough gold')
                s.g -= 2000; s.b += 3; s.log('buy 3 blue keys (F39)')
            elif cmd == 'sell28':
                n = int(w[1]); s.y -= n; s.g += 100 * n; s.log(f'sell {n} keys (F28)')
            elif cmd == 'magickey':
                if s.magickey <= 0: raise Dead('no magic key')
                s.magickey -= 1; m = s.m(); n = sum(1 for x in m if x == 1)
                for q in range(121):
                    if m[q] == 1: m[q] = 6
                s.log(f'use Magic Key: {n} yellow doors open')
            elif cmd == 'set':
                k, v = w[1].split('='); setattr(s, k, int(v)); s.log(f'set {k}={v}')
            elif cmd == 'assert':
                if not eval(w[1], {}, {'hp': s.hp, 'y': s.y, 'b': s.b, 'g': s.g, 'a': s.a, 'd': s.d}):
                    raise Dead(f'assert failed: {w[1]}')
            else: raise Dead(f'bad command {ln}')

def pos(p): return f'({p // 11 + 1},{p % 11 + 1})'

if __name__ == '__main__':
    g = G(sys.argv[1]); g.staff = int(os.environ.get('STAFF', '0'))
    g.log(f'start at {pos(g.p)}')
    try:
        g.run(open(sys.argv[2]).read().splitlines())
        res = 'OK'
    except Dead as e:
        res = f'FAILED: {e}'
    q = '-q' in sys.argv
    for l in (g.out if not q else g.out[-3:]): print(l)
    print(res, '|', g.st(), '| items:', ', '.join(g.items) or '-')
