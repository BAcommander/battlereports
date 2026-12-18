"""Build the Sawyer film mix and a matching previous-cut audio comparison."""
from preview26 import work, root, seconds, lines, edit, require, recording_plan, extended, stage, full
from pilot import g, s, wavfile, np, sr, count, audio23, clip, lay, backing, master
from concurrent.futures import ThreadPoolExecutor
import json

# Leave room for the limiter and the end of the narrator's room reflections.
end = count(seconds)
n = end if full else count(359.1 if extended else 187.43)


def crossfade(bus, other, a, b, c, d):
    """Join the radio stem and original room tone only in gaps between narrators."""
    i,j,k,l = map(count,(a,b,c,d))
    require(i < j < k <= l <= len(bus), "Check VOX joins")
    for lo,hi,reverse in ((i,j,False),(k,l,True)):
        if hi==lo: continue
        blend = (.5-.5*np.cos(np.linspace(0,np.pi,hi-lo,dtype="f")))[:,None]
        if reverse:blend = 1-blend
        bus[lo:hi] += blend*(other[lo:hi]-bus[lo:hi])
    bus[j:k] = other[j:k]


def build():
    changes={}
    if full:
        from full26 import changes
        audio23.mix.spotlights=[(a,b,g) for a,b,g in audio23.mix.spotlights if not (584<a<587)]
    plan = recording_plan()
    cues = {c["id"]:c for c in plan["reused"]}
    narration = [r for r in lines if r["kind"]=="Narration"]
    calls = [r for r in lines if r["kind"]=="Radio"]
    table = [r for r in lines if r["kind"]=="Table"]
    require((len(narration),len(calls),len(table)) == ((144,22,27) if full else (84,17,17) if extended else (46,13,0)),
            "Unexpected review length")
    require(all(r["id"] in cues for r in narration),"Restore the archived takes")
    audio23.work = root/"work/cut24"
    local,voice = np.zeros((n,2),"f"),np.zeros((n,2),"f")
    def read(r):
        key=r["id"]
        return audio23.speech(edit.by[key],"voice"),clip(cues[key],changes)
    times = {}
    with ThreadPoolExecutor(5) as pool:
        for r,(prior,(start,x)) in zip(narration,pool.map(read,narration)):
            lay(local,*prior,-25.5)
            lay(voice,start,x,-24)
            active = np.flatnonzero(abs(x)>.0021)
            first,last = start+active[0]/sr, start+active[-1]/sr
            require(last <= r["end"]+.045, "Late final consonant "+r["id"])
            times[r["id"]] = (float(first),float(last))
    for a,b in zip(lines, lines[1:]):
        if a["kind"]==b["kind"]=="Table":continue
        tail = times.get(a["id"],(a["start"],a["end"]))[1]
        head = times.get(b["id"],(b["start"],b["end"]))[0]
        require(head-tail >= .075, "Check overlap "+a["id"]+" "+b["id"])
    reference=master(local+backing(n))
    # Exclude only the review tail, where the full film continues with N085.
    control_end = count(357.56) if extended and not full else end
    prev = wavfile.read(root/"work/cut25/master.wav",mmap=True)[1][:control_end]
    for i in range(0,control_end,count(30)):
        j=min(i+count(30),control_end)
        diff=np.abs(prev[i:j].astype("f")-32767*reference[i:j])
        if diff.max()>=3:
            print("Reference residual",i/sr,(i+np.argmax(diff)//2)/sr,diff.max(),np.mean(diff**2)**.5)
        # Cut 25 rejoins the old PCM after its changed volley. Bound the filter
        # residual, then use that actual master for the unchanged dialogue.
        require(diff.max()<3 or (full and i>=count(450) and diff.max()<18 and np.mean(diff**2)<4),
                f"Check the original stems at {(i+np.argmax(diff)//2)/sr:.4f} delta {diff.max()}")
        if full and i>=count(450):
            reference[i:j]=(prev[i:j].astype("f")+.125*np.sign(prev[i:j]))/32767
    print("Cut 25 control verified")
    voice *= s.db(g.meter(local[:count(9)])-g.meter(voice[:count(8.85)]))
    if full:
        # Retain the local narrator comparison with identical new picture cues.
        bed=backing(n,revised=True,film=lines)
        printed=master(voice+bed)
        local[count(291.91):count(297.05)]=0
        _,call=audio23.speech(edit.by["N071"],"voice")
        lay(local,changes["N071"]["start"],call,-25.5)
        comparison=master(local+bed)
        del bed
        for a,b in [(116.96,118.94),(291.85,297.11)]:
            crossfade(reference,comparison,a-.045,a,b,b+.032)
        del comparison
    else:
        printed = master(voice+backing(n,revised=True))
    # Keep each recorded call and its actual effects bed. These are the original
    # film windows, so shortening the review cannot shift later sound effects.
    groups=[]
    for r in lines:
        if r["kind"]=="Narration": continue
        if groups and r["kind"]=="Table" and groups[-1][-1]["kind"]=="Table" and r["start"]-groups[-1][-1]["end"]<1:
            groups[-1].append(r)
        else:
            groups.append([r])
    for group in groups:
        r=group[0]
        idx = lines.index(r)
        tail = times[lines[idx-1]["id"]][1]
        following=idx+len(group)
        head = times[lines[following]["id"]][0] if following<len(lines) else n/sr
        t,u = r["start"],group[-1]["end"]
        a,b,c,d = t-.101,t-.034,u+.029,min(u+.094,head-.014)
        if r["id"]=="R001":a,b,c,d = 30.425,30.490,33.005,33.080
        if r["id"]=="R013" and not extended:c=d=n/sr
        require(a>tail and d<=head, "Check radio space "+r["id"])
        if full and r["id"]=="R015":
            # The original recording is already in the retimed bed. Keep it there.
            require(abs(t-294.721)<.001 and abs(u-297.004)<.001,"Unmoved radio")
            continue
        crossfade(printed,reference,a,b,c,d)
        span = slice(count(t),count(u))
        require(np.array_equal((32767*printed[span]).astype("<i2"),prev[span]),
                "Verify the recorded radio "+r["id"])
    if extended:
        import teleport
        until=count(187.28)
        approved = wavfile.read(work/"three-mix.wav",mmap=True)[1][:until]
        # The initial four milliseconds are gated on export in both samples.
        dry=count(.004)
        delta = np.abs(approved[dry:].astype("i")-(32767*printed[dry:until]).astype("<i2"))
        if full:delta[count(116.95)-dry:count(118.95)-dry]=0
        require(delta.max() <= (12 if full else 0), "Check first preview")
        teleport.apply(printed,enhanced=full)
        if full:teleport.apply(reference,enhanced=True)
    fade=.12 if full else .69 if extended else .086
    final = s.gate(printed[:end],.004,fade)
    old = s.gate(reference[:end],.004,fade)
    if full:
        # Removing the armour impacts changes filter state by a few PCM steps.
        # Restore the accepted PCM exactly between the revised passages.
        accepted=wavfile.read(work/"six-mix.wav",mmap=True)[1]
        for a,b in ((0,116.94),(121.21,291.67),(297.38,355.4)):
            span=slice(count(a),count(b))
            v=accepted[span]
            y=final[span]
            residual=np.max(np.abs((32767*y).astype("i")-v))
            print("Prior mix residual before restore",a,b,residual)
            require(residual<=12,"Check changed audio outside revisions")
            y[:]=(v.astype('f')+.125*np.sign(v))/32767
            require(np.array_equal((32767*y).astype("<i2"),v),"PCM restore failed")
    prior = wavfile.read(work/"blood-angels.wav",mmap=True)[1]
    until = count(32.930)
    require(np.array_equal(prior[:until], (32767*final[:until]).astype("<i2")), "Opening changed")
    print("Verified approved opening,",len(calls),"radio and",len(table),"table cues before teleport overlay")
    print("LUFS: Sawyer",g.meter(final),"Cut 25",g.meter(old))
    s.write(work/f"{stage}-mix.wav",final)
    s.write(work/f"{stage}-local.wav",old)
    s.write(work/f"{stage}-voice.wav",voice[:end])
    (work/f"{stage}-timing.json").write_text(json.dumps(times,indent=2),encoding="utf8")


if __name__=="__main__":
    build()
