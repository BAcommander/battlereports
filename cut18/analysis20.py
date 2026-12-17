"""The players' two alternatives, using the same overhead and separate evidence labels."""
import sequence20 as Q
import endgame20 as E
from endgame20 import xy,marker,sweep,plate,arrow
import inserts,band20,details
from render import *
import render as m
from concurrent.futures import ProcessPoolExecutor
def hub(x,y,k,r,alpha):
    marker(x,y,k,r,alpha)
    dot(x,y,r+7,A,alpha,2)
def strip(y,idx,name,detail,h,power):
    box(1300,y-63,579,126,'111719',power)
    box(1300,y-63,579,126,h,.54*power,1.6)
    box(1300,y-63,6,126,h,power)
    marker(1382,y,idx,46,power)
    txt(name,1458,y-12,26,h,'bold',power,-1,395,2)
    txt(detail,1458,y+37,39,F,'serif',power,-1,388)
def scene(c,t):
    # The red side's screen and the green side's alternative are separate propositions.
    screen=1-ease((t-6.83)/1.17)
    alt=ease((t-12.45)/2.34)
    men=ease((t-22.47)/2.08)
    volley=ease((t-25.96)/1.13)
    E.field(c,t,97,['g','b','d','z','m','e'],['g','b','d','z','m','l','r','e','w'],tag='HYPOTHETICAL   /   NOT TO SCALE')
    x,y=xy(890,115);a,b=xy(720,197);u,v=xy(525,360)
    sweep(x,y,43,G,t,.98-.59*alt)
    marker(x,y,15,36,1-.63*alt)
    plate(x-111,y+102,'PLAYED',G,.98-.33*alt)
    if screen:
        sweep(a,b,37,R,t,screen)
        plate(a-130,b-100,'ACTUAL ATV',R,screen)
        line(a-28,b-25,a-88,b-76,R,screen,2)
        f=ease((t-.58)/2.04)
        U,V=xy(802,114)
        arrow((a+18,b-16),(U-21,V+21),A,f,screen)
        hub(U,V,9,26,screen*f*.8)
        plate(U-90,V-72,'POSSIBLE SCREEN',A,screen*f)
        if t>3.86:
            for j in (-1,1):line(x-30,y+30*j,x+30,y-30*j,F,screen*ease((t-3.86)/.42),6)
    if t>=8:
        E.banner('TABLE MIC',12836 if t<12.48 else 12853 if t<21.49 else 12867)
        txt('Andrew’s choice',1588,230,57,F,'serif',1,0,566)
        strip(356,15,'PLAYED','Far corner',G,1-.38*alt)
        strip(512,15,'WHAT IF?','Central threat',A,.14+.86*alt)
        rule(1310,620,560)
        if t<12.48:message=('ISOLATED','Far from support',G)
        elif t<17.87:message=('THE BAIT','Threaten the middle',A)
        elif t<25.85:message=('THE RESPONSE','Draw the Angels in',R)
        else:message=('POTENTIAL SUPPORT','Immortals could fire',G)
        txt(message[0],1588,727,30,message[2],'bold',1,0,517,4)
        txt(message[1],1588,808,50,F,'serif',1,0,541)
        if alt:
            # Alternative landing indicator, not a movement route.
            sweep(u,v,60,A,t,alt)
            hub(u,v,15,44,alt)
            plate(u-191,v+21,'WHAT IF?',A,alt)
            if t<18:
                plate(u+192,v+100,'CENTRE',A,alt*(1-ease((t-17)/.8)))
        if t>=17.84:
            f=ease((t-17.84)/.85)
            for j,(start,finish) in enumerate([((413,230),(477,308)),((665,273),(583,332))]):
                arrow(xy(*start),xy(*finish),R,ease((t-18.03-j*.43)/1.52),.98-.61*volley)
            plate(*xy(311,262),'GUARD',R,f*(1-.6*volley))
            plate(*xy(760,355),'OUTRIDERS I',R,f*(1-.6*volley))
            for j,(U,V,idx) in enumerate([(468,318,2),(581,335,5),(535,294,1)]):
                p=ease((t-23.13-j*.87)/.6)
                hub(*xy(U,V),idx,22,p*.84)
            p=ease((t-25.02)/.4)
            plate(*xy(547,228),'TERMINATORS',R,p)
        if volley:
            plate(*xy(478,681),'IMMORTALS',G,volley)
            for j in range(3):
                start=xy(426+34*j,573)
                end=xy(452+72*j,402)
                arrow(start,end,G,ease((t-26.19-j*.24)/.91),volley)
                f=(t*1.07-.21*j)%1
                if t>=27.6:
                    glow(start[0]*(1-f)+end[0]*f,start[1]*(1-f)+end[1]*f,26,G,.63)
    else:
        E.banner('THE DEBRIEF',2500)
        txt('John’s screen',1588,230,57,F,'serif',1,0,541)
        strip(356,9,'PLAYED','Behind the ruin',R,1)
        strip(512,9,'WHAT IF?','Further forward',A,.15+.85*ease((t-.62)/1.32))
        rule(1310,620,560)
        txt('THE TRADE-OFF',1588,719,29,A,'bold',1,0,537,4)
        txt('Less cover',1588,790,46,F,'serif',ease((t-3.45)/.45))
        txt('Less room to land',1588,857,46,F,'serif',ease((t-5.27)/.45))
