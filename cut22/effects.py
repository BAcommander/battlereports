"""New sync effects. The only vocal hits are the project's two CC0 casualty takes."""
from session import *
import csv
rng=np.random.default_rng(220)
def noise(t,lo,hi):return unit(filt(filt(rng.standard_normal(len(t)).astype('f'),hi),lo,'highpass'))
def create():
    bus=blank()
    log=[]
    def fx(label,s,y,g,p=0,fade=.004,tail=.041):
        log.append([round(s,4),label,round(len(y)/sr,4),g,round(p,3),fade,tail])
        ref=max(level(y[:min(len(y),count(.28))]),level(y)*.85,abs(y).max()/8)
        position(bus,s,y/ref,g,p,fade,tail)
    def steel(s,p,g=-28):
        y=pitched('pipe',-13)[:count(.87)]
        fx('Armour',s,y,g,p,.001,.26)
        fx('Armour body',s+.014,pitched('iron',-9)[:count(.93)],g+1,-p*.35,.003,.42)
    def shot(s,p,g,kind):
        t=clock(.82 if kind!='bolt' else .48)
        if kind=='bolt':
            y=(.64*noise(t,1300,8100)+noise(t,90,520))*np.exp(-t*36)+sin(82*t-1.4*np.exp(-t*49))*np.exp(-20*t)
        elif kind=='beam':
            c=168*t-6.3*np.exp(-23*t)-46*t*t
            y=(np.tanh(2.1*sin(c+.59*sin(1.54*c)))+.46*noise(t,650,3700))*np.exp(-6*t)
        else:
            y=noise(t,80,1400)*np.exp(-9*t)+noise(t,2000,6400)*np.exp(-33*t)+sin(55*t-1.24*np.exp(-43*t))*np.exp(-6*t)
        fx(kind,s,y,g,p,.0015,.044)
    def flight(s,d,p,g):
        t=clock(d)
        air=noise(t,111,1440)*.72+noise(t,2380,4930)*.21
        u=t/d
        c=190*t-72*t*u
        y=(air+.7*sin(c)+.46*sin(c*1.506))*np.exp(-((u-.53)/.29)**2)
        pan=.64*p*(2*u-1)
        fx('Flyby',s,y[:,None]*np.sqrt(np.stack([1-pan,1+pan],axis=1)),g,0,.12,d*.31)
    def engine(s,d,p,g):
        t=clock(d)
        u=t/d
        pitch=40+22*u+7*sin(1.62*u-.18)-10*np.exp(-((u-.52)/.034)**2)
        c=np.cumsum(pitch/sr,dtype='d')
        body=sin(c)+.76*sin(2.003*c)+.36*sin(4.007*c)+.27*sin(6*c)+.17*sin(c*9)
        y=np.tanh(body*(1.32+.42*sin(2*u)))+.28*noise(t,105,1700)*(.6+.31*sin(c*2))+.18*sin(c*3.024)
        y=y.astype('f')*(.64+.25*sin(.82*u-.1)+.1*sin(u*2.78))
        pan=p*(.31+u*.4)
        fx('Outrider engine',s,y[:,None]*np.sqrt(np.stack([1-pan,1+pan],axis=1)),g,0,.4,d*.26)
    def debris(s,g):
        for k in range(15):
            t=clock(.54)
            q=rng.uniform(540,2880)
            y=(sin(t*q)+.56*sin(t*q*1.79)+.27*noise(t,700,6500))*np.exp(-t*rng.uniform(11,29))
            fx('Fragments',s+rng.uniform(.02,.82),y,g-rng.uniform(0,6),rng.uniform(-.88,.88),.001,.15)
    def rupture(s,p,g,scale=1):
        t=clock(2.25*scale)
        y=(noise(t,45,420)+.58*sin(48*t-1.96*np.exp(-t*31)))*np.exp(-3.3*t/scale)
        y+=.65*noise(t,1070,8300)*np.exp(-10*t/scale)
        fx('Rupture',s,y,g,p,.002,.49)
        for j in range(3):
            x=noise(t,135+j*64,1700)*np.exp(-t*(3.5+j)/scale)
            fx('Reflection',s+[.045,.11,.19][j],x,g-6-j*2,(-1)**j*.57,.019,.41)
    # A little air at the breach, gear lock on the title, an engine pass on the right.
    flight(.26,2.32,1,-34)
    steel(5.998,-.17,-26)
    flight(19.56,1.79,-1,-35)
    engine(27.87,2.49,.64,-30)
    shot(33.08,.44,-31,'beam')
    engine(72.46,6.42,.82,-24.5)
    engine(73.64,4.85,.29,-29)
    flight(74.37,2.32,1,-30)
    flight(96.98,1.82,-1,-30)
    rupture(98.916,.42,-23,.79)
    for j in range(3):shot(104.48+j*.29,.35,-32,'beam')
    steel(112.02,-.37,-30)
    for j in range(3):steel(117.08+j*.39,.48,-31-j)
    shot(130.74,.49,-26,'beam')
    shot(131.32,.38,-27,'beam')
    for t in (133.91,136.74,138.77,140.5,147.61,148.96,149.43):steel(t,.47,-31)
    engine(145.58,2.71,.51,-30)
    flight(161.95,3.95,-1,-29)
    shot(168.61,.39,-31,'beam')
    for j in range(3):shot(175.27+j*.14,-.31,-27.5-j,'shell')
    rupture(175.86,.29,-27,.65)
    shot(178.72,-.29,-28,'beam')
    shot(179.31,.31,-30,'shell')
    flight(181.19,3.71,1,-30)
    steel(186.69,.32,-27)
    steel(195.01,.42,-27)
    steel(197.42,.35,-30)
    # Scythe and two hammer blows leave the real dice untouched.
    for a in (211.44,212.15,212.92,219.88,221.11,221.77,222.47):
        flight(a-.19,.39,.85,-32)
        steel(a,.45 if a<217 else -.45,-32)
    for t in [248.62,250.27,251.91,253.23,254.3]:shot(t,-.29,-33,'beam')
    for t in [267.35,267.57,268.02,268.21]:shot(t,-.44,-31,'beam')
    flight(284.29,2.86,-1,-26)
    for t in (287.66,288.17,288.91,290.03,299.02,299.51,300.1,300.68,301.34):
        steel(t,-.41 if t<291 else .4,-31)
    # Hard cut to silence at the dice. Shatter on the first full flash.
    rupture(313.59,.1,-17.8,1.24)
    debris(313.59,-33)
    t=clock(2.89)
    z=sin(66*t-7*t*t+.29*sin(t*21))+.4*sin(142*t-12*t*t)
    fx('Dying arc',313.68,z*np.exp(-t*1.65),-25,.17,.021,.6)
    flight(321.22,3.59,-1,-30)
    for i in range(7):shot(328.18+i*.122,.03,-31.4,'beam')
    for key,t in [('veteran',331.72),('guard',402.29)]:
        x=pcm(repo/f'cut21/music/{key}.wav')
        fx(key+' cry',t,x,-22 if key=='veteran' else -23,.23 if key=='veteran' else -.27,.026,.079)
    shot(335.18,-.22,-29,'shell')
    for j in range(3):
        for i in range(4):shot(339.51+j*.72+i*.095,.25,-28.7-i*.54,'bolt')
    flight(355.92,2.21,-1,-29)
    flight(362.43,2.91,1,-31)
    for t in [364.69,365.37,366.16]:steel(t,-.08,-30)
    for j in range(3):rupture(376.64+j*.54,.45,-30,.45)
    shot(381.3,.37,-26,'shell')
    for t in [386.11,386.28,386.53,389.36,390.08,392.14,392.35,392.65,393.55,394.32]:shot(t,-.43,-30,'beam')
    steel(400.37,-.38,-30)
    engine(418.17,3.49,-.85,-26)
    steel(423.43,-.18,-27)
    flight(424.05,3.14,-1,-31)
    for t in [457.28,457.72,458.01,458.63,458.92,459.25]:shot(t,-.14,-30,'beam')
    engine(486.04,3.46,-.79,-30)
    flight(491.57,2.36,1,-32)
    for i,t in enumerate([505.22,506.36,508.13]):
        x=clock(1.24)
        y=sin(x*[392,466.16,440][i])*np.exp(-x*5.4)
        fx('Objective seal',t,y,-35,-.5+.47*i,.009,.25)
    steel(518.13,.02,-29)
    save('Effects',bus)
    with (root22/'effects.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(('start','effect','length','gain_db','pan','attack','release'))
        writer.writerows(sorted(log))
if __name__=='__main__':create()
