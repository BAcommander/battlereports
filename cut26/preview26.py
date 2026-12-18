"""Offline Sawyer reviews. Pass --full for the film or --six for the second preview."""
from script26 import root, here, edit, rows, require, recording_plan
from pathlib import Path
import subprocess
import sys
import json
import re

work = root / "work/cut26"
out = here / "review"
work.mkdir(exist_ok=True,parents=True)
out.mkdir(exist_ok=True)
full = "--full" in sys.argv
extended = "--six" in sys.argv or full
stage = "six" if extended else "three"
name = "Sawyer-Six-Minutes" if extended else "Sawyer-Three-Minutes"
comparison = "Compare-Cut25-Six.m4a" if extended else "Compare-Cut25.m4a"
title = "Blood Angels vs Necrons | Sawyer • "+("First Purge" if extended else "The breach")
frames = 8600 if extended else 4497
if full:
    from full26 import rows,recording_plan
    stage,name,comparison,frames="full","Sawyer-Full","Compare-Local-Full.m4a",14376
    title="Blood Angels vs Necrons | BA Commander • Cut 26"
seconds = frames / 24
stop = seconds if full else 357.6 if extended else 187
lines = [r for r in rows if r["start"] < stop]
if full:
    require(len(lines)==193 and lines[-1]["id"]=="N144","Incomplete film")
else:
    # The three-minute preview holds the last radio call past the 187s scene
    # change. The six-minute preview fades within a scene before N085.
    speech_end = stop if extended else seconds
    require((lines[-1]["id"],len(lines)) == (("N084",118) if extended else ("R013",59))
            and lines[-1]["end"] < speech_end < rows[len(lines)]["start"], "Check preview boundary")
chapters = [c for c in edit.track["chapters"] if c[0]<stop]
chapters += [[103.375,"Ophydian Destroyers"],[112,"Rapid Ingress"],[128.5,"First blood"],
             [142.75,"Heroic Intervention"],[159.375,"Assault Doctrine"],[172.85,"Fire in the ruins"]]
if extended:
    chapters += [[241.83,"They rise again"],[263.19,"The trap closes"],
                 [291.95,"The last chance"],[305.83,"The shard falls"]]
    chapters.sort()


def metadata():
    sub = out/(name+".srt")
    sub.write_text("\n\n".join(f'{i}\n{edit.stamp(r["start"])} --> {edit.stamp(r["end"])}\n{r["text"].strip()}'
                               for i,r in enumerate(lines,1))+"\n",encoding="utf8")
    bounds = [round(t*1000) for t,_ in chapters]+[round(seconds*1000)]
    meta = [";FFMETADATA1"]
    for idx,(_,heading) in enumerate(chapters):
        meta += ["[CHAPTER]","TIMEBASE=1/1000",f"START={bounds[idx]}",f"END={bounds[idx+1]}","title="+heading]
    (work/f"{stage}-chapters.txt").write_text("\n".join(meta)+"\n",encoding="utf8")


def picture():
    # Use the same clean native plates as Cut 24/25. Replace the caption band
    # from the revised timeline, including the approved correction at 01:29.
    from picture23 import footer
    concat = root/"work/cut24/picture.txt"
    if full:
        entries = concat.read_text().splitlines()
        require(len(entries)==54 and entries.count("file ../cut21/s283.mp4")==1,"Check 54 shots")
        entries=["file grievous.mp4" if line=="file ../cut21/s283.mp4"
                 else "file ../cut24/"+line[5:] for line in entries]
        require(all((work/line[5:]).is_file() for line in entries),"Restore original shots")
        concat=work/"full-picture.txt"
        concat.write_text("\n".join(entries)+"\n")
    opts = ["-f","concat","-safe","0","-i",concat]
    if not concat.exists() or not all((concat.parent/l[5:]).is_file() for l in
                                      concat.read_text().splitlines()[:36 if extended else 18]):
        opts = ["-i",root/"cut25/review/Blood-Angels-vs-Necrons-Cut25.mp4"]
    # The original outro already has its own fade and channel card.
    fade = "" if full else f",fade=t=out:s={frames-(17 if extended else 9)}:n={16 if extended else 8}"
    cmd = ["ffmpeg","-v","error","-y","-progress",work/"video-progress.txt",*opts,
           "-f","rawvideo","-pix_fmt","rgb24","-s","1920x90","-framerate","24","-i","pipe:0",
           "-filter_complex_threads","4","-filter_complex",
           f"[0:v][1:v]overlay=0:986:shortest=1{fade}[v]",
           "-map","[v]","-an","-frames:v",str(frames),"-c:v","libx264","-preset","fast",
           "-threads","12","-crf","16","-maxrate","12M" if full else "3650k","-bufsize","24M" if full else "5900k","-pix_fmt","yuv420p",
           "-colorspace","bt709","-color_trc","bt709","-color_primaries","bt709",
           "-video_track_timescale","24000",work/f"{stage}-picture.mp4"]
    blank = footer(None)
    captions = [blank]*frames
    for r in lines:
        start,end = round(r["start"]*24),round(r["end"]*24)
        require(0<=start<end<=frames, "Check "+r["id"])
        captions[start:end] = [footer(r)]*(end-start)
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for cap in captions:
            proc.stdin.write(cap)
        proc.stdin.close()
        require(proc.wait()==0,"Video encode failed")
    log=dict(l.split("=",1) for l in (work/"video-progress.txt").read_text().splitlines() if "=" in l)
    require(int(log["frame"])==frames and log["drop_frames"]==log["dup_frames"]=="0",
            "Unexpected frame count or time base in scene assembly")


