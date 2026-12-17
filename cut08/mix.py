"""Layer the new cut over the preserved Cut 07 table, music and radio master."""
import timeline as edit
import audio as shared
from audio import *
def captions():
    blocks=[]
    for r in edit.rows:
        for a,b,s in edit.captions_at(r):
            def fmt(t):
                ms=round((r['sec']+t)*1000)
                return tc(ms//1000)+f',{ms%1000:03}'
            blocks.append(str(len(blocks)+1)+'\n'+fmt(a)+' --> '+fmt(b)+'\n'+'\n'.join(textwrap.wrap(' '.join(s.split()),50,break_on_hyphens=False))+'\n')
    (edit.out/(edit.stem+'.srt')).write_text('\n'.join(blocks),encoding='utf8')

work=edit.work
size=shared.size=edit.duration*sr
rng=np.random.default_rng(742)
def cue(bed,start,y,gain,pan,attack=.001,release=.04):
    place(bed,start,scale(y,gain,.8),pan,attack,release)
def seconds(d):return np.arange(round(sr*d),dtype='f')/sr
def noise(t,hz):return clean(rng.normal(size=len(t)).astype('f'),hz,'lowpass')
def tone(cycles):return np.sin(2*np.pi*cycles)

def additional_fx(bed):
    for key,pitch in [('@wrath',86),('@gold',94)]:
        a,b=edit.slots[key]
        rate,raw=wavfile.read(edit.root/'voice'/edit.comms[key][2])
        assert rate==24000
        for ratio,pan,dt,gain in [(pitch,0,0,-16),(pitch-7,-.54,.025,-23),(pitch+4,.54,.043,-24)]:
            y=resample_poly(raw.astype('f')/32768,200,ratio)
            y=clean(clean(y,125),3750,'lowpass')
            y=np.tanh(y*13)+.43*np.tanh(clean(y,1050)*18)
            y=y[:int(sr*(b-a-dt))]
            cue(bed,a+dt,y,gain,pan)
            cue(bed,a+dt+.085,y,gain-13,-pan)
        t=seconds(.092)
        cue(bed,a-.06,noise(t,6800)*np.exp(-24*t),-35,.1)
    # An inharmonic metallic cry, falling into sub-bass after the interrupt.
    for i,pan in enumerate([-.5,.45]):
        t=seconds(2.55)
        phase=(110+i*2)*t-16*t*t+1.24*tone(t*3.8)
        body=tone(phase)+.58*tone(phase*1.509)+.32*tone(phase*3.13)
        edge=noise(t,3700)*.45+.22*tone(phase*6.07+tone(t*26))
        y=np.tanh(body*1.4+edge)*np.exp(-t*.89)
        cue(bed,206.39+i*.043,y,-22.7,pan,.2,.54)
    # A sustained chord spans the map. Three impacts track the seals.
    for dt in [.21,1.72,4.24]:
        t=seconds(1.1)
        cue(bed,455+dt,(tone(52*t-1.9*np.exp(-25*t))+.44*noise(t,2600))*np.exp(-5*t),-29,(dt-2)*.21)
    for a,d in [(454.54,7.1),(526,12.9),(531.5,7.46)]:
        t=seconds(d)
        for j,hz in enumerate([55,110,164.81,220,261.63,329.63]):
            y=(tone(t*hz)+.36*tone(t*hz*1.004))*(.84+.16*tone(t*.44))
            cue(bed,a,y,-36-j*1.4,(-1)**j*.47,1.38,2.46)
    t=seconds(3.95)
    cue(bed,534.31,(tone(55*t-2.4*np.exp(-42*t))+noise(t,260)*2)*np.exp(-1.26*t),-29,0,.022,.39)

if __name__=='__main__':
    captions()
    rate,oldmix=wavfile.read(edit.v7.work/'backing.wav',mmap=True)
    assert rate==sr and len(oldmix)==523*sr
    bed=np.zeros((size,2),'f')
    bed[:455*sr]=oldmix[:455*sr]/32768.
    bed[461*sr:529*sr]=oldmix[455*sr:]/32768.
    bed[455*sr-7200:455*sr]*=np.linspace(1,0,7200)[:,None]
    bed[461*sr:461*sr+2400]*=np.linspace(0,1,2400)[:,None]
    # Move the Terminator response earlier to give the left-flank line space.
    i,j=round(388.46*sr),round(390.57*sr)
    delta=round(.906*sr)
    shifted=bed[i+delta:j+delta].copy()
    envelope=np.minimum(1,np.minimum(np.arange(j-i),np.arange(j-i)[::-1])/4320)[:,None]
    bed[i:j]+=(shifted-bed[i:j])*envelope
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
