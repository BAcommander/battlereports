"""One clock for Cuts 15–17. Coordinates in the edit list refer to Cut 14 seconds."""
from pathlib import Path
import sys,os,json
repo=Path(__file__).resolve().parents[1]
os.chdir(repo)
sys.path.insert(0,str(repo/'cut12'))
import edit as parent
old=repo/'cut14/review'
data=json.loads((old/'review-data.js').read_text(encoding='utf8')[13:].strip().rstrip(';'))
clock=parent.clock
def paths(v):
    assert v in (15,16,17)
    w=repo/f'work/cut{v}'
    out=repo/f'cut{v}/review'
    for folder in (w,out):folder.mkdir(exist_ok=True,parents=True)
    return w,out,f'Blood-Angels-vs-Necrons-Cut{v}'
# key, length, heading, stream, round, voice lines
new={
 'title':(7,'Blood Angels vs Necrons',0,0,[(.55,'Blood Angels versus Necrons.'),(3.38,'Five rounds. Two very different ways to win.')]),
 'mission':(7,'The mission',320,0,[(.14,'Andrew scores by holding ground.'),(2.92,'John needs whole units dead on his own turn.')]),
 'angels':(13,'Blood Angels',320,0,[(.2,'Five Chaplains lead the Blood Angels into battle.'),(4.02,'The Guard and the Veterans can fly over the ruins.'),(8.15,'Watch the two packs of Outriders. They have very different jobs.')]),
 'necrons':(13,'Necrons',540,0,[(.25,'Andrew builds his line around thirty Immortals.'),(4.22,'Leave even a handful alive, and the Reanimator can rebuild the unit.'),(9.5,'His biggest threat starts off the board.')]),
 'gap':(6,'The landing lane',2500,2,[(.15,'The ruin hides the ATV.'),(2.58,'It also leaves the far corner wide open.')]),
 'interrupt':(6,'Who strikes next?',5847,2,[(.16,'The Veterans are waiting to fight.'),(2.94,'Can Andrew cut them down first?')]),
 'return':(6,'The cost of a survivor',7220,3,[(.13,'Look at the bikes in the centre.'),(2.83,'They now face an entire firing line.')]),
 'purge':(13.25,'First Purge',8954,3,[(7.18,'Five for Assassination. Five more for Plunder.'),(10.98,'Just one point in it.')]),
 'edges':(6,'Two ways in',12720,5,[(.16,'Remember that second bike squad?'),(2.95,'The entire left edge is theirs.')]),
 'debrief':(24,'The alternative landing',12836,6,[(.3,'The Nightbringer forced John to fight in the corner.'),(4.7,'But look how far away the Immortals are.'),(8.55,'What if Andrew had threatened the middle instead?'),(12.82,'Now the Guard and the bikes might have to come to him.'),(17.5,'And the Immortals could punish them for it.'),(21.22,'A very different fight.')]),
 'bye':(16,'BA Commander',12820,7,[(.4,'Where would you have dropped the Nightbringer?'),(3.85,'Let us know in the comments.'),(6.2,'For more battle reports, subscribe to BA Commander.'),(10.6,'Thanks for watching. See you on the battlefield.')])}
pauses={104:'gap',206:'interrupt',255:'return',460:'edges'}
parts=[]
def fresh(k):
    length,name,stream,rd,_=new[k]
    parts.append(dict(key=k,length=length,heading=name,stream=stream,round=rd))
def keep(a,b):
    for i,r in enumerate(data['scenes']):
        s,e=max(a,r['sec']),min(b,r['end'])
        if e<=s:continue
        parts.append(dict(key=f's{s}',start=s,length=e-s,heading=r['heading'],round=r['round'],stream=r['stream'],prior=i))
keep(0,6)
for key in ('title','mission','angels','necrons'):fresh(key)
keep(66,104);fresh('gap')
keep(104,206);fresh('interrupt')
keep(206,255);fresh('return')
keep(255,334.75);fresh('purge')
keep(337,460);fresh('edges')
keep(460,519);fresh('debrief')
keep(534,549);fresh('bye')
duration=0
for p in parts:
    p['sec']=duration
    duration+=p['length']
    p['end']=duration