def release():
    metadata()
    def ff(*args):
        subprocess.run(["ffmpeg","-hide_banner","-v","error","-y",*args],check=True)
    ff("-i",work/f"{stage}-picture.mp4","-i",work/f"{stage}-mix.wav","-i",work/f"{stage}-chapters.txt",
       "-map","0:v","-map","1:a","-map_chapters","2","-c:v","copy",
       "-c:a","aac","-aac_ms","0","-b:a","288k","-movflags","+faststart","-movie_timescale","1000",
       "-metadata","title="+title,
       "-metadata:s:a:0","handler_name=Sawyer · Grimdark",out/(name+".mp4"))
    ff("-i",work/f"{stage}-mix.wav","-c:a","libmp3lame","-b:a","256k","-metadata",
       "title="+title,"-metadata","artist=BA Commander",out/(name+".mp3"))
    ff("-i",work/f"{stage}-local.wav","-c:a","aac","-aac_ms","0","-b:a","224k","-movflags","+faststart",
       out/comparison)


def small():
    """Compact portable copy plus a close check of the teleport, with the full mix."""
    require(extended,"Use --six for the compact review")
    import sys
    sys.path.insert(0,str(root/"skills/ba-battle-report/scripts"))
    from check_media import check
    def ff(*args):
        subprocess.run(["ffmpeg","-hide_banner","-v","error","-y",*args],check=True)
    sample = out/("Teleport-Full.mp4" if full else "Rapid-Ingress.mp4")
    ff("-ss","115","-i",out/(name+".mp4"),"-t","13.25","-map","0:v","-map","0:a",
       "-map_metadata","-1","-map_chapters","-1","-vf","fade=in:s=0:n=3,fade=out:s=311:n=6",
       "-af","afade=t=in:d=0.035,afade=t=out:st=13.157:d=0.09","-c:v","libx264","-crf","16",
       "-preset","fast","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-movflags","+faststart",sample)
    check(sample,318,1)
    if full:
        # A continuous pass through the score, radio line, attacks and saving throws.
        clip=out/"Grievous-Blow.mp4"
        ff("-ss","284.25","-i",out/(name+".mp4"),"-t","29.25","-map","0:v","-map","0:a",
           "-map_metadata","-1","-map_chapters","-1","-vf","fade=in:s=0:n=2,fade=out:s=695:n=6",
           "-af","afade=t=in:d=0.025,afade=t=out:st=29.15:d=0.1","-c:v","libx264","-crf","16",
           "-preset","fast","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-movflags","+faststart",clip)
        check(clip,702,1)
    portable=out/(name+"-720p.mp4")
    ff("-i",out/(name+".mp4"),"-map","0:v","-map","0:a","-map_chapters","0",
       "-vf","scale=1280:720:flags=lanczos","-c:v","libx264","-crf","17","-maxrate","1050k" if full else "1630k",
       "-bufsize","2100k" if full else "3260k","-preset","fast","-pix_fmt","yuv420p","-threads","12",
       *(["-c:a","aac","-b:a","224k","-aac_ms","0"] if full else ["-c:a","copy"]),
       "-movflags","+faststart","-movie_timescale","1000",portable)
    check(portable,frames,1,chapters=chapters)
    require(portable.stat().st_size<100_000_000,"Check the portable movie size")


def check_release():
    sys.path.insert(0,str(root/"skills/ba-battle-report/scripts"))
    from check_media import check
    check(out/(name+".mp4"),frames,1,chapters=chapters)
    details = subprocess.run(["ffmpeg","-v","error","-i",out/(name+".mp4"),"-f","ffmetadata","-"],
                             capture_output=True,check=True,encoding="utf8")
    require(not details.stderr and all("title="+h+"\n" in details.stdout for _,h in chapters),
            "Chapter names missing")
    for f in (name+".mp3",comparison):
        check(out/f,frames,1,True)


if __name__=="__main__":
    if "--picture" in sys.argv:picture()
    if "--release" in sys.argv:release()
    if "--check" in sys.argv:check_release()
    if "--small" in sys.argv:small()
