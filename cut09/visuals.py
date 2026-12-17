"""Cut 10 broadcast overlays and camera blocking. Colours follow the original film."""
from cut06.render import *
from timeline import *
import details,accents
from math import atan2
def focus(t,row):
    if 165.86<=t<172:return dict(row,focus=['g'])
    if 331<=t<333.28:return dict(row,focus=['s'])
    if 333.28<=t<335.9:return dict(row,focus=['m'])
    if 389.5<=t<393:return dict(row,focus=['w','s'])
    if 397<=t<399.78:return dict(row,focus=['v','a','u'])
    return row

def camera(T,now,lesson,sec):
    z,k,x,y=details.camera(T,now,lesson,sec)
    # Ease between board positions. Only the play surface moves.
    for a,b,c,d,cx,cy,mag in [
        (141,142.6,153.8,156.3,743,170,1.96),
        (165.5,169.6,170.7,172,274,451,1.46),
        (268.85,271.35,275.1,277,209,559,1.68),
        (330.93,331.95,333.03,335.75,230,152,1.45),
        (387.67,390.68,395.82,397.9,194,245,1.49)]:
        if not a<now<d:continue
        f=ease(min((now-a)/(b-a),(d-now)/(d-c)))
        size=mag*BW/930
        tx=X+min(0,max(BW-size*930,BW/2-cx*size))
        ty=Y+min(0,max(BH-size*720,BH/2-cy*size))
        return tuple(i+(j-i)*f for i,j in zip((z,k,x,y),(mag,size,tx,ty)))
    return z,k,x,y

def arrow(x,y,u,v,h,a,t):
    L=hypot(u-x,v-y)
    if L<45 or a<=0:return
    theta=atan2(v-y,u-x)
    for j in range(3):
        f=(j/3+t*.84)%1
        q,r=x+(u-x)*f,y+(v-y)*f
        pulse=a*sin(f*pi)
        for sign in (-1,1):
            dx,dy=cos(theta+sign*.72)*14,sin(theta+sign*.72)*14
            line(q-dx,r-dy,q,r,D,pulse,7)
            line(q-dx,r-dy,q,r,h,pulse,3)
def combat(ps,xy,now,T,z):
    details.combat(ps,xy,now,T,z)
    for a,b,k,x,y in [(148.7,151.4,'b',764,233),(167.1,171.16,'g',209,491),
            (331.1,334.8,'s',49,72),(393.05,396.64,'w',59,347)]:
        if a<=now<=b and ps[k]:
            p,q=xy(*center(ps[k]))
            u,v=xy(x,y)
            power=ease(min((now-a)/.35,(b-now)/.45))
            arrow(p,q,u,v,'ffd298',power,now-a)
            dot(u,v,27+12*sin((now-a)*4),R,power*.76,2)
    if 151.8<now<154.2:
        for i,(x,y,r) in enumerate(pose('o',136.5).values()):
            age=now-151.85-i*.39
            if not 0<age<.72:continue
            u,v=xy(x,y)
            f=age/.72
            for j in range(14):
                d=23+(65+6*(j%5))*f
                angle=2.4*j+f*.2
                line(u+cos(angle)*(d-15),v+sin(angle)*(d-15),u+cos(angle)*d,v+sin(angle)*d,'ffeaae',(1-f)**2,2)
            glow(u,v,74,'ffbd66',(1-f)**3)

# Use the free edge of the board for the score. Leave the central melee visible.
def toast(t):
    for prev,(start,j,n,reason) in itertools.pairwise(ledger):
        age=t-start
        if start>=455 or not 0<=age<2.22:continue
        redteam=prev[1]!=j
        h=R if redteam else G
        f=ease(min(age/.21,(2.22-age)/.27))
        upper=160<=t<280 or 392<=t<442
        if 322<t<331 or 153<t<159 or 425<t<435:upper=True
        if 153<t<159 or 162<=t<165 or 328<=t<333:upper=False
        y=Y+135 if upper else Y+BH-84
        x=X+BW/2
        y+=(1-f)*(-14 if upper else 14)
        box(x-439,y-55,878,110,D,.96*f)
        for d in [-1,1]:
            line(x-439,y+d*55,x+439,y+d*55,h,f*.86,2)
            gem(x+439*d,y,9,h,f)
        txt(('JOHN' if redteam else 'ANDREW')+'   /   SCORE',x-395,y-13,23,h,'bold',f,-1,525,3)
        txt(reason,x-395,y+30,33,F,'serif',f,-1,598)
        line(x+222,y-32,x+222,y+32,h,f*.68,1.5)
        txt('+'+str(j+n-prev[1]-prev[2])+' VP',x+410,y+17,47,h,'bold',f,1,166)
    for a,b,label,value,color in [
        (142.6,146,'OPHYDIAN DESTROYERS','9" CHARGE',G),
        (197.3,202.9,'NIGHTBRINGER','3 / 16 WOUNDS',G),
        (245.75,248.85,'IMMORTALS','FULL STRENGTH',G),
        (270.2,273.5,'MOVEMENT CAP','6 INCHES',R),
        (282.57,284.93,'NIGHTBRINGER','3 WOUNDS',G),
        (325.1,328.03,'TWIN-LINKED BOLTERS','16 SHOTS',A)]:
        if a<=t<b:accents.strip(label,value,ease(min((t-a)/.23,(b-t)/.29)),color)
