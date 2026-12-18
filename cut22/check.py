"""Check the delivered encodes, picture clock, dialogue coverage and portable package."""
from session import *
from zipfile import ZipFile
import re
sys.path.insert(0,str(repo/'skills/ba-battle-report/scripts'))
from check_media import check
from player import package
def validate(local=True):
    old=repo/'cut21'
    assert (old/'protected-lines.json').read_bytes()==(root22/'protected-lines.json').read_bytes()
    assert (old/'review/review-data.js').read_bytes()==(out22/'review-data.js').read_bytes()
    assert (old/'review/Blood-Angels-vs-Necrons-Cut21.srt').read_bytes()==(out22/(name22+'.srt')).read_bytes()
    assert len(track['chapters'])==23 and len(lines)==193 and len(track['scenes'])==54
    assert all(b<=c for (_,b,_),(c,_,_) in zip(lines,lines[1:]))
    assert track['chapters'][11][0]==342.75
    page=(out22/'Review.html').read_text('utf8')
    assert 'necrons-cut22-v1' in page and 'The-Sixth-Point.mp3' in page
    assert len(re.findall(r'<option value="[\d.]+">\d\d:\d\d · ',page))==52
    for x in (page,(out22/'Credits.txt').read_text('utf8')):
        assert 'MacLeod' not in x
    if local:
        assert (root22/'protected-lines.json').exists()
        chan={k:load_track(k) for k in ('Table','Radio','Narrator','Alternate','Effects')}
        for a,b,s in lines:
            channels=['Table'] if s.startswith(audition2.table) else ['Radio'] if s.startswith('[') else ['Narrator','Alternate']
            for k in channels:
                assert level(portion(chan[k],a,b))>.001,(a,b,s,k)
        for k in ('Effects','Radio','Narrator','Alternate'):
            for a,b in [(189.526,194.326),(202.14,207.54),(305.83,313.48),(342.92,349.84),(544.21,566.468)]:
                assert level(portion(chan[k],a+.14,b-.14))<.002,(k,a)
        y=pcm(w22/'master.wav')
        assert level(portion(y,313,313.47))<.004
        assert level(portion(y,313.59,313.87))>.093
        print('Mono fold-down',round(20*np.log10(level(y.mean(axis=1))/level(y)),2),'dB')
        master=out22/(name22+'.mp4')
        check(master,14376,3,chapters=track['chapters'])
        h=subprocess.run(['ffmpeg','-hide_banner','-i',str(master)],capture_output=True).stderr.decode('utf8','replace')
        assert '1920x1080' in h and 'Subtitle: mov_text' in h
    check(out22/'Review-720p.mp4',14376,1,chapters=track['chapters'])
    check(out22/'Male-narration.m4a',14376,1,True)
    check(out22/'Highlights.mp4',1440,1)
    check(out22/'The-Sixth-Point.mp3',14400,1,True)
    if package.is_file():
        with ZipFile(package) as archive:
            assert archive.testzip() is None
            assert len(archive.namelist())==13
    print('All checks passed.')
if __name__=='__main__':validate('--review-only' not in sys.argv)
