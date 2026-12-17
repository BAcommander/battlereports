"""Cut 06. Skia battle passes over the original miniature tracks."""
from timeline import *
import film as legacy
from film import (art,sk,box,dot,txt,font,gem,glow,paint,line,path,dial,col,surface,
    rect,draw,grad,rule,corners,token,photos,board,panel,route,label,pulse,burst,backdrop,
    R,G,A,F,D,grey,W,H,X,Y,BW,BH)
from math import pi,sin,cos,hypot,exp
import shutil,subprocess

from overlays import glow,measure,emergence,toast,corrected_camera
from cut05 import render as base
from cut05.render import (objective,atmosphere,debris,trails,fissures,mantle,
    burning_hull,revival,strike,arrival,opening)
from film import medallion,tone
base.glow=legacy.glow=glow
legacy.calls=calls
legacy.score=score
objectives=base.objectives
objectives[0][2][-2:]=[(275.62,'duel'),(289,G)]
fire=[(133.18,'n','t',2,.76,.42),(420.15,'r','v',4,.28,.19),(423.25,'r','a',3,.42,.22)]+base.fire

def combat(ps,xy,now,T,z):
    for start,src,dst,count,gap,flight in fire:
        if not start<=now<start+(count-1)*gap+flight+.55 or not ps[src]:continue
        if dst and not ps[dst]:continue
        h='89ffab' if not red(src) else ('83dfff' if src=='i' else 'ffa145')
        for j in range(count):
            age=now-start-j*gap
            if not 0<=age<=flight+.54:continue
            x,y=xy(*ps[src][(j*3+1)%len(ps[src])][:2])
            if dst:
                u,v=xy(*ps[dst][j%len(ps[dst])][:2])
            else:
                # The ATV missed. No contact flash on a model.
                u,v=xy(936,96-j*6 if j%2==0 else 251+j*7)
                if age>=flight:continue
            strike(x,y,u+11*sin(j*2.4),v+12*cos(j*2.4),age,h,j,flight)
    for start,src,dst,length in effects:
        if src in ('e','c','i','f','m') or (src=='r' and dst!='a') or not ps[src] or not ps[dst] or not start<=T<start+length:continue
        x,y=xy(*center(ps[src]))
        j=int((T-start)/.53)
        u,v=xy(*ps[dst][j%len(ps[dst])][:2])
        strike(x,y,u,v,(T-start)% .53,'ffbc67' if red(src) else G,j,.13,True)
    for end,k in hits:
        # Keep impacts on the film clock so slow motion does not freeze the burst.
        at={134:143.22,221:254.48,241:299.52,285:377.6}.get(end,film_time(end)-.34)
        if at<=now<at+1.8:
            p=center(list(pieces(k,end-.94)))
            if p:burst(*xy(*p),now-at,74*z)
    revival(ps,xy,now)

def camera(T,now,lesson,sec):
    cx,cy,z=cam(T) if not lesson else ((679,168,1.6) if sec==360 else (465,360,1))
    if 104<=now<112:
        p=ease(min((now-104)/2,(112-now)/3))
        cx+=(796-cx)*p
        cy+=(118-cy)*p
        z+=(3.04-z)*p
    if 354<=now<363:
        p=ease(min((now-354)/1.45,(363-now)/1.6))
        cx+=(664-cx)*p
        cy+=(185-cy)*p
    impact=sum(strength*exp(-5*(now-at)) for at,strength in
        [(109.09,8),(143.25,10),(254.64,6),(299.53,11),(377.65,6)] if at<=now<at+1)
    cx,cy,z=corrected_camera(now,cx,cy,z)
    scale=BW/930*z
    ox=X+min(0,max(BW-930*scale,BW/2-cx*scale+impact*sin(77*now)))
    oy=Y+min(0,max(BH-720*scale,BH/2-cy*scale+impact*cos(61*now)))
    return z,scale,ox,oy

