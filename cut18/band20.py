"""Print revised captions without obscuring the existing 24 fps board or progress."""
import sequence20 as Q
import inserts,subprocess
import render as m
from render import *
def band(text,top=985):
    box(0,top,1920,90,'060809')
    if text.startswith('[TABLE]'):
        inserts.badge(161,top+45,'TABLE MIC')
        s=text[8:]
        if ' / ' in s:
            for j,phrase in enumerate(s.split(' / ')):
                txt(phrase,1092,top+35+j*40,37,[F,G][j],'sans',1,0,1510)
        else:txt(s,1070,top+60,42,F,'sans',1,0,1580)
    else:txt(text,960,top+60,42,'fff4df','sans',1,0,1820)
def run(k):
    p=Q.by[k]
    w=Q.paths(18)[0];subs=Q.captions(k)
    start=Q.starts.get(k,13.38 if k=='debrief' else 0)
    canv=sk.Surface(1920,90)
    c=m.c=legacy.c=art.c=core.c=base.c=canv.getCanvas()
    src=Q.original(k);target=w/(k+'.mp4')
    n=round(24*p['length'])
    # Use an even origin and a two-row guard so 4:2:0 overlay never covers the gold ruler.
    cmd=['ffmpeg','-y','-v','error','-threads','2','-i',str(src),'-f','rawvideo','-pix_fmt','bgra','-s','1920x90','-framerate','24','-i','pipe:0',
         '-filter_complex_threads','1','-filter_complex',f"[0:v][1:v]overlay=0:986:shortest=1:enable='gte(t,{start})'",
         '-frames:v',str(n),'-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-colorspace','bt709',
         '-color_trc','bt709','-color_primaries','bt709','-pix_fmt','yuv420p',str(target)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as child:
        last=None
        for i in range(n):
            text=next((s for a,b,s in subs if a<=i/24<b),'')
            if text!=last:
                band(text,0);payload=canv.makeImageSnapshot().tobytes();last=text
            child.stdin.write(payload)
        child.stdin.close()
        if child.wait():raise RuntimeError(k)
    print(k,flush=True)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as pool:list(pool.map(run,[*Q.new,'debrief']))
