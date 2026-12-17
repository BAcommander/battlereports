"""Scan every active board frame. Mark proximity for review, not rules violations."""
from timeline import *
import numpy as np
from scipy.spatial import cKDTree
from collections import Counter
import csv
layout=json.loads((assets/'Replay-layout.json').read_text())
walls=np.array([m['p'] for m in layout['marks'] if m['tool']=='wall'])/1.5
wx=walls[:,1]-walls[:,0]
report={}
def mark(tag,subject,t):
    info=report.setdefault((tag,subject),[t,t,0])
    info[1]=t
    info[2]+=1
def near_wall(old,new):
    s=walls[:,0]-old
    a=new-old
    denom=a[0]*wx[:,1]-a[1]*wx[:,0]
    ok=abs(denom)>1e-6
    v=np.where(ok,denom,1)
    at=(s[:,0]*wx[:,1]-s[:,1]*wx[:,0])/v
    w=(s[:,0]*a[1]-s[:,1]*a[0])/v
    return (ok & (at>=0)&(at<1)&(w>=0)&(w<=1)).any()
prev={}
for f in range(60*24,455*24):
    now=f/24
    T=board_time(now)
    models=[(k,u,x,y,r) for k in groups for x,y,r,a,u in pieces(k,T) if a>.85]
    pts=np.array([m[2:] for m in models])
    ids=[f'{k}/{u[0]}.{u[1]}' for k,u,*_ in models]
    assert len(ids)==len(set(ids))
    for i,(x,y,r) in enumerate(pts):
        uid=ids[i]
        if uid in prev:
            before=prev[uid]
            if before[0]!=x or before[1]!=y:
                if math.hypot(x-before[0],y-before[1])>12:mark('fast move',uid,now)
                if near_wall(before[:2],pts[i,:2]):mark('wall crossing',uid,now)
    pairs=cKDTree(pts[:,:2]).query_pairs(60,output_type='ndarray')
    left,right=pairs.T
    both=pts[left,2]+pts[right,2]
    dist=np.linalg.norm(pts[left,:2]-pts[right,:2],axis=1)
    for i,j in pairs[dist<.7*both]:
        mark('base overlap',' + '.join(sorted([ids[i],ids[j]])),now)
    prev=dict(zip(ids,pts))
with (work/'geometry.csv').open('w',newline='') as f:
    log=csv.writer(f)
    log.writerow(['review','models','first','last','frames'])
    for (k,name),(a,b,n) in sorted(report.items()):log.writerow([k,name,round(a,3),round(b,3),n])
print(Counter(k for k,n in report))
print('Longest overlaps',sorted([(round(n/24,2),name,round(a,2)) for (k,name),(a,b,n) in report.items() if k=='base overlap'],reverse=True)[:8])
print('Fast moves',[(name,round(a,2),n) for (k,name),(a,b,n) in report.items() if k=='fast move'][:8])
# Checkpoint totals read from the broadcast. Groupings within each turn use
# film seconds. The scorecard clock resumes six seconds after the insert.
for t,j,n in [(82,10,13),(99,10,23),(154,10,31),(157,10,34),(163,18,34),
              (215,26,34),(218,29,34),(242,29,49),(281,34,49),(301,34,54),
              (303,34,56),(308,42,56),(329,45,56),(331,55,56),(334,58,56),
              (351,58,61),(383,58,66),(386,58,71),(395,66,71),(400,71,71),
              (405,79,71),(427,79,71),(431,79,85),(448,84,85),(452,89,85),
              (465,95,85),(468,95,89)]:
    assert score(board_time(t if t<455 else t-6))[1:]==(j,n)
assert [x[3] for x in ledger if 381<x[0]<393]==['Engage + No Prisoners','Forward Position']
assert len(calls)==11 and len(slots)==27
if version>=10:
    for k in comms:
        a,b=slots[k]
        if a<60 or a>455:continue
        t=(a+b)/2
        r=next(r for r in rows if r['sec']<=t<r['end'])
        card=portrait_at(t,r)
        choices={'Terminator':('term','termchap'),'Immortal':('immortal',),'Outrider':('bike',),
                 'Chaplain':('chaplain','jump'),'Sanguinary Guard':('guard',),'Dreadnought':('dread',)}
        assert card in choices[comms[k][0]],(t,k,card)
print('Score changes and voice cards checked.')
