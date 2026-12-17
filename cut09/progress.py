"""Rebuild the 4-pixel time ruler on inherited older clips only."""
from timeline import *
from concurrent.futures import ThreadPoolExecutor
import subprocess
assert version==11
def fix(i):
    r=rows[i]
    n=(r['end']-r['sec'])*fps
    target=clip(i)
    # FFMpeg overlay uses a one-based frame number. Snap to chroma samples.
    ruler=(f"[0:v]crop=1920:1076:0:0,pad=1920:1080:0:0:0x060809[base];"
           f"color=0xe4bb78:size=1920x4:rate={fps}[gold];"
           f"[base][gold]overlay=x='2*floor(960*({r['sec']}+(n-1)/{fps})/{duration})-1920':y=1076:shortest=1")
    subprocess.run(['ffmpeg','-v','error','-y','-threads','2','-i',str(v8.clip(i)),
                    '-filter_complex_threads','2','-filter_complex',ruler,
                    '-frames:v',str(n),'-c:v','libx264','-threads','4','-preset','veryfast',
                    '-crf','15','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
                    '-pix_fmt','yuv420p',str(target)],check=True)
    print(target.name,flush=True)
with ThreadPoolExecutor(2) as pool:
    list(pool.map(fix,[i for i in range(len(rows)) if i not in accuracy+visual+spacing]))
