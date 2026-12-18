"""Repaint only changed tactical graphics and radio pulses on the earlier scene clock."""
from script23 import *
sys.path.insert(0,str(repo/'cut21'))
import paint21 as a, plan21 as p, accents, visuals, brief, tactics17, inserts
from concurrent.futures import ProcessPoolExecutor
events=load(here/'timeline.json')
oldtxt=a.fieldpass.txt
def changed(s,*args,**kwargs):return oldtxt('Almost full' if s=='Full strength' else s,*args,**kwargs)
a.fieldpass.txt=changed
orig=accents.strip
def badge(title,value,*args,**kwargs):return orig(title,'ALMOST FULL' if value=='FULL STRENGTH' else value,*args,**kwargs)
accents.strip=badge
tactics17.views['return']=tuple({'Back to full strength':'The cost of a survivor','Centre restored':'Almost full strength'}.get(v,v) for v in tactics17.views['return'])
def render(k):
    sec=p.by[k]['sec']
    n=round(p.by[k]['length']*24)
    if k=='return':
        print(tactics17.views[k],flush=True)
        frames=(brief.frame(k,i/24,16,[]) for i in range(n))
    else:
        base=p.Q.by[k]['start']
        def radio(t):
            now=sec+t-base+(6 if base<424 else 18)
            for r in events:
                if r['kind']!='Radio' or not r['in23']<=now<r['out23']:continue
                h=visuals.G if '[IMMORTAL]' in r['text'] else visuals.R
                f=visuals.ease(min((now-r['in23'])/.12,(r['out23']-now)/.15))
                for sign in (-1,1):
                    for i in range(9):
                        hh=4+18*(.5+.5*visuals.sin(t*23+1.39*i))*(1-i*.066)
                        visuals.box(1581+sign*(149+i*10),512-hh,5,hh*2,h,f)
                visuals.dot(1583,512,120,h,.78*f,3)
        visuals.radio=radio
        frames=(a.frame21(k,i/24) for i in range(n))
    inserts.encode(work/(k+'.mp4'),frames)
    print(k,n,flush=True)
if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool:
        list(pool.map(render,sys.argv[1:] or ['s252','return','s91','s139','s152','s165','s178','s255','s313']))
