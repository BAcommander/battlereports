"""Offline script and take planning for the Sawyer pilot. Preserve the Cut 25 review."""
import base64
import json
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(root / "cut25"))
import narration
from narration import edit, require
intake = edit.prev.intake
timeline = edit.load(root / "cut24/timeline.json")
protected = edit.load(root / "cut24/protected-lines.json")
change = {"N024": "Turn 2: Holding two objectives gives Andrew ten points for Take and Hold."}
rows = [dict(r, text=change.get(r["id"], r["text"])) for r in timeline]
by_id = {r["id"]: r for r in rows}
# The title card has extra room before and after the original read.
by_id["N004"].update(start=213/24, end=305/24)
by_id["N008"].update(start=576/24, end=645/24)
edits = {}
for stage,low,high in (("three","N010","N046"), ("six","N047","N084")):
    changes = edit.load(here/(stage+"-minute-edit.json"))
    for key, settings in changes.items():
        require(by_id[key]["kind"] == "Narration" and low <= key <= high, "Check edit scope")
        by_id[key].update({k:v for k,v in settings.items() if k in ("start","end")})
    edits.update(changes)
require(all(a["start"] < a["end"] <= b["start"] for a,b in zip(rows,rows[1:])), "Overlapping cues")
require([r["id"] for r in timeline if r["text"] != by_id[r["id"]]["text"]] == ["N024"], "Script drift")
require(protected["N024"]["text"] == "Turn 2: Holding 2 objectives give Andrew 10 points for Take and Hold.",
        "Check the original line")
protected["N024"] = dict(text=change["N024"], source="John approved the wording correction after Cut 25")


def prepare():
    edit.dump(here / "timeline.json", rows)
    edit.dump(here / "protected-lines.json", protected)
    text = (root / "cut24/PLAN.md").read_text(encoding="utf8")
    text = text[text.index("## 00:00"):]
    text = text.replace(edit.words["N024"], change["N024"])
    def stamp(t):
        return f"{int(t//60):02}:{t%60:06.3f}"
    for old, new in zip(timeline,rows):
        if old["start"] != new["start"]:
            tag = " · "+old["id"]
            text = text.replace(stamp(old["start"])+tag, stamp(new["start"])+tag)
            require(stamp(new["start"])+tag in text, "Check timed script "+tag)
    require(text.count(change["N024"]) == 1, "Missing correction")
    (here / "PLAN.md").write_text("# Sawyer recording script · Blood Angels vs Necrons\n\n"
        "For the completed film use the [final script and timings](FULL.md). N024 includes the approved correction. The [extended Sawyer preview](review/SixMinutes.html) covers N001–N084, R001–R017 and T001–T017. "
        "The [first 03:07](review/Review.html) remains available without the new teleport sound. "
        "The [Cut 25 review](../cut25/review/Review.html) retains the previous recording.\n\n"+text, encoding="utf8")


def recording_plan():
    narration.recording_plan()
    require(edit.load(here / "timeline.json") == rows, "Reconcile the recording timeline")
    require(edit.load(here / "protected-lines.json") == protected, "Reconcile protected lines")
    require(all(by_id[k]["text"] == v["text"] for k,v in protected.items()), "Protected wording changed")
    source = dict(edit.prev.src, rows=[dict(r, start=by_id[r["id"]]["start"], end=by_id[r["id"]]["end"])
                                      for r in edit.prev.src["rows"]])
    reviewed = [dict(r, text=by_id[r["id"]]["text"]) for r in source["rows"]]
    result = intake.plan(source, dict(edit.prev.doc, rows=reviewed, draft=source["draft"]))
    result["cut"] = 26
    cues = result["reused"] + [c for b in result["batches"] for c in b["takes"]]
    require(sorted((c["id"], c["text"]) for c in cues) ==
            sorted((r["id"], r["text"]) for r in rows if r["kind"] == "Narration"), "Narrator mismatch")
    for c in cues:
        r = by_id[c["id"]]
        c.update(filmStart=r["start"], filmEnd=r["end"])
    return result


