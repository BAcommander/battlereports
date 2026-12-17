"""Reconstruct the players' agreed finish on a single north-up board."""
import sequence20 as Q
import inserts,band20,motion
import render as m
from render import *
import math
from concurrent.futures import ProcessPoolExecutor
from release20 import maps
terrain=board.makeRasterImage()
ox,oy=31,31
z=1215/930
def xy(x,y):return ox+z*x,oy+z*y
def marker(x,y,index,r,alpha=1):
    glow(x,y,r*1.7,D,.94*alpha)
    draw(token(index),x-r,y-r,2*r,2*r,alpha)
def plate(x,y,s,h,alpha=1):
    w=font('bold',28).measureText(s)+46
    box(x-w/2,y-25,w,50,'070e10',.96*alpha)
    box(x-w/2,y-25,w,50,h,.77*alpha,1.7)
    box(x-w/2,y-25,5,50,h,alpha)
    txt(s,x,y+9,28,F,'bold',alpha)
def sweep(x,y,r,h,t,alpha=1):
    glow(x,y,r*1.45,h,.25*alpha)
    dot(x,y,r,h,.8*alpha,2)
    for j in range(4):
        art.c.drawArc(rect(x-r-6,y-r-6,2*r+12,2*r+12),t*25+j*90,48,False,paint(h,alpha,4))
    f=(t/1.38)%1
    dot(x,y,r+7+28*f,h,(1-f)*.55*alpha,3)
def arrow(a,b,h,progress,alpha=1):
    if progress<=0:return
    x,y=a;u,v=b
    d=math.hypot(u-x,v-y)
    dx,dy=(u-x)/d,(v-y)/d
    f=min(1,progress)
    for j in range(0,int(d*f),26):
        line(x+j*dx,y+j*dy,x+(j+14)*dx,y+(j+14)*dy,h,.93*alpha,4.5)
    U,V=x+dx*d*f,y+dy*d*f
    for s in (-1,1):line(U,V,U-22*dx+dy*s*13,V-22*dy-dx*s*13,h,alpha,5)
def field(c,t,T,highlight,keys=None,tag='AGREED MOVES   /   PROJECTED'):
    c.save()
    c.clipRect(rect(31,31,1215,941))
    draw(terrain,31,31,1215,941)
    box(31,31,1215,941,'100d0e',.42)
    for j,(x,y,states) in enumerate(objectives):
        a,b=xy(x,y)
        h=next(col for sec,col in reversed(states) if sec<=T)
        if h=='duel':h=A
        dot(a,b,47,h,.12)
        dot(a,b,47,h,.75,2)
        gem(a,b,9,h,.8,2)
    for k in (keys or groups):
        for x,y,r,opacity,uid in motion.pieces(k,T):
            marker(*xy(x,y),uid[0],z*r*1.1,opacity*(1 if k in highlight else .65))
    for i in range(37):
        x=38+(i*277+t*6)%1200;y=34+(i*144-t*9)%930
        dot(x,y,1+i%2,A,.19+.13*math.sin(i+t*2.7))
    grad(31,31,1215,128,D,.81,0,True)
    grad(31,825,1215,150,D,0,.76,True)
    txt(tag,67,88,25,A,'bold',1,-1,655,3)
    c.restore()
    corners(31,31,1215,941)
def banner(name,time):
    glow(1588,559,560,'386763',.10)
    txt('BA COMMANDER',1297,79,26,A,'bold',1,-1,315,2)
    txt(name,1879,79,26,F,'bold',1,1,277,2)
    rule(1297,115,582)
    txt('SOURCE   '+tc(int(time)),1588,947,23,'b8c8c3','mono',1,0,556,3)
def tally(t):
    for j,(who,h,val) in enumerate([('JOHN',R,79+5*(t>=480.35)+5*(t>=484.9)+6*(t>=503.76)),('ANDREW',G,85)]):
        x=1440+292*j
        txt(who,x,186,30,h,'bold',1,0,260,4)
        beat=(max([0]+[a for a in (480.35,484.9,503.76) if a<=t]) if j==0 else 0)
        pop=max(0,1-(t-beat)/.56)
        glow(x,272,151,h,.15+pop*.56)
        txt(str(val),x,323,131+12*pop,F,'serif')
    line(1586,170,1586,341,A,.45,1.5)
    rule(1307,378,558)
def card(j,idx,name,unit,score,lit,h):
    y=479+165*j
    box(1300,y-70,577,140,'0d1618')
    box(1300,y-70,577,140,h,.86 if lit else .32,1.6)
    box(1300,y-70,6,140,h if lit else A)
    marker(1378,y,idx,49)
    txt(unit,1454,y-15,25,h if lit else A,'bold',1,-1,272,1)
    txt(name,1452,y+38,44,F,'serif',1,-1,257)
    txt(score,1850,y+18,47,h if lit else A,'bold',1,1,120)
