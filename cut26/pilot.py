"""Offline Sawyer pilot, using the original mix stems and the approved audition chain."""
from script26 import here, root, edit, recording_plan, intake, require, rows, edits
import audio23
from audio23 import mix, s, np, wavfile
import grimdark as g

work = root / "work/cut26"
out = here / "review"
delivery = root / "cut25/review"
work.mkdir(exist_ok=True, parents=True)
out.mkdir(exist_ok=True)
sr = s.sr
count = s.count
length = count(9)


def backing(length=length, revised=False, film=None):
    # Rebuild only the opening with enough handles for music automation and filters.
    mix.lines = [(e["in23"],e["out23"],e["text"]) for e in edit.events]
    mix.seconds = min(599,max(16, (length+sr-1)//sr + 3))
    album = s.load_track("album")[:count(mix.seconds)].astype("f")/32768
    if revised:
        mix.lines = [(r["start"],r["end"],r["text"]) for r in (film or rows)]
    score = mix.bed(album, True)
    s.env(score[:count(6)], [(0,0),(2.28,0),(2.87,-3.8),(4.58,-4.3),(5.39,0)])
    fx = wavfile.read(root/"work/cut25/Effects.wav",mmap=True)[1][:length].copy()
    if film is not None:
        # Three pairs of armour hits. The surrounding effect stem is silent.
        begin,end=count(117.08),count(118.804)
        require(not fx[count(116):begin].any() and not fx[end:count(119)].any(),"Check armour tails")
        for t in (117.08,117.47,117.86):
            require(s.level(fx[count(t):count(t+.12)])>.002,"Missing armour hit")
        fx[begin:end]=0
    fx += s.load_track("Table")[:length]
    # Source offsets in the radio stem and the final picture time differ.
    for row in edit.events:
        if row["kind"] != "Radio" or row["in23"] >= length/sr:
            continue
        vox = s.portion(s.load_track("Radio"),row["start"]-.035,row["end"]+.08).copy()
        require(s.level(vox)>.002, "Missing unit radio")
        if row["speed"]>1.01:
            vox = audio23.stretch(vox,sr,row["speed"])
        start=row["in23"] if film is None else next(c["start"] for c in film if c["id"]==row["id"])
        s.position(fx,start-.033,vox,0,0,.009,.05)
    t = s.clock(1.12)
    phase = 39*t + 4.98*(1-np.exp(-10*t))
    hit = (s.sin(phase) + .27*s.sin(2*phase))*np.exp(-3.1*t)
    s.position(fx, 4.78, hit, -16.1, 0, .03, .38)
    return fx + score[:length]


def clip(c,changes=None):
    file = root/c["audio"] if c["id"]=="N003" else intake.WORK/"takes"/c["audio"]
    x = np.frombuffer(g.ff("-i",file,"-ar",sr,"-ac",1,"-f","f32le","pipe:1"), "<f4")
    if c["id"] == "N003":
        x = x[count(c["start"]):count(c["end"])]
    if c["id"] == "N004":
        # Keep a beat after "Five rounds" and cut only verified silence.
        require(np.max(abs(x[count(1.08):count(1.34)])) < .003, "Check the pause")
        x = np.concatenate((x[:count(1.08)], x[count(1.34):]))
    config = (changes or {}).get(c["id"],{})
    gap = config.get("cut",edits.get(c["id"],{}).get("cut"))
    for gap in reversed(config.get("cuts",[gap] if gap else [])):
        a,b = map(count, gap)
        require(s.level(x[a:b]) < .004, c["id"]+" check pause before cutting")
        n = count(.004)
        w = np.linspace(0,1,n,dtype="f")
        x = np.concatenate((x[:a-n], (1-w)*x[a-n:a]+w*x[b-n:b],x[b:]))
    indices = np.flatnonzero(abs(x) > .0021)
    head = max(0,indices[0]-count(.021))
    z = s.filt(x[head:indices[-1]+count(.046)],70,"highpass")
    z = np.frombuffer(g.ff("-f","f32le","-ar",sr,"-ac",1,"-i","pipe:0","-af",
        "asetrate=44900,aresample=48000","-f","f32le","pipe:1",raw=z.tobytes()),"<f4").copy()
    core = s.filt(s.filt(s.unit(z),95,"highpass"),1470)
    z = s.unit(z) + .17*s.filt(np.tanh(core*3.7),3800)
    z = s.bell(s.bell(z,155,.75,1.55),435,.81,-1.35)
    z = s.bell(z,2220,.9,1.64)
    z = np.tanh(s.unit(z)*.241)*.65
    z *= min(s.db(-17.67)/s.level(z),.755/np.max(abs(z)))
    tempos = {"N004":1.14, "N005":1.065, "N008":1.10, "N009":1.07}
    if "N010" <= c["id"] <= "N144":
        window = c["filmEnd"]-c["filmStart"]
        tempo = max(1., (len(z)/sr)/(window-.012))
        if tempo > 1.003:
            tempos[c["id"]] = round(tempo,4)
    if c["id"] in tempos:
        start = c["filmStart"]
        tempo = tempos[c["id"]]
        stretched = g.ff("-f","f32le","-ar",sr,"-ac",1,"-i","pipe:0","-af",
            f"atempo={tempo}","-f","f32le","pipe:1",raw=np.pad(z,(0,count(.16))).astype("<f4").tobytes())
        z = np.frombuffer(stretched, "<f4").copy()
        z = z[:np.flatnonzero(abs(z)>.0021)[-1]+count(.05)]
    elif c["id"] in ("N006","N007") or "N010" <= c["id"] <= "N144":
        start = c["filmStart"]
    elif c["id"] == "N002":
        # The D onset in the dry recording follows the silence after "face".
        onset = count(1.60) + np.flatnonzero(abs(x[count(1.60):])>.01)[0]
        start = 4.805 - (onset-head)/44900
    else:
        start = {"N001":.344,"N003":6.515}[c["id"]]
    print(c["id"],"window",round(start,3),round(start+len(z)/sr,3))
    require(start >= c["filmStart"]-.085 and start+len(z)/sr < c["filmEnd"]+.08, "Check cue window")
    return start,z


def lay(bus, at, z, room_gain):
    s.position(bus,at,z,0,0,.003,.019)
    room = s.filt(z,3600)
    for j,dt in enumerate((.031,.043,.074,.095,.13,.177)):
        s.position(bus,at+dt,room,room_gain-j*1.54,.85*(-1)**j,.006,.026)


def master(y):
    return s.limit(.98*np.tanh(s.filt(y,25,"highpass")*1.07),.698)


def render():
    plan = recording_plan()
    cues = {c["id"]: c for c in plan["reused"]}
    score = backing()
    bus, reference = np.zeros_like(score),np.zeros_like(score)
    audio23.work = root/"work/cut24"
    for key in ("N001","N002","N003"):
        lay(bus,*clip(cues[key]),-24)
        lay(reference,*audio23.speech(edit.by[key],"voice"),-25.5)
    # Check this is the actual film underlay by reproducing its previous narrator.
    check = master(reference+score)
    previous = wavfile.read(root/"work/cut25/master.wav",mmap=True)[1][:length]
    delta = np.abs(previous.astype("f")-32767*check)
    print("Reference peak error (PCM units)",float(np.max(delta)))
    require(np.max(delta) < 3, "Check film underlay")
    bus *= s.db(g.meter(reference)-g.meter(bus))
    final = master(bus+score)
    print("Full pilot LUFS",g.meter(final),"Reference",g.meter(check),"Voice LUFS",g.meter(bus))
    s.write(work/"pilot.wav", s.gate(final,.004,.292))
    s.write(work/"voice.wav", master(bus))
    s.write(work/"previous.wav",s.gate(check,.004,.292))
    picture = delivery/"Blood-Angels-vs-Necrons-Cut25.mp4"
    if not picture.exists():
        picture = delivery/"Review-720p.mp4"
    s.ff("-i",picture,"-i",work/"pilot.wav","-map","0:v:0","-map","1:a:0",
        "-map_metadata","-1","-map_chapters","-1","-t","9","-vf","fade=t=out:st=8.708333:d=0.25",
        "-c:v","libx264","-preset","fast","-crf","15","-pix_fmt","yuv420p","-c:a","aac",
        "-b:a","320k","-aac_ms","0","-movflags","+faststart","-metadata",
        "title=Blood Angels vs Necrons | Sawyer · Grimdark opening",out/"Sawyer-Grimdark.mp4")
    s.ff("-i",work/"pilot.wav","-c:a","libmp3lame","-b:a","320k","-metadata",
        "title=Sawyer · Grimdark opening","-metadata","artist=BA Commander",out/"Sawyer-Grimdark.mp3")
    s.ff("-i",work/"previous.wav","-i",work/"pilot.wav","-filter_complex",
        "[0:a]apad=pad_dur=1[a];[a][1:a]concat=n=2:v=0:a=1[comparison]","-map","[comparison]",
        "-c:a","libmp3lame","-b:a","320k","-metadata","title=Cut 25 then Sawyer at 00:10",
        "-metadata","artist=BA Commander",out/"Before-and-After.mp3")


if __name__ == "__main__":
    render()
