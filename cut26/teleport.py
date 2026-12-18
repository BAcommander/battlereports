"""A short original stereo teleport for the six Rapid Ingress arrivals at frame 2872."""
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

rate = 48000
flash = 2872/24
begin = flash - 1.0
def ix(sec):return round(sec*rate)

def arrival():
    rng=np.random.default_rng(2872)
    fx=np.zeros((ix(2.45),2))
    def layer(offset,x,level,pan=0):
        n=ix(1+offset)
        gain=10**(level/20)/max(1e-6,np.max(np.abs(x)))
        fx[n:n+len(x)] += (gain*x)[:,None]*np.sqrt([1-pan,1+pan])
    def clock(s):return np.arange(ix(s))/rate
    def note(hz):return np.sin(2*np.pi*np.cumsum(hz)/rate)
    def air(t,lo,hi):
        return sosfilt(butter(3,[lo,hi],btype='bandpass',fs=rate,output='sos'),rng.normal(size=len(t)))
    # Contract in stereo, resolving the sweep to the same pitch on the arrival frame.
    t=clock(1)
    swell=t**3 * (1-.18*np.cos(2*np.pi*(4*t+7*t*t)))
    for sign in (-1,1):
        f=(79+338*t**4)*(1+sign*.43*(1-t)**1.7)
        phase=note(f+.6*np.sin(29*t))
        harmonics=note(f*2.019)+.52*note(f*4.16)+.25*note(f*7.18)
        layer(-1,swell*(phase+.46*harmonics),-19,sign*.69)
        layer(-1,air(t,390,6100)*t**5,-18,sign*.87)
    layer(-1,air(t,42,170)[::-1]*t**3,-16)
    # Split-second discharge, dropping into a weighty, saturated low pulse.
    t=clock(.93)
    pitch=48+181*np.exp(-t*26)+27*np.exp(-t*7)
    slam=note(pitch)+.46*note(2.01*pitch)+.22*note(pitch*3.8)
    layer(0,np.tanh(1.35*slam)*np.exp(-5.9*t)*(1-np.exp(-540*t)),-8.3,-.06)
    layer(0,air(t,130,1020)*np.exp(-10*t),-9,-.15)
    layer(.002,air(t,1280,10500)*np.exp(-31*t),-10,-.15)
    # A six-part electrical crackle at the point the armour resolves.
    for j,dt in enumerate((-.064,-.032,.001,.024,.057,.094)):
        t=clock(.23)
        ripple=note((820+171*j)*np.exp(-18*t)+68)
        sparks=np.tanh(2*air(t,1100,7700))*np.maximum(0,ripple+.28)
        layer(dt,(sparks+.39*ripple)*np.exp(-26*t),-16-j*.35,-.28+(-1)**j*.32)
    # A clipped secondary arc and a small metal after-ring leave space for "We".
    for k,dt in enumerate((.069,.116,.149,.188,.215,.245,.281,.326,.381)):
        t=clock(.12)
        arc=np.tanh(3*air(t,1500,9300))*np.exp(-61*t)
        layer(dt,arc,-16-.97*k,-.25+(-1)**k*.47)
    for i,f in enumerate((231,352,539,915,1467,2344)):
        t=clock(.82)
        layer(.027+i*.004,note(f*(1+.32*np.exp(-18*t)))*np.exp(-(5+.6*i)*t),-22-i*.64,-.24+(-1)**i*.3)
    # Diffuse stereo reflections behind the VOX. Avoid masking the first word.
    t=clock(.42)
    for ch in (0,1):
        ir=air(t,205,3840)*np.exp(-11*t)*np.minimum(1,t*55)
        ir/=np.linalg.norm(ir)
        fx[:,ch]+= .27*fftconvolve(fx[:,ch],ir)[:len(fx)]
    t=clock(2.45)
    fx*=np.interp(t,[0,.8,1.14,1.31,2.05,2.45],[1,1,1,.39,.15,0])[:,None]
    return (.60*np.tanh(1.13*fx)).astype('f')

def cinematic():
    """Retain the six discharges. Bring a wider implosion and a pitched tail into the flash."""
    dry=arrival()
    rng=np.random.default_rng(2602872)
    t=np.arange(len(dry))/rate-1
    u=np.maximum(t,0)
    rise=np.clip(t+1,0,1)
    wave=lambda phase:np.sin(2*np.pi*phase)
    # A narrowing, two-octave power build. The sub stays centred for mono playback.
    swell=rise**3*np.clip(-t/.024,0,1)
    sub=wave(41*u+2.36*(1-np.exp(-38*u)))
    pulse=np.tanh(1.68*(sub+.39*wave(82*u+4.72*(1-np.exp(-38*u)))))
    weight=.13*pulse*np.exp(-5.8*u)
    layers=np.empty_like(dry)
    duck=np.interp(t,[-1,.13,.278,.63,1.43],[1,1,.22,.14,0])
    for i,sign in enumerate((-1,1)):
        base=56*rise+51*rise**4+sign*5.3*(1-rise)**2
        coil=wave(base)+.39*wave(base*3.015)+.25*wave(base*6.03)
        surge=.055*swell*coil
        air=sosfilt(butter(2,[260,4100],btype="bandpass",fs=rate,output="sos"),rng.normal(size=len(t)))
        jet=.22*air*np.exp(-11*u)*np.minimum(1,u*480)
        echo=np.zeros_like(t)
        for delay,gain in ((.038,.28),(.088,.18),(.162,.12)):
            d=ix(delay+sign*.005)
            echo[d:]+=gain*dry[:-d,1-i]
        # A ring of metal in the space between the discharge and the unit call.
        tail=sum(wave(h*(u+.031*(1-np.exp(-39*u))))/j
                 for j,h in enumerate((146.83,220,294,440,587),1))
        layers[:,i]=surge+weight+jet+echo+.044*tail*np.exp(-3.9*u)
    revised=dry+layers*duck[:,None]
    level=lambda a:np.sqrt(np.mean(a.astype('d')**2))
    # Match the revised sound to the first preview before the requested +20% gain.
    revised*=1.20*level(dry)/level(revised)
    assert abs(level(revised)/level(dry)-1.20)<1e-5
    return revised.astype('f')

def apply(bus,enhanced=False):
    effect=cinematic() if enhanced else arrival()
    part=bus[ix(begin):ix(begin)+len(effect)]
    # The printed radio remains on its own bus. Only headroom above the knee is compressed.
    y=part+effect
    knee=.63
    part[:]=np.where(np.abs(y)<knee,y,np.sign(y)*(knee+.068*np.tanh((np.abs(y)-knee)/.068)))

if __name__=='__main__':
    work=Path(__file__).resolve().parents[1]/'work/cut26'
    ref=wavfile.read(work/'three-mix.wav',mmap=True)[1][:ix(128)].astype('f')/32767
    apply(ref)
    wavfile.write(work/'teleport-test.wav',rate,ref[ix(114):])
    wavfile.write(work/'teleport-stem.wav',rate,arrival())
