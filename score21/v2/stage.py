"""Section players, choral articulations and original electronic voices."""
from cache import here,data
from ensemble import *
import ensemble as E

repo=here.parents[1]
tmp=work/'v2'
dest=here/'listen'
for folder in (tmp,dest):folder.mkdir(exist_ok=True,parents=True)
for name in data['notes']:
    if '_' in name:
        k,n=name.split('_')
        notes.setdefault(k,[]).append((note_id(n)-(12 if k in ('harp','solo') else 0),name))
sections=('Brass','Strings','Choir','Battery','Engine','Impacts','Harp')
short=('sp','sp2','vst','vst2','blare','stb','pizz')
brass=('tbn','horn','mellow','tuba','trp','vib','blare','stb')

@lru_cache(380)
def desk(k,m):
    p,name=min(notes[k],key=lambda nm:abs(nm[0]-m))
    y=pitched(name,m-p)
    if k in short+('harp',):
        y=y/max(level(y[:count(.21)]),abs(y).max()/7.4,.01)
    return y

@lru_cache(48)
def singers(n):
    # Three sets of formants on a shared glottal clock. Keep the singers
    # continuous through vowel changes but let each one breathe independently.
    rng=np.random.default_rng(360+n)
    t=clock(5.8)
    voices=np.zeros((3,len(t),2),'f')
    for j in range(14):
        drift=6*sin(t*rng.uniform(.26,.6)+rng.random())
        vib=(.2+.8*np.minimum(t*2,1))*rng.uniform(9,24)*sin(t*rng.uniform(4.5,5.9)+rng.random())
        cents=rng.uniform(-14,14)+vib+drift
        f=freq(n)
        cycle=np.cumsum(f/sr*(1+cents*.0005776),dtype='d')+rng.random()
        ix=(cycle%1*2048).astype('i')%2048
        h=np.arange(1,int(7800/f)+1)
        hz=f*h/rng.uniform(.91,1.09)/(1.115 if n>=59 else 1)
        phase=np.exp(1j*(rng.normal(0,.25,len(h))-.03*h))
        weight=.79+.16*sin(t*rng.uniform(.21,.49)+rng.random())+.045*sin(t*5+rng.random())
        pan=rng.uniform(-.9,.9)
        for v,formants in enumerate(((770,1220,2660,3440,4580),(483,865,2520,3280,4110),(320,725,2270,3120,3720))):
            a=sum(amp*np.exp(-.5*((hz-c)/w)**2) for amp,c,w in zip([1,.82,.46,.24,.1],formants,[92,132,185,235,290]))
            spectrum=np.zeros(1025,complex)
            spectrum[h]=phase*(a+.19*np.exp(-hz/1100))/h**.76
            source=unit(np.fft.irfft(spectrum).astype('f'))[ix]*weight
            voices[v,:,0]+=source*(1-pan)**.5
            voices[v,:,1]+=source*(1+pan)**.5
    for v in voices:v/=level(v)
    return voices

@lru_cache(100)
def circuit(k,m):
    rng=np.random.default_rng(211+m)
    f=freq(m)
    t=clock({'drive':1.6,'slam':2.86,'tooth':.45,'wraith':5.5,'halo':4.5}[k])
    def noise(hz):return unit(filt(rng.standard_normal((len(t),2)).astype('f'),hz))
    x=t[:,None]
    if k=='drive':
        # Opening and closing the modulator gives each stroke a bright metal lip.
        c=f*x-.32*np.exp(-36*x)
        z=(.09+.42*np.exp(-x*11))*sin(c*np.array([2.018,2.023],'f'))
        y=sin(c+z)+.54*sin(2*c-z*.72)+.31*sin(c*3.007)+.29*sin(c*.5)
        y=np.tanh(y*1.8)*np.exp(-x*3.9)+.45*noise(3200)*np.exp(-x*49)
    elif k=='slam':
        c=f*(x+.085*(1-np.exp(-x*12)))-.82*np.exp(-x*37)
        y=np.tanh(1.55*sin(c)+.68*sin(c*2.004)+.31*sin(c*2.993))*np.exp(-x*2.5)
        y=y+.65*noise(960)*np.exp(-x*13)+.54*noise(7300)*np.exp(-x*67)
    elif k=='tooth':
        y=(.7*noise(6200)+sin(f*x*4+.6*sin(x*f*2.08))+.4*sin(f*x*5.66))*np.exp(-x*24)
    elif k=='wraith':
        a=x*f
        y=np.zeros((len(t),2),'f')
        for i in range(6):
            c=a*rng.uniform(.988,1.012,(1,2)).astype('f')+rng.random()
            y+=sin(c+.21*sin(c*1.998+.14*sin(x*.41))+.05*sin(4.013*c))
        y=np.tanh(.7*y)+.45*sin(a*.5)
        y*=.78+.18*sin(x*.49)+.08*sin(x*1.73)
    elif k=='halo':
        y=sum(w*sin(f*x*q*rng.uniform(.997,1.003,(1,2)).astype('f'))*np.exp(-x*d) for q,w,d in
              [(1,1,.98),(1.5,.46,1.2),(2.007,.3,.85),(3.01,.14,1.3),(4.67,.12,2.7),(6.07,.09,2)])
    return (y/max(level(y[:count(.36)]),abs(y).max()/8)).astype('f')

