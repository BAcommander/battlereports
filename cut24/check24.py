"""Verify the cut against the brief, both listening options and the final MP4 clocks."""
from edit24 import *
import csv
import sync24
sys.path.insert(0,str(repo/'skills/ba-battle-report/scripts'))
from check_media import check
assert {k for k in words if words[k]!=prev.words[k]}==set(updates)
assert all(words[k]==v['text'] for k,v in load(here/'protected-lines.json').items())
assert len(events)==193 and all(a['out23']<=b['in23'] for a,b in zip(events,events[1:]))
assert all(r['in23']==r['start'] and r['out23']==r['end'] for r in events if r['kind']=='Table')
player=json.loads((out/'review-data.js').read_text('utf8').strip().removeprefix('const edit = ').removesuffix(';'))
assert player['lines']==[[e['in23'],e['out23'],e['text']] for e in events]
assert player['chapters']==track['chapters']
assert all(a['end']<=b['sec'] for a,b in zip(player['sources'],player['sources'][1:]))
revised=load(here/'timeline.json')
assert [[r['start'],r['end'],r['text']] for r in revised]==player['lines']
subs=(out/(name+'.srt')).read_text('utf8').strip().split('\n\n')
assert len(subs)==len(events)
for i,(cue,r) in enumerate(zip(subs,events),1):
    assert cue.splitlines()==[str(i),stamp(r['in23'])+' --> '+stamp(r['out23']),r['text'].strip()]
planned=plan()
cues=planned['reused']+[c for b in planned['batches'] for c in b['takes']]
assert sorted((c['id'],c['text'],c['filmStart'],c['filmEnd']) for c in cues)==[
    (e['id'],e['text'],e['in23'],e['out23']) for e in events if e['kind']=='Narration']
with (here/'effects.csv').open() as f:
    hits={(r['layer'],round(float(r['film_s'])*24)) for r in csv.DictReader(f)}
for hit in sync24.melee:
    assert (hit.sound,round(hit.sec*24)) in hits
for shot in sync24.shots:
    for j in range(shot.count):
        assert (shot.kind,round((shot.sec+shot.gap*j)*24)) in hits
for key,t in [('Szeras vocal collapse',sync24.szeras),('Ballistus detonation',sync24.dread),('Centre Ground',sync24.ground)]:
    assert (key,round(t*24)) in hits
print('Verified script, radio and table timings, revised source links and combat cue alignment.')
if '--review-only' not in sys.argv:
    from scene24 import pieces
    for t in (325.55,326,329,333,337,341,345,351,358):
        crawler=next(q for q in pieces('r',t) if q[4]==(22,1))
        assert crawler[:2]==(465,360)
    for v in ('voice','alternate'):
        takes=load(work/(v+'.json'))
        assert len(takes)==144 and all(r[2]==words[k] for k,r in takes.items())
    check(out/(name+'.mp4'),14376,3,chapters=track['chapters'])
check(out/'Review-720p.mp4',14376,1,chapters=track['chapters'])
check(out/'Female-narration.m4a',14376,1,True)
check(out/'Highlights.mp4',1440,1)
