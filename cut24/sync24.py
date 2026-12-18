"""Times in seconds of the delivered movie. Attacks and their audio share one cue list."""
from collections import namedtuple
Strike=namedtuple('Strike','sec src dst sound')
# Hit time, not swing start. Target the squad's surviving models at contact.
melee=[]
for times,src,dst,kind in [
    ([136.93,138.04,138.92],'n','d','scythe'),
    ([140.26,141.10],'o','z','slice'),
    ([148.36,148.94,149.60],'b','o','maul'),
    ([211.56,212.31,213.08],'n','a','scythe'),
    ([215.51,216.54],'a','n','hammer'),
    ([219.48,220.82,221.36,222.18,222.61],'g','l','slice'),
    ([363.92,364.66,365.06,365.55,366.04,366.48],None,'m','hammer'),
    ([422.87,423.57],'v','u','slice')]:
    for i,t in enumerate(times):
        melee.append(Strike(t,src or ('a','v','g')[i%3],dst,kind if src or i%3!=2 else 'slice'))
Shot=namedtuple('Shot','sec src dst count gap flight kind')
shots=[
    Shot(329.18,'m','v',4,.519,.174,'gauss'),
    Shot(335.57,'f','y',3,.33,.35,'cannon'),
    Shot(337.38,'f','y',2,.228,.42,'missile'),
    Shot(339.30,'w','y',16,.115,.22,'bolter'),
    Shot(392.39,'r','g',5,.557,.17,'gauss'),
    Shot(396.31,'r','g',2,.33,.16,'splash'),
    Shot(400.01,'r','g',2,.49,.21,'crawler')]
dread=139.72
veteran=331.52
wound=336.58
fall=341.57
szeras=423.73
guard=395.04
captain=400.73
ground=467.5
