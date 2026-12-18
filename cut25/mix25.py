"""Replace only the two Immortal volleys in The last hold. No speech generation."""
import sys,csv
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'cut24'))
import sound24 as fx
from sound24 import s,old,events,words,load,repo,work as base,np
from sync24 import Shot
work=repo/'work/cut25'
work.mkdir(exist_ok=True,parents=True)
def corrected():
    timings=load(here/'frames.json')
    fps=timings['fps']
    assert fps==24 and s.sr==48000
    rate,bus=s.wavfile.read(base/'Effects.wav')
    assert rate==s.sr and bus.dtype==np.float32
    # These six older sounds were the only effects in the interval.
    bus[s.count(457):s.count(462.35)]=0
    fx.bus=bus
    fx.rng=np.random.default_rng(2501)
    fx.log.clear()
    for row in timings['shots']:
        at=row['launch']/fps
        length=(row['contact']-row['launch'])/fps
        fx.volley(Shot(at,'r','v' if row['volley']==1 else 'a',1,0,length,'gauss'))
    for frame in timings['burst']:
        t=s.clock(.48)
        z=(fx.noise(t,90,450)+.54*s.sin(t*65-1.1*np.exp(-t*57)))*np.exp(-t*12)
        fx.emit(frame/fps,'Squad collapse',z,-26.6,-.17)
    with (here/'effects.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['film_s','layer','duration','gain_db','pan'])
        w.writerows(sorted(fx.log))
    s.wavfile.write(work/'Effects.wav',s.sr,bus)
    return bus

def build():
    effects=corrected()
    old.events=events
    old.mix.lines=[(r['in23'],r['out23'],r['text']) for r in events]
    old.mix.spotlights=[(a,b,g) for a,b,g in old.mix.spotlights if not (584<a<587)]
    old.words=words
    old.work=base
    read=s.load_track
    render=old.master
    # Feed Cut 24's locally cached readings through the same processing.
    # Never write into the previous delivery.
    def save(k,y):
        old.work=work
        try:render(k,y)
        finally:old.work=base
        a=s.wavfile.read(base/(k+'.wav'),mmap=True)[1]
        b=s.wavfile.read(work/(k+'.wav'))[1]
        assert len(a)==len(b)==s.count(599)
        lo,hi=s.count(457),s.count(462.35)
        # Rejoin the previous PCM print in the quiet handles. Filtering the new
        # volley can otherwise carry tiny rounding differences into later scenes.
        n=s.count(.05)
        for pos,weight in [(lo,np.linspace(0,1,n)),(hi-n,np.linspace(1,0,n))]:
            band=slice(pos,pos+n)
            b[band]=np.rint(b[band]*weight[:,None]+a[band]*(1-weight[:,None]))
        b[:lo]=a[:lo]
        b[hi:]=a[hi:]
        s.wavfile.write(work/(k+'.wav'),s.sr,b)
        b=s.wavfile.read(work/(k+'.wav'),mmap=True)[1]
        assert np.array_equal(a[:lo],b[:lo]) and np.array_equal(a[hi:],b[hi:]),k
        assert not np.array_equal(a[lo:hi],b[lo:hi])
        print(k,'identical outside repair',flush=True)
    s.load_track=lambda k:effects if k=='Effects' else read(k)
    old.master=save
    try:old.build()
    finally:s.load_track=read;old.master=render
if __name__=='__main__':build()
