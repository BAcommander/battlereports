"""Cut 09 fixes the ledger. Cuts 10 and 11 inherit its evidence and film clock."""
import os,sys
from pathlib import Path
sys.path.insert(1,str(Path(__file__).resolve().parents[1]))
from cut08 import timeline as v8
from cut08.timeline import *
sys.path.append(str(v8.root))
version=int(os.environ.get('BA_PASS','9'))
assert version in (9,10,11)
here=Path(__file__).resolve().parent
root=here.parent/f'cut{version:02}'
work=here.parent/'work'/root.name
out=root/'review'
for d in (work,out):d.mkdir(exist_ok=True,parents=True)
stem=f'Blood-Angels-vs-Necrons-Cut{version:02}'
def take_path(folder,sec):
    p=here/folder/f'{sec:03}.wav'
    return p if p.exists() else v8.take_path(folder,sec)
rows=[dict(r) for r in v8.rows]
by_sec={r['sec']:r for r in rows}
for r in rows:
    r['lines']=json.loads(take_path('voice',r['sec']).with_suffix('.json').read_text())
    r['narration']=' / '.join(spoken(k) for a,b,k in r['lines'])
slots={k:(r['sec']+a,r['sec']+b) for r in rows for a,b,k in r['lines'] if k.startswith('@')}
assert slots==v8.slots
by_sec[381].update(stream=10520)
by_sec[259].update(detail='Maximum move',stat='6 inches')
by_sec[246].update(detail='Outriders',stat='Squad lost')
by_sec[430].update(stream=12560)
by_sec[442].update(heading='Opposite edges')
by_sec[331].update(stream=9080)
by_sec[342].update(stream=9480)
# Board clock is unchanged through the 07:35 insert. Final tally uses the older
# result animation clock. Publish its screen times in audit.py.
ledger=[
 (0,10,10,''),(81.7,10,13,'Central objective'),(98.72,10,23,'Take and Hold  /  2 objectives'),
 (153.55,10,31,'Bring It Down + Behind Enemy Lines'),(156,10,34,'Central objective'),
 (162.35,18,34,'Two objectives'),(214.2,26,34,'Engage + Forward Position'),
 (217,29,34,'New objective'),(241.15,29,49,'Take and Hold  /  3 objectives'),
 (279.96,34,49,'A Grievous Blow'),(300.1,34,54,'Assassination'),(302.6,34,56,'Display of Might'),
 (307.3,42,56,'Two objectives'),(328.1,45,56,'Purge the Foe'),(330.5,55,56,'Plunder + Assassination'),
 (333.05,58,56,'New objective'),(350.3,58,61,'Take and Hold'),
 (381.68,58,66,'Engage + No Prisoners'),(385.54,58,71,'Forward Position'),
 (394,66,71,'Two objectives'),(399.3,71,71,'Purge + No Prisoners'),
 (403.45,79,71,'Objective + Display + Behind Enemy Lines'),
 (428.15,79,80,'Primary objectives'),(430.6,79,85,'Centre Ground'),
 (447.35,84,85,'Beacon'),(451.9,89,85,'Outflank'),(458.55,95,85,'Primary cap'),(461.35,95,89,'Burden of Trust')]
def score(t):
    a,b,n,_=next(r for r in reversed(ledger) if board_time(r[0])<=t+.00001)
    return board_time(a),b,n
assert [score(board_time(x))[1:] for x in (0,97,220,349,405,464)]==rounds
# CP display uses the actual intervention window. Unit targets stay separate.
calls=[(333,337.45,w,a,c,s,9080) if s==331 else (a0,b,w,a,c,s,3240 if s==120 else src)
       for a0,b,w,a,c,s,src in v8.calls]
# Keep the three outcomes hidden while the original roll is still audible.
live={k:(*r[:-1],phrases[k][-1][0] if k!='@ones' else r[-1]) for k,r in v8.live.items()}
if version>=10:
    switches.update({73:[(0,'immortal'),(6.1,'szeras')],
       98:[(0,'atv'),(8.65,'night'),(11.58,'dread'),(13.55,'ophydian'),(16.3,'atv')],
       133:[(0,'term'),(2.9,'dread'),(9.56,'ophydian')],
       146:[(0,'chaplain'),(2.7,'bike'),(5.8,'chaplain')],
       159:[(0,'bike'),(6.85,'guard')],259:[(0,'guard')],
       331:[(0,'speeder'),(2.05,'immortal'),(4.89,'jump'),(7.2,'vets'),(9.2,'guard')],
       381:[(0,'ophydian'),(7.45,'term'),(9.2,'bike')]})
board_rows=[dict(r,sec=o['sec'],end=o['end']) for r,o in zip(rows,v8.board_rows)]
accuracy=[12,17,20,21,22,23,25,26,27,31,32,33,34,35,37,38]
visual=[7,9,11,12,13,15,17,19,21,22,23,24,25,26,28,31,32,34,35,36]
# Final blocking pass. Keep the shard at the melee contact point until the
# Terminators clear. Spread the Guard around their Captain. Start the barge
# before the block steps forward and leave space behind Szeras.
spacing=[11,12,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,32]
if version==11:
    # Stop on the inside of the wall beside the ATV, with room for all three.
    place('o',136.5,[(742,174),(756,201),(784,202)],108)
    # Bring the Veterans into the near edge of the unit rather than its centre.
    place('v',266,[(514,449),(510,471),(519,425)],266)
    key('n',225,pose('n',182))
    key('n',182,pose('n',175))
    for t in [234,250]:
        p=pose('g',t)
        p[2,4]=(230,636,p[2,4][2])
        key('g',t,p)
    place('u',281,[(617,484)],210)
    place('c',281,[(512,610)],209)
# Route the left pack through the gap in two files without a mid-move stop.
def pieces(k,t):
    if version!=11 or k!='w' or not 300<t<303.8:
        yield from v8.pieces(k,t)
        return
    start=pose('w',300)
    finish=pose('w',303.8)
    for uid,(x,y,r) in start.items():
        u,v,_=finish[uid]
        lane,lead={(5,0):(28,.065),(5,1):(67,-.065),(5,2):(63,.15),(6,0):(27,-.02)}[uid]
        f=(t-300)/3.8
        frac=ease(f)+lead*math.sin(f*math.pi)**2
        py=y+(v-y)*frac
        px=x+(lane-x)*ease((py-y)/(208-y))
        px+=(u-lane)*ease((py-285)/(v-285))
        yield px,py,r,1,uid
changed=accuracy if version==9 else visual if version==10 else spacing
def clip(i):
    name=f'long{i:02}.mp4'
    if version==11 and i in spacing:return work/name
    if version>=10 and i in visual:return work.parent/'cut10'/name
    if i in accuracy:return work.parent/'cut09'/name
    if version==11:return work/name
    return v8.clip(i)
