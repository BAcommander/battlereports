"""Build offline review navigation and a portable pack. Run after preparing plates."""
from zipfile import ZipFile
from timeline import *
decisions=[(a-.2,who,name,cost,stream) for a,b,who,name,cost,_,stream in calls]
import subprocess
import sys

from pathlib import Path
moments=[(75.45,'The Immortals move'),(106.2,'Arrival and reaction'),(140.8,'Two charges'),
 (146.23,'Bike Chaplain'),(155.6,'Round two score'),(165.85,'Guard advance'),
 (187.5,'Thunder hammers'),(233.7,'Reanimation'),(265.94,'Charge and movement cap'),
 (291.65,'Saves and damage'),(325,'Thunderstrike and bikes'),(331,'Land Speeder'),
 (381,'Three cards and a thirteen-point lead'),(389.4,'Left flank'),(428,'End of turn scoring'),
 (455,'Three objectives'),(461,'Primary cap'),(516,'Closing words'),(526,'At the table')]
page=(v8.out/'Review.html').read_text(encoding='utf8')
for key in ['Cut 08','cut 08','Cut08','cut08','Cut-08']:
    page=page.replace(key,key.replace('08',root.name[-2:]))
options=''.join(f'<option value="{a}">{tc(int(a))[3:]} · {label}</option>' for a,label in moments)
page=page[:page.index('<option value="138"')]+options+page[page.index('</select><button id="voice"'):]
if version==11:
    page=page.replace('<span class="tag">Review cut 11</span>', '<a href="Highlights.mp4" target="_blank" rel="noreferrer">Compare 08 and 11</a><span class="tag">Review cut 11</span>')
page=page.replace(' if(t>=526)', ''' const roll=edit.rolls.findLast(x=>x.sec<=t)
 if(roll && t<roll.sec+roll.length)return {...r,stream:roll.stream}
 const decision=edit.decisions.find(x=>x.sec<=t&&t<x.end)
 if(decision)return {...r,stream:decision.stream}
 if(t>=526)''')
page=page.replace(' const r=edit.scenes.findLast(r=>r.sec<=t)||edit.scenes[0]', ''' const r=edit.scenes.findLast(r=>r.sec<=t)||edit.scenes[0]
 if(t>=153.45&&t<159)return {...r,stream:4200}
 if(t>=214.15&&t<221)return {...r,stream:6660}
 if(t>=300&&t<307)return {...r,stream:8100}
 if(t>=328.05&&t<331)return {...r,stream:8958}
 if(t>=399.25&&t<406)return {...r,stream:t<403.4?11260:11440}
 if(t>=428&&t<435)return {...r,stream:12560}
 if(t>=461&&t<471)return {...r,stream:12800}''')
(out/'Review.html').write_text(page,encoding='utf8')

stage_times=[64,80,93,109,142,175,212,242,272,293,311,325,347]
stages=[dict(sec=round(film_time(sec)),heading=s['title'],stream=s['sourceSeconds'],round=s['round'],description=s['description']) for sec,s in zip(stage_times,data['stages'],strict=True)]
stages[0]['description']+=" John's Invader ATV is inside the home ruin."
stages[2]['description']+=" The ATV is still holding the home objective."
cues=[]
for r in rows:
    for a,b,k in r['lines']:
        if k in comms:
            role,words=comms[k][:2]
            cues.append(dict(sec=r['sec']+a,heading='Vox · '+role,stream=r['stream'],description=words))
for sec,who,name,cost,stream in decisions:
    cues.append(dict(sec=sec+.2,heading=name,stream=stream,description=who+' · '+cost))
rolls=[dict(length=row[3],sec=slots[k][0],heading=('Saves and 5+ Feel No Pain' if k=='@ones' else row[4].title()),stream=int(row[2]),description=row[1]) for k,row in live.items()]
# First appearance of each model in the sidebar. Card thumbnails are a single sprite.
roster=[]
points=[100,220,290,130,75,90,85,150,115,70,135,50,80,75,120,360,175,195,60,155,90,75,60]
counts=[2,1,1,1,1,2,2,1,1,1,3,3,2,1,1,1,1,1,3,1,1,2,3]
for team in [True,False]:
    for i,key in enumerate(keys):
        if tone_index(key)!=team:continue
        t,r=next((r['sec']+a,r) for r in rows if 60<=r['sec']<455 for a,k in cards(r) if k==key)
        info=('John · Blood Angels' if team else 'Andrew · Necrons')+' · '+str(counts[i])+' × '+str(points[i])+' pts'
        roster.append(dict(sec=t+.34,stream=r['stream'],heading=portraits[key],description=info,idx=i))
    assert sum(points[r['idx']]*counts[r['idx']] for r in roster if tone_index(keys[r['idx']])==team)==(1995 if team else 2000)
if '--cards' in sys.argv:
    import film
    sheet=film.sk.Surface(112*len(keys),112)
    film.c=film.art.c=sheet.getCanvas()
    film.c.clear(film.col(film.D))
    for i,key in enumerate(keys):film.draw(film.token(i),112*i,0,112,112)
    sheet.makeImageSnapshot().save(str(out/'Portraits.png'),film.sk.kPNG)
lines=[[round(r['sec']+a,3),round(r['sec']+b,3),s] for r in rows for a,b,s in captions_at(r)]
payload=dict(decisions=[dict(sec=a,end=b,stream=src) for a,b,_,_,_,_,src in calls],lines=lines,cues=sorted(cues,key=lambda e:e['sec']),rolls=rolls,roster=roster,chapters=chapters,stages=stages,
    scenes=[{k:r[k] for k in ('sec','stream','heading','round','narration','end')} for r in rows])
(out/'review-data.js').write_text('const edit = '+json.dumps(payload,ensure_ascii=False,indent=2)+';\n',encoding='utf8')
if '--audio' in sys.argv:
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(work/'male.wav'),'-c:a','aac','-b:a','160k','-movflags','+faststart',str(out/'Male-narration.m4a')],check=True)
if '--pack' in sys.argv:
    target=root/(stem+'-Review.zip')
    page=(out/'Review.html').read_text(encoding='utf8')
    page=page.replace('<source src="'+stem+'.mp4" type="video/mp4">','')
    page=page.replace("v.querySelectorAll('source')[1]", "v.querySelector('source')")
    page=page.replace('../../cut04/photos.json','photos.json').replace('../../references/','')
    with ZipFile(target,'w') as archive:
        archive.writestr('Review.html',page)
        archive.write(previous/'photos.json','photos.json')
        for name in ['blood.txt','necrons.txt']:archive.write(root.parent/'references'/name,name)
        files=['review-data.js','Poster.jpg',stem+'.srt','Review-720p.mp4','Male-narration.m4a','Portraits.png']
        if version==11:files.append('Highlights.mp4')
        for name in files:
            archive.write(out/name,name)
    with ZipFile(target) as archive:
        assert archive.testzip() is None
        print(target,archive.namelist())
