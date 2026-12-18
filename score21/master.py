"""Stereo concert hall, separate sends, cue dynamics and release prints."""
from ensemble import *
from scipy.signal import fftconvolve
def hall(seed):
    rng=np.random.default_rng(seed)
    t=clock(3.8)
    y=rng.standard_normal(len(t)).astype('f')*np.exp(-2.32*t)
    y=filt(y,5900)+1.13*filt(y,1850)+.83*filt(y,730)
    y=filt(y,155,'highpass')
    y[:count(.028)]=0
    y/=np.sqrt(np.sum(y*y))
    for d,g in zip([.033,.047,.065,.078,.112],[.24,.19,-.18,.12,.08]):
        y[count(d+rng.uniform(-.002,.002))]+=g
    return y
def reverberate(buses):
    mix=np.zeros_like(buses['Drums'])
    sends=np.zeros_like(mix)
    for k,y in buses.items():
        mix+=y
        sends+=y*dict(Choir=.71,Orchestra=.53,Drums=.31,Machine=.32)[k]
    mid=sends.mean(axis=1)
    for j in range(2):
        inp=sends[:,j]*.67+mid*.33
        z=oaconvolve(inp,hall(147+j))[:len(mid)]
        mix[:,j]+=z
    return mix
def env(y,keys):
    for j in range(0,len(y),sr*8):
        block=y[j:j+sr*8]
        x=np.arange(j,j+len(block))/sr
        block*=10**(np.interp(x,*zip(*keys))[:,None]/20)
def limit(y,peak=.77):
    n=sr//100
    blocks=y.reshape(-1,n,2)
    pk=np.max(abs(blocks),axis=(1,2))
    bound=uniform_filter1d(np.minimum(1,peak/maximum_filter1d(pk+.000001,11)),7)
    for j in range(0,len(blocks),500):
        b=blocks[j:j+500];i=j+np.arange(len(b)*n)/n
        b*=np.interp(i,np.arange(len(bound)),bound).reshape(-1,n,1)
    return y
def write(path,z):
    wavfile.write(path,sr,(32767*z.clip(-.999,.999)).astype('<i2'))
def mix(s,final=False):
    for k,y in s.buses.items():
        print(k,round(20*np.log10(level(y)),1),round(float(abs(y).max()),2),flush=True)
        if final:wavfile.write(work/(k+'.wav'),sr,y)
    y=reverberate(s.buses)
    y=filt(y,29,'highpass')
    # Local soft compression. Leave composed pauses intact.
    blocks=y.reshape(-1,sr//100,2)
    avg=np.sqrt(uniform_filter1d(np.mean(blocks**2,axis=(1,2)),60).clip(1e-9))
    gain=uniform_filter1d(np.clip((-21-20*np.log10(avg))*.44,-9,3),78)
    env(y,list(zip(np.arange(len(gain))*.01,gain)))
    y*=db(-19)/level(y)
    gate(y,.035,2.5 if final else 1.3)
    if final:
        env(y,[(0,0),(188.7,0),(189.5,-4),(194,-4),(195,0),(201,0),(202,-5),(207.5,-5),(208.1,0),(241,0),(241.8,-4),(247,-4),(248,0),(279.2,0),(280,-3),(284,-3),(284.5,0),(305,0),(305.7,-5),(310,-6),(312.3,-21),(313.35,-36),(313.53,-36),(313.59,0),(342.1,0),(342.8,-5),(350,-5),(351,0),(544,-1),(545,-6),(566,-6),(568,0),(596,0),(598.97,-22),(599,-80),(600,-80)])
    limit(y)
    write(work/('full.wav' if final else 'sketch.wav'),y)
    print('Mix',len(y)/sr,round(20*np.log10(level(y)),1),flush=True)
