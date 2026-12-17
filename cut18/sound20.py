"""Both voices, shared table recordings and a timed score for the final count."""
import sequence20 as S
from soundtrack import audio,place,strings,hit,sr,wavfile,resample_poly,np,subprocess,clean,scale,seconds,wave
import sys
audio.size=round(sr*S.duration)
def speech(k,voice):
    rate,y=wavfile.read(S.repo/f'cut18/{voice}/{k}.wav')
    dry=resample_poly(y.astype('f')/32768,2,1)
    low=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','pipe:0','-af','rubberband=pitch='+('.848' if voice=='voice' else '.816')+':formant=shifted:pitchq=quality,lowpass=f=1480,highpass=f=76','-f','f32le','pipe:1'],input=dry.tobytes()),'<f4')
    dry[:len(low)]+=.094*np.tanh(3.1*low[:len(dry)])
    return np.tanh(dry*1.83)*.68
def table():
    # Pitch-preserving stretch of one shared mic, with room at both ends.
    y=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','cut15/table/debrief-2.wav','-af',
        f'atrim=end=8.17,atempo={S.tempo},equalizer=f=2350:t=q:w=1.2:g=2.3,highpass=f=100',
        '-f','f32le','pipe:1']),'<f4')
    return np.tanh(scale(y,-17,.79)*1.15)*.85
def music(layer):
    # Reprise the same three ascending notes at the scoring cards and at the lesson.
    for a,d,f,db in [(76,8,55,-38),(192,6,49,-40),(244,9,65.41,-38),(298,5,49,-37),
                     (409,12,65.4,-38),(469,12,55,-36),(481,7,65.41,-35),(488,7,55,-37),
                     (495,6,65.41,-35),(501,7,73.42,-35),(508,6,98,-33),(526,9,55,-36),
                     (554.6,10,65.41,-38),(564.6,8,73.42,-34),(573,14,73.42,-37)]:
        strings(layer,a,d,[f,f*1.502,f*2.004,f*2.38],db)
    def note(a,f,db,d=2.6):
        t=seconds(d)
        y=(wave(f*t)+.32*wave(f*t*2.004)+.13*wave(f*t*4.115))*np.exp(-1.5*t)
        place(layer,a,scale(y,db),-.25 if f<300 else .25,.026,.53)
    for a,db in [(480.36,-33),(484.87,-33),(495.43,-35),(496.74,-35),(498.83,-34),
                 (508,-32),(565.13,-35),(569.62,-32),(584,-36)]:
        for j,f in enumerate([220,293.66,329.63]):note(a+j*.23,f,db-1.4*j)
    for a in [125.7,127.6,129.8,142.07,198.24,201.77,202.11,202.45,248.9,252.83,258.12,
              272.4,303.64,378.14,384.15,386.24,408.36,413.13,469.25,475.12,480.36,484.88,
              491.35,495.36,496.71,498.75,501.11,503.24,505.99,508.15,526.21,538.48,546.93,565.19,569.72]:
        hit(layer,a,49 if a<475 else 73.42,-32 if a<475 else (-26 if a==508.15 else -30),.16,1.23)
    for a,d in [(86.75,.73),(126.98,.61),(200.93,.66),(302.05,.81),(477.21,.78),(481.42,.77),(506.99,1.06),(529.26,1.2),(556.69,1.28)]:
        t=seconds(d)
        y=clean(np.random.default_rng(int(a*10)).normal(size=len(t)).astype('f'),870,'lowpass')
        place(layer,a,scale(y*t**2,-34),.34,.04,.13)
    # One beat of near-silence before the death effect.
    layer[round(303.08*sr):round(303.55*sr)]*=.008
def render(v):
    w=S.paths(v)[0]
    src=S.repo/'work/cut17'
    def pcm(name):
        rate,x=wavfile.read(src/f'{name}.wav',mmap=True)
        assert rate==sr and x.shape==(audio.size,2)
        return x.astype('f')/32768
    backing=pcm('backing')
    layer=np.zeros_like(backing)
    if v==20:music(layer)
    idx=round(547.34*sr);stop=round(557.94*sr)
    layer[idx:stop]=0
    strings(layer,547.34,10.6,[65.41,98,130.81],-38)
    place(layer,S.table_start,table(),0,.014,.046)
    hit(layer,556.72,65,-33,0,1.2)
    for name,voice in [('backing',None),('master','voice'),('male','alternate')]:
        out=pcm(name)
        if voice:
            for k in S.new:
                p=S.by[k];a=p['sec'];i=round(sr*S.revised(p));j=round(sr*p['end'])
                out[i:j]=backing[i:j]
                mono=speech(k,voice)
                place(out,a,mono,0,.01,.05)
                for l,lag in enumerate([.031,.044,.076,.097,.131,.178]):
                    place(out,a+lag,mono*(.065*.86**l),(-1)**l*.98)
        out[idx:stop]=0
        ramp=np.linspace(1,0,round(.05*sr))[:,None]
        out[idx-len(ramp):idx]*=ramp
        out[stop:stop+len(ramp)]*=ramp[::-1]
        if v==20:
            # Dip the bed beneath the players, leave dry narration at unity.
            for a,b,gain in [(192,198,.89),(332.83,339.85,.95),(469,475,.8),(487.92,495,.72),
                             (502.93,508.03,.78),(534,547.3,.96),(558,573,.83),(574,586,.78)]:
                i=round(a*sr);j=round(b*sr)
                env=np.interp(np.arange(j-i),[0,.15*sr,j-i-.18*sr,j-i],[1,gain,gain,1]).astype('f')
                out[i:j]+=backing[i:j]*(env[:,None]-1)
        out+=layer
        wavfile.write(w/f'{name}.wav',sr,audio.tail(out,.985))
        print(v,name,flush=True)
if __name__=='__main__':render(int(sys.argv[1]))
