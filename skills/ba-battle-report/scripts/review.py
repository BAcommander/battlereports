"""Check a new match and build its 24 fps review page, SRT and optional portable ZIP."""
import argparse
import html
import json
import math
from pathlib import Path
import re
import textwrap
from zipfile import ZipFile

from intake import read, video_id


def require(ok, message):
    if not ok:
        raise ValueError(message)


def number(n):
    return type(n) in (float, int) and math.isfinite(n)


def points(pair):
    return isinstance(pair, list) and len(pair) == 2 and all(type(n) is int for n in pair)


def verify(game, edit):
    key = video_id(game["url"])
    require(game["id"] == key == edit["id"], "Mismatched game or edit")
    require(re.fullmatch(r"cut[0-9]{2,}", edit["cut"]), "Use cut01, cut02, ...")
    duration = edit["duration"]
    require(number(duration) and duration > 0 and abs(round(duration*24)-duration*24)<.00001,
            "Duration must end on a 24 fps frame")
    require(len(game["players"]) == 2 and len(set(game["players"])) == 2, "Identify two distinct players")
    require(edit["title"].strip() and edit["notice"].strip(), "Add matchup and reconstruction disclosure")
    def source(t):
        require(number(t) and 0 <= t < game["source_duration"], f"Bad source time {t}")
    ids = [r["id"] for r in game["units"]]
    require(len(ids) == len(set(ids)), "Duplicate unit ID")
    for event in game["events"]:
        source(event["source_s"])
        require(set(event["units"]) <= set(ids), "Unknown participant in event")
        require(event["basis"] in ("seen","heard","correction","inferred","agreed"), "Missing evidence type")
    score = [0, 0]
    previous = 0
    for row in game["scores"]:
        source(row["source_s"])
        require(row["reason"].strip() and points(row["delta"]) and points(row["total"]),
                "Identify both deltas, totals and the reason")
        score = [a+b for a,b in zip(score,row["delta"])]
        require(score == row["total"], f"Score mismatch at {row['source_s']}s, expected {score}")
        require(number(row["film_s"]) and previous <= row["film_s"] < duration, "Scoring order")
        previous = row["film_s"]
    # Equal awards can be reversed without changing a single running total.
    remaining = iter(game["scores"])
    for check in game.get("score_checks", []):
        source(check["source_s"])
        reason, total = check["reason"], check["total"]
        require(reason.strip() and points(total), "Invalid score checkpoint")
        require(any(row["reason"] == reason and row["total"] == total for row in remaining),
                f"Missing or out-of-order award at {check['source_s']}s: {reason} to {total}")
    if game.get("final") is not None:
        require(game["scores"] and points(game["final"]) and score == game["final"],
                "Ledger disagrees with end card")
    else:
        require(game.get("unresolved"), "Log the unconfirmed score")
        print("Unconfirmed score. Disclose uncertainty on screen.")
    require(edit["scenes"] and edit["scenes"][0]["sec"] == 0, "First scene must start at zero")
    for field in ["scenes","stages","cues","rolls","moments","roster"]:
        previous = -1
        for item in edit.setdefault(field, []):
            t = item["sec"]
            require(number(t) and 0 <= t < duration and item["heading"].strip(), "Invalid "+field)
            if field != "roster":
                require(t >= previous and (field != "scenes" or t > previous), "Unordered "+field)
            if field != "moments":
                source(item["stream"])
            previous = t
    previous = 0
    for item in edit.setdefault("sources", []):
        start, end = item["sec"], item["end"]
        require(number(start) and number(end) and previous <= start < end <= duration
                and item["heading"].strip(), "Invalid or overlapping source insert")
        source(item["stream"])
        previous = end
    edit.setdefault("chapters", [[s["sec"],s["heading"]] for s in edit["scenes"]])
    require(edit["chapters"] and edit["chapters"][0][0] == 0, "Chapter zero missing")
    previous = -1
    for t, title in edit["chapters"]:
        require(previous < t < duration and title.strip(), "Invalid chapter")
        previous = t
    previous = 0
    require(edit["lines"], "No timed captions")
    for a,b,words in edit["lines"]:
        require(previous <= a < b <= duration and words.strip(), f"Caption conflict at {a}")
        previous = b


def stamp(t):
    t = round(t*1000)
    return f"{t//3600000:02}:{t//60000%60:02}:{t//1000%60:02},{t%1000:03}"


def build(game, edit, out, pack):
    verify(game, edit)
    out.mkdir(exist_ok=True,parents=True)
    page = (Path(__file__).resolve().parents[1]/"assets"/"Review.html").read_text(encoding="utf8")
    files = ["Review.html","review-data.js","Captions.srt","Review-720p.mp4"]
    optional = ["Poster.jpg","Male-narration.m4a","Portraits.png","Highlights.mp4"]
    files.extend(n for n in optional if (out/n).is_file())
    if "Highlights.mp4" in files:
        page = page.replace("</footer>", ' · <a href="Highlights.mp4">Highlights</a></footer>')
    edit["alternate"] = "Male-narration.m4a" in files
    edit["portraits"] = "Portraits.png" in files
    if not edit["alternate"]:
        page = page.replace('src="Male-narration.m4a"', '')
    if "Poster.jpg" not in files:
        page = page.replace('poster="Poster.jpg"', '')
    if not edit["portraits"]:
        page = page.replace("url('Portraits.png')", "none")
    else:
        require(sorted(r["idx"] for r in edit["roster"]) == list(range(len(edit["roster"]))),
                "Use one zero-based portrait index per card")
    values = {"TITLE":html.escape(edit["title"]), "NOTICE":html.escape(edit["notice"]),
              "ID":edit["id"], "CUT":edit["cut"], "LAST":round(edit["duration"]*24)-1,
              "WIDTH":46*len(edit["roster"])}
    page = re.sub(r"\{\{([A-Z]+)\}\}",lambda m:str(values[m[1]]),page)
    master = '<source src="Master.mp4" type="video/mp4">'
    portable = page.replace(master,"")
    (out/"Review.html").write_text(page if (out/"Master.mp4").exists() else portable, encoding="utf8")
    (out/"review-data.js").write_text("const edit = "+json.dumps(edit)+";\n", encoding="utf8")
    with (out/"Captions.srt").open("w",encoding="utf8") as f:
        for i,(a,b,words) in enumerate(edit["lines"],1):
            f.write(f"{i}\n{stamp(a)} --> {stamp(b)}\n")
            f.write("\n".join(textwrap.wrap(words,50,break_on_hyphens=False))+"\n\n")
    if pack:
        for n in files:
            require((out/n).is_file() and (out/n).stat().st_size, "Missing "+n)
        target = out.parent / f"{edit['id']}-{edit['cut']}-Review.zip"
        with ZipFile(target,"w") as z:
            z.writestr("Review.html",portable)
            for n in files[1:]:
                z.write(out/n,n)
        with ZipFile(target) as z:
            require(z.testzip() is None and set(z.namelist())==set(files), "Bad ZIP")
        print(target)
    print(out/"Review.html")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cut",type=Path,help="reports/VIDEO_ID/cut01")
    parser.add_argument("--pack",action="store_true")
    args=parser.parse_args()
    game=read(args.cut.parent/"game.json")
    edit=read(args.cut/"edit.json")
    require(args.cut.name==edit["cut"] and args.cut.parent.name==game["id"], "Check output path")
    build(game,edit,args.cut/"review",args.pack)
