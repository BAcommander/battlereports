"""Native 24 fps repairs for Cut 24. Combat and sound use the delivered movie clock."""
from edit24 import *
import sync24 as cue
from math import sin,cos,pi,hypot,atan2
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(repo/'cut21'))
import paint21 as a,plan21 as p, motion,visuals,analysis20,battlefield as bf
from paint21 import box,txt,dot,glow,gem,rule,line,paint,rect,ease,art,G,R,A,F,D,draw,grad
c=a.m.core
final=a.final
clock=0.
shots=['s139','s152','s206','s215','s313','s325','s337','s348','s369','s380','s399',
       's436','s448','edges','s460','s473','s480','s486','s534','bye']
# Preserve unit identities through the charge, the counting sequence and the replay.
original=motion.pieces
def pieces(k,T):
    if k=='v' and 250.29<T<251:
        second=c.film_time(T)+14
        T=250.29+.71*ease((second-331.22)/1.06)
    if k=='g' and 281<=T<285:
        second=c.film_time(T)+25
        for x,y,r,op,uid in original(k,281):
            at=cue.captain if uid[0]==20 else 392.56+.557*uid[1]
            alpha=1-ease((second-at)/.57)
            if alpha>.005:yield x,y,r,alpha,uid
        return
    for x,y,r,op,uid in original(k,T):
        if k=='r' and T>318.8:
            # The player identifies a Tomb Crawler when measuring Centre Ground.
            # Spread the front rank behind it. No model teleports back in the count.
            if uid==(22,1):
                f=ease((T-318.8)/6.72)
                x,y=652-187*f-26*sin(pi*f),493-133*f+7*sin(pi*f)
            if uid in ((10,0),(10,1)):
                u,v=((502,351) if uid==(10,0) else (529,374))
                f=ease((T-319.0)/6.14)
                x,y=x+(u-x)*f,y+(v-y)*f
        yield x,y,r,op,uid
motion.pieces=c.pieces=a.base.pieces=pieces
a.base.earlier.cache_clear()
# Replace the earlier effect triggers instead of layering a second attack.
c.fire=[b for b in c.fire if b[0] not in (312,321.32,367.47,375.03)]
blocked={131,136,142,183.5,191.4,264,265,304}
c.effects=[e for e in c.effects if e[0] not in blocked]
motion.melee=[e for e in motion.melee if e[0] not in blocked]
c.hits=[q for q in c.hits if q[0] not in (144.8,185,193,259.14,268,285,306)]
for i,(x,y,*data) in enumerate(c.calls):
    if x==312:c.calls[i]=(314.78,317.79,*data)
oldcombat=c.combat
camera=c.camera
def lens(T,now,lesson,sec):
    if not lesson and 204.2<now<209:
        # Keep the two returning blows in frame before crossing to the other flank.
        now=204.2+(now-204.2)*.34 if now<=208.38 else 205.6212+(now-208.38)*3.3788/.62
    if not lesson and 307<=now<319:
        # Hold both ends of the volley until the casualty has actually fallen.
        now=307+(now-307)*.59 if now<317.8 else 313.372+(now-317.8)*5.628/1.2
    return camera(T,now,lesson,sec)
c.camera=lens
def impact(x,y,t,h,scale=1.,seed=0):
    if not 0<=t<.65:return
    f=t/.65
    strength=(1-f)**2
    glow(x,y,(85+90*f)*scale,h,strength)
    glow(x,y,62*scale,F,max(0,1-t/.16))
    dot(x,y,(18+82*f**.55)*scale,h,strength*.81,4.4*(1-f))
    for j in range(21):
        phi=j*2.399+seed*.9
        radius=(39+j*19%103)*scale
        def point(k):return (x+radius*cos(phi)*k,y+radius*sin(phi)*k+70*k*k)
        line(*point(max(0,f**.73-.13)),*point(f**.73),F if j%3==0 else h,strength,1.7+j%3)
