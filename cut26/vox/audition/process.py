"""Local performances, character effects and 48 kHz stereo masters. No game audio is used here."""
from takes import cast, take_path, work, slots, words, chosen, np, wavfile
import subprocess
from scipy.signal import butter, sosfilt, lfilter, fftconvolve, resample_poly, resample, iirpeak
from scipy.ndimage import uniform_filter1d, maximum_filter1d

SR = 48000
tau = 2*np.pi
def n(t): return int(round(SR*t))
def time(x): return np.arange(len(x))/SR
def db(g): return 10**(g/20)
def rms(x): return np.sqrt(np.mean(x**2)+1e-12)
def norm(x): return x/rms(x)
def f(x,hz,kind='lowpass',order=2):
    return sosfilt(butter(order,hz,btype=kind,fs=SR,output='sos'),x,axis=0)
def bp(x,lo,hi): return f(f(x,lo,'highpass'),hi)
def bell(y,hz,q,g):
    w=tau*hz/SR
    a=np.sin(w)/(2*q)
    A=db(g/2)
    return lfilter([1+a*A,-2*np.cos(w),1-a*A],[1+a/A,-2*np.cos(w),1-a/A],y,axis=0)
def fade(x,attack,release):
    y=x.copy()
    for part,length in ((y,n(attack)),(y[::-1],n(release))):
        k=min(len(y),length)
        part[:k]*=np.sin(np.linspace(0,np.pi/2,k)).reshape((k,)+(1,)*(x.ndim-1))**2
    return y
def delay(x,d):
    y=np.zeros_like(x)
    i=n(d)
    if i<len(x): y[i:]=x[:len(x)-i]
    return y
def avg(x,width): return uniform_filter1d(x,n(width),mode='nearest')
def envelope(x,width=.025): return np.maximum(0,avg(x*x,width))**.5

def loud(x):
    # Short-clip, ungated K-weighted loudness. Meter the full available cue on each print.
    y=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],
        [1,-1.69065929318241,.73248077421585],x,axis=0)
    y=lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],y,axis=0)
    return -.691+10*np.log10(np.sum(np.mean(y*y,axis=0))+1e-10)

def limit(x,peak=.71):
    gain=np.minimum(1,peak/np.maximum(1.e-6,maximum_filter1d(np.max(abs(x),axis=1),n(.042))))
    return x*avg(gain,.022)[:,None]

def master(x,lu=-15.1):
    for _ in range(3): x=limit(x*db(lu-loud(x)))
    return x

def warp(x,pitch=0,speed=1):
    # Vary the actual tape speed for the main formants and recover the tempo independently.
    p=2**(pitch/12)
    y=resample(x,round(len(x)/p))
    if abs(speed/p-1)<.018:return y
    out=subprocess.check_output(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','pipe:0',
        '-af',f'atempo={speed/p:.7f}','-f','f32le','pipe:1'],input=y.astype('<f4').tobytes())
    return np.frombuffer(out,'<f4').astype(float)

def fit(x,length):
    y=np.zeros(length)
    y[:min(length,len(x))]=x[:length]
    return y

def peak(x,hz,q=8):return lfilter(*iirpeak(hz,q,fs=SR),x)

def room(x,seed,rt,colour,early):
    """A different resonant space for each speaker. Stereo diffuse tail behind discrete reflections."""
    rng=np.random.default_rng(seed)
    y=np.zeros((len(x),2))
    t=np.arange(n(rt+.08))/SR
    for side in [0,1]:
        impulse=bp(rng.normal(size=len(t)),155,colour)*np.exp(-6.9*t/rt)*np.clip((t-.021)/.04,0,1)
        impulse/=np.linalg.norm(impulse)
        for j,d in enumerate(early):
            impulse[n(d+.003*(side*2-1)*(-1)**j)]+=.82*.81**j
        y[:,side]=fftconvolve(x,impulse)[:len(x)]
    return norm(y)

def metal(x,freqs):
    return norm(sum(peak(x,hz,q)*level for hz,q,level in freqs))

def noise(rng,t,a,b):
    return norm(bp(rng.standard_normal(len(t)),a,b))

