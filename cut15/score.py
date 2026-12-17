"""Recut from the PCM prints so the carried dialogue never passes through AAC twice."""
import reel as S
from soundtrack import audio,place,strings,hit,sr,wavfile,resample_poly,np,subprocess,clean,scale,seconds,wave
import sys
audio.size=round(sr*S.duration)
def table(k,j,start,d):
    folder=S.repo/'cut15/table'
    folder.mkdir(exist_ok=True)
    file=folder/f'{k}-{j}.wav'
    if not file.exists() or abs(len(wavfile.read(file,mmap=True)[1])/sr-d)>.01:
        ref=12785 if start>12000 else 8920 if start>8000 else 5825
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start-ref),'-i',str(S.paths(17)[0]/f'source-{ref}.m4a'),'-t',str(d),'-ac','1','-ar','48000','-af','highpass=f=85,acompressor=threshold=0.085:ratio=2.6:attack=7:release=110',str(file)],check=True)
    x=wavfile.read(file)[1].astype('f')/32768
    return np.tanh(scale(x,-17,.8)*1.15)*.85
def speech(k,voice):
    rate,y=wavfile.read(S.repo/f'cut15/{voice}/{k}.wav')
    dry=resample_poly(y.astype('f')/32768,2,1)
    low=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','pipe:0','-af','rubberband=pitch='+('.848' if voice=='voice' else '.816')+':formant=shifted:pitchq=quality,lowpass=f=1480,highpass=f=76','-f','f32le','pipe:1'],input=dry.tobytes()),'<f4')
    dry[:len(low)]+=.094*np.tanh(3.1*low[:len(dry)])
    return np.tanh(dry*1.83)*.68
def score(v):
    w=S.paths(v)[0]
    layer=np.zeros((audio.size,2),'f')
    for p in S.parts:
        k=p['key'];d=p['length'];a=p['sec']
        if k not in S.new:continue
        mic=S.original(k,v)
        f={'title':55,'mission':65.41,'angels':73.42,'necrons':55,'gap':55,'interrupt':49,'return':65.41,'edges':73.42,'purge':82.41,'bye':73.42,'debrief':65.41}[k]
        strings(layer,a,d,[f,1.5*f,2*f,2.38*f],-36 if mic else -32)
        strings(layer,a+d*.42,d*.58,[2*f,3*f,3.56*f],-39 if mic else -36)
        beats={'purge':[.08,3.86,7.21,9.2,11.1],'debrief':[.04,4.35,7.2,13.4,18,22.15],'bye':[0,3.72,6.84,10.58,13.63]}
        for j,b in enumerate(beats.get(k,[.08,2.7,4.37]+([7.8,9.47,11.14] if d>10 else []))):
            hit(layer,a+b,f if j%2==0 else f*1.5,-32 if mic else -28,.3*(-1)**j,min(d-b,1.46))
            t=seconds(min(d-b,2))
            place(layer,a+b,scale(wave(t*f*[3,4,4.5,4][j%4])*np.exp(-t*2),-43 if mic else -39),.32*(-1)**j)
        if mic:
            for j,(offset,start,length) in enumerate(S.clips[k]):
                place(layer,a+offset,table(k,j,start,length),0,.014,.033)
    if v==17:
        for a,d,f in [(80,5,55),(187,5,49),(242,5,65.41),(298,5,49),(465,5,73.42),(488,9,55),(496,6,65.41),(501,10,73.42),(563,9,73.42)]:
            strings(layer,a,d,[f,1.5*f,2*f],-37 if a<488 else -33)
        for a in [125.7,128.2,197.99,203.8,245.2,286.4,303.58,379,385.5,473.7,488,491,495,497,499,501,504.6,508,566.6]:
            hit(layer,a,55 if a<501 else 73.42,-31 if a<500 else -27,0,1.36)
        for a in (197.35,252.25,474.25,556.3):
            t=seconds(.66 if a<550 else 1.72)
            swell=clean(np.random.default_rng(int(a)).normal(size=len(t)).astype('f'),1400,'lowpass')
            place(layer,a,scale(swell*t**2,-31),.28,.05,.14)
    for name,voice in [('backing',None),('master','voice'),('male','alternate')]:
        rate,prev=wavfile.read(S.repo/'work/cut14'/f'{name}-print.wav',mmap=True)
        assert rate==sr
        out=layer.copy()
        for j,p in enumerate(S.parts):
            k=p['key'];a=p['sec'];b=p['end']
            if 'start' in p:
                i=round(p['start']*sr);n=round(p['length']*sr)
                clip=out[round(a*sr):round(b*sr)]
                x=prev[i:i+n].astype('f')/32768
                fade=np.linspace(0,1,round(.035*sr))[:,None]
                if j and S.parts[j-1]['key'] in S.new:x[:len(fade)]*=fade
                if S.parts[j+1]['key'] in S.new:x[-len(fade):]*=fade[::-1]
                clip+=x
            elif voice and (not S.original(k,v) or k=='purge'):
                mono=speech(k,voice)
                place(out,a,mono,0,.01,.05)
                for l,lag in enumerate([.031,.044,.076,.097,.131,.178]):
                    place(out,a+lag,mono*(.065*.86**l),(-1)**l*.98)
        wavfile.write(w/f'{name}.wav',sr,audio.tail(out,1))
        print(v,name,flush=True)
if __name__=='__main__':score(int(sys.argv[1]))
