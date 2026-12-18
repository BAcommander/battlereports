"""Use the familiar per-cut review controls and the actual preview boundaries."""
from preview26 import root, here, out, name, chapters, seconds, lines, stop, frames, require, extended, comparison, full
import re
import json
import shutil
from html import escape

base = root / "cut25/review"
track = json.loads((base/"review-data.js").read_text(encoding="utf8").strip()[13:-1])
for key in ("stages","roster","cues","sources","decisions","scenes"):
    track[key] = [r for r in track[key] if r["sec"]<stop]
if full:
    by_id = {r["id"]:r for r in lines}
    radio = next(r for r in track["cues"] if "abomination" in r["description"])
    radio["sec"] = by_id["R015"]["start"]
    track["cues"].append(dict(sec=by_id["N071"]["start"],stream=radio["stream"],
                              heading="A Grievous Blow",description="John · +5 VP"))
if extended:
    track["cues"].sort(key=lambda r:r["sec"])
    # Retain the precise source of each live dice insert when reusing the Script tab.
    track["sources"][:0]=[dict(sec=r["sec"],end=r["sec"]+r["length"],stream=r["stream"])
                          for r in track["rolls"] if r["sec"]<stop]
track["chapters"] = chapters
track["lines"] = [[r["start"],r["end"],r["text"]] for r in lines]
track["rolls"] = []
for i,scene in enumerate(track["scenes"],1):
    cues = [r for r in lines if r["scene"] == i]
    scene["narration"] = " / ".join(r["text"] for r in cues)
    scene["sec"] = min(scene["sec"],cues[0]["start"])
    if i>1:track["scenes"][i-2]["end"] = scene["sec"]
    for r in cues:
        t = r["start"]
        stream = next((s["stream"] for s in track["sources"]+track["decisions"]
                       if s["sec"]<=t<s["end"]),scene["stream"])
        track["rolls"].append(dict(sec=t,stream=stream,heading=r["text"],length=0,
                                  description=r["id"]+" · "+scene["heading"]))
track["scenes"][-1]["end"] = seconds
require(len(track["rolls"])==len(lines) and len(track["scenes"])==lines[-1]["scene"],"Incomplete scene list")
datafile="six-data.js" if extended else "review-data.js"
creditfile="Six-Credits.txt" if extended else "Credits.txt"
playerfile="SixMinutes.html" if extended else "Review.html"
if full:
    datafile,creditfile,playerfile="full-data.js","Full-Credits.txt","Full.html"
(out/datafile).write_text("const edit = "+json.dumps(track,indent=2,ensure_ascii=False)+";\n",encoding="utf8")
for f in ("Portraits.png","Poster.jpg"):
    shutil.copyfile(base/f,out/f)
credits = (base/"Credits.txt").read_text(encoding="utf8").split("Both check narrations")[0]
remaining = (base/"Credits.txt").read_text(encoding="utf8").split("Unit radio is dramatised.")[-1].split(" The last moves")[0]
extra = ("\nOriginal Rapid Ingress sound designed for this preview. Ends on the Land Speeder in round three.\n"
         if extended else "\nThis excerpt ends at the Terminators’ charge in round two.\n")
credit_text = (credits.replace("CUT 25","CUT 26 · SAWYER PREVIEW")+
    "Review narration by ElevenLabs Sawyer with local Grimdark processing.\n"
    "Switch to the earlier Kokoro mix to compare. The captions follow Sawyer. Unit radio is dramatised.\n"
    f"This preview includes {17 if extended else 13} of the full film’s 22 radio calls. Full film credits follow."+
    remaining+extra)
if full:
    original=(base/"Credits.txt").read_text(encoding="utf8")
    credit_text=(credits.replace("CUT 25","CUT 26 · SAWYER")+
        "Narrated by ElevenLabs Sawyer with local Grimdark processing.\n"
        "The optional comparison uses the earlier local Kokoro narrator. Captions follow Sawyer.\n"
        "Unit radio is dramatised."+original.split("Unit radio is dramatised.")[-1]+
        "\nOriginal Rapid Ingress sound design and revised Grievous Blow sequence for Cut 26.\n")
(out/creditfile).write_text(credit_text,encoding="utf8")
page = (base/"Review.html").read_text(encoding="utf8")
def sub(pattern,new):
    global page
    page,count = re.subn(pattern,lambda m:new,page,count=1)
    require(count==1,pattern)
def replace(a,b):
    global page
    require(a in page,a)
    page=page.replace(a,b)