def radio(t):
    for k,(a,b) in slots.items():
        if k not in comms or not a<=t<b:continue
        h=G if comms[k][0]=='Immortal' else R
        f=ease(min((t-a)/.12,(b-t)/.15))
        for sign in (-1,1):
            for i in range(9):
                hh=4+18*(.5+.5*sin(t*23+1.39*i))*(1-i*.066)
                box(1581+sign*(149+i*10),512-hh,5,hh*2,h,f)
        dot(1583,512,120,h,.78*f,3)
        break

def dice_camera(key,age,dur):
    tag,words,stream,length,action,result,reveal=live[key]
    second=key=='@ones' and age>=4.71
    n=min(math.ceil(dur*24)-1,int(age*24))
    if key=='@hits':n=min(n,64)
    if key=='@ones':n=min(147,94+int((age-4.71)*24)) if second else min(n,42)
    folder=v8.work/'tray' if key=='@hits' else old.work/key[1:]
    im=sk.Image.open(str(folder/f'{n:03}.png'))
    who={'@hits':'ASSAULT TERMINATORS','@rise':'IMMORTALS','@eight':'SANGUINARY GUARD','@ones':'NIGHTBRINGER'}[key]
    h=G if key in ('@rise','@ones') else R
    box(X,Y,BW,BH,'050a0c',.96)
    glow(631,490,732,h,.13)
    corners(X,Y,BW,BH)
    txt('AT THE TABLE',96,113,27,h,'bold',1,-1,562,5)
    txt(tc(stream),1179,113,28,grey,'mono',1,1,383,2)
    txt(who,94,200,57,F,'serif',1,-1,1063)
    rule(96,241,1081)
    left,top,w=92,311,740
    height=w*270/492
    draw(im,left,top,w,height)
    corners(left,top,w,height)
    cx=1018
    title={'@hits':'9 ATTACKS','@rise':'2D3','@eight':'CHARGE','@ones':'5+ REQUIRED' if second else '4 SAVES'}[key]
    txt(title,cx,366,31,A,'bold',1,0,309,3)
    if second:reveal=6.57
    f=ease((age-reveal)/.16)
    if age<reveal:
        for i in range(3):
            u=.5+.5*sin(7*age-1.3*i)
            gem(cx+55*(i-1),491,10+7*u,h,.36+.59*u)
        txt('ROLLING',cx,622,29,F,'bold',1,0,290,4)
    else:
        number,meaning={'@hits':('6','HITS'),'@rise':('5','RETURN'),'@eight':('8','ROLLED'),'@ones':('0','WOUNDS LEFT') if second else ('4','ONES')}[key]
        glow(cx,506,188,h,.23*f)
        txt(number,cx,564,181,F,'serif',f)
        txt(meaning,cx,644,36,h,'bold',f,0,312,3)
        if key in ('@hits','@ones') and not second:
            keep=[(56,58),(143,57),(81,180),(113,149),(212,248),(232,160)] if key=='@hits' else [(205,25),(248,44),(196,194),(367,232)]
            for x,y in keep:
                u,v=left+x*w/492,top+y*w/492
                dot(u,v,26+12*(1-f),D,.91*f,6)
                dot(u,v,26+12*(1-f),A,f,2.8)
    rule(96,783,1081)
    info={'@hits':'THUNDER HAMMERS','@rise':'REANIMATION','@eight':'HEROIC INTERVENTION','@ones':'FEEL NO PAIN' if second else 'SAVING THROWS'}[key]
    txt(info,99,870,33,A,'bold',1,-1,599,2)
    if key=='@hits':
        for j in range(9):
            p=ease((age-reveal-j*.039)/.16) if j<6 else 0
            gem(767+47*j,858,17,A,.87,2)
            if p:gem(767+47*j,858,13*p,A)
    elif key=='@eight':txt('6" MAX MOVE',1175,870,31,F,'bold',1,1,427,2)
    else:txt('LIVE AUDIO',1175,870,28,F,'bold',1,1,427,3)

def control(t):
    details.control(t)
    for n,(idx,a) in enumerate([(1,455.2),(2,456.65),(0,459.15)]):
        x,y,_=objectives[idx]
        u,v=X+x*BW/930,Y+y*BW/930
        f=ease((t-a)/.5)
        if f:
            for j in range(4):
                z=pi*.5*j+(t-a)*.5
                gem(u+73*cos(z),v+73*sin(z),6,A,f)