def field(now,row):
    c=art.c
    t=board_time(now)
    sec=int(board_time(row['sec']))
    lesson=sec>=360
    T=t
    if lesson:
        T={360:84+(t-360)*1.7,375:181,390:337+(t-390)*.72}[sec]
    z,scale,ox,oy=camera(T,now,lesson,sec)
    def xy(x,y):return ox+x*scale,oy+y*scale
    def bound(x,y):return X+4<x<X+BW-4 and Y+5<y<Y+BH-5
    c.save()
    c.clipRect(rect(X,Y,BW,BH))
    draw(board,ox,oy,930*scale,720*scale)
    box(X,Y,BW,BH,'100e11',.29)
    atmosphere(now)
    for x,y,states in objectives:
        objective(*xy(x,y),36*scale,states,T,now)
    debris(T,xy,scale)
    if T>=337:
        for a in (0,930):
            x,y=xy(a,0)
            grad(x if not a else x-80,y,80,BH,A,.51 if not a else 0,0 if not a else .51)
    ps={k:list(pieces(k,T)) for k in groups}
    if 351.3<=now<354.2:
        ps['o2']=[(x,y,r,ease((now-351.3-j*.38)/1.65),u)
                  for j,(x,y,r,_,u) in enumerate(ps['o2']) if now>351.3+j*.38]
    centres={k:xy(*center(p)) for k,p in ps.items() if p}
    focus=row['focus']
    if 60<=t<66.65:focus=['g','m']
    if 85<=t<89.65:focus=['b']
    if 89.65<=t<98:focus=['z','d']
    if 98<=t<111:focus=(['n','o'] if now>=112 else ['n']) if now>=106 else (['z'] if now<102 else [])
    if 111<=t<124:focus=['t','n']
    if 124<=t<127.67:focus=['t','n']
    if 127.67<=t<137:focus=['n','d','z']
    if 66.65<=t<73:focus=['z']
    if 297.5<=t<300:focus=['w']
    if 360<=t<375 and T>=102:focus=['n','z']
    if 142.7<=now<148.6:focus=['o','z']
    if 148.6<=now<154.5:focus=['b','o']
    if 303<=now<307:focus=['i']
    if 307<=now<312:focus=['g','a','v']
    if 312<=now<319:focus=['m','v']
    if 350<=now<355:focus=['o2']
    if 355<=now<363:focus=['z','o2']
    if 393<=now<397:focus=['w']
    if 399.8<=now<406:focus=['i']
    if sec==375:
        x,y=centres['n']
        u,v=centres['m']
        route(u,v,x,y,A)
        glow((x+u)/2,(y+v)/2,150,D,.82)
        box((x+u)/2-130,(y+v)/2-21,260,42,D,.96)
        txt('BEYOND SUPPORT',(x+u)/2,(y+v)/2+8,22,A,'bold',1,0,245,2)
    trails(ps,xy,T,scale)
    if 100<=now<=112:
        dark=ease(min((now-100)/2,(112-now)/2.4))
        box(X,Y,BW,BH,'010808',.58*dark)
        fissures(now,*xy(890,115))
    emergence(now,xy)
    for k,p in ps.items():
        if not p:continue
        h=R if red(k) else G
        x,y=centres[k]
        if k in focus:
            r=max(hypot(x-xy(a,b)[0],y-xy(a,b)[1])+d*scale for a,b,d,_,_ in p)
            pulse(x,y,t,h,r+12)
        for u,v,r,a,uid in p:
            x,y=xy(u,v)
            r*=scale*1.06
            if not (X-r<x<X+BW+r and Y-r<y<Y+BH+r):continue
            if a<.99:
                glow(x,y,r*3,h,sin(a*pi)*.78)
                dot(x,y,r*(2.5-a),h,1-a,2)
            if k=='n' and a>.6:
                r*=1.14
                mantle(x,y,r,now)
            draw(token(uid[0]),x-r,y-r,2*r,2*r,a if k in focus else a*.91)
    if 143.25<=now<146:burning_hull(*xy(659,194),now-143.25)
    combat(ps,xy,now,T,z)
    if 94<T<100:
        x,y=xy(884,96)
        pulse(x,y,t,A,47*scale)
        glow(x,y,57*scale,A,.4)
        x=min(x,X+BW-122)
        box(x-101,y+32,202,38,D,.93)
        txt('LANDING GAP',x,y+58,21,A,'bold',1,0,194,2)
    occ=[(*xy(u,v),r*scale,r*scale) for k in focus for u,v,r,a,uid in ps[k]]
    if 125.65<=now<132.8:occ.append((*xy(751,120),155,53))
    # Keep leader labels off the Ballistus as the model fades and the wreck ignites.
    if 133<=now<146:occ.append((*xy(659,194),106,108))
    for k in focus:
        if k in centres and bound(*centres[k]):label(k,*centres[k],occ,focus,T)
    measure(now,ps,xy,scale)
    toast(now)
    grad(X,Y,BW,95,D,.62,0,True)
    info='AGREED MOVES' if T>=337 else ('REPLAY   /   ESTIMATED ROUTES' if lesson else 'ESTIMATED ROUTES')
    if T>=337 and lesson:info='REPLAY   /   AGREED MOVES'
    w=font('bold',21).measureText(info)+40
    box(X+15,Y+15,w,38,D,.93)
    txt(info,X+35,Y+41,21,A,'bold',1,-1)
    if 60<=t<66.5:
        for j,(s,h) in enumerate([('JOHN    /    NORTH',R),('ANDREW    /    SOUTH',G)]):
            u,v=X+BW/2,Y+35 if not j else Y+BH-37
            box(u-159,v-21,318,42,D,.95)
            txt(s,u,v+8,22,h,'bold',1,0,285,2)
    c.restore()
    corners(X,Y,BW,BH)
    panel(now,row)


