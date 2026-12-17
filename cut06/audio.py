"""Rebuild the dry narrator signal for cancellation and the new stereo voices."""
from pathlib import Path
import sys,json,subprocess,textwrap
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,resample_poly,sosfilt
from scipy.ndimage import uniform_filter1d,maximum_filter1d
sys.path.insert(1,str(Path(__file__).resolve().parents[1]))
from cut05 import timeline as old
from cut05.timeline import duration,tc
work=old.work.parent/"cut06"
root=old.root.parent/"cut06"
sr=48000
size=sr*duration
def db(v):return 10**(v/20)
def level(x):return np.sqrt(np.mean(x*x)+1e-12)
def clean(y,cut,kind='highpass'):
    filt=butter(2,cut,btype=kind,fs=sr,output='sos').astype('f')
    return sosfilt(filt,y,axis=0)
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
def narrator(folder,project):
    dry=np.zeros(size,'f')
    radio=np.zeros((size,2),'f')
    for row in project.rows:
        rate,y=wavfile.read(project.take_path(folder,row['sec']))
        i=round((row['sec']+row['lines'][0][0])*sr)
        y=resample_poly(y.astype('f')/32768,sr,rate)
        dry[i:i+len(y)]=y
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
