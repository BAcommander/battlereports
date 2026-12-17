"""Keep Cut 04 intact and override only the material that changed."""
from pathlib import Path
import sys
previous=Path(__file__).resolve().parent.parent/'cut04'
sys.path.insert(0,str(previous))
sys.path.insert(1,str(previous.parent))
import story as original
from story import *
root=Path(__file__).resolve().parent
work=root.parent/'work'/'cut05'
out=root/'review'
for d in (work,out):d.mkdir(exist_ok=True,parents=True)
stem='Blood-Angels-vs-Necrons-Cut05'
rows=[dict(r) for r in original.rows]
comms={**original.comms,'@contact':('Dreadnought','Multiple enemies!','spm_dreadnoughtrdm_notify_spotted_enemies_3',1.566)}
def spoken(s):
    if s=='@contact':return '[DREADNOUGHT]  Multiple enemies!'
    return original.spoken(s)
def captions_at(row):
    for a,b,s in original.captions_at(row):
        yield a,b,spoken(s)
def take_path(folder,sec):
    return (root if sec==98 else previous)/folder/f'{sec:03}.wav'
entrance=next(r for r in rows if r['sec']==98)
entrance['lines']=json.loads((root/'voice/098.json').read_text())
entrance['narration']=' / '.join(spoken(k) for _,_,k in entrance['lines'])
slots={k:(r['sec']+a,r['sec']+b) for r in rows for a,b,k in r['lines'] if k.startswith('@')}
assert slots.keys()==set(comms)|set(live)
