"""Export offline navigation data and optionally pack a standalone review folder."""
import sys
from zipfile import ZipFile
from show import *
stage_times=[64,80,93,109,142,175,212,242,272,293,311,325,347]
stages=[dict(sec=sec,heading=s['title'],stream=s['sourceSeconds'],round=s['round'],description=s['description']) for sec,s in zip(stage_times,data['stages'],strict=True)]
payload=dict(chapters=chapters,stages=stages,scenes=[{k:r[k] for k in ('sec','stream','heading','round','narration','end')} for r in rows])
(out/'review-data.js').write_text('const edit = '+json.dumps(payload,ensure_ascii=False,indent=2)+';\n',encoding='utf8')

if '--pack' in sys.argv:
    target=root/'The-Empty-Corner-Review.zip'
    page=(out/'Review.html').read_text(encoding='utf8')
    page=page.replace('<source src="The-Empty-Corner.mp4" type="video/mp4">','')
    page=page.replace("v.querySelectorAll('source')[1]", "v.querySelector('source')")
    page=page.replace('<a href="../../references/Replay-map-tools.zip">Andrew’s original map tools</a> &nbsp; · &nbsp; ','')
    page=page.replace('../photos.json','photos.json')
    with ZipFile(target,'w') as archive:
        archive.writestr('Review.html',page)
        archive.write(root/'photos.json','photos.json')
        for name in ['review-data.js','Poster.jpg','The-Empty-Corner.srt','Review-720p.mp4']:
            archive.write(out/name,name)
    with ZipFile(target) as archive:
        assert archive.testzip() is None
        print(target,archive.namelist())
