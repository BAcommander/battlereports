"""Carry source evidence through both profile inserts and create an independent notes store."""
import plan21 as Q
from plan21 import paths,repo,labels,base as old,shift
from reel import clock
import sys,json,copy,re,shutil
from zipfile import ZipFile
def build(v,pack):
    w,out,stem=paths(v)
    rows=copy.deepcopy(Q.track)
    rows['lines']=labels()
    for category in ('rolls','sources','stages','roster','decisions','cues'):
        for row in rows[category]:
            if row['sec']==313.945:row['sec']=315.78
            row['sec']=shift(row['sec'])
            if 'end' in row:row['end']=shift(row['end'],True)
    rows['stages'][0]['description']='Estimated Layout C boundaries. The Invader ATV screens the Blood Angels’ home objective.'
    rows['cues']+=[dict(sec=a,heading='Vox · '+s[1:].split(']')[0].title(),stream=stream,description=s.split(']')[1].strip()) for (a,_,s,_),stream in zip(Q.radio,[325,540])]
    rows['cues'].sort(key=lambda r:r['sec'])
    scenes=rows['scenes']=[{k:r[k] for k in ('sec','end','heading','stream','round')} for r in Q.parts]
    for row in scenes:
        row['narration']=' / '.join(s for a,b,s in rows['lines'] if row['sec']<=a<row['end'])
    for a,b,s in [(30.1,32.8,325),(174,177.6,4960),(177.6,180.31,5020),(180.31,185.5,5520)]:
        rows['sources'].append(dict(sec=a,end=b,stream=s))
    rows['sources'].sort(key=lambda s:s['sec'])
    assert all(a['end']<=b['sec'] for a,b in zip(rows['sources'],rows['sources'][1:]))
    page=(old/'Review.html').read_text(encoding='utf8')
    page=re.sub(r'([Cc]ut[ -]?)20',lambda m:m[1]+str(v),page)
    page=page.replace('Compare 17 and 20','Compare 20 and 21').replace('14135','14375').replace('579.84','589.84')
    page=page.replace('From 07:49','From 07:59').replace('at 08:46','at 08:56').replace('at 08:54','at 09:04')
    page=page.replace('</footer>','<p>Unit profiles from 39k.pro. Edited music by Kevin MacLeod (incompetech.com), CC BY 4.0. Five Armies, The Descent, Clash Defiant and Volatile Reaction. See <a href="Credits.txt">credits and sources</a>.</p></footer>')
    oldmenu=page.split('id="moments"')[1].split('</select>')[0]
    moments=[(shift(float(a)),label) for a,label in re.findall(r'<option value="([0-9.]+)">[0-9:]+ · ([^<]+)</option>',oldmenu)]
    assert len(moments)==37
    moments.extend([(26.97,'Outrider introduction'),(36.72,'Immortals awake'),(46,'Deployment zones'),(71.3,'Outrider engines'),(107,'8.1 inches'),(112,'Assault Terminator profile'),(158.64,'Assault Doctrine'),(168.5,'Nightbringer profile'),(174,'Seven wounds, then one'),(284.4,'Thirsty for blood'),(314.16,'The points gap'),(330.22,'Vanguard casualty'),(367,'Thirteen dead'),(401.4,'Last of the Guard'),(508,'Andrew’s home objective')])
    moments.sort()

    options=''.join(f'<option value="{a}">{clock(a)} · {label}</option>' for a,label in moments)
    page=page[:page.index('<option value="0.0">00:00')]+options+page[page.index('</select><button id="voice"'):]
    (out/'Review.html').write_text(page,encoding='utf8')
    (out/'review-data.js').write_text('const edit = '+json.dumps(rows,ensure_ascii=False,indent=2)+';\n',encoding='utf8')
    for f in ['Portraits.png','Poster.jpg']:shutil.copyfile(old/f,out/f)
    plan=[f'# Cut {v} · Blood Angels vs Necrons','',
          '[Review player](review/Review.html) · [Scoring evidence](../cut09/evidence.md) · [Previous script](../cut20/PLAN.md)','',
          'All film times use this cut. Each linked heading opens the recording. The preview uses estimated positions. The final moves are agreed projections and the two alternative positions are illustrations. The players speak in the live inserts. Unit radio calls are dramatised.','',
          '## Review jumps','']
    for a,label in moments:plan.append(f'- {clock(a)} · {label}')
    for s in scenes:
        plan.extend(['',f"## {clock(s['sec'])} · [{s['heading']}](https://www.youtube.com/watch?v=OsyarzuMzEA&t={s['stream']}s)",''])
        for a,b,words in rows['lines']:
            if s['sec']<=a<s['end']:plan.append(f"- {clock(a)}.{round(1000*(a-int(a))):03} · {words}")
    (out.parent/'PLAN.md').write_text('\n'.join(plan)+'\n',encoding='utf8')
    if pack:
        target=out.parent/(stem+'-Review.zip')
        page=page.replace('<source src="'+stem+'.mp4" type="video/mp4">','')
        page=page.replace("v.querySelectorAll('source')[1]", "v.querySelector('source')")
        page=page.replace('../../cut04/photos.json','photos.json').replace('../../references/','')
        with ZipFile(target,'w') as archive:
            archive.writestr('Review.html',page)
            archive.write(repo/'cut04/photos.json','photos.json')
            for name in ['blood.txt','necrons.txt']:archive.write(repo/'references'/name,name)
            for name in ['review-data.js','Poster.jpg',stem+'.srt','Review-720p.mp4','Male-narration.m4a','Portraits.png','Credits.txt']+(['Highlights.mp4'] if v==21 else []):
                archive.write(out/name,name)
        with ZipFile(target) as z:
            assert z.testzip() is None
            links=set(re.findall(r'(?:href|src|poster)="([^"]+)"',page))
            links.update(re.findall(r"url\('([^']+)'\)",page))
            assert links==set(z.namelist())-{'Review.html'},links.symmetric_difference(set(z.namelist()))
            print(target,'verified',len(z.namelist()),'files')
    print(out,v,len(scenes),'scenes',len(rows['lines']),'captions')
if __name__=='__main__':build(int(sys.argv[1]),'--pack' in sys.argv)
