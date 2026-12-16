"""Prepare local animated elements from the original keyed banner and dice cameras."""
import subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
work=root.parent/'work'/'cut04'
def ff(*args):subprocess.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
for key in ['hits','rise','eight','ones','subscribe']:
    dest=work/key
    dest.mkdir(parents=True,exist_ok=True)
    file=root/'shots'/(key+'.mp4')
    filt='fps=24'
    if key=='subscribe':
        filt+=',format=rgba,colorkey=0x00ff00:0.28:0.25,despill=type=green:mix=0.58,scale=1600:-2:flags=lanczos'
        ff('-i',file,'-vn','-ar',48000,'-ac',2,work/'subscribe.wav')
    ff('-i',file,'-vf',filt,'-start_number',0,'-threads',4,dest/'%03d.png')
