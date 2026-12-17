"""Cut 07 uses the original edit clock until a three-second hold on the end card."""
import sys
from pathlib import Path
sys.path.insert(1,str(Path(__file__).resolve().parents[1]))
from cut06 import timeline as prior
from cut06.timeline import *
sys.path.append(str(prior.root))
root=Path(__file__).resolve().parent
work=root.parent/'work'/'cut07'
out=root/'review'
for d in (work,out):d.mkdir(exist_ok=True,parents=True)
stem='Blood-Angels-vs-Necrons-Cut07'
duration=523
def take_path(folder,sec):
    new=root/folder/f'{sec:03}.wav'
    return new if new.exists() else prior.take_path(folder,sec)
rows=[dict(r) for r in prior.rows]
rows[-1]['end']=duration
by_sec={r['sec']:r for r in rows}
for r in rows:
    r['lines']=json.loads(take_path('voice',r['sec']).with_suffix('.json').read_text())
    r['narration']=' / '.join(spoken(k) for a,b,k in r['lines'])
slots={k:(r['sec']+a,r['sec']+b) for r in rows for a,b,k in r['lines'] if k.startswith('@')}
assert slots==prior.slots
by_sec[172].update(focus=['f','i','n','a','t'])
by_sec[197].update(stream=5900)
by_sec[319].update(stream=8880)
by_sec[495].update(detail='The winning margin',stat='10 VP  /  Won by 6',heading='The second pack')
switches.update({172:[(0,'thunder'),(3.6,'inceptor'),(7.45,'vets'),(11.5,'term')],
                 319:[(0,'thunder'),(4.5,'bike'),(9.2,'nekrosor')]})
# Stage the jump infantry in open ground, then close the distance to the shard.
contact=pose('a',170)
key('a',170.98,{})
key('a',170,{})
key('a',172.23,{u:(x-126,y-30,r) for u,(x,y,r) in contact.items()})
key('a',175,contact)
# Hold the target through the last pair of rounds and remove the old melee cue.
tracks['y'][:]=[(259.14 if t==258 else t,p) for t,p in tracks['y']]
effects=[e for e in effects if e[1:3]!=('w','y')]
hits=[(259.14 if k=='y' else t,k) for t,k in hits if k!='n']
# Draw five Immortals onto the near side of the central marker after the charge.
for at in [323,347]:
    p=pose('r',at)
    for i,(x,y) in zip([2,3,4,5,6],[(527,458),(553,447),(570,461),(543,478),(565,488)]):
        p[10,i]=(x,y,p[10,i][2])
    key('r',at,p)
key('r',324.9,pose('r',323))
key('r',323,pose('r',322))
# Keep the hit count hidden until John's table call.
phrases['@hits']=[(0,'[Dice roll]'),(3.39,'Six hits.')]
changed=[5,8,11,14,15,16,19,20,22,23,25,29,34,35,36,39,40,41]
