"""The Empty Corner, Cut 03. All animation times are seconds on the long cut."""
from pathlib import Path
import csv, json, math, itertools, functools
from directions import comms,spoken,calls

root=Path(__file__).resolve().parent
assets=root.parent/'cut02'/'assets'
work=root.parent/'work'/'cut03'
work.mkdir(exist_ok=True,parents=True)
out=root/'review'
out.mkdir(exist_ok=True)
fps=24
duration=415
chapters=[(0,'The Empty Corner'),(20,'John • Blood Angels'),(40,'Andrew • Necrons'),(60,'Battle overview • Round 1'),(98,'Round 2 • The breach'),(200,'Round 3 • The comeback'),(275,'Round 4 • Exposed'),(313,'Round 5 • Opposite edges'),(350,'Final score'),(360,'Lessons from the battle'),(405,'BA Commander')]
rows=list(csv.DictReader((root/'script.tsv').open(encoding='utf8'),delimiter='|'))
for i,r in enumerate(rows):
    for k in ['sec','round','stream']:r[k]=int(r[k])
    r['end']=int(rows[i+1]['sec']) if i<len(rows)-1 else duration
    r['focus']=r['focus'].split()
    r['lines']=json.loads((root/f"voice/{r['sec']:03}.json").read_text())
    assert ' / '.join(s[2] for s in r['lines'])==r['narration'],r['sec']
    assert r['sec']+r['lines'][-1][1]<r['end']
    r['narration']=' / '.join(spoken(s[2]) for s in r['lines'])
def transmission(t):
    for r in rows:
        if r['sec']<=t<r['end']:
            for a,b,key in r['lines']:
                if key in comms and a<=t-r['sec']<b:return comms[key]
            return None
def tc(t):
    return f"{int(t//3600):02}:{int(t//60)%60:02}:{int(t)%60:02}"
def ease(t):
    t=max(0,min(1,t))
    return t*t*(3-2*t)
# The turn-end totals are fixed. The timing of intermediate increments is editorial.
scores=[(0,10,10),(81.7,10,13),(98.8,10,23),(144,10,34),(150.7,18,34),
 (196,29,34),(204.4,29,49),(222,29,54),(231,34,54),(234,34,56),
 (252,42,56),(265,55,56),(271,58,56),(276,58,61),(289,58,66),
 (292,58,71),(302,66,71),(309,79,71),(316,79,80),(324.5,79,85),
 (342,84,85),(346,89,85),(350.5,95,85),(353.6,95,89)]
def score(t):
    return next(s for s in reversed(scores) if s[0]<=t)
rounds=[score(x)[1:] for x in (0,97,199,274,312,359)]
assert rounds==[(10,10),(10,13),(29,34),(58,56),(79,71),(95,89)]
# Position data is in viewer coordinates, 930 x 720. These identifiers are local to this edit.
data=json.loads((assets/'stages.json').read_text())
names=data['names']
groups=dict(b="Outriders I",w="Outriders II",v="Veterans I",a="Veterans II",g="Sanguinary Guard",d="Ballistus",z="Invader ATV",s="Land Speeder",f="Thunderstrike",i="Inceptors",l="Immortals I",m="Immortals II",r="Immortals III",c="Command Barge",e="Reanimator",u="Szeras",o="Ophydians I",o2="Ophydians II",t="Terminators",n="Nightbringer",y="Nekrosor")
assert all(set(r['focus'])<=groups.keys() for r in rows)
def canonical(k):
    return {'ix':'i','iy':'i','iz':'i','j':'o2','j2':'o2','q':'o','p':'m'}.get(k,k)
def red(k):return k in ('b','w','v','a','g','d','z','s','f','i','t')
def positions(stage):
    result={}
    for m in stage['models']:
        k=canonical(m["squad"])
        a=result.setdefault(k,{})
        typ=m["type"]
        # Separate counters by type so a surviving attached leader retains its identity.
        uid=(typ,sum(1 for (mtype,_) in a if mtype==typ))
        a[uid]=(m['x'],m['y'],m['radius'])
    return result
states=[positions(s) for s in data['stages']]
# John's correction supersedes the opening ATV sightings in Andrew's viewer.
# Lower left inside the top-right ruin. A separate space remains to the north-east.
home_atv=(745,180,18.57)
for stage in states[:5]:
    stage['z']={(9,0):home_atv}
# Add the models lost before the next saved checkpoint. These are estimated poses.
def extra(k,idx,typ,pts):
    group=states[idx][k].copy()
    for x,y in pts:
        group[typ,sum(a==typ for a,b in group)]=(x,y,11.79 if typ==1 else 9.64)
    return group
full_t=extra('t',4,1,[(604,119),(604,91)])
full_a=extra('a',5,0,[(666,84),(690,84),(687,157)])
# Source stage / end of move. Stagger the subjects so each lands on its spoken line.
at=[60,80,91,106,141,175,210,242,268,292,309,323,347]
overrides={
 1:dict(u=79,o=84,o2=84),2:dict(i=86,b=89,d=91),
 3:dict(n=104,o=108,o2=108,m=110),4:dict(n=133,d=134,b=140,o=141),
 5:dict(g=162,b=157,f=164,i=169,t=175,n=175,y=109,l=191,m=159,w=155,v=160,a=171),
 6:dict(l=194,g=193,a=186,t=186,b=191,m=211,n=182,c=209,e=208),
 7:dict(b=221,l=234,g=234,n=241,i=243,t=241,m=212),
 8:dict(i=254,y=258,w=257,f=257,m=269,a=266,v=266,g=266),
 9:dict(g=285,r=282,o2=291,c=288),10:dict(u=306,o2=307,z=308,w=302,v=304,a=304),
 11:dict(v=317,a=317),12:dict(i=346,w=343,t=348)}
