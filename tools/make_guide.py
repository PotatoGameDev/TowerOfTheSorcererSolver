"""Turn a route trace (tools/trace.py output) into a printable HTML walkthrough (then PDF via Edge).

usage: python -I tools/make_guide.py TRACE.txt OUT.html
"""
import html, re, sys

STAT = re.compile(r'HP\s*(\d+) A(\d+) D(\d+) G\s*(\d+) Y(\d+) B(\d+) R(\d+)')
POS = re.compile(r'\((\d+),(\d+)\)')
SHOP = {'sell28': 'sell 1 yellow key to the F28 merchant (4,8) for 100 gold',
        'red12': 'buy the red key from the F12 merchant (1,1) for 800 gold',
        'keys12': 'buy 1 yellow key from the F12 merchant (1,11) for 1000 gold',
        'm31': 'F31 merchant (11,1): 4 yellow keys + 1 blue key for 1000 gold',
        'm38': 'F38 merchant (2,5): 3 yellow keys for 200 gold',
        'm39': 'F39 merchant: 3 blue keys for 2000 gold',
        'life45': 'F45 merchant (3,9): +2000 HP for 1000 gold',
        'mattock47': 'F47 merchant (2,5): Super Magic Mattock for 4000 gold',
        'm6': 'F6 merchant: blue key for 50 gold', 'm7': 'F7 merchant: 5 yellow keys for 50 gold',
        'm15': 'F15 merchant: blue key for 200 gold'}
AREAS = [(10, 'Area 1 - floors 1 to 10'), (20, 'Area 2 - floors 11 to 20'), (30, 'Area 3 - floors 21 to 30'),
         (40, 'Area 4 - floors 31 to 40'), (99, 'Area 5 - floors 41 to 50 and the ending')]


def stats(line):
    m = STAT.search(line)
    return tuple(int(x) for x in m.groups()) if m else None


def text_of(line):
    """the event text of a trace line, without floor prefix and stats"""
    t = STAT.split(line)[0].rstrip()
    t = re.sub(r'^F\d+\s+', '', t).strip()
    return t


def item_name(t):
    t = t.replace('Ykey', 'yellow key').replace('Bkey', 'blue key').replace('Rkey', 'red key')
    t = re.sub(r'SWORD \+(\d+)', r'<b>sword</b> (ATK +\1)', t)
    t = re.sub(r'SHIELD \+(\d+)', r'<b>shield</b> (DEF +\1)', t)
    t = re.sub(r'red crystal \+(\d+)', r'red crystal (ATK +\1)', t)
    t = re.sub(r'blue crystal \+(\d+)', r'blue crystal (DEF +\1)', t)
    t = re.sub(r'(red|blue) potion \+(\d+)', r'\1 potion (+\2 HP)', t)
    return t


def fmt_step(t, hp_before):
    """one trace event -> (html text, kind)"""
    e = html.escape(t)
    if t.startswith('take '):
        return 'take ' + item_name(e[5:]), 'item'
    m = re.match(r'kill (.+?) \((\d+),(\d+)\) -(\d+) \+(\d+)g', t)
    if m:
        nm, r, c, dmg, g = m.groups()
        dmg = int(dmg)
        cost = '<span class=free>free</span>' if dmg == 0 else f'<span class=dmg>&minus;{dmg}</span>'
        return f'{html.escape(nm)} ({r},{c}) {cost}', 'kill'
    m = re.match(r'FREE \(0 damage, anytime\): kill (.+?) \((\d+),(\d+)\)', t)
    if m:
        return f'{html.escape(m.group(1))} ({m.group(2)},{m.group(3)})', 'free'
    m = re.match(r'open (yellow|blue|red) door \((\d+),(\d+)\)', t)
    if m:
        col, r, c = m.groups()
        return f'open <span class="door {col}">{col if col != "yellow" else ""}</span>({r},{c})', 'door'
    m = re.match(r'magic hit at \((\d+),(\d+)\) -(\d+)', t)
    if m:
        return f'<span class=magic>magic hit at ({m.group(1)},{m.group(2)}) &minus;{m.group(3)}</span>', 'magic'
    m = re.match(r'HALVED at \((\d+),(\d+)\)', t)
    if m:
        return f'<span class=magic>Magic Sergeants at ({m.group(1)},{m.group(2)}) halve your HP</span>', 'magic'
    m = re.match(r'altar (life|atk|def) \(-(\d+)g\)', t)
    if m:
        k = {'life': 'LIFE', 'atk': 'ATK', 'def': 'DEF'}[m.group(1)]
        return f'<span class=altar>altar: {k}</span> ({m.group(2)} gold)', 'altar'
    m = re.match(r'shop (\w+)', t)
    if m:
        return '<span class=shop>' + html.escape(SHOP.get(m.group(1), 'merchant ' + m.group(1))) + '</span>', 'shop'
    if t.startswith('Magician A retreats'):
        return '<span class=note>' + e + '</span>', 'note'
    if t.startswith('at ('):
        return None, None
    return '<span class=event>' + e + '</span>', 'event'


