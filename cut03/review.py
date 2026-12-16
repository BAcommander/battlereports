"""Export offline navigation data and optionally pack a standalone review folder."""
import sys
from zipfile import ZipFile
from show import *
stage_times=[64,80,93,109,142,175,212,242,272,293,311,325,347]
stages=[dict(sec=sec,heading=s['title'],stream=s['sourceSeconds'],round=s['round'],description=s['description']) for sec,s in zip(stage_times,data['stages'],strict=True)]
stages[0]['description']+=" John's Invader ATV is tucked inside the home ruin. See 01:09."
stages[2]['description']+=" The ATV is still holding the objective."
cues=[]
for r in rows:
    for a,b,key in r['lines']:
        if key in comms:
            role,caption,_,_=comms[key]
            cues.append(dict(sec=r['sec']+a,heading='Vox · '+role,stream=r['stream'],description=caption))
for a,b,who,name,cost,sec,_ in calls:
    label=who+' · '+(cost or 'Stratagem')
    if name=='Counteroffensive':label+=' · Identified from the reported interrupt.'
    if name=='Thunderstrike':label+=' · The original notes did not identify a stratagem name.'
    cues.append(dict(sec=a,heading=name,stream=next(r['stream'] for r in rows if r['sec']==sec),description=label))
payload=dict(cues=sorted(cues,key=lambda e:e['sec']),chapters=chapters,stages=stages,scenes=[{k:r[k] for k in ('sec','stream','heading','round','narration','end')} for r in rows])
(out/'review-data.js').write_text('const edit = '+json.dumps(payload,ensure_ascii=False,indent=2)+';\n',encoding='utf8')

if '--pack' in sys.argv:
    target=root/'The-Empty-Corner-Cut03-Review.zip'
    page=(out/'Review.html').read_text(encoding='utf8')
    page=page.replace('<source src="The-Empty-Corner-Cut03.mp4" type="video/mp4">','')
    page=page.replace("v.querySelectorAll('source')[1]", "v.querySelector('source')")
    page=page.replace('<a href="../../references/Replay-map-tools.zip">Andrew’s original map tools</a> &nbsp; · &nbsp; ','')
    page=page.replace('../photos.json','photos.json')
    with ZipFile(target,'w') as archive:
        archive.writestr('Review.html',page)
        archive.write(root/'photos.json','photos.json')
        for name in ['review-data.js','Poster.jpg','The-Empty-Corner-Cut03.srt','Review-720p.mp4']:
            archive.write(out/name,name)
    with ZipFile(target) as archive:
        assert archive.testzip() is None
        print(target,archive.namelist())
