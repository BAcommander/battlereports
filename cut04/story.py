"""The cut clock is independent of Andrew's original replay and the stream."""
from voices import comms, live, spoken, calls, decisions
from pathlib import Path
import csv, json, functools, math, itertools, sys
root=Path(__file__).resolve().parent
sys.path.append(str(root.parent/'cut03'))
from cut03.show import (fps, names, tracks, score, home_atv, groups, data, assets,
    tc, ease, pieces, cam, center, red, effects, hits, rounds)
work=root.parent/'work'/'cut04'
out=root/'review'
work.mkdir(exist_ok=True,parents=True)
duration=520
title='Blood Angels vs Necrons'
stem='Blood-Angels-vs-Necrons-Cut04'
chapters=[(0,title),(20,'John • Blood Angels'),(40,'Andrew • Necrons'),(60,'Round 1 • Deployment'),(98,'Round 2 • Behind the lines'),(185,'The first roll'),(221,'Round 3 • Reanimation'),(259,'The intervention'),(307,'Into the centre'),(350,'Round 4 • Overwatch'),(406,'Round 5 • The redraw'),(455,'Final score'),(465,'Lessons from the battle'),(510,'BA Commander')]
rows=list(csv.DictReader((root/'script.tsv').open(encoding='utf8'),delimiter='|'))
for i,r in enumerate(rows):
    for k in ['sec','round','stream']:r[k]=int(r[k])
    r['end']=int(rows[i+1]['sec']) if i<len(rows)-1 else duration
    r['focus']=r['focus'].split()
    r['lines']=json.loads((root/f"voice/{r['sec']:03}.json").read_text())
    assert ' / '.join(s[2] for s in r['lines'])==r['narration'],r['sec']
    assert r['sec']+r['lines'][-1][1]<r['end']
    r['narration']=' / '.join(spoken(s[2]) for s in r['lines'])
slots={key:(r['sec']+a,r['sec']+b) for r in rows for a,b,key in r['lines'] if key.startswith('@')}
assert slots.keys()==set(comms)|set(live)
# Piecewise sync. Hold or slow the corresponding moment during the table inserts.
clock=[(0,0),(98,98),(101.5,101.5),(110,104),(114,108),(120,111),(185,176),
 (193,178.8),(197,181),(200,182.5),(209,188),(221,200),(233,201.3),(239,203),
 (246,213),(259,226),(270,228),(277,237),(291,239),(299,241),(307,250),
 (319,251),(331,262),(342,269),(350,275),(363,277),(367,281),(374,284.45),
 (379,285.2),(381,288),(406,313),(418,314),(430,325),(520,415)]
def interpolate(t,intervals):
    for (a,b),(u,v) in itertools.pairwise(intervals):
        if t<=u:return b+(t-a)*(v-b)/(u-a)
    return intervals[-1][1]
def board_time(t):return interpolate(t,clock)
def film_time(t):return interpolate(t,[(b,a) for a,b in clock])
keys='vets term guard inceptor termchap bike chaplain dread speeder atv immortal warden ophydian reanimator barge night szeras nekrosor plasmancer thunder captain jump crawler'.split()
portraits=dict(zip(keys,names,strict=True))
portraits.update(guard='Sanguinary Guard',termchap='Terminator Chaplain',thunder='Storm Speeder Thunderstrike',barge='Catacomb Command Barge',crawler='Canoptek Tomb Crawlers')
def tone_index(key):return keys.index(key) in (0,1,2,3,4,5,6,7,8,9,19,20,21)
# Actual card boundaries include supporting units inside each scene.
switches={60:[(0,'speeder'),(3,'captain'),(6.4,'atv')],85:[(0,'bike'),(4,'dread')],
 98:[(0,'atv'),(8.65,'night'),(12.3,'ophydian'),(16.3,'atv')],
 133:[(0,'term'),(3,'dread')],159:[(0,'bike'),(5,'captain')],
 172:[(0,'thunder'),(5.3,'inceptor'),(9.2,'term')],185:[(0,'term'),(9.7,'termchap')],
 221:[(0,'immortal'),(6.5,'reanimator')],233:[(0,'reanimator'),(7.1,'barge')],
 246:[(0,'warden'),(5.4,'immortal')],319:[(0,'thunder'),(3.8,'bike'),(7,'nekrosor')],
 331:[(0,'immortal'),(4.5,'jump')],363:[(0,'immortal'),(5.1,'guard'),(9,'captain')],
 393:[(0,'vets'),(4,'szeras'),(7,'inceptor')],406:[(0,'barge'),(8.9,'reanimator')],
 442:[(0,'bike'),(6.8,'inceptor')]}
def cards(r):return switches.get(r['sec'],[(0,r['photo'])])
def portrait_at(t,r):return next(k for a,k in reversed(cards(r)) if t-r['sec']>=a)

# Hold back the result in both captions and card until it is said on the table.
phrases={
 '@hits':[(0,'[Dice roll]'),(3.39,'Six hits.')],
 '@rise':[(0,"So it's two D3 for the Immortals."),(3.14,'Gives them three…'),(4.03,'Five guys back.')],
 '@eight':[(0,'And it is…'),(2.31,'An eight. They love it.')],
 '@ones':[(0,'[Dice roll]'),(1.71,'Oh, four ones! There we go, come on!'),(4.71,'Five ups.'),(6.57,'Dead.')]
}
def live_words(key,elapsed):
    return next(w for at,w in reversed(phrases[key]) if elapsed+.0001>=at)
def captions_at(r):
    for a,b,k in r['lines']:
        if k in live:
            for (at,words),(end,_) in itertools.pairwise(phrases[k]+[(b-a,'')]):
                yield a+at,a+end,'['+live[k][0].upper()+'] '+words
        else:yield a,b,spoken(k)
