"""Keep the Cut 22 navigation, with the new performances, notes and corrected cue list."""
from script23 import *
import re,shutil
from zipfile import ZipFile
events=load(here/'timeline.json')
by23={r['id']:r for r in events}
package=here/(name+'-Review.zip')
def flip_ids(text):
    return re.sub(r"""(?<=['"])(fe)?male(?=['"])""",lambda x:'male' if x[1] else 'female',text)
def prepare():
    for f in ('Poster.jpg','Portraits.png','The-Sixth-Point.mp3'):
        shutil.copyfile(old/f,out/f)
    credits=(old/'Credits.txt').read_text('utf8').replace('CUT 22','CUT 23').replace('Film arrangement for Cut 22.','Cut 22 film arrangement, remixed for the reviewed script.').replace('Narration uses synthetic voices.', 'Both check narrations use Kokoro running locally. No paid narration was used.')
    (out/'Credits.txt').write_text(credits,'utf8')
    track['lines']=[[r['in23'],r['out23'],r['text']] for r in events]
    for i,scene in enumerate(track['scenes'],1):
        scene['narration']=' / '.join(r['text'] for r in events if r['scene']==i)
    for stage in track['stages']:
        stage['description']=stage['description'].replace('return to strength','return to almost full strength')
    for cue,r in zip([c for c in track['cues'] if c['heading'].startswith('Vox')],[r for r in events if r['kind']=='Radio'],strict=True):
        assert abs(cue['sec']-r['start'])<.02
        cue.update(sec=r['in23'],description=r['text'].split(']',1)[1].strip())
    track['cues'].sort(key=lambda c:c['sec'])
    (out/'review-data.js').write_text('const edit = '+json.dumps(track,indent=2,ensure_ascii=False)+';\n','utf8')
    page=re.sub(r'([Cc]ut[ -]?)22',r'\g<1>23',(old/'Review.html').read_text('utf8'))
    page=flip_ids(page).replace('Male-narration.m4a','Female-narration.m4a')
    page=page.replace('>Female</button>','>Grimdark · local</button>').replace('>Male</button>','>Female · local</button>')
    page=page.replace("'Score only':'Male'):'Female'","'Score only':'Female · local'):'Grimdark · local'")
    page=page.replace('The landing gap','Even the sons of Sanguinius…').replace('two narrator mixes','local narration preview')
    page=page.replace('<title>Blood Angels vs Necrons · BA Commander</title>','<title>Cut 23 · Blood Angels vs Necrons · BA Commander</title>')
    for v,k,title in [('137.3','N037','Destroyers charge the ATV'),('152.1','N040','Round two score'),('158.64','N041','Assault Doctrine'),('174','N044','Seven wounds, then one'),('257.0','N062','Almost full strength'),('330.22','N078','Overwatch and casualty'),('401.4','N097','Last of the Guard')]:
        t=round(by23[k]['in23']-.12,3)
        page,n=re.subn('<option value="'+re.escape(v)+'">[^<]+</option>',f'<option value="{t}">{int(t)//60:02}:{int(t)%60:02} · {title}</option>',page)
        assert n==1
    assert not re.search(r'[Cc]ut[ -]?22',page)
    (out/'Review.html').write_text(page,'utf8')
    return page
def pack(page):
    page=page.replace('<source src="'+name+'.mp4" type="video/mp4">','')
    page=page.replace("v.querySelectorAll('source')[1]","v.querySelector('source')")
    page=page.replace('../../cut04/photos.json','photos.json').replace('../../references/','')
    with ZipFile(package,'w') as archive:
        archive.writestr('Review.html',page)
        archive.write(repo/'cut04/photos.json','photos.json')
        for f in ['blood.txt','necrons.txt']:archive.write(repo/'references'/f,f)
        for f in ['review-data.js','Poster.jpg',name+'.srt','Review-720p.mp4','Female-narration.m4a','Portraits.png','Credits.txt','Highlights.mp4','The-Sixth-Point.mp3']:
            archive.write(out/f,f)
    with ZipFile(package) as z:
        assert z.testzip() is None
        links=set(re.findall(r'(?:href|src|poster)="([^"]+)"',page))
        links.update(re.findall(r"url\('([^']+)'\)",page))
        assert links==set(z.namelist())-{'Review.html'},links.symmetric_difference(set(z.namelist()))
        z.extractall(work/'portable')
        print(package,len(z.namelist()),'verified')
def plan():
    lines=['# Cut 23 · Blood Angels vs Necrons','','Local voice preview with the reviewed wording. Duration 9:59 at 24 fps. The opening and the Destroyers correction take precedence over the original editor export. The original score is The Sixth Point.','','[Review the full film](review/Review.html) · [Previous cut](../cut22/PLAN.md)','','The stream links refer to the corresponding tactical scenes. Live exchanges and individual rolls have more precise links in the player.']
    for i,scene in enumerate(track['scenes'],1):
        t=int(scene['sec'])
        lines+=['',f"## {t//60:02}:{t%60:02} · {scene['heading']}",'',f"[Watch this moment in the stream](https://www.youtube.com/watch?v=OsyarzuMzEA&t={scene['stream']}s)",'']
        for r in events:
            if r['scene']==i:
                t=r['in23']
                lines.append(f"- {int(t)//60:02}:{t%60:06.3f} · {r['id']} · "+r['text'].strip())
    (here/'PLAN.md').write_text('\n'.join(lines)+'\n','utf8')
if __name__=='__main__':
    page=prepare()
    plan()
    pack(page)
