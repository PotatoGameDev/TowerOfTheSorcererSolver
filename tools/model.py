"""Unified exact TSW model: sim.G (positions, Magician tolls, halving) + all scripted events known so far.

Extra route commands (on top of sim.py's):
  event R,C     step onto an event tile (07): F15 octopus cutscene (8,6), F33 sword trap (5,10), F38 shield trap (6,2)
  octo          F15: fight the Giant Octopus (walk next to it) -> Magic Mattock appears in its centre
  mattock R,C   use the Magic Mattock on wall R,C (standing next to it)
  talk2         F2: talk to merchant (4,11) + old man (7,11) after the prison is open (+1000g, +4 ATK, +2 DEF)
  shop NAME     NAME in: red12 keys12 sell28 m31 m38 m39 life45   (walks next to that merchant)
  boss40        F40: enter the boss room through the red door (8,6) (red key) or, if standing inside, touch it
  dk42          (placeholder) nothing
  lucky         F41 wing-down -> F1 -> floor 0 Lucky Gold (x2 gold from now on) -> back to F1 (next to its upstairs)
  wingup        use the Wing to fly up on F43 -> land on F44 on the same square
  ball R,C      walk to square R,C and use the Destructible Ball (kills the monsters on all 4 sides)
  smattock      use the Super Magic Mattock: every wall on this floor falls
  mirror41      F41: touch the hidden wall (2,10) -> a Magician A appears there (kill it for the Wing to fly down)
Late-game rules (from TSW.exe strings; unknowns are switches, env vars):
  Lucky Gold x2 gold. Sacred Shield (F44) = immune to magic: IMMUNE=2 (default) also blocks Sergeant halving, IMMUNE=1 only Magicians.
  Wing to fly down: `mirror41` (after the F41 Magician A (2,2) is dead) spawns a Magician A at (2,10); killing it
  puts the wing at (5,6), reachable only through (4,6) between the Sergeants (arrive from F40 to enter at the top).
  Gates (04) open when their guards die: F32 (9,2), F44 (8,6) <- GK A (9,5),(9,7). F48 (8,8): `event 1,1` summons a
  Magic Sergeant on (1,1); killing it opens the gate (all verified in play).
  Destructible Ball kills pay their base gold (not doubled by the Lucky Gold), as observed on F44.
  F45 life merchant +2000 HP / 1000g: LIFE45=once (default) | repeat. F47 Super Mattock 4000g (once).
Events applied automatically: F32 forced Golden Knight on first arrival, F2 prison gates when both Gate-Keeper B die
(+thief tunnel on F35), F39 riddle (doors (2,4)+(4,6) open -> Warp Staff 3 uses), F43 shield trap.
"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import sim
from sim import Dead, pos, MON, M

ROOT = os.path.dirname(D)
# F35 as it looks after the thief has dug his tunnel (taken from a real save)
F35T = bytearray(open(os.path.join(ROOT, 'data', 'f35_after_thief_tunnel.dat'), 'rb').read()[2 + 35 * 123:2 + 35 * 123 + 121])
AMBUSH = ['Golden Knight'] + ['Ghost Soldier'] * 3 + ['Soldier'] * 3 + ['Swordsman'] * 3 + ['Knight'] * 3
OCTO = set(range(0x61, 0x6a))
SHOPS = {  # name: (floor, merchant square, once)
    'red12': (12, 0, True), 'keys12': (12, 10, False), 'sell28': (28, 3 * 11 + 7, False),
    'm31': (31, 10 * 11 + 0, True), 'm38': (38, 1 * 11 + 4, True), 'm39': (39, 1 * 11 + 8, True),
    'life45': (45, 2 * 11 + 8, os.environ.get('LIFE45', 'once') == 'once'), 'mattock47': (47, 1 * 11 + 4, True)}
IMMUNE = int(os.environ.get('IMMUNE', '2'))
GATES = {44: ([7 * 11 + 5], [8 * 11 + 4, 8 * 11 + 6]), 32: ([8 * 11 + 1], [9 * 11 + 0, 9 * 11 + 2])}
# F48 gate (8,8): its keeper is a Magic Sergeant that appears when you touch the event square (1,1)
# (verified 2026-11-30; killing the 4 Sergeants, both Magicians or the Dark Knight does NOT open it) -> see after().
GATE48, EVENT48 = 7 * 11 + 7, 0
# F41 mirror event (verified): after the left Magician A (2,2) is dead, touching the hidden wall (2,10) spawns a
# Magician A there; killing it closes (6,5..7), opens (7,5),(7,7) and puts the Wing to fly down at (5,6).
MIRROR41, LEFT41 = 1 * 11 + 9, 1 * 11 + 1

def rc(t): return (int(t.split(',')[0]) - 1) * 11 + int(t.split(',')[1]) - 1

class G(sim.G):
    def __init__(s, path, used_shops=('m6', 'm7', 'm15')):
        super().__init__(path)
        s.flags = set(used_shops); s.mattock = 0
        s.gmul = 1; s.immune = 0; s.ball = 0; s.smattock = 0; s.wingup = 0; s.wingdown = 0
        # infer events that already happened in this save
        if 0x4b not in s.maps[2]: s.flags.add('prison')
        if s.maps[39][1 * 11 + 3] == 6 and s.maps[39][3 * 11 + 5] == 6: s.flags.add('staff')
        if s.maps[40][7 * 11 + 5] != 3: s.flags.add('boss40')
        if s.top >= 32: s.flags.add('gk32')
        if s.maps[0][5 * 11 + 5] != 0x32: s.gmul = 2
        if s.maps[46][7 * 11 + 2] != 0x30 and 1 in s.maps[41]: s.magickey = 1   # F46 Magic Key taken, not used yet
        if s.maps[37][4 * 11 + 4] != 0x2a and s.maps[44][8 * 11 + 4] in MON: s.ball = 1   # Ball taken, F44 not used yet
        if s.maps[44][5 * 11 + 5] != 0x3c: s.immune = IMMUNE   # Sacred Shield already taken
        if s.maps[48][EVENT48] != 7: s.flags.add('serg48')     # F48 event already touched
        if s.maps[41][MIRROR41] == 0x97: s.flags.add('mirror41')
        if s.maps[41][5 * 11 + 5] == 8: s.flags.update(('mirror41', 'wing41'))   # mirror event already finished
    def clone(s):
        n = super().clone(); n.flags = set(s.flags); return n
    def fcost(s, name, first=False):
        mh, ma, md, g = M[name]
        a = s.a * (2 if name in ('Zombie', 'Zombie Knight', 'Vampire') else 1)
        if a <= md: return None
        return (-(-mh // (a - md)) - (0 if first else 1)) * max(0, ma - s.d), g * s.gmul
    def pick(s, q):
        x = s.m()[q]
        if x == 0x29:
            s.mattock += 1; s.m()[q] = 6; s.log(f'  take Magic Mattock {pos(q)}'); return
        if x == 0x2a: s.ball += 1
        elif x == 0x2c: s.wingup += 1
        elif x == 0x2d: s.wingdown += 1
        elif x == 0x32: s.gmul = 2
        elif x == 0x3c: s.immune = IMMUNE
        super().pick(q)
    def trap(s, q):
        super().trap(q)
    def after(s):
        """automatic consequences after any action"""
        m2 = s.maps[2]
        if 'prison' not in s.flags and 0x4b not in m2:
            s.flags.add('prison')
            for p in range(121):
                if m2[p] in (4, 5): m2[p] = 6
            s.maps[35] = bytearray(F35T); s.log('  F2 prison opens -> thief digs the F35 tunnel')
        m39 = s.maps[39]
        if 'staff' not in s.flags and m39[1 * 11 + 3] == 6 and m39[3 * 11 + 5] == 6:
            s.flags.add('staff'); s.staff += 3; s.log('  F39 riddle solved -> Warp Staff (3 uses)')
        if s.f == 42 and s.maps[42][7 * 11 + 5] == 0x85:   # cutscene: Zeno kills the Golden Knight (no gold)
            s.maps[42][7 * 11 + 5] = 6; s.log('  F42 Zeno kills the Golden Knight')
        for f, (gates, guards) in GATES.items():
            m = s.maps[f]
            if all(m[q] not in MON for q in guards) and any(m[q] == 4 for q in gates):
                for q in gates: m[q] = 6
                s.log(f'  F{f} gate opens {", ".join(pos(q) for q in gates)}')
        m48 = s.maps[48]
        if 'serg48' in s.flags and m48[EVENT48] not in MON and m48[GATE48] == 4:
            m48[GATE48] = 6; s.log(f'  F48 gate opens {pos(GATE48)}')
        m41 = s.maps[41]
        if 'mirror41' in s.flags and 'wing41' not in s.flags and m41[MIRROR41] not in MON:
            s.flags.add('wing41')
            for c in (4, 5, 6): m41[5 * 11 + c] = 8
            m41[6 * 11 + 4] = 6; m41[6 * 11 + 6] = 6; m41[4 * 11 + 5] = 0x2d
            s.log('  F41 walls close (6,5..7); Wing to fly down appears at (5,6)')
        if 'wingdown' not in s.flags and 'Wing to fly down' in s.items:
            s.flags.add('wingdown'); s.wingdown += 1; s.log('  got Wing to fly down')
    def adj_of(s, p):
        return {q for q in s.nb(p) if s.passable(q)} | ({s.p} if p in set(s.nb(s.p)) else set())
    def run(s, lines, quiet=False):
        for ln in lines:
            ln = ln.split('#')[0].strip()
            if not ln: continue
            w = ln.split(); cmd = w[0]
            if cmd == 'event':
                q = rc(w[1]); m = s.m()
                if m[q] != 7: raise Dead(f'no event tile at {pos(q)}')
                s.walk(s.adj_of(q), f'event {pos(q)}')
                if s.f == 48 and q == EVENT48:          # touching it summons the gate's keeper on the square itself
                    m[q] = sim.SERG; s.flags.add('serg48'); s.log('event (1,1): a Magic Sergeant appears (gate keeper)')
                    s.after(); continue
                m[q] = 6; s.enter(q)
                if s.f == 33 and q == 4 * 11 + 9:      # sword trap: 2 Ghost Soldiers + 2 Soldiers forced
                    tot = 0
                    for p2 in (4 * 11 + 8, 4 * 11 + 10, 6 * 11 + 8, 6 * 11 + 10):
                        c = s.fcost(MON[m[p2]])
                        if c is None: raise Dead('cannot hurt trap monster')
                        tot += c[0]; s.g += c[1]; m[p2] = 6
                    s.hp -= tot; m[9 * 11 + 8] = 8
                    s.log(f'F33 sword trap: 2 Ghost Soldiers + 2 Soldiers -{tot}')
                    if s.hp <= 0: raise Dead('sword trap kills')
                elif s.f == 38 and q == 5 * 11 + 1:    # shield pocket closes
                    m[4 * 11 + 1] = 8; m[4 * 11 + 0] = 8; s.log('F38 shield trap: walls close (5,1),(5,2)')
                else: s.log(f'event {pos(q)}')
            elif cmd == 'lucky':
                if s.wingdown <= 0 or s.gmul > 1: raise Dead('lucky not possible')
                super().run(['fly 1'])
                s.wingdown -= 1; s.f = 0; s.log('== wing down to floor 0')
                s.walk({5 * 11 + 5}, 'Lucky Gold'); s.walk({1}, 'F0 stairs')
                s.f = 1; s.p = 1; s.log('== back to F1 (1,2)')
            elif cmd == 'wingup':
                if s.wingup <= 0 or s.f != 43: raise Dead('wingup not possible')
                if s.maps[44][s.p] not in sim.FREE: raise Dead(f'F44 {pos(s.p)} blocked')
                s.wingup -= 1; s.f = 44; s.log(f'== wing up to F44 {pos(s.p)}')
            elif cmd == 'ball':
                q = rc(w[1])
                if s.ball <= 0: raise Dead('no ball')
                s.walk({q}, 'ball square'); s.ball -= 1; m = s.m(); n = 0
                for p2 in s.nb(q):   # observed: the 2 F44 Gate-Keepers paid 400 = their base gold, not doubled
                    if m[p2] in MON: s.g += M[MON[m[p2]]][3]; m[p2] = 6; n += 1
                if not n: raise Dead('ball hits nothing')
                s.log(f'Destructible Ball at {pos(q)}: {n} monsters die')
            elif cmd == 'mirror41':
                if s.f != 41 or 'mirror41' in s.flags: raise Dead('mirror41 not possible')
                if s.maps[41][LEFT41] in MON: raise Dead('kill the F41 Magician A (2,2) first')
                s.walk(s.adj_of(MIRROR41), 'hidden wall (2,10)')
                s.m()[MIRROR41] = 0x97; s.flags.add('mirror41')
                s.log('touch (2,10): a Magician A appears there')
            elif cmd == 'smattock':
                if s.smattock <= 0: raise Dead('no super mattock')
                s.smattock -= 1; m = s.m()
                for p2 in range(121):
                    if m[p2] == 8: m[p2] = 6
                s.log('Super Magic Mattock: all walls fall')
            elif cmd == 'octo':
                m = s.m(); ps = [p for p in range(121) if m[p] in OCTO]
                if not ps: raise Dead('no octopus')
                t = set()
                for p in ps: t |= s.adj_of(p)
                s.walk(t, 'octopus')
                c = s.fcost('Giant Octopus')
                if c is None or c[0] >= s.hp: raise Dead('octopus too strong')
                s.hp -= c[0]; s.g += c[1]
                for p in ps: m[p] = 0x29 if m[p] == 0x65 else 6
                for p in range(121):
                    if m[p] == 4: m[p] = 6
                s.log(f'kill Giant Octopus -{c[0]}')
            elif cmd == 'mattock':
                q = rc(w[1])
                if s.mattock <= 0: raise Dead('no mattock')
                if s.m()[q] != 8: raise Dead('not a wall')
                s.walk(s.adj_of(q), 'wall'); s.mattock -= 1; s.m()[q] = 6; s.log(f'mattock on wall {pos(q)}')
            elif cmd == 'talk2':
                if s.f != 2 or 'prison' not in s.flags or 'gifts2' in s.flags: raise Dead('talk2 not possible')
                s.walk(s.adj_of(3 * 11 + 10), 'merchant F2'); s.walk(s.adj_of(6 * 11 + 10), 'old man F2')
                s.flags.add('gifts2'); s.g += 1000; s.a += 4; s.d += 2; s.log('F2 merchant +1000g, old man +4 ATK +2 DEF')
            elif cmd == 'shop':
                nm = w[1]; f, p, once = SHOPS[nm]
                if s.f != f: raise Dead(f'shop {nm} is on F{f}')
                if once and nm in s.flags: raise Dead(f'{nm} already used')
                s.walk(s.adj_of(p), f'merchant {nm}')
                if nm == 'red12':
                    if s.g < 800: raise Dead('gold');
                    s.g -= 800; s.r += 1
                elif nm == 'keys12':
                    if s.g < 1000: raise Dead('gold')
                    s.g -= 1000; s.y += 1
                elif nm == 'sell28':
                    if s.y <= 0: raise Dead('no key to sell')
                    s.y -= 1; s.g += 100
                elif nm == 'm31':
                    if s.g < 1000: raise Dead('gold')
                    s.g -= 1000; s.y += 4; s.b += 1
                elif nm == 'm38':
                    if s.g < 200: raise Dead('gold')
                    s.g -= 200; s.y += 3
                elif nm == 'm39':
                    if s.g < 2000: raise Dead('gold')
                    s.g -= 2000; s.b += 3
                elif nm == 'life45':
                    if s.g < 1000: raise Dead('gold')
                    s.g -= 1000; s.hp += 2000
                elif nm == 'mattock47':
                    if s.g < 4000: raise Dead('gold')
                    s.g -= 4000; s.smattock += 1
                if once: s.flags.add(nm)
                s.log(f'shop {nm}')
            elif cmd == 'boss40':
                m = s.maps[40]
                if s.f != 40 or m[7 * 11 + 5] != 3: raise Dead('boss40 not possible')
                room = s.adj_of(6 * 11 + 5) - {7 * 11 + 5}       # squares next to the event tile, inside the room
                inside = bool(room) and (s.p in room or s.path(room) is not None)
                if not inside:
                    s.walk(s.adj_of(7 * 11 + 5), 'F40 red door')
                    if s.r <= 0: raise Dead('no red key for F40')
                    s.r -= 1
                else:
                    s.walk(room, 'inside the boss room')
                tot = 0
                for nm in AMBUSH:
                    c = s.fcost(nm, True)     # all 13 strike first: 1121-0047 -> 0050 real cost 4100 at A166 D110
                    if c is None: raise Dead(f'ambush: cannot hurt {nm}')
                    tot += c[0]; s.g += c[1]
                s.hp -= tot
                if s.hp <= 0: raise Dead(f'ambush kills ({tot})')
                for p in range(121):
                    if m[p] in (0x89, 0x85, 0x87, 0x8d, 0x8b) and p // 11 in (1, 3): m[p] = 6
                for c in (1, 2, 3): m[1 * 11 + c] = 0x22
                for c in (7, 8, 9): m[1 * 11 + c] = 0x23
                for c in (2, 3, 4): m[3 * 11 + c] = 0x21
                for c in (6, 7, 8): m[3 * 11 + c] = 0x1d
                m[7 * 11 + 5] = 6; m[5 * 11 + 5] = 6; m[0 * 11 + 5] = 0x0b    # upstairs to F41 appears at (1,6)
                s.flags.add('boss40'); s.log(f'F40 boss ambush (monsters first) -{tot}')
            elif cmd in ('up', 'fly'):
                before = s.top
                super().run([ln])
                if s.top >= 32 and before < 32 and 'gk32' not in s.flags:
                    s.flags.add('gk32'); c = s.fcost('Golden Knight', True); s.hp -= c[0]; s.g += c[1]
                    s.log(f'F32 forced Golden Knight -{c[0]}')
                    if s.hp <= 0: raise Dead('Golden Knight kills')
            elif cmd == 'altar':
                m = s.m(); t = set()
                for p in range(121):
                    if m[p] in (0x0f, 0x10, 0x11): t |= s.adj_of(p)
                if not t: raise Dead('no altar here')
                s.walk(t, 'altar'); super().run([ln])
            else:
                super().run([ln])
            s.after()
