"""Cut 21 picture lock, new screen credit from the uncredited closing shot."""
from pathlib import Path
import os,sys,itertools,json,shutil,subprocess
root=Path(__file__).resolve().parent
repo=root.parent
sys.path.insert(0,str(repo/'cut21'))
import plan21 as timeline
import paint21 as art
W=repo/'work/cut22'
V=root/'review'
for path in (W,V):path.mkdir(exist_ok=True,parents=True)
def prepare():
    review=repo/'cut21/review'
    d=json.loads((review/'review-data.js').read_text('utf8')[13:].strip().rstrip(';'))
    assert timeline.labels()==d['lines']
    assert len(d['lines'])==193 and len(timeline.parts)==54
    assert [(p['sec'],p['end']) for p in timeline.parts]==[(p['sec'],p['end']) for p in d['scenes']]
    assert timeline.duration==599
    shutil.copyfile(repo/'cut21/protected-lines.json',root/'protected-lines.json')
    shutil.copyfile(review/'Blood-Angels-vs-Necrons-Cut21.srt',V/'Blood-Angels-vs-Necrons-Cut22.srt')
    timeline.work=W
    # Keep the closing shot and dialogue strip identical, change only the music plaque.
    surf=art.sk.Surface(1920,100)
    art.m.c=art.legacy.c=art.art.c=art.core.c=art.base.c=surf.getCanvas()
    art.box(957,2,924,93,'050809',.89)
    art.box(957,2,5,93,art.A)
    art.txt('ORIGINAL SCORE     /     BA COMMANDER',1850,35,23,art.A,'bold',1,1,851,2)
    art.txt('THE SIXTH POINT',1850,78,38,art.F,'serif',1,1,851)
    surf.makeImageSnapshot().save(str(W/'credit.png'),art.sk.kPNG)
    art.run('bye')
    paths=[W/'bye.mp4' if p['key']=='bye' else repo/'work/cut21'/(p['key']+'.mp4') for p in timeline.parts]
    assert all(p.is_file() for p in paths)
    (W/'picture.txt').write_text(''.join('file '+Path(os.path.relpath(p,W)).as_posix()+'\n' for p in paths))
    (W/'chapters.txt').write_text(';FFMETADATA1\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(a*1000)}\nEND={round(b*1000)}\ntitle={title}\n' for (a,title),(b,_) in itertools.pairwise(d['chapters']+[(599,'')])),encoding='utf8')
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(W/'picture.txt'),'-map','0:v:0','-c','copy','-video_track_timescale','24000',str(W/'picture.mp4')],check=True)
    print('Picture lock OK, 53 clips reused and fresh closing credit')
if __name__=='__main__':prepare()
