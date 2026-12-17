"""Conform the existing voices separately. Add original stereo music and foley."""
import edit as E
import timeline as src
import audio
from audio import *
import finish
rng=np.random.default_rng(7714)
def seconds(n):return np.arange(round(n*sr),dtype='f')/sr
def wave(cycles):return np.sin(cycles*2*np.pi)
def hit(bed,at,hz,amp,pan=0,length=1.8):
    t=seconds(length)
    x=wave(hz*t+4*(1-np.exp(-t*28)))*np.exp(-5*t)
    metal=wave(4.05*hz*t)*np.exp(-8*t)+wave(6.21*hz*t)*np.exp(-12*t)
    chip=clean(rng.standard_normal(len(t)).astype('f'),1800,'lowpass')
    place(bed,at,scale(x+.29*metal+chip*np.exp(-38*t)*4,amp,.45),pan,.001)
def strings(bed,at,n,chord,amp):
    t=seconds(n)
    for j,f in enumerate(chord):
        signal=wave(f*t+.024*wave(3.5*t))+.4*wave((2*f+.65)*t)+.19*wave((3*f-.6)*t)
        signal*=.72+.28*wave(t*(.19+j*.025))
        place(bed,at,scale(signal,amp-2*j),(-1)**j*.54,min(1,n*.19),min(1.7,n*.38))
def read(path):
    rate,x=wavfile.read(path)
    assert rate==sr
    return x.astype('f')/32768
def extend(sound,voice=None,final=False):
    # Keep every source sample at its old offset within each retained range.
    audio.size=sr*E.duration
    result=np.zeros((audio.size,2),'f')
    for s,b in zip(E.inserts,[406,455,486,539]):
        i=E.shift(s,True)*sr
        j=E.shift(s)*sr
        clip=sound[s*sr:b*sr]
        n=int(.065*sr)
        clip[:n]*=np.linspace(0,1,n)[:,None]
        if b<539:clip[-n:]*=np.linspace(1,0,n)[:,None]
        result[j:j+len(clip)]=clip
        d=(j-i)//sr
        if voice:
            version=14 if final and s==406 else 12
            rate,dry=wavfile.read(E.repo/f'cut{version}/{voice}/{s:03}.wav')
            dry=resample_poly(dry.astype('f')/32768,2,1)
            low=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','pipe:0','-af','rubberband=pitch='+('.848' if voice=='voice' else '.816')+':formant=shifted:pitchq=quality,lowpass=f=1480,highpass=f=76','-f','f32le','pipe:1'],input=dry.tobytes()),'<f4')
            dry[:len(low)]+=.094*np.tanh(3.1*low[:len(dry)])
            mono=np.tanh(dry*1.83)*.68
            place(result,i/sr,mono,0,.01,.05)
            for k,lag in enumerate([.031,.044,.076,.097,.131,.178]):
                place(result,i/sr+lag,mono*(.065*.86**k),(-1)**k*.98)
        else:
            chord={0:[55,82.41,110.2,130.8],406:[73.42,110,146.83,174.61],455:[55,82.41,116.54],486:[65.4,98,130.8,196.3]}[s]
            strings(result,i/sr,d,chord,-33)
            strings(result,i/sr+d*.43,d*.57,[x*1.5 for x in chord],-36)
            for k,offset in enumerate({0:[.06,2.7,3.12,5.17],406:[.18,1.66,3.1,6.77,9.17],455:[.1,1.13,2.12,3.12,4.46],486:[.16,2.9,4.06]}[s]):
                hit(result,i/sr+offset,55 if k%2==0 else 82.4,-29 if s else -26,.26*(-1)**k,min(1.65,d-offset-.08))
            if s==0:
                t=seconds(3.24)
                rise=wave(70*t+55*t*t)*t**3+6*clean(rng.normal(size=len(t)).astype('f'),1600,'lowpass')*t**2
                place(result,.03,scale(rise,-26),.44,.5,.17)
    return result
