"""Fit both reads together. Keep the actual table calls and complete picture on their native clock."""
from script23 import *
os.environ['OPENBLAS_NUM_THREADS']='1'
from scipy.optimize import minimize,LinearConstraint,Bounds
import numpy as np
from scipy.io import wavfile
def lengths():
    d={}
    for r in rows:
        k=r['id']
        if k[0]=='N':
            secs=[len(wavfile.read(work/v/(k+'.wav'))[1])/24000 for v in ('voice','alternate')]
            d[k]=max(secs)
        else:d[k]=r['end']-r['start']
    return d
# The first pair is one sentence with a breath. Land the final word as the portal opens.
aim={'N001':.36,'N002':3.16,'N003':6.43,'N004':9.12,'N018':66.51,'R005':78.77,
     'N021':81.56,'N024':89.58,'N025':93.75,'N027':98.91,'N030':112.19,'N031':115.12,
     'N044':173.32,'N050':198.88,'N052':211.72,'N065':262.56,'N070':287.08,
     'N077':320.9,'N086':362.36,'N121':487.96,'N144':593.41}
priority={'N001','N002','N003','N027','N030','N047','N071','N074','N075','N089','N117','N125','N131','N141','N144'}
def slot(block,lo,hi,d):
    n=len(block)
    if not n:return
    ids=[r['id'] for r in block]
    length=np.array([d[k] for k in ids])
    radio=np.array([k.startswith('R') for k in ids])
    targets=np.array([aim.get(r['id'],r['start']) for r in block])
    weights=np.array([4 if k in priority else .43 if k.startswith('R') else 1 for k in ids])
    goal=length*np.where(radio,1.,1.055)
    for i,k in enumerate(ids):
        if k in ['N001','N002','N027']:goal[i]=length[i]*1.17
    pad=np.array([.165 if a[0]=='R' or b[0]=='R' else .145 for a,b in zip(ids,ids[1:])]+[0])
    for i,k in enumerate(ids):
        if k in ('N001','N002','N026'):pad[i]=.56
        if k in ('N049','N063','N127'):pad[i]=.092
    # Penalise fast reads more strongly than slight audio leads over the cut.
    x0=np.r_[targets,goal]
    cost=np.r_[weights,40/length]
    A=np.zeros((n,n*2))
    for i in range(n):
        A[i,i]=-1;A[i,n+i]=-1
        if i<n-1:A[i,i+1]=1
    def f(x):return ((x-x0)**2 * cost).sum()
    def df(x):return 2*cost*(x-x0)
    lower=np.r_[np.full(n,lo),length*np.where(radio,.90,.67)]
    upper=np.r_[np.full(n,hi),length*np.where(radio,1.,1.20)]
    limit=-np.inf*np.ones(n);limit[0]=lo
    res=minimize(f,x0,method='SLSQP',jac=df,bounds=Bounds(lower,upper),constraints=LinearConstraint(A,pad-np.r_[np.zeros(n-1),hi],np.inf),options={'maxiter':300,'ftol':1e-7})
    assert res.success,(res.message,ids)
    for i,r in enumerate(block):
        a,b=res.x[i],res.x[i]+res.x[n+i]
        r.update(in23=round(a,3),out23=round(b,3),speed=round(length[i]/(b-a),4))
def fit():
    d=lengths()
    block=[];lo=.05
    for r in rows:
        if r['kind']=='Table':
            slot(block,lo,r['start']-.18,d)
            r.update(in23=r['start'],out23=r['end'],speed=1)
            block=[];lo=r['end']+.175
        else:
            if r['id']=='N075':lo=314.12
            block.append(r)
    slot(block,lo,597.46,d)
    for r in rows:
        if abs(r['start']-r['in23'])>.45 or r['speed']>1.1:
            print(r['id'],r['start'],'=>',r['in23'],r['out23'],'x',r['speed'],r['text'][:24])
    assert all(a['out23']<=b['in23'] for a,b in zip(rows,rows[1:]))
    dump(here/'timeline.json',rows)
if __name__=='__main__':fit()
