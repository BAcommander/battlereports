"""Verify picture, music prints, speech and source section alignment."""
from audition import *
sys.path.insert(0,str(repo/'skills/ba-battle-report/scripts'))
from check_media import check
def picture_hash(file):
    return subprocess.check_output(['ffmpeg','-v','error','-i',str(file),'-map','0:v:0','-c','copy','-f','hash','-hash','sha256','-'])
def verify():
    movie=dest/'Cut21-Score-Audition.mp4'
    assert picture_hash(movie)==picture_hash(film/'Review-720p.mp4')
    check(movie,599*24,1,chapters=track['chapters'])
    for name,duration in [('The-Sixth-Point-II.mp3',600),('Overture.mp3',90),('The-Sixth-Point-II.flac',600),('Cut21-Music-Only.wav',599)]:
        print(name,flush=True)
        check(dest/name,duration*24,1,True)
    y=pcm(tmp/'album.wav')
    total=np.mean(y*y)
    mono=y.mean(axis=1)
    print('Mono fold-down',round(10*np.log10(np.mean(mono*mono)/total),2),'dB',flush=True)
    assert np.mean(mono**2)>.6*total and np.isfinite(y).all()
    assert len(y)==count(600) and np.max(abs(portion(y,313.26,313.49)))<.005
    assert np.max(abs(portion(y,313.59,313.89)))>.38
    assert np.max(abs(y[-100:]))<.0005
    dry=wavfile.read(tmp/'dry-dialogue.wav',mmap=True)[1]
    for a,b,line in track['lines']:
        if not line.startswith('['):assert level(portion(dry,a,b))>.035,line
    with ZipFile(dest/'Sections.zip') as archive:
        assert not archive.testzip()
        for k in sections:
            with archive.open(k+'.flac') as part:
                blob=part.read(42)
                assert blob[:4]==b'fLaC'
                stream=int.from_bytes(blob[18:26],'big')
                assert stream>>44==sr and (stream>>41)&7==1 and (stream>>36)&31==23
                assert (stream&((1<<36)-1))==count(600)
    print('Verified matching film stream, dialogue coverage, clean drop and impact, tail and seven synchronized stereo parts.')
if __name__=='__main__':verify()
