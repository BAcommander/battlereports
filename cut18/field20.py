"""Restore native vectors on the gameplay pass, with stable unit tags and live control arcs."""
import sequence20 as Q
from release20 import hud
import broadcast as B,render as m,motion,inserts,ribbons,band20
from render import *
import math
from concurrent.futures import ProcessPoolExecutor
# Each unit retains its marker identity when the camera or visible leader changes.
ids={'v':'I','a':'II','b':'I','w':'II','l':'I','m':'II','r':'III','o':'I','o2':'II'}
def label20(k,x,y,occ,focus,T):
    before=len(occ)
    B.label(k,x,y,occ,focus,T)
    if len(occ)==before or k not in ids or (k=='m' and T>=269):return
    u,v,r,_=occ[-1]
    h=R if red(k) else G
    # Replace the suffix with an inset squad number inside the same measured bounds.
    title=groups[k].rsplit(' ',1)[0].upper()
    w=2*r-12
    box(u-w/2,v-24,w,48,'080e10',1)
    box(u-w/2,v-24,w,48,h,.87,1.6)
    box(u-w/2,v-24,54,48,h)
    txt(ids[k],u-w/2+27,v+11,30,D,'serif',1,0,46)
    txt(title,u+27,v+10,28,F,'bold',1,0,w-73)
def objective20(x,y,r,states,T,now):
    B.objective(x,y,r,states,T,now)
    start,color=next(q for q in reversed(states) if q[0]<=T)
    if color==A:return
    colors=[R,G] if color=='duel' else [color]
    for j in range(4):
        h=colors[j%len(colors)]
        angle=90*j+9+(now*13 if color=='duel' else 0)
        art.c.drawArc(rect(x-r-4,y-r-4,2*r+8,2*r+8),angle,72,False,paint(h,.92,4))
    if start and T-start<1.55:
        f=ease((T-start)/1.55)
        for j in range(4):
            angle=math.pi*j/2
            u,v=math.cos(angle),math.sin(angle)
            dist=r+16+24*(1-f)
            line(x+dist*u,y+dist*v,x+(dist+17)*u,y+(dist+17)*v,colors[j%len(colors)],1-f,5)
def lens20(T,now,lesson,sec):
    basecam=B.camera(T,now,lesson,sec)
    if lesson:return basecam
    # Hold the two attackers together. Re-establish north before crossing the board.
    for a,b,d,e,cx,cy,mag in [(198.4,200.2,204.4,208.85,711,147,1.95),
                               (209.25,211.05,215.2,219.75,230,546,1.56),
                               (221.15,224.6,228,232.8,495,506,1.35),
                               (325.12,326.05,328.85,330.95,173,166,1.67)]:
        if not a<now<e:continue
        f=ease(min((now-a)/(b-a),(e-now)/(e-d)))
        size=mag*BW/930
        tx=X+min(0,max(BW-size*930,BW/2-cx*size))
        ty=Y+min(0,max(BH-size*720,BH/2-cy*size))
        return tuple(i+(j-i)*f for i,j in zip(basecam,(mag,size,tx,ty)))
    return basecam
m.core.camera=lens20
m.core.objective=objective20
m.core.label=label20
def strip(t,now):
    stats=ribbons.readout(t)
    if 139.08<t<142.92 or 211.68<t<214.93:
        key,index,title=('t',1,'ASSAULT TERMINATORS') if t<143 else ('a',0,'VANGUARD VETERANS II')
        n=sum(a>=.5 and uid[0]==index for _,_,_,a,uid in motion.pieces(key,board_time(now)))
        stats=title,f'{n} of 5 remain',n,5,R
    if 244.21<t<247.84:stats='IMMORTALS II','5 models return',5,5,G
    if 248.03<t<254.95:stats='IMMORTALS II   /   CENTRE','+8 wounds' if t<252 else 'Full strength',0,0,G
    if 374.9<t<377.8:stats='15 DAMAGE','11 Guard  ·  4 Captain',11,15,A
    if not stats:return
    title,val,n,total,h=stats
    box(1288,724,610,202,D)
    box(1308,733,570,184,h,.36,1.6)
    box(1308,733,6,184,h)
    txt(title,1593,785,29,h,'bold',1,0,518,2)
    txt(val,1593,853 if total else 873,54,F,'serif',1,0,522)
    if total:
        step=min(67,430/total)
        for j in range(total):
            u=1593-step*total/2+j*step
            tone=h if j<n else R
            box(u+3,876,step-7,15,tone,1 if j<n or total==15 else .2)
            if j>=n and total!=15:line(u+step*.4,895,u+step*.6,871,R,.9,3)
def frame(k,t,subs):
    p=Q.by[k]
    source=p['start']+t
    now=source-(6 if source<424 else 18)
    row=next(r for r in reversed(m.rows) if r['sec']<=now)
    im=m.frame(now,row)
    surf,c=inserts.start()
    c.drawImage(im,0,0)
    strip(source,now)
    if k in Q.new and t>=Q.starts.get(k,0):
        band20.band(next((s for a,b,s in subs if a<=t<b),''))
    box(0,1075,W,5,'060809')
    box(0,1076,W*(p['sec']+t)/Q.duration,4,A)
    return surf.makeImageSnapshot()
def drawshot(k):
    w=Q.paths(19)[0];subs=Q.captions(k)
    inserts.encode(w/f'{k}.mp4',(frame(k,i/24,subs) for i in range(round(Q.by[k]['length']*24))))
    print(k,flush=True)
if __name__=='__main__':
    selected=sys.argv[1:] or sorted(hud)
    with ProcessPoolExecutor(8) as pool:list(pool.map(drawshot,selected))
