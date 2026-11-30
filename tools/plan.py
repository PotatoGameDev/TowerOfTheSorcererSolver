"""Turn a solver route log (ROUTE.txt, part after '--- log ---') into a human play plan (Markdown).

usage: python -I plan.py ROUTE.txt OUT.md [save_every]
 * one numbered step per action (walk-only 'at (r,c)' lines are folded into the next step)
 * 🛑 SAVE checkpoints: at a floor change once >= save_every (default 12) steps since the last save,
   and always right BEFORE a forced event (trap / ambush / boss / cutscene) or a step that costs > 40% of HP
 * a step that leaves HP < 300 is marked ⚠
 Coordinates are (row, col), 1-based, row 1 = top.
"""
import re, sys, os

RISK = re.compile(r'trap|ambush|forced|boss|HALVED|Zeno|octo', re.I)
STAT = re.compile(r'HP\s*(-?\d+) A(\d+) D(\d+) G\s*(\d+) Y(\d+) B(\d+) R(\d+)')

def parse(path):
    lines = open(path, encoding='utf-8', errors='replace').read().split('--- log ---', 1)[1].splitlines()
    out = []
    for l in lines:
        m = STAT.search(l)
        if not m or not l.startswith('F'): continue
        fl = int(l[1:3]); txt = l[4:m.start()].strip()
        out.append((fl, txt, tuple(int(x) for x in m.groups())))
    return out

def main():
    src, dst = sys.argv[1], sys.argv[2]
    every = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    ev = parse(src)
    md = []; n = 0; since = 0; slot = 1; prev = None; cur_floor = None
    def save(why):
        nonlocal slot, since
        md.append(f'\n**🛑 SAVE → slot {slot}** ({why})\n'); slot = slot % 8 + 1; since = 0
    for i, (fl, txt, st) in enumerate(ev):
        if txt.startswith('at ('): continue
        hp = st[0]; php = prev[0] if prev else hp
        arrive = txt.startswith('== ')
        cost = php - hp
        if arrive:
            how = 'stairs up' if 'up' in txt.split(',')[0] else 'stairs down' if 'down' in txt.split(',')[0] else 'Orb of Flying'
            if since >= every: save(f'{since} steps since last save')
            pos = re.search(r'arrive \((\d+,\d+)\)', txt)
            md.append(f'\n### F{fl}  ({how}{", arrive " + pos.group(1) if pos else ""})')
            cur_floor = fl; prev = st; continue
        if RISK.search(txt) or (php > 0 and cost > 0.4 * php and cost > 300) or (hp < 100 and cost > 0):
            if since > 0: save('before a dangerous step')
        n += 1; since += 1
        t = txt.replace(f'F{fl} ', '', 1) if txt.startswith(f'F{fl} ') else txt
        t = t.strip()
        if t.startswith('FREE'): t = f'on F{fl}: ' + t
        elif cur_floor is not None and fl != cur_floor: t = f'on F{fl} (free, no fight, anytime): ' + t
        warn = ' ⚠' if hp < 300 else ''
        md.append(f'{n}. {t}  → HP {hp} A{st[1]} D{st[2]} G{st[3]} Y{st[4]} B{st[5]} R{st[6]}{warn}')
        prev = st
    head = [f'# Play plan from {src}', '',
            f'**🛑 FIRST: load the save this plan starts from ({os.environ.get("STARTNOTE", "see top")}), check the stats, then start step 1.**', '',
            'Coordinates are (row, col), 1-based, row 1 = top, col 1 = left. Walk the cheapest way between steps',
            '(on F41+ avoid squares next to Magicians and between two Magic Sergeants unless the step says so).',
            'If a number after a step does not match the game (HP/ATK/DEF/gold/keys), STOP and tell me.', '']
    open(dst, 'w', encoding='utf-8').write('\n'.join(head + md) + '\n')
    print(f'{n} steps, {slot - 1} save rotations -> {dst}')

if __name__ == '__main__': main()
