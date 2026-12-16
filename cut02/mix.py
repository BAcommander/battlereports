"""Compose an original score and effects under the dry, archived speech."""
from show import *
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

sr=24000
n=duration*sr
rng=np.random.default_rng(95089)
voice=np.zeros(n,'f')
bed=np.zeros((n,2),'f')
fx=np.zeros_like(bed)
def axis(d):return np.arange(round(sr*d),dtype='f')/sr
def osc(cycles):return np.sin(2*np.pi*cycles)
def put(dest,start,a,pan=0):
    i=round(start*sr)
    size=min(n-i,len(a))
    if size<=0:return
    if dest.ndim==1:dest[i:i+size]+=a[:size]
    else:
        for j in range(2):dest[i:i+size,j]+=a[:size]*math.sqrt(1+pan*(2*j-1))
def noise(t,lo,hi):
    a=sosfilt(butter(3,[lo,hi],fs=sr,btype='band',output='sos'),rng.standard_normal(len(t))).astype('f')
    return a/np.std(a)
def ramp(t,attack,release):
    return np.minimum(np.minimum(t/attack,(t[-1]-t)/release),1)**1.5
def hz(note):return 440*2**((note-69)/12)
def bell(at,note,level):
    t=axis(8)
    b=sum(osc(hz(note)*r*t)*np.exp(-t*(.44+.17*r))*a for r,a in [(1,.82),(.50,.56),(1.192,.28),(2.013,.36),(2.51,.16),(3.84,.18),(5.43,.1),(6.8,.087)])
    put(bed,at,level*b*ramp(t,.006,.6),rng.uniform(-.42,.42))
def drum(at,level):
    t=axis(2.5)
    sig=osc(47*t+2.13*(1-np.exp(-40*t)))*np.exp(-4.1*t)
    sig+=.31*osc(89*t+3*(1-np.exp(-18*t)))*np.exp(-5.5*t)
    sig+=noise(t,80,490)*np.exp(-13*t)*.32+noise(t,360,4800)*np.exp(-39*t)*.16
    put(bed,at,level*sig*ramp(t,.004,.4),rng.uniform(-.19,.19))
def choir(at,note,length,level,pan):
    t=axis(length)
    f=hz(note)
    # Staggered unison voices with open vowel resonances.
    for j in [-1,1]:
        ph=f*(1+j*.0029)*t+.065*osc((4.45+j*.19)*t+note)+.19*osc(.2*t+j)
        sig=sum(osc(ph*r+r*.07)*(1/r+1.22*np.exp(-((r*f-560)/137)**2)+.42*np.exp(-((r*f-1030)/140)**2)) for r in range(1,10))
        put(bed,at,sig*ramp(t,length*.36,length*.44)*level,pan+j*.18)
def strings(at,note,duration,level,pan,attack):
    t=axis(duration)
    f=hz(note)
    ph=f*t+.017*osc(4.3*t+pan)+.09*osc(t*.21)
    sig=sum((osc(r*ph)+.68*osc(r*(ph*1.004+.17)))/(r**1.32) for r in range(1,8))
    sig+=noise(t,160,1900)*.038
    put(bed,at,level*sig*ramp(t,attack,min(1.8,duration*.48)),pan)
# D minor, with a falling semitone at the breach and an open fifth under the verdict.
for start,end,roots,drive in [
 (0,20,[38,34,33,37],.55),(20,40,[38,41,36,33],.83),(40,60,[38,39,34,33],.6),
 (60,98,[38,38,34,36],.45),(98,150,[38,39,38,33],.91),(150,200,[34,36,38,33],1.04),
 (200,250,[38,39,38,34],.89),(250,275,[34,36,38,41],1.08),(275,313,[38,33,34,31],.95),
 (313,350,[34,36,33,37],1.06),(350,360,[38,38],.44),(360,405,[38,34,36,33],.32),
 (405,415,[38,38],.7)]:
    bars=round((end-start)/4.2)
    bar=(end-start)/bars
    for i in range(bars):
        at=start+i*bar
        rootnote=roots[i%len(roots)]
        third=3 if rootnote in (38,33,31) else 4
        strings(at,rootnote,bar+1.2,.025,-.12,.5)
        strings(at+.07,rootnote+7,bar+.8,.011,.51,.77)
        strings(at+.16,rootnote+12,bar+1.1,.008,-.58,.8)
        if i%2==0 or drive>.8:
            choir(at,rootnote+12,bar+1.5,.0038,-.35)
            choir(at+.22,rootnote+12+third,bar+1.31,.0029,.44)
        drum(at,.092*drive)
        if drive>.6:
            drum(at+bar*.625,.057*drive)
            for j in [0,2,3,5,6]:
                strings(at+bar*j/8,rootnote+12+(7 if j==5 else 0),.47,.012*drive,(-1)**j*.3,.065)
        if drive>.95:drum(at+bar*.875,.03)
        if i%4==0:bell(at+.04,50,.024 if i==0 else .012)
        if i%4==2:bell(at+.13,57,.009)
    if start in (0,40,98,200,275,350,405):
        bell(start+.18,38,.063)
        strings(start,26,6,.046,0,.55)
