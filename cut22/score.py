"""The Sixth Point, film arrangement. Additional live-note parts on the original performance clock."""
from session import *
import mix as hall
from write_score import chords

class Overdub(Players):
    # Sum into submixes so the individual groups can be auditioned and trimmed.
    def __init__(self):
        self.length=600
        self.rng=random.Random(2202)
        self.air=unit(filt(np.random.default_rng(44).standard_normal((sr,2)).astype('f'),4900))
        self.group={k:np.zeros((count(600),2),'f') for k in ('Anthem','Motion','Steel')}
        self.buses={k:self.group['Anthem' if k in ('Choir','Brass','Harp') else 'Motion' if k in ('Strings','Battery') else 'Steel'] for k in sections}

def compose():
    S=Overdub()
    P,H=S.play,S.hit
    def high(a,beat,notes,level=-28,side=-1):
        for start,n,d in notes:
            t=a+start*beat
            P('vln',t,n,d*beat,level,side*.6)
            P('solo',t+.024,n,d*beat,level-4,-side*.46)
            P('mellow',t,n-12,d*beat,level-4,.27)
    def salute(a,b,pattern,level=-27):
        for pos,n,d in pattern:
            s=a+b*pos
            P('blare',s,n,min(.5,b*d),level,-.34)
            P('stb',s+.014,n-12,min(.53,b*d),level-1.5,.51)
            if d>=.66:
                P('horn',s,n,d*b,level-1,.27)
                P('trp',s+.02,n+12,d*b,level-5,-.44)
    # The opening shape, its answer in the middle and the complete cadence at the end.
    P('wraith',.008,38,2.64,-28,.16,at=.05,rel=1.32)
    P('trem',.11,63,2.69,-28,-.48,at=.38,rel=1.53)
    P('sub',2.95,26,2.74,-29,.02,at=.5,rel=.51)
    P('tbn',3.05,45,2.35,-29,.28,at=.37,rel=.68)
    H('bow',3.26,-33,-.49,-13,2.47,True)
    for j in range(3):
        P('trem',4.08+j*.36,57+j*2,.75,-35+j*1.85,.39*(-1)**j,at=.14)
    salute(6,.875,[(0,50,.74),(.94,50,.31),(1.5,57,1.57),(3.5,58,.36),(4,62,1.94)],-26)
    high(6,.875,[(8,70,1.34),(9.5,69,.54),(10,67,1.82),(12,69,1.24),(13.5,64,2.3)])
    salute(20,.8125,[(0,50,.86),(1,50,.36),(1.5,57,1.52),(4,58,1.67),(6,53,1.48),(8,55,2.36)],-29)
    high(112,1.125,[(0,62,1.4),(1.5,65,1.2),(3,69,.81)],-30)
    salute(129.5,.84375,[(0,50,1.24),(1.5,57,1.27),(3,57,.32),(4,56,1.47),(7,51,.53),(8,50,1.24)],-28)
    high(155.5,.8125,[(0,69,1.17),(1.5,74,1.77),(4,70,1.29),(5.5,69,.41),(6,65,1.47),(8,67,2.36),(10.5,64,1.37),(12,67,1.29),(13.5,69,1.25),(15,74,.65)],-29)
    high(284.25,.90625,[(0,70,1),(1.5,74,1.16),(3,70,.64),(4,72,2.77),(7,69,.78)],-27)
    salute(291.5,14.17/16,[(0,55,1.1),(1.5,62,1.64),(4,58,1.42),(7,57,.62),(8,55,1),(9.5,52,.65),(12,49,1.22),(13.5,52,.6),(14.5,57,.48)],-27)
    # Chorus resolves upwards only after "Dead".
    high(313.59,.92625,[(0,69,1.36),(1.5,74,2.16),(4,70,2.77),(7,65,.85)],-26)
    salute(350,17/24,[(0,50,.6),(.75,50,.37),(1.5,57,1.97),(4,58,1.8),(7,62,.74),(8,58,1.39),(9.5,55,1.52)],-29)
    high(418,.8125,[(4,65,1.27),(5.5,70,1.9),(8,72,2.24),(11,67,.75),(12,69,3.52)],-30,1)
    salute(431,.75,[(0,53,1.32),(1.5,57,1.39),(3,57,.55),(4,58,1.93),(6,53,1.49),(8,55,2.67),(11,60,.6),(12,59,2.66)],-27)
    # An answering figure travels between opposite flanks.
    for i,p in enumerate([62,69,70,65,67,74,72,69]):
        P('harp',485+i*1.625,p,1.43,-29,.64*(-1)**i)
        P('pizz',485.81+i*1.625,p,.53,-31,-.63*(-1)**i)
    salute(518.13,.78,[(0,50,1.26),(1.5,57,.78),(2.5,57,.33),(3,59,.46),(3.5,61,.32),(4,62,1.78)],-26)
    high(568,.9375,[(0,65,1.26),(1.5,69,2.05),(4,70,2.3),(6.5,69,.5),(7,65,.76),(8,67,2.51),(11,62,.87),(12,64,2.42),(15,69,.67)],-29)
    salute(583,.8375,[(0,50,.74),(.96,50,.4),(1.5,57,1.68),(3.5,59,.42),(4,62,1.97),(7,59,.68),(8,57,1.53),(10,52,1.1),(11.5,49,.29),(12,50,3.02)],-26)
    # Low choral answers alternate with short statements in the treble.
    for a,b,noteset in [(6,.875,[50,50,46,43]),(155.5,.8125,[50,46,48,50]),(284.25,.90625,[46,41]),
                       (313.59,.92625,[50,46]),(431,.75,[41,46,48,43]),(583,.8375,[50,43,45,50])]:
        for j,n in enumerate(noteset):
            t=a+j*4*b
            for p,d in ([(0,.82),(1.47,.8),(2.5,1.28)] if j%2==0 else [(0,2.82)]):
                if a==313.59 and j==0:continue
                S.sing(t+p*b,n,d*b,-29,.46,1,True)
                S.sing(t+p*b+.035,n+12,d*b,-32,-.44,0,True)
        if a in (313.59,583,155.5):
            t=a if a!=583 else 593.05
            S.sing(t,69,2.42,-29,-.47,0,True,rel=.81)
            S.sing(t+.13,74,2.26,-31,.35,0,False,at=.37,rel=.87)
    print('Antiphonal section ready',flush=True)
    # Displaced sixteenth-note attacks, with a three-stroke lead-in on alternate bars.
    for start,end,harmony,weight in [(6,20,'dbgs',-3),(20,33,'dBcs',-2),(71,84,'dpbs',-2),(129.5,143,'dxby',0),
              (143,155.5,'dgba',-2),(155.5,168.5,'dbcp',0),(174,187,'Xexy',-1),(217,229,'dgbs',-2),
              (273,280,'gA',-1),(284.25,291.5,'bf',0),(291.5,305.67,'gbyA',1),(321,333,'pgbA',-3),
              (350,367,'dbgcaD',0),(418,431,'dBcs',-2),(431,443,'fbcG',0),(467,479,'xXay',-1),
              (485,498,'dbga',-2),(568,583,'dbgA',-1),(583,593.05,'DGA',0)]:
        d=(end-start)/len(harmony)/16
        for j,k in enumerate(harmony):
            s=start+d*16*j
            r,l,m,u,v=chords[k]
            pattern=([0,3,6,8,11,14],[0,4,7,10,12,15],[0,3,5,8,10,13],[0,2,6,9,12,14])[(j+int(start))%4]
            for i,p in enumerate(pattern):
                t=s+d*p
                P('sp2' if i%2 else 'sp',t+d*.05,[r+12,l,m,r+12,m,l][i],1.33*d,-30+weight-i%3,-.32)
                P('vst2' if i%2 else 'vst',t+1.025*d,[u,m+12,u,v,l+12,m+12][i],1.03*d,-33+weight-i%3,.49)
                if i in (1,3,5):
                    H('giant',t-.023,-31+weight,.44,-7+i,.84)
                    H('ten',t+.014,-32+weight,-.38,-7,.74)
                if i==2 or i==4:
                    H('hit',t,-35+weight,.16*(-1)**j,-6,.8)
            if j%2:
                for k in range(3):H('snare',s+(14.5+k/2)*d,-39+k*2+weight,.38*(-1)**k,-5+k,.53)
            if j==len(harmony)-1 and start in (20,155.5,291.5,568):
                H('roll',end-1.51,-31,.35,-6,1.46,True)
    # Narrow interlocking metallic pulses. Decay and direction change across the field.
    for start,end,keys,sharp in [(33,46,'xevX',0),(59,71,'zeXx',-6),(98.9,112,'xrvX',1),(174,187,'Xexy',0),
                (208,217,'xve',1),(229,241.75,'zebx',-3),(247.25,263,'xezvrX',1),(375,388,'xzex',-1),
                (388,399,'xveX',1),(406,418,'eXzb',-3),(455,467,'exry',1)]:
        step=(end-start)/len(keys)/12
        for i,k in enumerate(keys):
            a=start+i*step*12
            r,l,m,u,v=chords[k]
            for p in ([0,2,3,5,8,9] if i%2==0 else [0,1,4,6,7,10,11]):
                pan=.6*math.sin(p*.72+i)
                P('tooth',a+step*p,l if p%3 else r,.26,-37+sharp,pan)
                if p%3: P('drive',a+step*p,r if p%2 else l,step*1.32,-32+sharp,pan*.72)
            for j,n in enumerate((u,v,m+12)):
                P('halo',a+step*(1+3*j),n,step*6,-34+sharp-j*.84,.55*(-1)**j)
                P('pizz',a+step*(1.1+3*j),n,step*1.81,-34+sharp,-.54*(-1)**j)
            H('pipe',a+step*6,-36,.42*(-1)**i,-21+i,1.41)
    return S.group