def objective_count(t):
    for j,(idx,name,at) in enumerate([(1,'LEFT FLANK',495.22),(2,'CENTRAL RUINS',496.36),(0,'HOME',498.13)]):
        x,y=xy(*objectives[idx][:2]);h=A if j==2 else R
        f=ease((t-at)/.49)
        if f>0:
            sweep(x,y,49,h,t-at,f)
            dot(x,y,40,D,f)
            txt(str(j+1),x,y+17,48,F,'serif',f)
            plate(x,y+99 if j<2 else y-99,name,h,f)
        if j==2 and t>=498.13:
            a,b=xy(765,247)
            sweep(a,b,26,G,t,f)
            line(a-23,b+18,a-105,b+87,A,.9*f,2)
            plate(a-133,b+105,'IF THE DESTROYER FALLS',A,f)
        y=456+103*j
        box(1305,y-40,561,81,h,.11*f)
        dot(1354,y,25,h,.96,2)
        txt(str(j+1),1354,y+11,30,h,'bold')
        txt(name,1402,y+11,30,F,'bold',.34+.66*f,-1,311,1)
        txt('4 VP',1832,y+11,31,h,'bold',f,1)
    txt('HOME IS CONDITIONAL',1587,748,25,A,'bold',ease((t-498.13)/.33),0,541,3)
    if t<501:txt('Projected control',1586,864,48,F,'serif')
    elif t<503.14:txt('3 × 4 = 12 VP',1586,863,60,F,'serif')
    else:
        txt('12 AVAILABLE',1586,807,26,A,'bold',1,0,510,3)
        txt('Capped at +6',1586,883,60,R,'serif')
def count(c,t):
    T=board_time(max(441.95,min(454.96,442+t-475)))
    field(c,t,T,['w','i'] if t<495 else ['s','f','t','o2'])
    banner('ROUND V',12720 if t<488 else 12700 if t<495 else 12760 if t<501 else 12800)
    tally(t)
    if t>=495:
        objective_count(t)
        return
    elapsed=t-469
    # Leave a deployment target at the right edge; reserve arrivals never cross the board.
    label=1-ease((t-492.8)/1.5)
    if t<480.35:
        f=1-ease((t-477.56)/1.8)
        arrow(xy(57,405),xy(57,553),A,ease((elapsed-.52)/1.4),f)
    bike=list(motion.pieces('w',T))
    x,y=xy(sum(r[0] for r in bike)/len(bike),sum(r[1] for r in bike)/len(bike))
    sweep(x,y,69,R,t,label)
    plate(x+235,y-26,'OUTRIDERS II',R,label)
    line(x+79,y,x+120,y-26,R,.9*label,2)
    plate(x+235,y+39,'BEACON   +5' if t>=480.35 else 'BEACON',A,label)
    show=ease((elapsed-1.84)/.45)*label
    x,y=xy(906,260)
    for j in range(3):
        a,b=xy(907,232+28*j)
        dot(a,b,21,R,.83*show,2.5)
        if t<481.7:dot(a,b,7,A,.63*show)
    line(x-31,y,x-84,y-19,R,show,2)
    plate(x-212,y-25,'INCEPTORS' if t>=481.85 else 'DROP ZONE',R,show)
    plate(x-212,y+42,'OUTFLANK   +5' if t>=484.90 else 'OUTFLANK',A,show)
    if t<488:
        for j,(idx,name,unit,at) in enumerate([(5,'Beacon','OUTRIDERS II',480.35),(3,'Outflank','INCEPTORS',484.9)]):
            card(j,idx,name,unit,'+5' if t>=at else '5 VP',t>=at,R)
        txt('TO GUARANTEE VICTORY',1586,795,26,A,'bold',1,0,537,3)
        txt(('11 points' if t<480.35 else '6 more' if t<484.9 else '1 more'),1586,875,62,F,'serif')
    else:
        txt('BURDEN OF TRUST',1586,473,32,G,'bold',1,0,526,3)
        txt('4 VP pending',1586,566,66,F,'serif')
        f=ease((t-490.7)/.52)
        txt('POSSIBLE TIE',1586,663,28,A,'bold',f,0,527,3)
        txt('89  –  89',1586,768,90,F,'serif',f)
        txt('John needs one more',1586,874,46,A,'serif',ease((t-492.72)/.5))
