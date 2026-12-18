from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent.parent/'work/cut22'
subprocess.run(['ffmpeg','-v','error','-y','-threads','5','-i',str(root/'picture.mp4'),'-vf','scale=1280:720:flags=lanczos','-an','-c:v','libx264','-preset','veryfast','-threads','11','-b:v','1115k','-maxrate','2220k','-bufsize','4800k','-pix_fmt','yuv420p','-video_track_timescale','24000',str(root/'proxy.mp4')],check=True)
