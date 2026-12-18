"""The Sixth Point, second orchestration. Times follow the picture clock in Cut 21."""
from stage import *
import write_score as cue

def signal(s,n,d,g,high=False,side=-1):
    # Onsets land as a single note. Two differently played horn takes then open out.
    base=n-12 if high else n
    P('horn',s,base,d,g-1,side*.27)
    P('mellow',s+.027,base,d*.97,g-4,-side*.43)
    P('tbn',s+.019,base-12,d*.89,g-7,.32)
    if high:
        P('trp',s,n,d,g-3.8,side*.18)
        P('vib',s+.023,n,d*.95,g-9,-side*.33)
        P('vln',s+.024,n,d,g-6,-.51)
    else:
        P('cell',s+.045,n,d,g-6,.36)
    if d>.54 and g>-29:P('blare',s-.02,base,.44,g-6,.3)

def battery(t,g,kind=0,direction=1):
    # A low drum in the centre, two offset skins either side and a pitched beater.
    if kind==0:
        H('taiko',t,g,.04,-5,2)
        H('deep',t+.023,g-3,direction*.44,-7,1.5)
        H('giant',t-.013,g-4,-direction*.51,-3,1.3)
        P('slam',t,29,1.24,g+1)
    elif kind==1:
        H('giant',t,g,direction*.36,-5,1.3)
        H('ten',t+.018,g-4,-direction*.52,-7,1.1)
        H('bd',t-.009,g-3,.14,-5,1.5)
    elif kind==2:
        H('hit',t,g-3,-direction*.41,-4,.84)
        H('ten',t+.028,g-2,direction*.48,-6,.9)
        H('clash',t-.022,g-5,.13,-3,1.5)
        H('deep',t+.005,g,-.22,-6,1.5)
    else:
        H('deep',t,g,direction*.48,kind-6,.93)
        H('rimshot',t+.018,g-5,-direction*.38,kind-7,.68)

def rise(t,d,g):
    # Crescendo through the gap between cues.
    H('splash',t-d,g,.46,-8,d,True)
    H('bow',t-d*.79,g-10,-.62,-9,d*.79,True)
    for j in range(7):
        a=1-j/7
        H('ten',t-.082-d*a*a*.65,g-7+j*1.23,(-1)**j*.34,-9+j,.65)

