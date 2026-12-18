"""Deliver a standalone score, timed bed, two listening samples and re-mixable parts."""
from ensemble import *
from master import write,limit,env
from zipfile import ZipFile,ZIP_STORED
rep=src.parent
title='The Sixth Point'
def mp3(file,slug,subtitle):
    target=out/(slug+'.mp3')
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(file),'-c:a','libmp3lame','-b:a','256k','-metadata','title='+subtitle,'-metadata','album='+title+' | BA Commander','-metadata','genre=Soundtrack',str(target)],check=True)
def cut(y,a,b):return y[count(a):count(b)]
def sample(file,slug,name,clips):
    z=np.concatenate([gate(cut(file,a,b).copy(),.24,.61) for a,b in clips])
    assert len(z)==sr*60
    write(work/(slug+'.wav'),z)
    mp3(work/(slug+'.wav'),slug,name)
def deliver():
    r,x=wavfile.read(work/'full.wav')
    assert r==sr==48000 and x.shape==(600*sr,2)
    mp3(work/'full.wav','The-Sixth-Point',title)
    y=x.astype('f')/32768
    sample(y,'First-listen','First listen',[(0,20),(33,46),(155.5,168.5),(585,599)])
    track=json.loads((rep/'cut21/review/review-data.js').read_text('utf8')[13:].strip().rstrip(';'))
    # Use text timing only. No previous backing, game audio or recordings are loaded.
    amp=np.full(60000,-4.3,'f')
    for a,b,line in track['lines']:
        slot=amp[max(0,round(a*100)-7):round(b*100)+10]
        np.minimum(slot,-10.5 if line.startswith('[') else -8.9,out=slot)
    levels=uniform_filter1d(amp,30)
    env(y,list(zip(np.arange(60000)/100,levels)))
    bed=out/'Cut21-Music-Only.wav'
    write(bed,y[:count(599)])
    # Short audition with dry Kokoro takes only, leaving space to hear both factions.
    for s,k in [(0,'breach'),(36.7,'revive'),(168.5,'shard'),(174,'shoot'),(284.32,'thirst'),(505,'three'),(511,'cap')]:
        r,x=wavfile.read(rep/f'cut21/voice/{k}.wav')
        z=resample_poly(x.astype('f')/32768,sr,r)
        voice=np.tanh(z*1.78)*.66
        cut(y,s,s+len(z)/sr)[:]+=voice[:,None]
    limit(y,.73)
    sample(y,'With-narration','Score with Cut 21 narration',[(0,11),(33,45),(168.5,180.3),(284,291),(505,523.2)])
    # Dry 24-bit stems at -6 dB. Common hall and final bus processing are in master.py.
    with ZipFile(out/'Score-stems.zip','w',ZIP_STORED) as archive:
        for k in ('Drums','Choir','Orchestra','Machine'):
            f=work/(k+'.flac')
            subprocess.run(['ffmpeg','-v','error','-y','-i',str(work/(k+'.wav')),'-af','volume=-6dB','-sample_fmt','s32','-c:a','flac',str(f)],check=True)
            archive.write(f,f.name)
        archive.writestr('Stems.txt','All four original parts start at zero. 48 kHz, 24-bit FLAC, reduced by 6 dB. The shared room, dynamics and final fade are applied separately in master.py. Use Cut21-Music-Only.wav for the 599-second mix under dialogue.')
    for file in sorted(out.glob('*.mp3')):
        print(file.name,file.stat().st_size)
if __name__=='__main__':deliver()
