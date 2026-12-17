"""The two unit profiles, deployed zones, shooting ledger and corrected final map."""
import plan21 as P
from plan21 import Q
import field20 as fieldpass, endgame20 as final, inserts, band20, render as m, release20
from render import *
import subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
subs=lru_cache(None)(P.captions)

def footer(k,t,y=985):
    s=next((s for a,b,s in subs(k) if a<=t<b),'')
    if s.startswith('[') and not s.startswith('[TABLE]'):
        name,s=s[1:].split(']',1)
        voice=name not in ('JOHN','ANDREW')
        box(0,y,1920,90,'060809')
        label=('VOX  /  ' if voice else 'TABLE  /  ')+name
        h=G if name in ('IMMORTAL','ANDREW') else R if voice else A
        w=font('bold',25).measureText(label)+68
        x=960-min(890,(font('sans',42).measureText(s.strip())+w+35)/2)
        box(x,y+20,w,53,h,.12)
        box(x,y+20,w,53,h,1,1.3)
        txt(label,x+w/2,y+55,25,h,'bold',1,0,w-18,1)
        txt(s.strip(),x+w+31,y+60,42,F,'sans',1,-1,1860-x-w)
    else:band20.band(s,y)
    box(0,y+89,1920,6,'060809')
    box(0,y+91,1920*(P.by[k]['sec']+t)/P.duration,4,A)

def profile(k,t):
    first=k=='hammers'
    h=R if first else G
    im='term' if first else 'night'
    surf,c=inserts.start()
    x,y=461,494
    glow(x,y,697,h,.25)
    glow(1550,1000,800,h,.08)
    for j in range(65):
        px=(j*379+23*t)%1920
        py=(977-(j*43+12*t)%960)
        dot(px,py,1+j%2,h,.17+.11*sin(t*4+j))
    c.save()
    r=329+7*ease(t/4)
    m.medallion.__globals__['roundclip'](x,y,r)
    m.medallion.__globals__['crop'](im,x,y,2*r*(1+t*.012))
    grad(x-r,y+100,2*r,r-100,D,0,.7,True)
    c.restore()
    dial(x,y,r+23,A,.71,t*.056,96)
    dot(x,y,r,A,.97,2)
    for j in range(4):c.drawArc(rect(x-r-9,y-r-9,r*2+18,r*2+18),j*90+t*6,46*ease(t/.54),False,paint(h,.98,4))
    for offset in (-1,1):gem(x+offset*369,y,10,h)
    corners(32,32,1856,920)
    xx=885+60*(1-ease(t/.5))
    txt('RAPID INGRESS' if first else 'PRIORITY TARGET',xx,226,32,h,'bold',1,-1,905,6)
    txt('Assault Terminators' if first else 'The Nightbringer',xx-5,343,88,F,'serif',1,-1,905)
    txt('Thunder hammers   /   Storm shields' if first else 'C’tan Shard   /   Necrons',xx,416,40,A,'sans',1,-1,900)
    rule(xx,472,891)
    stats=['5"','6','2+','4','1'] if first else ['10"','11','3+','16','4']
    for j,(name,value) in enumerate(zip(['MOVE','T','SAVE','W','OC'],stats)):
        a=ease((t-.11-.043*j)/.32)
        u=xx+87+j*179
        if j:line(u-89,506,u-89,691,A,.29,2)
        if j==3:box(u-84,501,168,200,h,.092*a)
        txt(name,u,562,31,h if j==3 else A,'bold',a,0,162,3)
        txt(value,u,660+22*(1-a),80,F,'serif',a)
    rule(xx,734,891)
    txt('PER MODEL   /   SHIELD INCLUDED' if first else 'STARTING PROFILE',xx,808,26,A,'bold',1,-1,585,2)
    txt('39K.PRO',xx+890,808,27,h,'bold',1,1,257,4)
    box(0,0,1920,985,D,1-ease(min(t,P.by[k]['length']-t)/.25))
    footer(k,t)
    return surf.makeImageSnapshot()

# Insert the map under the marker layer. Clockwise rotation of John's Layout C.
atmos=m.core.atmosphere
def zones(now):
    atmos(now)
    f=ease((now-60.37)/1.4)
    a=ease((now-60.35)/.37)*(1-ease((now-66.47)/.95))
    if not a:return
    _,scale,ox,oy=fieldpass.lens20(board_time(now),now,False,60)
    c=art.c
    for side,h in [(0,R),(1,G)]:
        def pt(x,y):return (ox+scale*(930-x if side else x),oy+scale*(720-y if side else y))
        c.save()
        u,v=pt(0,0);w,b=pt(930*f,720)
        c.clipRect(rect(min(u,w),min(v,b),abs(w-u),abs(b-v)))
        p=[(0,0),(0,131),(465,131),(465,229),(930,229),(930,0)]
        path=sk.Path();path.moveTo(*pt(*p[0]))
        for coord in p[1:]:path.lineTo(*pt(*coord))
        path.close()
        c.drawPath(path,paint(h,.21*a))
        for q,r in zip(p[1:4],p[2:5]):
            line(*pt(*q),*pt(*r),D,.82*a,9)
            line(*pt(*q),*pt(*r),h,a,4)
        for q in p[2:4]:gem(*pt(*q),7,h,a)
        c.restore()
    if now<64.5:
        alpha=a*ease((now-61.6)/.45)*(1-ease((now-63.9)/.6))
        final.plate(641,499,'LAYOUT C   /   ESTIMATED',A,alpha)

