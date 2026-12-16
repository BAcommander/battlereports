"""Compose a 72 bpm score, layer the action cues and build sentence captions."""
from pathlib import Path
import csv, json, re
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt

sr=24000
N=sr*300
rng=np.random.default_rng(41)
def time(d):return np.arange(round(d*sr))/sr
def put(dest,t,s):
    i=round(sr*t)
    n=min(len(s),N-i)
    if n>0:dest[i:i+n]+=s[:n]
def wave(x):return np.sin(x*np.pi*2)
def noise(t,hz):
    s=sosfilt(butter(2,hz,fs=sr,output="sos"),rng.normal(size=len(t)))
    return s/s.std()
def stamp(t):
    z=round(1000*t)
    return f"00:{z//60000:02}:{z//1000%60:02},{z%1000:03}"
rows=list(csv.DictReader(open("timeline.tsv",encoding="utf8"),delimiter="|"))
spoken=np.zeros(N,"f")
score=np.zeros_like(spoken)
subs=[]
fx=np.zeros_like(score)
for r in rows:
    at=int(r["sec"])
    rate,s=wavfile.read(f"work/v{at}.wav")
    assert rate==sr
    s=s/np.maximum(.001,np.sqrt(np.mean(s**2)))*.119
    start=at+(.95 if at==0 else .5)
    put(spoken,start,s)
    phrases=re.split(r"(?<=[.!?]) ",r["narration"])
    caps=[]
    for part in phrases:
        while len(part)>82:
            cut=part.rfind(", ",26,81)+1 or part.rfind(" ",0,76)
            caps.append(part[:cut])
            part=part[cut:].strip()
        if caps and len(caps[-1])+len(part)<59:caps[-1]+=" "+part
        else:caps.append(part)
    weights=[len(p)+7 for p in caps]
    edges=[0]
    rms=np.mean(s[:len(s)//240*240].reshape(-1,240)**2,axis=1)
    for frac in np.cumsum(weights)[:-1]/sum(weights):
        goal=int(frac*len(rms))
        idx=np.arange(max(edges[-1]+60,goal-65),min(len(rms)-60,goal+65))
        edges.append(int(idx[np.argmin(rms[idx]*4+((idx-goal)/260)**2*.02)]))
    edges.append(len(rms)+17)
    for a,b,caption in zip(edges,edges[1:],caps):subs.append([round(start+a/100-.08,2),round(start+b/100-.08,2),caption])
    t=time(2.7)
    put(fx,at,(wave(47*t-1.8*np.exp(-t*19))+.26*noise(t,170))*np.exp(-t*2.6)*.14)
    if at:
        t=time(.97)
        put(fx,at-.71,noise(t,1800)*np.sin(t*np.pi/.97)**4*.012)
json.dump(subs,open("work/subs.json","w"))
Path("review/Replay.srt").write_text("\n".join(f"{i+1}\n{stamp(a)} --> {stamp(b)}\n{s}\n" for i,(a,b,s) in enumerate(subs)),encoding="utf8")
for moment in [62,82,87.6,94.8,117.7,127.3,140,165.7,176.2,186,198.6,211,222,244.3,257.7,276,280]:
    t=time(1.9)
    put(fx,moment,(noise(t,350)+wave(64*t-3*np.exp(-t*27)))*np.exp(-5*t)*.087)
    put(fx,moment,noise(t,2900)*np.exp(-13*t)*.033)
beat=5/6
def hz(m):return 440*2**((m-69)/12)
def bell(at,m,gain):
    t=time(5)
    p=hz(m)*t
    put(score,at,sum(wave(k*p)*np.exp(-t*k*.67)/k for k in [1,2.006,3.01,4.17,5.46])*(1-np.exp(-40*t))*gain)
for bar in range(45):
    at=bar*8*beat
    root=[38,38,34,36,38,41,39,33][bar%8] if bar<42 else [34,36,38][bar-42]
    third=3 if root in (38,33) else 4
    t=time(10)
    env=np.sin(np.pi*t/10)**1.4
    for note,g in [(root-12,.029),(root,.025),(root+7,.013),(root+12+third,.010),(root+19,.009)]:
        f=hz(note)
        p=f*t+.026*wave(4.8*t)
        tone=sum((wave(p*k)+wave(p*k*1.003+.34)+wave(p*k*.997))/3/k**1.46 for k in range(1,9))
        put(score,at,env*g*tone)
    if bar%2==0 or bar>=40:bell(at,root+19,.023)
    if bar%4==1:bell(at+beat*3,root+24,.015)
    if bar>=5 and bar<42:
        for b in range(8):
            t=time(1.12)
            f=hz(root+[0,7,12,7,0,12,7,12][b])
            put(score,at+beat*b,(wave(f*t)+.44*wave(2*f*t)+.21*wave(3*f*t))*np.exp(-5*t)*(1-np.exp(-52*t))*.022)
            if b in ([0,3,4,6] if bar in [12,13,18,19,24,27,31,33,36,39,40,41] else [0,4]):
                put(score,at+beat*b,(wave(55*t-1.1*np.exp(-38*t))+.22*noise(t,540))*np.exp(-5*t)*.077)
for at,n in [(0,50),(4,57),(7,53),(145,53),(148,50),(183,45),(283,50),(286,57),(290,62),(294,53),(295,50)]:
    bell(at,n,.036)
def trail(x,dt,g):
    copy=np.zeros_like(x)
    put(copy,dt,x*g)
    return copy
wet=score+fx
mix=[]
for dt in [.233,.367]:
    side=spoken+wet+trail(wet,dt,.29)+trail(wet,dt*2.17,.19)+trail(spoken,dt*.2,.054)
    side[-sr*4:]*=np.linspace(1,0,sr*4)
    mix.append(np.tanh(side*1.32))
wavfile.write("work/mix.wav",sr,(np.array(mix).T*31200).astype("int16"))