def slash(x,y,t,i,gain):
    if not -.19<t<.52:return
    tilt=(-.77 if i%2 else .71)
    h='ffcc82' if i%2 else 'ffdfb0'
    for j in range(6):
        f=(t+.19-j*.018)/.31
        if not 0<f<1:continue
        def point(u):
            return x+gain*116*(u-.5),y+gain*tilt*(u-.5)*144+gain*28*sin(pi*u)
        line(*point(max(0,f-.41)),*point(f),h,.88-j*.125,6-j*.59)
    impact(x,y,t,h,gain,i)
def combat(ps,xy,now,T,z):
    oldcombat(ps,xy,now,T,z)
    for i,(at,src,dst,kind) in enumerate(cue.melee):
        age=clock-at
        if not -.2<=age<.65:continue
        group=list(original(dst,c.board_time(now-age-.21)))
        if not group:continue
        target=group[i%len(group)]
        if dst=='o':target=group[(i-5)%3]
        if dst=='m':
            troop=[q for q in group if q[4][0]==10]
            if troop:target=troop[i%len(troop)]
        x,y=xy(*target[:2])
        slash(x,y,age,i,1.13 if kind in ('hammer','maul') else .84)
    for at,src,dst,n,gap,flight,kind in cue.shots:
        if not at<=clock<at+(n-1)*gap+flight+.67 or not ps[src]:continue
        h='95ffbe' if src in ('r','m') else 'ffbc68' if src=='w' else 'ffdfa0'
        for j in range(n):
            age=clock-at-j*gap
            if not 0<=age<flight+.65:continue
            start=ps[src]
            if kind=='crawler':start=[q for q in start if q[4][0]==22]
            if not start:continue
            shooter=start[(3*j+1)%len(start)]
            x,y=xy(*shooter[:2])
            if dst=='g':
                uid=(2,j) if kind=='gauss' else (20,0)
                target=next(q for q in original('g',281) if q[-1]==uid)
            elif dst=='v':
                uid=(0,[1,0,3,4][j])
                target=next(q for q in original('v',250.32) if q[-1]==uid)
            else:target=next(original('y',256))
            u,v=xy(*target[:2])
            if age<flight:
                f=age/flight
                def trace(k):return x+(u-x)*k,y+(v-y)*k-(50*sin(pi*k) if kind=='missile' else 0)
                glow(x,y,88,h,(1-f)*.94)
                line(*trace(max(0,f-.67)),*trace(f),h,.35,10)
                line(*trace(max(0,f-.47)),*trace(f),h,1,4.5)
                line(*trace(max(0,f-.18)),*trace(f),F,1,2.5)
                glow(*trace(f),25,h,.9)
            else:
                power={'gauss':.75,'cannon':1.25,'bolter':.4,'missile':.52}.get(kind,.8)
                impact(u,v,age-flight,h,power,j)
    for at,unit,t0 in [(cue.dread,'d',133),(cue.szeras,'u',305),(cue.fall,'y',258),(cue.captain,'g',284.27)]:
        if not at<=clock<at+1.15:continue
        x,y=xy(*next(original(unit,t0))[:2])
        green=unit in ('u','y')
        t=clock-at
        impact(x,y,t,'7affa2' if green else 'ff853e',1.8)
        if green:
            for j in range(26):
                f=t/(.64+.02*j)
                if f>=1:continue
                u=x+sin(j*2.4)*87*sin(pi*f)
                v=y+cos(j*2.4)*58*sin(pi*f)-f*f*163
                line(u,v,u+sin(j)*7,v-9-f*15,G,(1-f)**.77,3)
            line(x-202*t,y,x+202*t,y,F,(1-t/1.15)**3,3)
    if 331.36<=clock<332.4:
        x,y=xy(*next(v for v in original('v',250.32) if v[-1]==(0,4))[:2])
        impact(x,y,clock-cue.veteran,'ff7846',.96)
    if 366.38<=clock<368.47:
        # A few die-away fragments persist across the cut to the lone Plasmancer.
        for j,v in enumerate(original('m',268)):
            if v[4][0]==18:continue
            t=(clock-366.38-j*.025)/1.66
            if not 0<=t<1:continue
            x,y=xy(*v[:2])
            for i in range(5):
                px,py=x+sin(j+2.4*i)*48*t,y-69*t*t+cos(j+2.4*i)*48*t
                dot(px,py,2.9-1.7*t,G,(1-t)**1.6)
    if 464.7<clock<473.85:
        f=ease(min((clock-464.7)/.5,(473.85-clock)/.65))
        x,y=xy(465,360)
        u,v=xy(*next(piece for piece in ps['r'] if piece[4]==(22,1))[:2])
        final.sweep(x,y,42,A,clock-464.7,f)
        for j in range(4):
            dx,dy=cos(j*pi/2),sin(j*pi/2)
            line(x+dx*37,y+dy*37,x+dx*64,y+dy*64,F,f,2.3)
        dot(u,v,25,G,f,3)
        if clock<cue.ground:line(u,v,x,y,G,f*.77,2.5)
        line(x-42,y,x-106,y,A,f,2)
        final.plate(x-198,y,'BOARD CENTRE',A,f)
        if clock>467.12:
            a0=f*ease((clock-467.12)/.3)
            line(x-33,y+26,x-88,y+74,G,a0,2)
            final.plate(x-185,y+85,'TOMB CRAWLER',G,a0)
