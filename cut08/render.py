"""Render updated scenes, reusing unchanged Cut 07 segments when available."""
from timeline import *
from cut06 import render as core
from cut06.render import *
import accents,details,os
rows=board_rows
legacy.offsets['s']=(143,110)
core.combat=details.combat
core.camera=details.camera
core.dice_camera=details.dice_camera
core.panel=accents.panel
core.toast=details.toast
def field(t,row):
    if 172<=t<185:
        row=dict(row,focus=['n','a','t'] if t>179.2 else ['f','i','n'])
    if 325<=t<329:row=dict(row,focus=['w','y'])
    if 331<=t<335.82:row=dict(row,focus=['s'])
    if 335.82<=t<342:row=dict(row,focus=['v','a','g'])
    if row['sec']==442:row=dict(row,heading='Opposite edges')
    core.field(t,row)
dice_camera=core.dice_camera
def subscribe(t):
    backdrop(t,'ruins')
    box(0,0,W,H,'040707',.50)
    glow(960,520,760,'8b2525',.38)
    dial(960,484,431,A,.2,.054*t,80)
    txt('OUR FIRST ANIMATED REPORT',960,174,29,A,'bold',1,0,1600,7)
    txt('How could we improve the next report?',960,316,77,F,'serif',1,0,1730)
    rule(544,395,832)
    n=min(164,max(0,int((t-510)*fps+.001)))
    im=sk.Image.open(str(original.work/'subscribe'/f'{n:03}.png'))
    draw(im,160,442,1600,385)
    corners(37,37,1846,917)

def frame(t,row):
    global c
    surf=surface()
    c=core.c=base.c=legacy.c=art.c
    c.clear(col(D))
    if t<20:opening(t)
    elif t<60:hero(t,row)
    elif row['sec']==442 and t>=455:details.control(t)
    elif t>=520:details.closing(t)
    elif t>=510:
        subscribe(t)
        box(0,0,W,H,D,1-ease((520-t)/.48))
    elif 455<=t<465:result(t)
    else:
        field(t,row)
        if 106<=t<109:arrival(t)
        for key in live:
            a,b=slots[key]
            if a<=t<b:dice_camera(key,t-a,b-a)
    for j in range(84):
        x=(j*381.72+25*sin(j+t*.64))%W
        if t>=520 or (x<1260 and 60<=t<510):continue
        y=H-((j*167+t*(10+j%41))%H)
        a=.30+.25*sin(j*7+t*2)
        glow(x,y,8,'fa7527',a*.6)
        dot(x,y,1.55,'ffbc64',a)
    box(0,986,W,94,'060809',.99)
    for a,b,s in row['lines']:
        if a<=t-row['sec']<b:
            if s in comms or s in live:
                role,caption=(comms.get(s) or live[s])[:2]
                if s in live:
                    caption=live_words(s,t-row['sec']-a)
                tint=A if s in live else G if role=='Immortal' else R
                tag='LIVE   /   '+role.upper() if s in live else 'VOX   /   '+role.upper()
                size=font('bold',24).measureText(tag)+54
                span=font('sans',39).measureText(caption)
                left=(W-size-span-115)/2
                box(left,1007,size,48,'161b1d')
                box(left,1007,size,48,tint,.76,1.4)
                txt(tag,left+size/2,1039,24,tint,'bold')
                for j in range(10):
                    amp=4+13*(.5+.5*sin(j*.8+t*27))*(.6+.4*sin(j*3+t*11))
                    box(left+size+19+6*j,1031-amp,3,2*amp,tint,.91)
                txt(caption,left+size+103,1045,39,F,'sans',1,-1,1200)
            elif font('sans',37).measureText(s)>1880:
                words=s.split()
                cut=min(range(1,len(words)),key=lambda i:abs(len(' '.join(words[:i]))-len(s)/2))
                for j,part in enumerate([' '.join(words[:cut]),' '.join(words[cut:])]):
                    txt(part,960,1024+j*39,34,'fff4df','sans',1,0,1800)
            else:txt(s,960,1045,37,'fff4df','sans',1,0,1830)
            break
    box(0,1076,W*min(1,min(t/520,1) if t<455 else (t+(0 if row["sec"]==442 else 6))/duration),4,A)
    for k in [10,20,30,40,50,60,455,465,480,495,510]:
        if k==455 and row['sec']==442 and t>=455:k=461 if t>=458 else 455
        if abs(k-t)<.38:box(0,0,W,H,'020405',.85*(1-ease(abs(k-t)/.38)))
    if t<.72 or t>531.75:box(0,0,W,H,'000000',1-ease(min(t/.72,(duration-6-t)/1.25)))
    return surf.makeImageSnapshot()