def parse(path):
    lines = open(path, encoding='utf-8', errors='replace').read().split('\n')
    blocks = []          # each block: dict(head, floor, steps[(html,kind,hp_after)], free[], stats, top)
    cur = None; top = 0; last = None
    for ln in lines:
        if not ln.strip() or ln.startswith('---'):
            continue
        st = stats(ln)
        t = text_of(ln)
        fm = re.match(r'^F(\d+)', ln)
        f = int(fm.group(1)) if fm else None
        if t.startswith('== '):
            how = 'Fly to' if 'fly' in t else 'Go up to' if 'up' in t else 'Go to'
            if 'wing up' in t: how = 'Use the Wing to fly up to'
            if 'wing down' in t: how = 'Use the Wing to fly down to'
            if 'back to F1' in t: how = 'Back up to'
            top = max(top, f or 0)
            cur = dict(head=f'{how} F{f}', floor=f, steps=[], free=[], stats=st, top=top)
            blocks.append(cur)
            continue
        if cur is None:
            cur = dict(head=f'Start on F{f}', floor=f, steps=[], free=[], stats=st, top=f or 3); blocks.append(cur)
        hp_before = last[0] if last else (st[0] if st else 0)
        h, kind = fmt_step(t, hp_before)
        if st: last = st; cur['stats'] = st
        if h is None:
            continue
        if kind == 'free':
            cur['free'].append((f, h)); continue
        cur['steps'].append((h, kind, st, hp_before))
    return blocks


CSS = """
@page { size: A4; margin: 14mm 13mm 14mm 13mm; }
:root { --ink:#1d2330; --mute:#5f6b7a; --line:#d9dee6; --acc:#7a3fb0; --gold:#b8860b; --red:#c0392b; --blue:#2463b5; --green:#2e8b57; }
body { font-family: 'Segoe UI', Calibri, Arial, sans-serif; color: var(--ink); font-size: 9.6pt; line-height: 1.38; }
h1 { font-size: 26pt; margin: 0 0 4px; color: var(--acc); letter-spacing: .5px; }
h2 { font-size: 15pt; color: #fff; background: var(--acc); padding: 6px 10px; border-radius: 6px; margin: 18px 0 8px; break-after: avoid; }
h3 { font-size: 11pt; margin: 14px 0 4px; color: var(--acc); }
.sub { color: var(--mute); font-size: 11pt; margin-bottom: 14px; }
.cover { border: 2px solid var(--acc); border-radius: 12px; padding: 18px 20px; margin-bottom: 12px; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px; font-size: 9.3pt; }
th, td { border: 1px solid var(--line); padding: 3px 6px; text-align: left; vertical-align: top; }
th { background: #f1ecf7; }
.blk { border-left: 3px solid var(--line); padding: 2px 0 2px 9px; margin: 6px 0; break-inside: avoid; }
.blk .hd { font-weight: 700; }
.blk .hd .fl { display:inline-block; min-width: 30px; text-align:center; background: var(--ink); color:#fff; border-radius: 4px; padding: 0 5px; margin-right: 6px; font-size: 8.8pt; }
.blk .st { float: right; color: var(--mute); font-size: 8.6pt; font-variant-numeric: tabular-nums; }
.blk .body { margin-top: 1px; }
.arrow { color: var(--mute); }
.free { color: var(--green); font-weight: 600; }
.dmg { color: var(--red); font-weight: 600; }
.magic { color: #8e44ad; }
.altar { color: var(--gold); font-weight: 700; }
.shop { color: var(--blue); }
.event { font-style: italic; }
.note { color: var(--mute); font-size: 8.8pt; }
.door { font-size: 8.6pt; font-weight: 700; }
.door.blue { color: var(--blue); } .door.red { color: var(--red); }
.fk { color: var(--green); font-size: 9pt; margin-top: 2px; }
.save { display:inline-block; background: var(--red); color: #fff; font-weight: 700; font-size: 8.4pt; border-radius: 4px; padding: 0 5px; margin-right: 5px; }
.tight { background: #fff3f1; border-left-color: var(--red); }
.key { columns: 2; column-gap: 18px; }
.key p { margin: 0 0 5px; break-inside: avoid; }
a { color: var(--blue); }
.small { font-size: 8.6pt; color: var(--mute); }
"""


