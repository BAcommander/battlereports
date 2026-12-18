"""Print a complete Sawyer preview through the selected scene, offline."""
import argparse
from typing import NamedTuple
from script26 import by_id
from pilot import (work, root, out, delivery, audio23, s, np, wavfile, edit, g, sr,
                   count, backing, master, require, recording_plan, lay, clip)

class Preview(NamedTuple):
    segment: str
    stem: str
    title: str
    scene_start: int
    fade: float

previews = {
    13: Preview("title","Matchup","Five rounds",6,.245),
    20: Preview("mission","Mission","Mission briefing",13,.245),
    33: Preview("angels","Blood-Angels","Blood Angels introduction",20,.07),
}

def mix_title(duration=13):
    preview = previews[duration]
    # Process past the VOX tail for limiter lookahead, then trim before the next card.
    end = count(duration)
    samples = end + (count(.10) if duration == 33 else 0)
    segment = preview.segment
    compare_from = count(preview.scene_start)
    plan = recording_plan()
    cues = {c["id"]:c for c in plan["reused"]}
    title = by_id["N004"]
    require([title["start"], title["end"]] == [213/24,305/24], "Caption window changed")
    score = backing(samples, revised=True)
    audio23.work = root / "work/cut24"
    old = np.zeros_like(score)
    sawyer = np.zeros_like(score)
    for key, row in by_id.items():
        if row["start"] >= duration:
            break
        require(row["end"] < duration, "Check preview boundary")
        if row["kind"] == "Radio":
            require(key not in cues and row["start"] == edit.by[key]["in23"], "Check the radio cue")
            continue
        require(row["kind"] == "Narration", "Check preview dialogue")
        lay(old, *audio23.speech(edit.by[key], "voice"), -25.5)
        start, z = clip(cues[key])
        if key=="N004":
            require(start+len(z)/sr < title["end"], "Title tail outside caption")
        if key in ("N005","N006","N007","N008","N009"):
            active = np.flatnonzero(abs(z)>.0021)
            require(start+active[-1]/sr <= row["end"]+1/24, key+" exceeds its caption")
        lay(sawyer, start, z, -24)
    reference = master(old+backing(samples))[:end]
    previous = wavfile.read(root/"work/cut25/master.wav",mmap=True)[1][:end]
    require(np.max(np.abs(previous.astype("f")-32767*reference))<3, "Check film bed")
    # Carry the approved gain through the new line. Use the earlier voice-only
    # window to avoid changing the first three lines as the clip grows.
    before = count(8.85)
    sawyer *= s.db(g.meter(old[:count(9)])-g.meter(sawyer[:before]))
    printed = master(sawyer+score)[:end]
    if duration == 33:
        # Rejoin the original mix after the last dry syllable and before the radio.
        # This also removes the narrator's final room reflections from the VOX.
        a,b = count(30.425),count(30.490)
        require(start+len(z)/sr < a, "Last word overlaps the radio transition")
        blend = (.5-.5*np.cos(np.linspace(0,np.pi,b-a,dtype="f")))[:,None]
        printed[a:b] += blend*(reference[a:b]-printed[a:b])
        printed[b:] = reference[b:]
        radio = slice(count(by_id["R001"]["start"]),end)
        require(np.array_equal((32767*printed[radio]).astype("<i2"),previous[radio]),
                "Outrider call differs from Cut 25")
        print("Outrider radio verified against Cut 25 before preview fade")
    pilot = wavfile.read(work/"pilot.wav",mmap=True)[1]
    delta = abs((32767*printed[:count(8.59)]).astype("i2").astype("i4")-pilot[:count(8.59)])
    print("Pilot max delta after fade-in",delta[count(.01):].max())
    require(delta[count(.01):].max() < 3, "Check opening level")
    print("Mix LUFS",g.meter(printed),"Cut 25 LUFS",g.meter(reference))
    print(segment,"LUFS",g.meter(printed[compare_from:]),"Cut 25",g.meter(reference[compare_from:]))
    final = s.gate(printed,.004,preview.fade)
    if preview.scene_start in previews:
        first = previews[preview.scene_start]
        prior = wavfile.read(work/(first.stem.lower()+".wav"),mmap=True)[1]
        until = count(preview.scene_start-first.fade)
        require(np.array_equal(prior[:until],(32767*final[:until]).astype("<i2")),
                "The approved opening changed before its preview fade")
        print("Opening matches through the start of the previous preview fade")
    s.write(work/(preview.stem.lower()+".wav"),final)
    s.write(work/(segment+"-before.wav"), s.gate(reference[compare_from:].copy(),.014,preview.fade))
    s.write(work/(segment+"-after.wav"), s.gate(final[compare_from:].copy(),.014,0))


def publish_preview(duration=13):
    segment, stem, title, scene_start, _ = previews[duration]
    wav = work/(stem.lower()+".wav")
    picture = delivery/"Blood-Angels-vs-Necrons-Cut25.mp4"
    if not picture.is_file():
        picture = delivery/"Review-720p.mp4"
    # Extend the existing caption strips only. Keep the portraits and typography in motion.
    inputs = ["-i",picture]
    filters = []
    video = "0:v"
    for i,(key,source_time) in enumerate([("N004",10),("N008",25)],1):
        row = by_id[key]
        if row["start"] >= duration:
            continue
        a,b = round(row["start"]*24),round(row["end"]*24)-1
        inputs.extend(["-ss",source_time,"-i",picture])
        filters.append(f"[{i}:v]trim=end_frame=1,setpts=PTS-STARTPTS,crop=iw:ih/15:0:ih-ih/15[strip{i}]")
        filters.append(f"[{video}][strip{i}]overlay=x=0:y=H-h:repeatlast=1:enable='between(n,{a},{b})'[v{i}]")
        video = f"v{i}"
    s.ff(*inputs,"-i",wav,
        "-filter_complex",";".join(filters),"-map",f"[{video}]","-map",f"{inputs.count('-i')}:a:0","-map_metadata","-1","-map_chapters","-1",
        "-t",duration,"-c:v","libx264","-preset","fast","-crf","15","-pix_fmt","yuv420p",
        "-c:a","aac","-b:a","320k","-aac_ms","0","-movflags","+faststart",
        "-metadata","title=Blood Angels vs Necrons | Sawyer · "+title,out/f"Sawyer-{stem}.mp4")
    s.ff("-i",wav,"-c:a","libmp3lame","-b:a","320k","-metadata",
        "title=Sawyer · "+title,"-metadata","artist=BA Commander",out/f"Sawyer-{stem}.mp3")
    s.ff("-i",work/(segment+"-before.wav"),"-i",work/(segment+"-after.wav"),"-filter_complex",
        "[0:a]apad=pad_dur=1[a];[a][1:a]concat=n=2:v=0:a=1[comparison]","-map","[comparison]",
        "-c:a","libmp3lame","-b:a","320k","-metadata",f"title=Cut 25 then Sawyer at 00:{duration-scene_start+1:02}",
        "-metadata","artist=BA Commander",out/f"{stem}-Comparison.mp3")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--mission",dest="duration",action="store_const",const=20)
    group.add_argument("--angels",dest="duration",action="store_const",const=33)
    duration = parser.parse_args().duration or 13
    mix_title(duration)
    publish_preview(duration)
