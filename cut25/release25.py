"""Reuse the exact encoded picture and subtitle streams from Cut 24."""
from pathlib import Path
import sys,shutil,json,re
here=Path(__file__).resolve().parent
repo=here.parent
sys.path.insert(0,str(repo/'cut24'))
import player24 as player
base=player.out
work=repo/'work/cut25'
out=here/'review'
name='Blood-Angels-vs-Necrons-Cut25'
package=here/(name+'-Review.zip')
for folder in (out,work):folder.mkdir(exist_ok=True,parents=True)
def page():
    for f in ['Portraits.png','The-Sixth-Point.mp3','Poster.jpg','review-data.js']:
        shutil.copyfile(base/f,out/f)
    shutil.copyfile(base/(player.name+'.srt'),out/(name+'.srt'))
    (out/'Credits.txt').write_text((base/'Credits.txt').read_text('utf8').replace('CUT 24','CUT 25',1)+'Cut 25 synchronises both Immortal volleys in The last hold.\n','utf8')
    html=re.sub(r'([Cc]ut[ -]?)24',r'\g<1>25',(base/'Review.html').read_text('utf8'))
    html=html.replace('60-second highlights','12-second shooting check')
    key='<option value="464.72">'
    assert key in html
    html=html.replace(key,'<option value="455.0">07:35 · The last hold · both volleys</option>'+key)
    (out/'Review.html').write_text(html,'utf8')
    player.name,player.out,player.work,player.package=name,out,work,package
    player.pack(html)
def film():
    import release24 as r
    r.work=r.rel.w22=work
    r.out=out
    if '--encoded' not in sys.argv:r.encode()
    title='Blood Angels vs Necrons | BA Commander | Cut 25'
    ff=r.ff
    ff('-i',base/(player.name+'.mp4'),'-i',work/'master.m4a','-i',work/'female.m4a','-i',work/'backing.m4a',
       '-map','0:v:0','-map','1:a:0','-map','2:a:0','-map','3:a:0','-map','0:s:0','-map_chapters','0','-c','copy',
       '-metadata','title='+title,'-metadata:s:a:0','language=eng','-metadata:s:a:0','handler_name=English - Grimdark local preview','-disposition:a:0','default',
       '-metadata:s:a:1','language=eng','-metadata:s:a:1','handler_name=English - female narrator (local)','-disposition:a:1','0',
       '-metadata:s:a:2','language=eng','-metadata:s:a:2','handler_name=Score, effects, unit radio and table voices','-disposition:a:2','0',
       '-disposition:s:0','0',*r.flags,out/(name+'.mp4'))
    ff('-i',base/'Review-720p.mp4','-i',work/'master.m4a','-map','0:v:0','-map','1:a:0',
       '-map_chapters','0','-metadata','title='+title,'-c','copy',*r.flags,out/'Review-720p.mp4')
    # The sample begins and ends in the gaps before and after the two narration lines.
    ff('-ss','455','-i',out/(name+'.mp4'),'-t','12','-map','0:v:0','-map','0:a:0','-map_chapters','-1',
       '-map_metadata','-1','-metadata','title=The last hold | Cut 25','-c:v','libx264','-preset','veryfast','-crf','16',
       '-pix_fmt','yuv420p','-c:a','aac','-b:a','256k',*r.flags,out/'Highlights.mp4')
if __name__=='__main__':
    if '--pack-only' not in sys.argv:film()
    page()