def build():
    # Read the previous raw hall print once. The approved score remains untouched.
    groups=compose()
    performance=tmp/'room.wav'
    r,y=wavfile.read(performance)
    assert r==sr and y.shape==(count(600),2)
    for name,gain,wet in [('Anthem',1.18,.29),('Motion',1.07,.22),('Steel',1,.19)]:
        z=filt(groups.pop(name),67 if name!='Steel' else 53,'highpass')
        wavfile.write(w22/(name+'.wav'),sr,z)
        for ch in range(2):
            y[:,ch]+=gain*(z[:,ch]+wet*oaconvolve(z[:,ch],hall.room(312+ch))[:len(y)])
    # Conduct the transition into each reveal. Keep the collision off the live mics.
    env(y,[(0,.6),(3.6,0),(5.42,-2.1),(5.86,-8),(6,.97),(12,.19),(19,0),(32.78,-2),(33,.81),(38,0),
           (90,-.6),(97.86,-1.8),(98.7,-6.2),(98.9,1),(105,.13),(141,0),(154.99,-2.6),(155.5,.8),(163,0),
           (185,0),(187,-1.4),(189,-4.8),(194.4,-4.8),(195,0),(202,-1.6),(207.6,-2),(208,1),(214,0),
           (240,0),(241.78,-2),(247,-2),(247.25,0),(262,.72),(263,-1.65),(269,.02),(279.2,0),(280,-4),
           (283.98,-3),(284.25,1.2),(290,0),(303,.84),(305.61,0),(305.9,-3),(312,-5),(313.57,-5),
           (313.59,1.75),(316,.78),(320,0),(342,0),(343,-2.7),(349.8,-2.7),(350,.4),(364,.21),(369,-1),
           (374,0),(397,0),(399,-1.9),(405,0),(428,0),(430.88,-2.3),(431,1.1),(438,0),(470,-.25),
           (498,-1.17),(504.9,-2),(505.22,.3),(510,0),(514,-1),(517.87,-5.8),(518.13,1.23),(522,.43),
           (524,0),(543,-.3),(544,-1.93),(566.4,-2.2),(568,.26),(582,.29),(583,.84),(592.84,-1.64),(593.05,.91),(597,.2),(600,0)])
    hall.tmp=w22
    hall.master(y)

if __name__=='__main__':build()
