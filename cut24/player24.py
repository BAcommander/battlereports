"""Review navigation and source links use Cut 24 times, including the revised Overwatch."""
from edit24 import *
import re,shutil
from zipfile import ZipFile
package=here/(name+'-Review.zip')
def prepare():
    for f in ('Poster.jpg','Portraits.png','The-Sixth-Point.mp3'):
        shutil.copyfile(prev.out/f,out/f)
    credits=(prev.out/'Credits.txt').read_text('utf8').replace('CUT 23','CUT 24')
    credits+='\nAdditional combat sound design for Cut 24. The Szeras effect uses a processed CC0 casualty sample.\nClosing photograph from the Outriders gallery in the photo credits.\n'
    (out/'Credits.txt').write_text(credits,'utf8')
    track['lines']=[[r['in23'],r['out23'],r['text']] for r in events]
    for i,scene in enumerate(track['scenes'],1):
        scene['narration']=' / '.join(r['text'] for r in events if r['scene']==i)
    for stage in track['stages']:
        if stage['heading']=='Centre Ground':
            stage.update(stream=12520,description='Andrew moves a Tomb Crawler to the centre of the battlefield. Centre Ground scores five points. The route is estimated.')
    for cue in track['cues']+track['decisions']:
        if cue['stream']==8699:
            cue.update(sec=328.78)
            if 'end' in cue:cue['end']=331.79
    track['sources']=[r for r in track['sources'] if r['sec'] not in (465,467,589.84)]
    track['sources'].extend([dict(sec=335.57,end=337.22,stream=8860),dict(sec=337.22,end=339.18,stream=8880),dict(sec=339.18,end=342.05,stream=8940),dict(sec=465,end=469.98,stream=12520),dict(sec=469.98,end=472,stream=12560)])
    track['sources'].sort(key=lambda x:x['sec'])
    (out/'review-data.js').write_text('const edit = '+json.dumps(track,indent=2,ensure_ascii=False)+';\n','utf8')
    page=re.sub(r'([Cc]ut[ -]?)23',r'\g<1>24',(prev.out/'Review.html').read_text('utf8'))
    def moment(t,title):
        return f'<option value="{t}">{int(t)//60:02}:{int(t)%60:02} · {title}</option>'
    for before,t,title in [('142.73',139.07,'Ballistus explodes'),('241.7',219.1,'Guard in the ruins'),('431.0',421.59,'Szeras falls'),('465.0',464.72,'Centre Ground')]:
        target='<option value="'+before+'">'
        assert target in page
        page=page.replace(target,moment(t,title)+target)
    page=page.replace('value="339.0">05:39 · Thunderstrike and bikes','value="333.79">05:33 · Nekrosor wound tracker')
    page=page.replace('09:50 · At the table','09:50 · Outriders sign-off')
    page=page.replace("heading:t>=589.84?'From the table':r.heading","heading:r.heading")
    page=page.replace('09:43 · Closing words','09:43 · Where would you have deployed the Nightbringer?')
    assert 'cut24-v1' in page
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
    lines=['# Cut 24 · Blood Angels vs Necrons','','[Review the film](review/Review.html) · [Previous cut](../cut23/PLAN.md) · [Feedback and timing](README.md)','','Both local narrators use this 9:59 timeline. Unit radio and table exchanges retain their recorded voices.']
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
