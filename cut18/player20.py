"""Match every Cut 18–20 note and playback link to its final frame and source excerpt."""
import sequence20 as Q
from sequence20 import paths,repo,labels,base as old
from reel import clock
import sys,json,copy,re,shutil
from zipfile import ZipFile
def build(v,pack):
    w,out,stem=paths(v)
    rows=copy.deepcopy(Q.track)
    rows['lines']=labels()
    scenes=rows['scenes']
    for row in scenes:
        row['narration']=' / '.join(s for a,b,s in rows['lines'] if row['sec']<=a<row['end'])
    for r in rows['sources']:
        if r['sec']==Q.table_start:r['end']=Q.heard(8.17)
    if v>=19:rows['sources'].append(dict(sec=558,end=561.48,stream=7220))
    rows['sources'].sort(key=lambda s:s['sec'])
    assert all(a['end']<=b['sec'] for a,b in zip(rows['sources'],rows['sources'][1:]))
    page=(old/'Review.html').read_text(encoding='utf8')
    page=re.sub(r'([Cc]ut[ -]?)17',lambda m:m[1]+str(v),page)
    link='<a href="Highlights.mp4" target="_blank" rel="noreferrer">Compare 14 and 17</a>'
    assert link in page
    page=page.replace(link,link.replace('14 and 17','17 and 20') if v==20 else '')
    page=page.replace('From 07:49 the players discuss the finish.','From 07:49 the replay follows the finish the players agreed at the table.')
    oldmenu=page.split('id="moments"')[1].split('</select>')[0]
    moments=[(float(a),label) for a,label in re.findall(r'<option value="([0-9.]+)">[0-9:]+ · ([^<]+)</option>',oldmenu)]
    assert len(moments)==31
    moments.extend([(198,'Three Veterans fall'),(478,'Beacon and Outflank'),(503.125,'The six-point cap'),(508.125,'Victory margin'),(551,'Overlapping table calls'),(558,'The two bike squads')])
    moments.sort()
    options=''.join(f'<option value="{a}">{clock(a)} · {label}</option>' for a,label in moments)
    page=page[:page.index('<option value="0.0">00:00')]+options+page[page.index('</select><button id="voice"'):]
    (out/'Review.html').write_text(page,encoding='utf8')
    (out/'review-data.js').write_text('const edit = '+json.dumps(rows,ensure_ascii=False,indent=2)+';\n',encoding='utf8')
    for f in ['Portraits.png','Poster.jpg']:shutil.copyfile(old/f,out/f)
    plan=[f'# Cut {v} · Blood Angels vs Necrons','',
          '[Review player](review/Review.html) · [Scoring evidence](../cut09/evidence.md) · [Previous script](../cut17/PLAN.md)','',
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
            for name in ['review-data.js','Poster.jpg',stem+'.srt','Review-720p.mp4','Male-narration.m4a','Portraits.png']+(['Highlights.mp4'] if v==20 else []):
                archive.write(out/name,name)
        with ZipFile(target) as z:
            assert z.testzip() is None
            links=set(re.findall(r'(?:href|src|poster)="([^"]+)"',page))
            links.update(re.findall(r"url\('([^']+)'\)",page))
            assert links==set(z.namelist())-{'Review.html'},links.symmetric_difference(set(z.namelist()))
            print(target,'verified',len(z.namelist()),'files')
    print(out,v,len(scenes),'scenes',len(rows['lines']),'captions')
if __name__=='__main__':build(int(sys.argv[1]),'--pack' in sys.argv)
