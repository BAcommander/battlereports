"""Cut 24 inherits the approved 599-second picture clock. No network or speech API."""
from pathlib import Path
import sys,json,os
here=Path(__file__).resolve().parent
repo=here.parent
sys.path.insert(0,str(repo/'cut23'))
import script23 as prev
from script23 import load,dump,stamp
work=repo/'work/cut24'
out=here/'review'
for folder in (work,out):folder.mkdir(parents=True,exist_ok=True)
name='Blood-Angels-vs-Necrons-Cut24'
track=json.loads((prev.out/'review-data.js').read_text('utf8').strip()[13:-1])
updates={'N041':'John starts Turn 2 by calling Assault Doctrine','N141':'Where would you have deployed the Nightbringer?'}
events=load(prev.here/'timeline.json')
for r in events:
    r['text']=updates.get(r['id'],r['text'])
    if r['id']=='N141':r['out23']=586.36
    if r['id']=='N041':r['in23']=159.42
by={r['id']:r for r in events}
words={k:r['text'] for k,r in by.items()}
calls=[r for r in events if r['kind']=='Radio']
def prepare():
    protected=load(prev.here/'protected-lines.json')
    for k,v in updates.items():protected[k]=dict(text=v,source='John, Cut 23 feedback')
    dump(here/'protected-lines.json',protected)
    dump(here/'timeline.json',[dict(id=r['id'],scene=r['scene'],kind=r['kind'],title=r['title'],start=r['in23'],end=r['out23'],text=r['text']) for r in events])
def plan():
    source=dict(prev.src,rows=[dict(r,start=by[r['id']]['in23'],end=by[r['id']]['out23']) for r in prev.src['rows']])
    result=prev.intake.plan(source,dict(prev.doc,rows=events,draft=source['draft']))
    for c in result['reused']+[c for b in result['batches'] for c in b['takes']]:
        c.update(filmStart=by[c['id']]['in23'],filmEnd=by[c['id']]['out23'])
    result['cut']=24
    return result
def takes():
    import takes as k
    k.work=work
    k.narr=[r for r in events if r['kind']=='Narration']
    for voice in ('voice','alternate'):
        k.run(voice)
        for key in updates:print(voice,key,load(work/(voice+'.json'))[key])
if __name__=='__main__':
    if '--plan' in sys.argv:print(json.dumps(plan(),ensure_ascii=False,indent=2))
    else:
        prepare()
        if '--takes' in sys.argv:takes()
