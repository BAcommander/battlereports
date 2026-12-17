"""Compact evidence-backed strength strips. Never overwrite a roll, CP card or vox."""
import reel as S
from publish import combat as segments
from render import *
import render as m
import subprocess,math
# Times on the original Cut 14 clock.
def readout(t):
    if 139.05<t<142.98:
        n=5-2*int(t>=141.54)
        return 'ASSAULT TERMINATORS',f'{n} of 5 remain',n,5,R
    if 211.67<t<214.99:return 'VANGUARD VETERANS II','2 of 5 remain',2,5,R
    if 218.38<t<226.9:return 'IMMORTALS I   /   LEFT','Survivors' if t<222.36 else 'No Purge points',0,0,G
    if 244.15<t<247.84:return 'REANIMATION','5 models return',5,5,G
    if 248.02<t<254.98:return 'IMMORTALS II   /   CENTRE',('+8 wounds' if t<252 else 'Full strength'),0,0,G
    if 288.55<t<294.35:return 'NIGHTBRINGER','3 wounds left',3,3,G
    if 306.14<t<309.21:return 'ANDREW’S TURN','No Purge points',0,0,A
    if 349.12<t<351.93:return 'PLASMANCER','1 wound left',1,1,G
    if 369.05<t<371.97:return 'SANGUINARY GUARD','5 exposed',5,5,R
    if 374.87<t<383.44:
        if t<377.79:return 'DAMAGE   /   15','11 Guard  ·  4 Captain',11,15,A
        n=2 if t<381.3 else 0
        return 'JUMP CAPTAIN',('2 wounds left' if n else 'Squad lost'),n,2,R
    if 463.03<t<465.24:return 'OUTRIDERS II','Beacon',0,0,R
    if 467.06<t<472.72:return 'INCEPTORS   /   OUTFLANK',('Right edge' if t<469.84 else '10 VP across both cards'),0,0,R
def gen(k):
    p=S.by[k];win=k=='s486';v=17 if win else 16
    x,y=(800,392) if win else (1288,724)
    w,h=(320,190) if win else (610,202)
    s=sk.Surface(w,h)
    c=m.c=legacy.c=art.c=core.c=base.c=s.getCanvas()
    n=round(24*p['length'])
    target=S.paths(v)[0]/(k+'.mp4')
    filt=("[0:v]crop=1920:1076:0:0,pad=1920:1080:0:0:0x060809[base];"
          "color=0xe4bb78:size=1920x4:rate=24[gold];"
          f"[base][gold]overlay=x='2*floor(960*({p['sec']}+(n-1)/24)/589)-1920':y=1076:shortest=1[film];"
          f"[film][1:v]overlay={x}:{y}:shortest=1:alpha=premultiplied")
    cmd=['ffmpeg','-y','-v','error','-threads','2','-ss',str(p['start']),'-i',str(S.old/'Blood-Angels-vs-Necrons-Cut14.mp4'),
         '-f','rawvideo','-pix_fmt','bgra','-s',f'{w}x{h}','-framerate','24','-i','pipe:0','-an','-sn','-map_chapters','-1',
         '-filter_complex_threads','1','-filter_complex',filt,'-frames:v',str(n),'-c:v','libx264','-threads','4','-preset','veryfast',
         '-crf','16','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-pix_fmt','yuv420p',str(target)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for i in range(n):
            c.clear(0)
            t=p['start']+i/24
            stats=readout(t)
            if win and t>=493.46:
                alpha=ease((t-493.46)/.43)
                dot(160,96,78,D,alpha)
                dial(160,96,83,A,alpha,t*.07,48)
                txt('+6',160,108,62,A,'serif',alpha)
                txt('MARGIN',160,139,18,F,'bold',alpha,0,150,3)
            if stats:
                title,val,count,total,color=stats
                box(0,0,w,h,'090e10')
                box(20,9,570,184,color,.37,1.7)
                box(20,9,6,184,color)
                txt(title,305,62,29,color,'bold',1,0,516,2)
                txt(val,305,133 if total else 148,54,F,'serif',1,0,524)
                if total:
                    for j in range(total):
                        delta=min(58,420/total)
                        u=305-delta*total/2+j*delta
                        box(u+3,153,delta-6,14,color if j<count else R,1 if j<count or total==15 else .23)
            proc.stdin.write(s.makeImageSnapshot().tobytes())
        proc.stdin.close()
        assert proc.wait()==0
    print(k,flush=True)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as pool:list(pool.map(gen,['s486',*sorted(segments)]))
