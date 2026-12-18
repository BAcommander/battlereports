"""Perform original written parts. No input from game recordings or earlier music prints."""
import math,random,sys,subprocess,warnings,json,os
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly,oaconvolve
from scipy.ndimage import uniform_filter1d,maximum_filter1d
warnings.filterwarnings('ignore',category=wavfile.WavFileWarning)
src=Path(__file__).resolve().parent
work=src.parent/'work/score21'
out=src/'listen'
out.mkdir(exist_ok=True)
sr=48000
def count(s):return round(sr*s)
def clock(s):return np.arange(count(s),dtype='f')/sr
def db(g):return 10**(g/20)
def level(y):return np.sqrt(np.mean(y*y)+1e-13)
def unit(y):return y/(level(y)+1e-7)
def filt(y,fc,kind='lowpass',n=2):
    return sosfilt(butter(n,fc,kind,fs=sr,output='sos').astype('f'),y,axis=0)
def freq(note):return 440*2**((note-69)/12)
def sin(cycles):return np.sin(2*np.pi*cycles)
def note_id(n):
    return 24+int(n[-1])*12+'C D EF G A B'.index(n[0])+int('#' in n)
notes={}
for k in json.loads((src/'instruments.json').read_text())['notes']:
    if '_' in k:
        v,n=k.split('_');notes.setdefault(v,[]).append((note_id(n),k))
def gate(y,a,r):
    n=min(len(y),count(a));m=min(len(y),count(r))
    if n:y[:n]*=np.linspace(0,1,n,dtype='f')[:,None]**1.2
    if m:y[-m:]*=np.linspace(1,0,m,dtype='f')[:,None]**1.3
    return y
@lru_cache(None)
def sample(k):
    r,x=wavfile.read(work/'notes'/(k+'.wav'))
    x=x.astype('f')/(2**(8*x.itemsize-1))
    if x.ndim==1:x=x[:,None]
    if x.shape[1]>2:x=x[:,:2]
    x=resample_poly(x,sr,r,axis=0)
    x=filt(x,27,'highpass')
    e=uniform_filter1d(abs(x).max(axis=1),200)
    i=max(0,int(np.argmax(e>e.max()*.046))-240)
    x=x[i:]
    if '_' in k:
        ref=np.percentile(np.sqrt(uniform_filter1d(x.mean(axis=1)**2,2400).clip(0)),80)
        x/=max(ref,level(x)*.85)
        if k.split('_')[0] in ('stb','sp','sp2','vst','vst2'):
            x*=min(1,1.69/level(x[:count(.31)]),9.4/abs(x).max())
    else:x/=max(level(x[:count(.42)]),abs(x).max()/10)
    return x
@lru_cache(580)
def pitched(k,steps):
    y=sample(k)
    if steps==0:return y
    return resample_poly(y,128,round(128*2**(steps/12)),axis=0)
@lru_cache(120)
def choir(midi,vowel):
    # A wordless section. Each throat has its own pitch drift, vibrato and resonances.
    rng=np.random.default_rng(midi*10+vowel)
    t=clock(6.8)
    y=np.zeros((len(t),2),'f')
    for j in range(12):
        cents=rng.uniform(-16,16)+rng.uniform(6,22)*sin(rng.uniform(4.2,5.8)*t+rng.random())+6*sin(t*rng.uniform(.42,.91)+rng.random())
        a=freq(midi)/sr*(1+cents*(math.log(2)/1200))
        phase=np.cumsum(a,dtype='d')+rng.random()
        f=freq(midi)
        stretch=rng.uniform(.91,1.08)*(1.12 if midi>=60 else 1)
        h=np.arange(1,int(6100/f)+1)
        hz=h*f/stretch
        centers=([730,1110,2450,3350,4220],[470,820,2400,3180,3950],[350,690,2270,3010,3800])[vowel]
        v=sum(w*np.exp(-.5*((hz-f0)/bw)**2) for f0,bw,w in zip(centers,[103,130,168,230,280],[1,.64,.28,.12,.062]))
        v=(v+.10*np.exp(-hz/760))/h**.76
        spectrum=np.zeros(1025,dtype=complex)
        spectrum[h]=v*np.exp(1j*rng.normal(0,.35,len(h)))
        wav=np.fft.irfft(spectrum)
        ix=phase*len(wav)
        b=ix.astype(int)
        z=unit(wav)[b%2048]*(1-(ix-b))+unit(wav)[(b+1)%2048]*(ix-b)
        z*=.83+sin(t*rng.uniform(.31,.67)+rng.random())*.17
        pan=rng.uniform(-.85,.85)
        y[:,0]+=z*(1-pan)**.5;y[:,1]+=z*(1+pan)**.5
    return unit(y)