for at in [10,20,40,60,98,124,150,200,237,262,275,313,337,350,360,405]:
    t=axis(2.55)
    put(fx,at-1.52,noise(t,85,660)*np.exp(-3.7*abs(t-1.52))*.031,.33)
    drum(at,.103)
for start,src,dst,length in effects:
    pan=math.sin(start)*.56
    if src in ('e','c'):
        t=axis(length)
        put(fx,start,osc(121*t+83*t*t)*.027*ramp(t,.35,.44),pan)
        for j in range(4):bell(start+.22*j,62+j*3,.009)
    else:
        for j in range(int(length*3)):
            t=axis(.58)
            base=130 if red(src) else 278
            f=base*rng.uniform(.88,1.12)
            sig=.047*osc(f*t+22*(1-np.exp(-30*t)))*np.exp(-12*t)
            sig+=.023*noise(t,240,5200)*np.exp(-14*t)
            put(fx,start+j*.327,sig*ramp(t,.002,.08),pan*(-1)**j)
for at,k in hits:
    t=axis(2.15)
    sig=.16*osc(42*t+4*(1-np.exp(-19*t)))*np.exp(-4*t)
    sig+=.082*noise(t,35,480)*np.exp(-3.4*t)+.053*noise(t,410,5400)*np.exp(-10*t)
    put(fx,at-.35,sig*ramp(t,.007,.22),math.sin(at)*.32)
    for j in range(5):
        t=axis(.32)
        put(fx,at+j*.115,noise(t,1200,4800)*.013*np.exp(-t*30),rng.uniform(-.8,.8))
for tt,b,g in scores[1:]:bell(tt,62,.009)
def srtclock(t):return tc(t)+f",{int(t*1000)%1000:03}"
captions=[]
for row in rows:
    sec=row['sec']
    rate,y=wavfile.read(root/f'voice/{sec:03}.wav')
    assert rate==sr
    put(voice,sec+row['lines'][0][0],y.astype('f')/32768)
    for a,b,line in row['lines']:
        import textwrap
        caption='\n'.join(textwrap.wrap(line,46))
        captions.append(f'{len(captions)+1}\n{srtclock(sec+a)} --> {srtclock(sec+b)}\n{caption}\n\n')
(out/'The-Empty-Corner.srt').write_text(''.join(captions).rstrip()+'\n',encoding='utf8')
def space(track,decay,hi):
    t=axis(2.1)
    ir=noise(t,125,hi)*np.exp(-t*decay)*np.clip((t-.04)*24,0,1)
    ir/=np.linalg.norm(ir)
    return fftconvolve(track,ir)[:n].astype('f')
music=bed+fx
for j in range(2):
    music[:,j]+=.24*space(music[:,j],3,4000)
    music[:,j]+=.005*noise(axis(duration),80,440)
# A small hall return, intelligible centred voice and a ducked bed.
room=np.column_stack([space(voice,5.4,4200),space(voice,5.9,3800)])
env=np.sqrt(np.mean(voice.reshape(-1,240)**2,axis=1))
duck=np.interp(np.arange(n)/240,np.arange(len(env)),np.convolve(np.minimum(1,env*32),np.ones(60)/60,mode='same')).astype('f')
mix=voice[:,None]*1.45+room*.119+music*(1.05-.38*duck[:,None])
for name,sig,gain in [('master',mix,1.28),('score',music,1.44)]:
    sig=.87*np.tanh(sig*(gain/.87))
    sig[-sr*2:]*=np.linspace(1,0,sr*2)[:,None]
    sig[:sr//10]*=np.linspace(0,1,sr//10)[:,None]
    gain_out=.695 if name=='master' else 1
    wavfile.write(work/(name+".wav"),sr,(sig*gain_out*32767).astype('int16'))
