"""Additional board animation, shared by the two finishing passes."""
import edit as E
import motion,inserts
from render import *
import render as renderer
from math import atan2
from functools import lru_cache
import numpy as np
core.pieces=base.pieces=motion.pieces
core.board=core.board.makeRasterImage()
base.earlier.cache_clear()
old_camera=core.camera
old_obj=core.objective
old_combat=core.combat
old_trails=core.trails
def camera(T,now,lesson,sec):
    init=old_camera(T,now,lesson,sec)
    for a,b,c,d,cx,cy,mag in [(86,89,91,94,654,200,1.35),(181,183.9,186,188,733,152,1.77),
        (240,243,246,249,531,526,1.61),(249,251,254.6,258,501,481,1.74),
        (316,319,322,325,165,228,1.42),(365,367,371,374,339,472,1.45),
        (395.9,398.2,399.36,400.28,520,487,1.58),(400.31,402.1,403.92,405.87,132,555,1.55),
        (421,424,428,431.4,551,488,1.48)]:
        if a<now<d and not lesson:
            f=ease(min((now-a)/(b-a),(d-now)/(d-c)))
            size=mag*BW/930
            tx=X+min(0,max(BW-size*930,BW/2-cx*size))
            ty=Y+min(0,max(BH-size*720,BH/2-cy*size))
            return tuple(i+(j-i)*f for i,j in zip(init,(mag,size,tx,ty)))
    return init
def objective(x,y,r,states,T,now):
    old_obj(x,y,r,states,T,now)
    a,h=next(q for q in reversed(states) if q[0]<=T)
    if h=='duel':
        for j in range(2):
            for arm in range(3):
                angle=now*86+120*arm+60*j
                art.c.drawArc(rect(x-r-11,y-r-11,2*r+22,2*r+22),angle,36,False,paint((R,G)[j],.97,5))
    elif a and T-a<2.4:
        for i in range(2):
            f=(T-a-i*.46)/1.78
            if 0<=f<1:
                dot(x,y,r*(1+f),h,.77*(1-f),6-f*4)
                glow(x,y,2.2*r,h,.31*(1-f))
def trails(ps,xy,T,scale):
    old_trails(ps,xy,T,scale)
    for k,group in ps.items():
        if not group:continue
        prev=base.earlier(k,round(T*24)-5)
        for x,y,r,a,uid in group:
            if uid not in prev or a<.88:continue
            x0,y0=prev[uid]
            dx,dy=x-x0,y-y0
            dist=hypot(dx,dy)
            if not 1.1<dist<70:continue
            power=min(1,(dist-1.1)/12)
            dx/=dist
            dy/=dist
            u,v=xy(x,y)
            rr=r*scale
            # Heading ticks remain independent of the miniature photographs.
            angle=atan2(dy,dx)*180/pi
            art.c.drawArc(rect(u-rr-5,v-rr-5,2*rr+10,2*rr+10),angle-26,52,False,paint(F,power*.95,3))
            if k not in ('w','s','f','b','z','g','a','v','r','m'):continue
            for j in range(5):
                p=(T*1.76+j*.213+uid[1]*.17)%1
                drift=rr*(.41+p*.41)*sin(27*j+uid[1])
                q=rr*(.86+1.97*p)
                sx,sy=u-q*dx+dy*drift,v-q*dy-dx*drift
                glow(sx,sy,rr*(.52+p*.68),'d6b181' if red(k) else '7aedd8',power*(1-p)*.54)
                dot(sx,sy,2*scale,'ffe0a1' if red(k) else G,power*(1-p)*.74)
def spark(x,y,age,color,seed):
    if not 0<=age<.51:return
    f=age/.51
    glow(x,y,89*(1-f),color,.92*(1-f)**2)
    for i in range(10):
        h=2.4*i+seed
        speed=33+i*8
        dx,dy=speed*cos(h),speed*sin(h)
        t=max(0,f-.104)
        line(x+t*dx,y+t*dy+59*t*t,x+f*dx,y+f*dy+59*f*f,color,(1-f)**1.6,3.5-f*2.7)