c.combat=combat
orig_obj=c.objective
def obj(x,y,r,states,T,now):
    if 463.4<clock<474 and states==a.objectives[3][2]:
        dot(x,y,r,G,.25,1.4)
    else:orig_obj(x,y,r,states,T,now)
c.objective=obj
def radio(t):
    for r in calls:
        if not r['in23']<=clock<r['out23']:continue
        h=G if '[IMMORTAL]' in r['text'] else R
        f=ease(min((clock-r['in23'])/.12,(r['out23']-clock)/.15))
        for sign in (-1,1):
            for i in range(9):
                hh=4+18*(.5+.5*sin(t*23+1.39*i))*(1-i*.066)
                box(1581+sign*(149+i*10),512-hh,5,hh*2,h,f)
        dot(1583,512,120,h,.78*f,3)
visuals.radio=radio
# Centre the actual ink bounds. The serif digits have different heights.
oldtxt=a.txt
def captions(s,x,y,size,h=F,f='sans',alpha=1,*args,**kwargs):
    if s in ('1','2','3') and ((size==30 and x==1354) or (size==48 and f=='serif')):
        cy=y-(11 if size==30 else 17)
        font=a.font('bold',size)
        b=font.getBounds(font.textToGlyphs(s))[0]
        art.c.drawString(s,x-(b.left()+b.right())*.5,cy-(b.top()+b.bottom())*.5,font,paint(h,alpha))
    else:oldtxt(s,x,y,size,h,f,alpha,*args,**kwargs)
a.txt=captions
def damage(t):
    f=ease(min((t-333.78)/.35,(342.75-t)/.22))
    if not f:return
    n=9 if t<cue.wound else 3 if t<cue.fall else 0
    # Use the right-hand side of the map, clear of the shooter and the target.
    x=614;y=663
    box(x,y,582,150,'070d10',.97*f)
    box(x,y,582,150,G,.7*f,2)
    txt('NEKROSOR',x+26,y+53,28,G,'bold',f,-1,238,2)
    label={9:'9 WOUNDS',3:'−6   /   3 LEFT',0:'DESTROYED'}[n]
    txt(label,x+554,y+54,32,F if n else R,'bold',f,1,281)
    for i in range(9):
        u=x+26+59*i
        box(u,y+80,52,38,G if i<n else R,f if i<n else .28*f)
        if i>=n:line(u+13,y+111,u+39,y+87,R,f*.96,3)
    if t>=cue.wound:glow(x+307,y+92,150,F,f*max(0,1-(t-cue.wound)/.32)*.48)
