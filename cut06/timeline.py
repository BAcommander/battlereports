"""Cut 06. Keep the 520-second film clock, with independent staging and scoring."""
import sys
from pathlib import Path
sys.path.insert(1,str(Path(__file__).resolve().parents[1]))
from cut05 import timeline as old
from cut05.timeline import *
from cut03 import show
root=Path(__file__).resolve().parent
work=root.parent/'work'/'cut06'
out=root/'review'
for d in (work,out):d.mkdir(exist_ok=True,parents=True)
stem='Blood-Angels-vs-Necrons-Cut06'
comms={**old.comms,'@victory':('Blood Angels','Victory! For the Blood!','victory.wav',1.74)}
def spoken(k):
    if k=='@victory':return '[BLOOD ANGELS]  Victory! For the Blood!'
    return old.spoken(k)
def captions_at(row):
    for a,b,s in old.captions_at(row):yield a,b,spoken(s)
def take_path(folder,sec):return root/folder/f'{sec:03}.wav'
rows=[dict(r) for r in old.rows]
by_sec={r['sec']:r for r in rows}
for r in rows:
    r['lines']=json.loads(take_path('voice',r['sec']).with_suffix('.json').read_text())
    r['narration']=' / '.join(spoken(k) for a,b,k in r['lines'])
slots={k:(r['sec']+a,r['sec']+b) for r in rows for a,b,k in r['lines'] if k.startswith('@')}
assert slots.keys()==set(comms)|set(live)
by_sec[98].update(stream=2500,detail='Take and Hold • 2 objectives')
by_sec[146].update(stream=3740,heading='Heroic Intervention',focus=['o','z','b'])
by_sec[197].update(detail='Vanguard Veterans',stat='3 slain',focus=['n','a'])
by_sec[209].update(stream=6250)
by_sec[307].update(stream=8360,focus=['v','a','g','m'])
by_sec[342].update(detail='Plasmancer',stat='1 wound')
by_sec[350].update(heading='Burrowing in',stream=9600)
by_sec[381].update(heading='Forward Position',detail='Necron lead',stat='13 points')
by_sec[393].update(focus=['w','i','v','u'],stream=10840,detail='Left flank',stat='Outriders')
by_sec[418].update(focus=['v','a','r'])
by_sec[455].update(stream=12700)
by_sec[510].update(detail='Your feedback',stat='First report')
groups.update(v='Vanguard Veterans I',a='Vanguard Veterans II',d='Ballistus Dreadnought')
portraits.update(dread='Ballistus Dreadnought',vets='Vanguard Veterans')
switches.update({146:[(0,'ophydian'),(2.5,'bike'),(6,'chaplain')],197:[(0,'night'),(6,'vets')],
    350:[(0,'ophydian'),(5,'atv')],393:[(0,'bike'),(3.6,'szeras'),(6.4,'inceptor')],
    418:[(0,'immortal'),(5.7,'jump'),(9.6,'crawler')]})
calls=sorted([(312,317.6,*c[2:]) if c[5]==307 else (355,360.3,*c[2:]) if c[5]==350 else c for c in old.calls]+[
    (148.7,154.5,'John','Heroic Intervention','1 CP   /   OUTRIDERS',146,3740)])
# Score timing is editorial. Each scoring caption and scoreboard change share a frame.
ledger=[
 (0,10,10,''),(81.7,10,13,'Central objective'),(98.72,10,23,'Take and Hold  /  2 objectives'),
 (153.55,10,26,'Central objective'),(156,10,34,'Bring It Down + Behind Enemy Lines'),(162.35,18,34,'Two objectives'),
 (217,29,34,'Objectives and secondaries'),(241.15,29,49,'Take and Hold  /  3 objectives'),
 (256,29,54,'Assassination'),(274.9,34,54,'A Grievous Blow'),(302,34,56,'Display of Might'),
 (307.3,42,56,'Two objectives'),(328.55,55,56,'Purge, Plunder and Assassination'),
 (346.62,58,56,'Objective taken'),(350.3,58,61,'Take and Hold'),
 (384.98,58,66,'Forward Position'),(387.4,58,71,'Engage and No Prisoners'),
 (394,66,71,'Two objectives'),(403.55,79,71,'Primary and secondaries'),
 (406.6,79,80,'Primary'),(430.5,79,85,'Centre Ground'),
 (447.35,84,85,'Beacon'),(451.9,89,85,'Outflank'),(458.55,95,85,'Primary cap'),(461.35,95,89,'Burden of Trust')]
