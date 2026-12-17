"""Offline review, frame-accurate links and the timed script for each pass."""
from edit import *
from export import labels
import re,shutil,copy
from zipfile import ZipFile
def build(v,pack):
    w,out,stem=paths(v)
    rows=copy.deepcopy(data)
    rows['lines']=labels(v)
    rows['chapters']=chapters
    for key in ['decisions','stages','cues','rolls','roster']:
        for row in rows[key]:
            row['sec']=shift(row['sec'])
            if 'end' in row:row['end']=shift(row['end'],True)
    scenes=[]
    for name,t,d,s,i in parts:
        if i<0:
            _,heading,stream,words=inserts[s]
            row=dict(heading=heading,stream=stream,round={0:2,406:4,455:5,486:2}[s])
        else:
            row=data['scenes'][i].copy()
            if s==455:row.update(heading='Three objectives',stream=12760)
        row.update(sec=t,end=t+d,narration=' / '.join(line for a,b,line in rows['lines'] if t<=a<t+d))
        scenes.append(row)
    rows['scenes']=scenes
    rows['sources']=[dict(sec=shift(a),end=shift(b,True),stream=q) for a,b,q in [
        (153.45,159,4200),(214.15,221,6660),(300,307,8100),(328.05,331,8958),
        (394,399.25,10600),(399.25,403.4,11260),(403.4,406,11440),(428,435,12560),
        (461,471,12800),(526,539,385)]]
    page=(old/'Review.html').read_text(encoding='utf8')
    page=re.sub(r'([Cc]ut[ -]?)11',lambda m:m[1]+str(v),page)
    page=page.replace('12935',str(duration*24-1)).replace('From 07:22','From '+clock(shift(442)))
    page=page.replace('The map shows projected control.',"The map shows projected control. The alternative screen at "+clock(shift(486,True))+" is hypothetical.")
    link='<a href="Highlights.mp4" target="_blank" rel="noreferrer">Compare 08 and 11</a>'
    assert link in page
    page=page.replace(link,link.replace('08 and 11','11 and 14') if v==14 else '')
    original=page.split('id="moments"')[1].split('</select>')[0]
    moments=[(shift(float(s)),label) for s,label in re.findall(r'<option value="([0-9.]+)">[0-9:]+ · ([^<]+)</option>',original)]
    moments+= [(shift(s,True),title) for s,title in [(0,'The landing gap'),(406,'Twenty-one points'),(455,'A possible tie'),(486,'Hypothetical screen')]]
    moments.sort()
    assert len(moments)==23
    options=''.join(f'<option value="{a}">{clock(a)} · {label}</option>' for a,label in moments)
    page=page[:page.index('<option value="75.45"')]+options+page[page.index('</select><button id="voice"'):]
    page=page[:page.index(' if(t>=153.45')]+""" const roll=edit.rolls.findLast(x=>x.sec<=t)
 if(roll&&t<roll.sec+roll.length)return {...r,heading:roll.heading,stream:roll.stream}
 const source=edit.sources.find(x=>x.sec<=t&&t<x.end)
 if(source)return {...r,heading:t>=559?'From the table':r.heading,stream:source.stream}
 const decision=edit.decisions.find(x=>x.sec<=t&&t<x.end)
 if(decision)return {...r,stream:decision.stream}
"""+page[page.index(' return r\n}'):]
    page=page.replace('</style>',"""select{max-width:100%;min-width:0}header .bar{max-width:100%}
@media(max-width:620px){.bar{gap:7px}main{margin-top:12px}select,button{font-size:15px}
 header h1{font-size:21px}#moments{width:100%}#line{font-size:18px}header .bar{width:100%}}
</style>""")
    (out/'Review.html').write_text(page,encoding='utf8')
    (out/'review-data.js').write_text('const edit = '+json.dumps(rows,ensure_ascii=False,indent=2)+';\n',encoding='utf8')
    for f in ['Portraits.png','Poster.jpg']:shutil.copyfile(old/f,out/f)
    plan=[f'# Cut {v} · Blood Angels vs Necrons','',
          '[Review player](review/Review.html) · [Scoring evidence](../cut09/evidence.md) · [Previous script](../cut11/PLAN.md)','',
          'All film times use this cut. Each linked heading opens the recording. The preview uses estimated positions. The final moves are agreed projections and the alternative ATV placement is an illustration. The players speak in the live inserts. Unit radio calls are dramatised.','',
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
            for name in ['review-data.js','Poster.jpg',stem+'.srt','Review-720p.mp4','Male-narration.m4a','Portraits.png']+(['Highlights.mp4'] if v==14 else []):
                archive.write(out/name,name)
        with ZipFile(target) as z:
            assert z.testzip() is None
            links=set(re.findall(r'(?:href|src|poster)="([^"]+)"',page))
            links.update(re.findall(r"url\('([^']+)'\)",page))
            assert links==set(z.namelist())-{'Review.html'},links.symmetric_difference(set(z.namelist()))
            print(target,'verified',len(z.namelist()),'files')
    print(out,v,len(scenes),'scenes',len(rows['lines']),'captions')
if __name__=='__main__':build(int(sys.argv[1]),'--pack' in sys.argv)
