"""Printed effects share the visible impact times in sync24. Keep music and VOX isolated."""
from edit24 import *
import sync24 as cue
import audio23 as old
import numpy as np
import csv
from scipy.signal import resample_poly
s=old.s
sr=s.sr
rng=np.random.default_rng(2401)
from numpy import exp,tanh
from session import clock,unit,level,position,db,filt,sin,count
log=[]
def noise(t,lo,hi):
    return unit(filt(filt(rng.normal(size=len(t)).astype('f'),hi),lo,'highpass'))
def emit(t,k,y,g,pan=0,r=.07,attack=.0006):
    y=y.astype('f')
    n=max(level(y[:count(.105)]),level(y)*.85,abs(y).max()/5.3)
    position(bus,t,y/n,g,pan,attack,min(r,.32*len(y)/sr))
    log.append((round(t,4),k,round(len(y)/sr,4),round(g,2),round(pan,2)))
def echo(t,y,g,p):
    for j,(dt,loss) in enumerate([(.047,10),(.121,14),(.204,18)]):
        emit(t+dt,'Wall reflection',filt(y,3400-j*540),g-loss,(-1)**j*(.49+.25*p),.09,.005)
def chips(at,power,pan,n):
    for j in range(n):
        t=clock(.32)
        a=rng.uniform(950,5200)
        y=(sin(a*t)+.6*sin(a*1.68*t)+.68*noise(t,2200,9500))*exp(-t*rng.uniform(21,43))
        emit(at+rng.uniform(.022,.42),'Metal fragments',y,power-rng.uniform(0,6),pan*.36+rng.uniform(-.62,.62))
def smash(at,kind,g,p):
    t=clock(.97)
    # Crozius blows have a short rising rush, then a broad crack over a down-pitched body.
    w=clock(.235)
    air=noise(w,330,2100)+.33*noise(w,2000,6700)
    emit(at-.208,'Swing',air*exp(-((w-.16)/.055)**2),g-7,-p,.035,.034)
    rate={'scythe':.84,'maul':.89,'hammer':1.,'slice':1.24,'wreck':.62}[kind]*rng.uniform(.92,1.07)
    u=t*rate
    low=sin(63*u-3.1*exp(-u*42))+.39*sin(114*u-2.9*exp(-u*39))
    body=tanh(1.8*(low+.45*noise(t,55,470)))*exp(-13*u)
    snap=(noise(t,1350,7700)+.74*noise(t,520,1800))*exp(-u*57)
    ring=sum((.95**j)*sin(u*b)*exp(-u*(7+j*3)) for j,b in enumerate([397,719,1182,1901,2780]))
    y=body+.67*snap+.17*ring+.26*noise(t,94,920)*exp(-u*8)
    if kind=='scythe':y+=.26*sin(235*t-74*t*t+.34*sin(t*427))*exp(-6*t)
    emit(at,kind,y,g,p)
    echo(at,y,g,p)
    chips(at,g-14,p,7)
def blast(at,p):
    t=clock(2.32)
    for offset,pan,g in [(0,p,-16.1),(.071,p-.49,-21.6),(.173,-p,-24.3)]:
        flame=sin(42*t-3.28*exp(-t*34))+.38*sin(78*t-1.88*exp(-t*41))
        y=(flame+.94*noise(t,42,305))*exp(-t*3.55)
        y+=noise(t,250,1610)*exp(-t*6.75)+noise(t,1450,7200)*exp(-t*22)
        emit(at+offset,'Ballistus detonation',s.bell(tanh(y*.8)*exp(-t*.95),2100,.8,-4),g,pan,.36)
    chips(at,-31,p,25)
    emit(at+.09,'Burning hull',noise(t,520,2800)*exp(-1.95*t),-32,p)
