"""All insert points use the Cut 11 film clock. Intervals are half open."""
from pathlib import Path
import os,json,sys
repo=Path(__file__).resolve().parents[1]
os.chdir(repo)
os.environ['PATH']=str(repo/'work')+os.pathsep+os.environ['PATH']
os.environ['BA_PASS']='11'
sys.path.insert(0,str(repo/'cut09'))
sys.path.insert(1,str(repo))
inserts={
0:(6,'The opening',2500,[
(.35,"One gap behind the Blood Angels."),
(3.05,"And look what gets through.")]),
406:(12,'The turnaround',11440,[
(.23,"The Inceptors never fired a shot."),
(3.05,"Just landing there helped score Behind Enemy Lines."),
(6.95,"Twenty-one points in a turn. From thirteen behind to eight ahead.")]),
455:(7,'One point short',12700,[
(.24,"But Andrew still has four points pending."),
(3.55,"That would tie it. John needs one more.")]),
486:(8,'What if?',2500,[
(.25,"What if the ATV sat closer to the corner?"),
(3.95,"A tighter screen might force a different landing.")])}
final_lines=[(.3,"That landing scores points."),(2.78,"Add the kills and the objectives, and the lead changes hands."),(7.32,"Twenty-one points. From thirteen behind to eight ahead.")]
def shift(t,before=False):
    return round(t+sum(r[0] for k,r in inserts.items() if t>k or (t==k and not before)),4)
duration=shift(539)
old=repo/'cut11/review'
data=json.loads((old/'review-data.js').read_text(encoding='utf8')[13:].strip().rstrip(';'))
def paths(v):
    assert v in (12,13,14)
    w=repo/f'work/cut{v}'
    out=repo/f'cut{v}/review'
    for p in (w,out):p.mkdir(parents=True,exist_ok=True)
    return w,out,f'Blood-Angels-vs-Necrons-Cut{v}'
def clock(t):
    return '%02d:%02d'%(int(t)//60,int(t)%60)
chapters=sorted([[shift(s),h] for s,h in data['chapters']]+[[shift(k,True),v[1]] for k,v in inserts.items()])
# Logical segments are independently encoded. The projected map belongs to old scene 36.
parts=[]
for i,r in enumerate(data['scenes']):
    a,b=r['sec'],r['end']
    for s,e in ([(a,455),(455,b)] if i==36 else [(a,b)]):
        if s in inserts:parts.append((f'new{s}',shift(s,True),inserts[s][0],s,-1))
        parts.append((f's{s}',shift(s),e-s,s,i))
assert sum(p[2] for p in parts)==duration==572
