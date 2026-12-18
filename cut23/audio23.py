"""Offline monitoring mixes. Only the original Sixth Point album feeds the music bus."""
from script23 import *
import subprocess
import numpy as np
from scipy.io import wavfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(repo/'cut22'))
import session as s, mix22 as mix

events=load(here/'timeline.json')
mix.lines=[(r['in23'],r['out23'],r['text']) for r in events]
# Leave room for revised speech at the old breaks.
mix.spotlights=[(a,b,g) for a,b,g in mix.spotlights
                if not any(x<b-.035 and y>a+.035 for x,y,_ in mix.lines)]
def stretch(y,rate,tempo):
    ch=1 if y.ndim==1 else 2
    cmd=['ffmpeg','-v','error','-filter_threads','1','-f','f32le','-ar',str(rate),'-ac',str(ch),'-i','pipe:0',
         '-af',f'atempo={tempo:.7f},aresample=48000','-f','f32le','pipe:1']
    data=subprocess.run(cmd,input=y.astype('<f4').tobytes(),capture_output=True,check=True).stdout
    z=np.frombuffer(data,dtype='<f4').copy()
    return z if ch==1 else z.reshape(-1,2)
def speech(r,mode):
    male=mode=='voice'
    k=r['id']
    _,y=wavfile.read(work/mode/(k+'.wav'))
    rate=22450 if male else 24000
    dur=r['out23']-r['in23']
    pace=max(.93,len(y)/rate/(dur-.018))
    z=stretch(np.pad(y,(0,720)),rate,pace)
    # Discard trailing silence only, after overlap-add.
    tail=np.flatnonzero(abs(z)>.002)[-1]
    assert tail<s.count(dur+.024),(k,tail/s.sr,dur)
    z=z[:min(s.count(dur+.024),tail+s.count(.044))]
    z=s.filt(z,70,'highpass')
    if male:
        core=s.filt(s.filt(s.unit(z),95,'highpass'),1470)
        z=s.unit(z)+.17*s.filt(np.tanh(core*3.7),3800)
        z=s.bell(s.bell(z,155,.75,1.55),435,.81,-1.35)
    z=s.bell(z,2220,.9,1.64)
    z=np.tanh(s.unit(z)*.241)*.65
    z*=min(s.db(-17.67)/s.level(z),.755/np.max(abs(z)))
    return r['in23'],z
def voice(mode):
    takes=load(work/(mode+'.json'))
    narr=[r for r in events if r['kind']=='Narration']
    assert all(takes[r['id']][2]==words[r['id']]==r['text'] for r in narr)
    bus=s.blank()
    with ThreadPoolExecutor(6) as pool:
        for start,z in pool.map(lambda r:speech(r,mode),narr):
            s.position(bus,start,z,0,0,.003,.019)
            room=s.filt(z,3600)
            for j,dt in enumerate((.031,.043,.074,.095,.13,.177)):
                s.position(bus,start+dt,room,-25.5-j*1.54,.85*(-1)**j,.006,.026)
    print(mode,len(narr),'verified',flush=True)
    return bus
def shared():
    bed=s.keep('Table')+s.load_track('Effects')
    radio=s.load_track('Radio')
    for r in events:
        if r['kind']!='Radio':continue
        y=s.portion(radio,r['start']-.035,r['end']+.08).copy()
        assert s.level(y)>.002
        if r['speed']>1.01:y=stretch(y,48000,r['speed'])
        s.position(bed,r['in23']-.033,y,0,0,.009,.05)
    # Underline the word Death. Short falling note, with an audible second harmonic.
    t=s.clock(1.12)
    phase=39*t+4.98*(1-np.exp(-10*t))
    hit=(s.sin(phase)+.27*s.sin(2*phase))*np.exp(-3.1*t)
    s.position(bed,4.78,hit,-16.1,0,.03,.38)
    return bed
def master(k,bus):
    y=.98*np.tanh(s.filt(bus,25,'highpass')*1.07)
    s.limit(y,.698)
    print(k,round(20*np.log10(s.level(y)),2),flush=True)
    s.write(work/(k+'.wav'),y)
def build():
    common=shared()
    album=s.pcm(s.w22/'album.wav')
    score=mix.bed(album,True)
    s.env(score[:s.count(6)],[(0,0),(2.28,0),(2.87,-3.8),(4.58,-4.3),(5.39,0)])
    full=common+score
    del score
    for mode,k in [('voice','master'),('alternate','female')]:
        master(k,full+voice(mode))
    del full
    master('backing',common+mix.bed(album,False))
if __name__=='__main__':build()
