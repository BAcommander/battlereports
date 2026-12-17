"""Cut 08. Editing and review use film seconds. Reuse the original board clock."""
import sys
from pathlib import Path
sys.path.insert(1,str(Path(__file__).resolve().parents[1]))
from cut07 import timeline as v7
from cut07.timeline import *
sys.path.append(str(v7.root))
root=Path(__file__).resolve().parent
work=root.parent/'work'/'cut08'
out=root/'review'
for d in (work,out):d.mkdir(exist_ok=True,parents=True)
stem='Blood-Angels-vs-Necrons-Cut08'
duration=539
def filmsec(s):return s+6 if s>=455 else s
def take_path(folder,sec):
    new=root/folder/f'{sec:03}.wav'
    return new if new.exists() else v7.take_path(folder,sec-6 if sec>=461 else sec)
comms={**v7.comms,'@wrath':('Chaplain','None shall stand!','wrath.wav',1.48),
       '@gold':('Sanguinary Guard','On wings of fire!','gold.wav',1.67)}
def spoken(k):
    if k in comms:return '['+comms[k][0].upper()+']  '+comms[k][1]
    return v7.spoken(k)
def captions_at(r):
    for a,b,s in v7.captions_at(r):yield a,b,spoken(s)
rows=[dict(r,sec=filmsec(r['sec']),end=filmsec(r['end'])) for r in v7.rows]
rows[-1]['end']=duration
by_sec={r['sec']:r for r in rows}
by_sec[442].update(heading="Opposite edges and control")
by_sec[331].update(focus=['s','v','a','g'])
by_sec[133].update(detail='Two charges',stat='9 inches each')
for r in rows:
    r['lines']=json.loads(take_path('voice',r['sec']).with_suffix('.json').read_text())
    r['narration']=' / '.join(spoken(k) for a,b,k in r['lines'])
slots={k:(r['sec']+a,r['sec']+b) for r in rows for a,b,k in r['lines'] if k.startswith('@')}
assert slots.keys()==set(comms)|set(live)
chapters=sorted([(filmsec(t),s) for t,s in v7.chapters]+[(455,"John's three objectives"),(526,"From the table")])
board_rows=[dict(r,sec=oldrow['sec'],end=r['end']-(6 if r['sec']>=461 else 0)) for r,oldrow in zip(rows,v7.rows)]
# Two short legs keep each Destroyer on screen through the charge.
key('o',132.4,pose('o',108))
place('o',134.65,[(781,131),(806,137),(835,142)],108)
key('s',262,pose('s',175))
key('s',264.7,pose('s',268))
# One continuous advance. Lock in the destinations before the Veterans fight.
tracks['w'][:]=[(t,p) for t,p in tracks['w'] if t!=302]
for k,src in [('s',268),('f',257)]:
    key(k,300,pose(k,src))
    key(k,303.8,pose(k,309))
changed=[11,12,13,15,16,22,23,26,31,32,36,39,41]
def clip(i):
    name=f'long{i:02}.mp4'
    if i not in changed:
        for d in ([v7.work] if i in v7.changed else [v7.work,prior.work]):
            if (d/name).exists():return d/name
    return work/name