def dice_camera(key,age,dur):
    who,words,stream,length,action,result,reveal=live[key]
    n=min(math.ceil(dur*24)-1,int(age*24))
    # Hold the clean frame through the count. There are two separate throws
    # in the final insert, with different results and a different target.
    last_saves=key=='@ones' and age>=4.71
    if key=='@hits':n=min(n,65)
    if key=='@ones':
        if last_saves:
            n=min(147,94+int((age-4.71)*24))
            action='5+ FEEL NO PAIN ROLLS'
        else:n=min(n,42)
    im=sk.Image.open(str((work if key=='@hits' else old.work)/key[1:]/f'{n:03}.png'))
    assert (im.width(),im.height())==(492,270)
    h=G if key in ('@rise','@ones') else R
    x=639
    box(X,Y,BW,BH,'040808',.77)
    glow(x,460,692,h,.14)
    box(103,228,1072,541,'080e10',.95)
    corners(103,228,1072,541)
    txt('AT THE TABLE',150,291,27,A,'bold',1,-1,466,4)
    txt(tc(stream),1128,291,27,grey,'mono',1,1,312,3)
    rule(150,323,978)
    if key=='@hits':
        draw(im,118,335,587,322)
        corners(118,335,587,322)
    else:
        c.drawImage(im,150,365)
        corners(150,365,492,270)
    u=906
    txt(action,u,408,29,A,'bold',1,0,432,2)
    if last_saves:
        if age<6.57:
            txt('5+',u,537,129,h,'serif')
            txt('NEEDED',u,613,40,F,'serif',1,0,420,3)
        else:
            glow(u,510,212,h,.26)
            txt('DESTROYED',u,538,63,F,'serif',1,0,419,2)
    elif age<reveal:
        for j in range(3):
            f=.5+.5*sin(7*age-1.32*j)
            gem(u+47*(j-1),510,9+5*f,h,.33+.67*f)
        txt('ROLLING',u,604,25,grey,'bold',1,0,365,5)
    else:
        f=ease((age-reveal)/.19)
        glow(u,500,209,h,.25*f)
        if key=='@ones':
            for ax,ay in [(205,25),(248,44),(196,194),(367,232)]:
                dot(ax+150,ay+365,20,A,f*.87,1.8)
            for j in range(4):
                a=u-126+j*84
                c.drawRoundRect(rect(a-33,463,66,66),9,9,paint(h,f))
                dot(a,496,9,D,f)
            txt(result,u,612,48,F,'serif',f,0,420,2)
        else:
            number,label=result.split()
            txt(number,u,552,150,h,'serif',f)
            txt(label,u,623,43,F,'serif',f,0,420,3)
    rule(150,676,978)
    tag={'@hits':'ASSAULT TERMINATORS','@rise':'IMMORTALS','@eight':'SANGUINARY GUARD','@ones':'THE NIGHTBRINGER'}[key]
    txt(tag,150,731,26,h,'bold',1,-1,698,3)
    txt('LIVE AUDIO',1128,731,23,F,'bold',1,1,306,4)

