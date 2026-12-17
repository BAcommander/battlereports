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
from soundtrack import events, music, air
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
assert all((previous/r['file']).is_file() for r in json.loads((previous/'photos.json').read_text()).values())

ui=(out/'review-data.js').read_text(encoding='utf8').strip()
edit=json.loads(ui.removeprefix('const edit = ').removesuffix(';'))
assert [tuple(c) for c in edit['chapters']]==chapters
assert len(edit['stages'])==len(data['stages'])==13
for s,source in zip(edit['stages'],data['stages'],strict=True):
    assert (s['heading'],s['stream'])==(source['title'],source['sourceSeconds'])
    assert 60<=s['sec']<455
assert len(rows)==42 and duration==520
for scene,row in zip(edit['scenes'],rows,strict=True):
    assert all(row[k]==v for k,v in scene.items())
    for folder in ['voice','alternate']:
        with wave.open(str(take_path(folder,row['sec']))) as take:
            assert take.getframerate()==24000
            assert abs(take.getnframes()/24000+row['lines'][0][0]-row['lines'][-1][1])<.003
lines=[(r['sec']+a,r['sec']+b,' '.join(spoken(s).split())) for r in rows for a,b,s in captions_at(r)]
srt=(out/'Blood-Angels-vs-Necrons-Cut05.srt').read_text(encoding='utf8').strip().split('\n\n')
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
assert [(a,b,' '.join(s.split())) for a,b,s in edit['lines']]==[(round(a,3),round(b,3),s) for a,b,s in lines]
assert slots['@contact']==(109.7,111.266)
assert all('Nightbringer' not in s for a,b,s in lines if a<106.98)
print(f'Checked 93 model identities, 13 stages, {len(rows)} scenes, {len(lines)} captions and 5 rounds.')

assert tracks['z'][0][1]=={(9,0):home_atv}
assert ((home_atv[0]-792)**2+(home_atv[1]-157)**2)**.5<=home_atv[2]+36
assert all(t>140 for t,_ in tracks['z'][1:])
assert len(slots)==24 and len(live)==4 and len(comms)==20
assert len(edit['rolls'])==4 and len(edit['cues'])==len(comms)+len(calls)==30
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
        tray=root/'shots'/(k[1:]+'.mp4')
        src=subprocess.check_output(['ffprobe','-loglevel','error','-select_streams','v:0','-show_entries','stream=width,height,nb_frames','-of','csv=p=0',str(tray)])
        width,height,count=map(int,src.split(b','))
        assert (width,height)==(492,270) and count==math.ceil(round((b-a)*fps,4))
for a,b,who,name,desc,start,src in calls:
    scene=next(r for r in rows if r['sec']==start)
    assert start<=a<start+scene['lines'][0][0] and b<=scene['end'],name
    assert any(c['heading']==name and c['stream']==src for c in edit['cues'])
assert all(0<=t<duration for t,*_ in events())
assert len(events())==202
assert score(board_time(464))[1:]==(95,89)
assert all(abs(board_time(film_time(i))-i)<.001 for i in range(416))
assert edit['chapters'][0][1]==title
assert all('Nightbringer' not in s['narration'] for s in edit['scenes'] if s['sec']<98)
assert all('Empty Corner' not in p.read_text(encoding='utf8') for p in [out/'Review.html',out/'review-data.js',root/'render.py'])
assert 'colorchannelmixer' not in (previous/'plates.py').read_text()
assert len({s['file'] for s in json.loads((previous/'photos.json').read_text()).values()})==25
print('Checked 23 portraits, 20 unit lines, 10 command decisions, four live rolls and both voice timelines.')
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
    assert len(mixes)==(3 if height==1080 else 1)
    assert all(s['channels']==2 and float(s['duration'])==duration for s in mixes)
    if height==1080:
        assert any(s['codec_name']=='mov_text' for s in info['streams'])
    else:
        assert path.stat().st_size<100*1024**2
    if '--decode' in sys.argv:
        subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(path),'-map','0:v','-map','0:a','-f','null','-'],check=True)
    print(f'{path.name} OK, {duration} s, {duration*fps} frames, {len(chapters)} chapters')

def alt_audio():
    p=out/'Male-narration.m4a'
    info=json.loads(subprocess.check_output(['ffprobe','-loglevel','error','-show_format','-of','json',str(p)]))
    assert abs(float(info['format']['duration'])-duration)<.01
    if '--decode' in sys.argv:subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
alt_audio()
video(out/'Review-720p.mp4',720)
master=out/'Blood-Angels-vs-Necrons-Cut05.mp4'
def tray_pixels(media,t,x,y):
    # Compare decoded luma at the original scale. Leave the brass border out.
    return subprocess.check_output(['ffmpeg','-v','error','-threads','3','-ss',str(t),'-i',str(media),
        '-frames:v','1','-vf',f'format=gray,crop=480:258:{x+6}:{y+6}','-f','rawvideo','-'])
if master.exists() or '--master' in sys.argv:
    video(master,1080)
    for key,at,frame in [('hits',191.5,65),('rise',238.5,112),('eight',269,69),
                         ('ones',295,42),('ones',298.5,141)]:
        src=tray_pixels(root/'shots'/(key+'.mp4'),frame/fps,0,0)
        dst=tray_pixels(master,at,150,365)
        assert len(src)==len(dst)==480*258
        difference=sum(abs(a-b) for a,b in zip(src,dst))/len(src)
        # The four rings, colour conversion and H.264 introduce small differences.
        print(f'{key} at {at}s, mean absolute luma error {difference:.2f} / 255')
        assert difference<6,(key,at,difference)
    sample=out/'Highlights.mp4'
    if sample.exists():
        probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_chapters','-of','json',sample]))
        clip=probe['streams'][0]
        assert len(probe['chapters'])==7 and int(clip['nb_frames'])==1440
        assert clip['width']==1920 and clip['height']==1080 and float(clip['duration'])==60
        if '--decode' in sys.argv:
            subprocess.run(['ffmpeg','-v','error','-xerror','-i',sample,'-f','null','-'],check=True)

if '--pack' in sys.argv:
    with ZipFile(root/'Blood-Angels-vs-Necrons-Cut05-Review.zip') as archive:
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
