"""The Sixth Point. All pitches, gestures and cue orchestration are original."""
from ensemble import *
from master import mix
# Voicings use concert MIDI pitches, from the double bass to the upper strings.
chords={
'd':(38,45,53,62,69),'D':(38,45,54,62,69),'s':(38,45,52,57,64),
'b':(34,41,50,58,65),'B':(34,41,53,57,62),'g':(31,43,50,58,67),
'c':(36,43,52,60,67),'f':(29,41,48,57,65),'a':(33,45,52,60,69),
'A':(33,45,52,61,64),'e':(39,46,55,58,67),'E':(40,47,55,62,67),
'X':(38,45,51,58,63),'x':(38,44,50,56,63),'y':(33,43,49,58,64),
'h':(35,42,50,59,66),'G':(31,43,50,59,67),'r':(32,44,51,60,63),
'v':(37,44,52,61,68),'p':(38,45,55,62,67),'z':(36,43,51,58,63)}
def movement(t,end,harmony,style,energy,lead=(),meter=4):
    # energy shapes each bar and style chooses instrumentation, with solo lines below.
    beat=(end-t)/len(harmony)/meter
    assert len(harmony)==len(energy)
    for i,ch in enumerate(harmony):
        b=t+beat*meter*i
        bar=beat*meter
        r,l,m,u,v=chords[ch]
        gain=energy[i]-6
        last=i==len(harmony)-1
        P,H=S.play,S.hit
        def note(k,pos,q,d,g,pan=0,**kw):
            P(k,b+pos*beat,q,d*beat,g+gain,pan,**kw)
        def drum(k,pos,g,pan=0,pit=0,d=3):
            H(k,b+pos*beat,g+gain,pan,pit,d)
        metal=style in ('tomb','march','machine','catacomb','fracture','shadows')
        thrust=style in ('march','machine','charge','flight','clash','return','fracture','win','climb')
        brass=style in ('oath','flight','charge','clash','win','return','call','climb')
        voices=style in ('oath','flight','choir','vow','win','return','elegy')
        # Pedal tones and long lines
        if style not in ('whisper','catacomb','glass'):
            note('bass',0,r,meter*.97,-32,.1,at=.22)
        if not metal and style!='glass':
            note('cell',0,l,meter*.97,-34,.29,at=.32)
            if style not in ('whisper','step'):
                note('vln',.04,u,meter-.06,-37,-.52,at=.32)
                note('vln',.05,v,meter-.12,-39,.25,at=.46)
        if brass:
            note('tbn',0,l,meter*.82,-35,.48,at=.09)
            if style!='call':note('tuba',0,r,meter*.72,-34,.21,at=.11)
            if i%2==0 or style in ('charge','clash'):
                note('horn',0,m,meter*.61,-34,-.2)
        if voices:
            vowel='ah' if style in ('oath','win','flight','return') else 'oh' if style in ('vow','choir') else 'oo'
            dur=meter*(.78 if style in ('flight','return') else .95)
            for j,pitch in enumerate([l,m,u,v]):
                if style=='vow' and j==3:continue
                note(vowel,.03*j,pitch,dur,-29+[0,1,0,-3][j],[-.25,.25,-.36,.3][j],at=.15 if thrust else .33)
            if style in ('flight','return') and i%2==0:
                for pitch in (m,u):note('oh',meter-.8,pitch,.54,-32,.07,at=.05)
        if style in ('step','charge','flight','clash','climb','return','win','run','storm'):
            # Changing bow directions, short answers above the low repeating line.
            pattern=[[0,1,1.5,2.5,3,3.5],[0,.5,1.5,2,3,3.5],[0,.5,1,1.5,2,2.5,3,3.5],[0,.75,1.5,2,2.5,3,3.75]][i%4]
            if style in ('step','win'):pattern=[0,1.5,2,3]
            if meter==3:pattern=[0,.5,1.5,2,2.5]
            for j,pos in enumerate(pattern):
                q=[r+12,l,r+12,m,l,r+12,m,l][j]
                note('sp' if j%2 else 'sp2',pos,q,.42,-34+(3 if pos in (0,2) else 0),.24)
                if style not in ('step','win') and (i%2 or energy[i]>6):
                    note('vst2' if j%2 else 'vst',pos,[u,m+12,v,u][j%4],.35,-39+(3 if j%3==0 else 0),-.41)
            if style in ('charge','clash','climb','flight'):
                for pos in ([0,1.5,3] if i%2==0 else [0,2,2.75]):
                    if pos<meter:note('stb',pos,l,.58,-40,.38)
        if metal:
            note('sub',0,r if r<36 else r-12,meter*.9,-33,at=.16)
            note('veil',.04,l,meter-.09,-37,-.22,at=.48,rel=.45)
            if i%2==0:note('trem',0,u,meter*.91,-41,.47,at=.31)
            if style!='catacomb':
                pattern=[0,1.5,2.5] if not thrust else [[0,.75,1.5,2,3.25],[0,1.5,2,2.5,3,3.5]][i%2]
                for j,pos in enumerate(pattern):
                    if pos>=meter:continue
                    note('forge',pos,r if j%3!=2 else l,.98,-28-(j%3)*3,.17*(-1)**j)
                    if j%2==0:drum('damp',pos,-28,-.17,-4,1.1)
            if i%2==0:
                drum('pipe',0,-32,.44,-14 if i%4==0 else -9,3.6)
                drum('tin',.035,-38,-.54,-16,2.6)
            if i%2 or style=='catacomb':
                note('chime',.5,v,3,-36,-.52)
                note('chime',.87,v-12,2.6,-40,.52)
            if style in ('march','machine','fracture'):
                note('tbn',0,l,meter*.74,-35,.42,at=.26)
                for pos in (1,2.75):
                    if pos<meter:drum('rim',pos,-35,.22,-6,1.45)
            if style=='fracture':
                note('stb',0,m,.66,-38,.18)
                note('stb',1.5,m,.52,-39,-.18)
                note('cell',0,l,meter*.88,-32,.36)
            if i%4==1:drum('ice',.1,-41,-.52,-4,bar*.9)
        if style in ('glass','whisper','elegy','vow'):
            if i%2==0:note('chime',.06,u,3.6,-39,.36)
            if style=='glass':
                note('oo',0,m,meter,-40,-.37)
                note('vln',.05,v,meter-.12,-41,.18,at=.58)
        if style in ('oath','tomb','run','storm') or thrust:
            drum('boom',0,-22 if thrust else -25,.04,-2 if i%2==0 else 0)
            if i%2==0:drum('bd',.043,-28,-.1,-5)
            if thrust or style=='storm':
                pats=[[0,1.5,2.5,3],[0,.5,2,3.5],[0,.75,1.5,2,3.5],[0,1,2.5,3,3.5]]
                for j,pos in enumerate(pats[i%4]):
                    if pos>=meter:continue
                    drum('giant' if j%2 else 'deep',pos,-25-(j%3)*2,(-1)**j*.28,-3+j%3,1.6)
                    if j in (0,2) and not metal:
                        drum('bd',pos+.023,-28+j*.6,.13,-5+j,1.45)
                        drum('ten',pos+.046,-31,-.33,-6+j,1.14)
                if style in ('charge','clash','flight','return','win','climb','storm'):
                    for pos in [1,3] if meter==4 else [2]:
                        drum('ten',pos,-31,.26,-3,1.45)
                        drum('snare',pos+.03,-35,-.29,-3,.85)
                    if (i+1)%4==0 and not last:
                        for h in range(3):drum('snare',meter-.75+h*.25,-38+h*2,-.2,h-3,.62)
            if energy[i]>=7 and (i==0 or i%4==0):
                drum('crash',.03,-34,-.29,-2,4)
    for pos,n,d,which,g in lead:
        x=t+pos*beat
        length=beat*d
        if which=='H':
            S.play('horn',x,n,length,g,-.32)
            S.play('tbn',x+.038,n-12,length*.94,g-6,.28)
            S.play('cell',x+.05,n,length*.97,g-8,.37)
        elif which=='T':
            S.play('trp',x,n,length,g-3,-.18)
            S.play('horn',x+.02,n-12,length,g-1,.16)
            S.play('vln',x+.03,n,length,g-7,-.47)
        elif which=='C':
            for dy,pan in [(0,-.25),(12,.35)]:S.play('oh',x,n+dy,length,g-(dy>0)*3,pan)
        else:S.play(which,x,n,length,g,-.21)
