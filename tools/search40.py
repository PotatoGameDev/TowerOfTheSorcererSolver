import sys, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tsw.py')).read().split("if __name__")[0])
def c(n,a,d):
    r=fight(0,a*2 if n in('Zombie','Zombie Knight') else a,d,M[n]); return 10**6 if r is None else r[0]
def amb(a,d): return sum(c(n,a,d) for n in ['Knight']*3+['Soldier']*3+['Ghost Soldier']*3+['Swordsman']*3+['Golden Knight'])
# name, fights, needY(simultaneous), dy, db, dg, dhp, da, dd
A=[
 ('F39 BlueCrys+oldman+key: door(10,8) SlimeMan(11,6) Swordsman(9,5) door(10,4)',['Slime Man','Swordsman'],2,-1,0,85,0,0,4),
 ('F38 Knight(7,10) -> 3 keys',['Knight'],0,3,0,65,0,0,0),
 ('F38 Knight(10,10)',['Knight'],0,0,0,65,0,0,0),
 ('F38 Soldier(4,3)',['Soldier'],0,0,0,45,0,0,0),
 ('F38 Soldier(4,4)',['Soldier'],0,0,0,45,0,0,0),
 ('F38 GK route (Soldier 11,9, doors 11,8 11,4, Zombie, Swordsman, 2 GK)',['Soldier','Zombie','Swordsman','Gate-Keeper B','Gate-Keeper B'],2,-2,0,318,0,0,0),
 ('F40 Soldier(10,9)',['Soldier'],0,0,0,45,0,0,0),
 ('F40 Slime Men (9,5),(9,7)',['Slime Man','Slime Man'],0,0,0,60,0,0,0),
 ('F39 Soldier(5,11)',['Soldier'],0,0,0,45,0,0,0),
 ('F36 old man: ZK(1,7) Slime(3,1)',['Zombie Knight','Slime Man'],0,0,0,60,0,0,0),
 ('F39 merchant 3 Bkeys',[],0,0,3,-2000,0,0,0),
 ('F40 left room (Bdoor, Knight 11,3)',['Knight'],0,1,-1,65,800,4,4),
 ('F38 shield pocket (3 Bdoors)',[],0,0,-3,0,0,0,40),
]
def run(s0):
    seen=set(); out=[]; st=[s0]
    while st:
        s=st.pop(); hp,a,d,g,y,b,price,done,path=s
        k=(hp,a,d,g,y,b,price,done)
        if k in seen: continue
        seen.add(k); out.append(s)
        for i,(n,fi,ny,dy,db,dg,dhp,da,dd) in enumerate(A):
            if i in done: continue
            cost=sum(c(f,a,d) for f in fi)
            if cost>=hp or y<max(ny,-dy) or b+db<0 or g+dg<0: continue
            st.append((hp-cost+dhp,a+da,d+dd,g+dg,y+dy,b+db,price,done|{i},path+(n,)))
        if g>=price:
            for n,dh,da,dd in (('altar life+1200',1200,0,0),('altar ATK+8',0,8,0),('altar DEF+16',0,0,16)):
                st.append((hp+dh,a+da,d+dd,g-price,y,b,price+200,done,path+(n,)))
        if y>0: st.append((hp,a,d,g+100,y-1,b,price,done,path+('sell key',)))
    return out
out=run((1244,154,94,351,4,0,1320,frozenset(),()))
best=sorted(out,key=lambda s:-(s[0]-amb(s[1],s[2])))[:3]
for s in best: print(s[0]-amb(s[1],s[2]), s[:7], ' | '.join(s[8]))
