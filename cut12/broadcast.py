"""Final pass. Bigger phone labels, screen-direction fixes and conditional endgame guidance."""
import edit as E
import battlefield as battle
import inserts,inspect
from render import *
import render as renderer
import visuals
def label(k,x,y,occ,focus,t):
    s=groups[k].upper()
    if k=='m' and 269<=t<350:s='PLASMANCER'
    if k=='t' and t>=241:s='CHAPLAIN'
    h=R if red(k) else G
    w=font('bold',28).measureText(s)+32
    dx,dy=legacy.offsets[k]
    if k=='t' and 165<t<246:dx,dy=113,-155
    if k=='a' and 168<t<246:dx,dy=-239,-82
    options=[(dx,dy),(dx,-dy),(-dx,dy),(-dx,-dy),(dx,dy*1.7),(-dx,-dy*1.7),(0,200)]
    options.extend((i,j) for i in (-230,230,0,-310,310) for j in (-86,86,-203,203,-265,265))
    for a,b in options:
        u=max(X+18+w/2,min(X+BW-w/2-18,x+a))
        v=max(Y+91,min(Y+BH-45,y+b))
        if all(abs(u-p)>w/2+rw or abs(v-q)>rh+26 for p,q,rw,rh in occ):break
    else:return
    occ.append((u,v,w/2+6,30))
    line(x,y,u,v,'000000',.92,4.6)
    line(x,y,u,v,h,1,2.2)
    dot(x,y,4,h)
    box(u-w/2,v-24,w,48,'090e10',.97)
    box(u-w/2,v-24,w,48,h,.85,1.5)
    box(u-w/2,v-24,5,48,h)
    txt(s,u+2,v+10,28,F,'bold')
def camera(T,now,lesson,sec):
    if 365<now<374:
        init=battle.old_camera(T,now,lesson,sec)
        f=ease(min((now-365)/2,(374-now)/3))
        size=1.52*BW/930
        return tuple(i+(j-i)*f for i,j in zip(init,(1.52,size,X+BW/2-505*size,Y+BH-720*size)))
    return battle.camera(T,now,lesson,sec)
def panel(t,row):
    direction.panel(t,row)
    if not 60<=t<455:return
    # Active turn is independent of the speaker, attacker and players reacting.
    a,who=next((s,n) for s,n in reversed([(60,'Deployment'),(73,'Andrew'),(85,'John'),(98,'Andrew'),(159,'John'),
        (221,'Andrew'),(307,'John'),(350,'Andrew'),(393,'John'),(406,'Andrew'),(437,'John')]) if s<=t)
    h=G if who=='Andrew' else R if who=='John' else A
    box(1284,29,609,55,D)
    txt('BA COMMANDER',1300,68,27,A,'bold',1,-1,244,2)
    txt((who.upper()+"’S TURN") if a!=60 else 'DEPLOYMENT',1869,68,30,h,'bold',1,1,335,1)
    box(1300,88,568,2,A,.7)
    box(1300,86,568*ease((t-a)/.74),5,h,.91)
    # Preserve CP costs above all summary strips.
    if any(a<=t<b for a,b,*_ in calls):return
    key=None
    for a,b,title,detail,stat,color in [
        (85,94,'Right flank','OUTRIDERS','Advance',R),
        (94,98,'The opening','BEYOND THE WALL','Landing gap',A),
        (133,146,'Two charges','DISTANCE NEEDED','9 inches each',G),
        (185,192.326,'Thunder hammers','TARGET','Nightbringer',R),
        (239.18,241,'Reanimation','IMMORTALS','5 return',G),
        (264,269,'Intervention','MOVEMENT CAP','6 inches',R),
        (282.57,285,'The last chance','NIGHTBRINGER','3 wounds left',G),
        (291,296.54,'Saving throws','NIGHTBRINGER','4 saves',G),
        (296.54,299.48,'Feel No Pain','DAMAGE PREVENTION','5+ needed',G),
        (393,394,'Two objectives','BLOOD ANGELS','13 behind',R),
        (394,399.3,'The chase','BLOOD ANGELS','5 behind',R),
        (399.3,403.45,'Level scores','BLOOD ANGELS','71 each',A),
        (403.45,406,'Behind the lines','BLOOD ANGELS','8 ahead',R),
        (430.6,442,'Burden of Trust','NECRONS','4 pending',G),
        (442,447.35,'Opposite edges','JOHN NEEDS','11 points',A),
        (447.35,451.9,'Beacon secured','JOHN NEEDS','6 more',R),
        (451.9,455,'Outflank secured','JOHN NEEDS','1 more',R)]:
        if a<=t<b:
            key=(title,detail,stat,color)
            break
    if key:
        title,detail,stat,h=key
        box(1281,718,609,216,D)
        txt(title,1584,779,46,F,'serif',1,0,558)
        txt(detail,1584,831,28,A,'bold',1,0,548,3)
        txt(stat,1584,906,57,h,'serif',1,0,550)
def captions(s,x,y,size,*args,**kwargs):
    if size==37 and y==1045:size=43
    if size==34 and y in (1024,1063):size=38
    txt(s,x,y,size,*args,**kwargs)
# Reuse the confirmed pickup coordinates, with a larger tray and heavier rings.
def enlarge():
    scope=vars(visuals).copy()
    text=inspect.getsource(visuals.dice_camera)
    for old,new in [("'050a0c',.96","'050a0c',1"),('92,311,740','66,277,824'),('cx=1018','cx=1054'),('26+12','29+12'),('f,2.8','f,4.1'),('0,309,3','0,242,1'),('0,312,3','0,251,2')]:
        assert old in text
        text=text.replace(old,new)
    exec(compile(text,'large-tray','exec'),scope)
    return scope['dice_camera']
core.label=label
core.camera=camera
core.panel=panel
renderer.txt=captions
renderer.dice_camera=core.dice_camera=enlarge()
def run(part):
    name,start,length,s,i=part
    target=E.paths(14)[0]/(name+'.mp4')
    inserts.encode(target,(battle.picture(s+n/24,i) for n in range(length*24)))
    print(name,flush=True)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    parts=[p for p in E.parts if 6<=p[4]<=36 and p[3]<455]
    if 'proof' in sys.argv:
        print(slots)
        for t in (142,189,191.7,235.5,269,295,299,367,398,402,444,454):
            i=next(p[-1] for p in parts if p[3]<=t<p[3]+p[2])
            battle.picture(t,i).resize(800,450).save(str(E.paths(14)[0]/f'p{t}.jpg'),sk.kJPEG,94)
    else:
        if len(sys.argv)>1:parts=[p for p in parts if p[0] in sys.argv[1:]]
        with ProcessPoolExecutor(9) as pool:list(pool.map(run,parts))