def render(blocks, intro_html):
    out = ['<!doctype html><html><head><meta charset="utf-8"><title>Tower of the Sorcerer - second run walkthrough</title>',
           f'<style>{CSS}</style></head><body>', intro_html]
    area_i = -1
    for b in blocks:
        while area_i + 1 < len(AREAS) and (area_i < 0 or b['top'] > AREAS[area_i][0]):
            area_i += 1
            out.append(f'<h2>{AREAS[area_i][1]}</h2>')
        if not b['steps'] and not b['free']:
            continue
        st = b['stats']
        tight = any(s and s[0] < 150 and k == 'kill' for _, k, s, _ in b['steps'])
        parts = []; head_save = False
        for h, kind, s, hpb in b['steps']:
            pre = ''
            if kind == 'kill' and s and (s[0] < 150 or hpb - s[0] >= 0.4 * hpb):
                pre = f'<span class=save>SAVE</span>'
            if kind == 'event' and any(w in h for w in ('trap', 'ambush', 'boss', 'Master', 'Dragon', 'Zeno', 'slimes', 'Vampire', 'skeletons')):
                head_save = True
            parts.append(pre + h)
        body = ('<span class=save>SAVE first</span>' if head_save else '') + ' <span class=arrow>&rarr;</span> '.join(parts)
        fk = ''
        if b['free']:
            fk = '<div class=fk>Free kills (0 HP): ' + ', '.join(f'F{f} {h}' for f, h in b['free']) + '</div>'
        sline = f'HP {st[0]} &middot; ATK {st[1]} &middot; DEF {st[2]} &middot; {st[3]} G &middot; Y{st[4]} B{st[5]} R{st[6]}' if st else ''
        out.append(f'<div class="blk{" tight" if tight else ""}"><div><span class=st>{sline}</span>'
                   f'<span class=hd><span class=fl>F{b["floor"]}</span>{html.escape(b["head"])}</span></div>'
                   f'<div class=body>{body}</div>{fk}</div>')
    out.append('</body></html>')
    return '\n'.join(out)


