"""Layer the new cut over the preserved Cut 06 table, music and radio master."""
import timeline as edit
import audio as shared
from audio import *
from cut06.mix import captions
work=edit.work
size=shared.size=edit.duration*sr
rng=np.random.default_rng(742)
def cue(bed,start,y,gain,pan,attack=.001,release=.04):
    place(bed,start,scale(y,gain,.8),pan,attack,release)
def seconds(d):return np.arange(round(sr*d),dtype='f')/sr
def noise(t,hz):return clean(rng.normal(size=len(t)).astype('f'),hz,'lowpass')
def tone(cycles):return np.sin(2*np.pi*cycles)
def crack(bed):
    # Contract into the shard, then a hard transient with a long rolling tail.
    t=seconds(.42)
    cue(bed,299.16,(noise(t,3400)+.2*tone(90*t+980*t*t))*(t/.42)**4,-24,.26,.02,.008)
    t=seconds(3.25)
    for pan,dt in [(.56,0),(-.56,.026)]:
        bass=tone(39*t-4.3*np.exp(-t*28)+.3*tone(3*t))*np.exp(-t*2.8)
        blast=noise(t,3000)*np.exp(-t*11)+noise(t,640)*np.exp(-t*3.7)*2.3
        roll=noise(t,145)*np.exp(-t*1.53)*3.1
        y=np.tanh(1.8*(.36*bass+blast+roll))
        cue(bed,299.58+dt,y,-21.5,pan)
    # Delayed fragments fan out across the stereo field.
    for i in range(31):
        t=seconds(.58)
        pitch=rng.uniform(370,2500)
        y=(tone(pitch*t)+tone(pitch*1.472*t)+2*noise(t,6400))*np.exp(-t*18)
        cue(bed,299.65+rng.random()**2*1.45,y,-36,-.84+1.68*rng.random())
def additional_fx(bed):
    crack(bed)
    t=seconds(.7)
    for j in range(6):
        s=(tone(380*t-214*t*t)+noise(t,4600)*3)*np.exp(-5*t)
        cue(bed,179.23+j*.097,s,-38,-.65+j*.12)
    for j in range(16):
        t=seconds(.28)
        y=(tone(81*t-1.86*np.exp(-t*68))+noise(t,5000)*3)*np.exp(-t*31)
        cue(bed,325.30+j*.115,y,-29,-.57+.2*(j%4))
    # Let the last words clear before a quiet closing chord decays.
    t=seconds(6.5)
    for j,hz in enumerate([55,110,164.81,220,261.63,329.63]):
        y=(tone(t*hz)+.36*tone(t*hz*1.004))*(.84+.16*tone(t*.44))
        cue(bed,516.42,y,-39-j*.85,(-1)**j*.47,1.32,2.12)
    return bed
if __name__=='__main__':
    captions()
    rate,oldmix=wavfile.read(edit.prior.work/'backing.wav',mmap=True)
    assert rate==sr and len(oldmix)==520*sr
    bed=np.zeros((size,2),'f')
    bed[:len(oldmix)]=oldmix/32768.
    additional_fx(bed)
    wavfile.write(work/'backing.wav',sr,(np.clip(bed,-.985,.985)*32767).astype('<i2'))
    for folder,dest in [('voice','master'),('alternate','male')]:
        new=narrator(folder,edit)
        activity=np.sqrt(np.mean(new.reshape(-1,480,2)**2,axis=(1,2)))
        duck=uniform_filter1d(maximum_filter1d(np.minimum(1,activity*18),20),22)
        mix=new*.94+bed*(1-.22*duck.repeat(480)[:,None])
        wavfile.write(work/(dest+'.wav'),sr,tail(mix,1))
        del mix,new
        print(dest,flush=True)
