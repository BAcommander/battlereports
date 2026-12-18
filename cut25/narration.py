"""Check Cut 25 against the film and print the offline Sawyer plan. No API client."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "cut24"))
import edit24 as edit


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def recording_plan():
    rows = edit.load(edit.here / "timeline.json")
    by_id = {r["id"]: r for r in rows}
    require(len(by_id) == len(rows) == 193, "Missing or duplicated cue")
    require(Counter(r["kind"] for r in rows) == dict(Narration=144, Radio=22, Table=27),
            "Check narrator, radio and table assignments")
    for key, line in edit.load(edit.here / "protected-lines.json").items():
        require(by_id[key]["text"] == line["text"], f"Protected wording changed in {key}")

    review = HERE / "review"
    player = (review / "review-data.js").read_text(encoding="utf8")
    lines = json.loads(player.strip().removeprefix("const edit = ").removesuffix(";"))["lines"]
    require(lines == [[r["start"], r["end"], r["text"]] for r in rows], "Player differs from film timeline")
    subs = (review / "Blood-Angels-vs-Necrons-Cut25.srt").read_text(encoding="utf8").strip().split("\n\n")
    require(len(subs) == len(rows), "Caption count changed")
    for i, (r, sub) in enumerate(zip(rows, subs), 1):
        timing = edit.stamp(r["start"]) + " --> " + edit.stamp(r["end"])
        require(sub.splitlines() == [str(i), timing, r["text"].strip()], "Check caption " + r["id"])

    result = edit.plan()
    result["cut"] = 25
    audition = edit.load(edit.repo / "cut22/narration/audition/Sawyer.json")
    profile = result["profile"]
    require(profile["voice_id"] == audition["voice_id"] and profile["model_id"] == audition["model"],
            "Selected voice or model differs from the Sawyer audition")
    require(profile == edit.load(edit.repo / "cut22/narration/opening.json")["profile"],
            "Speech settings changed since the audition")
    require(not result["notes"], "Review outstanding delivery notes")
    pending = []
    for batch in result["batches"]:
        require(1 <= len(batch["takes"]) <= 4, "Check batch size")
        for cue in batch["takes"]:
            require(by_id[cue["id"]]["scene"] == batch["scene"], "Mixed scene batch")
            pending.append(cue)
    require(len(pending) == result["requests"] == len({c["key"] for c in pending}),
            "Duplicate or missing speech request")
    require(sum(len(c["text"]) for c in pending) == result["characters"], "Check text total")
    for c in result["reused"]:
        require(c.get("audio") or c.get("fromCue"), "Restore cached audio for " + c["id"])
    require(any(c["id"] == "N003" and c.get("audio") for c in result["reused"]),
            "Restore the original N003 region before recording")
    planned = sorted((c["id"], c["text"], c["filmStart"], c["filmEnd"])
                     for c in pending + result["reused"])
    expected = sorted((r["id"], r["text"], r["start"], r["end"])
                      for r in rows if r["kind"] == "Narration")
    require(planned == expected, "Sawyer plan differs from the narrator cues in Cut 25")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print the full offline plan")
    args = parser.parse_args()
    plan = recording_plan()
    if args.json:
        print(json.dumps(plan, indent=2))
    else:
        print("Cut 25 checked against player, captions, protected lines and Sawyer audition.")
        print("Offline only. %d reused, %d pending, %d scene batches, %d characters." %
              (len(plan["reused"]), plan["requests"], len(plan["batches"]), plan["characters"]))
