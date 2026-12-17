"""Tame short dice-tray peaks before AAC encoding. The picture remains bit-exact."""
from edit import *
from scipy.io import wavfile
import numpy as np,subprocess
def fix(v):
    work,out,stem=paths(v)
    files=[]
    for name in ['master','male','backing']:
        rate,x=wavfile.read(work/(name+'.wav'))
        assert rate==48000 and len(x)==rate*duration
        for a,b,level in [(194.20,194.68,.46),(273.19,273.75,.71)]:
            segment=x[round(a*rate):round(b*rate)]
            f=np.clip(np.minimum(np.arange(len(segment)),np.arange(len(segment))[::-1])/(.064*rate),0,1)
            segment[:]=np.rint(segment*(1-(1-level)*np.sin(f*np.pi/2)**2)[:,None]).astype('<i2')
        path=work/(name+'-print.wav')
        wavfile.write(path,rate,x)
        files.extend(['-i',str(path)])
    for master in [True,False]:
        name=stem+'.mp4' if master else 'Review-720p.mp4'
        cmd=['ffmpeg','-v','error','-xerror','-y','-i',str(out/name)]+(files if master else files[:2])+['-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k' if master else '128k','-map_chapters','0','-metadata:s:a:0','language=eng','-metadata:s:a:0','handler_name=English - female narrator']
        if master:
            cmd+=['-map','2:a:0','-map','3:a:0','-map','0:s:0','-c:s','copy','-metadata:s:a:1','language=eng','-metadata:s:a:1','handler_name=English - male narrator','-metadata:s:a:2','language=zxx','-metadata:s:a:2','handler_name=Music, effects, unit and table voices','-disposition:a:1','0','-disposition:a:2','0','-disposition:s:0','0']
        subprocess.run(cmd+['-movflags','+faststart','-movie_timescale','1000','-video_track_timescale','24000',str(work/name)],check=True)
        (work/name).replace(out/name)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(work/'male-print.wav'),'-c:a','aac','-b:a','160k','-movflags','+faststart',str(out/'Male-narration.m4a')],check=True)
    print(v,'audio printed',flush=True)
if __name__=='__main__':fix(int(sys.argv[1]))
