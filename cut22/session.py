"""Cut 22. One fixed picture clock, independent dry passes and isolated delivery paths."""
from pathlib import Path
import sys
root22=Path(__file__).resolve().parent
repo=root22.parent
sys.path.insert(0,str(repo/'score21/v2'))
import audition as audition2
from stage import *
from master import env,limit,write
from mix import bell
from audition import track,ff,pcm,portion
w22=repo/'work/cut22'
out22=root22/'review'
for folder in (w22,out22):folder.mkdir(parents=True,exist_ok=True)
name22='Blood-Angels-vs-Necrons-Cut22'
seconds=599
lines=track['lines']
radio=[(s,e,label) for s,e,label in lines if label.startswith('[') and not label.startswith(audition2.table)]
assert len(radio)==22
def blank():return np.zeros((count(seconds),2),'f')
def position(bus,t,y,gain=0,pan=0,a=.003,r=.043):
    if y.ndim==1:y=y[:,None]
    i=count(t)
    block=bus[i:i+len(y)]
    block+=gate(y[:len(block)].copy(),a,r)*db(gain)*np.sqrt([1-pan,1+pan]).astype('f')
def save(k,x):
    assert len(x)==count(seconds) and np.isfinite(x).all()
    print(k,round(float(abs(x).max()),4),flush=True)
    wavfile.write(w22/(k+'.wav'),sr,x.astype('f',copy=False))
def load_track(k):return wavfile.read(w22/(k+'.wav'),mmap=True)[1]
def keep(k):
    return np.array(load_track(k))
