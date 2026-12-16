"""1080p24 Skia compositor. Render stills, cache independent scenes, or assemble the master."""
import sys, subprocess, os, random, textwrap
from show import *
sys.path.insert(0,str(root.parent))
import art
from art import sk, box, dot, txt, font, gem, glow, paint, line, path, dial, seal, col, surface
from math import pi, sin, cos, hypot
R,G,A,F,D='ff6655','65ebc2','e4bb78','fff0d4','090e10'
grey='b8c4c1'
W,H=1920,1080
X,Y,BW,BH=32,32,1215,1215*720/930
rect=sk.Rect.MakeXYWH
sampling=sk.SamplingOptions(sk.FilterMode.kLinear)
board=sk.Image.open(str(assets/'current-ruins.png'))
photos={p.stem:sk.Image.open(str(p)) for p in (work/'plates').glob('*.png')}
def draw(im,x,y,w,h,a=1):
    c.drawImageRect(im,rect(x,y,w,h),sampling,paint('ffffff',a))
def grad(x,y,w,h,hue,a,b,vertical=False):
    shade=sk.GradientShader.MakeLinear([(x,y),(x if vertical else x+w,y+h if vertical else y)],[col(hue,a),col(hue,b)])
    c.drawRect(rect(x,y,w,h),sk.Paint(Shader=shade))
def rule(x,y,w):
    line(x,y,x+w,y,A,.52,1.2)
    gem(x+w/2,y,9,D)
    gem(x+w/2,y,6,A,1,1.6)
    gem(x+w/2,y,2,A)
def corners(x,y,w,h):
    box(x,y,w,h,A,.68,1.6)
    for u,s in [(x,1),(x+w,-1)]:
        for v,f in [(y,1),(y+h,-1)]:
            line(u,v,u+s*54,v,A,.96,3)
            line(u,v,u,v+f*54,A,.96,3)
            gem(u,v,5,A)
def crop(key,x,y,size,cy=None,a=1):
    # Photographic close-ups. The focus point is expressed on the cropped plate.
    im=photos[key]
    u,v,s=dict(guard=(.48,.513,2.65),atv=(.50,.53,1.12),night=(.43,.337,2.65),
        term=(.50,.36,1.75),dread=(.51,.36,1.35),jump=(.51,.312,1.85),
        immortal=(.412,.345,1.49),bike=(.797,.442,3.15),chaplain=(.61,.51,1.22),
        vets=(.54,.34,1.62),ophydian=(.505,.285,1.85),nekrosor=(.48,.296,1.75),
        captain=(.48,.345,1.52),speeder=(.51,.416,1.48))[key]
    h=size*(cy or s)
    w=h*im.width()/im.height()
    draw(im,x-w*u,y-h*v,w,h,a)
def roundclip(x,y,r):
    p=sk.Path()
    p.addCircle(x,y,r)
    c.clipPath(p,doAntiAlias=True)
def medallion(key,x,y,r,h,t):
    glow(x,y,r*1.8,h,.20)
    dial(x,y,r+13,A,.72,t*.055,72)
    dot(x,y,r+4,'111518')
    c.save()
    roundclip(x,y,r)
    glow(x,y+8,r*1.28,h,.45)
    crop(key,x,y,r*2*(1+.045*sin(t*.44)))
    grad(x-r,y+.5*r,2*r,.51*r,D,0,.55,True)
    c.restore()
    dot(x,y,r,A,.96,1.8)
    for k in [-1,1]:
        line(x+k*(r+20),y,x+k*239,y,A,.54,1)
        gem(x+k*(r+29),y,5,h)
        gem(x+k*231,y,3,A)
