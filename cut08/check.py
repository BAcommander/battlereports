"""Check the edit, archived material, review links and encoded media. Run from the repo root."""
import hashlib
import json
import re
import subprocess
import sys
import wave
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from timeline import *

layout=json.loads((assets/'Replay-layout.json').read_text())
with ZipFile(root.parent/'references/Replay-map-tools.zip') as z:
    assert z.testzip() is None
    assert json.loads(z.read('Replay-layout.json'))==layout
assert (layout['width'],layout['height'])==(1395,1080)
assert Counter(m['tool'] for m in layout['marks'])==dict(wall=36,tower=8)
assert (data['width'],data['height'])==(930,720)
assert len(names)==23
ids={k:set().union(*(set(g) for _,g in frames)) for k,frames in tracks.items()}
for side,total in [(True,40),(False,53)]:
    assert sum(len(g) for k,g in ids.items() if red(k)==side)==total
for k,frames in tracks.items():
    for t,models in frames:
        assert all(0<=x<=930 and 0<=y<=720 and r>0 for x,y,r in models.values()), (groups[k],t)
assert score(273)[1:]==(58,56) and score(295)[1:]==(58,71)
assert score(327)[1:]==(79,85) and score(359)[1:]==(95,89)
assert all((previous/r['file']).is_file() for r in json.loads((previous/'photos.json').read_text()).values())

ui=(out/'review-data.js').read_text(encoding='utf8').strip()
edit=json.loads(ui.removeprefix('const edit = ').removesuffix(';'))
assert [tuple(c) for c in edit['chapters']]==chapters
assert len(edit['stages'])==len(data['stages'])==13
for s,source in zip(edit['stages'],data['stages'],strict=True):
    assert (s['heading'],s['stream'])==(source['title'],source['sourceSeconds'])
    assert 60<=s['sec']<455
assert len(rows)==42 and duration==539
for scene,row in zip(edit['scenes'],rows,strict=True):
    assert all(row[k]==v for k,v in scene.items())
    for folder in ['voice','alternate']:
        with wave.open(str(take_path(folder,row['sec']))) as take:
            assert take.getframerate()==24000
            timings=json.loads(take_path(folder,row["sec"]).with_suffix(".json").read_text())
            assert [(a,s) for a,b,s in timings]==[(a,s) for a,b,s in row["lines"]]
            assert abs(take.getnframes()/24000+timings[0][0]-(row["end"]-row["sec"]))<.003
lines=[(r['sec']+a,r['sec']+b,' '.join(spoken(s).split())) for r in rows for a,b,s in captions_at(r)]
srt=(out/'Blood-Angels-vs-Necrons-Cut08.srt').read_text(encoding='utf8').strip().split('\n\n')
def seconds(stamp):
    h,m,s,ms=map(int,re.split('[:,]',stamp))
    return h*3600+m*60+s+ms/1000
last=0
for (a,b,s),block in zip(lines,srt,strict=True):
    number,span,*text=block.splitlines()
    start,end=map(seconds,span.split(' --> '))
    assert last<=start<end<=duration and abs(start-a)<.002 and abs(end-b)<.002, number
    assert ' '.join(' '.join(text).split())==s, number
    last=end
assert [(a,b,' '.join(s.split())) for a,b,s in edit['lines']]==[(round(a,3),round(b,3),s) for a,b,s in lines]
assert slots['@contact']==(109.7,111.266)
assert all('Nightbringer' not in s for a,b,s in lines if a<106.98)
print(f'Checked 93 model identities, 13 stages, {len(rows)} scenes, {len(lines)} captions and 5 rounds.')

assert tracks['z'][0][1]=={(9,0):(720,197,18.57)}
assert len(slots)==27 and len(live)==4 and len(comms)==23
assert len(edit['rolls'])==4 and len(edit['cues'])==len(comms)+len(calls)==34
assert len(edit['roster'])==23
assert sorted(r['idx'] for r in edit['roster'])==list(range(23))
for r in edit['roster']:
    scene=next(a for a in rows if a['sec']<=r['sec']<a['end'])
    assert portrait_at(r['sec'],scene)==keys[r['idx']]
for k,(a,b) in slots.items():
    assert 0<a<b<duration
    if k in live:
        raw=previous/'shots'/(k[1:]+'.wav')
        with wave.open(str(raw)) as w:assert abs(w.getnframes()/48000-(b-a))<.002
        assert (old.root/'shots'/(k[1:]+'.mp4')).is_file()
for a,b,who,name,desc,start,src in calls:
    scene=next(r for r in rows if r['sec']==start)
    assert start<=a<b and b<=scene['end'],name
    assert any(c['heading']==name and c['stream']==src for c in edit['cues'])
def ids_at(k,t):
    return {v[-1] for v in pieces(k,board_time(t))}
