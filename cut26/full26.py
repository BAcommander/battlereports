"""Apply the last review to the 599-second film without changing the earlier previews."""
import script26 as base
from script26 import here,root,edit,require
from collections import Counter
import json

changes=edit.load(here/"full-edit.json")
require(all(k in base.by_id and (k in ("N071","R015") or "N085"<=k<="N144") for k in changes),
        "Check revision scope")
rows=[]
for r in base.rows:
    settings=changes.get(r["id"],{})
    rows.append(dict(r,**{k:v for k,v in settings.items() if k in ("start","end")}))
rows.sort(key=lambda r:r["start"])
by={r["id"]:r for r in rows}
require(Counter(r["kind"] for r in rows)=={"Narration":144,"Radio":22,"Table":27}, "Cue inventory")
require(all(a["start"]<a["end"]<=b["start"] for a,b in zip(rows,rows[1:])) and
        rows[-1]["end"]<599,"Overlapping cues")
require([r["id"] for r in rows if r["scene"]==29]==["N071","R015","N072","N073","N074"],
        "Check award and radio order")
require(all(by[k]["text"]==v["text"] for k,v in base.protected.items()),"Reviewed wording changed")

def recording_plan():
    p=base.recording_plan()
    require(not p["requests"] and len(p["reused"])==144,"Restore private recordings before mixing")
    for c in p["reused"]:
        r=by[c["id"]]
        c.update(filmStart=r["start"],filmEnd=r["end"])
    return p

def plan():
    edit.dump(here/"full-timeline.json",rows)
    doc=["# Cut 26 · Blood Angels vs Necrons · Sawyer",
         "", "[Open the film](review/Full.html) · [Captions](review/Sawyer-Full.srt) · [Review changes](feedback-full.txt)",""]
    for i,scene in enumerate(edit.track["scenes"],1):
        doc += ["## "+edit.stamp(scene["sec"])[3:8]+" · "+scene["heading"],"",
                f'[Source scene](https://www.youtube.com/watch?v=OsyarzuMzEA&t={scene["stream"]}s)',""]
        for r in rows:
            if r["scene"]==i:
                doc.append("- "+edit.stamp(r["start"])[3:].replace(",",".")+" · "+r["id"]+" · "+r["text"].strip())
        doc.append("")
    (here/"FULL.md").write_text("\n".join(doc),encoding="utf8")

if __name__=="__main__":
    plan()
    print(len(rows),"cues.",len(recording_plan()["reused"]),"verified narrator takes.")
