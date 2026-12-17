"""Four hand-directed additions drawn at native resolution and 24 fps."""
import edit as E
import render as film11
from render import *
def start():
    surface0=surface()
    c=core.c=legacy.c=art.c=base.c=film11.c=surface0.getCanvas()
    c.clear(col(D))
    return surface0,c

def caption(text):
    box(0,985,1920,95,'060809')
    txt(text,960,1045,42,'fff4df','sans',1,0,1830)
def progress(t):
    box(0,1075,1920,5,'060809')
    box(0,1076,1920*t/E.duration,4,A)
def badge(x,y,text,h=A,alpha=1):
    w=font('bold',29).measureText(text)+54
    box(x-w/2,y-29,w,58,'06090b',.94*alpha)
    box(x-w/2,y-29,w,58,h,.7*alpha,1.5)
    txt(text,x,y+10,29,h,'bold',alpha)
def cardbg(t,kicker,title):
    backdrop(1+t*.4,'ruins')
    box(0,0,W,H,'03080a',.85)
    glow(230,450,930,'8c2628',.25)
    glow(1670,495,821,'0b7961',.22)
    dial(960,490,440,A,.1,t*.036,72)
    corners(36,35,1848,915)
    txt(kicker,960,120,29,A,'bold',1,0,1720,7)
    txt(title,960,233,83,F,'serif',1,0,1690)
    rule(174,296,1572)
def gap(t,ghost):
    # Coordinates are the existing pre-arrival sighting, never a second observed position.
    c=art.c
    c.save()
    c.clipRect(rect(35,35,1850,915))
    f=ease((t-.15)/4)
    mag=3.56+.53*f if not ghost else 3.85+.09*f
    ox=1885-930*mag
    def xy(x,y):return ox+x*mag,35+y*mag
    draw(board,ox,35,930*mag,720*mag)
    box(35,35,1850,915,'080607',.43)
    objective(*xy(792,157),36*mag,objectives[0][2],96,t)
    for key in ('d','z'):
        for x,y,r0,op,uid in pieces(key,96):
            a,b=xy(x,y)
            size=r0*mag
            glow(a,b,size*1.9,D,.9)
            draw(token(uid[0]),a-size,b-size,2*size,2*size)
    a,b=xy(720,197)
    x,y=xy(890,115)
    if ghost:
        p=ease((t-.75)/2.74)
        u,v=xy(802,114)
        for j in range(0,23,2):
            q=min(p,(j+1)/23)
            if p>j/23:line(a+(u-a)*j/23,b+(v-b)*j/23,a+(u-a)*q,b+(v-b)*q,A,.96,6)
        h,k=a+p*(u-a),b+p*(v-b)
        dot(h,k,97,A,.85,4)
        draw(token(9),h-85,k-85,170,170,.55)
        for j in range(3):
            d=((t*.35+j/3)%1)
            dot(u,v,105+395*d,A,.6*p*(1-d),4)
        badge(u-30,v-161,'POSSIBLE SCREEN',A,ease((t-2.9)/.55))
        badge(a,b-140,'ACTUAL ATV',R)
        dot(x,y,98,G,.78,3)
        for j in (-1,1):line(x-58,y+j*58,x+58,y-j*58,F,.92*p,6)
        badge(x-20,y+164,'LANDING SITE',G)
    else:
        f=ease((t-2.36)/1.5)
        for j in range(3):
            d=((t*.62+j/3)%1)
            dot(x,y,50+257*d,G,(1-d)*.78,4)
        glow(x,y,330,G,.24+f*.39)
        fissures(104+t*.87,x,y)
        for j in range(52):
            q=(t*.63+j*.353)%1
            ang=2.4*j+q*.41
            d=35+415*(1-q)
            u,v=cos(ang),sin(ang)
            line(x+d*u,y+d*v,x+(d+33)*u,y+(d+33)*v,'a4ffe2',sin(q*pi)*.81,2+j%3)
        mantle(x,y,144,t)
        n=list(pieces('n',106))[0][-1]
        size=132*f
        if f:draw(token(n[0]),x-size,y-size,2*size,2*size,f)
        glow(x,y,443,'b1ffde',exp(-((t-3.12)/.21)**2))
        badge(x-76,y+220,'NIGHTBRINGER',G,ease((t-3.42)/.47))
    grad(35,35,945,915,'050709',.97,0)
    box(35,35,1850,915,D,.07)
    c.restore()
    corners(35,35,1850,915)
    txt('FIELD NOTE   /   HYPOTHETICAL' if ghost else 'PREVIEW    /    ROUND  II',103,142,30,A,'bold',1,-1,800,4)
    txt('A different' if ghost else 'Behind',100,318,98,F,'serif',1,-1,696)
    txt('screen' if ghost else 'the lines',100,425,108,F,'serif',1,-1,674)
    line(104,496,595,496,A,.83,2)
    txt('Illustration only' if ghost else 'Blood Angels deployment',104,572,39,F,'sans',1,-1,615)
    txt('Estimated placement' if ghost else 'Estimated positions',104,634,31,A,'sans',1,-1,550)