assert len(ids_at('t',133))==6 and len(ids_at('t',136.2))==4
assert len(ids_at('a',203))==6 and len(ids_at('a',205))==3
assert ids_at('m',345)=={(18,0)}
assert not ids_at('o2',350) and len(ids_at('o2',354.6))==3
assert len(ids_at('g',366))==6 and ids_at('g',374)=={(20,0)} and not ids_at('g',379)
assert not ids_at('v',423) and ids_at('a',425)=={(21,0)}
assert not ids_at('a',429)
for t,b,n,reason in ledger:
    assert score(board_time(t))[1:]==(b,n)
for k in ('a','v','g'):
    def location(s):return center(list(pieces(k,board_time(s))))
    assert math.dist(location(307),location(309.9))>100
    assert location(309.9)==location(312)
assert score(board_time(464))[1:]==(95,89)
assert all(abs(board_time(film_time(i))-i)<.001 for i in range(416))
assert edit['chapters'][0][1]==title
assert all('Nightbringer' not in s['narration'] for s in edit['scenes'] if s['sec']<98)
assert all('Empty Corner' not in p.read_text(encoding='utf8') for p in [out/'Review.html',out/'review-data.js',root/'render.py'])
assert 'colorchannelmixer' not in (previous/'plates.py').read_text()
assert len({s['file'] for s in json.loads((previous/'photos.json').read_text()).values()})==25
print('Checked 23 portraits, 23 unit lines, 11 command decisions, four live rolls and both voice timelines.')
assert not ids_at('a',179.9) and len(ids_at('a',181.5))==6
assert math.dist(center(list(pieces('a',board_time(181.3)))),center(list(pieces('a',board_time(184.3)))))>100
assert len(ids_at('m',246))==14
assert ids_at('y',327.1) and not ids_at('y',328.5)
def near(t):
    return sum(math.dist((x,y),(548,476))<=36 for x,y,*_ in pieces('r',board_time(t)))
assert near(431)>=near(427)+5
for folder in ['voice','alternate']:
    last=json.loads(take_path(folder,516).with_suffix('.json').read_text())[-1]
    assert 516+last[1]<536
for k,(a,b) in v7.slots.items():
    if k!='@forward':assert slots[k]==(filmsec(a),filmsec(b))
for n in range(141*24,146*24):
    ps=list(pieces('o',board_time(n/24)))
    assert len(ps)==3 and min(p[3] for p in ps)==1
assert pose('s',262)!=pose('s',264.7)
assert all(k!=302 for k,p in tracks['w'])
print('Verified charge, revival, volley, consolidation and both voice tails.')
if '--timeline' in sys.argv:sys.exit()
def media(path,height=None):
    cmd=['ffmpeg','-hide_banner','-nostats','-xerror','-i',str(path)]
    if height:cmd.extend(['-map','0:v','-map','0:a'])
    if '--decode' not in sys.argv:cmd.extend(['-t','0.1'])
    log=subprocess.run(cmd+['-f','null','-'],stderr=subprocess.PIPE,check=True).stderr.decode('utf8','replace')
    meta=log.split('Stream mapping:')[0]
    assert 'Duration: 00:08:59.00' in meta
    assert meta.count('Audio: aac')==(3 if height==1080 else 1)
    if height:
        assert f'{height*16//9}x{height}' in meta and '24 fps' in meta
        assert meta.count('Chapter #')==len(chapters)
        if height==1080:assert 'Subtitle: mov_text' in meta
        else:assert path.stat().st_size<100*1024**2
        if '--decode' in sys.argv:assert 'frame=12936' in log.replace(' ','')
    print(path.name,'OK',flush=True)

media(out/'Male-narration.m4a')
if (out/(stem+'.mp4')).exists() or '--master' in sys.argv:media(out/(stem+'.mp4'),1080)
if '--master-only' in sys.argv:sys.exit()
media(out/'Review-720p.mp4',720)
if '--pack' in sys.argv:
    with ZipFile(root/'Blood-Angels-vs-Necrons-Cut08-Review.zip') as archive:
        page=archive.read('Review.html').decode('utf8')
        links=set(re.findall(r'(?:href|src|poster)="([^"]+)"',page))
        links.update(re.findall(r"url\('([^']+)'\)",page))
        assert links==set(archive.namelist())-{'Review.html'}
        assert "v.querySelectorAll('source')[1]" not in page
        for name in links:
            path=(previous if name=='photos.json' else root.parent/'references' if name.endswith('.txt') else out)/name
            with path.open('rb') as src,archive.open(name) as copy:
                assert hashlib.file_digest(src,'sha256').digest()==hashlib.file_digest(copy,'sha256').digest(),name
        print('Portable review links and all packaged assets verified.')