@functools.lru_cache(None)
def token(typ):
    global c
    orig=c
    surf=sk.Surface(112,112)
    art.c=c=surf.getCanvas()
    c.clear(0)
    redside=typ<10 or typ in (19,20,21)
    h=R if redside else G
    key={0:'vets',1:'term',2:'guard',5:'bike',6:'chaplain',7:'dread',8:'speeder',9:'atv',10:'immortal',12:'ophydian',15:'night',17:'nekrosor',20:'captain',21:'jump'}.get(typ)
    dot(56,59,53,'000000',.8)
    dot(56,56,50,'230e0f' if redside else '061b1b')
    glow(56,56,57,h,.39)
    if key:
        c.save()
        roundclip(56,56,46)
        crop(key,56,56,93)
        c.restore()
    else:
        # Engraved tactical icons at small scale.
        c.save()
        c.translate(56,56)
        if typ in (1,4,7,9):
            box(-22,-22,44,44,F,1,6)
            if typ==7:box(-12,-12,24,24,h)
            else:line(-12,0,12,0,h,1,6)
        elif typ in (3,19,21):
            for j in [-1,1]:
                for v in [-11,4]:path([(0,v),(32*j,v-12),(18*j,v+5),(0,v+12)],F)
        elif typ in (11,14,16,18):
            gem(0,0,27,F,1,6)
            dot(0,0,8,h)
        elif typ==13:
            dot(0,0,24,h,1,5)
            for j in [-1,1]:line(0,0,23,23*j,F,1,6)
            line(-28,0,0,0,F,1,6)
        else:
            for j in [-1,0,1]:line(-18,-17*j,18,-17*j,F,1,6)
        c.restore()
    dot(56,56,47,h,1,6)
    if typ in (4,6,11,16,18,20,21):
        gem(56,15,12,'141414')
        gem(56,15,9,'ffdc84')
    result=surf.makeImageSnapshot()
    art.c=c=orig
    return result
portraits={'atv':'Invader ATV','term':'Assault Terminators','dread':'Ballistus Dreadnought','guard':'Sanguinary Guard','night':'Nightbringer','bike':'Outriders','chaplain':'Bike Chaplain','immortal':'Immortals','nekrosor':'Nekrosor Ammentar','vets':'Vanguard Veterans','ophydian':'Ophydian Destroyers'}
def tone(key):return G if key in ('immortal','night','nekrosor','ophydian') else R
def panel(t,row):
    sec=row['sec']
    x=1583
    key=row['photo']
    h=tone(key)
    lesson=sec>=360
    txt('B A   C O M M A N D E R',1300,66,23,A,'bold',1,-1)
    txt('40K',1870,66,24,A,'bold',1,1)
    rule(1300,89,568)
    if lesson:
        txt('AFTER THE BATTLE',x,153,38,F,'serif',1,0,548,3)
        txt(row['detail'].upper(),x,218,27,A,'bold',1,0,520,5)
        medallion(key,x,433,140,h,t)
        txt(portraits[key],x,646,35,F,'serif')
    else:
        rd=row['round']
        txt('ROUND',1300,157,36,F,'serif',1,-1,210,4)
        for i in range(5):
            u=1577+i*64
            if i==rd-1:
                gem(u,142,28,A)
                gem(u,142,25,'30281f')
            txt(i+1,u,152,28,F if i==rd-1 else A,'bold',1 if i<rd else .55)
        tt,john,andrew=score(t)
        for i,(u,color,name,v,player) in enumerate([(1440,R,'BLOOD ANGELS',john,'JOHN'),(1725,G,'NECRONS',andrew,'ANDREW')]):
            prev=score(tt-.1)[1+i] if tt else v
            delta=v-prev
            if delta and 0<=t-tt<3.25:
                f=ease((3.25-t+tt)/.6)
                glow(u,302,164,color,.25*f)
                txt('+'+str(delta),u+91,281,28,color,'bold',f)
            txt(name,u,221,27,color,'bold',1,0,258,1)
            txt(v,u,311,91,F,'sans')
            txt(player,u,354,22,grey,'mono',1,0,230,4)
        line(x,205,x,355,A,.35,1.5)
        medallion(key,x,512,115,h,t)
        txt(portraits[key],x,685,34,F,'serif')
    rule(1300,710,568)
    for a,b,who,action,cost,_,_ in calls:
        if a<=t<b:
            team=R if who=='John' else G
            f=ease(min((t-a)/.22,(b-t)/.3))
            box(1301,736,565,185,'10161b',.92)
            box(1301,736,565,185,team,.6,1.5)
            box(1301,736,6,185,team)
            box(1301,736,565*(1-(t-a)/(b-a)),4,team,.93)
            glow(x,795,262,team,.16*f)
            tag='COMMAND POINT' if action=='Thunderstrike' else 'STRATAGEM'
            txt(who.upper()+'   /   '+tag,x,784,23,team,'bold',1,0,525,3)
            txt(action,x,845,44,F,'serif',1,0,517)
            txt(cost or ('RESERVES ARRIVE' if who=='John' else 'FIGHT INTERRUPTED'),x,897,27,A,'bold',1,0,500,3)
            txt('SOURCE   '+tc(row['stream']),x,962,22,grey,'mono',1,0,556,2)
            return
    txt(row['heading'],x,781,49,F,'serif',1,0,556)
    detail='FIELD NOTE' if lesson else row['detail'].upper()
    stat=row['stat']
    # Conceal declared outcomes until the illustrated action has landed.
    reveal={73:81.7,98:98.8,124:134,137:144,176:181,188:195,200:204.4,213:222,237:243,250:258,262:271,275:283.5,288:292,313:324.5,337:346}
    if t<reveal.get(sec,0):
        stat={73:'Contested',98:'Primary',124:'Under fire',137:'Closing in',176:'Survival',188:'The last stand',200:'Reanimation',213:'Fall back',237:'Timing',250:'New target',262:'Counterattack',275:'In the open',288:'Home objective',313:'Final push',337:'Agreed moves'}[sec]
    txt(detail,x,836,24,A,'bold',1,0,530,2)
    txt(stat,x,903,51,h if lesson else F,'serif',1,0,536)
    txt('SOURCE   '+tc(row['stream']),x,962,22,grey,'mono',1,0,556,2)