def swing(t):
    cardbg(t,'ROUND  IV     /     BLOOD ANGELS','A quiet landing')
    # Reveal the score in three equal time beats, holding the final margin.
    for j,(name,points,total) in enumerate([('Two objectives',8,66),('Purge  /  No Prisoners',5,71),('Objective  /  Display  /  Behind Enemy Lines',8,79)]):
        y=395+147*j
        alpha=ease((t-.16-j*1.47)/.59)
        txt(name,163,y,40,F,'serif',alpha,-1,828)
        txt('+'+str(points),1108,y,50,R,'bold',alpha,1)
        box(165,y+33,944,7,A,.16)
        box(165,y+33,944*alpha*points/8,7,R,alpha)
    line(1190,345,1190,760,A,.53,2)
    f=ease((t-6.24)/1.22)
    draw(token(list(pieces('i',312))[0][-1][0]),1338,350,316,316,1-f)
    txt('INCEPTORS',1496,727,30,A,'bold',1-f,0,565,4)
    txt('+21',1494,575,184,R,'bold',f,0,569)
    txt('VICTORY POINTS',1494,713,31,A,'bold',f,0,568,4)
    f=ease((t-8.65)/.63)
    txt('58   –   71',373,864,64,F,'bold')
    line(600,841,1320,841,A,.48,2)
    for j in range(7):gem(664+j*97,841,12,R if j<3 else A,.2+.8*ease(f*8-j))
    txt('79   –   71',1547,864,64,F,'bold',f)
def race(t):
    cardbg(t,'FINAL TURN    /    PROJECTED SCORE','Burden of Trust')
    f=ease((t-2.42)/.84)
    for x,who,h,val,side in [(480,'BLOOD ANGELS',R,'89','John'),(1440,'NECRONS',G,'85','Andrew')]:
        txt(who,x,406,35,h,'bold',1,0,760,5)
        txt(val,x,654,220,F,'serif',1 if side=='John' else 1-f)
        if side=='Andrew':
            txt('89',x,654,220,G,'serif',f)
            badge(x,726,'+4  PENDING',G)
    line(960,385,960,717,A,.69,2)
    badge(960,548,'TIE',A,f)
    txt('John needs one more point',960,868,54,A,'serif',ease((t-4.15)/.5))
def lines(k,v=12):
    spans=[json.loads((E.repo/f'cut{v}/{folder}/{k:03}.json').read_text()) for folder in ('voice','alternate')]
    return [(a,max(b,row[1]),s) for (a,b,s),row in zip(*spans)]
def frame(k,t,words):
    surf,c=start()
    if k in [0,486]:gap(t,k==486)
    elif k==406:swing(t)
    else:race(t)
    length=E.inserts[k][0]
    box(0,0,W,H,'020406',1-ease(min(t/.26,(length-t)/.36)))
    caption(next((s for a,b,s in words if a<=t<b),''))
    progress(E.shift(k,True)+t)
    return surf.makeImageSnapshot()
def encode(target,images):
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-framerate','24','-i','pipe:0','-c:v','libx264','-threads','3','-preset','veryfast','-crf','16','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-pix_fmt','yuv420p',str(target)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for im in images:proc.stdin.write(im.tobytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError(target)
def shot(k,v=12):
    w=E.paths(v)[0]
    words=lines(k,v)
    encode(w/f'new{k}.mp4',(frame(k,i/24,words) for i in range(E.inserts[k][0]*24)))
    print('Insert',k,flush=True)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    if '--final' in sys.argv:shot(406,14)
    elif 'proof' in sys.argv:
        for k in E.inserts:
            im=frame(k,9.8 if k==406 else 4.7,lines(k))
            im.resize(800,450).save(str(E.paths(12)[0]/f'{k}.jpg'),sk.kJPEG,93)
    else:
        with ProcessPoolExecutor(4) as pool:list(pool.map(shot,E.inserts))
