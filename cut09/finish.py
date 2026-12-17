"""Cut 11. Use the original table mics in their verified windows.
All envelopes use seconds on the final film clock, stereo sample pairs at 48 kHz.
"""
from audio import *
import timeline as edit

def window(data,a,b,seconds=.08):
    i,j=round(a*sr),round(b*sr)
    n=j-i
    env=np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(seconds*sr),0,1)
    return data[i:j],(.5-.5*np.cos(env*np.pi)).astype('f')[:,None]

def gain(y,knots):
    # Interpolate in log level with 10 ms breakpoints and sample-level ramps.
    xs,ys=zip(*knots)
    for i in range(0,len(y),sr*5):
        chunk=y[i:i+sr*5]
        change=np.interp((np.arange(len(chunk))+i)/sr,xs,ys)
        chunk*=np.power(10.,change/20).astype('f')[:,None]
def dynamics(bed):
    gain(bed,[(0,-.9),(8,-.6),(18,-2),(58,-1),(61,-3),(96,-2),
             (101,-5),(105,-6),(106.62,0),(109,0),(113,-2),(131,-2),(133,0),
             (136,-1.8),(142.65,-2),(143.15,.6),(144.35,-1.2),(156,-1.6),
             (165,-3),(179,-.6),(185,-1.6),(198,-3),(202,-2),(206.31,-3),
             (206.6,.8),(208.27,.3),(209,-2.5),(229,-2.5),(241,-1.6),
             (257,-2),(264,-3.5),(272,-.8),(282,-1),(289,-3.8),
             (291,-4),(299.3,-4),(299.54,1.65),(300.11,.5),(300.6,-3),
             (308,-2),(320,-2.8),(325,-.1),(328,-.6),(330,-2.3),
             (360,-2),(368,-.6),(381,-2.25),(408,-2.4),(421,-.6),(431,-1.8),
             (441,-3),(447,-.8),(454,-.9),(455,-2),(460,-.4),(466,-1.5),
             (467.9,-4.6),(470.76,-.3),(471,-.3),(473,-3),(505,-2.8),
             (516,-3.3),(526,-1.9),(533,-2.2),(534.6,0),(538,0)])
    # Use only one aligned mic signal. The quieter contribution of the prior
    # mix supplies ambience underneath. Control tray transients separately.
    for k,(a,b) in edit.slots.items():
        if k in edit.live:
            rate,pcm=wavfile.read(edit.previous/'shots'/(k[1:]+'.wav'))
            part,env=window(bed,a,b,.061)
            assert rate==sr and pcm.ndim==1 and len(part)==len(pcm)
            mic=clean(pcm.astype('f')/32768.,92)
            mic=mic+.21*clean(mic,2050)
            rms=np.sqrt(uniform_filter1d(mic**2,6720).clip(1e-10))
            norm=np.clip((np.percentile(rms,88)/rms)**.48,.5,2.35)
            mic*=uniform_filter1d(norm,4320)
            speech=scale(mic,{'@hits':-21.7,'@rise':-20.7,'@eight':-20.5,'@ones':-19.5}[k],1.85)
            speech=.59*np.tanh(speech/.59)
            part+=env*(speech[:,None]-.72*part)
        else:
            part,env=window(bed,a,b,.07)
            target=-17.6 if k=='@victory' else -18.1
            part*=1+env*(np.clip(db(target)/level(part),.55,1.38)-1)
    # The stream mic catches the beginning of the next question after "Dead."
    # Close in the pause, then let the original shockwave hit on its frame.
    gain(bed,[(0,0),(298.95,0),(299.16,-26),(299.48,-26),(299.54,0),(539,0)])
    # A small metallic tick at the tally. Leave live table dialogue untouched.
    t=np.arange(int(sr*.38),dtype='f')/sr
    for i,start in enumerate([455.52,456.99,459.49,464.55,467.35]):
        z=sum(np.sin(2*np.pi*t*(392 if i<3 else 293.66)*q)*np.exp(-t*d)/q
              for q,d in [(1,12),(2.02,21),(3.51,19)])
        place(bed,start,scale(z,-36.5),(-.39,.0,.39,-.15,.15)[i])
    # A narrow engine pass following the Speeder's leftward crossing.
    t=np.arange(3*sr,dtype='f')/sr
    sweep=(np.sin(2*np.pi*(133*t-12*t*t))+.28*np.sin(2*np.pi*(401*t-24*t*t)))*np.sin(t*np.pi/3)
    for j in [0,1]:
        part=bed[331*sr:334*sr,j]
        part+=scale(sweep,-33)*(.35+.65*(t/3 if j==0 else 1-t/3))

def blend(new,bed,duck,folder):
    gain(new,[(0,0),(8,-.3),(11,-1),(58,-1.5),(66,-1.9),(95,-1.6),
            (100,-2.9),(104,-3.2),(106.86,-.4),(115,-1.15),(130,-1.3),
            (137,-.7),(159,-.9),(181,-.4),(193,-1.6),(206,-2.3),(215,-1.4),
            (227,-1.45),(245,-1),(265,-1.15),(280,-.3),(288,-1.7),(307,-1.2),
            (330,-1.5),(371,-.9),(398,-1.1),(434,-.65),(460,-.6),(468,.1),
            (471,-.6),(474,-2.0),(503,-1.8),(510,-.8),(514,-1.3),(519,-1.7),
            (534,-1.5),(539,-1.5)])
    # Look ahead 80 ms. Release before a microphone or speaker takes the floor.
    shape=uniform_filter1d(maximum_filter1d(duck,14),23)
    for key,(a,b) in edit.slots.items():
        i,j=int(100*a),round(b*100)
        shape[i:j]=0
    shape=uniform_filter1d(shape,8)
    for i in range(0,len(new),sr*5):
        end=min(i+5*sr,len(new))
        factor=(1-.36*shape[i//480:end//480]).repeat(480)
        new[i:end]*=.97
        new[i:end]+=bed[i:end]*factor[:,None]
    return new
