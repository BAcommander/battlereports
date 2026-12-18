"""Lay in the reviewed captions on native 24 fps frames and make both picture masters."""
from script23 import *
import subprocess
from PIL import Image,ImageFont,ImageDraw
events=load(here/'timeline.json')
def font(px,bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if bold else 'bahnschrift.ttf'),px)
def footer(r):
    bg=Image.new('RGB',(1920,90),'#060809')
    if r is None:return bg.tobytes()
    d=ImageDraw.Draw(bg)
    text=r['text'].strip()
    left=0
    f=font(44)
    ink='#fff4df'
    if text.startswith('['):
        who,text=text[1:].split(']',1)
        text=text.strip()
        voice=r['kind']=='Radio'
        label=('VOX   /   ' if voice else 'TABLE   /   ' if who!='TABLE' else '')+who
        color='#65ebc2' if who in ('IMMORTAL','ANDREW') else '#ff786b' if voice else '#e5bf83'
        small=font(25,True)
        w=round(small.getlength(label))+58
        left=w+35
        while f.getlength(text)+left>1798 and f.size>37:f=font(f.size-1)
        assert f.getlength(text)+left<=1818
        x=round((1920-left-f.getlength(text))/2)
        d.rectangle((x,18,x+w,72),fill='#131719',outline=color,width=2)
        d.text((x+w//2,44),label,color,font=small,anchor='mm')
    if f.getlength(text)+left<=1818:
        d.text((960+left//2,45),text,ink,font=f,anchor='mm')
    elif f.getlength(text)<2030:
        while f.getlength(text)>1818:f=font(f.size-1)
        d.text((960,45),text,ink,font=f,anchor='mm')
    else:
        f=font(38)
        a,b=min(((text[:i],text[i+1:]) for i,v in enumerate(text) if v==' '),
                key=lambda pair:abs(f.getlength(pair[0])-f.getlength(pair[1]))-(230 if pair[0][-1] in '.,!?' else 0))
        for y,s in [(22,a),(65,b)]:
            assert f.getlength(s)<1818
            d.text((960,y),s,ink,font=f,anchor='mm')
    return bg.tobytes()
def picture():
    folders=[]
    shots={'s252','return','s91','s139','s152','s165','s178','s255','s313'}
    for line in (repo/'work/cut22/picture.txt').read_text().splitlines():
        f=Path(line[5:])
        loc=work/f.name if f.stem in shots else repo/'work/cut22'/f
        assert loc.is_file(),loc
        folders.append('file '+os.path.relpath(loc,work).replace('\\','/'))
    (work/'picture.txt').write_text('\n'.join(folders)+'\n')
    n=599*24
    opts=['-frames:v',str(n),'-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','24000']
    cmd=['ffmpeg','-y','-v','error','-progress',str(work/'encode.log'),'-f','concat','-safe','0','-i',str(work/'picture.txt'),'-f','rawvideo','-pix_fmt','rgb24','-s','1920x90','-framerate','24','-i','pipe:0','-filter_complex_threads','4','-filter_complex','[0:v][1:v]overlay=0:986:shortest=1,split=2[hi][lo0];[lo0]scale=1280:720:flags=lanczos[lo]',
    '-map','[hi]','-an','-c:v','h264_nvenc','-preset','p5','-rc','vbr','-cq','16','-b:v','6M','-maxrate','18M','-bufsize','24M',*opts,str(work/'picture.mp4'),
    '-map','[lo]','-an','-c:v','libx264','-threads','12','-preset','veryfast','-b:v','1085k','-maxrate','2150k','-bufsize','4300k',*opts,str(work/'proxy.mp4')]
    frame=0
    blank=footer(None)
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for r in events:
            assert words[r['id']]==r['text']
            cap=footer(r)
            while frame/24<r['out23']:
                proc.stdin.write(cap if frame/24>=r['in23'] else blank)
                frame+=1
        while frame<n:
            proc.stdin.write(blank)
            frame+=1
        proc.stdin.close()
        assert proc.wait()==0
    print(frame,'frames',flush=True)
if __name__=='__main__':picture()