def objectives21(t):
    for j,(idx,name,at) in enumerate([(1,'LEFT FLANK',495.22),(2,'CENTRAL RUINS',496.36),(5,'NECRON HOME',498.13)]):
        x,y=final.xy(*objectives[idx][:2])
        f=ease((t-at)/.49)
        if f>0:
            final.sweep(x,y,49,R,t-at,f)
            dot(x,y,40,D,f)
            txt(str(j+1),x,y+17,48,F,'serif',f)
            final.plate(x,y+99 if j<2 else y-99,name,R,f)
        y=456+103*j
        box(1305,y-40,561,81,R,.11*f)
        dot(1354,y,25,R,.96,2)
        txt(str(j+1),1354,y+11,30,R,'bold')
        txt(name,1402,y+11,30,F,'bold',.34+.66*f,-1,311,1)
        txt('4 VP',1832,y+11,31,R,'bold',f,1)
    if t>=500.86:
        f=ease((t-500.86)/.44)
        x,y=final.xy(765,247)
        final.sweep(x,y,26,G,t,f)
        line(x-23,y+18,x-105,y+87,A,.9*f,2)
        final.plate(x-133,y+105,'NO KILL NEEDED',A,f)
    txt('THREE HELD',1587,750,25,A,'bold',ease((t-498.21)/.38),0,541,3)
    if t<501:txt('Projected control',1586,864,48,F,'serif')
    elif t<503.14:txt('3 × 4 = 12 VP',1586,863,60,F,'serif')
    else:
        txt('12 AVAILABLE',1586,807,26,A,'bold',1,0,510,3)
        txt('Capped at +6',1586,883,60,R,'serif')
final.objective_count=objectives21
m.core.atmosphere=zones
def frame21(k,t):
    if k in ('shard','hammers'):return profile(k,t)
    if k in ('s480','s486'):im=final.frame(k,t,20,[])
    else:im=fieldpass.frame(k,t,[])
    surf,c=inserts.start()
    c.drawImage(im,0,0)
    if k=='s104' and t>=16.94:
        f=ease((t-16.94)/.36)
        box(1289,719,612,207,D,f)
        box(1308,733,570,184,A,.55*f,2)
        txt('CHARGE TARGET   /   ATV',1593,792,29,A,'bold',f,0,510,2)
        txt('8.1 inches',1593,877,62,F,'serif',f)
    if k=='s178' and t<8.14:
        f=ease(t/.37)*(1-ease((t-7.55)/.59))
        n=16 if t<1.77 else 9 if t<5.42 else 8
        box(74,784,654,149,'070d10',.95*f)
        box(74,784,654,149,G,.61*f,2)
        txt('NIGHTBRINGER',103,838,29,G,'bold',f,-1,299,3)
        txt({16:'16 WOUNDS',9:'-7    /    9 LEFT',8:'-1    /    8 LEFT'}[n],695,838,32,F,'bold',f,1,306)
        for j in range(16):
            box(104+37.5*j,864,29,34,G if j<n else R,f if j<n else f*.28)
    footer(k,t)
    return surf.makeImageSnapshot()

def run(k):
    p=P.by[k];n=round(p['length']*24);target=P.work/(k+'.mp4')
    if k in ('shard','hammers','s66','s104','s178','s480','s486'):
        inserts.encode(target,(frame21(k,i/24) for i in range(n)))
    else:
        src=release20.choose(k,20)
        vf="[0:v][1:v]overlay=0:986:shortest=1"
        if k=='bye':
            vf+="[tmp];[tmp][2:v]overlay=0:84:enable='gte(t,9.75)'"
        cmd=['ffmpeg','-y','-v','error','-threads','2','-i',str(src),'-f','rawvideo','-pix_fmt','bgra','-s','1920x94','-framerate','24','-i','pipe:0']
        if k=='bye':cmd+=['-i',str(P.work/'credit.png')]
        cmd+=['-filter_complex_threads','1','-filter_complex',vf,'-frames:v',str(n),'-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-pix_fmt','yuv420p',str(target)]
        canv=sk.Surface(1920,94)
        m.c=legacy.c=art.c=core.c=base.c=canv.getCanvas()
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as child:
            for i in range(n):
                footer(k,i/24,0)
                child.stdin.write(canv.makeImageSnapshot().tobytes())
            child.stdin.close()
            if child.wait():raise RuntimeError(k)
    print(k,flush=True)
def credits():
    canv=sk.Surface(1920,100)
    m.c=legacy.c=art.c=core.c=base.c=canv.getCanvas()
    box(832,1,1046,94,'050809',.88)
    box(832,1,4,94,A)
    txt('Music by Kevin MacLeod  •  incompetech.com  •  CC BY 4.0  •  edited',1854,38,26,F,'sans',1,1,994)
    txt('Five Armies   /   The Descent   /   Clash Defiant   /   Volatile Reaction',1854,76,25,A,'bold',1,1,994)
    canv.makeImageSnapshot().save(str(P.work/'credit.png'),sk.kPNG)
if __name__=='__main__':
    credits()
    with ProcessPoolExecutor(6) as pool:list(pool.map(run,sys.argv[1:] or list(P.by)))