def switch(rng,t,brit=.7):
    """Short relay opening and closing against an unsteady receiver floor."""
    h=noise(rng,t,1350,6500)
    click=noise(rng,t,460,2900)
    return brit*(h*(np.exp(-t*63)+.77*np.exp(-(t[-1]-t)*90))+
                 click*(np.exp(-t*170)+.7*np.exp(-np.abs(t-t[-1]+.044)*195)))

def radio(x,lo,hi,gain):
    y=bp(x,lo,hi)
    return norm(bp(np.tanh(norm(y)*gain),lo,hi))

def dry_take(c):
    r=c['id']
    index=chosen[r]
    hz,x=wavfile.read(take_path(c,index))
    assert hz==24000
    x=resample_poly(x.astype(float),2,1)
    a=np.flatnonzero(abs(x)>.0019)
    x=fade(x[max(a[0]-n(.016),0):a[-1]+n(.027)],.005,.011)
    # Shape silence, leaving all the consonants and words in place.
    if r=='R007':
        split=n(.467)
        x=np.r_[fade(x[:split],.002,.005),np.zeros(n(.111)),fade(x[split:],.005,.002)]
    if r=='R015':
        x=np.r_[fade(x[:n(.912)],.002,.006),fade(x[n(1.032):],.006,.002)]
    return x

# Target vocal performance in seconds, semitone shift and open-channel lead.
settings={'R006':(1.348,-2.2,.059),'R007':(1.798,-5.6,.047),
          'R012':(1.361,-1.35,.047),'R014':(1.326,-3.7,.058),
          'R015':(2.010,-2.65,.047),'R021':(1.071,-2.8,.053)}

