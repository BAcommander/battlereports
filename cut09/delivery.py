"""Check the actual encoded ruler and highlights, and the review notes controller."""
from timeline import *
import subprocess,re,shutil
import numpy as np
assert version==11
for file,width in [(stem+'.mp4',1920),('Review-720p.mp4',1280)]:
    src=out/file
    if width==1920 and not src.is_file():continue
    prior_width=-1
    for t in (8,110,190,300,393,453,455.8,459,462,517,527,535):
        cmd=['ffmpeg','-v','error','-nostdin','-ss',str(t),'-i',str(src),
            '-vf',f'crop={width}:2:0:{width*9//16-2},format=gray','-frames:v','1','-f','rawvideo','-']
        data=np.frombuffer(subprocess.check_output(cmd),np.uint8).reshape(2,width)
        value=int(np.count_nonzero(data.mean(axis=0)>90))
        assert abs(value-width*t/duration)<5 and value>=prior_width,(file,t,value)
        prior_width=value
    print(file,'ruler verified')
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-xerror','-i',str(out/'Highlights.mp4'),'-map','0:v','-map','0:a','-f','null','-'],
    stderr=subprocess.PIPE,check=True).stderr.decode('utf8','replace')
assert 'Duration: 00:01:00.00' in r and 'frame=1440' in r.replace(' ','')
assert r.split('Stream mapping:')[0].count('Chapter #')==7
print('Comparison verified, 1440 frames and seven chapters.')
page=(out/'Review.html').read_text(encoding='utf8')
assert 'cut11-v1' in page
moments=[float(a) for a in re.findall('<option value="([0-9.]+)">',page.split('id="moments"')[1].split('</select>')[0])]
assert len(moments)==19 and moments==sorted(moments) and moments[-1]<duration
if shutil.which('node'):
    subprocess.run(['node',str(here/'player-test.cjs'),str(out)],check=True)