def goodbye(c,t):
    if t<6.84:
        E.field(c,t,97,['z','d','m'],['z','d','g','b','m','l','r'],tag='AFTER THE BATTLE   /   YOUR CALL')
        for j,(x,y,label,h) in enumerate([(890,115,'A    CORNER',G),(525,360,'B    CENTRE',A)]):
            u,v=xy(x,y)
            f=ease((t-j*.66)/.59)
            sweep(u,v,54,h,t,f)
            marker(u,v,15,39,f)
            plate(u-(87 if j==0 else 0),v+142,label,h,f)
        glow(1584,477,482,'8b2525',.27)
        txt('BA COMMANDER',1584,155,30,A,'bold',1,0,547,5)
        rule(1322,208,525)
        dial(1584,423,166,A,.55,t*.06,72)
        marker(1584,423,15,129)
        txt('Where would',1584,709,58,F,'serif',1,0,555)
        txt('you land?',1584,789,68,F,'serif')
        txt('JOIN THE DISCUSSION',1584,916,26,A,'bold',ease((t-3.52)/.42),0,559,3)
        box(0,0,W,984,D,1-ease((6.84-t)/.4))
    else:
        # Let the painted army occupy the full screen, then hold the sign-off.
        n=min(320,int((t-6.84)*24+.001))
        im=sk.Image.open(str(details.work/'models'/f'{n:03}.jpg'))
        draw(im,0,-52,W,1086)
        grad(0,0,W,257,D,.85,0,True)
        grad(0,490,W,500,D,0,.96,True)
        corners(35,36,1850,936)
        txt('FROM THE TABLE    /    BLOOD ANGELS',85,110,26,F,'bold',1,-1,850,4)
        line(87,760,87+850*ease((t-6.94)/1.12),760,A,1,2.6)
        txt('BA Commander',82,862,90,F,'serif',1,-1,965)
        for j,s in enumerate(['SUBSCRIBE FOR MORE BATTLE REPORTS','SEE YOU ON THE BATTLEFIELD']):
            f=ease((t-11.18)/.44)
            txt(s,90,933,29,A,'bold',f if j else 1-f,-1,1311,4)
        box(0,0,W,984,D,1-ease((t-6.84)/.39))
def frame(k,t,words):
    surf,c=inserts.start()
    p=Q.by[k]
    sec=p['sec']+t
    if k=='bye':goodbye(c,t)
    else:scene(c,sec-526)
    box(0,0,W,986,D,1-ease(min(abs(sec-526)/.3,abs(sec-558)/.46,abs(sec-573)/.28,(589-sec)/1.23)))
    s=next((s for a,b,s in words if a<=t<b),'')
    band20.band(s)
    box(0,1075,W,5,'060809')
    box(0,1076,W*sec/Q.duration,4,A)
    return surf.makeImageSnapshot()
def shot(k):
    words=Q.captions(k)
    inserts.encode(Q.paths(20)[0]/(k+'.mp4'),(frame(k,i/24,words) for i in range(round(Q.by[k]['length']*24))))
    print(k,flush=True)
if __name__=='__main__':
    with ProcessPoolExecutor(3) as pool:list(pool.map(shot,['s511','debrief','bye']))