def score(t):
    a,b,n,_=next(r for r in reversed(ledger) if board_time(r[0])<=t+.00001)
    return board_time(a),b,n
assert [score(board_time(x))[1:] for x in (0,97,220,349,405,464)]==rounds
# Tracks use board seconds and the 930 x 720 viewer plane. Reuse model IDs across warps.
def pose(k,s):return dict(next(p for at,p in tracks[k] if at==s))
def key(k,s,p):
    tracks[k][:]=sorted([(a,v) for a,v in tracks[k] if a!=s]+[(s,p)])
def place(k,s,points,src):
    p=pose(k,src)
    assert len(p)==len(points)
    key(k,s,{u:(x,y,p[u][2]) for u,(x,y) in zip(p,points)})
for at in (60,):key('z',at,{(9,0):(720,197,18.57)})
place('o',136.5,[(733,221),(762,211),(785,204)],108)
place('b',142.2,[(733,249),(764,246),(800,241),(781,278)],140)
tracks['b'][:]=[(a,p) for a,p in tracks['b'] if a!=140]
# Don't remove Terminators during the sweep against the Veterans.
key('t',186,pose('t',175))
key('t',225,{u:p for u,p in pose('t',175).items() if u[0]==4 or u[1]==0})
place('g',191.3,[(205,495),(224,479),(190,476),(244,506),(227,528),(202,528),(177,527)],162)
# Keep five Guardsmen and the Captain until the turn-four volley.
for at in (193,234,266):
    p=pose('g',at)
    x,y,_=p[(2,3)]
    p[(2,4)]=(x+24,y+8,11.07)
    key('g',at,p)
key('g',284.25,{u:p for u,p in pose('g',266).items() if u[0]==20})
# Stage the advance before Overwatch, then the final charge into contact.
for k,x,y in [('v',483,356),('a',591,334),('g',391,514)]:
    p=pose(k,160 if k=='v' else 185 if k=='a' else 234)
    key(k,250,p)
    key(k,250.24,{u:(x+(i%3)*26,y+(i//3)*27,v[2]) for i,(u,v) in enumerate(p.items())})
key('v',250.75,{u:p for u,p in pose('v',250.24).items() if u!=(0,4)})
key('o2',274,{})
key('o2',275.2,{})
tracks['i'][:]=[(247 if a==243 else a,p) for a,p in tracks['i']]
key('v',250.46,pose('v',250.24))
key('a',317,pose('a',304))
key('g',193,{u:v for u,v in pose('g',191.3).items() if u in pose('g',193)})
key('o2',275.64,pose('o2',291))
key('w',300,pose('w',257))
place('w',303.8,[(46,314),(41,351),(78,328),(64,386)],300)
key('i',294,{})
key('i',307.6,pose('i',309))
key('a',320,{u:p for u,p in pose('a',304).items() if u[0]==21})
key('a',324,{})
key('r',314,pose('r',309))
key('r',316.2,{u:(x+34,y+20,r) for u,(x,y,r) in pose('r',323).items()})
key('r',319.9,pose('r',316.2))
key('r',322,{u:(x-14,y,r) for u,(x,y,r) in pose('r',323).items()})
effects=[e for e in effects if e[0] not in (125,138,184,189,315)]+[
 (136,'o','z',1.65),(142,'b','o',2.4),(183.5,'n','a',2),(191.4,'g','l',2.2),(322,'r','a',1.8)]
hits=[(185,'a') if k==186 else (144.8,'o') if k==141 else (k,v) for k,v in hits]
key('o',144.8,{})
tracks['o'][:]=[(a,p) for a,p in tracks['o'] if a!=141]
