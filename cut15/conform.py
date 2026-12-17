"""Conform the opening, board, projected map and final count to the new film clock."""
from reel import *
import subprocess
from concurrent.futures import ThreadPoolExecutor

def reuse(part):
    if 'start' not in part:return
    name,start,length,s=[part[x] for x in ['key','sec','length','start']]
    target=paths(15)[0]/(name+'.mp4')
    ruler=(f"[0:v]crop=1920:1076:0:0,pad=1920:1080:0:0:0x060809[base];"
           f"color=0xe4bb78:size=1920x4:rate=24[gold];"
           f"[base][gold]overlay=x='2*floor(960*({start}+(n-1)/24)/{duration})-1920':y=1076:shortest=1")
    subprocess.run(['ffmpeg','-v','error','-y','-threads','2','-ss',str(s),'-i',str(old/'Blood-Angels-vs-Necrons-Cut14.mp4'),'-an','-sn','-map_chapters','-1',
                    '-filter_complex_threads','1','-filter_complex',ruler,
                    '-frames:v',str(round(length*24)),'-c:v','libx264','-threads','4','-preset','veryfast',
                    '-crf','16','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
                    '-pix_fmt','yuv420p',str(target)],check=True)
    print(name,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(5) as pool:list(pool.map(reuse,parts))
