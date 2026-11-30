import sys,os
os.environ['TSWM']='1'
sys.argv=['solver.py','','1500','2']
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'solver.py')).read().split("if __name__ == '__main__':")[0]
src=src.replace("os.path.dirname(os.path.abspath(__file__))",repr(HERE))
exec(src)
s=load_start(START); closure(s)
beam=[s]; seen=set(); best=None
for step in range(40):
    kids=[]
    for st in beam:
        for act in actions(st):
            for n in apply(st,act):
                k=n.key()
                if k not in seen: seen.add(k); kids.append(n)
    for n in kids:
        if n.maps[33][9*11+9]==0x35:
            m=n.hp-mcost(['Ghost Soldier','Ghost Soldier','Soldier','Soldier'],n.a,n.d)
            if best is None or m>best[0]: best=(m,n)
    kids.sort(key=value_m,reverse=True)
    per={}; nb_=[]
    for n in kids:
        bk=(n.top,n.flags,n.a,n.d,n.staff,n.mattock,n.y,n.b,n.r,n.g//300,n.hp//300)
        if per.get(bk,0)<2: per[bk]=per.get(bk,0)+1; nb_.append(n)
        if len(nb_)>=1500: break
    if not nb_: print('dead',step); break
    beam=nb_
    if step%5==0:
        b=beam[0]; print(step,'top',b.hp,b.a,b.d,b.g,b.y,b.b,'val',round(value_m(b)),'rem',remaining(b),'trapmargin best',best and best[0])
print('best trap margin',best[0], best[1].hp,best[1].a,best[1].d,best[1].g,best[1].y)
for t in best[1].log: print('  ',t[1],t[2:])
