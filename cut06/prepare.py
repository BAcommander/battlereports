from pathlib import Path
import subprocess
dest=Path('work/cut06/hits')
dest.mkdir(exist_ok=True,parents=True)
# Darken red hotspots relative to the light reflected by pips. Never replace faces.
subprocess.run(['ffmpeg','-v','error','-y','-i','cut05/shots/hits.mp4',
    '-vf','format=gbrp,colorchannelmixer=rr=.74:rg=.22:gg=1.42:bb=1.3,format=yuv444p,unsharp=5:5:1.05:3:3:0',
    '-start_number','0','-threads','3',str(dest/'%03d.png')],check=True)
