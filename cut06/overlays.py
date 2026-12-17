"""Film-time overlays. Position estimates and the called measurement are independent."""
from timeline import *
from film import (art,sk,box,dot,txt,font,gem,paint,line,path,dial,col,rect,draw,
                  grad,rule,corners,R,G,A,F,D,grey,W,H,X,Y,BW,BH)
from math import sin,cos,pi,hypot

# Reuse the same falloff across frames. Large soft effects dominate CPU time
# when the radial shader is evaluated independently at every output pixel.
@functools.lru_cache(96)
def halo(h):
    s=sk.Surface(256,256)
    canvas=s.getCanvas()
    canvas.clear(0)
    shader=sk.GradientShader.MakeRadial((128,128),128,[col(h,1),col(h,.33),col(h,0)],[0,.4,1])
    canvas.drawPaint(sk.Paint(Shader=shader))
    return s.makeImageSnapshot()
def glow(x,y,r,h,a=1):
    if r>0 and a>0:draw(halo(h),x-r,y-r,r*2,r*2,min(a,1))
def toast(t):
    x,y=X+BW/2,Y+BH/2
    for prev,(start,j,n,what) in itertools.pairwise(ledger):
        age=t-start
        if not 0<=age<2.26 or start>=455:continue
        redside=j!=prev[1]
        h=R if redside else G
        a=ease(min(age/.25,(2.26-age)/.35))
        y+=22*(1-a)
        c=art.c
        c.saveLayerAlpha(rect(x-476,y-94,952,188),int(a*255))
        box(x-400,y-52,800,104,'080d10',.96)
        for sign in (-1,1):
            line(x-400,y+sign*52,x+400,y+sign*52,A,.93,2)
            gem(x+sign*400,y,12,h)
        txt(('JOHN' if redside else 'ANDREW')+'   /   VICTORY POINTS',x-356,y-12,21,h,'bold',1,-1,528,3)
        txt(what,x-356,y+29,34,F,'serif',1,-1,546)
        txt('+'+str(j+n-prev[1]-prev[2])+' VP',x+354,y+20,48,h,'bold',1,1,170)
        c.restore()
def measure(t,ps,xy,scale):
    if not 125.65<=t<132.8:return
    q=ps['n'][0]
    p=min(ps['t'],key=lambda v:hypot(v[0]-q[0],v[1]-q[1])-v[2])
    x,y=xy(*p[:2])
    u,v=xy(*q[:2])
    length=hypot(u-x,v-y)
    dx,dy=(u-x)/length,(v-y)/length
    x+=dx*p[2]*scale
    y+=dy*p[2]*scale
    u-=dx*q[2]*scale
    v-=dy*q[2]*scale
    a=ease(min((t-125.65)/.7,(132.8-t)/.32))
    u,v=x+(u-x)*a,y+(v-y)*a
    for color,w in [(D,8),(F,3)]:
        line(x,y,u,v,color,a,w)
        for b,d in [(x,y),(u,v)]:line(b-dy*15,d+dx*15,b+dy*15,d-dx*15,color,a,w)
    if t>126.35:
        b,d=(x+u)/2,(y+v)/2
        box(b-100,d-25,200,50,D,a)
        box(b-100,d-25,200,50,A,a,2)
        txt('12.1 IN',b,d+11,32,F,'bold',a,0,185,2)
def emergence(t,xy):
    if not 350.35<t<355.5:return
    for j,(u,v,r,_,_) in enumerate(pieces('o2',276)):
        x,y=xy(u,v)
        age=t-350.35-j*.38
        f=ease(min(age/.9,(355.5-t)/.82))
        if not f:continue
        glow(x,y,114,G,.73*f)
        dot(x,y,46*f,D,.94*f)
        for k in range(12):
            a=k*2.4
            d=36+(k%5)*8
            path([(x,y),(x+cos(a+.23)*31,y+sin(a+.23)*31),(x+cos(a)*d*f,y+sin(a)*d*f)],G,f*.84,2,False)
            z=(age*.74+k*.23)%1
            gem(x+cos(a)*z*90,y+sin(a)*z*74-36*sin(pi*z),5*(1-z),A,f)
        dot(x,y,48*f,G,f,2)
def corrected_camera(t,cx,cy,z):
    for a,b,x,y,zoom in [(141,156,747,169,1.82),(208,217,217,525,1.94),
                         (304.6,317,493,364,1.22),(349,362.7,772,159,1.83),
                         (380,391,770,159,1.7),(392,397.7,199,280,1.39),
                         (399.3,405.8,160,545,1.52),(417,430,563,439,1.64)]:
        f=ease(min((t-a)/1.25,(b-t)/1.2))
        cx,cy,z=cx+(x-cx)*f,cy+(y-cy)*f,z+(zoom-z)*f
    return cx,cy,z
