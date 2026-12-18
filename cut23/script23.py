"""Reviewed words, with the agreed opening on top of the earlier editor export."""
from pathlib import Path
import sys, os, json
here=Path(__file__).resolve().parent
repo=here.parent
old=repo/'cut22/review'
out=here/'review'
work=repo/'work/cut23'
for directory in (work,out): directory.mkdir(parents=True,exist_ok=True)
os.environ['PATH']=str(repo/'work')+os.pathsep+os.environ['PATH']
sys.path.insert(0,str(repo/'cut22/narration'))
import plan as intake
def load(f):return json.loads(f.read_text(encoding='utf8'))
def dump(f,x):f.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
doc=load(here/'John-review.json')
src=intake.script()
words=intake.load_edits(src,doc)
# Any subsequent corrections authorised by John are recorded separately.
corrections=load(here/'corrections.json')
if not corrections.keys() <= {r['id'] for r in src['rows'] if r['kind']=='Narration'}:
    raise ValueError('An approved correction must identify a narrator cue.')
words.update(corrections)
rows=[dict(r,text=words[r['id']]) for r in src['rows']]
by={r['id']:r for r in rows}
narr=[r for r in rows if r['kind']=='Narration']
track=json.loads((old/'review-data.js').read_text(encoding='utf8')[13:].strip().rstrip(';'))
assert len(narr)==144 and len(rows)==193
assert not any(r['note'] for r in doc['rows'])
name='Blood-Angels-vs-Necrons-Cut23'
def stamp(t):
    sec,ms=divmod(round(1000*t),1000)
    return f'00:{sec//60:02}:{sec%60:02},{ms:03}'

def recording_plan():
    """Offline preview for this cut. Keep the old export intact and use the resolved words."""
    events=load(here/'timeline.json')
    if [(e['id'],e['text']) for e in events]!=[(r['id'],r['text']) for r in rows]:
        raise ValueError('The film and review differ. Reconcile them before planning.')
    source=dict(src,rows=[dict(r,start=e['in23'],end=e['out23']) for r,e in zip(rows,events)])
    result=intake.plan(source,dict(doc,rows=rows,draft=src['draft']))
    # For the old audition the planner returns start/end within the recording.
    # Keep the intended picture times unambiguous for every cue.
    times={e['id']:(e['in23'],e['out23']) for e in events}
    for cue in result['reused']+[c for batch in result['batches'] for c in batch['takes']]:
        cue['filmStart'],cue['filmEnd']=times[cue['id']]
    result['cut']=23
    return result

if __name__=='__main__':
    if '--plan' in sys.argv:
        print(json.dumps(recording_plan(),ensure_ascii=False,indent=2))
    else:
        dump(here/'protected-lines.json',{r['id']:{'text':r['text'],'source':'Cut 22' if r['text']==r['original'] else 'John review'} for r in rows if r['protected'] or r['text']!=r['original'] or r['kind']=='Radio'})
