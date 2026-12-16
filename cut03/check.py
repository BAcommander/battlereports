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

from show import home_atv,comms,spoken,calls,assets, chapters, data, duration, fps, groups, names, out, red, root, rows, score, tracks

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
assert score(271)[1:]==(58,56) and score(292)[1:]==(58,71)
assert score(325)[1:]==(79,85) and score(359)[1:]==(95,89)
assert all((root/r['file']).is_file() for r in json.loads((root/'photos.json').read_text()).values())

ui=(out/'review-data.js').read_text(encoding='utf8').strip()
edit=json.loads(ui.removeprefix('const edit = ').removesuffix(';'))
assert [tuple(c) for c in edit['chapters']]==chapters
assert len(edit['stages'])==len(data['stages'])==13
for s,source in zip(edit['stages'],data['stages'],strict=True):
    assert (s['heading'],s['stream'])==(source['title'],source['sourceSeconds'])
    assert 60<=s['sec']<350
for scene,row in zip(edit['scenes'],rows,strict=True):
    assert all(row[k]==v for k,v in scene.items())
    with wave.open(str(root/f"voice/{row['sec']:03}.wav")) as take:
        assert take.getframerate()==24000
        assert abs(take.getnframes()/24000+row['lines'][0][0]-row['lines'][-1][1])<.003
lines=[(r['sec']+a,r['sec']+b,' '.join(spoken(s).split())) for r in rows for a,b,s in r['lines']]
srt=(out/'The-Empty-Corner-Cut03.srt').read_text(encoding='utf8').strip().split('\n\n')
def seconds(stamp):
    h,m,s,ms=map(int,re.split('[:,]',stamp))
    return h*3600+m*60+s+ms/1000
last=0
for (a,b,s),block in zip(lines,srt,strict=True):
    number,span,*text=block.splitlines()
    start,end=map(seconds,span.split(' --> '))
    assert last<=start<end<=duration and abs(start-a)<.002 and abs(end-b)<.002, number
    assert ' '.join(text)==s, number
    last=end
print(f'Checked 93 model identities, 13 stages, {len(rows)} scenes, {len(lines)} captions and 5 rounds.')

assert tracks['z'][0][1]=={(9,0):home_atv}
assert ((home_atv[0]-792)**2+(home_atv[1]-157)**2)**.5<=home_atv[2]+36
assert all(t>140 for t,_ in tracks['z'][1:])
assert {s for r in rows for _,_,s in r['lines'] if s.startswith('@')}==set(comms)
for a,b,_,_,_,scene,j in calls:
    x,y,_=next(r['lines'] for r in rows if r['sec']==scene)[j]
    assert a<=scene+x<scene+y<=b
assert len(edit['cues'])==len(calls)+len(comms)
assert all(0<=r['sec']<duration for r in edit['cues'])
assert all(k in edit['scenes'][6]['narration'] for k in ['Invader','ATV'])
assert 'colorchannelmixer' not in (root/'plates.py').read_text()
assert json.loads((root/'photos.json').read_text())['bike']['file']=='photos/bike.jpg'
if '--timeline' in sys.argv:sys.exit()
def video(path:Path, height:int):
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-show_chapters','-of','json',str(path)]))
    assert float(info['format']['duration'])==duration
    assert [(float(c['start_time']),c['tags']['title']) for c in info['chapters']]==chapters
    assert [float(c['end_time']) for c in info['chapters']]==[c[0] for c in chapters[1:]]+[duration]
    stream=info['streams'][0]
    assert stream['height']==height and stream['width']==height*16//9
    assert stream['r_frame_rate']==f'{fps}/1' and int(stream['nb_frames'])==duration*fps
    mixes=[s for s in info['streams'] if s['codec_type']=='audio']
    assert len(mixes)==(2 if height==1080 else 1)
    assert all(s['channels']==2 and float(s['duration'])==duration for s in mixes)
    if height==1080:
        assert any(s['codec_name']=='mov_text' for s in info['streams'])
    else:
        assert path.stat().st_size<100*1024**2
    if '--decode' in sys.argv:
        subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(path),'-map','0:v','-map','0:a','-f','null','-'],check=True)
    print(f'{path.name} OK, {duration} s, {duration*fps} frames, {len(chapters)} chapters')

video(out/'Review-720p.mp4',720)
master=out/'The-Empty-Corner-Cut03.mp4'
if master.exists() or '--master' in sys.argv:
    video(master,1080)

if '--pack' in sys.argv:
    with ZipFile(root/'The-Empty-Corner-Cut03-Review.zip') as archive:
        page=archive.read('Review.html').decode('utf8')
        links=set(re.findall(r'(?:href|src|poster)="([^"]+)"',page))
        assert links==set(archive.namelist())-{'Review.html'}
        assert "v.querySelectorAll('source')[1]" not in page
        for name in links:
            path=(root if name=='photos.json' else out)/name
            with path.open('rb') as src,archive.open(name) as copy:
                assert hashlib.file_digest(src,'sha256').digest()==hashlib.file_digest(copy,'sha256').digest(),name
        print('Portable review links and all packaged assets verified.')