def hero(t,row):
    sec=row['sec']
    key=row['photo']
    h=tone(key)
    age=t-sec
    backdrop(t,'tomb' if h==G and sec else 'ruins')
    glow(1370,480,765,h,.3)
    dial(1410,490,424,A,.52,t*.018,96)
    dial(1410,490,393,h,.42,-t*.017,48)
    im=photos[key]
    if key=='szeras':
        box(0,0,W,986,'050709')
        grad(850,0,1070,986,'12433e',0,.4)
        medallion(key,1412,476,339,G,t)
    elif key=='bike':
        # Frame the actual painted squad in the studio photograph.
        box(0,0,W,986,'050606')
        glow(330,446,765,'aa2115',.16)
        w=1030+age*4
        draw(im,1395-w/2,550-w*.375,w,w*.75)
        grad(1788,0,132,986,'050606',0,1)
        grad(835,0,142,986,'050606',1,0)
        grad(800,132,1120,198,'050606',1,0,True)
        grad(690,0,1230,270,D,.78,0,True)
    elif key=='immortal':
        # The full studio scene carries the Necron introduction.
        box(0,0,W,986,D)
        draw(photos['tomb'],155-age*4,-73,1920,1180)
        box(0,0,256,986,D)
        grad(256,0,1230,986,D,1,0)
        grad(0,735,1920,345,D,0,1,True)
    else:
        height={'guard':1430,'night':1250}.get(key,1080)*(1+age*.006)
        width=height*im.width()/im.height()
        y={'guard':-251,'night':-85}.get(key,0)
        draw(im,1415-width*(.45 if key=='night' else .5)+24*(1-ease(age/2)),y,width,height)
    grad(0,736,W,295,D,0,.99,True)
    grad(0,0,1100,H,'06090a',.73,0)
    u=113
    txt('BA COMMANDER',u,120,27,A,'bold',1,-1,800,6)
    line(u,148,775,148,A,.62,1.6)
    gem(775,148,6,A)
    redarmy=sec<40
    detail={
        20:('ANGELIC INHERITORS','Captain & Sanguinary Guard','Assault Terminators','Vanguard Veterans'),
        30:('PURGE THE FOE','Two Outrider squads','Two mounted Chaplains','Inceptors & speeders'),
        40:('CRYPTEK CONCLAVE','Three blocks of Immortals','Royal Wardens & Plasmancers','Hand of the Dynasty'),
        50:('TAKE AND HOLD','Illuminor Szeras','Canoptek Reanimator','C’tan Shard in reserve')
    }[sec]
    txt('JOHN    /    1,995 PTS    /    40 MODELS' if redarmy else 'ANDREW    /    2,000 PTS    /    53 MODELS',u,311,27,h,'bold',1,-1,810,2)
    txt(row['heading'].upper(),u-4,444,112,F,'serif',1,-1,786 if key=='bike' else 920,2)
    txt(detail[0],u,529,33,A,'bold',1,-1,890,4)
    line(u,573,815,573,A,.5,1.6)
    for j,s in enumerate(detail[1:]):
        alpha=ease(age*1.7-j*.46)
        gem(u+7,646+79*j,7,h,alpha)
        txt(s,u+40,659+79*j,42,F,'title',alpha,-1,820)
    corners(37,37,1846,917)
def result(t):
    t=board_time(t)
    backdrop(t)
    box(0,0,W,H,D,.74)
    glow(435,423,640,R,.2)
    glow(1485,423,640,G,.2)
    corners(49,49,1822,894)
    txt('BA COMMANDER    /    FINAL SCORE',960,140,29,A,'bold',1,0,1550,6)
    txt("BLOOD ANGELS VICTORY" if t>=356.9 else "THE FINAL COUNT",960,274,81,F,'serif',1,0,1690,4)
    rule(180,333,1560)
    values=score(t)[1:]
    for j,(s,h,x) in enumerate([('JOHN  /  BLOOD ANGELS',R,570),('ANDREW  /  NECRONS',G,1350)]):
        txt(values[j],x,555,208,h,'sans')
        txt(s,x,634,30,F,'bold',1,0,650,3)
    line(926,492,994,492,A,1,6)
    if t<355.1:
        txt('3 OBJECTIVES   /   12 VP AVAILABLE   /   6 TO THE PRIMARY CAP',960,381,24,A,'bold',1,0,1520,2)
    else:txt('BURDEN OF TRUST    +4 VP',960,381,24,G,'bold',1,0,1450,2)
    rule(180,682,1560)
    for i,(b,n) in enumerate(rounds):
        x=305+262*i
        if i==5:b,n=values
        txt('START' if i==0 else 'ROUND '+str(i),x,752,25,A,'bold',1,0,225,3)
        txt(b,x,822,52,R,'sans')
        txt(n,x,888,52,G,'sans')
