"""Show what changed between two saves: stats, inventory flags, and every changed tile per floor.

usage: python -I tools/savediff.py OLD.dat NEW.dat [floors]      floors = e.g. 49 or 13,25,26 (default: all)
"""
import os, struct, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import tsw, sim

STAT = ['HP', 'ATK', 'DEF', 'gold', 'floor', 'top', 'col0', 'row0', 'Y', 'R', 'B', 'altar']
NAMES = {**{k: v for k, v in tsw.ITEM.items()}, **{k: v for k, v in sim.SPECIAL.items()},
         0x01: 'Ydoor', 0x02: 'Bdoor', 0x03: 'Rdoor', 0x04: 'gate', 0x06: 'floor', 0x07: 'event', 0x08: 'wall',
         0x09: 'secret', 0x0a: 'hidden', 0x0b: 'UPST', 0x0c: 'DNST', 0x0d: 'lava', 0x0e: 'void', 0x17: 'fairy',
         0x1b: 'princess?', sim.SERG: 'Sergeant'}


def name(x):
    return tsw.MON.get(x) or NAMES.get(x) or f'{x:02x}'


def load(path):
    b = open(path, 'rb').read()
    return b, struct.unpack('<171i', b[6273:6273 + 684])


def main():
    a, va = load(sys.argv[1]); b, vb = load(sys.argv[2])
    floors = [int(f) for f in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(51)
    print('stats :', ', '.join(f'{STAT[i]} {va[i]}->{vb[i]}' for i in range(12) if va[i] != vb[i]) or '-')
    inv = [(i, va[i], vb[i]) for i in range(12, 60) if va[i] != vb[i]]
    print('inv   :', ', '.join(f'[{i - 12}] {x}->{y}' for i, x, y in inv) or '-')
    for f in floors:
        o = 2 + f * 123
        ch = [(p, a[o + p], b[o + p]) for p in range(121) if a[o + p] != b[o + p]]
        if ch:
            print(f'F{f}:', '  '.join(f'({p // 11 + 1},{p % 11 + 1}) {name(x)}->{name(y)}' for p, x, y in ch))


if __name__ == '__main__':
    main()