assert duration==589 and duration<600
by={p['key']:p for p in parts}
def move(x,end=False):
    for p in parts:
        if 'start' not in p:continue
        a=p['start']; b=a+p['length']
        if (a<x<=b if end else a<=x<b):return round(p['sec']+x-a,4)
    raise ValueError(x)
chapters=[[by[k]['sec'],name] for k,name in [
 ('s0','Behind the lines'),('title','Blood Angels vs Necrons'),('angels','John • Blood Angels'),('necrons','Andrew • Necrons'),
 ('s66','Round 1 • Deployment'),('gap','Round 2 • The landing lane'),('s191','Nine hammers'),('interrupt','The decision'),
 ('s227','Round 3 • Reanimation'),('s265','The intervention'),('s313','Into the centre'),('purge','The kill'),
 ('s356','Round 4 • Overwatch'),('s412','The turnaround'),('s424','Round 5 • The redraw'),('edges','Two edges'),
 ('s473','One point short'),('s480','Three objectives'),('s486','Final score'),('s496','Lessons from the battle'),
 ('debrief','The alternative landing'),('s534','The second pack'),('bye','BA Commander')]]
# Time in scene, time in the broadcast, duration. Cuts within the debrief omit pauses and false starts.
clips={'interrupt':[(.14,5847.8,1.68),(1.88,5853.48,3.66)],
       'purge':[(.17,8953.8,6.92)],
       'debrief':[(.21,12836.03,3.38),(4.48,12853.49,8.56),(13.49,12867.78,8.30)]}
live={
'interrupt':[(.14,1.76,'You want to interrupt?'),(1.88,3.49,'You keeping the Nightbringer alive?'),(3.5,5.54,"Yeah, I’m absolutely interrupting the Nightbringer.")],
'purge':[(.17,2.36,'Is that your first kill in your turn?'),(2.36,3.8,'Yeah. Yeah, it will be. Congrats.'),(3.8,7.09,'Three points! Purge the Foe. We’re finally doing it!')],
'debrief':[(.21,3.36,'I think the Nightbringer was the wrong call in that corner.'),(3.37,3.59,'Yeah.'),
(4.48,6.8,'Like, I think he should have dropped somewhere…'),(6.81,9.76,'like where you had a charge middle, but he was bait.'),
(10.02,13.03,'Because I had to bring my whole army to him.'),
(13.49,15.08,'If you have him here or something…'),(15.08,17.85,'and I have to bring the Sanguinary Guard over, and the bikes over…'),
(17.85,19.47,'and the Terminators… / Then all the guys are killing you.'),
(19.47,21.79,'Then you’re obliterating me with the shooting.')]}
def original(k,v):return k=='purge' or (v==17 and k in ('interrupt','debrief'))
def words(p,v):
    k=p['key']
    if 'start' in p:
        s=p['start']
        return [(round(a-s,4),round(b-s,4),t) for a,b,t in data['lines'] if s<=a<s+p['length']]
    spans=[]
    if original(k,v):spans.extend((a,b,'[TABLE] '+line) for a,b,line in live[k])
    if k=='purge' or not original(k,v):
        takes=[json.loads((repo/f'cut15/{f}/{k}.json').read_text(encoding='utf8')) for f in ('voice','alternate')]
        spans.extend((a,max(b,other[1]),s) for (a,b,s),other in zip(*takes,strict=True))
    return spans
def labels(v):
    out=[]
    for p in parts:
        for a,b,line in words(p,v):
            assert 0<=a<b<=p['length'],(p,a,b,line)
            out.append([round(p['sec']+a,4),round(p['sec']+b,4),line])
    assert all(a[1]<=b[0] for a,b in zip(out,out[1:]))
    return out
if __name__=='__main__':print(duration,len(parts),[(r['key'],r['sec']) for r in parts])
