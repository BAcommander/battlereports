"""Assemble the 47 segments without re-encoding the master. Optional compact review copy."""
import edit as E
import json,sys,subprocess,os,textwrap
from pathlib import Path
def labels(v=12):
    lines=[[E.shift(a),E.shift(b,True),s] for a,b,s in E.data['lines']]
    for k in E.inserts:
        t=E.shift(k,True)
        ver=14 if v==14 and k==406 else 12
        rows=[json.loads((E.repo/f'cut{ver}/{voice}/{k:03}.json').read_text()) for voice in ['voice','alternate']]
        lines.extend([round(t+a,3),round(t+max(b,row[1]),3),s] for (a,b,s),row in zip(*rows))
    lines.sort()
    assert all(0<=a<b<=E.duration and (not i or a>=lines[i-1][1]) for i,(a,b,_) in enumerate(lines))
    return lines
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
    render11.duration=E.duration
    render11.chapters=E.chapters
    render11.rows=E.parts
    def clip(i):
        name,_,_,s,idx=E.parts[i]
        ver=12
        if v>=13 and 6<=idx<=36 and s<455:ver=13
        if v==14 and 6<=idx<=36 and s<455:ver=14
        if name=='new406' and v==14:ver=14
        return E.paths(ver)[0]/(name+'.mp4')
    render11.clip=clip
    if v==13:
        for f in ['backing.wav','master.wav','male.wav']:
            import shutil
            shutil.copyfile(E.paths(12)[0]/f,w/f)
    # The FFmpeg concat demuxer can silently stop on a still-open segment.
    # Probe every input and reject short output before building the review film.
    def probe(path,seconds):
        log=subprocess.run(['ffmpeg','-hide_banner','-i',str(path)],capture_output=True).stderr.decode('utf8','replace')
        if 'Duration: 00:'+E.clock(seconds)+'.00,' not in log or '1920x1080' not in log:
            raise RuntimeError(f'Unfinished segment or duration mismatch: {path}')
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda i:probe(clip(i),E.parts[i][2]),range(len(E.parts))))
    render11.assemble()
    probe(out/(stem+'.mp4'),E.duration)
    print('Master exported',v,flush=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(w/'male.wav'),'-c:a','aac','-b:a','160k','-movflags','+faststart',str(out/'Male-narration.m4a')],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-threads','4','-i',str(out/(stem+'.mp4')),'-map','0:v:0','-map','0:a:0','-map_chapters','0',
        '-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-preset','fast','-threads','9','-b:v','1220k','-maxrate','2250k','-bufsize','4800k',
        '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',str(out/'Review-720p.mp4')],check=True)
    print('Proxy exported',v,flush=True)
if __name__=='__main__':release(int(sys.argv[1]))
