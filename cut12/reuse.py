"""Conform the opening, board, projected map and final count to the new film clock."""
from edit import *
import subprocess
from concurrent.futures import ThreadPoolExecutor
import timeline as src
def reuse(part):
    name,start,length,s,i=part
    if i<0:return
    target=paths(12)[0]/(name+'.mp4')
    ruler=(f"[0:v]crop=1920:1076:0:0,pad=1920:1080:0:0:0x060809[base];"
           f"color=0xe4bb78:size=1920x4:rate=24[gold];"
           f"[base][gold]overlay=x='2*floor(960*({start}+(n-1)/24)/{duration})-1920':y=1076:shortest=1")
    subprocess.run(['ffmpeg','-v','error','-y','-threads','2','-ss',str(s-src.rows[i]['sec']),'-i',str(src.clip(i)),
                    '-filter_complex_threads','1','-filter_complex',ruler,
                    '-frames:v',str(length*24),'-c:v','libx264','-threads','4','-preset','veryfast',
                    '-crf','16','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
                    '-pix_fmt','yuv420p',str(target)],check=True)
    print(name,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(5) as pool:list(pool.map(reuse,parts))
