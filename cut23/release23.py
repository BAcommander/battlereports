"""Chaptered checking film, switchable narrator and matching one-minute reel."""
from script23 import *
import shutil
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(repo/'cut22'))
import release as rel
import session as s
rel.w22=work
ff=s.ff
flags=rel.flags
events=load(here/'timeline.json')
def encode():
    jobs=[(k,'256k',work/(k+'.m4a')) for k in ('master','female','backing')]
    jobs+=[('master','176k',work/'review.m4a'),('female','176k',out/'Female-narration.m4a')]
    with ThreadPoolExecutor(5) as pool:list(pool.map(lambda x:rel.encode(*x),jobs))
def mux():
    shutil.copyfile(s.w22/'chapters.txt',work/'chapters.txt')
    sub=out/(name+'.srt')
    blocks=[f"{i}\n{stamp(r['in23'])} --> {stamp(r['out23'])}\n{r['text'].strip()}"
            for i,r in enumerate(events,1)]
    sub.write_text('\n\n'.join(blocks)+'\n',encoding='utf8')
    title='Blood Angels vs Necrons | BA Commander | Cut 23'
    ff('-i',work/'picture.mp4','-i',work/'master.m4a','-i',work/'female.m4a','-i',work/'backing.m4a',
       '-i',sub,'-i',work/'chapters.txt','-map','0:v:0','-map','1:a','-map','2:a','-map','3:a','-map','4:s',
       '-map_chapters','5','-metadata','title='+title,'-metadata','album=The Sixth Point','-c:v','copy','-c:a','copy','-c:s','mov_text',
       '-metadata:s:a:0','language=eng','-metadata:s:a:0','handler_name=English - Grimdark local preview','-disposition:a:0','default',
       '-metadata:s:a:1','language=eng','-metadata:s:a:1','handler_name=English - female narrator (local)','-disposition:a:1','0',
       '-metadata:s:a:2','language=eng','-metadata:s:a:2','handler_name=Score, effects, unit radio and table voices','-disposition:a:2','0',
       '-metadata:s:s:0','language=eng','-disposition:s:0','0',*flags,out/(name+'.mp4'))
    ff('-i',work/'proxy.mp4','-i',work/'review.m4a','-i',work/'chapters.txt','-map','0:v:0','-map','1:a',
       '-map_chapters','2','-metadata','title='+title,'-c','copy',*flags,out/'Review-720p.mp4')
    print('Both chaptered films ready',flush=True)
def reel():
    spans=[(0,304),(644,793),(6546,6823),(7005,7715)]
    assert sum(b-a for a,b in spans)==1440
    assert not any(r['in23']<t/24<r['out23'] for span in spans for t in span for r in events)
    x=s.pcm(work/'master.wav')
    music=[]
    cuts=[]
    for i,(a,b) in enumerate(spans):
        music.append(s.gate(x[a*2000:b*2000].copy(),.042 if i else .002,.08))
        f=work/f'reel{i}.mp4'
        ff('-ss',str(a/24),'-i',work/'picture.mp4','-an','-frames:v',b-a,'-c:v','libx264','-preset','veryfast','-crf','17','-threads','8','-pix_fmt','yuv420p',f)
        cuts.append('file '+f.name+'\n')
    (work/'reel.txt').write_text(''.join(cuts))
    s.write(work/'highlights.wav',s.np.concatenate(music))
    rel.encode('highlights','256k',work/'highlights.m4a')
    ff('-f','concat','-safe','0','-i',work/'reel.txt','-i',work/'highlights.m4a','-map','0:v:0','-map','1:a','-c','copy','-metadata','title=The Sixth Point | Cut 23 in sixty seconds',*flags,out/'Highlights.mp4')
if __name__=='__main__':
    for task in (sys.argv[1:] or ['encode','mux','reel']):
        {'encode':encode,'mux':mux,'reel':reel}[task]()