def print_take(c):
    r=c['id']
    horizon=n(slots[r]['end']-slots[r]['start'])
    rng=np.random.default_rng(int(r[1:])+2600)
    t=np.arange(horizon)/SR
    target,pitch,lead=settings[r]
    raw=dry_take(c)
    clean=warp(raw,0,len(raw)/n(target))
    dry=master(np.repeat(delay(fit(clean,horizon),lead)[:,None],2,axis=1))
    def read(shift):
        z=warp(raw,shift,len(raw)/n(target))
        if len(z)>horizon-n(lead+.082):z=resample(z,n(target))
        return delay(fit(fade(z,.004,.009),horizon),lead)
    x=norm(bp(read(pitch),72,10000))
    # Parallel upward compression for quiet syllables and the consonants at the end of a call.
    x*=np.clip((.07+envelope(x,.041))**(-.54),.54,3.15)
    x=norm(bell(bell(x,2600,.91,5.7),390,.93,-2.4))
    leadvox=norm(np.tanh(.73*x))
    edge=radio(x,730,5550,1.12)
    env=np.clip(envelope(leadvox),0,1.5)
    stereo=np.zeros((len(t),2))
    def space(z,level,rt,tone,echo):
        stereo[:]+=level*room(z,int(r[1:]),rt,tone,echo)
    def double(shift,gain,d1,d2,hi=2900):
        z=norm(bp(read(shift),94,hi))
        stereo[:,0]+=gain*delay(z,d1)
        stereo[:,1]+=gain*delay(z,d2)
    if r=='R006':
        # Iron sarcophagus. A low pilot beneath the armoured grille, steel-panel ring and servo.
        sub=norm(bp(read(-8.4),60,940))
        panels=metal(x,[(118,12,1.1),(211,12,.53),(528,17,.46),(1182,24,.42)])
        carrier=np.sin(tau*(27*t+.088*np.sin(tau*2.2*t)))
        shell=radio(x+.49*sub+.37*panels,92,4100,1.72)
        y=.47*leadvox+.62*shell+.35*edge+.33*sub+.24*panels+.54*shell*carrier
        y+=.18*env*np.sin(tau*(61*t+.2*np.sin(13*t)))+.17*switch(rng,t)
        y+=.22*np.exp(-17*t)*np.sin(tau*(73*t+4*(1-np.exp(-29*t))))
        space(shell+.46*sub,.35,.82,2770,[.027,.051,.078])
        double(-3.0,.15,.017,.032)
    elif r=='R007':
        # Sealed helmet. Overdriven centre, tight asymmetric taps and a lower second suit.
        grill=radio(x,267,4420,1.82)
        body=norm(bp(leadvox,98,900))
        rasp=norm(bp(np.tanh(1.95*x+.16)-.158,970,4700))
        y=.48*leadvox+.72*grill+.2*body+.20*rasp+.28*switch(rng,t)
        y+=.13*delay(grill,.018)-.095*delay(grill,.011)
        y+=.15*grill*np.sin(tau*39*t)
        double(-8.5,.29,.022,.038,1990)
        space(grill,.18,.28,3590,[.012,.029,.041])
    elif r=='R012':
        # The Guard move in formation. Helm vox at centre, a fifth and an octave in the vault.
        grill=radio(x,191,5540,1.00)
        y=.68*leadvox+.43*grill+.15*edge+.115*switch(rng,t)
        y+=.08*noise(rng,t,1450,6400)*np.exp(-((t-.24)/.23)**2)
        double(-2.4,.23,.026,.036)
        double(pitch+7,.236,.054,.035,3280)
        double(pitch+12,.106,.061,.080,4910)
        space(bp(leadvox,200,4800),.58,1.31,5400,[.026,.052,.094,.128])
    elif r=='R014':
        # Living metal. Follow the real syllables with a bank of rigid harmonic carriers.
        machine=np.zeros(len(t))
        phase=104*t-.018*np.sin(tau*1.3*t)
        carrier=sum(np.sin(tau*phase*j+.77*j*j)*j**(-.47) for j in range(1,53))
        bands=np.geomspace(82,5780,22)
        for lo,hi in zip(bands,bands[1:]):
            a=bp(x,lo,hi)
            synth=norm(bp(carrier,lo,hi))
            machine+=envelope(a,.014)*synth
        machine=norm(machine)
        metallic=leadvox*(np.sin(tau*49*t)+.42*np.sin(tau*87.3*t))
        y=.58*leadvox+.51*machine+.34*metallic+.21*edge
        y+=.2*metal(x,[(363,18,1),(754,28,.85),(2110,31,.81)])
        y+=.085*switch(rng,t)
        for sign in (-1,1):
            stereo[:,(sign+1)//2]=.18*delay(f(machine,3410),.02+.006*sign)
        space(machine,.22,.51,3250,[.039,.076,.14])
    elif r=='R015':
        # Crozius sermon. A saturated brass horn and answering voices in a stone hall.
        horn=radio(x,165,3960,1.73)
        rough=norm(np.tanh(1.7*x)*(.78+.36*np.sin(tau*31*t)))
        y=.43*leadvox+.45*horn+.29*edge+.38*rough+.18*switch(rng,t)
        y+=.23*radio(x,170,3900,2.55)*np.sin(tau*29*t)
        y*=np.interp(t,[0,.65,1.1,1.76,2.16],[1.08,.95,1.13,1.49,1.26])
        double(-7.5,.39,.031,.048,2210)
        double(-.75,.245,.061,.048,3700)
        space(horn+.38*leadvox,.54,1.43,4050,[.047,.063,.102,.139])
    else:
        # Open motorcycle channel. A rising engine fundamental, breath, grit and relay cutoff.
        grill=radio(x,285,4370,1.8)
        phase=53*t+24*t*t+1.4*np.sin(4.2*t)
        engine=np.tanh(sum(np.sin(tau*phase*j+.23*j)/j**.59 for j in range(1,8)))
        y=.43*leadvox+.72*grill+.26*edge+.31*switch(rng,t)
        y+=.21*engine*(1-.46*env)+.077*noise(rng,t,343,3450)*(.9+.38*np.sin(14*t))
        y+=.102*np.sin(tau*1590*t)*np.exp(-((t-t[-1]+.053)/.014)**2)
        double(-4.4,.15,.019,.011)
        space(grill,.115,.23,3300,[.013,.034])
    stereo+=y[:,None]
    wet=master(fade(f(stereo,52,'highpass'),.007,.073))
    assert len(wet)==len(dry)==horizon and np.isfinite(wet).all()
    print(r,words(r),len(wet)/SR,'s',round(loud(wet),1),'LU',round(np.max(abs(wet)),3))
    return wet,dry

def render():
    collection=[]
    for c in cast:
        wet,dry=print_take(c)
        collection.extend([wet,np.zeros((n(.45),2))])
        for key,y in [('grim',wet),('dry',dry)]:wavfile.write(work/f"{c['id']}-{key}.wav",SR,y.astype('f'))
    wavfile.write(work/'reel.wav',SR,np.vstack(collection).astype('f'))

if __name__=='__main__':
    render()