# Camera label offsets chosen per engagement, in screen pixels.
offsets={'z':(-112,82),'g':(-122,-139),'b':(35,128),'w':(98,126),'n':(-103,142),'t':(-126,-100),'o':(60,99),'o2':(-100,120),'m':(-136,-118),'r':(139,106),'l':(152,100),'u':(158,-105),'e':(-136,98),'c':(130,95),'v':(-93,-119),'a':(132,-117),'f':(-129,112),'i':(-102,109),'d':(-151,75),'y':(150,125)}
def label(k,x,y,occ,focus,t):
    s=groups[k].upper()
    if k=='m' and 269<=t<350:s='PLASMANCER'
    h=R if red(k) else G
    w=font('bold',22).measureText(s)+32
    dx,dy=offsets[k]
    if k=='t' and 165<t<246:dx,dy=113,-155
    if k=='t' and t>=241:s='CHAPLAIN'
    bound=lambda v,l,r:max(l,min(r,v))
    if k=='a' and 168<t<246:dx,dy=-239,-82
    options=[(dx,dy),(dx,-dy),(-dx,dy),(-dx,-dy),(dx,dy*1.7),(-dx,-dy*1.7),(0,200)]
    options.extend((i,j) for i in (-230,230,0,-310,310) for j in (-86,86,-203,203,-265,265))
    for a,b in options:
        u=bound(x+a,X+18+w/2,X+BW-w/2-18)
        v=bound(y+b,Y+91,Y+BH-45)
        if all(abs(u-p)>w/2+rw or abs(v-q)>rh+21 for p,q,rw,rh in occ):break
    else:return
    occ.append((u,v,w/2+6,26))
    line(x,y,u,v,'000000',.92,3.6)
    line(x,y,u,v,h,1,1.6)
    dot(x,y,4,h)
    box(u-w/2,v-19,w,38,'090e10',.96)
    box(u-w/2,v-19,w,38,h,.75,1.3)
    box(u-w/2,v-19,4,38,h)
    txt(s,u+2,v+7,22,F,'bold')
