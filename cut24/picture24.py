"""Combine updated native sequences with the unmodified shots in the Cut 23 edit."""
from edit24 import *
from picture23 import footer
import subprocess
def picture():
    folders=[]
    from scene24 import shots
    for line in (prev.work/'picture.txt').read_text().splitlines():
        f=Path(line[5:])
        loc=work/f.name if f.stem in shots else prev.work/f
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
