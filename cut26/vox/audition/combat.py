"""Fit the selected VoiceDesign performances to the existing six shots and print the channels."""
from direct import recording, studio
from takes import cast, slots, np, wavfile
from process import (SR, n, master, loud, db, norm, f, bp, bell, fade, delay, envelope,
                     room, radio, metal, warp, fit, noise, switch, resample_poly, tau)

selected = {'R006':1, 'R007':0, 'R012':2, 'R014':4, 'R015':1, 'R021':4}
treatments = {
    'R006': ('Contact warning', 'The pilot bellows through the steel grille. A lower voice vibrates in the hull.'),
    'R007': ('Shock assault', 'A bark on “death”, a short break and a second charge through the helmet speaker.'),
    'R012': ('Dive order', 'A single voice leads the charge. The rest of the formation joins on “fire”.'),
    'R014': ('Death sentence', 'The Immortal holds back until “dust”. A faint steel reflection follows the last word.'),
    'R015': ('Battle sermon', 'The Chaplain builds to “brought low” through a brass horn. The last word rings off stone.'),
    'R021': ('Engine running', 'A clipped shout over the rising engine. The channel cuts out just after “locked”.'),
}

# Pitch is relative to the actual performance. Leave breathing room for the radio tails.
settings = {
    'R006': (1.383,-4.85,.051), 'R007': (1.858,-5.45,.049),
    'R012': (1.338,-2.35,.055), 'R014': (1.355,-3.9,.043),
    'R015': (2.076,-4.65,.046), 'R021': (1.075,-2.15,.052)
}

def trim(y):
    amp = envelope(y,.010)
    voiced = np.flatnonzero(amp>amp.max()*db(-39))
    return fade(y[max(0,voiced[0]-n(.022)):voiced[-1]+n(.046)],.006,.020)

def performance(key,take=None):
    if take is None: take=selected[key]
    rate, samples = wavfile.read(recording(key,take))
    assert rate == 24000 and samples.ndim == 1
    x = resample_poly(samples.astype(float), 2, 1)
    if key=='R007' and take==0:
        # The original pause lasts almost half a second. Shorten the breath after
        # “death” instead of forcing the whole phrase through at 1.5x.
        x = np.r_[fade(x[:n(1.305)],.003,.008),fade(x[n(1.578):],.008,.003)]
    return trim(f(x,53,'highpass'))

def match(x):
    # Short shouts have higher peaks than sustained dialogue. Let the gain settle
    # after limiting, especially when the dry print has long gaps between words.
    for _ in range(5):
        x = master(x)
        if abs(loud(x)+15.1)<.04:
            break
    return x

