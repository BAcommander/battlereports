"""Mix John's local audio sources directly against the Cut 05 clock at 48 kHz."""
import csv,json,os,subprocess,sys,textwrap,wave
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,resample_poly,sosfilt
from scipy.ndimage import uniform_filter1d,maximum_filter1d
from timeline import previous,original,take_path, root,work,rows,out,duration,tc,slots,captions_at
from soundtrack import music,air,events
from timeline import calls,comms,spoken,live

sr=48000
size=sr*duration
base=Path(os.environ.get('DOW4_SOUNDS',r'G:\AI\dow4 sounds'))
with (base/'_extracted_files.csv').open(encoding='utf-8-sig',newline='') as index:
    files=list(csv.DictReader(index))
wanted={item[2] for item in music+air}|{item[1] for item in events(calls)}|{v[2] for v in comms.values()}
paths={}
for r in files:
    if r['clip'] in wanted:
        path=base/r['file']
        assert path.stat().st_size==int(r['bytes']),path
        assert r['clip'] not in paths,r['clip']
        paths[r['clip']]=path
if wanted-paths.keys():raise ValueError(sorted(wanted-paths.keys()))
print(len(paths),'matched local clips',flush=True)
def db(v):return 10**(v/20)
def level(x):return np.sqrt(np.mean(x*x)+1e-12)
def clean(y,cut,kind='highpass'):
    filt=butter(2,cut,btype=kind,fs=sr,output='sos').astype('f')
    return sosfilt(filt,y,axis=0)
def read(name,start=0,length=None):
    with wave.open(str(paths[name]),'rb') as w:
        hz=w.getframerate()
        assert w.getsampwidth()==2
        w.setpos(round(hz*start))
        count=round(hz*length) if length else w.getnframes()
        y=np.frombuffer(w.readframes(count),'<i2').astype('f').reshape(-1,w.getnchannels())/32768
        if hz!=sr:y=resample_poly(y,sr,hz,axis=0)
    if not len(y) or np.max(abs(y))<.0001:raise ValueError(name)
    return y
def scale(y,gain,peak=.95):
    return y*min(db(gain)/level(y),peak/np.max(abs(y)))
def place(audio,t,y,pan=0,attack=.006,release=.048):
    start=round(sr*t)
    y=y[:size-start].copy()
    if y.ndim==1:y=y[:,None]
    for a,reverse in [(attack,False),(release,True)]:
        k=min(round(sr*a),len(y))
        if k:
            (y[::-1] if reverse else y)[:k]*=np.sin(np.linspace(0,np.pi/2,k,dtype='f'))[:,None]
    for j in (0,1):
        audio[start:start+len(y),j]+=y[:,j%y.shape[1]]*np.sqrt(1+pan*(2*j-1))
