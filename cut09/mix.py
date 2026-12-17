"""Layer the new cut over the preserved Cut 08 table, music and radio master."""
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
    if edit.version==11:
        import finish
        finish.dynamics(bed)
if __name__=='__main__':
    captions()
    rate,oldmix=wavfile.read(edit.v8.work/'backing.wav',mmap=True)
    assert rate==sr and len(oldmix)==size
    bed=oldmix.astype('f')/32768.
    additional_fx(bed)
    wavfile.write(work/'backing.wav',sr,(np.clip(bed,-.985,.985)*32767).astype('<i2'))
    for folder,dest in [('voice','master'),('alternate','male')]:
        new=narrator(folder,edit)
        activity=np.sqrt(np.mean(new.reshape(-1,480,2)**2,axis=(1,2)))
        duck=uniform_filter1d(maximum_filter1d(np.minimum(1,activity*18),20),22)
        if edit.version==11:
            import finish
            mix=finish.blend(new,bed,duck,folder)
        else:mix=new*.94+bed*(1-.22*duck.repeat(480)[:,None])
        wavfile.write(work/(dest+'.wav'),sr,tail(mix,1))
        del mix,new
        print(dest,flush=True)
