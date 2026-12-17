"""Assemble the 52 segments without re-encoding the master. Optional compact review copy."""
import reel as E
import json,sys,subprocess,os,textwrap
from pathlib import Path
from reel import labels
combat={'s139','s206','s215','s239','s252','s283','s348','s369','s380','s460','s297'}
def version(k,v):
    if v==17 and k in ('interrupt','debrief','s486'):return 17
    if v>=16 and k in (combat | set(E.pauses.values()) | {'debrief'}):return 16
    return 15
def release(v):
    import render as render11
    w,out,stem=E.paths(v)
    def fmt(t):
        ms=round(t*1000)
        return '00:'+E.clock(ms/1000)+f',{ms%1000:03}'
    (out/(stem+'.srt')).write_text('\n'.join(f'{i}\n{fmt(a)} --> {fmt(b)}\n'+textwrap.fill(s,width=50,break_on_hyphens=False)+'\n' for i,(a,b,s) in enumerate(labels(v),1)),encoding='utf8')
    render11.work=w
    render11.out=out
    render11.root=out.parent
    render11.stem=stem
    render11.duration=int(E.duration)
    render11.chapters= [[int(a),s] for a,s in E.chapters]
    render11.rows=E.parts
    def clip(i):
        key=E.parts[i]['key']
        return E.paths(version(key,v))[0]/(key+'.mp4')
    render11.clip=clip
    if v==16:
        import shutil
        for f in ['backing.wav','master.wav','male.wav']:shutil.copyfile(E.paths(15)[0]/f,w/f)
    # The FFmpeg concat demuxer can silently stop on a still-open segment.
    # Probe every input and reject short output before building the review film.
    def probe(path,seconds):
        log=subprocess.run(['ffmpeg','-hide_banner','-i',str(path)],capture_output=True).stderr.decode('utf8','replace')
        if 'Duration: 00:'+E.clock(seconds)+f'.{round((seconds%1)*100):02d},' not in log or '1920x1080' not in log:
            raise RuntimeError(f'Unfinished segment or duration mismatch: {path}')
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda i:probe(clip(i),E.parts[i]['length']),range(len(E.parts))))
    render11.assemble()
    probe(out/(stem+'.mp4'),E.duration)
    print('Master exported',v,flush=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(w/'male.wav'),'-c:a','aac','-b:a','160k','-movflags','+faststart',str(out/'Male-narration.m4a')],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-threads','4','-i',str(out/(stem+'.mp4')),'-i',str(w/'master.wav'),'-map','0:v:0','-map','1:a:0','-map_chapters','0',
        '-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-preset','veryfast','-threads','9','-b:v','1180k','-maxrate','2250k','-bufsize','4800k',
        '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',str(out/'Review-720p.mp4')],check=True)
    print('Proxy exported',v,flush=True)
if __name__=='__main__':release(int(sys.argv[1]))
