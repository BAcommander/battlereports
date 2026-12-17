"""Extract real tray frames directly from four short 1920 x 1080 broadcast sections."""
from pathlib import Path
import sys, subprocess
root=Path(__file__).resolve().parent
work=root.parent/'work'/'cut05'
def ff(*args):subprocess.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
# Start, offset and length in seconds, all sampled at the master frame rate.
for key,sec,offset,dur in [('hits',5789,.78,4.8),('rise',6876,1,5.35),('eight',7622,1.36,4.1),('ones',8021,.70,7.65)]:
    file=root/'shots'/(key+'.mp4')
    dest=work/key
    dest.mkdir(exist_ok=True,parents=True)
    if '--source' in sys.argv:
        src=work/f'table-{sec}.mp4'
        assert subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src]).strip()==b'1920,1080'
        # No resize or interpolated detail. Light local contrast for the dark tray.
        filt='crop=492:270:1418:6,unsharp=5:5:0.42:3:3:0,fps=24'
        if key=='hits':filt+=',trim=duration=2.91,tpad=stop_mode=clone:stop_duration=2'
        ff('-ss',offset,'-i',src,'-an','-vf',filt,'-frames:v',round(dur*24+.49),'-c:v','libx264','-crf','11','-pix_fmt','yuv420p',file)
    ff('-i',file,'-start_number',0,'-threads',3,dest/'%03d.png')
