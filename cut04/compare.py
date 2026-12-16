"""A 44-second listening test with matched levels and identical scene times."""
import subprocess
from story import out,work
from pathlib import Path

font=Path('C:/Windows/Fonts/consolab.ttf').as_posix().replace(':',r'\:')
filters=['[0:v]scale=1280:720,split=2[x][y]']
for i,(name,src,dst,snd) in enumerate([('A   /   FEMALE','x','a','m'),('B   /   MALE','y','b','n')],1):
    filters.append(f"[{src}]drawtext=fontfile='{font}':text='{name}':x=52:y=598:fontsize=19:fontcolor=0xF5D392:box=1:boxcolor=0x090e10@0.95:boxborderw=10,fade=in:d=0.3,fade=out:st=21.62:d=0.38[{dst}]")
    filters.append(f'[{i}:a]afade=in:d=0.18,afade=out:st=21.8:d=0.2[{snd}]')
filters.append('[a][m][b][n]concat=n=2:v=1:a=1[vid][aud]')
subprocess.run(['ffmpeg','-v','error','-y','-i',work/'long09.mp4','-ss','98','-t','22','-i',work/'master.wav',
    '-ss','98','-t','22','-i',work/'male.wav','-filter_complex',';'.join(filters),'-map','[vid]','-map','[aud]',
    '-c:v','libx264','-threads','5','-crf','19','-preset','fast','-c:a','aac','-b:a','192k','-movflags','+faststart',
    out/'Narrator-Comparison.mp4'],check=True)
