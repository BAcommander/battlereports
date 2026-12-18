"""Check native-frame sound cues and the copied picture in both delivery files."""
from release25 import *
from narration import recording_plan
import subprocess,csv
plan = recording_plan()
print('Offline Sawyer plan verified against Cut 25, including protected lines and captions')
def digest(f,stream):
    return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:'+stream,
        '-c','copy','-f','hash','-hash','sha256','-'],text=True).strip()
f=json.loads((here/'frames.json').read_text('utf8'))
with (here/'effects.csv').open() as h:rows=list(csv.DictReader(h))
for key,col in [('gauss','launch'),('Contact','contact')]:
    got=[round(float(r['film_s'])*24) for r in rows if r['layer']==key]
    assert got==[q[col] for q in f['shots']] and len(got)==7
assert [q['volley'] for q in f['shots']]==[1,1,1,1,2,2,2]
assert all(q['launch'] < q['contact'] for q in f['shots'])
assert [round(float(r['film_s'])*24) for r in rows if r['layer']=='Squad collapse']==f['burst']
print('Seven launches and seven contacts on their animation frames')
assert (out/'review-data.js').read_bytes()==(base/'review-data.js').read_bytes()
# The 720p Cut 24 picture was copied without re-encoding. Check its original
# video stream hash even in a checkout without the archived Cut 24 movie.
archived_picture = 'SHA256=2a1b65e9508db99d583043b95a3679509cfe22bffded0a6e80a2d4451cda979e'
for old,new in [('Review-720p.mp4','Review-720p.mp4'),(player.name+'.mp4',name+'.mp4')]:
    if '--review-only' in sys.argv and old!=new:continue
    picture = digest(out/new,'v:0')
    if old == 'Review-720p.mp4':
        assert picture == archived_picture
    if old != 'Review-720p.mp4' or (base/old).exists():
        assert digest(base/old,'v:0') == picture
    print(new,'unchanged picture')
if '--review-only' not in sys.argv:
    embedded=subprocess.check_output(['ffmpeg','-v','error','-i',str(out/(name+'.mp4')),
        '-map','0:s:0','-f','srt','-'],encoding='utf8')
    assert embedded.strip()==(out/(name+'.srt')).read_text(encoding='utf8').strip()
    print('Embedded captions match the reviewed script')
    assert digest(out/(name+'.mp4'),'a:0')==digest(out/'Review-720p.mp4','a:0')
    print('Grimdark audio matches across HD and review')
sys.path.insert(0,str(repo/'skills/ba-battle-report/scripts'))
from check_media import check
if '--streams-only' not in sys.argv:
    chapters=player.track['chapters']
    if '--review-only' not in sys.argv:check(out/(name+'.mp4'),14376,3,chapters=chapters)
    check(out/'Review-720p.mp4',14376,1,chapters=chapters)
    check(out/'Female-narration.m4a',14376,1,True)
    check(out/'Highlights.mp4',288,1)