def volley(q):
    for j in range(q.count):
        at=q.sec+j*q.gap
        t=clock(.81)
        energy=1+rng.uniform(-.08,.08)
        u=t*energy
        if q.kind in ('cannon','missile','bolter'):
            small=q.kind=='bolter'
            b=100 if small else 51
            k=34 if small else 13
            y=sin(b*u-2.7*exp(-u*62))+.73*noise(t,130,870)+.71*noise(t,1500,6500)*exp(-t*24)
            if q.kind=='missile':y=.47*noise(t,460,2700)+sin(279*u-139*u*u)
            y=tanh(y)*exp(-k*u)
            g=-25.7 if small else -23.8 if q.kind=='missile' else -18.9
            p=-.38 if small else -.07
            emit(at,q.kind,y,g,p)
            if q.kind=='cannon':echo(at,y,g,p)
        else:
            # A low electrical discharge and arcing noise, without a cartoon pitch sweep.
            f=104*u-.53*exp(-65*u)
            coil=sin(f+.22*sin(270*u))+.45*sin(207*u+.14*sin(490*u))
            spark=noise(t,1380,7300)*(.56+.44*sin(116*t))
            wave=.47*coil+noise(t,100,775)*.78+spark*.72
            y=tanh(wave)*exp(-11*u)+.12*sin(u*704+.17*sin(284*u))*exp(-7.5*u)
            g=-25.2 if q.kind=='splash' else -22.3+j%3*.23
            emit(at,q.kind,y,g,.22+j%2*.09)
        z=(noise(t,240,3800)*.71+sin(107*u-2.2*exp(-41*u)))*exp(-21*t)
        emit(at+q.flight,'Contact',z,g-2,-.32 if q.dst=='y' else -.16)
def machine(at):
    # The project's cleared casualty sample, pitch-shifted, ring-modulated and echoed.
    x=s.pcm(repo/'cut21/music/veteran.wav')
    if x.ndim==2:x=x.mean(axis=1)
    x=resample_poly(x,15,11)
    t=clock(len(x)/sr)
    env=unit(filt(x,112,'highpass'))
    y=tanh(.91*env+.8*env*sin(62*t+81*t*t)+.34*env*sin(437*t-96*t*t))
    y=filt(y,4300)
    emit(at,'Szeras vocal collapse',y,-20.7,.035,.2,.012)
    echo(at,y,-20,.05)
    u=clock(1.6)
    y=sin(586*u-159*u*u+1.23*sin(109*u))*.48+sin(162*u-37*u*u)+.34*noise(u,1700,5700)
    emit(at+.08,'Power discharge',y*exp(-2.87*u),-23.6,-.23)
    chips(at,-33,.21,11)
def sound():
    global bus
    bus=s.keep('Effects')
    # Silence superseded prints in isolation. Never cut the score, narrator or live mic.
    for start,end in [(133.8,141.54),(147.57,150.48),(211.21,223.57),(327.99,331.6),(334.86,341.81),
                      (364.63,367.41),(385.98,401.5),(423.31,424.04)]:
        bus[count(start):count(end)]=0
        bus[count(start)-960:count(start)]*=np.linspace(1,0,960)[:,None]
        bus[count(end):count(end)+960]*=np.linspace(0,1,960)[:,None]
    # Original captain cry fired after the unit was gone. Place it on the last blow.
    bus[count(402.25):count(403.5)]=0
    for at,src,dst,k in cue.melee:
        g={'maul':-16.7,'scythe':-20.6,'hammer':-18.9,'slice':-20.4}[k]
        smash(at,k,g+rng.uniform(-1.2,.22),.36 if at<217 else -.28 if at<223 else .04)
    blast(cue.dread,.24)
    for q in cue.shots:volley(q)
    smash(cue.wound,'wreck',-18.2,-.51)
    smash(cue.fall,'hammer',-20.2,-.45)
    smash(cue.veteran,'slice',-23,.11)
    # Carry a short crumbling tail over the cut to the surviving Plasmancer.
    t=clock(2.14)
    y=(noise(t,96,510)+.55*noise(t,750,4210)+.38*sin(t*53))*exp(-t*2.67)
    emit(366.59,'Necron ranks collapse',y,-22,-.11,.51)
    chips(366.94,-32,-.1,18)
    emit(cue.guard,'Guard down',s.pcm(repo/'cut21/music/guard.wav'),-24.5,-.28,.11,.019)
    smash(cue.captain,'hammer',-20.4,-.28)
    machine(cue.szeras)
    for j,hz in enumerate([382,573]):
        t=clock(.89)
        emit(cue.ground+.1*j,'Centre Ground',sin(hz*t)*exp(-t*6),-35+.3*j,0,.2,.008)
    with (here/'effects.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['film_s','layer','duration','gain_db','pan'])
        w.writerows(sorted(log))
    s.wavfile.write(work/'Effects.wav',sr,bus)
    return bus
def build():
    old.events=events
    old.mix.lines=[(r['in23'],r['out23'],r['text']) for r in events]
    old.mix.spotlights=[(a,b,g) for a,b,g in old.mix.spotlights if not (584<a<587)]
    old.words=words
    old.work=work
    effects=sound()
    read=s.load_track
    s.load_track=lambda k:effects if k=='Effects' else read(k)
    try:old.build()
    finally:s.load_track=read
if __name__=='__main__':build()
