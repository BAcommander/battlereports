"""Cut 27 native 1080p delivery from Cut 26 silent picture and Cut 27 24-bit master."""
import sys,subprocess,shutil,json,hashlib,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
scratch=root/'work/cut27'
sys.path.insert(0,str(root/'cut23'))
from picture23 import footer
os.chdir(root)
work=scratch/'picture1080'
out=scratch/'final'
for d in (work,out): d.mkdir(exist_ok=True)
tag='Blood-Angels-vs-Necrons-Cut27'
title=tag+'-1080p'
review=root/'cut27/review'
master=scratch/(tag+'.wav')
picture=root/'work/cut26/full-picture.mp4'
target=out/(title+'.mp4')
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def run(*args,data=None):
    subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-xerror','-y',*map(str,args)],cwd=work,input=data,check=True)
def info(p):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_data_hash','sha256','-of','json',str(p)],cwd=work))['streams']
def verify(p,count):
    streams=info(p)
    assert len(streams)==1
    v=streams[0]
    assert (v['width'],v['height'],v['r_frame_rate'],v['time_base'],v['start_pts'],int(v['nb_frames']),v['duration_ts'])==(1920,1080,'24/1','1/24000',0,count,count*1000),(p,v)
    return v['extradata_hash']
def chaps():
    s=(root/'cut26/review/full-data.js').read_text('utf8')
    data=json.loads(s.split('=',1)[1].strip().rstrip(';'))['chapters']
    assert len(data)==33
    times=[round(t*1000) for t,_ in data]+[599000]
    tags=[';FFMETADATA1']
    for i,(_,name) in enumerate(data):
        tags.extend(['[CHAPTER]','TIMEBASE=1/1000',f'START={times[i]}',f'END={times[i+1]}',f'title={name}'])
    (work/'program.ffmeta').write_text('\n'.join(tags)+'\n',encoding='utf8')
groups=[('R015',7062,7312),('R020',9794,10044)]
timeline={r['id']:r for r in json.loads((root/'cut26/full-timeline.json').read_text('utf8'))}
calls=json.loads((root/'cut26/vox/saved/manifest.json').read_text('utf8'))['calls']
captions=(review/(tag+'.srt')).read_text('utf8')
def rawstrip(key):
    row=timeline[key]
    item=calls[key]
    line=f"[{item['unit'].upper()}]  {item['line']}"
    assert line in captions
    return footer(dict(row,text=line))
def build():
    if not picture.exists() or not master.exists():
        raise FileNotFoundError(f'Restore {picture} and {master} before rebuilding the native source.')
    assert sha(picture)=='9c748a60cfd6a8f89007f4459fe93facc79d59e12cc32f24af06f8b16cc0f63b'
    assert sha(master)==json.loads((root/'cut27/audio.json').read_text('utf8'))['tracks']['work/cut27/'+master.name]
    key=verify(picture,14376)
    cuts=[0,7062,7312,9794,10044,14376]
    lengths=[b-a for a,b in zip(cuts,cuts[1:])]
    parts=[f'part{i}.mp4' for i in range(5)]
    run('-i',picture,'-map','0:v:0','-map_chapters','-1','-c:v','copy','-f','segment','-segment_frames','7062,7312,9794,10044',
        '-reset_timestamps','1','-avoid_negative_ts','disabled','-segment_format_options','video_track_timescale=24000','part%d.mp4')
    for p,c in zip(parts,lengths):assert verify(p,c)==key
    for j,(k,lo,hi) in enumerate(groups):
        part=2*j+1
        a,b=(round(24*timeline[k][s]) for s in ('start','end'))
        assert lo<=a<b<=hi
        print(k,a,b,flush=True)
        filters=f"[0:v][1:v]overlay=0:986:enable='between(n,{a-lo},{b-lo-1})'[v]"
        run('-i',parts[part],'-f','rawvideo','-pix_fmt','rgb24','-s','1920x90','-framerate','24','-i','pipe:0',
            '-filter_complex_threads','4','-filter_complex',filters,'-map','[v]','-frames:v',hi-lo,
            '-c:v','libx264','-preset','fast','-threads','12','-crf','16','-maxrate','20M','-bufsize','24M',
            '-x264-params','zones=0,249,b=2.2','-pix_fmt','yuv420p',
            '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','24000',k+'.mp4',data=rawstrip(k))
        parts[part]=k+'.mp4'
        newkey=verify(parts[part],hi-lo)
        assert newkey==key,(newkey,key)
    (work/'rejoin.ffconcat').write_text(''.join(f'file {p}\nduration {c/24:.9f}\n' for p,c in zip(parts,lengths)),encoding='ascii')
    run('-f','concat','-safe','0','-auto_convert','0','-i','rejoin.ffconcat','-map','0:v:0','-c:v','copy','-video_track_timescale','24000','native.mp4')
    assert verify('native.mp4',14376)==key
    print('Native video verified. Encoding approved WAV.',flush=True)
    chaps()
    run('-i','native.mp4','-i',master,'-i','program.ffmeta','-map','0:v:0','-map','1:a:0','-map_chapters','2',
        '-metadata','title=Blood Angels vs Necrons | BA Commander · Cut 27 · 1080p',
        '-metadata:s:a:0','handler_name=Sawyer · Combat VOX','-metadata:s:a:0','language=eng',
        '-c:v','copy','-video_track_timescale','24000','-c:a','aac','-b:a','320k','-movflags','+faststart','-movie_timescale','1000',target)
    shutil.copyfile(review/(tag+'.srt'),target.with_suffix('.srt'))
    print(target,target.stat().st_size,flush=True)


def package():
    html=(review/'Review.html').read_text('utf8').replace(tag+'.mp4',title+'.mp4').replace(tag+'.srt',title+'.srt')
    html=html.replace('ba-angels-necrons-cut27-vox-v1','ba-angels-necrons-cut27-final-1080-v1')
    html=html.replace('Cut 27 · 09:59','Cut 27 · 1080p · 09:59').replace('in the checkout with the Cut 27 MP4','with the 1080p MP4')
    html=html.replace('Cut-27-VOX-notes','Cut-27-1080p-notes')
    assets=out/'assets'
    assets.mkdir(exist_ok=True)
    for ref in ['cut26/review/full-data.js','cut26/review/Poster.jpg','cut26/review/Portraits.png','references/blood.txt','references/necrons.txt','cut04/photos.json','cut22/review/The-Sixth-Point.mp3']:
        src=root/ref
        shutil.copyfile(src,assets/src.name)
        html=html.replace('../../'+ref,'assets/'+src.name)
    shutil.copyfile(root/'cut26/vox/Photo-checklist.csv',assets/'Photo-checklist.csv')
    credits=(review/'Credits.txt').read_text('utf8').replace('cut26/vox/Photo-checklist.csv','assets/Photo-checklist.csv')
    (out/'Credits.txt').write_text(credits,encoding='utf8')
    assert '../../' not in html
    (out/'Review.html').write_text(html,encoding='utf8')


if __name__ == '__main__':
    if not target.exists():
        build()
    assert sha(target)=='80ea7c46622c5fc8241e8e3746a16af36431b15370e0c04b76670f87ad63376c'
    if not (out/'Review.html').exists():
        package()
    print('Cut 27 native input verified', target)