def accents(bed):
    # Lower the inherited music just before major moments. The tray calls stay untouched.
    finish.gain(bed,[(0,0),(91,0),(104,-1.8),(110,-7),(112.5,0),(137,0),(148,-2),(150,0),
              (284,0),(296,-3),(297,0),(305,0),(305.08,-20),(305.19,-62),(305.495,-62),(305.54,0),(306,.6),(310,-1),
              (388,-1),(400,-2.2),(411,-2),(412,0),(450,0),(469,-2.5),(471.9,-5),(472,0),(485,0),(491,-3),(493,0),(520,-1),(562,0)])
    for a,b,chord,vol in [(98,106,[55,82.4,116.5],-36),(231,246,[65.4,98,155.56],-36),
             (272,291,[73.42,110,146.83],-36),(381,405,[55,82.41,110],-36),
             (430,442,[65.41,98,130.81],-35),(442,455,[73.42,110,146.83,220],-35),
             (461,471,[73.42,110,146.83,185],-33)]:
        strings(bed,E.shift(a),b-a,chord,vol)
    # Extend the tonal colour of the surrounding score through the tactical cutaways.
    for start,d,pitch in [(0,5.9,55),(412,11.92,73.42),(473,6.94,55),(511,7.91,65.41)]:
        t=seconds(d)
        layer=clean(rng.normal(size=len(t)).astype('f'),560,'lowpass')
        layer=layer*.35+wave(t*pitch*.5)*.15+wave(t*1.505*pitch+.13*wave(t*1.3))*.11
        place(bed,start,scale(layer,-34),.12,.29,1.14)
        for j,ratio in enumerate([3,4,4.5]):
            t=seconds(d*.49)
            bell=wave(pitch*ratio*t)+.32*wave(pitch*ratio*2.013*t)
            place(bed,start+d*(.1+j*.19),scale(bell*np.exp(-t*1.2),-42),(-1)**j*.45,.014,.34)
    for sec in (106.83,143.27,151.87,202.66,254.45,299.54,377.6,398.85,464.6,468.12):
        hit(bed,E.shift(sec),49 if sec==299.54 else 73.42,-24 if sec==299.54 else -31,.19)
    for sec in np.arange(431,454.9,.84):
        hit(bed,E.shift(float(sec)),64,-39+.22*(sec-431),0,.51)
    for at,key,count,dt in [(173.12,'las',3,.46),(176.84,'bolt',6,.29),(251.85,'gauss',6,.34),(312,'gauss',4,.36),(321.32,'las',3,.46),(325.3,'bolt',12,.115),(356.6,'las',1,1),(367.47,'gauss',4,.36),(375.03,'gauss',4,.36),(420.15,'gauss',4,.28)]:
        for j in range(count):
            t=seconds(.4)
            v=clean(rng.standard_normal(len(t)).astype('f'),3400,'lowpass')
            if key=='gauss':x=wave(1010*t-1000*t*t)+.33*v
            elif key=='las':x=wave(1620*t-1810*t*t)+.43*wave(370*t)+.65*v
            else:x=wave(90*t+2*(1-np.exp(-t*44)))+1.8*v
            place(bed,E.shift(at+j*dt),scale(x*np.exp(-t*17),-37),.37*(-1)**j,.002)
    # Set a short bell pattern around the returning Immortals.
    for j in range(8):
        t=seconds(1.1)
        place(bed,E.shift(239.3+j*.74),scale(wave(t*220*2**((j%5)*.25))*np.exp(-t*5),-39),.4*(-1)**j)
def build():
    w12=E.paths(12)[0]
    w14=E.paths(14)[0]
    audio.size=src.duration*sr
    # Use dry narration for the new mix. Retain the verified live slots from the Cut 11 bed.
    bed=read(src.work/'backing.wav')
    soundtrack=extend(bed)
    del bed
    if '--final' not in sys.argv:wavfile.write(w12/'backing.wav',sr,tail(soundtrack.copy(),1))
    accents(soundtrack)
    wavfile.write(w14/'backing.wav',sr,tail(soundtrack.copy(),1))
    for voice,dest in [('voice','master.wav'),('alternate','male.wav')]:
        audio.size=src.duration*sr
        new=narrator(voice,src)
        finish.gain(new,[(0,-.6),(20,-1),(60,-1.5),(103,-1.8),(108,-.6),(224,-1),(296,-.6),(396,-1),(467,.1),(489,-1.65),(539,-1)])
        dry=extend(new,voice,True)
        del new
        env=np.sqrt(np.mean(dry.reshape(-1,480,2)**2,axis=(1,2)))
        duck=uniform_filter1d(maximum_filter1d(np.minimum(1,env*17),24),24)
        for a,b in src.slots.values():duck[round(E.shift(a)*100):round(E.shift(b)*100)]=0
        for i in range(0,len(dry),sr*5):
            chunk=dry[i:i+sr*5]
            chunk+=soundtrack[i:i+len(chunk)]*(1-.38*duck[i//480:(i+len(chunk))//480].repeat(480)[:,None])
        wavfile.write(w14/dest,sr,tail(dry,.99))
        del dry
        if '--final' in sys.argv:continue
        simple=extend(read(src.work/dest),voice)
        for k in E.inserts:
            a,b=E.shift(k,True)*sr,E.shift(k)*sr
            simple[a:b]+=soundtrack[a:b]*.8
        wavfile.write(w12/dest,sr,tail(simple,1))
        print(dest,flush=True)
if __name__=='__main__':build()
