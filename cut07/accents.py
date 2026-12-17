"""New battle effects and score graphics for Cut 07."""
from cut06.render import *
from cut06 import render as source
old_combat,old_camera,old_dice,old_panel,old_toast=combat,camera,dice_camera,panel,toast
# Re-time plasma so the jump infantry enter after the volley.
source.fire[:]=[(176.84,'i','n',6,.29,.22) if e[1]=='i' else e for e in source.fire]
def camera(T,now,lesson,sec):
    z,k,x,y=old_camera(T,now,lesson,sec)
    if 323<now<330.4:
        f=ease(min((now-323)/1.65,(330.4-now)/1.7))
        z=z+(2.04-z)*f
        k=BW*z/930
        x=x+(X-x)*f
        y=y+(Y+min(0,BH/2-211*k)-y)*f
    dt=now-299.58
    if 0<=dt<1:
        x-=abs(17*sin(dt*80))*exp(-4*dt)
        y-=abs(14*cos(dt*64))*exp(-4*dt)
    return z,k,x,y

def fracture(x,y,age):
    # A white core, two expanding pressure fronts and fragments with drag.
    if not 0<=age<3.1:return
    t=age
    f=exp(-t*2)
    glow(x,y,525,'4affa4',min(1,2.5*f))
    box(X,Y,BW,BH,'baffea',.68*exp(-t*11))
    for j in range(3):
        a=t-.14*j
        if a<0:continue
        r=38+565*(1-exp(-a*2.6))
        dot(x,y,r,'86ffd7',exp(-a*2.9),16*exp(-a*3)+1)
        dot(x,y,r+8,'ffffff',exp(-a*3.7),2)
    for j in range(144):
        angle=2.39996*j+.13*sin(j*33)
        dx,dy=cos(angle),sin(angle)
        a=t-.21*(j%13)/13
        if a<0:continue
        u=(j*89%137)/137
        dist=(70+530*u)*(1-exp(-3*a))
        h='a9ffca' if j%4 else 'ffe3a1'
        px=x+dx*dist
        py=y+dy*dist+61*a*a
        power=exp(-a*(1.3+u))
        length=(9+52*u)*exp(-a*2)
        line(px,py,px-length*dx,py-length*dy,h,power,1+3*u)
        if j%4==0:
            glow(px,py,23,h,.72*power)
            gem(px,py,8*power,h,power)
    glow(x,y,301,'76ffe4',min(1,f*3))
    glow(x,y,160,'ffffff',min(1,f*4))
    for sign in (-1,1):
        line(x,y,x+sign*610,y,'cafff2',exp(-5*t),1+9*exp(-9*t))

def combat(ps,xy,now,T,z):
    old_combat(ps,xy,now,T,z)
    if 179<=now<182.6:
        for j,p in enumerate(ps['a']):
            x,y=xy(*p[:2])
            t=now-179.65-.08*j
            if not 0<t<1.5:continue
            f=sin(pi*t/1.5)
            line(x-34*(1-t/1.5),y-140*(1-t/1.5),x,y,'ffbf72',f*.86,3)
            glow(x,y,63,'ff6327',f*.82)
            dot(x,y,22+42*t,'ffc277',f*.8,2)
    if 299.48<=now<302.8:
        fracture(*xy(704.7,133.9),now-299.54)
    if 325.29<=now<327.85 and ps['w']:
        u,v=xy(62,300)
        for i in range(16):
            age=now-325.3-.115*i
            if not 0<=age<.77:continue
            p=ps['w'][(i//2)%4]
            x,y=xy(*p[:2])
            strike(x+(-6 if i%2 else 6),y,u+sin(i*11)*23,v+cos(i*8)*18,age,'ffbe67',i,.22)

def strip(title,value,f,h=G):
    if f<=0:return
    x=X+BW/2
    y=Y+BH-80+12*(1-f)
    box(x-391,y-44,782,88,D,.94*f)
    for sign in [-1,1]:
        line(x-391,y+sign*44,x+391,y+sign*44,h,.85*f,2)
        gem(x+sign*391,y,9,h,f)
    txt(title,x-352,y+11,29,F,'bold',f,-1,435,2)
    txt(value,x+350,y+13,37,h,'serif',f,1,245)

def toast(now):
    old_toast(now)
    for a,b,tag,value,h in [(197.3,202.9,'NIGHTBRINGER','3 / 16 WOUNDS',G),
            (245.75,248.85,'IMMORTALS','FULL STRENGTH',G),
            (280.1,282.55,'A GRIEVOUS BLOW','+5 VP',R),
            (325.1,328.3,'TWIN-LINKED BOLTERS','16 SHOTS',A),

            (502.98,509.8,'BEACON + OUTFLANK','10 VP',A)]:
        if a<=now<b:strip(tag,value,ease(min((now-a)/.23,(b-now)/.29)),h)
def panel(now,row):
    old_panel(now,row)
def dice_camera(key,age,dur):
    if key!='@hits':return old_dice(key,age,dur)
    # Preserve the table image. A separate tally shows the call, never invented faces.
    n=min(int(age*24),65)
    im=sk.Image.open(str(prior.work/'hits'/f'{n:03}.png'))
    box(X,Y,BW,BH,'030508',.88)
    box(82,70,1114,843,'080d10',.97)
    corners(82,70,1114,843)
    txt('NINE THUNDER HAMMERS',138,148,33,A,'bold',1,-1,685,4)
    txt('LIVE   /   01:36:29',1135,148,25,F,'mono',1,1,338,2)
    draw(im,147,192,984,540)
    corners(147,192,984,540)
    if age<3.39:
        txt('ROLLING',635,847,39,A,'bold',1,0,720,6)
    else:
        for j in range(9):
            x=178+j*66
            p=ease((age-3.39-j*.036)/.14) if j<6 else 0
            gem(x,825,25,A,.65)
            gem(x,825,23,'23211f')
            if p>0:
                glow(x,825,40,'ff9d45',p*.4)
                gem(x,825,20*p,'ffd789')
        txt('6 HITS',1114,849,72,F,'serif',1,1,311,2)
