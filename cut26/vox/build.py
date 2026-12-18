"""Build the offline cue sheet using the existing Cut 26 timeline. No speech service."""
import json, re, csv, subprocess, shutil
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent
root=p.parents[1]
def read(x): return json.loads(Path(x).read_text(encoding='utf-8-sig'))
cast={x['id']:x for x in read(p/'cast.json')}
words=read(p/'words.json')
take=read(root/'cut26/full-timeline.json')
radio=[c for c in take if c['kind']=='Radio']
with (p/'Cut26-VOX-audit.csv').open(encoding='utf-8-sig',newline='') as f:
    audit=list(csv.DictReader(f))
sr=8000
ffmpeg=shutil.which('ffmpeg') or root/'work/ffmpeg.exe'
samples=np.frombuffer(subprocess.run([str(ffmpeg),'-v','error','-i',str(root/'cut26/review/Sawyer-Full.mp3'),'-ar',str(sr),'-ac','1','-f','f32le','pipe:1'],stdout=subprocess.PIPE,check=True).stdout,'<f4')
assert len(radio)==len(audit)==len(words)==22 and abs(len(samples)/sr-599)<.1
arr=[]
for c,source,extra in zip(radio,audit,words):
    uid=c['id']
    orig,quote=re.fullmatch(r'\[([^\]]+)\]\s*(.+)',c['text']).groups()
    assert orig==source['Unit'] and quote==source['Caption'] and uid==source['Cue']
    role=orig.title()
    if uid in cast:
        d=cast[uid]
        role=d['unit']
        extra=[d['a'].replace("'",'’'),d['b'],d['scene'],d['direction']]
    a,b,context,note=extra
    if uid=='R015': context='The Chaplain is about to strike the Nightbringer. He answers the fallen Dreadnought from R006.'
    if uid=='R022': note='A shared victory cry. The local take can stay if you prefer it.'
    start,end=c['start'],c['end']
    before,after=round(start-2.35,3),round(end+2.35,3)
    segment=samples[round(before*sr):round(after*sr)]
    bars=np.array([np.sqrt(np.mean(x**2)) for x in np.array_split(segment,82)])
    wave=np.clip(np.round(100*(bars/(np.percentile(bars,98)+1e-6))**.77),6,100).astype(int).tolist()
    row=dict(id=uid,scene=c['title'],start=start,end=end,before=before,after=after,
        time=f'{int(start)//60:02}:{int(start)%60:02}.{int(start*1000+0.5)%1000:03}',duration=round(end-start,3),
        fromRole=orig.title(),role=role,current=quote,source='Local' if source['Source']=='Kokoro' else 'Dawn of War IV',
        a=a,b=b,context=context,direction=note,audition=uid in cast,wave=wave)
    arr.append(row)
assert len(set(r['role'] for r in arr if r['audition']))==6
assert len(set(r['a'] for r in arr))==22 and len(set(r['b'] for r in arr))==22
assert sum(r['source']=='Local' for r in arr)==3
for r in arr: print(r['id'],r['role'],r['a'],r['b'])
print('Tagged estimate', (sum(len(r['a'])+len(cast[r['id']]['tag']) for r in arr if r['audition']))*3058/6953)
def spreadsheet(rows):
    with (p/'VOX-phrases.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['Cue','Film time','Seconds','Six-voice test','Current speaker','Current wording','Audio source','Proposed speaker','Cinematic','Battlefield radio','Your wording','Your notes','Scene','Direction'])
        for r in rows:
            w.writerow([r['id'],r['time'],r['duration'],'Yes' if r['audition'] else '',r['fromRole'],r['current'],r['source'],r['role'],r['a'],r['b'],'','',r['context'],r['direction']])
spreadsheet(arr)
# Keep the page standalone. Only replace the generated cue data, never a saved review.
page=p/'Review.html'
html=page.read_text(encoding='utf8')
payload=json.dumps(arr,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
updated,n=re.subn(r'^const cues=\[.*\];$', lambda _: 'const cues='+payload+';',html,flags=re.M)
if n!=1:
    raise ValueError('Expected exactly one embedded VOX cue list')
if updated!=html:
    page.write_text(updated,encoding='utf8')
