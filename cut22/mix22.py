"""Build the music bed, M&E with table and radio, and both narrated options."""
from session import *
import csv
spotlights=[
 (0,.18,-3.32),(5.46,6.36,-1.24),(12.28,13.13,-2.84),(19.31,20.14,-3.25),
 (32.86,33.26,-2.09),(45.72,46.19,-3.58),(89.5,90.02,-3.42),(98.48,99.02,-2.96),
 (111.81,112.27,-3.93),(129.23,129.67,-3.4),(155.4,155.83,-4.76),(168.34,168.72,-3.42),
 (186.61,187.13,-3.56),(207.68,208.32,-2.27),(247.18,247.44,-4.85),(262.77,263.09,-3.73),
 (284.18,284.54,-2.58),(291.13,291.46,-2.74),(304.88,305.39,-2.77),
 (313.5,314.09,-1.22),(320.71,321.14,-3.72),(342.13,342.68,-3.74),
 (366.52,367.07,-3.82),(387.71,388.22,-3.79),(398.45,399.11,-3.38),(417.69,418.15,-3.58),
 (430.46,431.36,-2.3),(442.23,442.83,-3.03),(484.61,485.09,-3.1),
 (517.98,518.46,-3.51),(520.82,521.2,-4.44),(566.7,568.3,-2.7),(581.84,583.2,-2.43),
 (585.72,586.77,-3.58),(592.91,593.54,-2.61),(596.57,599,-1.36)]
def bed(album,spoken=True):
    z=album[:count(seconds)].copy()
    vol=np.full(seconds*100,-3.39,'f')
    for a,b,s in lines:
        call=s.startswith('[')
        if not call and not spoken:continue
        g=-10.37 if s.startswith(audition2.table) else -8.98 if call else -6.75
        part=vol[max(0,round(a*100)-5):round(b*100)+7]
        np.minimum(part,g,out=part)
    for a,b,g in spotlights:vol[round(a*100):round(b*100)]=g
    vol=uniform_filter1d(uniform_filter1d(vol,23),12)
    # Carve space for centre speech while the music breathes at the sides.
    center=z.mean(axis=1)
    contour=bell(bell(center,1950,.81,-3.22),420,.72,-1.4)-center
    for i in range(0,len(z),sr*6):
        p=z[i:i+sr*6]
        g=np.interp(np.arange(i,i+len(p))/480,np.arange(len(vol)),vol).astype('f')
        p+=contour[i:i+len(p),None]*np.clip((-g-3.15)/3.8,0,1)[:,None]
        p*=np.power(10,g/20)[:,None]
    return gate(z,0,1.48)
def master22(k,out):
    # Smooth, stereo-linked, 10 ms lookahead control. Safe headroom before AAC.
    assert len(out)==count(599)
    if k=='master':
        # Short plosive in the female take at 03:31.2 creates AAC overshoots.
        # Control that syllable locally to keep the two voices at matched levels.
        env(out,[(0,0),(211.125,0),(211.19,-3.8),(211.30,-3.8),(211.41,0)])
    out=filt(out,25,'highpass')
    out=.98*np.tanh(out*1.07)
    limit(out,.698)
    print(k,round(20*np.log10(level(out)),2),flush=True)
    write(w22/(k+'.wav'),out)
def build():
    album=pcm(w22/'album.wav')
    shared=keep('Table')+load_track('Radio')+load_track('Effects')
    y=bed(album)
    write(w22/'Music.wav',y)
    mix=shared+y
    master22('master',mix+load_track('Narrator'))
    master22('male',mix+load_track('Alternate'))
    del y,mix
    master22('backing',shared+bed(album,False))
    ff('-i',w22/'album.wav','-map_metadata','-1','-metadata','artist=BA Commander','-metadata','title=The Sixth Point | Cut 22','-c:a','libmp3lame','-b:a','320k',out22/'The-Sixth-Point.mp3')
    with (root22/'rides.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(('start','end','level_db'))
        writer.writerows(spotlights)
if __name__=='__main__':build()
