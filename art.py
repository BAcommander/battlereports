"""Ink, brass and stone. Board coordinates follow the 640 x 360 overhead feed."""
import skia as sk
import math, random, functools
from math import pi,sin,cos
from pathlib import Path
import numpy as np
from PIL import Image,ImageFilter

W,H=1920,1080
X,Y,S=40,57,2.64
R,G,A,F,D="ff6257","56efd0","dfb572","fff1cf","0a0d0f"
ink="121618"
fonts={}
def col(h,a=1):
    return (min(255,max(0,round(a*255)))<<24)+int(h,16)
def paint(h,a=1,w=0):
    p=sk.Paint(Color=col(h,a),AntiAlias=True)
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
    return p
def line(x,y,u,v,h,a=1,w=1):
    c.drawLine(x,y,u,v,paint(h,a,w))
def box(x,y,w,b,h,a=1,k=0):
    c.drawRect(sk.Rect.MakeXYWH(x,y,w,b),paint(h,a,k))
def dot(x,y,r,h,a=1,w=0):
    if r>0:c.drawCircle(x,y,r,paint(h,a,w))
def path(pts,h,a=1,w=0,close=True):
    p=sk.Path()
    p.moveTo(*pts[0])
    for pt in pts[1:]:p.lineTo(*pt)
    if close:p.close()
    c.drawPath(p,paint(h,a,w))
def gem(x,y,r,h,a=1,k=0):
    path([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],h,a,k)
def glow(x,y,r,h,a=1):
    if r<=0 or a<=0:return
    p=sk.Paint(Shader=sk.GradientShader.MakeRadial((x,y),r,[col(h,a),col(h,a*.33),col(h,0)],[0,.4,1]))
    c.drawCircle(x,y,r,p)
@functools.lru_cache(None)
def face(name):
    return sk.Typeface.MakeFromFile("C:/Windows/Fonts/"+dict(title="constan",serif="constanb",sans="bahnschrift",mono="consola",bold="consolab",italic="constani")[name]+".ttf")
@functools.lru_cache(400)
def font(name,size):
    f=sk.Font(face(name),size)
    f.setSubpixel(True)
    return f
def txt(s,x,y,size,h=F,f="sans",a=1,align=0,limit=1900,space=0):
    s=str(s)
    ft=font(f,size)
    width=ft.measureText(s)+space*(len(s)-1)
    if width>limit:
        size=round(size*(limit-space*(len(s)-1))/(width-space*(len(s)-1)),1)
        ft=font(f,size)
        width=ft.measureText(s)+space*(len(s)-1)
    x-=width*(align+1)/2
    p=paint(h,a)
    if space:
        for ch in s:
            c.drawString(ch,x,y,ft,p)
            x+=ft.measureText(ch)+space
    else:c.drawString(s,x,y,ft,p)
def dial(x,y,r,h,a=1,angle=0,n=60):
    dot(x,y,r,h,a*.67,1.4)
    dot(x,y,r*.91,h,a*.55,1)
    for i in range(n):
        th=i*2*pi/n+angle
        b=r*(.81 if i%5==0 else .94)
        line(x+cos(th)*b,y+sin(th)*b,x+cos(th)*r,y+sin(th)*r,h,a,2 if i%5==0 else 1)
def seal(x,y,r,h,angle=0,red=True):
    c.save()
    c.translate(x,y)
    c.scale(r/100,r/100)
    glow(0,0,154,h,.23)
    dial(0,0,94,A,.65,angle)
    for i in range(12):
        u=2*pi*i/12-angle
        gem(102*cos(u),102*sin(u),4,A,.8)
    for sign in [1,-1]:
        c.save()
        c.scale(sign,1)
        if red:
            for i in range(7):
                u,v=155-14*i,-54+19*i
                pts=[(24,-21+i*8),(u-18,v+7),(u,v-6),(u-8,v+11),(u-25,v+20),(28,-13+i*10)]
                path(pts,D)
                path(pts,A,.94,1.6)
                line(32,-17+i*9,u-19,v+13,F,.55,3)
        else:
            for i in range(3):
                k=36+i*15
                path([(k,-44),(k+9,-54),(k+9,18),(20,70-i*16),(20,59-i*16),(k,13)],h,.75)
            line(0,-79,30,-45,A,1,3)
            line(30,-45,30,-21,A,1,3)
        c.restore()
    if red:
        pts=[(0,-66),(26,9),(24,28),(13,43),(0,48),(-13,43),(-24,28),(-26,9)]
        path(pts,"73131b")
        path(pts,F,1,3)
        path([(0,-58),(0,38),(-19,22),(-19,9)],R)
        path([(0,-58),(19,11),(0,3)],"cc2530")
    else:
        gem(0,0,37,D)
        gem(0,0,35,A,1,3)
        dot(0,0,18,h,1,5)
        dot(0,0,7,F)
        line(0,36,0,77,h,1,6)
    c.restore()

def surface():
    global c
    s=sk.Surface(W,H)
    c=s.getCanvas()
    return s