class Players(E.Session):
    def __init__(self,seconds):
        self.length=seconds
        self.rng=random.Random(1021)
        self.buses={k:np.zeros((count(seconds),2),'f') for k in sections}
        self.air=unit(filt(np.random.default_rng(21).standard_normal((sr,2)).astype('f'),5100))
    def sing(self,s,n,d,g,pan,v=0,accent=False,at=None,rel=None):
        rnd=self.rng.uniform
        d=min(d,5.08)
        start=count(rnd(.02,.35))
        t=clock(d+.12)
        A,B,C=singers(n)[:,start:start+len(t)]
        # Rounded entrance, open on the stressed syllable, close on the cut.
        mouth=np.interp(t,[0,min(.135,d*.36),max(.15,d*.79),d+.115],
                         ([1.83,.02,.06,1.15],[2,.8,1,1.98],[1.21,1.93,1.68,1.93])[v]).astype('f')[:,None]
        y=A*np.maximum(1-mouth,0)+B*(1-abs(mouth-1))+C*np.maximum(mouth-1,0)
        y*=np.interp(t/d,[0,.18,.42,.78,1.04],[.65,1.11,.85,1,.76]).astype('f')[:,None]
        if accent:
            a=self.rng.randint(0,sr//2)
            breath=self.air[a:a+count(.126)]
            self.put('Choir',s-.044,breath,g-19,pan,.021,.087)
        self.put('Choir',s+rnd(-.028,.025),y,g,pan,at or min(.064 if accent else .31,d*.27),rel or min(.41,d*.34+.08))
    def play(self,k,s,m,d,g,pan=0,at=None,rel=None):
        if s>self.length or d<=0:return
        rnd=self.rng.uniform
        if k in notes:
            st=k in short
            harp=k=='harp'
            y=desk(k,m)
            if not (st or harp) and d>.85*len(y)/sr:
                part=y[round(.35*len(y)):round(.61*len(y))]
                y=np.concatenate([y[:round(.61*len(y))]]+[x for j in range(6) for x in (part[::-1],part)])
            lag=dict(vln=.061,solo=.043,tbn=.033,tuba=.068,cell=.036,vst=.044,vst2=.051,sp=.024,sp2=.026,harp=.003).get(k,.022)
            y=y[:count(d+(.09 if st else .158))]
            bus='Brass' if k in brass else 'Harp' if harp else 'Strings'
            if not (st or harp):
                # The bell of each long note moves independently of the bar accent.
                swell=rnd(.52,.83)
                shape=np.interp(np.linspace(0,1,len(y)),[0,.14,.36,swell,1],
                         [rnd(.61,.76),1,rnd(.68,.89),rnd(1.02,1.23),.68]).astype('f')
                y=y*shape[:,None]
            self.put(bus,s-lag+rnd(-.013,.013),y,g+rnd(-.77,.71),pan,
                     at or (.003 if st or harp else min(.078,d*.17)),
                     rel or (.092 if st else min(.58 if harp else .27,d*.32+.064)))
        elif k in ('ah','oh','oo'):
            self.sing(s,m,d,g,pan,('ah','oh','oo').index(k),at=at,rel=rel)
        else:
            y=circuit(k,m) if k in ('drive','slam','tooth','halo','wraith') else machine(k,m)
            bus='Impacts' if k in ('fall','slam') else 'Engine'
            self.put(bus,s,y[:count(d)],g,pan,at or .003,rel or min(.14,d*.28))
    def hit(self,k,s,g,pan=0,pitch=0,dur=4,rev=False):
        if s>self.length:return
        y=pitched(k,pitch)[:count(dur)]
        bus='Engine' if k in ('ice','iron','tin','pipe','rattle','rum') else 'Impacts' if rev or k in ('sus','crash','bow','bellTree','gong','bell','bell2') else 'Battery'
        if rev:s+=dur-len(y)/sr
        self.put(bus,s,y[::-1] if rev else y,g,pan,.28 if rev else .001,.024 if rev else min(.42,dur*.21))
    def save(self):
        for k,b in self.buses.items():
            print(k,round(20*np.log10(level(b)),2),round(float(abs(b).max()),3),flush=True)
            wavfile.write(tmp/(k+'.wav'),sr,b)