def line(seq,voice='H',g=-27,offset=0):
    return [(offset+a,n,d,voice,g) for a,n,d in seq]
def swell(at,d=2,g=-29):
    S.hit('roll',at-d,g,.04,-3,d,True)
    S.hit('crash',at-d*.83,g-6,.37,-4,d*.83,True)
def weight(at,pitch=38,g=-23):
    S.play('fall',at,pitch,2.6,g)
    S.hit('bd',at+.025,g-2,.02,-2,3)
    S.hit('gong',at+.04,g-9,-.16,-5,5)
def opening():
    # The horn melody ends on the second degree. Only the coda answers it.
    movement(0,6,'Xs','tomb',[7,6])
    S.hit('iron',.12,-30,-.24,-7,3.5)
    S.play('oo',.34,50,4.85,-35,-.11)
    swell(6,2.75)
    movement(6,20,'dbgs','oath',[8,7,6,4],line([(0,50,1.3),(1.5,57,1.85),(3.5,58,.5),(4,62,2.65),(7,60,.88),(8,58,1.8),(10,55,1.73),(12,52,3)],'H',-26))
    weight(6)
    movement(20,33,'dBcs','flight',[5,6,5,4],line([(0,57,1.2),(1.5,62,1.9),(4,65,2),(6,62,1.4),(8,64,2),(10,60,1.5)],'vln',-32))
    for j in range(4):
        S.play('forge',29.75+j*.8125,38,.76,-37+j*2,-.31+j*.18)
    S.hit('sus',30.8,-36,.2,-2,2.2,True)
    movement(33,46,'xevX','machine',[6,5,6,4])
    S.hit('iron',33,-29,-.35,-7,3.4)
