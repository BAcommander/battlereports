"""Build a one-minute, full-resolution detail check from the same scenes as the master."""
from timeline import *
import subprocess

cuts=[
 [
  138,
  146,
  "Two nine-inch charges"
 ],
 [
  151.75,
  155.875,
  "Chaplain"
 ],
 [
  165.75,
  172,
  "Sanguinary Guard"
 ],
 [
  187.25,
  192.375,
  "Nine hammers"
 ],
 [
  203.125,
  209,
  "Interrupt"
 ],
 [
  282.375,
  288.5,
  "Three wounds left"
 ],
 [
  331,
  336,
  "Land Speeder"
 ],
 [
  389.5,
  393,
  "Left flank"
 ],
 [
  455,
  461,
  "Three objectives"
 ],
 [
  529,
  539,
  "From the table"
 ]
]
args=['ffmpeg','-v','error','-y','-filter_complex_threads','4']
chain=[]
titles=[';FFMETADATA1']
cursor=0
for i,(start,end,title) in enumerate(cuts):
    n,r=next((n,r) for n,r in enumerate(rows) if r['sec']<=start<r['end'])
    d=end-start
    assert end<=r['end'] and d*fps==int(d*fps)
    args+=['-threads','2','-ss',str(start-r['sec']),'-t',str(d),'-i',str(clip(n)),
           '-ss',str(start),'-t',str(d),'-i',str(work/'master.wav')]
    fades=f'fade=in:st=0:d=0.05,fade=out:st={d-.06}:d=0.06'
    chain+=[f'[{2*i}:v]setpts=PTS-STARTPTS,{fades}[v{i}]',
            f'[{2*i+1}:a]asetpts=PTS-STARTPTS,{fades.replace("fade=","afade=")}[a{i}]']
    titles+=['[CHAPTER]','TIMEBASE=1/1000',f'START={cursor}',f'END={cursor+int(d*1000)}','title='+title]
    cursor+=int(d*1000)
assert cursor==60000
meta=work/'sample.txt'
meta.write_text('\n'.join(titles)+'\n',encoding='utf8')
chain+=[''.join(f'[v{i}][a{i}]' for i in range(len(cuts)))+f'concat=n={len(cuts)}:v=1:a=1[picture][mix]']
subprocess.run([*args,'-i',str(meta),'-filter_complex',';'.join(chain),
    '-map','[picture]','-map','[mix]','-map_chapters',str(2*len(cuts)),'-c:v','libx264',
    '-preset','veryfast','-crf','16','-threads','6','-pix_fmt','yuv420p',
    '-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/'Highlights.mp4')],check=True)