def background():
    s=surface()
    rng=np.random.default_rng(40)
    random.seed(312)
    u=random.uniform
    yy,xx=np.mgrid[:H,:W]
    def noise(k):
        return np.asarray(Image.fromarray(rng.normal(0,1,(H//k,W//k)).astype("f")).resize((W,H),Image.Resampling.BICUBIC))
    p=noise(1)*4+noise(3)*3+noise(12)*4+noise(62)*6+noise(170)*7
    vign=np.clip(1.12-((xx-650)/870)**2*.64-((yy-500)/685)**2*.62,.24,1)
    base=np.array([64,64,59])+p[:,:,None]
    base*=vign[:,:,None]
    panel=np.array([17,19,21])+p[:,:,None]*.32
    mask=(xx>=X)&(xx<=X+466*S)&(yy>=Y)&(yy<=Y+350*S)
    arr=np.where(mask[:,:,None],base,panel).clip(0,255).astype('uint8')
    c.drawImage(sk.Image.fromarray(np.dstack((arr,np.full((H,W),255,'uint8'))),colorType=sk.ColorType.kRGBA_8888_ColorType),0,0)
    c.save()
    c.clipRect(sk.Rect.MakeXYWH(X,Y,466*S,350*S))
    c.translate(X,Y)
    c.scale(S,S)
    for i in range(300):
        x,y=u(0,466),u(0,350)
        a=u(0,6.3)
        for j in range(random.randint(3,15)):
            a+=u(-.9,.9)
            l=u(.5,4)
            b,d=x+cos(a)*l,y+sin(a)*l
            line(x,y,b,d,D,.33,.35)
            line(x,y+.3,b,d+.3,F,.12,.2)
            x,y=b,d
    for x,y,r in [(50,201,25),(392,181,32),(240,155,50),(152,235,19),(320,32,17),(126,54,24)]:
        glow(x,y,r*1.8,"010508",.67)
        for i in range(110):
            a=u(0,6.3)
            b=u(.72,1.2)*r
            dot(x+b*cos(a),y+b*sin(a),u(.1,1),random.choice([D,F]),u(.08,.3))
    for i in range(31):line(466*i/30,0,466*i/30,350,A,.19,.3)
    for i in range(23):line(0,350*i/22,466,350*i/22,A,.19,.3)
    for i in range(16):
        for j in range(12):
            x,y=466*i/15,350*j/11
            line(x-1.3,y,x+1.3,y,A,.45,.4)
            line(x,y-1.3,x,y+1.3,A,.45,.4)
    for x,y,rot in [(206,144,17),(261,225,197)]:
        c.save()
        c.translate(x,y)
        c.rotate(rot)
        pts=[(-39,-16),(40,-12),(24,-1),(-13,31),(-39,32)]
        path(pts,"9a784d",.25)
        path(pts,"edd4ac",.42,.75)
        for i in range(14):
            line(-38,-i*2.2+30,-15+3.5*i,-i*2.2+30,D,.31,.5)
        c.restore()
    def wall(x,y,L,rot):
        c.save()
        c.translate(x,y)
        c.rotate(rot)
        for i in range(int(L*1.3)):
            b,d=u(-5,L+5),u(-6,11)
            size=u(.5,2.8)
            box(b+1,d+2,size,size,D,.65)
            box(b,d,size,size,random.choice(["373537","65594c","525454","282522"]))
            line(b,d,b+size,d,A,.54,.3)
        for j in range(1,8):
            box(-1+j*.6,j*1.28,L,7,"030506",.28)
        box(0,0,L,7,"101315")
        for j in range(0,int(L)-6,7):
            box(j,0,6.7,6,"524f49")
            box(j+.8,.8,5.2,3.8,"25262a")
            line(j,0,j+6,0,"dcc7a1",.82,.65)
            line(j+2,1,j+2,5,"847667",.85,.8)
        for j in range(0,int(L),21):
            box(j-2,-2,7,11,"101213")
            box(j-1,-1,5,9,"756d60")
            box(j,.2,3,6,"302e2f")
            line(j-1,-1,j+4,-1,F,.8,.6)
        c.restore()
    for x,y,w,h,rot in [(86,119,91,51,180),(384,86,90,53,0),(86,287,88,52,0),(386,251,93,55,180),(222,77,70,27,44),(282,95,57,26,133),(193,274,51,30,-45),(249,289,69,28,44),(112,202,57,26,219),(94,197,43,18,135),(333,166,62,26,28),(366,168,48,16,-62),(265,242,60,24,198),(186,136,32,20,16),(139,66,37,15,90),(330,300,43,16,-90)]:
        c.save()
        c.translate(x,y)
        c.rotate(rot)
        box(-w/2,-h/2,w,h,"101417",.83)
        for i in range(w//6):
            for j in range(h//6):
                box(-w/2+i*6,-h/2+j*6,5.7,5.7,random.choice(["343737","464746","474340","464444"]),.82)
        box(-w/2,-h/2,w,h,"ad9878",.6,.5)
        box(-w/2+3,-h/2+3,w-6,h-6,A,.47,.25)
        wall(-w/2,-h/2,w,0)
        if h>22:wall(-w/2+6,-h/2,h-3,90)
        if w>80:wall(w/2-2,-h/2,h*.53,90)
        c.restore()
    c.restore()
    for b in [0,5]:
        box(X-b,Y-b,466*S+2*b,350*S+2*b,A,.76 if b==0 else .36,1.4)
    for i in range(61):
        x=X+466*S*i/60
        for y,d in [(Y,1),(Y+350*S,-1)]:line(x,y,x,y+d*(11 if i%5==0 else 5),A,.85,1.8)
    for x in (X,X+466*S):
        for y in (Y,Y+350*S):
            gem(x,y,10,D)
            gem(x,y,8,A,1,1.8)
            gem(x,y,4,A)
    s.makeImageSnapshot().save("work/board.png",sk.kPNG)
if __name__=="__main__":background()
