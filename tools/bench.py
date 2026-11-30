"""Benchmark: run solve2 (GOAL=41) from points along the REAL F31->F41 route; compare with the real F41 arrival.
usage: python -I bench.py [beam] [depth]      -> ../bench_report.txt"""
import os, sys, subprocess, re
D = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(D)
REAL = 'HP2724 A178 D122 G1015 Y5 (real F41 arrival, 1121-0101_save5)'
POINTS = [  # (save, flags already used, staff charges)
    ('1120-0257_save1_F31_HP1642_A80_D82_G585_Y6.dat', '', 0),
    ('1120-2307_save6_F35_HP2016_A152_D88_G588_Y3.dat', 'gifts2', 0),
    ('1120-2353_save8_F12_HP2826_A156_D92_G432_Y5.dat', 'gifts2,red12', 0),
    ('1121-0018_save1_F40_HP2862_A160_D100_G742_Y3.dat', 'gifts2,red12', 0),
    ('1121-0029_save2_F3_HP4934_A162_D110_G35_Y6.dat', 'gifts2,red12,m38', 0),
    ('1121-0047_save3_F40_HP4464_A166_D110_G50_Y2.dat', 'gifts2,red12,m38,m31', 3),
]
beam = sys.argv[1] if len(sys.argv) > 1 else '40'; depth = sys.argv[2] if len(sys.argv) > 2 else '60'
only = os.environ.get('ONLY')
rep = open(os.path.join(B, 'bench_report.txt'), 'a')
rep.write(f'=== bench beam {beam} depth {depth}; target {REAL}\n')
for i, (sv, fl, st) in enumerate(POINTS):
    if only and str(i) not in only.split(','): continue
    env = dict(os.environ, GOAL='41', FLAGS=fl, STAFF=str(st), OUT=os.path.join(B, f'bench_{i}{os.environ.get("TAG", "")}.txt'))
    r = subprocess.run([sys.executable, '-I', os.path.join(D, 'solve2.py'), os.path.join(B, sv), beam, depth],
                       env=env, capture_output=True, text=True)
    tops = [l for l in r.stdout.splitlines() if l.startswith('top ')]
    t41 = [l for l in tops if l.startswith('top 41') or l.startswith('top 42') or l.startswith('top 43')]
    line = f'W[{os.environ.get("W", "")}] {sv[:24]} flags[{fl}] staff{st}: ' + (t41[0] if t41 else 'NO F41; ' + (tops[-1] if tops else r.stderr[-300:]))
    print(line, flush=True); rep.write(line + '\n'); rep.flush()
