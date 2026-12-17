"""Action overlays and last-table reconstruction."""
from cut06.render import *
import accents
def camera(T,now,lesson,sec):
    z,k,x,y=accents.camera(T,now,lesson,sec)
    if 330.96<=now<337.55 or 392.99<=now<398:
        a,b=(331,337.55) if now<350 else (393,398)
        f=ease(min((now-a)/.65,(b-now)/1.22))
        return tuple(p+(q-p)*f for p,q in zip((z,k,x,y),(1,BW/930,X,Y)))
    return z,k,x,y

def combat(ps,xy,now,T,z):
    accents.combat(ps,xy,now,T,z)
    if 141<=now<146:
        f=ease(min((now-141)/.52,(146-now)/.44))
        x,y=xy(850,66)
        u,v=xy(747,216)
        angle=math.atan2(v-y,u-x)
        for j in range(12):
            a=j/12
            b=(j+.62)/12
            line(x+(u-x)*a,y+(v-y)*a,x+(u-x)*b,y+(v-y)*b,G,.86*f,4)
        for j in range(4):
            a=(j*.25+now*.4)%1
            for sign in [-1,1]:
                p,q=x+(u-x)*a,y+(v-y)*a
                line(p,q,p-19*cos(angle+sign*.77),q-19*sin(angle+sign*.77),'afffde',f,4)
        for px,py,r,alpha,uid in ps['o']:
            a,b=xy(px,py)
            dot(a,b,r*BW*z/930+4,G,f*.78,2.4)
    if 331.15<=now<335.9:
        u,v=xy(*ps['s'][0][:2])
        p=ease(min((now-331.15)/.6,(335.9-now)/.5))
        for k in [-1,1]:
            line(u+26,v+k*9,u+98,v+k*9-7,'ffad53',.66*p,3)
        glow(u+32,v,36,'ff8a38',.64*p)

def toast(now):
    accents.toast(now)
    if 142.6<=now<146:
        accents.strip('OPHYDIAN DESTROYERS','9" CHARGE',ease(min((now-142.6)/.28,(146-now)/.27)))
    if 282.57<=now<284.93:
        accents.strip('NIGHTBRINGER','3 WOUNDS',ease(min((now-282.57)/.23,(284.93-now)/.24)))

