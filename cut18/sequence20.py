"""Cut 17's frame clock is shared by the three new passes."""
from pathlib import Path
import sys,json,os
repo=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(repo/'cut15'))
import reel as film
import publish as prior
base=repo/'cut17/review'
track=json.loads((base/'review-data.js').read_text('utf8')[13:].strip().rstrip(';'))
duration=589
frames=duration*24
parts=film.parts
by=film.by
assert film.duration==duration<600
def paths(v):
    assert v in (18,19,20)
    w=repo/f'work/cut{v}'
    out=repo/f'cut{v}/review'
    for folder in (w,out):folder.mkdir(exist_ok=True,parents=True)
    return w,out,f'Blood-Angels-vs-Necrons-Cut{v}'
# Relative editorial windows replace the old narrator, retaining the table and vox.
new={
 's206':(9,[(.46,'Two command points. The Veterans have to wait.'),(3.64,'The Nightbringer cuts down three.'),(6.52,'Only two get to fight.')]),
 's239':(13,[(6.48,'That secures fifteen for Andrew.'),(8.94,'The resurrection orb and Reanimator restore eight more wounds.')]),
 's252':(3,[(.06,'The centre is back to full strength.')]),
 'return':(6,[(.21,'John left survivors in the centre.'),(2.85,'Now his bikes face the whole firing line.')]),
 's399':(13,[(.29,'John\'s fourth turn. His second pack races down the left.'),(3.9,'The Veterans charge again. Szeras falls.'),(6.68,'Inceptors drop onto Andrew\'s home objective.'),(9.97,'They hold their fire and stay hidden.')]),
 's412':(12,[(.34,'They score Behind Enemy Lines.'),(3.28,'Add the kills and the ground he holds.'),(6.35,'Twenty-one points in a single turn.'),(9.02,'From thirteen down to eight ahead.')]),
 'edges':(6,[(.12,'Two cards. Opposite edges.'),(2.84,'The left flank is wide open for the bikes.')]),
 's473':(7,[(.22,'Andrew still has four points pending.'),(3.26,'That would tie the game.'),(5.11,'John needs one more.')]),
 's511':(8,[(.38,'Move the ATV a little further out.'),(3.64,'It risks more fire, but it could deny that landing.')]),
 's534':(15,[(.4,'The first bike squad died in the centre.'),(3.84,'The second lived to carry the Beacon.'),(7.18,'With the Inceptors scoring Outflank, that’s ten points.'),(11.48,'The winning margin? Just six.')])}
starts={'s239':6.29}
table_start=547.49
tempo=.91
def heard(offset):return round(table_start+offset/tempo,3)
exchange=[
 (0,1.16,'If you have him here or something…'),
 (1.16,1.58,'Yeah.'),
 (1.58,4.04,'And I have to bring the Sanguinary Guard over and the bikes over…'),
 (4.04,6.04,'And the Terminators… / Oh, then all the guys are killing you.'),
 (6.04,8.17,'Then you’re obliterating me with the shooting.')]
def revised(p):
    return p['sec']+starts.get(p['key'],0)
def labels():
    result=[]
    for p in parts:
        a,b,k=p['sec'],p['end'],p['key']
        if k in new:
            assert new[k][0]==p['length']
            voices=[json.loads((repo/f'cut18/{v}/{k}.json').read_text('utf8')) for v in ('voice','alternate')]
            for (t,u,s),(_,e,_) in zip(*voices,strict=True):
                assert a+t>=revised(p) and max(u,e)<=p['length']
                result.append([round(a+t,3),round(a+max(u,e),3),s])
            b=revised(p)
        if k=='debrief':
            b=table_start
            result.extend([heard(i),heard(j),'[TABLE] '+s] for i,j,s in exchange)
        result.extend(row for row in track['lines'] if a<=row[0]<b)
    result.sort()
    assert all(i[1]<=j[0] for i,j in zip(result,result[1:]))
    return result
def original(k):
    return film.paths(prior.version(k,17))[0]/(k+'.mp4')
def captions(k):
    p=by[k]
    return [(a-p['sec'],b-p['sec'],s) for a,b,s in labels() if p['sec']<=a<p['end']]
