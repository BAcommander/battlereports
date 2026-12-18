"""Rebuild the effects under the radio cues in a private cache. Do not rewrite earlier cuts."""
from pathlib import Path
import sys
import csv
from takes import work,root,slots,events,np,wavfile
from process import n,SR,db,bell,f
from scipy.ndimage import uniform_filter1d
from functools import lru_cache

folder=work/'allcalls'
folder.mkdir(exist_ok=True)

def effects():
    sys.path.insert(0,str(root/'cut24'))
    import sound24 as revised
    import effects as initial
    import session
    # Capture the two historical renders in memory. Redirect their CSV side effects.
    session.w22=folder
    initial.root22=folder
    initial.rng=np.random.default_rng(220)
    buffers={}
    initial.save=lambda name,a: buffers.update({name:a})
    initial.create()
    def compare(path):
        def read(p):
            with p.open(newline='') as f: return list(csv.reader(f))
        assert read(folder/'effects.csv')==read(root/path/'effects.csv'),path
    compare('cut22')
    revised.s.keep=lambda name: buffers.pop(name)
    revised.here=revised.work=folder
    revised.rng=np.random.default_rng(2401)
    revised.log.clear()
    fx=revised.sound()
    compare('cut24')
    # Cut 25 changed only a volley outside the radio windows. Use the real film there.
    assert not any(e['start']<462.35 and e['end']>457 for e in events if e['kind']=='Radio')
    fx[n(117.08):n(118.804)]=0
    for row in events:
        if row['kind']=='Radio':
            i,j=n(row['start']),n(row['end'])
            wavfile.write(folder/(row['id']+'-fx.wav'),SR,fx[i-n(.25):j+n(.25)])
    print('Checked both event lists. Saved all 22 effects windows.')

@lru_cache(1)
def automation():
    # Cut 22 rides carried into the retimed film by cut23/audio23 and cut26/pilot.
    import json
    earlier=json.loads((root/'cut23/timeline.json').read_text(encoding='utf8'))
    levels=np.full(59900,-3.39)
    for row in events:
        lo=round(row['start']*100)-5
        hi=round(row['end']*100)+7
        gain={'Radio':-8.98,'Table':-10.37,'Narration':-6.75}[row['kind']]
        levels[lo:hi]=np.minimum(levels[lo:hi],gain)
    with (root/'cut22/rides.csv').open() as source:
        for line in list(csv.reader(source))[1:]:
            a,b,g=map(float,line)
            if 584<a<587 or any(r['in23']<b-.035 and r['out23']>a+.035 for r in earlier): continue
            levels[round(100*a):round(100*b)]=g
    return uniform_filter1d(uniform_filter1d(levels,23),12)

def bed(key):
    from build import clip,teleport
    row=slots[key]
    a,b=row['start']-.25,row['end']+.25
    sr,fx=wavfile.read(folder/f'{key}-fx.wav')
    music=clip(root/'cut22/review/The-Sixth-Point.mp3',a,b)
    assert sr==SR and fx.shape==music.shape
    t=a+np.arange(len(music))/SR
    g=np.interp(t*100,np.arange(59900),automation())
    c=music.mean(axis=1)
    eq=bell(bell(c,1950,.81,-3.22),420,.72,-1.4)-c
    music+=(eq*np.clip((-g-3.15)/3.8,0,1))[:,None]
    y=.98*np.tanh(f(music*db(g[:,None])+fx,25,'highpass')*1.07)
    if key=='R007':
        burst=teleport.cinematic()
        start=n(a-teleport.begin)
        y[:len(burst)-start]+=burst[start:]
    return y

if __name__=='__main__':
    effects()
