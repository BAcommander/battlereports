"""Use shared audio from both encoded Cut 05 mixes when the private stems are unavailable."""
from audio import *
import timeline as edit
from scipy.ndimage import gaussian_filter1d

def common_mix():
    # Old dry speech plus the old pitch shift and room reflections, sample aligned.
    # The limiter acts on both channels. Estimate its short-term gain from the difference
    # between mixes, where the backing largely cancels. Reject unmatched codec residue.
    pairs=[]
    for k in ['voice','alternate']:
        raw=np.memmap(work/(k+'.raw'),mode='r',dtype='f').reshape(-1,2)
        pairs.append((raw,np.load(work/(k+'.npy'),mmap_mode='r')))
    backing=np.zeros((size,2),'f')
    for a in range(0,size,10*sr):
        sl=slice(a,min(size,a+sr*10))
        (f,x),(m,y)=[(v[sl],w[sl]) for v,w in pairs]
        def avg(v):
            return gaussian_filter1d(v.reshape(-1,480,2).mean(axis=(1,2)),3)
        def up(v):
            return np.interp(np.arange(len(f))/480,np.arange(len(v))+.5,v).astype('f')[:,None]
        gain=up(np.clip((avg((f-m)*(x-y))+.000945)/(avg((x-y)**2)+.001),.5,.945))
        # Prefer the cleaner channel wherever only one narrator is speaking.
        fx=f-gain*x
        my=m-gain*y
        alpha=up((avg(y*y)+.00015)/(avg(x*x+y*y)+.0003))
        common=fx*alpha+my*(1-alpha)
        backing[sl]=common
        if a% (100*sr)==0:
            print('at',a/sr,'residual match',np.corrcoef(fx.ravel(),my.ravel())[0,1],flush=True)
    return backing

def fx(bed):
    # A short radio victory response, an arrival rumble and the Nightbringer discharge.
    rate,vox=wavfile.read(root/'victory.wav')
    assert rate==24000
    # Stack several slightly staggered voices behind the call. The short
    # clipped radio tail clears before the first line of the debrief.
    for pitch,dt,pan,gain in [(81,0,-.07,-15),(84,.032,.7,-20),
                              (88,.066,-.7,-21),(79,.095,.06,-23)]:
        layer=resample_poly(vox,200,pitch)
        layer=clean(clean(layer,115),3800,'lowpass')
        layer=np.tanh(layer*18) + .46*np.tanh(clean(layer,1100)*13)
        layer=scale(layer,-12,.83)*db(gain+12)
        place(bed,465.25+dt,layer,pan)
        for delay in [.091,.173,.267]:
            place(bed,465.25+dt+delay,layer*(.36-delay),-pan)
    rng=np.random.default_rng(6)
    for start in (133.28,134.03,351.05,352.05,353.15):
        t=np.arange(sr,dtype='f')/sr
        q=clean(rng.normal(size=sr).astype('f'),300 if start>350 else 1200,'lowpass')
        sound=q+np.sin(6.283*(t*52-(1.3 if start>350 else 19)*np.exp(-t*15)))*.24
        place(bed,start,scale(sound*np.exp(-t*5),-28,.25),.34)
    return bed
def captions():
    blocks=[]
    for r in edit.rows:
        for a,b,s in edit.captions_at(r):
            def fmt(t):
                ms=round((r['sec']+t)*1000)
                return tc(ms//1000)+f',{ms%1000:03}'
            blocks.append(str(len(blocks)+1)+'\n'+fmt(a)+' --> '+fmt(b)+'\n'+'\n'.join(textwrap.wrap(' '.join(s.split()),50,break_on_hyphens=False))+'\n')
    (edit.out/(edit.stem+'.srt')).write_text('\n'.join(blocks),encoding='utf8')
if __name__=='__main__':
    captions()
    bed=fx(common_mix())
    # Retain the table calls and the existing VOX where neither mix contains narration.
    wavfile.write(work/'backing.wav',sr,(np.clip(bed,-.97,.97)*32767).astype('<i2'))
    for folder,dest in [('voice','master'),('alternate','male')]:
        new=narrator(folder,edit)
        activity=np.sqrt(np.mean(new.reshape(-1,480,2)**2,axis=(1,2)))
        duck=uniform_filter1d(maximum_filter1d(np.minimum(1,activity*18),20),22)
        mix=new*.94+bed*(1-.22*duck.repeat(480)[:,None])
        wavfile.write(work/(dest+'.wav'),sr,tail(mix,1))
        print(dest,flush=True)
