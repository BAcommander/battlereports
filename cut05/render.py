"""Cut 05. Skia battle passes over the original miniature tracks."""
from timeline import *
import film as legacy
from film import (art,sk,box,dot,txt,font,gem,glow,paint,line,path,dial,col,surface,
    rect,draw,grad,rule,corners,token,photos,board,panel,route,label,pulse,burst,backdrop,
    R,G,A,F,D,grey,W,H,X,Y,BW,BH)
from math import pi,sin,cos,hypot,exp
import shutil,subprocess

# These are editorial changes of control or pressure described in the commentary.
# Brass leaves control unspecified. Split arcs indicate a fight for the point.
objectives=[
 (792,157,[(0,R),(135,'duel'),(141,R),(285,'duel'),(289,G)]),
 (164,200,[(0,A)]),(383,260,[(0,A)]),
 (548,476,[(0,A),(155,'duel'),(204,G),(264,'duel'),(324.5,G)]),
 (758,555,[(0,A),(81.7,G),(281,A)]),
 (137,580,[(0,G),(189,'duel'),(234,R),(264,A)])]
def objective(x,y,r,states,T,now):
    if x<X-r*1.5 or x>X+BW+r*1.5 or y<Y-r*1.5 or y>Y+BH+r*1.5:return
    start,h=next(pair for pair in reversed(states) if pair[0]<=T)
    colors=(R,G) if h=='duel' else (h,h)
    change=ease(1-(T-start)/1.7)
    k=.5+.5*sin(now*3+x*.0006)
    dot(x,y,r,D,.24)
    dot(x,y,r,colors[0],.06+.05*k)
    dot(x,y,r+4,D,.71,2)
    dot(x,y,r-5,A,.68,1.2)
    for i in range(8):
        color=colors[i//4]
        a=45*i+3+(now*7 if h=='duel' else 0)
        art.c.drawArc(rect(x-r,y-r,2*r,2*r),a,39,False,paint(color,.8+.19*k,3.4))
        if i%2==0:
            b=(a-3)*pi/180
            gem(x+r*cos(b),y+r*sin(b),4,color)
    gem(x,y,17,D,.96)
    gem(x,y,13,colors[0],1,2)
    gem(x,y,6,colors[1])
    if change:
        glow(x,y,r*1.8,colors[0],change*.36)
        dot(x,y,r*(1.6-.6*change),colors[1],change,2.6)

@functools.lru_cache(400)
def earlier(k,frame):
    return {uid:(u,v) for u,v,r,a,uid in pieces(k,frame/24) if a>.88}
def trails(ps,xy,T,scale):
    # Work backwards through actual interpolated poses, never crossing a reserve fade.
    for k,group in ps.items():
        if not group or not any(t-5.4<T<t+2.5 for t,_ in tracks[k][1:]):continue
        h=R if red(k) else G
        samples=[earlier(k,round(T*24)-i*6) for i in range(1,11)]
        for j,(u,v,r,a,uid) in enumerate(group):
            if a<.92:continue
            x,y=xy(u,v)
            pts=[(x,y)]
            for pos in samples:
                if uid not in pos:break
                q=xy(*pos[uid])
                if math.dist(q,pts[-1])>42*scale:break
                pts.append(q)
            if len(pts)<2 or math.dist(pts[0],pts[-1])<r*scale+3:continue
            for i,((ax,ay),(bx,by)) in enumerate(itertools.pairwise(pts)):
                fade=(1-i*.1)**1.35
                if abs(ax-bx)+abs(ay-by)<.7:continue
                line(ax,ay,bx,by,h,.22*fade,10*fade+2)
                line(ax,ay,bx,by,h,.92*fade,2.7*fade+1)
            if not j:
                dx,dy=x-pts[-1][0],y-pts[-1][1]
                d=hypot(dx,dy)
                dx,dy=dx/d,dy/d
                ax,ay=x+dx*(r*scale+15),y+dy*(r*scale+15)
                path([(ax-10*dx+dy*9,ay-10*dy-dx*9),(ax,ay),
                      (ax-10*dx-dy*9,ay-10*dy+dx*9)],h,ease(d/70),3,False)

def atmosphere(now):
    # Slow disjoint wisps with a subtle split of warm and cold light.
    glow(330+124*sin(now*.15),70,724,'ff7145',.115)
    glow(1004+126*sin(now*.12),953,746,'33cec1',.12)
    for j in range(13):
        x=(j*302+now*(6+j%7))%2150-430
        y=493+442*cos(j*7.2+now*.047)
        glow(x,y,205+j%4*61,'c1cbbe',.046+.019*sin(j*16+now*.27))
    for j in range(55):
        x=(j*277.72+23*sin(j*2.31+now*.51)+now*3)%BW+X
        y=Y+BH-(j*177+now*(13+j%21))%BH
        q=sin((y-Y)*pi/BH)**2*(.39+.31*sin(now*1.85+j*3))
        if q>.08:
            glow(x,y,10,'ff682e',q*.56)
            line(x,y,x+1,y-3,'ffb86a',q,2)

def debris(T,xy,scale):
    # Scorch plates and smoke persist at the final pose, beneath surviving units.
    for end,key in [(134,'d'),(221,'b'),(308,'z')]:
        if T<end:continue
        age=T-end
        for j,(u,v,r,_,_) in enumerate(pieces(key,end-.95)):
            x,y=xy(u,v)
            if x<X-100 or x>X+BW+110 or y<Y-80 or y>Y+BH+220:continue
            radius=r*scale*1.19
            f=.15+.85*exp(-age/26)
            glow(x,y,radius*1.85,'000000',.94)
            def shard(i,s):return (x+radius*s*cos(i),y+radius*s*sin(i))
            for i in range(8):
                ang=i*2.4+j
                p=shard(ang,.46+.49*sin(i*3.9)**2)
                q=shard(ang+.58,.41+.34*cos(i*4.1)**2)
                path([shard(ang,.08),p,q],'221e1b',.92)
                line(*p,*q,'816858',.78,1.6)
                if i%2:line(*shard(ang,.17),*shard(ang,.52),'ff6222',f,2)
            glow(x,y,radius*.82,'ff4c12',f*(.62+.17*sin(T*15)))
            for i in range(12):
                p=(i/12+T*.35)%1
                b=(p**1.3)*radius
                xx=x+sin(i*7+T*1.4)*radius*.34+b*1.17
                yy=y-radius*3.4*p
                glow(xx,yy,radius*(.67+p),'141215',.68*(1-p)*(.28+.72*f))
                if f>.27:dot(xx+sin(i)*13,yy,1.6,'ffab52',f*(1-p))

def fissures(t,x,y):
    life=ease((t-102)/1.8)*ease((112-t)/1.9)
    if not life:return
    glow(x,y,370,'22ffa6',life*(.54+.1*sin(t*17)))
    for j in range(11):
        a=j*2.4
        last=(x,y)
        size=(186+115*sin(j*7.78)**2)*ease((t-102-j*.10)/1.59)
        if size<1:continue
        for i in range(1,14):
            d=i/13*size
            b=a+.13*sin(j*41.35+i*8.67)
            pt=(x+d*cos(b),y+d*sin(b))
            strength=life*(1-i/16)*(.86+.14*sin(j+19*t))
            for w,h,l in [(12,'02f39b',.19),(5.1,'0bff98',.72),(2,'d0fff1',1)]:
                line(*last,*pt,h,l*strength,w)
            if i in (4,8,10):
                line(*pt,pt[0]+40*cos(b+1),pt[1]+40*sin(b+1),G,strength*.82,2)
            last=pt
    for i in range(35):
        p=(t*.7+i*.47)%1
        u=x+sin(i*2.73)*(40+168*p)
        v=y+cos(i*2.73)*120-p*158
        gem(u,v,(2+i%5)*(1-p),'adffcf',life*(1-p))
    for j in range(3):
        p=(t*.72+j/3)%1
        dot(x,y,219*(p if t>108 else 1-p),G,.7*life*sin(p*pi),2.2)

def mantle(x,y,r,t):
    # A larger silhouette for the shard without changing board measurements.
    glow(x,y,r*2.12,'14ffad',.53+.12*sin(t*4))
    dot(x,y,r*1.19,'04211c',.96)
    for j in range(3):
        a=t*35+j*120
        art.c.drawArc(rect(x-r*1.2,y-r*1.2,2.4*r,2.4*r),a,93,False,paint(G,.98,2.4))
        b=(a+106)*pi/180
        gem(x+cos(b)*r*1.2,y+sin(b)*r*1.2,4.5,'c0ffe2')

def strike(x,y,u,v,age,h,index,flight=.24,melee=False):
    dx,dy=u-x,v-y
    d=max(1,hypot(dx,dy))
    a,b=dx/d,dy/d
    p=min(1,age/flight)
    if melee:
        q=1-min(1,age/.52)
        for j in range(2):
            r=34+9*j
            angle=math.degrees(math.atan2(b,a))-131+72*p
            art.c.drawArc(rect(u-r,v-r,2*r,2*r),angle,119*p,False,paint(h,q,6-j*3))
    else:
        # Short, directional source cone. Head and tail move independently.
        if age<.14:
            f=1-age/.14
            glow(x,y,66,h,f*.97)
            for j in [-1,0,1]:
                l=34 if j else 61
                path([(x-b*10,y+a*10),(x+a*l*f-b*j*16,y+b*l*f+a*j*16),(x+b*10,y-a*10)],h,f*.78)
            glow(x+a*8,y+b*8,23,'fffdf1',f)
        if p<1:
            tail=max(0,p-.21)
            for w,color,opacity in [(15,h,.18),(6,h,.86),(2,'fffbea',1)]:
                line(x+dx*tail,y+dy*tail,x+dx*p,y+dy*p,color,opacity,w)
            glow(x+dx*p,y+dy*p,21,h,.95)
    if age<flight:return
    q=min(1,(age-flight)/.54)
    f=1-q
    glow(u,v,80+37*q,h,.96*f**2)
    glow(u,v,37*f,'ffffff',f**3)
    dot(u,v,54*(1-f**3),h,f**2,2.7)
    for j in range(13):
        angle=j*2.4+index
        length=(17+(j*63)%67)*(1-f*f)
        ax,ay=cos(angle),sin(angle)
        xx=u+ax*length
        yy=v+ay*length+q*q*28
        line(xx,yy,xx+ax*12*f,yy+ay*12*f,h if j%3 else F,f,2.4)

def burning_hull(x,y,age):
    strength=ease(min(age*9,(2.75-age)*1.05))
    if not strength:return
    glow(x,y,210,'ff4317',strength*.57)
    for j in range(21):
        p=(age*.78+j*.347)%1
        u=x+sin(j*4.5)*28+p*(35+12*sin(age*4+j))
        v=y-p*141
        glow(u,v,26+36*p,'181415',strength*.84*(1-p))
    for j in range(18):
        p=(age*(1.8+j%4*.16)+j*.732)%1
        u=x+32*sin(j*2.4)+8*sin(age*9+j)*p
        v=y+16*cos(j*2.4)-p*(48+j%4*12)
        glow(u,v,41-26*p,'ff6313',strength*(1-p))
        glow(u,v,21-13*p,'fff291',strength*(1-p)**1.5)
        line(u+15*p,v-51*p,u+17*p,v-59*p,'ffb151',strength*(1-p),2.1)

def revival(ps,xy,now):
    # The tray has just cleared. Link the Reanimator and then the orb to returning models.
    if not 239.18<=now<246:return
    for src,start,dur in [('e',239.18,3.39),('c',242,4)]:
        if not start<=now<start+dur or not ps[src]:continue
        x,y=xy(*center(ps[src]))
        strength=ease(min((now-start)*3,(start+dur-now)*2))
        glow(x,y,89,G,strength*.72)
        models=sorted([p for p in ps['m'] if p[4][0]==10],key=lambda p:-p[4][1])[:5]
        for j,(u,v,r,_,uid) in enumerate(models):
            u,v=xy(u,v)
            p=((now-start)*1.18-j*.135)%1
            def point(q):
                d=sin(q*pi)
                return (x+(u-x)*q+sin(j*3+now*2)*d*41,
                        y+(v-y)*q-d*(63+8*j)+d*4*sin(18*q+now*6))
            pts=[point(i/13) for i in range(14)]
            path(pts,'21fc97',strength*.21,10,False)
            path(pts,'74ffd4',strength*.85,1.85,False)
            a,b=point(p)
            glow(a,b,29,G,strength)
            dot(a,b,4,'ddffeb',strength)
            glow(u,v,52,G,p*strength*.87)
            dot(u,v,24+17*p,'88ffd0',strength*(1-p),2.4)

# Seconds on the film clock. Align flashes to the actual audio cues even when
# the board slows down under a roll or a reaction.
fire=[
 (173.12,'f','n',3,.46,.38),(178.16,'i','n',6,.31,.23),
 (251.85,'m','b',6,.34,.19),(312,'m','v',4,.36,.19),
 (321.32,'f','y',3,.46,.38),(356.60,'z',None,1,.32,.29),
 (358.05,'z',None,5,.17,.22),(367.47,'r','g',4,.36,.19),(375.03,'r','g',4,.36,.19)]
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
                u,v=x-166+j*21,y-124+j*7
                if age>=flight:continue
            strike(x,y,u+11*sin(j*2.4),v+12*cos(j*2.4),age,h,j,flight)
    for start,src,dst,length in effects:
        if src in ('e','c','i','f','m','r') or not ps[src] or not ps[dst] or not start<=T<start+length:continue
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
    # Keep leader labels off the Ballistus as the model fades and the wreck ignites.
    if 133<=now<146:occ.append((*xy(659,194),106,108))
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
    panel(now,row)


def arrival(t):
    age=t-106
    alpha=ease(min(age/.19,(109-t)/.29))
    if alpha<=0:return
    c.saveLayerAlpha(rect(0,0,W,986),int(alpha*255))
    c.clipRect(rect(0,0,W,986))
    backdrop(t,'tomb')
    box(0,0,W,986,'020808',.82)
    v=ease(age/.83)
    x,y=1347,420
    glow(x,y,831,'00ffb3',.47+.47*v)
    dot(x,y,335+29*v,'000709',.94)
    dot(x,y,335+29*v,'baffda',.75,3)
    for j in range(3):
        dial(x,y,373+24*j,G,.47+.17*sin(age*4+j),(-1)**j*age*.095,96)
    for j in range(78):
        a=j*2.4+age*.072
        r=364+((age*.35+j*.293)%1)*680
        line(x+r*cos(a),y+r*sin(a),x+(r+45)*cos(a),y+(r+45)*sin(a),G,.3*sin(j)**2,1.8)
    im=photos['night']
    height=1450+age*55
    width=height*im.width()/im.height()
    draw(im,x-width*.436,500-height*.327+(1-v)*129,width,height)
    box(0,0,W,986,'010509',.70*(1-v))
    grad(0,0,1130,986,'03080a',1,0)
    grad(0,654,W,332,'03080a',0,.98,True)
    for j in range(50):
        p=(age*(.19+.013*(j%10))+j*.173)%1
        u=1344+sin(j*1.7+age*.14)*645
        y=1030-1130*p
        if j%3==0:glow(u,y,129,'25ffb4',.18*sin(pi*p))
        else:
            line(u,y,u+4*sin(j),y+12,G,sin(pi*p)*.82,2.5)
            glow(u,y,17,'4effb4',.51*sin(pi*p))
    txt('NECRONS    /    RESERVES',111,231,30,G,'bold',1,-1,880,5)
    line(112,277,830,277,A,.7,1.7)
    gem(830,277,5,A)
    txt("C’TAN SHARD",110,387,45,A,'serif',ease(age*3),-1,810,4)
    txt('THE',105,531,111,F,'serif',ease((age-.57)*4),-1)
    txt('NIGHTBRINGER',100,676,136,F,'serif',ease((age-.70)*4),-1,1030)
    txt('360 PTS    /    ROUND TWO',112,812,32,A,'bold',ease((age-1.10)*3),-1,810,3)
    flash=max(0,1-abs(age-.69)*3.6)
    box(0,0,W,986,'b7ffef',flash**2*.52)
    corners(37,37,1846,917)
    c.restore()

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
            action='FINAL SAVES'
        else:n=min(n,42)
    im=sk.Image.open(str(work/key[1:]/f'{n:03}.png'))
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
    # A literal one-to-one blit. Do not upscale tiny picture-in-picture footage.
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

from film import opening,hero,subscribe,result
def frame(t,row):
    global c
    surf=surface()
    c=legacy.c=art.c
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
    cached=original.work/target.name
    if i in (0,1,2,3,4,5,37,41) and cached.exists():
        shutil.copyfile(cached,target)
        return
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
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(work/'long.txt'),'-i',str(work/'master.wav'),'-i',str(work/'male.wav'),'-i',str(work/'score.wav'),'-i',str(out/'Blood-Angels-vs-Necrons-Cut05.srt'),'-i',str(work/'titles.txt'),'-map','0:v','-map','1:a','-map','2:a','-map','3:a','-map','4:s','-map_chapters','5','-metadata','title=Blood Angels vs Necrons | BA Commander | Cut 05','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:a:0','handler_name=English - female narrator','-metadata:s:a:1','language=eng','-metadata:s:a:1','handler_name=English - male narrator','-disposition:a:1','0','-metadata:s:a:2','language=zxx','-metadata:s:a:2','handler_name=Music and effects without speech','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movie_timescale','1000','-video_track_timescale','24000','-movflags','+faststart',str(out/'Blood-Angels-vs-Necrons-Cut05.mp4')],check=True)
def proxy():
    global c
    source=str(out/'Blood-Angels-vs-Necrons-Cut05.mp4')
    poster=surface()
    c=legacy.c=art.c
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