def save_captures(keys):
    for key in keys:
        text = by_id[key]["text"]
        fingerprint = intake.take_id(text)
        take = edit.load(intake.WORK / "requests" / (fingerprint + ".json"))
        require((take["cue"], take["text"], take["voice_id"], take["model"]) ==
                (key, text, intake.PROFILE["voice_id"], intake.PROFILE["model_id"]), "Unexpected response")
        data = base64.b64decode(take["audio_base64"], validate=True)
        wave = subprocess.check_output(["ffmpeg", "-v", "error", "-xerror", "-i", "pipe:0",
            "-ar", "48000", "-ac", "1", "-f", "s16le", "pipe:1"], input=data)
        duration = len(wave) / 96000
        a = take["alignment"]
        starts, ends = a["character_start_times_seconds"], a["character_end_times_seconds"]
        require("".join(a["characters"]) == text and len(starts) == len(ends) == len(text), "Timing mismatch")
        # The alignment includes up to 80 ms of end padding on punctuation or
        # the final letter of the unpunctuated, auditioned "Assault Doctrine" cue.
        require(0.4 < duration < 8 and all(0 <= s < duration + (.12 if ch.isspace() and i==len(text)-1 else 0)
                    and s <= e <= duration +
                    (.12 if i >= len(text.rstrip())-1 and (ch in "….!? " or key=="N041") else 0)
                    for i,(ch,s,e) in enumerate(zip(text,starts,ends))),
                "Bad recording duration")
        cache = intake.WORK / "takes"
        if not intake.cached(fingerprint, cache):
            intake.save_take(text, data)
        require((cache / (fingerprint+".mp3")).read_bytes() == data, "Different recording exists")
        print(key, duration, "seconds. Cost", take["cost"])


if __name__ == "__main__":
    if "--prepare" in sys.argv:
        prepare()
    if "--ingest" in sys.argv:
        save_captures(("N001", "N002"))
    if "--ingest-matchup" in sys.argv:
        save_captures(("N004",))
    if "--ingest-mission" in sys.argv:
        save_captures(("N005", "N006"))
    if "--ingest-angels" in sys.argv:
        save_captures(("N007", "N008", "N009"))
    if "--ingest-three" in sys.argv:
        manifest = edit.load(here / "three-minute-lines.json")
        require([c["id"] for c in manifest] == [f"N{i:03}" for i in range(10,47)] and
                all(c["text"] == by_id[c["id"]]["text"] and intake.take_id(c["text"]) == c["hash"]
                    for c in manifest), "Check approved take list")
        save_captures(c["id"] for c in manifest)
    if "--ingest-six" in sys.argv:
        manifest = edit.load(here / "six-minute-lines.json")
        require([c["id"] for c in manifest] == [f"N{i:03}" for i in range(47,87)] and
                all(c["text"] == by_id[c["id"]]["text"] and intake.take_id(c["text"]) == c["hash"]
                    for c in manifest), "Check approved extension")
        # Only import actually captured responses. No network calls or placeholder takes.
        save_captures(c["id"] for c in manifest if (intake.WORK/"requests"/(c["hash"]+".json")).is_file())
    if "--ingest-rest" in sys.argv:
        manifest = edit.load(here/"remaining-lines.json")
        require([c["id"] for c in manifest] == [f"N{i:03}" for i in range(85,145)] and
                all(c["text"] == by_id[c["id"]]["text"] and intake.take_id(c["text"]) == c["hash"]
                    for c in manifest), "Check final recording list")
        save_captures(c["id"] for c in manifest)
    plan = recording_plan()
    if "--json" in sys.argv:
        print(json.dumps(plan, indent=2))
    else:
        print("Reused", [c["id"] for c in plan["reused"]], "Pending", plan["requests"], "characters", plan["characters"])
        print(change["N024"])
