"""Verify Cut 26 from tracked files. No credentials or private recordings needed."""
import json
import sys

from full26 import rows, by, edit, here, root, require, recording_plan
from script26 import intake, protected

review = here / "review"
ledger = here / "recordings.json"


def make_ledger():
    """Export only content hashes and usage. Never copy a service response into Git."""
    result = {}
    for cue in recording_plan()["reused"]:
        key = cue["key"]
        tag = cue["id"]
        if tag == "N003":
            path = root / cue["audio"]
            cost = 0  # Reused from the audition, no new request.
        else:
            path = intake.WORK / "takes" / cue["audio"]
            rec = edit.load(intake.WORK / "requests" / (key + ".json"))
            require(rec["cue"] == tag and rec["text"] == cue["text"], "Capture mismatch " + tag)
            cost = int(rec["cost"])
        result[tag] = dict(inputHash=key, audioSha256=intake.digest(path.read_bytes()), credits=cost)
    return dict(profile=intake.PROFILE, takes=result)


def verify():
    require(edit.load(here / "full-timeline.json") == rows, "Film timing changed")
    require(edit.load(here / "protected-lines.json") == protected, "Check protected wording")
    data = (review / "full-data.js").read_text(encoding="utf8").strip()
    player = json.loads(data.removeprefix("const edit = ").removesuffix(";"))
    subs = (review / "Sawyer-Full.srt").read_text(encoding="utf8").strip().split("\n\n")
    require(len(subs) == len(player["lines"]) == len(player["rolls"]) == len(by) == 193, "Cue count")
    require(len(player["chapters"]) == 33 and len(player["scenes"]) == 54, "Film navigation")
    for i, (r, sub, line, jump) in enumerate(zip(rows, subs, player["lines"], player["rolls"]), 1):
        tag = r["id"]
        timing = edit.stamp(r["start"]) + " --> " + edit.stamp(r["end"])
        require(sub.splitlines() == [str(i), timing, r["text"].strip()], "Subtitle " + tag)
        require(line == [r["start"], r["end"], r["text"]], "Player caption " + tag)
        require(jump["sec"] == r["start"] and jump["heading"] == r["text"]
                and jump["description"].startswith(tag + " · "), "Player jump " + tag)
    for tag, label in [("N071", "A Grievous Blow"), ("R015", "Vox · Terminator")]:
        require(any(c["heading"] == label and c["sec"] == by[tag]["start"] for c in player["cues"]),
                "Missing score or VOX jump " + tag)
    require(by["N071"]["start"] + 2.22 < by["R015"]["start"], "Score and VOX overlap")
    doc = edit.load(ledger)
    takes = doc["takes"]
    require(doc["profile"] == intake.PROFILE, "Check voice profile")
    require(set(takes) == {r["id"] for r in rows if r["kind"] == "Narration"}, "Check recordings")
    for tag, take in takes.items():
        require(take["inputHash"] == intake.take_id(by[tag]["text"]), "Check speech input " + tag)
    original = root / "cut22/narration/audition/Sawyer.mp3"
    require(takes["N003"]["audioSha256"] == intake.digest(original.read_bytes()), "Check audition")
    require(takes["N003"]["credits"] == 0 and sum(t["credits"] for t in takes.values()) == 3058,
            "Check billed usage")
    print("193 cues, 144 Sawyer takes, protected script, captions, player and usage verified.")
    return player["chapters"]


if __name__ == "__main__":
    if "--write-ledger" in sys.argv:
        edit.dump(ledger, make_ledger())
    if "--private" in sys.argv:
        require(make_ledger() == edit.load(ledger), "Private cache differs from archive")
    chapters = verify()
    if "--media" in sys.argv:
        sys.path.insert(0, str(root / "skills/ba-battle-report/scripts"))
        from check_media import check
        check(review / "Sawyer-Full-720p.mp4", 14376, 1, chapters=chapters)
        for filename in ("Compare-Local-Full.m4a", "Sawyer-Full.mp3"):
            check(review / filename, 14376, 1, audio_only=True)
        check(review / "Teleport-Full.mp4", 318, 1)
        check(review / "Grievous-Blow.mp4", 702, 1)
