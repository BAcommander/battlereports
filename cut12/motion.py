"""Precompute bounded changes to marker centres. Track identities and fades are immutable."""
import edit as E
import timeline as src
import numpy as np
import math,json
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
from functools import lru_cache
w=E.paths(13)[0]
ids=[(k,u) for k in src.groups for u in sorted(set().union(*(set(p) for _,p in src.tracks[k])))]
lookup={p:i for i,p in enumerate(ids)}
assert len(lookup)==93
melee=[(a,k,g,d) for a,k,g,d in src.effects if k in ['n','b','a','g','t','v','o','o2'] and not (k=='t' and g=='o2' and a==305)]
walls=np.array([m['p'] for m in json.loads((src.assets/'Replay-layout.json').read_text())['marks'] if m['tool']=='wall'])/1.5
def pairs(xy,rad):
    ix=np.where(rad>0)[0]
    ls=ix[cKDTree(xy[ix]).query_pairs(72,output_type='ndarray')]
    l,r=ls.T
    dist=np.linalg.norm(xy[l]-xy[r],axis=1)
    return l,r,dist,rad[l]+rad[r]
def constrain(xy,original):
    delta=xy-original
    return original+delta/np.maximum(1,np.linalg.norm(delta,axis=1)[:,None]/12)
def generate():
    p=np.zeros((360*24+1,len(ids),4))
    for f in range(60*24,len(p)):
        T=f/24
        for k in src.groups:
            for x,y,r,a,u in src.pieces(k,T):p[f,lookup[k,u]]=x,y,r,a
    pos=p[:,:,:2]
    # Vary phase inside each move, excluding teleports, spawns, and stationary markers.
    v=np.diff(pos,axis=0,prepend=pos[:1])
    v[np.linalg.norm(v,axis=2)>10]=0
    v=gaussian_filter1d(v,1.6,axis=0)
    lag=np.array([((i*7)%13-6)*.51 for i in range(len(ids))])
    q=pos+v*lag[None,:,None]
    for f in range(60*24,len(p)):
        T=f/24
        for start,k,g,d in melee:
            if not start<=T<start+d:continue
            targets=[j for j,(s,u) in enumerate(ids) if s==g and p[f,j,3]>.65]
            if not targets:continue
            for i,(s,u) in enumerate(ids):
                if k!=s or p[f,i,3]<.7:continue
                toward=pos[f,targets]-pos[f,i]
                vec=min(toward,key=lambda vec:vec@vec)
                z=(T-start-i*.091)%.62
                q[f,i]+=vec/max(1,np.linalg.norm(vec))*6*math.exp(-((z-.18)/.112)**2)*min(1,(T-start)*5,(start+d-T)*5)
        rad=np.where(p[f,:,3]>.55,p[f,:,2],0)
        for step in range(4):
            l,r,dist,total=pairs(q[f],rad)
            ok=dist<.87*total
            if not ok.any():break
            a,b=l[ok],r[ok]
            dv=q[f,a]-q[f,b]
            dv[dist[ok]<.0001]=[1,0]
            move=.48*(.87*total[ok]-dist[ok])[:,None]*dv/np.maximum(.01,np.linalg.norm(dv,axis=1)[:,None])
            np.add.at(q[f],a,move)
            np.add.at(q[f],b,-move)
            q[f]=constrain(q[f],pos[f])
    offset=gaussian_filter1d(q-pos,2.3,axis=0)
    # Avoid introducing extra wall crossings due to separation. Suppress offsets near walls.
    for k in range(len(ids)):
        good=np.where((p[:,k,3]>.01)&(np.linalg.norm(offset[:,k],axis=1)>.001))[0]
        a=pos[good,k,None,:]-walls[None,:,0,:]
        b=walls[:,1]-walls[:,0]
        t=np.clip((a*b).sum(axis=-1)/np.maximum(.001,(b*b).sum(axis=-1)),0,1)
        distance=np.linalg.norm(a-b*t[:,:,None],axis=-1).min(axis=1)
        offset[good,k]*=np.minimum(1,distance/14)[:,None]
    moved=pos+offset
    active=p[:,:,3]>.01
    moved[active]=np.clip(moved[active],[0,0],[930,720])
    np.save(w/'motion.npy',(moved-pos).astype('f'))
    print('Board frames prepared',len(p)-1440,flush=True)
@lru_cache(None)
def field():return np.load(w/'motion.npy',mmap_mode='r')
def pieces(k,t):
    for x,y,r,a,uid in src.pieces(k,t):
        if 60<=t<360:
            f=t*24
            v=int(f)
            i=lookup[k,uid]
            dx,dy=field()[v,i]*(1-f+v)+field()[v+1,i]*(f-v)
            x+=float(dx)
            y+=float(dy)
        yield x,y,r,a,uid
if __name__=='__main__':
    generate()
    # Run the same geometry, ledger and score audit on the adjusted positions.
    script=(E.repo/'cut09/audit.py').read_text(encoding='utf8')
    script=script.replace('from timeline import *','from timeline import *\nfrom motion import pieces,w as work')
    exec(compile(script,'audit13','exec'),{})
    peak=0
    for f in range(1440,10920):
        t=src.board_time(f/24)
        for k in src.groups:
            before=list(src.pieces(k,t))
            after=list(pieces(k,t))
            for a,b in zip(before,after,strict=True):
                assert a[2:]==b[2:],(f,k,a,b)
                peak=max(peak,math.dist(a[:2],b[:2]))
    print('Largest offset including stagger',round(peak,3))