def movement(t,end,harmony,style,energy,lead=(),meter=4):
    if t==521.25:harmony="DBgs"
    b=(end-t)/len(harmony)/meter
    dark=style in ('tomb','march','machine','catacomb','fracture','shadows')
    war=style in ('charge','flight','clash','return','storm','climb','run','win')
    motor=style in ('machine','march','fracture')
    air=style in ('whisper','glass','elegy','vow')
    anthem=style in ('flight','oath','win','return','choir')
    for i,ch in enumerate(harmony):
        r,l,m,u,v=cue.chords[ch]
        a=t+b*meter*i
        if a>=S.length:return
        last=i==len(harmony)-1
        size=meter*b
        g=(energy[i]-6)*1.17
        side=(-1)**i
        color=(round(t/3)+i)%4
        def note(k,pos,n,d,gain,pan=0,**kw):
            P(k,a+b*pos,n,d*b,g+gain,pan,**kw)
        def drum(k,pos,gain,pan,pitch=0,d=2):
            H(k,a+b*pos,gain+g,pan,pitch,d)
        # Stagger the inner movement and carry the top notes over the bar line.
        if style not in ('glass','catacomb','whisper'):
            note('bass',0,r,meter-.055,-30 if dark else -32,.09,at=.16)
        if not dark:
            note('cell',-.04,l,meter,-35 if war else -33,.31,at=.28)
            if style not in ('whisper','step'):
                note('vln',-.11,u,meter+.07,-36,-.53,at=.38)
                note('vln',.46,v,meter-.39,-38,.38,at=.45)
            if style in ('oath','win','climb','flight','return','clash','call','charge'):
                note('tuba',0,r,2.6,-31,.1)
                note('tbn',.04,l,1.86 if i%2==0 else 2.62,-32,.5)
                if not last:note('mellow',meter-1.44,m,1.41,-32,-.37,at=.29)
            if war or style in ('oath','vow'):
                note('sub',.01,r if r<37 else r-12,meter*.84,-27,at=.12)
        if war or anthem or style in ('charge','climb','storm','oath','call','tomb','march','machine','fracture'):
            # A low pedal carries across stick attacks. The fifth answers the root.
            pedal=r if r<36 else r-12
            note('sub',0,pedal,.92,-22 if not dark else -23,at=.028,rel=.21)
            if war or style=='oath':
                for pos,q in ([(1.5,pedal),(2.5,l-12),(3,pedal)] if i%2==0 else [(1,pedal),(2,pedal),(3.5,l-12)]):
                    if pos<meter and not (last and t==583):note('sub',pos,q,.68,-24,at=.06,rel=.22)
                if energy[i]>=6:
                    note('drive',0,r,.75,-29,0)
                    note('drive',1.5,l,1,-30,0)
        if air:
            # A plucked response to exposed speech, or to the empty space after a casualty.
            quiet=t in (187,241.75,280,305.67,342.75,513.5)
            if not quiet:
                for j,p in enumerate(([r,l,u,m,v] if i%2==0 else [r,m,l,u,m+12])):
                    pos=[0,.46,.95,1.48,2.5][j]
                    note('harp',pos,p,2.8,-30-j*.63+3*(t==544),-.46+.21*j)
                note('vln',.16,u,meter-.18,-37+3*(t==544),-.36,at=.51)
            else:
                note('halo',.04,u,3.5,-36,-.44)
                note('trem',.02,v,meter-.1,-40,.54,at=.39)
            if style in ('vow','elegy'):
                for j,n in enumerate((l,m,u)):
                    S.sing(a+.04*j,n,size*.91,-32+g,.31*(-1)**j,1 if j==1 else 2)
            if style=='glass':S.sing(a,m,size*.93,-39+g,-.25,2)
        if anthem:
            broad=style in ('oath','choir','win') or (t in (313.59,568) and i==0)
            # Give the lower voices a dotted answer while the sopranos hang over them.
            pattern=[(0,1.09,1),(1.48,2.36,0)] if not i%2 else [(0,2.53,0),(3,.69,1)]
            if t in (20,350,431) and i%2:pattern=[(.5,.73,1),(1.5,.73,1),(2.5,1.21,0)]
            if t in (20,350,568):
                pattern=[(.06,2.65,1),(3.23,.46,0)] if not i%2 else [(.25,3.37,0)]
            if t in (155.5,431):
                pattern=([(0,.68,0),(.93,.48,1),(1.47,2.26,0)],[(0,3.29,0)],[(0,1.1,0),(1.52,.75,1),(2.49,1.33,0)],[(0,3.6,1)])[i]
            if t==284.25:pattern=[(0,.58,0),(.77,.51,1),(1.53,.73,0),(2.63,1.17,1)] if not i else [(0,3.71,0)]
            if t==313.59:pattern=[(0,3.51,0)] if not i else [(0,1.51,1),(2,1.6,2)]
            if t==583:pattern=[(0,3.57,0)] if i!=2 else [(0,1.51,1),(2,1.66,0)]
            if (last and style=='win') or t==518.13:pattern=[(0,3.9,0)]
            for pos,d,vow in pattern:
                for j,n in enumerate((l,m,u)):
                    S.sing(a+b*pos+.018*j,n,b*d,g-30+(2 if broad else 0)-j*.83,(-.41,.32,-.21)[j],vow,True)
            if broad or i%2==0:
                S.sing(a+.16,v,size*.86,-32+g,.41,0,at=.48)
                if broad:note('vln',.5,m+12,3.36,-35,.56,at=.38)
        if war or style in ('step','oath','call'):
            # Different bow groups dovetail in 3+3+2, 2+2+3+1 and running sixteenths.
            sparse=style in ('step','call','oath','win')
            stress=([0,3,6],[0,2,5,7],[0,3,5,6],[0,2,4,7])[color]
            if meter==3:stress=[0,3,4]
            for j in range(meter*2):
                strong=j in stress
                if sparse and not strong:continue
                n=(r+12,l,r+12,m,r+12,l,m,l)[j]
                note(('sp','sp2')[j%2],j/2,n,.37 if strong else .26,(-34 if style=='step' else -29) if strong else -35,.32)
                if not sparse and (strong or color%2):
                    note(('vst2','vst')[j%2],j/2,(u,v,l+12,m+12,u,v,u,m+12)[j],.29,-34 if strong else -38,-.52)
                if not sparse and (energy[i]>=7 or style in ('run','climb')):
                    note(('vst','vst2')[j%2],j/2+.25,(m+12,u,v,m+12,u,m+12,v,u)[j],.2,-34 if j%3==1 else -39,.45)
                if strong and style in ('clash','charge','storm','climb') and j!=7:
                    note('stb' if j==0 else 'blare',j/2,l if j==0 else m,.51,-31,.36*side)
            if style=='step':
                for j,n in enumerate((u,m+12,u,v)):note('pizz',j+.47,n,.69,-35,-.42)
            if sparse and not anthem:
                battery(a,-29+g,3,side)
                if i>0:battery(a+b*1.54,-33+g,1,-side)
        if dark:
            # Three descending pitches become the enemy signal. The machine
            # keeps subdividing as more Immortals return.
            note('wraith',-.03,r,meter,-33 if motor else -35,.06,at=.25,rel=.28)
            note('trem',.17,u,meter-.13,-38,.5,at=.56)
            if style!='catacomb':
                note('sub',0,r if r<37 else r-12,meter*.88,-32,at=.076)
                if motor or style=='tomb':
                    note('tbn',.03,l,meter*.64,-31,.35,at=.16)
                    note('tuba',0,r,1.77,-30,-.12)
                pulse=([0,.75,1.5,2,2.75,3.5],[0,.5,1.5,2.25,3,3.75])[i%2] if motor else [0,1.5,2.5]
                if meter==3:pulse=[0,.75,1.5,2,2.5] if i%2 else [0,.5,1.5,2.25]
                if t==388:pulse=([0,1,1.25,2,2.75],[0,.5,1,1.75,2,2.5],[0,1.5,2.25],[0,.33,.66,1.5,2,2.5])[i]
                if t==455:pulse=([0,1,1.75,2.25,3.75],[0,1.5,2.5,3,3.5],[0,.5,1,1.5,2,2.75,3.5],[0,.75,1.5,2.25,3])[i]
                if t==247.25:pulse=[[0,1.5],[0,1,1.5],[0,.75,1.5,2.25],[0,.5,1,1.5,2,2.5],[0,.5,.75,1.5,2,2.25,2.5],[0,.5,.75,1,1.25,1.5,2,2.25,2.5,2.75]][i]
                for j,pos in enumerate(pulse):
                    n=r if j%3!=2 else l
                    note('drive',pos,n,.87,(-25 if j==0 else -28-j%3*1.4),(-1)**j*.17)
                    if j%2==0:
                        drum('damp',pos,-27,-.09,-4,1.1)
                        note('tooth',pos+.012,m,.38,-32,.48*side)
                    if j%2 and motor:
                        drum('rimshot',pos,-34,-.35*side,-3,.67)
                        note('sp2',pos,n+12,.38,-33,.28)
                if motor:
                    for j in range(meter*2):
                        note('tooth',j/2+.23,u,.22,-40+3*(j%3==1),.59*(-1)**j)
                    drum('rattle',1,-39,-.44,-8,.38)
                    drum('giant',1.5,-26,.32,-6)
                    if meter>3:drum('snare',3,-32,.34,-7,1)
                    if style=='fracture' or t==98.9:
                        for p,n in [(0,r+12),(.75,l),(1.5,m),(2.5,l)]:
                            note('blare',p,n,.51,-29,.21*side)
                            note('sp',p,n,.37,-31,-.21*side)
            if i%2==0:
                drum('pipe',0,-32,.39,-14,3.36)
                drum('tin',.04,-38,-.55,-17)
            if style=='catacomb' or i%2 or t==0:
                for j,n in enumerate((v,u,m)):
                    pos=[.1,.86,1.56][j]
                    note('halo',pos,n,3,-32-j*2,.5*(-1)**j)
                    note('halo',pos+.38,n,2.7,-42-j*2,-.55*(-1)**j)
            if style=='catacomb':
                note('bass',.1,r,meter-.21,-34,.16,at=.43)
                note('drive',2,r,1.3,-32,-.29)
                drum('ice',.13,-40,-.45,-8,size*.86)
        if war or motor or style in ('oath','tomb'):
            if not (last and t==583):battery(a,-25+g if war or motor else -26+g,0,side)
            if war and not (last and t==583):
                pats=[[(.75,3,-32),(1.5,1,-26),(2.5,3,-29),(3,2,-26)],
                      [(.5,1,-29),(1,2,-27),(2.5,1,-26),(3.5,3,-29)],
                      [(1,3,-30),(1.5,2,-26),(2,1,-28),(3,2,-27),(3.5,3,-31)],
                      [(.75,3,-29),(1.5,1,-25),(2.25,3,-30),(3,2,-25)]]
                hits=pats[color] if meter==4 else [(.5,3,-31),(1.5,1,-26),(2,2,-27),(2.75,3,-31)]
                for pos,typ,gain in hits:
                    battery(a+pos*b,g+gain,typ,-side)
                if energy[i]>5 and style not in ('win','storm'):
                    for j in range(meter):
                        drum('hiss',j+.5,-50+(j%2)*1.5,-.37,(-3,-1)[j%2],.42)
                if (i%2==1 or last) and energy[i]>=6:
                    for j in range(4):
                        drum(('snare','hit')[j%2],meter-1+j*.25,-36+j*1.59,.32*(-1)**j,-5+j,.71)
            if i==0 and energy[i]>=7:drum('crash',.015,-33,-.34,-4,4)
    for pos,n,d,k,g in lead:
        s=t+b*pos
        if k in ('H','T'):signal(s,n,d*b,g+3.15 if k=='H' else g+4.36,k=='T')
        elif k=='vln':
            P('vln',s,n,d*b,g+2,-.37)
            P('solo',s+.028,n,d*b,g-1,.32)
        else:P(k,s,n,d*b,g+1,-.27)

