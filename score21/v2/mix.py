"""The room and the album print. All stems stay on the 48 kHz picture clock."""
from stage import *
from master import env,write,limit

# level, HP, stereo width, room send, body EQ, presence shelf
desks={
    'Brass':(-.1,55,1.07,.22,-1.1,.35),
    'Strings':(.25,45,1.12,.22,-1.2,2.3),
    'Choir':(.85,88,1.1,.46,-.85,.85),
    'Battery':(2.56,32,1.13,.21,-.78,.8),
    'Engine':(1.4,24,1.21,.19,-1.35,.58),
    'Impacts':(1.53,24,1.15,.23,-.6,-.35),
    'Harp':(.62,68,1.15,.34,-1,.23)
}

def room(seed):
    rng=np.random.default_rng(seed)
    t=clock(4.33)
    noise=rng.standard_normal(len(t)).astype('f')
    response=sum(g*filt(noise,f)*np.exp(-d*t) for g,f,d in [(.93,9600,3.74),(.94,4200,2.17),(1.24,1400,1.81)])
    response=filt(response,164,'highpass')*np.clip((t-.034)/.053,0,1)
    response/=np.sqrt(np.sum(response**2))
    for s,g in [(.019,.36),(.031,-.26),(.048,.28),(.069,-.17),(.102,.11),(.141,.082)]:
        response[count(s+rng.uniform(-.003,.003))]+=g
    return response

def stage_mix():
    mix=np.zeros((count(600),2),'f')
    roomfeed=np.zeros_like(mix)
    for k,(gain,hp,width,send,body,air) in desks.items():
        r,y=wavfile.read(tmp/(k+'.wav'),mmap=True)
        assert y.shape==mix.shape and r==sr
        y=filt(y,hp,'highpass')
        y+=(filt(y,507)-filt(y,176))*(db(body)-1)
        y+=filt(y,3200,'highpass')*(db(air)-1)
        # Cut low mid build-up in the centre and preserve the source positions.
        side=(y[:,0]-y[:,1])*.5*(width-1)
        y[:,0]+=side
        y[:,1]-=side
        y*=db(gain)
        if k=='Battery':y=.53*np.tanh(y*2.07)
        if k=='Choir':env(y,[(0,0),(6,1),(17,1),(20,-1),(32,0),(154,0),(155,1.5),(168,1.5),(169,0),(284,1),(304,1.5),(316,1),(330,0),(580,0),(583,1.5),(593,1.7),(599,0)])
        if k=='Strings':env(y,[(0,0),(33,0),(46,1.1),(58,1.1),(59,0),(397,0),(400,1.4),(406,0),(521,1),(548,2),(565,2),(568,0)])
        mix+=y
        roomfeed+=y*send
        print(k,flush=True)
    mid=roomfeed.mean(axis=1)
    for i in (0,1):
        mix[:,i]+=oaconvolve(.69*roomfeed[:,i]+.31*mid,room(221+i))[:len(mid)]
    # Centre sub bass. Add some upper partials which will translate on phones.
    low=filt(mix,108)
    mix-=low
    center=(low[:,0]+low[:,1])*.5
    mix+=(.85*center+.044*np.tanh(center*4.3+.44)-.044*np.tanh(.44))[:,None].astype('f')
    return filt(mix,24,'highpass')

def bell(y,hz,q,g):
    # Peaking EQ with a zero at the same frequency as the pole.
    w=2*math.pi*hz/sr
    a=math.sin(w)/(2*q)
    v=10**(g/40)
    c=-2*math.cos(w)
    sos=np.array([[1+a*v,c,1-a*v,1+a/v,c,1-a/v]],'f')/(1+a/v)
    return sosfilt(sos,y,axis=0)

def master(y):
    y=bell(y,49,.72,3.9)
    y=bell(y,296,.76,-2.2)
    y=bell(y,706,.9,-2.25)
    y=bell(y,2790,.94,1.12)
    side=(y[:,0]-y[:,1])*.5
    y[:,0]-=side*.27
    y[:,1]+=side*.27
    blocks=y.reshape(-1,480,2)
    avg=np.sqrt(uniform_filter1d(np.mean(blocks**2,axis=(1,2)),74).clip(1e-9))
    trim=uniform_filter1d(np.clip((-21-20*np.log10(avg))*.55,-8,5.8),69)
    env(y,list(zip(np.arange(len(trim))*.01,trim)))
    env(y,[(0,.3),(4,.3),(5.5,-1),(5.95,-1.1),(6,.4),(12,.3),(26,-.3),(45,0),(46,1),
           (59,.2),(97,-.2),(98.84,-.9),(98.91,.56),(103,0),(111,-1.6),(112,.56),(124,-1.13),(129.4,-.36),(129.5,.59),(155,0),(155.5,.53),(162,.21),
           (186,0),(187.7,-1.5),(194,-1.5),(195,0),(201,0),(202,-1.63),(207.4,-1.8),(208,0),
           (223,0),(228,-1.4),(232,-.82),(241,0),(241.87,-1.8),(246.89,-1.8),(247.25,0),(262,0),(263,-1.8),(270,-.4),
           (279.3,0),(280.02,-2),(283.6,-2),(284.1,-.75),(284.25,.69),(291,0),(303,.5),
           (305.5,0),(305.84,-2),(309.8,-1.4),(311.93,-8),(312.49,-23),(313.4,-47),(313.52,-47),
           (313.585,.83),(314.6,.52),(319,0),(342,0),(342.89,-1.5),(349,-1.5),(350,0),(365,.35),(367,-.3),
           (418,0),(431,.45),(438,.45),(443,-.35),(466,0),(478,0),(479,-.64),(485,0),(498,-1),(504,0),
           (512,0),(513.5,-1.8),(517.73,-2.6),(518.09,.44),(521.25,.14),(523,-.67),(535,-.56),(544,.02),
           (563,.1),(568,.15),(582,0),(583,.4),(596.35,.61),(599,.3),(600,0)])
    y*=db(-17.81)/level(y)
    y[:]=1.09*np.tanh(y/1.09)
    gate(y,.006,1.45)
    limit(y,.76)
    print('Peak',abs(y).max(),'RMS',20*np.log10(level(y)),flush=True)
    write(tmp/'album.wav',y)
    return y

if __name__=='__main__':
    if '--remaster' in sys.argv:
        y=wavfile.read(tmp/'room.wav')[1]
    else:
        y=stage_mix()
        wavfile.write(tmp/'room.wav',sr,y)
    master(y)