def endcard(t):
    surf,canvas=a.inserts.start()
    if t<6.84:
        analysis20.goodbye(canvas,t)
        box(1280,617,621,222,D)
        txt('Where would you',1584,680,52,F,'serif',1,0,555)
        txt('have deployed',1584,749,53,F,'serif',1,0,555)
        txt('the Nightbringer?',1584,818,54,A,'serif',1,0,563)
        box(0,0,1920,986,D,1-ease(min(t/.28,(6.84-t)/.39)))
    else:
        age=t-6.84
        box(0,0,1920,986,'080707')
        glow(320,472,788,'a6251f',.25)
        a.dial(394,450,544,A,.12,t*.039,96)
        w=1106+age*4
        draw(a.photos['bike'],1346-w*.5,504-w*.375,w,w*.75)
        grad(756,0,209,986,'080707',1,0)
        grad(660,0,1260,298,'080707',1,0,True)
        grad(660,709,1260,211,'080707',0,1,True)
        box(660,920,1260,66,'080707')
        for j in range(75):
            u=(j*359+age*(4+j%8))%1920
            v=(j*151-age*(11+j%23))%1012
            f=(.52+.39*sin(j*2.26+age*1.6))*(.33 if u>930 else 1)
            glow(u,v,9,'ff7141',f*.45)
            dot(u,v,1.4+(j%3)*.5,'ffc086',f)
        a.corners(35,36,1850,936)
        txt('BLOOD ANGELS     /     OUTRIDERS',100,258,28,A,'bold',1,-1,688,4)
        line(103,306,103+582*ease(age/1.13),306,A,.9,2)
        txt('BA Commander',94,481,96,F,'serif',1,-1,704)
        phase=ease((age-3.28)/.64)
        for j,label in enumerate(('SUBSCRIBE FOR MORE BATTLE REPORTS','SEE YOU ON THE BATTLEFIELD')):
            txt(label,104,578,31,A,'bold',max(0,2*phase-1 if j else 1-2*phase),-1,760,3)
        txt('ORIGINAL SCORE',104,827,24,A,'bold',1,-1,542,4)
        txt('The Sixth Point',101,893,49,F,'serif',1,-1,610)
        box(0,0,1920,986,D,1-ease(min(age/.39,(16-t)/1.28)))
    return surf.makeImageSnapshot()
def frame(k,t):
    global clock
    clock=p.by[k]['sec']+t
    if k=='bye':im=endcard(t)
    elif k in final.maps:im=final.frame(k,t,20,[])
    else:im=a.fieldpass.frame(k,t,[])
    surf,canvas=a.inserts.start()
    canvas.drawImage(im,0,0)
    if k=='s325':damage(clock)
    if k=='s313' and 326<=clock<328.78:
        box(1286,719,612,202,D)
        txt('In the open',1592,793,48,F,'serif')
        txt('VANGUARD VETERANS',1592,865,30,R,'bold',1,0,548,2)
    box(0,1075,1920,5,'060809')
    box(0,1076,1920*clock/599,4,A)
    return surf.makeImageSnapshot()
def render(k):
    n=round(p.by[k]['length']*24)
    a.inserts.encode(work/(k+'.mp4'),(frame(k,i/24) for i in range(n)))
    print(k,n,flush=True)
if __name__=='__main__':
    if '--stills' in sys.argv:
        for v in map(float,sys.argv[2:]):
            r=next(r for r in p.parts if r['sec']<=v<r['end'])
            frame(r['key'],v-r['sec']).save(str(work/f'{v:.2f}.jpg'),a.sk.kJPEG,92)
    else:
        with ProcessPoolExecutor(7) as pool:list(pool.map(render,sys.argv[1:] or shots))