def segment(i):
    row=rows[i]
    target=work/f"long{i:02}.mp4"
    args=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-framerate','24','-i','pipe:0','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-pix_fmt','yuv420p',str(target)]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
        for n in range(row['sec']*fps,row['end']*fps):
            proc.stdin.write(frame(n/fps,row).tobytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError(i)
    print(f"{i:02}  {row['heading']}",flush=True)
def assemble():
    files=[]
    for i in range(len(rows)):
        name=f"long{i:02}.mp4"
        rel=Path(os.path.relpath(clip(i),work)).as_posix()
        assert (work/rel).is_file(),rel
        files.append(f"file {rel}\n")
    (work/'long.txt').write_text(''.join(files))
    (work/'titles.txt').write_text(';FFMETADATA1\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={s*1000}\nEND={e*1000}\ntitle={name}\n' for (s,name),(e,_) in itertools.pairwise(chapters+[(duration,'')])),encoding='utf8')
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(work/'long.txt'),'-i',str(work/'master.wav'),'-i',str(work/'male.wav'),'-i',str(work/'backing.wav'),'-i',str(out/'Blood-Angels-vs-Necrons-Cut08.srt'),'-i',str(work/'titles.txt'),'-map','0:v','-map','1:a','-map','2:a','-map','3:a','-map','4:s','-map_chapters','5','-metadata','title=Blood Angels vs Necrons | BA Commander | Cut 08','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:a:0','handler_name=English - female narrator','-metadata:s:a:1','language=eng','-metadata:s:a:1','handler_name=English - male narrator','-disposition:a:1','0','-metadata:s:a:2','language=zxx','-metadata:s:a:2','handler_name=Music, effects, unit and table voices','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',str(out/'Blood-Angels-vs-Necrons-Cut08.mp4')],check=True)
def proxy():
    global c
    source=str(out/'Blood-Angels-vs-Necrons-Cut08.mp4')
    poster=surface()
    c=core.c=base.c=legacy.c=art.c
    c.clear(col(D))
    c.translate(0,45)
    c.clipRect(rect(0,0,W,990))
    opening(5)
    poster.makeImageSnapshot().save(str(out/'Poster.jpg'),sk.kJPEG,95)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',source,
                    '-map','0:v:0','-map','0:a:0','-map_chapters','0',
                    '-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-preset','fast',
                    '-threads','10','-b:v','1320k','-maxrate','2200k','-bufsize','4800k',
                    '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',
                    str(out/'Review-720p.mp4')],check=True)

if __name__=='__main__':
    args=sys.argv[1:]
    if args[0]=='render':
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(7) as pool:list(pool.map(segment,map(int,args[1:]) if args[1:] else [i for i in range(len(rows)) if clip(i).parent==work]))
    elif args[0]=='assemble':assemble()
    elif args[0]=='proxy':proxy()
    else:
        for arg in args:
            t=float(arg)
            row=rows[next(i for i,r in enumerate(by_sec.values()) if r['sec']<=t<r['end'])]
            if t>=461:t-=6
            frame(t,row).save(str(work/f"proof{arg}.jpg"),sk.kJPEG,94)