INTRO = """
<div class=cover>
<h1>Tower of the Sorcerer</h1>
<div class=sub>Complete walkthrough of our second run &middot; Windows version 1.2 &middot; from the new game (F3) to the ending</div>
<table>
<tr><th></th><th>HP</th><th>ATK</th><th>DEF</th><th>Gold</th></tr>
<tr><td>Start (F3, after the intro)</td><td>376</td><td>10</td><td>10</td><td>5</td></tr>
<tr><td>Arriving on F31</td><td>~1800</td><td>80</td><td>82</td><td>511</td></tr>
<tr><td>Before the F40 boss</td><td>~3050</td><td>174</td><td>150</td><td>257</td></tr>
<tr><td><b>Ending (this guide)</b></td><td><b>5552</b></td><td><b>398</b></td><td><b>378</b></td><td>161</td></tr>
<tr><td>Ending as actually played (small improvements on the way)</td><td>5849</td><td>398</td><td>378</td><td>161</td></tr>
<tr><td>First run, unplanned</td><td>4115</td><td>398</td><td>373</td><td></td></tr>
</table>
<p class=small>Every number in this guide comes from an exact simulation of the game that was checked against the real save files of
the run after almost every floor. The route is good but <b>not optimal</b>: a YouTube player reached the last Zeno fight with
<b>HP 38161, ATK 440, DEF 582</b> (see the end of this guide).</p>
</div>

<h3>How to read this guide</h3>
<div class=key>
<p><b>Coordinates are (row, column)</b>, counted from the top-left corner of the 11&times;11 floor, starting at 1.</p>
<p>Each box is one visit to a floor. Do the steps from left to right. The grey numbers on the right are your stats
<b>after</b> the box &ndash; compare them with yours.</p>
<p><span class=dmg>&minus;123</span> = HP the fight costs. <span class=free>free</span> = the fight costs 0 HP.</p>
<p><span class=fk>Free kills</span> under a box: monsters on other floors that now cost 0 HP. Do them whenever you pass
by &ndash; the gold is needed. <b>Exception:</b> after taking the Magic Key on F46, keep the free kills on old floors for after
Lucky Gold (they give double gold then).</p>
<p><span class=save>SAVE</span> = save first: the step is a trap/boss, or leaves you with less than 150 HP. Several spots go
very low on purpose (F34 Soldier: HP 5; F41 SlimeLord: HP 26). The numbers are exact &ndash; if you are lower than the guide
before such a step, stop and find what you missed.</p>
<p><span class=altar>altar</span>: the altar price rises with every use (20, 40, 80, 140, ...). <span class=door>Doors</span>:
plain = yellow key; <span class="door blue">blue</span> and <span class="door red">red</span> need those keys.</p>
<p><span class=magic>Magic hits</span> happen when you walk next to Magicians (A: &minus;200, B: &minus;100). Squares between
two Magic Sergeants halve your HP.</p>
<p>The Orb of Flying (F1, behind Skeleton B) works only next to stairs and only to floors you have visited.
The stairs on F43 lead to <b>F45</b>; F44 is reached only with the Wing to fly up.</p>
</div>

<h3>Key facts we found</h3>
<table>
<tr><td>Altar</td><td>Price 20 + 10&middot;n(n+1) for the n-th use. F4: ATK +2 / DEF +4, F12: +4/+8, F32: +8/+16, F46: +10/+20.
LIFE gives +100 HP &times; (number of uses so far).</td></tr>
<tr><td>Magic Elixir</td><td>+10&times;ATK + 5&times;DEF HP (confirmed twice).</td></tr>
<tr><td>Lucky Gold</td><td>F0, reached with the Wing to fly down (F41). Doubles all gold afterwards.</td></tr>
<tr><td>Magic Key</td><td>F46 (8,3). Opens every yellow door on F41 at once.</td></tr>
<tr><td>Super Magic Mattock</td><td>F47 merchant, 4000 gold. Breaks every wall on a floor: the F37 warehouse (red key, Ball, potions).</td></tr>
<tr><td>Save files</td><td>Stats are 171 int32 values at offset 6273. The game rejects a save unless value 157 = &minus;4, value 164 = the sum of
values 0&ndash;163 and value 165 = their alternating sum.</td></tr>
<tr><td>New Game+</td><td>After the ending the game restarts with a red background: you keep your stats, and every monster's HP/ATK/DEF and every
item value is &times;44 (save value 159 = 43). Gold is not multiplied. Our model says you need about HP 16,500, ATK 440, DEF 440 at the
start of NG+ (= a normal start &times;44). Our 5849/398/378 is not enough; the YouTube run's 38161/440/582 is.</td></tr>
</table>

<h3>Better solutions</h3>
<p>Part 1 (main game, HP 38161 / ATK 440 / DEF 582 before the last Zeno fight):
<a href="https://www.youtube.com/watch?v=pxF2GwxAI1U">youtube.com/watch?v=pxF2GwxAI1U</a><br>
Part 2 (the New Game+ round, ending with Zeno: "Little did I expect to be beaten..."):
<a href="https://www.youtube.com/watch?v=XKY2Lgx1ygY">youtube.com/watch?v=XKY2Lgx1ygY</a></p>
<div style="break-after: page"></div>
"""

if __name__ == '__main__':
    blocks = parse(sys.argv[1])
    open(sys.argv[2], 'w', encoding='utf-8').write(render(blocks, INTRO))
    print(len(blocks), 'blocks ->', sys.argv[2])