def pulse(x,y,t,h,r):
    a=.72+.21*sin(t*4)
    for j in range(4):
        c.drawArc(rect(x-r,y-r,2*r,2*r),j*90+t*24,53,False,paint(h,a,2.5))
def route(x,y,u,v,h):
    d=hypot(u-x,v-y)
    if d<24:return
    a,b=(u-x)/d,(v-y)/d
    line(x,y,u,v,'000000',.52,8)
    for i in range(0,int(d-10),18):
        line(x+i*a,y+i*b,x+(i+11)*a,y+(i+11)*b,h,.92,3.8)
    path([(u,v),(u-a*17-b*8,v-b*17+a*8),(u-a*17+b*8,v-b*17-a*8)],h)
    dot(x,y,6,h,1,2)
def burst(x,y,age,scale):
    p=age/1.8
    if not 0<=p<=1:return
    r=scale*(1-(1-p)**5)
    glow(x,y,r*2+13,'ff6424',(1-p)**2)
    dot(x,y,r,'ffca72',(1-p)**3,3)
    glow(x,y,r+5,'fff0a0',(1-p)**4)
    for i in range(32):
        a=i*2.4
        d=r*(.31+(i%13)/10)
        u,v=x+d*cos(a),y+d*sin(a)+p*p*56
        if i%4==0:glow(u,v,36+p*25,'191616',.6*(1-p))
        else:line(u,v,u+cos(a)*7,v+sin(a)*7,'ffb155' if i%3 else '181516',1-p,2.7)
def field(t,row):
    sec=row['sec']
    lesson=sec>=360
    T=t
    if lesson:
        T={360:84+(t-360)*1.7,375:181,390:337+(t-390)*.72}[sec]
    cx,cy,z=cam(T) if not lesson else ((679,168,1.6) if sec==360 else (465,360,1))
    scale=BW/930*z
    ox=X+min(0,max(BW-930*scale,BW/2-cx*scale))
    oy=Y+min(0,max(BH-720*scale,BH/2-cy*scale))
    def xy(x,y):return ox+x*scale,oy+y*scale
    def bound(x,y):return X+4<x<X+BW-4 and Y+5<y<Y+BH-5
    c.save()
    c.clipRect(rect(X,Y,BW,BH))
    draw(board,ox,oy,930*scale,720*scale)
    box(X,Y,BW,BH,'100e11',.29)
    # Six centres measured against the supplied overhead in the same orientation.
    for x,y in [(792,157),(164,200),(383,260),(548,476),(758,555),(137,580)]:
        x,y=xy(x,y)
        r=36*scale
        dot(x,y,r,'ebac46',.11)
        for p in [r,r-5]:dot(x,y,p,A,.82,1.4)
        gem(x,y,17,D,.9)
        gem(x,y,13,A,1,2)
        gem(x,y,6,F)
    if T>=337:
        for a in (0,930):
            x,y=xy(a,0)
            grad(x if not a else x-80,y,80,BH,A,.51 if not a else 0,0 if not a else .51)
    ps={k:list(pieces(k,T)) for k in groups}
    centres={k:xy(*center(p)) for k,p in ps.items() if p}
    focus=row['focus']
    if 60<=t<66.65:focus=['g','m']
    if 85<=t<89.65:focus=['b']
    if 89.65<=t<98:focus=['z','d']
    if 98<=t<111:focus=['n','o']
    if 111<=t<124:focus=['t','n']
    if 124<=t<127.67:focus=['t','n']
    if 127.67<=t<137:focus=['n','d','z']
    if 66.65<=t<73:focus=['z']
    if 297.5<=t<300:focus=['w']
    if 360<=t<375 and T>=102:focus=['n','z']
    if sec==375:
        x,y=centres['n']
        u,v=centres['m']
        route(u,v,x,y,A)
        glow((x+u)/2,(y+v)/2,150,D,.82)
        box((x+u)/2-130,(y+v)/2-21,260,42,D,.96)
        txt('BEYOND SUPPORT',(x+u)/2,(y+v)/2+8,22,A,'bold',1,0,245,2)
    for k,(x,y) in centres.items():
        before=center(list(pieces(k,T-3)))
        if before and k not in ('i','o','o2'):
            u,v=xy(*before)
            route(u,v,x,y,R if red(k) else G)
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
            draw(token(uid[0]),x-r,y-r,2*r,2*r,a if k in focus else a*.91)
    for start,src,dst,length in effects:
        if not start<=T<start+length or src not in centres or dst not in centres:continue
        x,y=centres[src]
        u,v=centres[dst]
        h='9bff93' if not red(src) else ('87daff' if src=='i' else 'ff9a49')
        for j in range(3):
            p=((T-start)*2.6+j*.34)%1
            dx,dy=u-x+sin(j*7+T)*26,v-y+cos(j*4+T)*25
            q=max(0,p-.31)
            for w,b,alpha in [(10,h,.21),(3,h,.96),(1.2,F,1)]:line(x+dx*q,y+dy*q,x+p*dx,y+p*dy,b,alpha,w)
            glow(x+p*dx,y+p*dy,19,h,.95)
            glow(x+dx,y+dy,33,h,p**4)
        if src in ('e','c'):pulse(u,v,T,G,48+40*((T-start)%1))
    for end,k in hits:
        if -.42<=T-end<1.38:
            p=center(list(pieces(k,end-.9)))
            if p:burst(*xy(*p),T-end+.42,72*z)
    if 94<T<102.1:
        x,y=xy(884,96)
        pulse(x,y,t,A,47*scale)
        glow(x,y,57*scale,A,.4)
        x=min(x,X+BW-122)
        box(x-101,y+32,202,38,D,.93)
        txt('LANDING GAP',x,y+58,21,A,'bold',1,0,194,2)
    occ=[(*xy(u,v),r*scale,r*scale) for k in focus for u,v,r,a,uid in ps[k]]
    for k in focus:
        if k in centres and bound(*centres[k]):label(k,*centres[k],occ,focus,T)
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
    panel(t,row)

