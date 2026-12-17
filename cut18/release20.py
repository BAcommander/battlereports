"""Share verified shots. Keep original fractional times through FFmpeg chapter muxing."""
import sequence20 as Q
import subprocess,os,sys,textwrap,itertools,shutil
from reel import clock
from pathlib import Path
maps={'edges','s460','s473','s480','s486','s534'}
hud={p['key'] for p in Q.parts if 66<=p.get('start',0)<460 and p['start']!=412}
final={'s511','debrief','s486','bye'}
def choose(k,v):
    if v==20 and k in final:ver=20
    elif v>=19 and k in maps|hud:ver=19
    elif k in Q.new or k=='debrief':ver=18
    else:return Q.original(k)
    return Q.paths(ver)[0]/(k+'.mp4')
def assemble(work,out,stem,clip):
    root=out.parent;rows=Q.parts;duration=Q.duration;chapters=Q.track['chapters']
    files=[]
    for i in range(len(rows)):
        name=f"long{i:02}.mp4"
        rel=Path(os.path.relpath(clip(i),work)).as_posix()
        assert (work/rel).is_file(),rel
        files.append(f"file {rel}\n")
    (work/'long.txt').write_text(''.join(files))
    (work/'titles.txt').write_text(';FFMETADATA1\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(s*1000)}\nEND={round(e*1000)}\ntitle={name}\n' for (s,name),(e,_) in itertools.pairwise(chapters+[(duration,'')])),encoding='utf8')
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(work/'long.txt'),'-i',str(work/'master.wav'),'-i',str(work/'male.wav'),'-i',str(work/'backing.wav'),'-i',str(out/(stem+'.srt')),'-i',str(work/'titles.txt'),'-map','0:v','-map','1:a','-map','2:a','-map','3:a','-map','4:s','-map_chapters','5','-metadata','title=Blood Angels vs Necrons | BA Commander | '+root.name,'-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:a:0','handler_name=English - female narrator','-metadata:s:a:1','language=eng','-metadata:s:a:1','handler_name=English - male narrator','-disposition:a:1','0','-metadata:s:a:2','language=zxx','-metadata:s:a:2','handler_name=Music, effects, unit and table voices','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',str(out/(stem+'.mp4'))],check=True)
def release(v):
    w,out,stem=Q.paths(v)
    def clip(i):return choose(Q.parts[i]['key'],v)
    if v==19:
        for f in ('master.wav','male.wav','backing.wav'):shutil.copyfile(Q.paths(18)[0]/f,w/f)
    def fmt(t):
        ms=round(t*1000)
        return '00:'+clock(ms/1000)+f',{ms%1000:03}'
    (out/(stem+'.srt')).write_text('\n'.join(f'{i}\n{fmt(a)} --> {fmt(b)}\n'+textwrap.fill(s,width=50,break_on_hyphens=False)+'\n' for i,(a,b,s) in enumerate(Q.labels(),1)),encoding='utf8')
    # The FFmpeg concat demuxer can silently stop on a still-open segment.
    # Probe every input and reject short output before building the review film.
    def probe(path,seconds):
        log=subprocess.run(['ffmpeg','-hide_banner','-i',str(path)],capture_output=True).stderr.decode('utf8','replace')
        if 'Duration: 00:'+clock(seconds)+f'.{round((seconds%1)*100):02d},' not in log or '1920x1080' not in log:
            raise RuntimeError(f'Unfinished segment or duration mismatch: {path}')
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda i:probe(clip(i),Q.parts[i]['length']),range(len(Q.parts))))
    assemble(w,out,stem,clip)
    probe(out/(stem+'.mp4'),Q.duration)
    print('Master exported',v,flush=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(w/'male.wav'),'-c:a','aac','-b:a','160k','-af','volume=-0.55dB','-movflags','+faststart',str(out/'Male-narration.m4a')],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-threads','4','-i',str(out/(stem+'.mp4')),'-i',str(w/'master.wav'),'-map','0:v:0','-map','1:a:0','-map_chapters','0',
        '-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-preset','veryfast','-threads','9','-b:v','1180k','-maxrate','2250k','-bufsize','4800k',
        '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-af','volume=-0.3dB','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',str(out/'Review-720p.mp4')],check=True)
    print('Proxy exported',v,flush=True)
if __name__=='__main__':release(int(sys.argv[1]))
