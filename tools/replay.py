import sys,os
sys.argv=['solver.py','','10']
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'solver.py')).read().split("if __name__ == '__main__':")[0]
src=src.replace("os.path.dirname(os.path.abspath(__file__))",repr(HERE))
exec(src)
s=load_start(START); closure(s)
def do(kind,f,r,c,choice=0):
    global s
    p=(r-1)*11+c-1
    acts=[a for a in actions(s) if a[0]==kind and a[1]==f and (a[2]==p or kind in('altar',))]
    if not acts: print('NOT AVAILABLE',kind,f,r,c, 'hp',s.hp); print([ (k,ff,pos(pp)) for k,ff,pp,_ in actions(s) if ff==f]); raise SystemExit
    kids=apply(s,acts[0])
    s=kids[choice]
    print(f'{kind:8s} F{f} ({r},{c}) -> HP {s.hp} A{s.a} D{s.d} G{s.g} Y{s.y} B{s.b} top{s.top}')
do('fight',31,8,6); do('fight',31,9,6); do('fight',31,6,2); do('door',31,5,1); do('door',31,4,3)
do('door',32,1,3)
do('door',32,3,7); do('fight',32,4,8); do('door',32,5,9)
do('fight',31,6,10); do('door',31,7,11); do('door',31,8,9); do('fight',31,9,10)
do('fight',32,11,8); do('altar',32,10,9,1)
do('door',33,1,7); do('fight',33,1,6); do('fight',33,1,4); do('door',33,1,3)
for f,r,c in [(14,2,7),(18,4,5),(18,4,7),(19,3,8),(19,8,8),(19,9,6)]: do('fight',f,r,c)
do('door',33,2,8); do('door',3,2,9); do('door',8,3,1)
do('altar',32,10,9,0)
do('event',33,5,10)
do('fight',34,3,2); do('door',34,4,2); do('door',34,8,2); do('fight',34,9,3); do('fight',34,11,2)
print(s.log[-3:])