def rest():
    P,H=S.play,S.hit
    # Deployment, first claim, engine pass. Slow 3/4 under the layout.
    movement(46,59,'dBgs','whisper',[3,3,4,4],line([(0,57,2.6),(3,53,1.8),(5,50,.85),(6,55,2.8),(9,52,2.72)],'cell',-34),3)
    H('bell',45.91,-35,.43,-12,4)
    movement(59,71,'zeXx','shadows',[3,5,5,6])
    P('cell',65,51,2.96,-35,.32)
    swell(71,1.46,-34)
    movement(71,84,'dpbs','step',[5,6,6,5],line([(0,50,1.22),(1.5,57,1.43),(3,55,.73),(4,55,2.75),(8,58,1.41),(10,53,1.22)],'H',-31))
    for j in (71,74.25,77.5):H('damp',j,-27,-.08,-3,1.74)
    movement(84,90,'sy','glass',[5,4])
    H('ice',83.65,-33,-.24,-11,4)
    # Arrival in the backfield. A pitched steel tone stretches and falls away.
    movement(90,98.9,'exX','catacomb',[4,5,6],line([(0,51,3.8),(4,50,4),(8,51,3.24)],'oo',-33))
    H('rum',91.04,-33,.04,-4,4.1)
    H('sus',94.6,-31,.23,-5,4.1,True)
    swell(98.9,2.9,-27)
    movement(98.9,112,'xrvX','march',[9,6,6,5])
    weight(98.9,32)
    H('iron',98.94,-26,.31,-9)
    for j,n in enumerate([56,55,52,51]):
        P('chime',100.25+2.41*j,n+12,3.7,-34,.5*(-1)**j)
    # Hammer squad, then charge. Answer a low unison with upper strings.
    movement(112,116.5,'d','vow',[7],line([(0,50,1),(1,57,1.85),(3,58,.84)]))
    weight(112,38,-26)
    movement(116.5,129.5,'bfga','call',[6,5,5,6],line([(0,58,2.8),(3,60,.79),(4,65,2.2),(6.5,64,1.34),(8,62,2.58),(11,58,.75),(12,57,2.72)],'vln',-30))
    H('roll',126,-27,-.18,-1,3.45,True)
    movement(129.5,143,'dxby','clash',[8,7,6,5],line([(0,62,1.3),(1.5,69,1.4),(4,68,2.55),(7,63,.87),(8,62,2.85),(12,61,3)],'vln',-29))
    weight(129.53,38,-26)
    movement(143,155.5,'dgba','climb',[6,7,7,5],line([(0,50,1.4),(1.5,57,1.95),(4,58,2.75),(7,55,.82),(8,53,3.12),(12,52,2.12)],'H',-28))
    # Assault doctrine. Choir in short answering phrases.
    swell(155.5,1.77)
    movement(155.5,168.5,'dbcp','flight',[8,6,7,5],line([(0,62,1.1),(1.5,69,1.7),(3.5,70,.48),(4,65,2.78),(7,62,.86),(8,67,2.24),(11,64,.77),(12,62,2.89)],'T',-30))
    movement(168.5,174,'xX','catacomb',[5,7])
    H('pipe',168.58,-28,.19,-18,4.25)
    P('sub',168.53,30,4.71,-29,at=.21)
    swell(174,1.7,-30)
    movement(174,187,'Xexy','fracture',[7,7,8,6])
    movement(187,195,'As','glass',[4,1])
    H('damp',187,-28,0,-3,2.24)
    movement(195,202,'db','choir',[6,3],line([(0,45,2),(2,50,1.88),(4,53,2.63)],'horn',-30))
    # No beat behind the interrupt.
    P('veil',201.9,38,4.95,-42,-.21,at=.52,rel=1.23)
    H('sus',206.25,-37,.3,-10,1.72,True)
    movement(208,217,'xve','fracture',[8,6,6],meter=3)
    for j,p in enumerate([50,57,56,51]):
        P('oh',208+1.5*j,p,1.25,-33-j*.7,-.32)
    weight(208,32,-27)
    movement(217,229,'dgbs','run',[6,7,5,3],line([(0,53,2.4),(3,52,.9),(4,50,2.4),(7,46,1),(8,50,2.84),(11,53,.69),(12,52,2.6)],'cell',-28))
    # Reanimation. The metallic rhythm moves in threes, swallowing the brass.
    movement(229,241.75,'zebx','march',[4,5,6,4],meter=3)
    movement(241.75,247.25,'x','glass',[2])
    movement(247.25,263,'xezvrX','machine',[4,5,5,6,7,8],meter=3)
    for j,n in enumerate([51,50,56,55,61,62]):
        P('chime',247.25+j*2.625,n+12,2.5,-33+j*.62,.26*(-1)**j)
        H('tin',247.25+j*2.625+.18,-39+j*.8,.34*(-1)**j,-9+j,1.2)
    weight(254,32,-26)
    movement(263,273,'zgX','elegy',[5,5,4],line([(0,55,3),(4,53,1.76),(6,50,1.78),(8,51,3.42)],'cell',-28))
    # The intervention. The horn answer arrives only after the eight.
    movement(273,280,'gA','storm',[5,7])
    H('sw',278.68,-36,.25,-4,1.24)
    movement(280,284.25,'s','whisper',[1])
    swell(284.25,.74,-36)
    movement(284.25,291.5,'bf','flight',[8,8],line([(0,58,1.34),(1.5,62,1.5),(3,65,.76),(4,69,2.64)],'T',-28))
    movement(291.5,305.67,'gbyA','clash',[6,7,8,9],line([(0,55,1.28),(1.5,62,1.64),(4,58,2.68),(7,57,.79),(8,55,1.76),(10,52,1.42),(12,49,3.35)],'H',-26))
    H('roll',302.32,-26,.19,-2,3.29,True)
    movement(305.67,312.24,'ys','glass',[3,2])
    P('trem',306,64,4.15,-41,.44,at=1.13)
    # The silence after the table call is deliberate. The downbeat follows it.
    weight(313.59,33,-20)
    H('crash',313.64,-27,.04,-6,5.7)
    movement(313.59,321,'db','choir',[8,5],line([(0,50,1.49),(1.5,57,1.87),(4,58,1.83),(6,53,1.66)],'H',-27))
    movement(321,333,'pgbA','step',[5,5,6,7],line([(0,62,3.44),(4,58,2.3),(7,55,.85),(8,53,2.77),(12,52,3.25)],'vln',-33))
    movement(333,342.75,'dgb','charge',[7,6,5],meter=3)
    movement(342.75,350,'fs','whisper',[2,2])
    movement(350,367,'dbgcaD','return',[5,5,6,7,7,7],line([(0,50,1.3),(1.5,57,2),(4,58,2.8),(7,62,.91),(8,58,1.2),(9.5,55,1.85),(12,52,1.4),(14,55,1.38),(16,57,3.27),(20,54,2.55)],'H',-27))
    movement(367,375,'ds','elegy',[5,3])
    H('bell2',367.18,-34,-.33,-12,5)
    # Burrowing and the squad wipe
    movement(375,388,'xzex','shadows',[6,5,5,6])
    H('rum',374.9,-31,-.18,-2,4)
    swell(388,1.94)
    movement(388,399,'xveX','fracture',[7,8,7,7],meter=3)
    weight(399,31,-25)
    movement(399,406,'gz','elegy',[6,4],line([(0,50,3),(4,48,3)],'horn',-30))
    movement(406,418,'eXzb','tomb',[6,5,6,6])
    # First pack's horn signal, now moving into major territory.
    movement(418,431,'dBcs','climb',[5,6,6,7],line([(0,50,1.35),(1.5,57,1.92),(4,58,1.44),(5.5,62,2),(8,60,2.8),(11,55,.8),(12,57,3.02)],'H',-27))
    swell(431,2.15)
    movement(431,443,'fbcG','return',[8,7,8,6],line([(0,65,1.42),(1.5,69,1.95),(4,70,2),(6,65,1.85),(8,67,3.8),(12,71,2.2)],'T',-29))
    movement(443,455,'xzrX','catacomb',[5,4,5,6])
    H('gong',443.12,-34,.25,-6,6)
    movement(455,467,'exry','machine',[6,7,8,6])
    movement(467,479,'xXay','storm',[7,6,6,5],line([(0,56,3.5),(4,58,3.32),(8,57,3.46),(12,55,2.84)],'tbn',-32))
    for j in range(8):
        P('forge',467+j*1.5,[38,44,38,51,33,40,33,37][j],1.1,-31,.25*(-1)**j)
    # Two edges. Answers in opposite stereo positions.
    movement(479,485,'sp','vow',[4,6])
    movement(485,498,'dbga','run',[6,7,6,6])
    for j in range(8):
        P('chime',485.72+j*1.625,[74,69,70,65,67,62,64,69][j],1.75,-37,.45*(-1)**j)
    for n,j in enumerate([50,57,58,53,55,62,60,57]):
        P('horn' if n<4 else 'cell',485+n*1.625,j,1.27,-29,-.42 if n<4 else .44)
    movement(498,505,'yA','catacomb',[3,4])
    movement(505,513.5,'gbA','vow',[5,6,7],meter=3)
    for i,n in enumerate([43,46,45]):H('bell',505.21+i*1.55,-34+i*.7,-.33+i*.31,n-55,3.1)
    H('roll',510.23,-30,.1,-4,3.27,True)
    movement(513.5,517.87,'A','whisper',[3])
    swell(518.13,1.5,-32)
    weight(518.13,38,-25)
    movement(518.13,521.25,'D','oath',[9],line([(0,62,1.45),(1.5,69,2.2)],'T',-26))
    # The debrief leaves the microphone in the foreground.
    movement(521.25,536,'dBgs','elegy',[5,4,4,3],line([(0,57,2.71),(3,53,.67),(4,50,2.78),(8,46,2.21),(11,50,.84),(12,52,2.7)],'cell',-33))
    movement(536,544,'sp','glass',[3,2])
    movement(544,568,'sBgcsd','whisper',[0,-1,0,0,0,1])
    swell(568,2.33,-34)
    # The complete phrase. The bikes bring it home, then the last four notes stand alone.
    movement(568,583,'dbgA','return',[6,7,7,8],line([(0,50,1.31),(1.5,57,1.77),(3.5,58,.51),(4,62,2.81),(7,60,.82),(8,58,1.78),(10,55,1.55),(12,52,1.3),(13.5,57,1.83)],'H',-26))
    movement(583,596.4,'DGAD','win',[8,7,7,9],line([(0,62,1.38),(1.5,69,1.9),(3.5,71,.5),(4,74,2.45),(7,71,.86),(8,69,1.58),(10,64,1.82),(12,62,3.41)],'T',-28))
    weight(593.05,38,-26)
    P('ah',593.13,62,4.33,-31,-.13,at=.2,rel=1.56)
    P('cell',593.15,50,4.55,-31,.13,at=.29,rel=1.74)
    H('bell',593.15,-35,.31,-10,5)

if __name__=='__main__':
    final='--full' in sys.argv
    S=Session(600 if final else 47)
    opening()
    if final:rest()
    mix(S,final)