replace("14375",str(frames-1))
replace("cut25-v1","cut26-three-minutes-v1")
replace("Cut-25-notes","Cut-26-Sawyer-notes")
replace("Cut 25","Cut 26")
replace("Review cut 25","Sawyer · 03:07")
replace("Cut 26 · local narration preview","Cut 26 · Sawyer preview")
replace("Blood-Angels-vs-Necrons-Cut25.srt",name+".srt")
replace('href="Highlights.mp4"',f'href="{name}.mp4"')
replace('12-second shooting check','Open MP4')
replace('href="The-Sixth-Point.mp3">The Sixth Point</a>',f'href="{name}.mp3">The Sixth Point with narration</a>')
sub(r'<source src="Blood-Angels[^<]+<source src="Review-720p.mp4" type="video/mp4">',f'<source src="{name}.mp4" type="video/mp4">')
replace("v.querySelectorAll('source')[1]","v.querySelector('source')")
replace("Female-narration.m4a",comparison)
replace("Female · local","Cut 25 · local")
replace("Grimdark · local","Sawyer · Grimdark")
replace('<audio id="music" preload="metadata" src="The-Sixth-Point.mp3"></audio>','')
replace('<button id="solo" aria-pressed="false">Score only</button>','<button id="new">From 00:33</button>')
replace("function choose(alt,solo=false){","function choose(alt){")
replace(" other=el(solo?'music':'alternate')"," other=el('alternate')")
replace(" el('solo').setAttribute('aria-pressed',String(solo))","")
replace("String(alt&&!solo)","String(alt)")
replace("el('solo').onclick=()=>choose(true,true)","el('new').onclick=()=>{choose(false);play(33)}")
replace("(other.id==='music'?'Score only':'Cut 25 · local')","'Cut 25 · local'")
replace("Keep the music and narration files beside the player.",f"Keep {comparison} beside the player.")
replace("13 stages",str(len(track["stages"]))+" stages")
replace(">Dice</button>",">Script</button>")
replace("mode==='rolls'?'Original dice camera and table audio':r.description","r.description")
replace(" if(roll&&t<roll.sec+roll.length)return {...r,heading:roll.heading,stream:roll.stream}\n","")
replace(" const roll=edit.rolls.findLast(x=>x.sec<=t)\n","")
replace("display:grid;grid-template-columns:56px 1fr","display:grid;grid-template-columns:56px minmax(0,1fr)")
replace("Timecode shows minutes, seconds and frames at 24 fps. Download your notes to keep a copy.",
        "Notes use 24 fps. Download your notes to keep a copy. The captions follow Sawyer, including the correction at 01:29.")
sub(r'<p>Dice plays .*?</aside>',"<p>Select Script to replay a line. Vox &amp; CP includes the original unit calls and command decisions. Positions and deployment boundaries are estimated.</p></aside>")
moments = [(0,"Opening"),(33,"Necrons"),(53.45,"Invader ATV"),(74.43,"Ballistus"),
           (89.24,"Take and Hold"),(94.07,"The Nightbringer"),(103.27,"Ophydian Destroyers"),
           (112,"Rapid Ingress"),(128.3,"First blood"),(137.85,"Nine-inch charge"),
           (142.78,"Heroic Intervention"),(159.34,"Assault Doctrine"),(172.7,"Thunderstrike"),(180.97,"Charge")]