tracks={}
for k in groups:
    seq=[]
    for index,st in enumerate(states):
        end=overrides.get(index,{}).get(k,at[index])
        seq.append((end,st.get(k,{})))
    if k=='t':seq.extend([(115,full_t),(127,states[4][k])])
    if k=='a':seq.append((170,full_a))
    if k=='i':seq.append((334,{}))
    if k=='z':
        # Leave by the open north side of the ruin. Avoid a straight path through the wall.
        seq.extend([(156,{(9,0):(787,91,18.57)}),(160,{(9,0):(882,102,18.57)}),(164,{(9,0):(874,167,18.57)})])
    if k=='m':
        # Five casualties are restored before the scoring beat.
        g=states[5][k]
        seq.append((198,{u:p for u,p in g.items() if u[0]!=10 or u[1]<5}))
        seq.append((203,{u:p for u,p in states[6][k].items() if u[0]!=22}))
    if k=='l':seq.append((218,{u:p for u,p in states[6][k].items() if u[0]!=22}))
    # Collapse identical checkpoints. Never undo an early arrival with an earlier stage.
    if k=='y':seq=[(60,{}),(109,states[5]['y']),(211,states[6]['y']),(258,{})]
    if k=='a':seq=[(60,{}),(170,full_a),(185,states[5]['a'])]+seq[6:13]
    if k=='t':seq=[(60,{}),(115,full_t),(127,states[4][k])]+seq[5:13]
    seq.sort(key=lambda a:a[0])
    tracks[k]=[s for i,s in enumerate(seq) if i==0 or seq[i-1][1]!=s[1]]
assert sum(len(set().union(*(set(q) for _,q in seq))) for seq in tracks.values())==93
def pieces(k,t):
    """Five-tuples of pose, visibility and identity. Reserves fade instead of crossing the map."""
    seq=tracks[k]
    cur=seq[0][1]
    for j,(end,nxt) in enumerate(seq[1:]):
        if end<=t:
            cur=nxt
            continue
        prev=seq[j][0]
        for uid in cur.keys()|nxt.keys():
            x,y,r=cur.get(uid,nxt.get(uid))
            X,Y,R=nxt.get(uid,(x,y,r))
            d=math.hypot(X-x,Y-y)
            warp=(k in ('i','o','o2') and d>160)
            move=min(end-prev,min(5.4,1.85+d/75))
            frac=ease(1+(t-end)/move)
            a=1
            if uid not in cur:a=ease(1+(t-end)/1.25)
            elif uid not in nxt:a=ease((end-t)/.88)
            elif warp:
                a=ease(abs(frac-.5)*2)
                frac=int(frac>.5)
            if a>.01:
                bend=0 if warp else .055*math.sin(frac*math.pi)
                yield x+(X-x)*frac-(Y-y)*bend,y+(Y-y)*frac+(X-x)*bend,r,a,uid
        return
    for uid,(x,y,r) in cur.items():yield x,y,r,1,uid
def center(ps):
    w=sum(p[3] for p in ps)
    return tuple(sum(p[i]*p[3] for p in ps)/w for i in (0,1)) if w else None
# Electronic discharges, impacts and returns. Times shared by picture and sound.
effects=[(125,'n','t',2.4),(131,'n','d',2.9),(138,'b','o',3),(155,'b','m',2.6),
 (164,'f','n',2.8),(169,'i','n',3),(175,'t','n',3.4),(184,'n','t',2.2),
 (189,'g','l',4),(197,'b','m',1.3),(202,'e','m',1.5),(208,'c','m',3.1),
 (218,'m','b',3.3),(232,'g','l',2.2),(239,'a','n',2.2),(253,'f','y',2.7),
 (256,'w','y',2.2),(264,'g','m',3.6),(265,'a','m',2.5),(282,'r','g',3),
 (304,'v','u',2.4),(305,'t','o2',2.2),(306,'o2','z',2.3),(315,'r','v',2)]
hits=[(127,'t'),(134,'d'),(141,'o'),(186,'t'),(193,'l'),(221,'b'),(234,'l'),(241,'n'),(258,'y'),(268,'m'),(285,'g'),(306,'u'),(308,'z'),(317,'v')]
# Focal point in board space and camera magnification, eased between cues.
camera=[(60,465,360,1),(72,465,360,1),(79,465,430,1.18),(83,465,360,1),
 (91,665,195,1.47),(103,725,145,1.85),(120,729,155,2.16),(132,690,176,1.84),
 (144,720,185,1.88),(150,465,360,1),(162,465,360,1),(167,690,165,1.6),
 (177,713,155,2.08),(185,713,155,2.08),(191,210,530,1.75),(196,216,521,1.74),
 (201,491,510,1.84),(222,524,480,1.89),(226,465,360,1),(232,209,566,1.73),
 (237,465,360,1),(241,703,155,1.87),(246,675,161,1.75),(251,225,260,1.4),
 (257,182,226,1.55),(261,465,360,1),(266,544,466,1.96),(276,542,473,1.6),
 (284,563,480,1.84),(290,791,159,1.89),(296,725,160,1.79),(300,465,360,1),
 (305,546,451,1.6),(310,465,360,1),(316,538,456,1.6),(324,573,467,1.85),
 (329,465,360,1),(350,465,360,1)]
camera=sorted(camera+[(64,465,360,1),(68,733,168,1.64),(71,733,168,1.64)])
def cam(t):
    for (at,x,y,z),(bt,X,Y,Z) in itertools.pairwise(camera):
        if t<=bt:
            p=ease((t-at)/(bt-at))
            return x+(X-x)*p,y+(Y-y)*p,z+(Z-z)*p
    return camera[-1][1:]
