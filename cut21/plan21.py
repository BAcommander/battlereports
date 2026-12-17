"""Cut 21. Editorial anchors use the Cut 20 frame clock. Only shift on output."""
import sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
repo=root.parent
sys.path.insert(0,str(repo/'cut18'))
import sequence20 as Q
work=repo/'work/cut21'
out=root/'review'
for folder in (work,out):folder.mkdir(exist_ok=True,parents=True)
stem='Blood-Angels-vs-Necrons-Cut21'
base=repo/'cut20/review'
track=json.loads((base/'review-data.js').read_text('utf8')[13:].strip().rstrip(';'))
def shift(t,end=False):
    return round(t+sum(d for a,d in [(112,4.5),(164,5.5)] if t>a or (t==a and not end)),3)
parts=[]
for p in Q.parts:
    a=p['sec']
    if a in (112,164):
        key,title=('hammers','The hammer squad') if a==112 else ('shard','The target')
        parts.append(dict(key=key,heading=title,sec=shift(a,True),end=shift(a),length=shift(a)-shift(a,True),round=2,stream=p['stream']))
    parts.append(dict(p,sec=shift(a),end=shift(p['end'],True)))
by={p['key']:p for p in parts}
duration=599
assert parts[-1]['end']==duration and all(p['end']==q['sec'] for p,q in zip(parts,parts[1:]))
# Each named replacement owns its window. Anchors can move without changing the line ID.
edits={}
def take(k,a,b,*lines):
    edits[k]=(shift(a),shift(b,True),[(round(shift(t)-shift(a),3),s) for t,s in lines])
take('breach',0,6,(.32,'One gap in the Blood Angels’ defences.'),(3.03,'A god of death slips through.'))
take('bikes',23.9,30.22,(24,'Six Sanguinary Guard take to the skies.'),(27.08,'Two Outrider squads. Two mounted Chaplains.'))
take('revive',36.7,43.63,(36.76,'Leave one Immortal standing, and the Reanimator can revive the unit.'),(41.06,'The Nightbringer waits in reserve.'))
radio=[[30.32,32.73,'[OUTRIDER]  The Angels of Death ride to war!',36.36],[43.83,45.65,'[IMMORTAL]  Your Immortals awake.',46.36]]
take('home',53.65,59,(53.87,'The Invader ATV guards the Blood Angels’ home objective, tucked behind the wall.'))
take('corner',84,86.57,(84.12,'The wall hides the ATV.'))
take('target',106.9,112,(107.06,'The ATV is their charge target, eight point one inches away.'))
edits['hammers']=(112,116.5,[(.12,'Five Assault Terminators with thunder hammers, led by a Chaplain.')])
take('range',117.68,125,(117.81,'Twelve point one inches from the Nightbringer.'),(121.15,'Just beyond maximum charge range.'))
take('gamble',129.99,132.88,(130.06,'They need two nine-inch charges.'))
take('strike',134.65,138.18,(134.72,'A gamble that pays off. Four wounds off the ATV!'))
# Keep the Chaplain in this exchange. The damage precedes the command expenditure.
take('cost',140.7,143.78,(140.76,'Blood Angels spend one command point to intervene!'))
take('score',147.82,151.72,(147.9,'A solid turn two puts Andrew on thirty-four points.'))
take('go',154.08,162,(154.19,'John’s second turn is a go turn. Assault Doctrine!'),(157.97,'The Sanguinary Guard race eighteen inches towards Andrew’s home.'))
edits['shard']=(168.5,174,[(.16,'Sixteen wounds. John spends a command point for Sustained Hits on the Thunderstrike.')])
take('shoot',164,175.5,(164.15,'The Thunderstrike strips seven wounds. Nine left.'),(167.62,'Overcharged plasma takes one more.'),(170.32,'Vanguard Veterans charge alongside the remaining Terminators and their Chaplain.'))
take('guard',266.42,270.05,(266.48,'The Sanguinary Guard need a charge. Six inches maximum.'))
take('thirst',274.32,281,(274.46,'Thirsty for blood, the Guard surge forward.'),(277.5,'They sweep Andrew’s home objective clean.'))
take('behind',304.1,311,(304.26,'Two kills on Andrew’s turn. No Purge points.'),(307.35,'John’s still well behind. A lot to do this turn.'))
take('centre',311,315.72,(311.12,'The Vanguard Veterans jump to engage the Immortals in the centre.'))
take('loss',316.08,323,(317.86,'Overwatch! Twenty shots. Four hits.'),(320.37,'One Vanguard Veteran falls.'))
take('thirteen',357,365,(357.1,'Thirteen dead Necrons.'),(359.08,'Just the Plasmancer survives, on one wound.'),(361.93,'Twenty-nine points. John leads by two!'))
take('melta',370.08,372.73,(370.16,'The ATV fires Overwatch.'))
take('second',408,411.8,(408.12,'John’s second pack of Outriders races down the left.'))
take('three',495,501,(495.1,'John holds the left flank, the central ruins…'),(498.12,'and Andrew’s home objective.'))
take('cap',501,505.8,(501.04,'That caps his primary, even if the last Destroyer survives.'))
take('screen',513.12,518.14,(513.22,'Tucking the ATV so deep into cover left a gap in John’s deployment zone.'))
take('move',526,529.55,(526.29,'Move the ATV a little further out.'))
relocated=[(315.78,317.754,'[IMMORTAL]  Their armour means nothing.',313.945)]
def keep(a,b):
    return not any(start<=shift(a)<end for start,end,_ in edits.values())
def labels():
    lst=[[shift(a),shift(b,True),s] for a,b,s in Q.labels() if keep(a,b)]
    lst.extend([a,b,s] for a,b,s,_ in radio)
    lst.extend([shift(a),shift(b),s] for a,b,s,_ in relocated)
    for k,(a,b,seq) in edits.items():
        voices=[json.loads((root/v/(k+'.json')).read_text('utf8')) for v in ('voice','alternate')]
        for (t,s),(u,end,line),(r,last,alt) in zip(seq,*voices,strict=True):
            assert t==u==r and s==line==alt and max(end,last)<=b-a,k
            lst.append([round(a+t,3),round(a+max(end,last),3),s])
    lst.sort()
    for i,j in zip(lst,lst[1:]):assert i[1]<=j[0],(i,j)
    verify_edits(lst)
    return lst
def captions(k):
    a=by[k]['sec']
    return [(round(t-a,3),round(u-a,3),s) for t,u,s in labels() if a<=t<by[k]['end']]
def paths(v):
    assert v==21
    return work,out,stem

track["chapters"]=[[shift(t),name] for t,name in track["chapters"]]
def verify_edits(lines):
    protected=json.loads((root/'protected-lines.json').read_text('utf8'))
    actual={k:[s for _,s in seq] for k,(_,_,seq) in edits.items()}
    actual.update({k:[s] for k,(_,_,s,_) in zip(['ride','wake','armour'],radio+relocated,strict=True)})
    for k,locked in protected.items():
        if actual.get(k)!=locked or not all(any(s==x for _,_,s in lines) for x in locked):
            raise ValueError(f'Check with John before changing his protected wording in {k}')