@lru_cache(150)
def machine(k,midi):
    n=np.random.default_rng(703+midi);t=clock(5)
    f=freq(midi)
    if k=='sub':
        y=np.tanh(1.15*sin(f*t-.8*np.exp(-20*t))+.26*sin(t*f*2.002)+.12*sin(t*f*3))
    elif k=='forge':
        fm=sin(t*f*2.003)*(.09+.48*np.exp(-t*6))
        y=(sin(t*f+fm)+.4*sin(t*f*1.005-fm*.8)+.35*sin(t*f*2.01)+.16*sin(t*f*3.03))*np.exp(-t*3.8)
    elif k=='chime':
        y=sum(sin(f*t*q)*np.exp(-t*d)*g for q,d,g in [(1,1.1,1),(2.012,.8,.32),(2.67,1.7,.31),(4.18,2.7,.2),(5.29,2.4,.16),(6.78,5,.08)])
    elif k=='fall':
        y=sin(f*(t+1.8*(1-np.exp(-t*12))/12))*np.exp(-t*2.1)
    elif k=='veil':
        y=sum(sin(f*t*rat+.12*sin(t*.13+i*.3)) for i,rat in enumerate([1,1.008,1.499,2.002,3.01,4.03]))
        y*=.7+.14*sin(t*.4)+.16*sin(t*.74)
    else:raise KeyError(k)
    return (y/max(.12,level(y[:sr//2])))[:,None].astype('f')
class Session:
    def __init__(self,seconds,seed=40):
        self.length=seconds
        self.buses={k:np.zeros((count(seconds),2),'f') for k in ('Orchestra','Choir','Machine','Drums')}
        self.rng=random.Random(seed)
    def put(self,bus,s,y,g,pan,attack,rel):
        i=count(s);j=min(len(y),count(self.length)-i)
        if j<1:return
        y=gate(y[:j].copy(),attack,rel)
        y=y*db(g)*np.sqrt([1-pan,1+pan]).astype('f')
        self.buses[bus][max(i,0):i+j]+=y[max(0,-i):]
    def play(self,k,s,m,d,g,pan=0,at=None,rel=None):
        rnd=self.rng.uniform
        if k in notes:
            p,name=min(notes[k],key=lambda item:abs(item[0]-m))
            st=k in ('sp','sp2','vst','vst2','stb')
            y=pitched(name,m-p)
            if not st and d>len(y)/sr-.55:
                a=int(len(y)*.36);b=int(len(y)*.62);part=y[a:b]
                y=np.concatenate([y[:b]]+[x for _ in range(6) for x in (part[::-1],part)])
            y=y[:count(d+(.12 if st else .09))]
            self.put('Orchestra',s+rnd(-.012,.014),y,g+rnd(-.6,.6),pan,.004 if st else (at or .06),.083 if st else (rel or min(.24,d*.33)))
        elif k in ('ah','oh','oo'):
            y=choir(m,('ah','oh','oo').index(k))
            offs=count(rnd(.05,.5))
            y=y[offs:offs+count(d+.13)]
            self.put('Choir',s+rnd(-.022,.022),y,g,pan,at or min(d*.27,.33),rel or min(d*.44,.44))
        else:
            self.put('Machine',s,machine(k,m)[:count(d)],g,pan,at or .005,rel or min(.16,d*.3))
    def hit(self,k,s,g,pan=0,pitch=0,dur=4,rev=False):
        y=pitched(k,pitch)[:count(dur)]
        self.put('Machine' if k in ('ice','tin','iron','pipe','sus','rum','bell','bell2') else 'Drums',s,y[::-1] if rev else y,g,pan,.25 if rev else .001,.026 if rev else min(.37,dur*.21))