def phrase(k,a,beat,seq,g,pan):
    for start,n,d in seq:P(k,a+beat*start,n,d*beat,g,pan)

def accents():
    """Hand-played cues and countermelodies outside the repeating metres."""
    # A rising second line attacks in the gaps in the main rhythm.
    for start,stop,score in [(129.5,143,'dxby'),(155.5,168.5,'dbcp'),(291.5,305.67,'gbyA'),
                             (350,367,'dbgcaD'),(431,443,'fbcG'),(467,479,'xXay'),(568,583,'dbgA')]:
        step=(stop-start)/len(score)/16
        for i,key in enumerate(score):
            r,l,m,u,v=cue.chords[key]
            for j in (0,3,6,8,11,14):
                s=start+(i*16+j)*step
                P('sp' if j%2 else 'sp2',s,r+12 if j in (0,6,8,14) else l,step*1.24,-30.8,.26*(-1)**j)
                P('stb',s,m if j in (6,14) else l,step*1.35,-34.6,-.28)
                H('deep',s,-30,.38*(-1)**j,-4-j%3,.7)
                if j in (3,11) and i%2:H('hit',s-.025,-33,-.34,-6,.82)
            for j,q in enumerate([u,m+12,v,u,v,v+5,v,u]):
                if i%2 or i>=2:
                    P(('vst2','vst')[j%2],start+(i*16+8+j)*step,q,step*1.03,-34+j*.32,-.34)
    # The bikes. Play the second pass a third higher, moving the line from
    # the left of the stage to the centre while the chord stays on the right.
    for s,end,keys in [(71,84,'dpbs'),(321,333,'pgbA')]:
        delta=(end-s)/32
        for i,key in enumerate(keys):
            r,l,m,u,v=cue.chords[key]
            base=s+i*8*delta
            for j,n in enumerate([u,l+12,m+12,u,v,m+12,l+12,u]):
                P(('vst','vst2')[j%2],base+delta*j,n,delta*.69,-31 if j in (0,3,6) else -36,-.58+.116*j)
                if j in (2,5,7):P('sp',base+delta*j,l,delta*.67,-33,.25)
            for j in [0,3,6]:
                P('drive',base+delta*j,r,.61,-28.8)
                H('damp',base+delta*j,-30,-.07,-6,.92)
            if i%2:
                H('deep',base+delta*4,-28,.37,-6,1.43)
                H('ten',base+delta*7,-31,-.4,-4,.7)
    # A cold, sliding octave. The war horn is a ring-modulated pair of
    # orchestral gestures pitched below the player's natural range.
    for a,m,d,g in [(33.11,38,2.61,-29),(98.92,38,3.33,-24),(168.54,38,3.81,-28),
                    (208.08,38,2.67,-26),(260.38,38,2.51,-28),(375.03,38,3.25,-28),
                    (388.01,38,2.65,-25),(396.29,38,2.54,-27),(455.03,39,2.76,-26),
                    (461.05,32,2.61,-26),(464.11,33,2.66,-25)]:
        u=clock(d)
        z=[]
        for offset in (0,12):
            voice=desk('tbn',m+offset).mean(axis=1)
            glide=1+.052*np.exp(-u*4)-.13*np.maximum((u/d-.62)/.38,0)**2
            pos=np.cumsum(glide)
            source=np.interp(pos,np.arange(len(voice)),voice).astype('f')
            carrier=sin(u*freq(m)*.5+.18*sin(1.39*u))
            z.append(np.tanh(2.15*source*(.86+.68*carrier)))
        ring=np.stack([z[0]+.5*z[1],z[1]+.5*z[0]],axis=1)
        ring*=np.interp(u/d,[0,.12,.34,.7,1],[.3,1,.61,.93,.35]).astype('f')[:,None]
        S.put('Engine',a,unit(filt(ring,3200)),g,0,.081,.54)
    # In the second encounter a high bowed note moves against the triplets.
    phrase('solo',375,.8125,[(.5,68,2.81),(4,67,3.4),(8,63,1.71),(10,62,1.65),(12,63,1.7),(14,68,1.81)],-33,-.45)
    phrase('trem',388,11/12,[(0,68,2.78),(3,64,2.65),(6,67,2.53),(9,63,2.62)],-30,.41)
    for j in range(4):
        for h in range(9):
            if h in (3,7) and j%2:continue
            s=388+j*2.75+h*2.75/9
            H('rimshot',s,-31 if h%3==0 else -37,.54*(-1)**h,-7+h%3,.47)
            if h in (2,5,8):P('drive',s,[38,37,39,38][j],.31,-29,.24)
    # The same signal comes back without the top note in the last stand.
    phrase('tbn',455,.75,[(0,51,2.31),(2.5,46,1.1),(4,50,2.8),(7,44,.7),(8,44,2.28),(11,48,.71),(12,49,3.44)],-27,.32)
    for j,p in enumerate([51,46,50,44,44,48,49,45]):
        P('halo',455+j*1.5,p+12,1.94,-31,.43*(-1)**j)
        H('iron',455+j*1.5,-35+j*.41,.26*(-1)**j,-18+j,.94)
    # Trumpet answers finish the two halves of the battle and the final cadence.
    for a,b,seq in [(6,.875,[(6.5,65,.48),(7,67,.49),(7.5,69,.42),(8,67,1.92),(10,62,1.35)]),
                    (350,17/24,[(15,67,.79),(16,69,2.54),(19,67,.72),(20,66,2.89)]),
                    (518.13,.78,[(2.62,69,.28),(3,71,.38),(3.5,73,.44),(4,74,1.94)]),
                    (583,.8375,[(2.66,66,.25),(3,69,.42),(3.5,71,.45),(4,74,2.48),(7,71,.8),(8,69,1.87),(10,73,1.66),(12,74,3.27)])]:
        phrase('vib',a,b,seq,-32 if a<500 else -30,.47)
    # Cold open. A machine falters, the brass catches its fifth on the title.
    P('sub',.03,26,2.74,-23,at=.05,rel=1.29)
    P('slam',.021,28,2.43,-19)
    P('tbn',.01,38,2.13,-26,-.29)
    P('tuba',.03,38,1.86,-27,.29)
    H('gong',.03,-29,.28,-8,4.25)
    for j,n in enumerate((62,57,53,52)):
        P('harp',3.04+.52*j,n,1.6,-30+j*.62,-.46+.28*j)
    for a in [6,155.5,284.25,313.59,431,518.13,583]:
        H('clash',a,-28,.21,-5,2.78)
        H('splash',a+.032,-34,.48,-3,2.37)
        for j,n in enumerate([29,36,41,48,57] if a==431 else [34,41,46,53,58] if a==284.25 else [38,45,50,57,62]):
            P('harp',a-.17+.044*j,n,2.68,-31,-.56+.22*j)
    for s,d,g in [(6,1.33,-31),(20,1.82,-30),(33,2.29,-34),(71,1.6,-34),(98.9,2.04,-32),(129.5,2,-31),
                  (155.5,2.33,-30),(174,1.53,-31),(208,1.4,-35),(263,1.9,-32),(280,1.87,-31),(291.5,1.25,-32),
                  (305.59,2.28,-30),(333,1.61,-30),(350,1.15,-33),(388,1.74,-32),(399,1.19,-30),(418,2.27,-33),
                  (431,1.26,-31),(455,1.46,-31),(467,1.42,-33),(485,1.85,-33),(568,2.87,-33),(583,2,-30)]:
        rise(s,d,g)
    phrase('solo',6,.875,[(1.5,69,2.27),(4,70,1.42),(5.5,69,.52),(6,65,1.82),(8,67,3.31),(11.5,65,.51),(12,64,3.25)],-32,.42)
    phrase('horn',20,.8125,[(0,50,2.7),(3,53,.72),(4,58,2.61),(7,57,.71),(8,55,2.9),(11,52,.89),(12,50,3.1)],-29,-.36)
    # The three-note mechanical figure, later heard beneath the humans.
    for a,beat,g in [(33,.8125,-28),(59,.75,-32),(98.9,.819,-27),(174,.8125,-29),(388,.9167,-29),(455,.75,-27)]:
        phrase('cell',a,beat,[(0,50,1.31),(1.5,51,.84),(2.5,44,1.24),(4,46,2.73),(7,43,.84)],g,.16)
        phrase('wraith',a,beat,[(0,38,1.34),(1.5,39,.83),(2.5,32,1.23),(4,34,2.75)],g-4,-.27)
    # A solo answer to the hammers. The brass only takes it back at the charge.
    phrase('mellow',116.5,.8125,[(0,46,3.02),(4,48,1.66),(6,53,1.73),(8,55,1.32),(9.5,50,2.08),(12,52,3.61)],-28,.33)
    phrase('horn',129.5,.84375,[(0,50,1.39),(1.5,57,1.77),(4,56,2.72),(7,51,.72),(8,50,3.08),(12,49,3.48)],-28,-.32)
    phrase('solo',143,.78125,[(1.5,65,2.16),(4,67,3.1),(7.5,69,.53),(8,70,1.87),(10,65,1.42),(12,64,1.82),(14,69,1.63)],-32,.37)
    # Standing wave under the interrupt, then the reanimation engine restarts.
    P('halo',202.19,74,4.37,-37,-.36)
    P('wraith',203.27,38,4.68,-39,.13,at=1.73,rel=.78)
    phrase('solo',217,.75,[(0,69,3),(3,67,.87),(4,67,2.87),(7,65,.85),(8,62,3.68),(12,64,3.42)],-33,-.49)
    for j,n in enumerate([50,51,48,49,44,50]):
        a=247.25+j*2.625
        for h in range(j+1):
            P('halo',a+.435*h,n+12,1.37,-39+j*.92-h*.38,.5*(-1)**h)
    P('slam',263,36,2.65,-24)
    H('gong',263.04,-32,-.4,-7,4.9)
    phrase('solo',263,10/12,[(0,67,2.37),(2.5,63,1.17),(4,62,2.77),(7,58,.84),(8,63,3.39)],-28,.27)
    # The Guard take the eight. Their choir climbs above the last saves.
    for i,(n,m) in enumerate(((43,58),(46,62),(43,61),(45,64))):
        a=291.5+i*14.17/4
        for p,d in [(0,.81),(1.5,1.48 if i<3 else 2.07)]:
            S.sing(a+p*.885,n,d*.885,-32+i,-.35,1,True)
            S.sing(a+p*.885+.04,m,d*.885,-34+i,.39,0,True)
    # Shatter, after the last consonant of the call. No pre-echo or roll under "Dead".
    P('sub',313.59,26,3.18,-20,at=.045,rel=1.78)
    P('slam',313.59,26,2.86,-18)
    H('iron',313.612,-25,-.37,-12,4)
    H('taiko',313.602,-22,.19,-8,3.2)
    H('bellTree',313.67,-34,-.46,-13,3.82)
    H('bow',313.77,-33,.32,-12,3.02)
    for j,n in enumerate([74,69,65,62,57,50,45]):
        P('halo',313.67+j*.123,n,2.27,-30-j*.75,(-1)**j*.64)
    phrase('solo',313.59,.92625,[(0,74,3.51),(4,70,1.64),(6,65,1.94)],-31,.41)
    phrase('mellow',333,.8125,[(0,57,2.75),(3,55,1.74),(5,50,.82),(6,53,2.75)],-27,-.27)
    phrase('solo',350,17/24,[(1.5,69,2.24),(4,70,2.48),(7,69,.84),(8,67,3.74),(12,64,1.77),(14,67,1.8),(16,69,2.61),(19,67,.75),(20,66,3.67)],-32,.36)
    P('tuba',399,31,2.78,-26,.07)
    phrase('solo',399,.875,[(0,62,2.65),(3,58,.79),(4,60,3.05)],-31,.37)
    # Opposing calls on opposite edges.
    for i,n in enumerate([62,69,70,65,67,74,72,69]):
        P('solo' if i<4 else 'mellow',485.54+i*1.625,n if i<4 else n-12,.93,-32,.61 if i<4 else -.6)
    for t,n in [(505.22,55),(506.36,58),(508.13,57)]:
        P('halo',t,n,3.53,-28,.29)
        P('harp',t+.015,n-12,2.34,-29,-.31)
    # Let the victory phrase follow the announcer into the next shot.
    signal(521.25,74,1.85,-26,True)
    P('tuba',521.25,38,1.71,-30,.2)
    P('ah',521.25,66,1.84,-31,.45)
    P('ah',521.27,57,1.84,-31,-.45)
    phrase('solo',523.13,.922,[(0,69,1.73),(2,65,2.74),(5,62,.84),(6,58,3.58),(10,64,3.23)],-32,.33)
    phrase('cell',544,1,[(0,50,3.09),(4,53,2.58),(7,50,.83),(8,46,3.64),(12,48,2.74),(15,52,.83),(16,57,2.54),(19,52,.83),(20,50,3.74)],-32,.34)
    phrase('solo',556,1,[(0,67,3.17),(4,64,2.7),(7,62,.74),(8,65,2.81),(11,64,.84)],-34,-.35)
    phrase('solo',568,.9375,[(0,62,1.25),(1.5,69,2.17),(4,70,2.15),(6.5,65,1.21),(8,67,3.72),(12,64,2.68),(15,61,.86)],-31,.4)
    P('sub',593.075,26,4.8,-24,at=.03,rel=3.4)
    H('gong',593.06,-30,.19,-7,6.3)
    P('tuba',593.07,38,4.21,-32,.11,rel=1.86)
    P('harp',596.57,62,3.27,-31,-.27,rel=1.27)
    P('halo',596.62,74,3.3,-36,.42,rel=1.91)

if __name__=='__main__':
    S=Players(600)
    P,H=S.play,S.hit
    cue.S=S
    cue.movement=movement
    cue.opening()
    print('Title done',flush=True)
    cue.rest()
    accents()
    S.save()