def dice_camera(key,age,dur):
    if key!='@hits':return accents.dice_camera(key,age,dur)
    # Each tile is a 36px square of the source. No redrawn pips.
    n=min(int(age*24),64)
    im=sk.Image.open(str(work/'tray'/f'{n:03}.png'))
    box(X,Y,BW,BH,'060b0e',.995)
    corners(X,Y,BW,BH)
    txt('NINE THUNDER HAMMERS',96,119,38,A,'bold',1,-1,729,3)
    txt('LIVE  /  01:36:29',1182,119,27,F,'mono',1,1,358,1)
    rule(94,154,1088)
    if age<2.32:
        draw(im,78,207,1122,616)
        corners(78,207,1122,616)
        txt('TO HIT',638,908,35,A,'bold',1,0,655,6)
        return
    kept=sk.Image.open(str(root/'shots/kept.png'))
    pair=sk.Image.open(str(root/'shots/pair.png'))
    for i,(x,y) in enumerate([(56,58),(143,57),(334,98),(81,180),(113,149),(347,133),(212,248),(232,160),(422,205)]):
        p,q=86+(i%3)*249,192+(i//3)*249
        source=kept if i%3!=2 else (pair if i>2 else im)
        tile=source.makeSubset(sk.IRect.MakeXYWH(x-18,y-18,36,36))
        draw(tile,p,q,234,234)
        f=ease((age-3.39)/.14)
        hit=i%3!=2
        if not hit:box(p,q,234,234,D,.69*f)
        box(p,q,234,234,A if hit or not f else grey,.82,2+3*f)
        if f:
            box(p+1,q+194,232,39,D,.91*f)
            txt('HIT' if hit else 'MISS',p+117,q+223,26,A if hit else F,'bold',f,0,162,3)
    txt('TRAY DETAIL',1006,310,30,A,'bold',1,0,302,3)
    rule(863,358,290)
    if age<3.39:
        txt('9',1006,596,169,F,'serif')
        txt('ATTACKS',1006,713,36,A,'bold',1,0,319,4)
    else:
        glow(1006,528,195,'e39737',.3)
        txt('6',1006,596,202,F,'serif')
        txt('HITS',1006,691,42,A,'bold',1,0,307,5)
        txt('9 ATTACKS',1006,797,29,F,'mono')

def control(t):
    # The end was agreed aloud. Hold the two confirmed positions and project
    # the possible last kill separately, without introducing another VP award.
    u=t-455
    scale=BW/930
    def xy(x,y):return X+x*scale,Y+y*scale
    draw(board,X,Y,BW,BH)
    box(X,Y,BW,BH,D,.42)
    for x,y,states in objectives:
        if x==792 and u>4.16:states=[(0,R)]
        objective(*xy(x,y),36*scale,states,349.9,t)
    for k in groups:
        for x,y,r,a,uid in pieces(k,349.9):
            if k=='o2':a*=1-ease((u-3.87)/.4)
            d=r*scale*1.06
            draw(token(uid[0]),*tuple(p-d for p in xy(x,y)),2*d,2*d,a)
    if 3.46<u<4.64:
        for j in range(3):
            strike(*xy(909,232+j*7),*xy(765,247),u-3.46-j*.12,'94dfff',j,.25)
    box(X,Y,BW,BH,D,.24)
    box(52,50,492,50,D,.93)
    txt('AGREED MOVES   /   PROJECTED',72,84,24,A,'bold',1,-1,451,2)
    txt('BA COMMANDER',1584,107,26,A,'bold',1,0,515,6)
    rule(1300,144,568)
    txt("John’s objectives",1584,238,52,F,'serif',1,0,542)
    txt('BLOOD ANGELS',1584,301,25,R,'bold',1,0,522,5)
    for j,(idx,label,start) in enumerate([(1,'Left flank',.2),(2,'Central ruins',1.65),(0,'Home objective',4.15)]):
        f=ease((u-start)/.38)
        x,y=xy(*objectives[idx][:2])
        v=419+j*136
        glow(x,y,134,R,.68*f)
        dot(x,y,59+30*(1-f),R,f,6)
        dot(x,y,49,A,f,2)
        dot(x,y,40,D,f)
        txt(str(j+1),x,y+17,49,F,'bold',f)
        gem(1365,v,42,R,.34+.66*f)
        gem(1365,v,37,D)
        txt(str(j+1),1365,v+13,37,F,'bold',.5+.5*f)
        txt(label,1436,v+13,37,F,'bold',.5+.5*f,-1,431)
        if j==2:txt('If the last Destroyer falls',1436,v+61,26,A,'sans',1,-1,411)
    rule(1300,810,568)
    txt('3 HELD   /   +6 VP AT CAP',1584,897,33,A,'bold',ease((u-4.47)/.33),0,550,2)
    corners(X,Y,BW,BH)

def closing(t):
    n=min(320,int((t-520)*24+.001))
    im=sk.Image.open(str(work/'models'/f'{n:03}.jpg'))
    draw(im,0,-52,W,1086)
    grad(0,0,W,241,D,.75,0,True)
    grad(0,560,W,436,D,0,.95,True)
    txt('FROM THE TABLE    /    BLOOD ANGELS',88,100,27,F,'bold',1,-1,865,4)
    rule(87,777,650)
    txt('BA Commander',85,884,85,F,'serif',1,-1,950)
    txt('THANKS FOR WATCHING',89,943,27,A,'bold',ease((t-523.21)/.5),-1,840,5)
    corners(35,36,1850,936)
    box(0,0,W,H,D,1-ease((t-520)/.45))