def backdrop(t,key='ruins'):
    im=photos[key]
    w=2190+80*sin(t*.055)
    h=w*im.height()/im.width()
    draw(im,(W-w)*.5,(H-h)*.5,w,h)
    box(0,0,W,H,D,.51)
    grad(0,0,W,H,'030608',.97,.20)
    grad(0,720,W,360,D,0,1,True)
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
    if key=='bike':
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
        draw(photos['tomb'],312-age*4,-73,1760,1180)
        grad(300,0,1220,1080,D,1,0)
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
    if sec in (0,10,405):
        l1,l2,mini,sub={
            0:('THE EMPTY','CORNER','BATTLE REPORT    /    01','Blood Angels    /    Necrons'),
            10:('BLOOD','ANGELS','WARHAMMER   40,000','versus the Necrons'),
            405:('BA','COMMANDER','THE EMPTY CORNER','Subscribe for more battle reports')
        }[sec]
        txt(mini,u,316,27,A,'bold',1,-1,880,5)
        for i,l in enumerate([l1,l2]):
            txt(l,u-5,484+i*155,148,F,'serif',ease((age+.18-i*.18)*1.45),-1,960,3)
        line(u,704,903,704,A,.82,1.8)
        gem(u,704,6,A)
        txt(sub,u,793,49,A,'title',ease(age*1.3),-1,905)
    else:
        redarmy=sec<40
        detail={
            20:('ANGELIC INHERITORS','Captain & Sanguinary Guard','Assault Terminators','Vanguard Veterans'),
            30:('PURGE THE FOE','Two Outrider squads','Two bike Chaplains','Inceptors & speeders'),
            40:('CRYPTEK CONCLAVE','Three blocks of Immortals','Royal Wardens & Plasmancers','Hand of the Dynasty'),
            50:('TAKE AND HOLD','The Nightbringer','Nekrosor Ammentar','Ophydian Destroyers')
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
    backdrop(t)
    box(0,0,W,H,D,.74)
    glow(435,423,640,R,.2)
    glow(1485,423,640,G,.2)
    corners(49,49,1822,894)
    txt('BA COMMANDER    /    FINAL SCORE',960,140,29,A,'bold',1,0,1550,6)
    txt("BLOOD ANGELS VICTORY" if t>=355.6 else "THE FINAL COUNT",960,274,81,F,'serif',1,0,1690,4)
    rule(180,333,1560)
    values=score(t)[1:]
    for j,(s,h,x) in enumerate([('JOHN  /  BLOOD ANGELS',R,570),('ANDREW  /  NECRONS',G,1350)]):
        txt(values[j],x,555,208,h,'sans')
        txt(s,x,634,30,F,'bold',1,0,650,3)
    txt('–',960,524,105,A,'title')
    rule(180,682,1560)
    for i,(b,n) in enumerate(rounds):
        x=305+262*i
        if i==5:b,n=values
        txt('START' if i==0 else 'ROUND '+str(i),x,752,25,A,'bold',1,0,225,3)
        txt(b,x,822,52,R,'sans')
        txt(n,x,888,52,G,'sans')
def frame(t,row):
    global c
    surf=surface()
    c=art.c
    c.clear(col(D))
    if t<60 or t>=405:hero(t,row)
    elif 350<=t<360:result(t)
    else:field(t,row)
    for j in range(84):
        x=(j*381.72+25*sin(j+t*.64))%W
        if x<1260 and 60<=t<405:continue
        y=H-((j*167+t*(10+j%41))%H)
        a=.30+.25*sin(j*7+t*2)
        glow(x,y,8,'fa7527',a*.6)
        dot(x,y,1.55,'ffbc64',a)
    box(0,986,W,94,'060809',.99)
    for a,b,s in row['lines']:
        if a<=t-row['sec']<b:
            if s in comms:
                role,caption,_,length=comms[s]
                tint=G if role=='Immortal' else R
                tag='VOX   /   '+role.upper()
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
    for k in [10,20,30,40,50,60,350,360,375,390,405]:
        if abs(k-t)<.38:box(0,0,W,H,'020405',.85*(1-ease(abs(k-t)/.38)))
    if t<.72 or t>414:box(0,0,W,H,'000000',1-ease(min(t/.72,415-t)))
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
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(work/'long.txt'),'-i',str(work/'master.wav'),'-i',str(work/'score.wav'),'-i',str(out/'The-Empty-Corner-Cut03.srt'),'-i',str(work/'titles.txt'),'-map','0:v','-map','1:a','-map','2:a','-map','3:s','-map_chapters','4','-metadata','title=The Empty Corner | Cut 03 | BA Commander • Blood Angels vs Necrons','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:a:0','handler_name=English narration and battle mix','-metadata:s:a:1','language=zxx','-metadata:s:a:1','handler_name=Music and effects without speech','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',str(out/'The-Empty-Corner-Cut03.mp4')],check=True)
def proxy():
    source=str(out/'The-Empty-Corner-Cut03.mp4')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','5','-i',source,
                    '-frames:v','1','-q:v','2',str(out/'Poster.jpg')],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',source,
                    '-map','0:v:0','-map','0:a:0','-map_chapters','0',
                    '-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-preset','fast',
                    '-threads','10','-b:v','1540k','-maxrate','2600k','-bufsize','4800k',
                    '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',
                    str(out/'Review-720p.mp4')],check=True)

if __name__=='__main__':
    args=sys.argv[1:]
    if args[0]=='render':
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(6) as pool:list(pool.map(segment,map(int,args[1:]) if args[1:] else range(len(rows))))
    elif args[0]=='assemble':assemble()
    elif args[0]=='proxy':proxy()
    else:
        for arg in args:
            t=float(arg)
            row=next(r for r in rows if r['sec']<=t<r['end'])
            frame(t,row).save(str(work/f"proof{arg}.jpg"),sk.kJPEG,94)