def tail(audio,gain):
    audio[-sr*2:]*=np.linspace(1,0,sr*2,dtype='f')[:,None]
    audio[:sr//12]*=np.linspace(0,1,sr//12,dtype='f')[:,None]
    # Linked stereo limiter with short look-ahead. Save as 16-bit PCM in small blocks.
    blocks=audio.reshape(-1,480,2)
    peaks=np.max(np.abs(blocks),axis=(1,2))*gain
    ctrl=np.minimum(1,.71/np.maximum(.001,maximum_filter1d(peaks,15)))
    ctrl=uniform_filter1d(ctrl,9)
    for j in range(0,len(blocks),1000):
        b=blocks[j:j+1000]
        idx=j+np.arange(len(b)*480)/480
        b*=np.interp(idx,np.arange(len(ctrl)),ctrl).astype('f').reshape(-1,480,1)*gain
    return np.rint(np.clip(audio,-.99,.99)*32767).astype('<i2')
def stamp(t):
    ms=round(t*1000)
    return tc(ms//1000)+f',{ms%1000:03}'
def captions():
    blocks=[]
    for row in rows:
        for a,b,line in captions_at(row):
            cap='\n'.join(textwrap.wrap(' '.join(spoken(line).split()),50))
            blocks.append(f"{len(blocks)+1}\n{stamp(row['sec']+a)} --> {stamp(row['sec']+b)}\n{cap}\n")
    (out/'Blood-Angels-vs-Necrons-Cut05.srt').write_text('\n'.join(blocks),encoding='utf8')
    print(len(blocks),'timed lines',flush=True)

def make_bed():
    bed=np.zeros((size,2),'f')
    for a,b,name,offset,gain,up,down in music+air:
        y=read(name,offset,b-a)
        assert abs(len(y)/sr-(b-a))<.05,name
        place(bed,a,scale(clean(y,38),gain,.63),attack=up,release=down)
    # Collapse the orchestration into the sound of the ground opening, swell
    # into the reserve impact at 106.69, leave space for the radio at 109.7.
    t=np.arange(sr*12,dtype='f')/sr
    bed[100*sr:112*sr]*=np.interp(t,[0,1.6,5.67,6.69,8.7,9.6,11.2,12],[1,.08,.08,1.25,1.04,.54,.54,1])[:,None]
    t=np.arange(round(sr*5.75),dtype='f')/sr
    phi=np.cumsum((38+5.2*t)*2*np.pi/sr,dtype='d')
    grit=clean(np.random.default_rng(40).standard_normal(len(t)).astype('f'),135,'lowpass')
    tremor=np.sin(phi)+.48*np.sin(phi*2.01)+.21*np.sin(phi*3.02)+6*grit
    tremor*=np.interp(t,[0,1.5,4.53,4.72,5.75],[0,.42,.92,1,0])
    place(bed,102,scale(tremor,-25,.34),release=.36)
    print('music and atmospheres',flush=True)
    for k in live:
        a,b=slots[k]
        # Leave the clatter and dialogue on their own in the foreground.
        n=round((b-a)*sr)
        gain=np.interp(np.arange(n+sr),[0,sr//2,n+sr//2,n+sr],[1,.60,.60,1])
        i=round((a-.5)*sr)
        bed[i:i+len(gain)]*=gain[:,None]
    _,bell=wavfile.read(original.work/'subscribe.wav')
    place(bed,510,scale(bell.astype('f')/32768,-31,.37))
    for at,name,gain,pan,span in events(calls):
        y=clean(read(name,0,span or None),58)
        # Ignore long near-silent tails when setting short effect levels.
        k=np.flatnonzero(np.max(np.abs(y),axis=1)>.025*np.max(abs(y)))
        # Preserve the transients that identify the different units under the score.
        if name.startswith('sfx_wpn_'):gain+=6
        if name.startswith('sfx_Impact_Explosion_'):gain+=4
        if name.startswith('sfx_Impact_Ranged_'):gain+=3
        norm=min(db(gain)/level(y[k[0]:k[-1]+1]),.67/np.max(abs(y)))
        place(bed,at,y*norm,pan,.003,.26 if span or 'loop' in name else .052)
    wavfile.write(work/'score.wav',sr,tail(bed,1.19))
    print('music and effects stem',flush=True)
def make_voice(folder):
    dry=np.zeros(size,'f')
    radio=np.zeros((size,2),'f')
    for row in rows:
        rate,y=wavfile.read(take_path(folder,row['sec']))
        i=round((row['sec']+row['lines'][0][0])*sr)
        y=resample_poly(y.astype('f')/32768,sr,rate)
        dry[i:i+len(y)]=y
        for a,b,key in row['lines']:
            if key in live:
                rate,sound=wavfile.read(previous/'shots'/(key[1:]+'.wav'))
                assert rate==sr and abs(len(sound)/sr-(b-a))<.002
                sound=clean(sound.astype('f')/32768,82)
                sound=np.tanh(scale(sound,-14,.99)*1.62)
                place(radio,row['sec']+a,scale(sound,-16.5,.79))
                continue
            if key not in comms:continue
            role,caption,name,d=comms[key]
            original=read(name).mean(axis=1)
            assert abs(len(original)/sr-d)<.02,name
            spoken_fx=clean(clean(original,125),7300,'lowpass')
            y=scale(spoken_fx,-18,.59)
            y=np.tanh(1.44*y)*.85
            when=row['sec']+a
            pan=.10 if role=='Immortal' else -.10
            place(radio,when,scale(y,-14.9 if role=='Immortal' else -16.6,.66),pan)
            for j,dt in enumerate([.045,.096,.169,.283]):
                place(radio,when+dt,clean(y,3250,'lowpass')*(.14*.63**j),(-1)**j*.58)
    # Keep the lead natural. Add a quiet lower octave colour at the ends of phrases.
    args=['ffmpeg','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','pipe:0',
          '-af','rubberband=pitch=0.816:formant=shifted:pitchq=quality,lowpass=f=1480,highpass=f=76',
          '-f','f32le','pipe:1']
    if folder=="voice":args[args.index("-af")+1]=args[args.index("-af")+1].replace("0.816","0.848")
    lower=np.frombuffer(subprocess.check_output(args,input=dry.tobytes()),'<f4')
    # Emphasise the rasp only in the opening and the final turns of phrase.
    count=min(size,len(lower))
    low=np.tanh(3.1*lower[:count])*.35
    dry[:count]+=(.24 if folder=="voice" else .275)*low
    for a,b in [(0,20),(25,30),(50,60),(94,112),(141,146),(195,208),(282,300),(458,465),(491,495),(510,513)]:
        dry[a*sr:b*sr]+=.115*low[a*sr:b*sr]
    dry=np.tanh(dry*1.83)*.775
    room=clean(dry,3200,'lowpass')
    for j,dt in enumerate([.031,.044,.076,.097,.131,.178,.211,.256,.311,.359,.402,.492]):
        i=round(sr*dt)
        radio[i:,j%2]+=room[:-i]*(.077*.86**j)
    radio+=dry[:,None]
    return radio
def master(folder,target):
    voice=make_voice(folder)
    _,stereo=wavfile.read(work/'score.wav')
    bed=stereo.astype('f')/32768
    del stereo
    activity=np.sqrt(np.mean(voice.reshape(-1,480,2)**2,axis=(1,2)))
    duck=uniform_filter1d(maximum_filter1d(np.minimum(1,activity*18),24),24)
    vol=(.98-.42*duck)
    for row in rows:
        for a,b,key in row['lines']:
            if key not in comms and key not in live:continue
            start=round((row['sec']+a)*100)
            end=round((row['sec']+b)*100)
            vol[start-8:end+6]*=.73
            vol[start-20:start-8]*=np.linspace(1,.73,12)
            vol[end+6:end+18]*=np.linspace(.73,1,12)
    for i in range(0,len(vol),1000):
        start=i*480
        end=min(size,start+480000)
        envelope=np.interp(np.arange(start,end)/480,np.arange(len(vol)),vol)
        bed[start:end]*=envelope[:,None]
    bed+=voice
    wavfile.write(work/target,sr,tail(bed,.945))
    print('full mix',flush=True)
if __name__=='__main__':
    captions()
    if '--voice-only' not in sys.argv:make_bed()
    if '--male' not in sys.argv:master('voice','master.wav')
    if '--female' not in sys.argv:master('alternate','male.wav')