def render(key, *, role=None, take=None, timing=None, destination=studio):
    role=role or key
    raw = performance(key,take)
    slot = n(slots[key]['end'] - slots[key]['start'])
    target,pitch,offset = timing or settings[key]
    # Respect a brisk delivery. Only stretch a short call enough to support its lower register.
    speed = max(len(raw)/n(target), .94)
    def channel(shift):
        vocal = warp(raw,shift,speed)
        if len(vocal)+n(offset+.055)>slot:
            raise ValueError((key,'overrun',len(vocal)/SR))
        return delay(fit(fade(vocal,.004,.009),slot),offset)
    dry = match(np.column_stack([channel(0)]*2))
    lead = norm(bp(channel(pitch),75,10600))
    # Keep the voiced attacks above the breaths without crushing the performance.
    lead *= np.clip((.19+envelope(lead,.045))**(-.32),.63,1.65)
    lead = norm(bell(bell(lead,2650,.94,2.35),460,1.3,-1.35))
    core = norm(np.tanh(.47*lead))
    rng = np.random.default_rng(7300+int(key[1:]))
    t = np.arange(slot)/SR
    space = np.zeros((slot,2))
    def reflections(x,level,rt,hi,taps):
        space[:] += level*room(x,int(key[1:]),rt,hi,taps)
    def layer(x,level,left,right):
        space[:,0] += delay(x*level,left)
        space[:,1] += delay(x*level,right)
    def second(shift,hi):
        return norm(bp(channel(shift),88,hi))

    if role == 'R006':
        # The enclosure rattles in sympathy with a human shout.
        hull = metal(core,[(121,13,1),(245,10,.74),(568,13,.44),(1175,18,.27)])
        pilot = second(pitch-5.8,1240)
        grille = radio(core+.25*pilot+.21*hull,126,4350,1.38)
        y = .74*core+.48*grille+.31*pilot+.15*hull+.15*switch(rng,t)
        y += .115*grille*np.sin(tau*27*t)
        y += .35*np.sin(tau*(87*t+4*(1-np.exp(-22*t))))*np.exp(-15*t)
        layer(pilot,.135,.019,.033)
        reflections(grille+.34*pilot,.32,.76,3350,[.024,.053,.093])
    elif role == 'R007':
        grille = radio(lead,237,4770,1.59)
        y = .65*core+.69*grille+.23*switch(rng,t)
        y += .14*delay(grille,.015)-.09*delay(grille,.009)
        layer(second(pitch-3.9,2240),.22,.018,.027)
        reflections(grille,.22,.3,3550,[.012,.026,.039])
    elif role == 'R012':
        y = .82*core+.42*radio(lead,180,5400,1.03)+.11*switch(rng,t)
        y += .063*noise(rng,t,1280,5650)*np.exp(-((t-.21)/.21)**2)
        answer = np.interp(t,[0,.46,.83,1.1],[.1,.23,.78,1])
        layer(second(pitch-1.3,3600),.17,.028,.035)
        layer(second(pitch+7,3220),.18*answer,.048,.031)
        layer(second(pitch+12,4500),.075*answer,.063,.077)
        reflections(core,.4,1.22,4800,[.025,.058,.112])
    elif role == 'R014':
        # No synthetic carrier, ring modulation or harmoniser on the Immortal.
        # Keep the inflections and consonants intact. Colour only the reflected sound.
        y = .81*lead+.25*core
        tail = np.interp(t,[0,.48,.98,1.525] if key=='R014' else t[-1]*np.array([0,.31,.64,1]),[.18,.29,1,1])
        echo = metal(core,[(325,9,.54),(765,13,1),(1770,16,.64),(2880,20,.28)])
        layer(echo,.096*tail,.035,.054)
        reflections(.86*core+.14*echo,.18,.61,3600,[.042,.075,.126])
    elif role == 'R015':
        horn = radio(lead,162,4480,1.58)
        y = .67*core+.59*horn+.12*switch(rng,t)
        y *= np.interp(t,[0,.99,1.66,2.18],[1,.92,1.16,1.25])
        layer(second(pitch-4.3,2620),.24,.026,.044)
        layer(horn,.13,.075,.06)
        reflections(.55*core+.45*horn,.41,1.31,4140,[.036,.068,.106,.145])
    else:
        grille = radio(lead,260,4380,1.51)
        phase = 51*t+24*t*t+1.25*np.sin(4.2*t)
        engine = np.tanh(sum(np.sin(tau*phase*j+.23*j)/j**.59 for j in range(1,8)))
        y = .57*core+.79*grille+.26*switch(rng,t)
        y += .26*engine*(1-.54*np.clip(envelope(core),0,1))
        y += .061*noise(rng,t,390,3900)*(.9+.35*np.sin(t*14))
        y += .118*np.sin(tau*1590*t)*np.exp(-((t-t[-1]+.057)/.014)**2)
        reflections(grille,.145,.245,3370,[.013,.031])
    wet = match(fade(f(y[:,None]+space,53,'highpass'),.007,.067))
    for mode,signal in [('combat',wet),('dry',dry)]:
        assert signal.shape == (slot,2) and np.isfinite(signal).all()
        assert abs(loud(signal)+15.1)<.18 and np.max(abs(signal))<.72
        wavfile.write(destination/f'{key}-{mode}.wav',SR,signal.astype('f'))
    print(key, 'voice',round(len(raw)/SR,3),'tempo',round(speed,2),
          'cue',round(slot/SR,3),'LU',round(loud(wet),2))
    return wet

if __name__=='__main__':
    reel = [np.zeros((n(.2),2))]
    for member in cast:
        reel.extend((render(member['id']),np.zeros((n(.54),2))))
    wavfile.write(studio/'reel.wav',SR,np.vstack(reel).astype('f'))