def combat(ps,xy,now,T,z):
    old_combat(ps,xy,now,T,z)
    for start,src,dst,count,gap,flight in core.fire:
        if not start<=now<start+count*gap+flight+.55 or not ps[src]:continue
        color='bcffbd' if not red(src) else ('99dfff' if src=='i' else 'ffd295')
        for i in range(count):
            age=now-start-i*gap
            if not 0<=age<flight+.53:continue
            x,y=xy(*ps[src][(i*3+1)%len(ps[src])][:2])
            if age<.145:
                power=(1-age/.145)**2
                glow(x,y,140,color,power*.84)
                for a in range(4):
                    angle=1.57*a+now%1
                    line(x,y,x+54*cos(angle),y+54*sin(angle),F,power,3.7)
            if dst and ps[dst]:
                u,v=xy(*ps[dst][i%len(ps[dst])][:2])
                spark(u+11*sin(i*2.4),v+12*cos(i*2.4),age-flight,color,i)
    for a,k,g,d in motion.melee:
        if not a<=T<a+d or not ps[k] or not ps[g]:continue
        j=int((T-a)/.61)
        f=(T-a)/.61-j
        x,y=xy(*ps[k][j%len(ps[k])][:2])
        u,v=min([xy(*p[:2]) for p in ps[g]],key=lambda q:hypot(q[0]-x,q[1]-y))
        if hypot(x-u,y-v)>247:continue
        h='ffeaca' if red(k) else '99ffdc'
        cx,cy=.4*x+.6*u,.4*y+.6*v
        ang=atan2(v-y,u-x)*180/pi
        sign=1 if j%2==0 else -1
        for i in range(6):
            p=f-i*.044
            if p<=0:continue
            radius=38+i*1.7
            art.c.drawArc(rect(cx-radius,cy-radius,2*radius,2*radius),ang+(p-.5)*sign*186,sign*40,False,paint(h,sin(pi*p)*(1-i*.15),5))
        spark(cx,cy,(f-.38)*.61,h,j)
    if 239.22<now<246.36:
        for x,y,r,a,uid in ps['m']:
            if uid[0]!=10:continue
            u,v=xy(x,y)
            p=(now*.84+uid[1]*.25)%1
            for j in range(5):
                h=j*2.4+p*3+uid[1]
                d=(1-p)*r*z*3.1
                dot(u+cos(h)*d,v+sin(h)*d-39*(1-p),3.3,'adffde',sin(pi*p))
    if 299.63<now<307:
        x,y=xy(704.7,133.9)
        for j in range(67):
            t=now-299.63
            h=j*2.4
            f=(1-exp(-t*1.4))*(51+(j*239)%174)
            p=max(0,1-t/(2.3+j%6))
            dot(x+cos(h)*f,y+sin(h)*f-t*6,1.3+j%4,'81fce7',p)
    # Last known hull locations leave glowing metal under the smoke.
    for end,key in [(134,'d'),(221,'b'),(308,'z')]:
        if end<T<end+34:
            for u,v,r,a,uid in motion.pieces(key,end-.95):
                x,y=xy(u,v)
                for j in range(11):
                    f=(now*.6+.27*j)%1
                    q=(1-f)*(1-(T-end)/34)
                    dot(x+sin(j*3+f)*24*z,y-f*71*z,1.7+j%3,'ffa548',q*.94)
                    if j%4==0:glow(x+cos(j)*21*z,y-19*z,44*z,'ec5823',q*.68)
core.camera=camera
core.objective=objective
core.trails=trails
core.combat=combat
def picture(t,i):
    im=renderer.frame(t,renderer.rows[i])
    surf,c=inserts.start()
    c.drawImage(im,0,0)
    inserts.progress(E.shift(t))
    return surf.makeImageSnapshot()
def run(part):
    name,start,length,s,i=part
    target=E.paths(13)[0]/(name+'.mp4')
    inserts.encode(target,(picture(s+n/24,i) for n in range(length*24)))
    print(name,flush=True)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    selected=[p for p in E.parts if 6<=p[4]<=36 and p[3]<455]
    if len(sys.argv)>1:selected=[p for p in selected if p[0] in sys.argv[1:]]
    with ProcessPoolExecutor(9) as pool:list(pool.map(run,selected))