if extended:
    replace('review-data.js',datafile)
    replace(f'<source src="{name}.mp4" type="video/mp4">',f'<source src="{name}.mp4" type="video/mp4"><source src="{name}-720p.mp4" type="video/mp4">')
    replace("v.querySelector('source').onerror","v.querySelectorAll('source')[1].onerror")
    replace("v.onloadedmetadata=()=>{", "v.onloadedmetadata=()=>{document.querySelector('header a').href=v.currentSrc;")
    replace('Credits.txt',creditfile)
    replace('cut26-three-minutes-v1','cut26-six-minutes-v1')
    replace('Cut-26-Sawyer-notes','Cut-26-Sawyer-Six-notes')
    replace('Cut 26 · 24 fps','Cut 26 · 05:58 · 24 fps')
    replace('Sawyer · 03:07','Sawyer · 05:58')
    replace('<button id="new">From 00:33</button>',
            '<button id="new">From 03:07</button><button id="teleport">Teleport</button>')
    replace('choose(false);play(33)}',"choose(false);play(187.375)};el('teleport').onclick=()=>{choose(false);play(115.04)}")
    replace('The captions follow Sawyer, including the correction at 01:29.',
            'Captions follow Sawyer. Teleport replays the arrival with its new sound. Cut 25 plays the original mix.')
    replace('#voice{margin-left:auto}', '#voice{margin-left:auto}#new,#teleport{color:var(--gold);border-color:#806840}.bar{gap:8px}')
    replace('Cut 26 · Blood Angels vs Necrons','Cut 26 · 05:58 · Blood Angels vs Necrons')
    moments += [(117.9,"Teleport"),(187.375,"Nine hammers"),(201.98,"The interrupt"),
                (217.92,"The last few"),(229,"Insane Bravery"),(241.63,"Reanimation"),
                (257,"The exposed Outriders"),(272.79,"The intervention"),(284.31,"Thirsty for blood"),
                (291.9,"The last chance"),(305.63,"The shard falls"),(321.65,"Vanguard Veterans"),
                (328.85,"Overwatch"),(334.12,"Thunderstrike"),(342.8,"First Purge"),(355.8,"Land Speeder")]
    if full:
        replace("cut26-six-minutes-v1","cut26-full-v1")
        replace("Cut-26-Sawyer-Six-notes","Cut-26-Sawyer-Full-notes")
        replace("05:58","09:59")
        replace("From 03:07","From 05:57")
        replace("play(187.375)", "play(357.54)")
        replace('<button id="teleport">Teleport</button>',
                '<button id="teleport">Teleport</button><button id="blow">Grievous Blow</button>')
        replace("choose(false);play(115.04)}", "choose(false);play(115.04)};el('blow').onclick=()=>{choose(false);play(287.35)}")
        replace("#new,#teleport{","#new,#teleport,#blow{")
        replace("Cut 25 · local","Local narrator")
        replace("Teleport replays the arrival with its new sound. Cut 25 plays the original mix.",
                "Both voices use the revised teleport and scoring sequence.")
        moments.remove((291.9,"The last chance"))
        moments += [(291.85,"A Grievous Blow"),(294.65,"Terminator VOX"),(357.54,"Charge the Immortals")]
        moments += [(scene["sec"],scene["heading"]) for scene in track["scenes"][34:]]
    moments.sort()
opts = "".join(f'<option value="{t}">{int(t)//60:02}:{int(t)%60:02} · {escape(title)}</option>' for t,title in moments)
sub(r'(<option value="">Review a moment</option>).*?</select>', '<option value="">Review a moment</option>'+opts+'</select>')
# Give reviewers a stable line ID even between scene changes.
replace(" const s=sceneAt(v.currentTime)", """ const s=sceneAt(v.currentTime)
 const cue=edit.rolls.findLast(r=>r.sec<=v.currentTime)
 const lineID=cue&&v.currentTime<edit.lines[edit.rolls.indexOf(cue)][1]?' · '+cue.description.split(' · ')[0]:''""")
replace("stamp()+'  '+s.heading+'  [source '","stamp()+'  '+s.heading+lineID+'  [source '")
for link in re.findall(r'(?:src|href|poster)="([^"]+)"',page):
    if extended and link==name+".mp4" and (out/(name+"-720p.mp4")).exists():continue
    require((out/link).is_file(),link)
(out/playerfile).write_text(page,encoding="utf8")
print("Review ready",out/playerfile)

if extended:
    import sys
    if "--pack" in sys.argv:
        from zipfile import ZipFile
        from preview26 import work
        # The portable version has no dependency on the rest of the repository.
        portable = page.replace(f'<source src="{name}.mp4" type="video/mp4">',"")
        portable = portable.replace('href="'+name+'.mp4"','href="'+name+'-720p.mp4"')
        portable = portable.replace("v.querySelectorAll('source')[1].onerror","v.querySelector('source').onerror")
        files = {}
        extras=["Teleport-Full.mp4","Grievous-Blow.mp4"] if full else ["Rapid-Ingress.mp4"]
        for link in re.findall(r'(?:src|href|poster)="([^"]+)"',portable)+["Portraits.png"]+extras:
            src=out/link
            files[src.name]=src
            portable=portable.replace('"'+link+'"','"'+src.name+'"')
        require(len(files)==(13 if full else 12) and all(p.stat().st_size>0 for p in files.values()),"Check portable files")
        destination=here/("Sawyer-Full-Review.zip" if full else "Sawyer-Review.zip")
        with ZipFile(destination,"w") as z:
            z.writestr("Review.html",portable)
            for fname,src in files.items():
                z.write(src,fname)
        with ZipFile(destination) as z:
            require(z.testzip() is None,"Check review archive")
            z.extractall(work/("portable-full" if full else "portable"))
        print("Portable review",destination)
