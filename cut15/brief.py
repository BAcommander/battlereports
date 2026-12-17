"""Native title, army portraits, score ledger and outro."""
import reel as S
import inserts,details
from render import *
import render as m
def ledger(t):
    inserts.cardbg(t,'ROUND THREE    /    JOHN’S TURN','First kill on his own turn')
    for j,(time,name,val) in enumerate([(0,'Purge the Foe',3),(7.18,'Assassination',5),(9.18,'Plunder',5)]):
        y=432+j*158
        alpha=.26+.74*ease((t-time+.1)/.38)
        box(173,y-82,934,124,'120f10',.85)
        box(173,y-82,7,124,R,alpha)
        txt(name,226,y,54,F,'serif',alpha,-1,645)
        txt(f'+{val} VP',1055,y,52,A,'bold',alpha,1)
    line(1177,347,1177,843,A,.5,2)
    for j,(name,val,h) in enumerate([('JOHN',45+5*(t>=7.18)+5*(t>=9.18),R),('ANDREW',56,G)]):
        txt(name,1490,391+j*239,32,h,'bold',1,0,500,6)
        txt(str(val),1490,543+j*239,148,F,'serif')
    txt('ONE POINT APART',1490,878,29,A,'bold',ease((t-10.98)/.5),0,510,4)
def frame(k,t,v,words):
    surf,c=inserts.start()
    p=S.by[k]
    if k in ('title','mission'):m.opening((10 if k=='mission' else 0)+t*10/7)
    elif k in ('angels','necrons'):
        cut=8.06 if k=='angels' else 7.6
        j=(2 if k=='angels' else 4)+int(t>=cut)
        m.hero(10*j+10*(t/cut if t<cut else (t-cut)/(13-cut)),m.rows[j])
    elif k=='bye':
        if t<6.84:
            m.subscribe(510+t)
            box(96,99,1728,260,'090909',.99)
            txt('AFTER THE BATTLE',960,181,34,A,'bold',1,0,1600,7)
            txt('Where would you drop the Nightbringer?',960,306,77,F,'serif',1,0,1650)
        else:details.closing(520+t-6.84)
    elif k=='purge':ledger(t)
    else:
        from tactics17 import pause
        pause(k,t,v,c)
    box(0,0,W,H,'020406',1-ease(min(t/.18,(p['length']-t)/(1.12 if k=='bye' else .24))))
    s=next((s for a,b,s in words if a<=t<b),'')
    inserts.caption('' if s.startswith('[TABLE]') else s)
    if s.startswith('[TABLE]'):
        inserts.badge(161,1031,'TABLE MIC')
        txt(s[8:],1074,1045,42,'fff4df','sans',1,0,1560)
    box(0,1075,W,5,'060809')
    box(0,1076,W*(p['sec']+t)/S.duration,4,A)
    return surf.makeImageSnapshot()
def shot(args):
    k,v=args
    w=S.paths(v)[0];words=S.words(S.by[k],v)
    inserts.encode(w/f'{k}.mp4',(frame(k,i/24,v,words) for i in range(round(S.new[k][0]*24))))
    print(k,v,flush=True)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    if 'base' in sys.argv:jobs=[(k,15) for k in ['title','mission','angels','necrons','purge','bye']]
    else:jobs=[(k,v) for v in [15,16,17] for k in [*S.pauses.values(),'debrief'] if v<17 or k in ('interrupt','debrief')]
    with ProcessPoolExecutor(6) as pool:list(pool.map(shot,jobs))
