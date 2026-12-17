"""Four annotated time-outs plus the players' alternative. All routes are schematic."""
import reel as S
import inserts,motion,math
from render import *
import render as m
views={
 'gap':(97,3.48,765,148,'dz','The open corner','ATV IN COVER','A gap behind the wall','NIGHTBRINGER','Room to arrive',9,G),
 'interrupt':(board_time(199.9),4.1,710,120,'atn','The interrupt','NIGHTBRINGER','3 wounds left','VETERANS II','5 waiting to fight',15,G),
 'return':(board_time(245.9),3.9,539,476,'bme','Back to full strength','IMMORTALS II','Centre restored','OUTRIDERS I','In the firing line',10,G),
 'edges':(board_time(441.9),1.31,465,360,'wmef','Two open flanks','OUTRIDERS II','Left edge clear','INCEPTORS','Right edge open',5,R),
 'debrief':(97,1.31,465,360,'dzgbmlw','A different landing','PLAYED','The far corner','WHAT IF?','Threaten the middle',15,G)}
boardmap=board.makeRasterImage()
def pause(k,t,v,c):
    T,z,cx,cy,units,title,h1,l1,h2,l2,idx,h=views[k]
    f=ease((t-.4)/4.9)
    z*=1+.034*f if k not in ('debrief','edges') else 1
    ox=31+max(1216-930*z,min(0,608-cx*z))
    oy=31+max(942-720*z,min(0,471-cy*z))
    def pt(x,y):return ox+x*z,oy+y*z
    c.save()
    c.clipRect(rect(31,31,1216,942))
    draw(boardmap,ox,oy,z*930,z*720)
    box(31,31,1216,942,'080608',.5)
    for key in units:
        for x,y,r,op,uid in motion.pieces(key,T):
            a,b=pt(x,y);r*=z
            glow(a,b,r*1.8,D,.9)
            draw(token(uid[0]),a-r,b-r,r*2,r*2,op)
    if v>=16:
        for j in range(32):
            dot(35+(j*337+t*8)%1190,31+(j*135-12*t)%940,1+j%3,A,.14+.09*math.sin(t*3+j))
    def mark(x,y,r,color,delay=0):
        a,b=pt(x,y);f=ease((t-delay)/.52)
        glow(a,b,r*1.4,color,.25*f)
        dot(a,b,r,color,.85*f,3)
        if v>=16:
            dial(a,b,r+11,color,.85*f,t*.05,48)
            dot(a,b,r+24*((t-delay)%1.75),color,.5*f*(1-(t-delay)%1.75/1.75),3)
    def label(x,y,msg,color,delay=0):
        a,b=pt(x,y)
        w=font('bold',29).measureText(msg)/2+35
        inserts.badge(max(45+w,min(1233-w,a)),b,msg,color,ease((t-delay)/.4))
    def path(x,y,X,Y,color,delay):
        if v<16:return
        a,b=pt(x,y);u,q=pt(X,Y);p=ease((t-delay)/1.25)
        if not p:return
        d=math.hypot(u-a,q-b);dx=(u-a)/d;dy=(q-b)/d
        for j in range(0,int(d*p),29):
            line(a+dx*j,b+dy*j,a+dx*(j+16),b+dy*(j+16),color,.93,5)
        U=a+dx*d*p;V=b+dy*d*p
        for side in [-1,1]:line(U,V,U-22*dx+side*dy*14,V-22*dy-side*dx*14,color,1,5)
    if k=='gap':
        mark(720,197,89,R);label(720,240,'ATV',R)
        mark(890,115,94,G,2.23);label(878,72,'OPEN',G,2.36)
        path(746,161,857,121,A,2.49)
    if k=='interrupt':
        mark(718,161,114,G)
        label(718,207,'3 WOUNDS',G)
        label(675,57,'VETERANS II',R)
        path(697,140,673,108,R,2.91)
    if k=='return':
        mark(557,468,215,G);label(558,390,'IMMORTALS II',G)
        label(460,504,'OUTRIDERS I',R,.42)
        label(552,576,'REANIMATOR',G,.92)
        for j in range(3):path(523+j*3,448+18*j,486+j*7,444+16*j,G,2.45+j*.26)
    if k=='edges':
        mark(57,349,72,R);label(118,251,'OUTRIDERS II',R)
        path(57,407,57,571,A,1.5)
        mark(873,261,52,A,2.2);label(802,179,'LANDING ZONE',A,2.31)
        path(830,340,878,270,A,3.35)
    if k=='debrief':
        onset=4.55 if v==17 else 8.53
        p=ease((t-onset)/1.64)
        for x,y,alpha in [(890,115,1-.72*p),(525,360,p)]:
            a,b=pt(x,y);rad=40
            draw(token(15),a-rad,b-rad,2*rad,2*rad,alpha)
        mark(890,115,52,G);label(795,46,'PLAYED',G)
        mark(525,360,58,A,onset);label(358,356,'WHAT IF?',A,onset)
        path(850,139,568,328,A,onset)
        label(424,683,'IMMORTALS',G,3.38)
        for j,(x,y) in enumerate([(407,237),(683,285),(588,184)]):
            path(x,y,477+j*50,332 if j!=2 else 308,R,13.51+.61*j)
        for j in range(3):path(425+j*32,583,464+j*69,402,G,17.68+.26*j)
    c.restore()
    corners(31,31,1216,942)
    tag='HYPOTHETICAL' if k=='debrief' else 'AGREED MOVES' if k=='edges' else 'TACTICAL PAUSE'
    inserts.badge(250,92,tag)
    x=1582
    glow(x,454,504,h,.097)
    mic=S.original(k,v)
    txt('AT THE TABLE' if mic else 'BA COMMANDER',x,112,30,A,'bold',1,0,551,5)
    rule(1310,152,544)
    txt(title,x,255,57,F,'serif',1,0,565)
    dial(x,443,139,A,.77,t*.05,64)
    draw(token(idx),x-113,330,226,226)
    for j,(heading,detail) in enumerate([(h1,l1),(h2,l2)]):
        y=655+j*159
        alpha=1 if not j else .25+.75*ease((t-((4.55 if mic else 8.53) if k=='debrief' else 2.42))/.46)
        txt(heading,x,y,30,h if not j else A,'bold',alpha,0,528,4)
        txt(detail,x,y+65,47,F,'serif',alpha,0,555)
    txt('SCHEMATIC    /    NOT TO SCALE' if k=='debrief' else 'SOURCE   '+('%02d:%02d:%02d'%(S.by[k]['stream']//3600,S.by[k]['stream']//60%60,S.by[k]['stream']%60)),x,954,23,'bcc5bd','mono',1,0,530,2)
