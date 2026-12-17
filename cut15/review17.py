"""Build the sidecar, linked script and portable player on each film's clock."""
from reel import *
import copy,re,shutil
from zipfile import ZipFile
def build(v,pack):
    w,out,stem=paths(v)
    rows=copy.deepcopy(data)
    rows['lines']=labels(v)
    rows['chapters']=chapters
    for key in ('cues','stages','rolls','roster'):
        rows[key]=[dict(r,sec=move(r['sec'])) for r in data[key] if r['sec']>=66]
    for key in ('decisions','sources'):
        rows[key]=[]
        for r in data[key]:
            for p in parts:
                if 'start' not in p:continue
                a=max(p['start'],r['sec'])
                b=min(p['start']+p['length'],r['end'])
                if a<b:rows[key].append(dict(r,sec=move(a),end=move(b,True)))
    scenes=[]
    for p in parts:
        t=p['sec'];k=p['key']
        row={attr:p[attr] for attr in ['sec','end','heading','stream','round']}
        row['narration']=' / '.join(line for a,b,line in rows['lines'] if t<=a<p['end'])
        scenes.append(row)
        if original(k,v):
            for offset,stream,d in clips[k]:
                rows['sources'].append(dict(sec=t+offset,end=t+offset+d,stream=int(stream)))
    rows['sources'].append(dict(sec=579.84,end=589,stream=385))
    rows['sources'].sort(key=lambda r:r['sec'])
    rows['scenes']=scenes
    page=(old/'Review.html').read_text(encoding='utf8')
    page=re.sub(r'([Cc]ut[ -]?)14',lambda m:m[1]+str(v),page)
    page=page.replace('13727','14135').replace('t>=559','t>=579.84')
    page=page.replace('From 07:40','From 07:49').replace('The alternative screen at 08:31 is hypothetical.', 'The screen at 08:46 and the alternative landing at 08:54 are hypothetical.')
    link='<a href="Highlights.mp4" target="_blank" rel="noreferrer">Compare 11 and 14</a>'
    assert link in page
    page=page.replace(link,link.replace('11 and 14','14 and 17') if v==17 else '')
    oldmenu=page.split('id="moments"')[1].split('</select>')[0]
    moments=[(move(float(s)),label) for s,label in re.findall(r'<option value="([0-9.]+)">[0-9:]+ · ([^<]+)</option>',oldmenu) if float(s)<549]
    moments.extend([(59,'First move'),(84,'The open corner'),(192,'The interrupt'),(247,'The central firing line'),(332.75,'First Purge'),(378,'Damage to the Captain'),(469,'Two edges'),(534,'The other landing'),(573,'Closing words'),(580,'At the table')])
    moments.sort()
    options=''.join(f'<option value="{a}">{clock(a)} · {label}</option>' for a,label in moments)
    page=page[:page.index('<option value="0">00:00')]+options+page[page.index('</select><button id="voice"'):]

    (out/'Review.html').write_text(page,encoding='utf8')
    (out/'review-data.js').write_text('const edit = '+json.dumps(rows,ensure_ascii=False,indent=2)+';\n',encoding='utf8')
    for f in ['Portraits.png','Poster.jpg']:shutil.copyfile(old/f,out/f)
    plan=[f'# Cut {v} · Blood Angels vs Necrons','',
          '[Review player](review/Review.html) · [Scoring evidence](../cut09/evidence.md) · [Previous script](../cut14/PLAN.md)','',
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
            for name in ['review-data.js','Poster.jpg',stem+'.srt','Review-720p.mp4','Male-narration.m4a','Portraits.png']+(['Highlights.mp4'] if v==17 else []):
                archive.write(out/name,name)
        with ZipFile(target) as z:
            assert z.testzip() is None
            links=set(re.findall(r'(?:href|src|poster)="([^"]+)"',page))
            links.update(re.findall(r"url\('([^']+)'\)",page))
            assert links==set(z.namelist())-{'Review.html'},links.symmetric_difference(set(z.namelist()))
            print(target,'verified',len(z.namelist()),'files')
    print(out,v,len(scenes),'scenes',len(rows['lines']),'captions')
if __name__=='__main__':build(int(sys.argv[1]),'--pack' in sys.argv)
