"""Keep the approved performances. Recover just the centred radio detail of older calls."""
from session import *
def source(a):
    if a==30.32:return 14,36.36
    if a==43.83:return 14,46.36
    if a==325.78:return 20,313.945
    return 20,a-10 if a>168 else a-4.5 if a>112 else a
def track_calls():
    bus=blank()
    for i,(a,b,label) in enumerate(radio):
        side=.19 if label.startswith('[IMMORTAL]') else -.14
        if a in (150.74,166.58,521.25):
            path,pitch={150.74:('cut08/voice/wrath.wav',86),166.58:('cut08/voice/gold.wav',94),521.25:('cut06/victory.wav',81)}[a]
            r,y=wavfile.read(repo/path)
            y=y.astype('f')
            y/=max(abs(y))
            for p,pan,delay,g in [(pitch,side,0,-18.4),(pitch-7,-.58,.027,-25),(pitch+4,.58,.045,-25)]:
                z=filt(filt(resample_poly(y,200,p),115,'highpass'),3750)
                z=np.tanh(z*4.1)+.39*np.tanh(filt(z,1100)*5.3)
                position(bus,a+delay,unit(z[:count(b-a-delay)]),g,pan)
            continue
        pad=.58
        r,stem=wavfile.read(w22/f'vox{i:02}.wav')
        assert r==sr
        z=portion(stem,pad-.034,pad+b-a+.055).mean(axis=1)
        voice=bell(filt(filt(z,106,'highpass'),6380),1850,1.27,1.34)
        voice=np.tanh(unit(voice)*.49)
        voice=unit(voice)
        position(bus,a-.034,voice,-17.55,side,.022,.057)
        for dt,g in [(.042,-33),(.079,-36),(.127,-40)]:
            position(bus,a-.034+dt,filt(voice,2500),g,-side*2,.02,.09)
    save('Radio',bus)
    write(w22/'radio-review.wav',np.concatenate([portion(bus,a-.03,b+.11) for a,b,_ in radio]))
if __name__=='__main__':track_calls()
