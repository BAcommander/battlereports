"""Verify source mapping, progress strip and complete delivery after encoding."""
from edit import *
from export import labels
import subprocess,re,hashlib
import numpy as np
from zipfile import ZipFile
def decode(path,n,tracks=1,height=0,chapter_count=0):
    log=subprocess.run(['ffmpeg','-hide_banner','-nostats','-xerror','-threads','4','-i',str(path),
            '-map','0:v?','-map','0:a','-f','null','-'],stderr=subprocess.PIPE,check=True).stderr.decode('utf8','replace')
    meta=log.split('Stream mapping:')[0]
    assert 'Duration: 00:'+clock(n)+'.00' in meta,path
    assert meta.count('Audio: aac')==tracks,path
    assert meta.count('Chapter #')==chapter_count,path
    if height:
        assert f'{height*16//9}x{height}' in meta and '24 fps' in meta
        assert f'frame={n*24}fps' in log.replace(' ',''),log[-350:]
        if tracks==3:assert 'Subtitle: mov_text' in meta
    print(path.name,n,'seconds',tracks,'audio tracks, full decode OK',flush=True)
def ruler(path,width):
    for t in [1,5,6.7,109,196.7,245.5,414,423.8,424.3,475,481,488,516,521,555,565]:
        cmd=['ffmpeg','-v','error','-nostdin','-threads','3','-ss',str(t),'-i',str(path),
            '-vf',f'crop={width}:2:0:{width*9//16-2},format=gray','-frames:v','1','-f','rawvideo','-']
        gray=np.frombuffer(subprocess.check_output(cmd),np.uint8).reshape(2,width)
        value=int(np.count_nonzero(gray.mean(axis=0)>90))
        assert abs(value-width*t/duration)<6,(path,t,value,width*t/duration)
    print(path.name,'progress OK')
def verify(v,portable=False):
    w,out,stem=paths(v)
    ui=json.loads((out/'review-data.js').read_text(encoding='utf8')[13:].strip().rstrip(';'))
    assert ui['lines']==labels(v) and ui['chapters']==chapters
    assert len(ui['scenes'])==47 and ui['scenes'][-1]['end']==duration
    for current,nxt in zip(ui['scenes'],ui['scenes'][1:]):assert current['end']==nxt['sec']
    for k in ('decisions','stages','cues','rolls','roster'):
        for a,b in zip(data[k],ui[k],strict=True):
            assert b['sec']==shift(a['sec']) and b['stream']==a['stream']
    assert len(ui['lines'])==176 and len(ui['rolls'])==4 and len(ui['decisions'])==11
    for name,h,n in [(stem+'.mp4',1080,3),('Review-720p.mp4',720,1)]:
        if portable and h==1080:continue
        decode(out/name,duration,n,h,len(chapters))
        ruler(out/name,h*16//9)
    assert (out/'Review-720p.mp4').stat().st_size<100*1024**2
    decode(out/'Male-narration.m4a',duration)
    if v==14:decode(out/'Highlights.mp4',60,1,1080,8)
    with ZipFile(out.parent/(stem+'-Review.zip')) as z:
        assert z.testzip() is None
        for name in z.namelist():
            if name=='Review.html':continue
            path=(repo/'cut04' if name=='photos.json' else repo/'references' if name.endswith('.txt') else out)/name
            with z.open(name) as a,path.open('rb') as b:
                assert hashlib.file_digest(a,'sha256').digest()==hashlib.file_digest(b,'sha256').digest()
    print('Player timings and archive verified.')
if __name__=='__main__':verify(int(sys.argv[1]),'--portable' in sys.argv)