def result(t,v):
    # A short, spoiler-safe count before the last award.
    done=ease((t-507.85)/.46)
    glow(360,428,733,'96252b',.27)
    glow(1580,428,733,'116957',.3)
    if v==20:
        for j in range(2):
            x=551+818*j
            dial(x,416,264,[R,G][j],.33,t*(.06 if not j else -.06),96)
            dial(x,416,246,A,.27,t*(-.03 if not j else .03),48)
        for j in range(85):
            x=(j*317+16*math.sin(j+t))%1830+45
            y=919-(j*79+(t-505)*(36+j%45))%860
            dot(x,y,1+j%3,A,.24+.15*math.sin(t+j))
    corners(45,44,1830,900)
    txt('BA COMMANDER    /    FINAL SCORE',960,115,27,A,'bold',1,0,1390,6)
    txt('Burden of Trust',960,215,65,F,'serif',1-done)
    txt('BLOOD ANGELS VICTORY',960,224,73,F,'serif',done,0,1510,4)
    for j,(h,who,val) in enumerate([(R,'JOHN    /    BLOOD ANGELS',95),(G,'ANDREW    /    NECRONS',89 if t>=506.64 else 85)]):
        x=551+818*j
        txt(str(val),x,496,229,h,'serif')
        txt(who,x,582,30,F,'bold',1,0,617,2)
    txt('+4 TO ANDREW',960,448,32,G,'bold',1-done,0,316,1)
    dot(960,420,93,A,.97*done,2)
    txt('+6',960,437,73,A,'serif',done)
    txt('MARGIN',960,480,22,F,'bold',done,0,130,2)
    rule(170,673,1580)
    for i,(j,a) in enumerate([(10,10),(10,13),(29,34),(58,56),(79,71),(95,89 if t>=506.64 else 85)]):
        x=256+282*i
        txt('START' if i==0 else 'ROUND '+str(i),x,738,25,A,'bold',1,0,260,3)
        txt(str(j),x,808,52,R,'bold')
        txt(str(a),x,876,52,G,'bold')
def lesson(c,t):
    age=t-558
    before=age<3.48
    T=board_time(245.9) if before else board_time(min(454.96,442+1.72*(age-3.48)))
    field(c,t,T,['b','m'] if before else ['w','i'],tag='REPLAY   /   ROUND III' if before else 'REPLAY   /   AGREED MOVES')
    banner('THE DEBRIEF',7220 if before else 12720)
    if before:
        sweep(*xy(471,455),60,R,age)
        line(*xy(392,373),*xy(440,422),R,.8,2)
        plate(*xy(346,351),'OUTRIDERS I',R)
        marker(1588,358,5,137)
        dial(1588,358,162,A,.64,t*.04,64)
        txt('OUTRIDERS I',1588,648,47,R,'bold',1,0,514,3)
        txt('Lost in the centre',1588,752,53,F,'serif',1,0,542)
    else:
        txt('THE WINNING MARGIN',1587,236,31,A,'bold',1,0,552,4)
        card(0,5,'Beacon','OUTRIDERS II','+5',True,R)
        if age>=7.06:card(1,3,'Outflank','INCEPTORS','+5',True,R)
        sweep(*xy(57,517),69,R,t)
        plate(*xy(228,519),'OUTRIDERS II',R)
        if age>=7.06:
            plate(*xy(786,262),'INCEPTORS',R)
            for j in range(3):dot(*xy(907,232+28*j),21,R,.95,3)
        if age>=9.11:txt('10 VP scored',1587,823,56,F,'serif')
        if age>=11.61:txt('WON BY SIX',1587,886,31,A,'bold',1,0,484,4)
    box(0,0,W,984,D,1-ease(abs(age-3.48)/.29))
def frame(k,t,v,words):
    p=Q.by[k];now=p['sec']+t
    surf,c=inserts.start()
    if k=='s534':lesson(c,now)
    elif now<505.42:count(c,now)
    else:result(now,v)
    boundary=min(abs(now-x) for x in (469,505.42,511,558,573))
    box(0,0,W,985,D,1-ease(boundary/.29))
    s=next((s for a,b,s in words if a<=t<b),'')
    if s.startswith('[OUTRIDER]'):
        inserts.badge(660,1031,'VOX   /   OUTRIDER',R)
        txt('Objective locked.',1118,1045,42,F,'sans')
    else:band20.band(s)
    box(0,1075,W,5,'060809')
    box(0,1076,W*now/Q.duration,4,A)
    return surf.makeImageSnapshot()
def shot(job):
    k,v=job
    words=Q.captions(k)
    inserts.encode(Q.paths(v)[0]/(k+'.mp4'),(frame(k,i/24,v,words) for i in range(round(Q.by[k]['length']*24))))
    print(job,flush=True)
if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool:list(pool.map(shot,[(k,19) for k in sorted(maps)]+[('s486',20)]))
