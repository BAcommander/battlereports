"""Keep perspective switching and captions on one 14,376-frame picture lock."""
from session import *
import re
flags=['-movflags','+faststart','-movie_timescale','1000','-video_track_timescale','24000']
def encode(k,bitrate,target):
    f=w22/(k+'.wav')
    # Verify each AAC delivery, including intersample peaks after lossy encoding.
    for gain in [-.22,-.95,-1.74,-2.6]:
        ff('-i',f,'-af',f'volume={gain}dB','-c:a','aac','-aac_ms','0','-b:a',bitrate,'-movflags','+faststart',target)
        proc=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(target),'-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,check=True)
        peak=float(re.findall(r'Peak:\s*([-0-9.]+)',proc.stderr.decode('utf8','replace'))[-1])
        print(target.name,gain,peak,flush=True)
        if peak<=-1.1:return
    raise RuntimeError(target)

def build():
    for k in ('master','male','backing'):encode(k,'256k',w22/(k+'.m4a'))
    encode('master','176k',w22/'review.m4a')
    encode('male','176k',out22/'Male-narration.m4a')
    mux()

def mux():
    title='Blood Angels vs Necrons | BA Commander | Cut 22'
    ff('-i',w22/'picture.mp4','-i',w22/'master.m4a','-i',w22/'male.m4a','-i',w22/'backing.m4a',
       '-i',out22/(name22+'.srt'),'-i',w22/'chapters.txt','-map','0:v:0','-map','1:a','-map','2:a','-map','3:a','-map','4:s',
       '-map_chapters','5','-metadata','title='+title,'-metadata','album=The Sixth Point','-c:v','copy','-c:a','copy','-c:s','mov_text',
       '-metadata:s:a:0','language=eng','-metadata:s:a:0','handler_name=English - female narrator','-disposition:a:0','default',
       '-metadata:s:a:1','language=eng','-metadata:s:a:1','handler_name=English - male narrator','-disposition:a:1','0',
       '-metadata:s:a:2','language=eng','-metadata:s:a:2','handler_name=Score, effects, unit radio and table voices','-disposition:a:2','0',
       '-metadata:s:s:0','language=eng','-disposition:s:0','0',*flags,out22/(name22+'.mp4'))
    ff('-i',w22/'proxy.mp4','-i',w22/'review.m4a','-i',w22/'chapters.txt','-map','0:v:0','-map','1:a',
       '-map_chapters','2','-metadata','title='+title,'-c','copy',*flags,out22/'Review-720p.mp4')
    print('Both chaptered films ready',flush=True)

def reel():
    # Cuts on the frame clock. Protect the end of every line and the live calls.
    spans=[(0,300),(647,794),(983,1104),(6555,6983),(7260,7704)]
    assert sum(b-a for a,b in spans)==1440
    x=pcm(w22/'master.wav')
    music=[]
    cuts=[]
    for i,(a,b) in enumerate(spans):
        music.append(gate(x[a*2000:b*2000].copy(),.044 if i else .002,.13 if i<4 else .24))
        f=w22/f'reel{i}.mp4'
        ff('-ss',str(a/24),'-i',w22/'picture.mp4','-an','-frames:v',b-a,'-c:v','libx264','-preset','veryfast','-crf','17','-threads','8','-pix_fmt','yuv420p',f)
        cuts.append('file '+f.name+'\n')
    (w22/'reel.txt').write_text(''.join(cuts))
    write(w22/'highlights.wav',np.concatenate(music))
    encode('highlights','256k',w22/'highlights.m4a')
    ff('-f','concat','-safe','0','-i',w22/'reel.txt','-i',w22/'highlights.m4a','-map','0:v:0','-map','1:a','-c','copy','-metadata','title=The Sixth Point | Cut 22 in sixty seconds',*flags,out22/'Highlights.mp4')
if __name__=='__main__':
    if '--reel' not in sys.argv:build()
    if '--long' not in sys.argv:reel()
