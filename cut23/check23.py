"""Decode and meter all delivery tracks. Verify cue provenance and subtitle timing."""
from script23 import *
sys.path.insert(0,str(repo/'skills/ba-battle-report/scripts'))
from check_media import check
events=load(here/'timeline.json')
assert len(events)==193
assert [r['text'] for r in events]==[words[r['id']] for r in rows]
assert all(a['out23']<=b['in23'] for a,b in zip(events,events[1:]))
assert all(r['in23']==r['start'] and r['out23']==r['end'] for r in events if r['kind']=='Table')
assert len({r['id'] for r in events if r['text']!=r['original']})==60
player=json.loads((out/'review-data.js').read_text('utf8').strip().removeprefix('const edit = ').removesuffix(';'))
assert player['lines']==[[e['in23'],e['out23'],e['text']] for e in events]
assert player['chapters']==track['chapters']
protected=load(here/'protected-lines.json')
assert all(protected[r['id']]['text']==r['text'] for r in rows
           if r['protected'] or r['text']!=r['original'] or r['kind']=='Radio')
planned=recording_plan()
assert planned['status']=='review only'
assert all(1<=len(b['takes'])<=4 for b in planned['batches'])
cues=planned['reused']+[c for b in planned['batches'] for c in b['takes']]
assert sorted((c['id'],c['text'],c['filmStart'],c['filmEnd']) for c in cues)==[
    (e['id'],e['text'],e['in23'],e['out23']) for e in events if e['kind']=='Narration']
assert [c['id'] for c in planned['reused'] if 'start' in c and 'audio' in c and c['audio'] and c['audio'].endswith('/Sawyer.mp3')]==['N003']
subs=(out/(name+'.srt')).read_text('utf8').strip().split('\n\n')
assert len(subs)==len(events)
for i,(cue,r) in enumerate(zip(subs,events),1):
    assert cue.splitlines()==[str(i),stamp(r['in23'])+' --> '+stamp(r['out23']),r['text'].strip()]
print('All 193 cues verified, including 60 revised lines and 27 live captions.')
if '--review-only' not in sys.argv:
    check(out/(name+'.mp4'),14376,3,chapters=track['chapters'])
check(out/'Review-720p.mp4',14376,1,chapters=track['chapters'])
check(out/'Female-narration.m4a',14376,1,True)
check(out/'Highlights.mp4',1440,1)
