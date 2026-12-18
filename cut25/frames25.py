"""Observe actual tracer calls, including any shot cancelled when a target disappears."""
import sys, json
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'cut24'))
import scene24 as movie
core=movie.c
strike=core.strike
burst=core.burst
launches={}
impacts={}
bursts=[]
def observe(x,y,u,v,age,h,index,flight=.24,melee=False):
    if not melee:
        group=1 if frame<460*24 else 2
        key=(group,index)
        if 0<=age<1/24:launches[key]=frame
        if 0<=age-flight<1/24:impacts[key]=frame
    strike(x,y,u,v,age,h,index,flight,melee)
def pop(x,y,age,*args,**kwargs):
    if 0<=age<1/24:bursts.append(frame)
    burst(x,y,age,*args,**kwargs)
core.strike=observe
core.burst=pop
try:
    for frame in range(457*24,462*24):
        movie.frame('s436',frame/24-455)
finally:
    core.strike=strike
    core.burst=burst
assert launches.keys()==impacts.keys()
assert [sum(g==j for g,i in launches) for j in (1,2)]==[4,3],launches
data={'fps':24,'burst':bursts,'shots':[dict(volley=k[0],shot=k[1]+1,launch=f,contact=impacts[k]) for k,f in launches.items()]}
print(data)
movie.dump(here/'frames.json',data)