def subscribe(t):
    backdrop(t,'ruins')
    box(0,0,W,H,'040707',.50)
    glow(960,520,760,'8b2525',.38)
    dial(960,484,431,A,.2,.054*t,80)
    txt('OUR FIRST ANIMATED REPORT',960,174,29,A,'bold',1,0,1600,7)
    txt('How could we improve the next report?',960,316,77,F,'serif',1,0,1730)
    rule(544,395,832)
    n=min(239,max(0,int((t-510)*fps+.001)))
    im=sk.Image.open(str(original.work/'subscribe'/f'{n:03}.png'))
    draw(im,160,442,1600,385)
    corners(37,37,1846,917)

def frame(t,row):
    global c
    surf=surface()
    c=base.c=legacy.c=art.c
    c.clear(col(D))
    if t<20:opening(t)
    elif t<60:hero(t,row)
    elif t>=510:subscribe(t)
    elif 455<=t<465:result(t)
    else:
        field(t,row)
        if 106<=t<109:arrival(t)
        for key in live:
            a,b=slots[key]
            if a<=t<b:dice_camera(key,t-a,b-a)
    for j in range(84):
        x=(j*381.72+25*sin(j+t*.64))%W
        if x<1260 and 60<=t<510:continue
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
    box(0,1076,W*t/duration,4,A)
    for k in [10,20,30,40,50,60,455,465,480,495,510]:
        if abs(k-t)<.38:box(0,0,W,H,'020405',.85*(1-ease(abs(k-t)/.38)))
    if t<.72 or t>519:box(0,0,W,H,'000000',1-ease(min(t/.72,520-t)))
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
    (work/'long.txt').write_text(''.join(f"file long{i:02}.mp4\n" for i in range(len(rows))))
    (work/'titles.txt').write_text(';FFMETADATA1\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={s*1000}\nEND={e*1000}\ntitle={name}\n' for (s,name),(e,_) in itertools.pairwise(chapters+[(duration,'')])),encoding='utf8')
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(work/'long.txt'),'-i',str(work/'master.wav'),'-i',str(work/'male.wav'),'-i',str(work/'backing.wav'),'-i',str(out/'Blood-Angels-vs-Necrons-Cut06.srt'),'-i',str(work/'titles.txt'),'-map','0:v','-map','1:a','-map','2:a','-map','3:a','-map','4:s','-map_chapters','5','-metadata','title=Blood Angels vs Necrons | BA Commander | Cut 06','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:a:0','handler_name=English - female narrator','-metadata:s:a:1','language=eng','-metadata:s:a:1','handler_name=English - male narrator','-disposition:a:1','0','-metadata:s:a:2','language=zxx','-metadata:s:a:2','handler_name=Music, effects, unit and table voices','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',str(out/'Blood-Angels-vs-Necrons-Cut06.mp4')],check=True)
def proxy():
    global c
    source=str(out/'Blood-Angels-vs-Necrons-Cut06.mp4')
    poster=surface()
    c=base.c=legacy.c=art.c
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
        with ProcessPoolExecutor(7) as pool:list(pool.map(segment,map(int,args[1:]) if args[1:] else range(len(rows))))
    elif args[0]=='assemble':assemble()
    elif args[0]=='proxy':proxy()
    else:
        for arg in args:
            t=float(arg)
            row=next(r for r in rows if r['sec']<=t<r['end'])
            frame(t,row).save(str(work/f"proof{arg}.jpg"),sk.kJPEG,94)
