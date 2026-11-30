"""Brute-force order search over remaining floor 31-34 / blue-key actions from save 4 state."""
import sys, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tsw.py')).read().split("if __name__")[0])
def c(n,a,d,cross=False):
    r=fight(0,a*2 if cross else a,d,M[n]); return None if r is None else r[0]
# action: name -> (prereq set, fn(state)->new state or None)
def mk(name, pre, fights, dy=0, db=0, dg=0, dhp=0, da=0, dd=0, needy=0, needb=0):
    return (name, pre, fights, dy, db, dg, dhp, da, dd)
A=[
 mk('F33 ZK(5,6)+door',(),['Zombie Knight'],dy=-1,dg=30),
 mk('old ZKs F14/15/16/17 (4)',(),['Zombie Knight']*4,dg=120),
 mk('F2 Bdoor(1,3) + 2x Gate-Keeper B -> free thief',(),['Gate-Keeper B','Gate-Keeper B'],db=-1,dg=200),
 mk('F31 merchant 1000g -> Bkey+4Y',(),[],dy=4,db=1,dg=-1000),
 mk('F33 SlimeMan(10,7)+door(11,6) ->Ykey',(),['Slime Man'],dy=0,dg=30),
 mk('F31 Soldier(3,2) ->4Y',(),['Soldier'],dy=4,dg=45),
 mk('F31 Soldier(2,8)+door ->RedCrys',(),['Soldier'],dy=-1,dg=45,da=4),
 # DONE mk('F34 doors(10,4),(10,8)+Soldier(10,9) ->pot,key,RedCrys',(),['Soldier'],dy=-1,dg=45,dhp=200,da=4),
# DONE mk('F32 2x Gate-Keeper B ->Bkey+4Y',(),['Gate-Keeper B','Gate-Keeper B'],dy=4,db=1,dg=200),
 # DONE mk('F32 Knight(7,8)+door(8,9) ->Bkey+2Y',(),['Knight'],dy=1,db=1,dg=65),
 mk('F34 door(2,4) SlimeMan(2,5) Knight(2,7) door(2,8) ->4Y,BlueCrys,pot',(),['Slime Man','Knight'],dy=2,dg=95,dhp=200,dd=4),
 mk('F31 Knight(10,4)+door(9,4) ->BlueCrys',(),['Knight'],dy=-1,dg=65,dd=4),
 mk('F20 right room (Bdoor+Ydoor) ->red+blue pot',(),[],dy=-1,db=-1,dhp=500,dg=6),
 mk('F20 left room (Bdoor+Ydoor) ->crystals',(),[],dy=-1,db=-1,da=2,dd=2,dg=6),
# DONE mk('F18 Bdoor room ->2 pots,crystals,gold',(),[],db=-1,dhp=200,da=2,dd=2,dg=170),
 mk('F33 Bdoor(3,1) ->red pot',(),[],db=-1,dhp=200),
]
def run(hp,a,d,g,y,b,price,life):
    best={}
    stack=[(hp,a,d,g,y,b,price,life,frozenset(),())]
    out=[]
    seen=set()
    while stack:
        s=stack.pop()
        hp,a,d,g,y,b,price,life,done,path=s
        key=(hp,a,d,g,y,b,price,done)
        if key in seen: continue
        seen.add(key); out.append(s)
        for i,(n,pre,fi,dy,db,dg,dhp,da,dd) in enumerate(A):
            if i in done: continue
            cost=0; ok=True
            for f in fi:
                k=c(f,a,d); 
                if k is None: ok=False;break
                cost+=k
            if not ok or cost>=hp: continue
            need=2 if n.startswith('F34 doors') else (1 if dy<0 or 'Ydoor' in n or 'door(' in n else 0)
            if y<need or y+dy<0: continue
            if b+db<0: continue
            if g+dg<0: continue
            stack.append((hp-cost+dhp,a+da,d+dd,g+dg,y+dy,b+db,price,life,done|{i},path+(n,)))
        # altar
        if g>=price:
            for (n,dhp,da,dd) in ((f'altar life+{life}',life,0,0),('altar ATK+8',0,8,0),('altar DEF+16',0,0,16)):
                stack.append((hp+dhp,a+da,d+dd,g-price,y,b,price+price//4 if False else price+(price-740)+180-160+200 if False else price+200,life+100,done,path+(n,)))
        if y>0:
            stack.append((hp,a,d,g+100,y-1,b,price,life,done,path+('sell key F28',)))
    return out
out=run(432,138,88,131,1,1,1120,1100)
def score(s): hp,a,d,g,y,b=s[:6]; return (0 in s[8]) * 100000 + hp + 60*(a-132) + 30*(d-86) + 150*b
out.sort(key=score,reverse=True)
for s in out[:12]:
    print(s[:6], ' | '.join(s[9]))
