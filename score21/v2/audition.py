"""Dialogue audition. Read timecodes from the approved review, never its mixed sound."""
from stage import *
from mix import env,write,limit,bell
from zipfile import ZipFile,ZIP_STORED
film=repo/'cut21/review'
track=json.loads((film/'review-data.js').read_text('utf8')[13:].strip().rstrip(';'))
table=('['+'JOHN]','[ANDREW]','[TABLE]')
def ff(*args):
    subprocess.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
def pcm(file):
    r,x=wavfile.read(file)
    assert r==sr and x.dtype==np.int16
    return x.astype('f')/32768
def portion(x,a,b):return x[count(a):count(b)]
def print_mp3(wav,name,title):
    ff('-i',wav,'-map_metadata','-1','-metadata','artist=BA Commander','-metadata','album=The Sixth Point | Second orchestration',
       '-metadata','title='+title,'-c:a','libmp3lame','-b:a','320k',dest/(name+'.mp3'))
def audition_voices():
    dry=np.zeros((count(599),2),'f')
    dbtakes={}
    for f in sorted(repo.glob('cut??/voice/*.json')):
        rows=json.loads(f.read_text('utf8'))
        for row in rows:
            if isinstance(row,list) and len(row)==3:
                u,v,word=row
                # Earlier takes begin at the first performance, newer files at scene zero.
                origin=rows[0][0] if f.parents[1].name in ('cut06','cut07','cut08','cut09') else 0
                dbtakes[word]=(f.with_suffix('.wav'),u-origin,v-origin)
    def lay(t,y,gain,fade=.024,space=True):
        y=filt(y,80, 'highpass')
        y=bell(y,2330,1.1,1.53 if space else 2.05)
        # Independent performance leveling, with a soft knee for close microphones.
        y=np.tanh(y*db(gain+3)/max(level(y),.0001)*1.31)*.65
        y*=min(db(gain)/level(y),.79/np.max(abs(y)))
        y=gate(y[:,None],.005,fade)
        i=count(t)
        dry[i:i+len(y)]+=y
        if space:
            for j,lag in enumerate((.031,.043,.074,.095,.13,.177)):
                a=i+count(lag)
                dry[a:a+len(y),j%2]+=y[:,0]*(.074*.83**j)
    total=0
    for a,b,s in track['lines']:
        if s.startswith('['):continue
        f,u,v=dbtakes[s]
        rate,source=wavfile.read(f)
        assert source.dtype==np.int16 and source.ndim==1 and v-u<=b-a+.03,(a,f)
        chunk=source[round(u*rate):round(v*rate)].astype('f')/32768
        z=resample_poly(chunk,sr,rate)
        assert abs(len(z)/sr-(v-u))<.033 and level(z)>.001,(f,u,v)
        lay(a,z,-17.83)
        total+=1
    assert total==144
    print('Narrator',total,flush=True)
    for a,name,d in [(189.526,'hits',4.8),(241.83,'rise',5.35),(280.092,'eight',4.1),(305.83,'ones',7.65)]:
        y=pcm(repo/f'cut04/shots/{name}.wav')
        assert len(y)==count(d)
        # Gate the unrelated next line after the last save and soften the dice.
        rides={'ones':[(0,-45),(.17,-45),(.27,0),(6.89,0),(7.15,-80)],
               'hits':[(0,-4),(.48,-4),(.62,-8),(1.26,-8),(1.49,-3),(3.2,-3),(3.34,0)],
               'eight':[(0,0),(.78,0),(.95,-7.7),(1.52,-7.7),(1.71,0)],
               'rise':[(0,0),(1.7,0),(1.78,-4),(2,-4),(2.13,0)]}
        env(y[:,None],rides[name])
        lay(a,y,{'ones':-18.4,'hits':-20.9,'eight':-19.5,'rise':-18.8}[name],.035,False)
    for a,name in [(202.14,'interrupt-0'),(203.88,'interrupt-1'),(342.92,'purge-0'),(544.21,'debrief-0'),(548.48,'debrief-1'),(557.49,'debrief-2')]:
        f=repo/f'cut15/table/{name}.wav'
        y=pcm(f)
        if name=='debrief-2':
            y=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-af','atrim=end=8.17,atempo=.91','-f','f32le','pipe:1']),'<f4')
        lay(a,y,-17.9,.033,False)
    wavfile.write(tmp/'dry-dialogue.wav',sr,dry)
    return dry
def bed(album):
    # A broad middle-channel presence dip keeps the words clear without lowering the sides.
    x=album[:count(599)].copy()
    m=x.mean(axis=1)
    delta=bell(m,1720,.82,-2.55)-m
    gain=np.full(59900,-3.6,'f')
    for a,b,s in track['lines']:
        slot=gain[max(0,round(a*100)-6):round(b*100)+8]
        np.minimum(slot,-10.2 if s.startswith(table) else -9.6 if s.startswith('[') else -7.97,out=slot)
    # Open up the sync hits. Leave the final syllables of the table calls alone.
    for a,b,g in [(0,.18,-3.8),(5.47,6.34,-2.25),(32.86,33.2,-2.6),(98.63,98.98,-3.4),(129.32,129.72,-3),
                  (155.39,155.77,-5.5),(208,208.24,-4.7),(284.19,284.46,-3.45),(305,305.43,-3.78),
                  (313.55,314.03,-1.72),(430.95,431.29,-4.91),(517.99,518.39,-4.53),(596.68,599,-2.62)]:
        gain[round(a*100):round(b*100)]=g
    gain=uniform_filter1d(uniform_filter1d(gain,25),13)
    for i in range(0,len(x),sr*5):
        p=x[i:i+sr*5]
        g=np.interp(np.arange(i,i+len(p))/480,np.arange(len(gain)),gain).astype('f')
        p+=delta[i:i+len(p),None]*np.clip((-g-3.6)/4,0,1)[:,None]
        p*=np.power(10,g/20)[:,None]
    return gate(x,0,1.39)
def exports():
    # The mobile review gets exactly the existing video stream. Ignore all former audio.
    ff('-i',film/'Review-720p.mp4','-i',tmp/'dialogue.wav','-map','0:v:0','-map','1:a:0',
       '-map_metadata','0','-map_chapters','0','-c:v','copy','-c:a','aac','-aac_ms','0','-b:a','208k','-metadata','title=BA Commander | Score audition 02',
       '-movflags','+faststart',dest/'Cut21-Score-Audition.mp4')
    print_mp3(tmp/'album.wav','The-Sixth-Point-II','The Sixth Point II')
    ff('-i',tmp/'album.wav','-c:a','flac','-compression_level','5',dest/'The-Sixth-Point-II.flac')
    # 90 seconds at full fidelity with no voice track.
    x=pcm(tmp/'album.wav')
    edit=np.concatenate([gate(portion(x,a,b).copy(),.11 if a else 0,.62) for a,b in
                         [(0,19),(33,46),(154.75,168.5),(247.25,263),(310.5,321),(582,600)]])
    assert len(edit)==90*sr
    write(tmp/'reel.wav',edit)
    print_mp3(tmp/'reel.wav','Overture','Overture | 90 seconds')
def stems():
    with ZipFile(dest/'Sections.zip','w',ZIP_STORED) as z:
        for k in sections:
            f=tmp/(k+'.flac')
            ff('-i',tmp/(k+'.wav'),'-af','volume=-6dB','-sample_fmt','s32','-c:a','flac',f)
            z.write(f,f.name)
        z.writestr('Readme.txt','Seven 48 kHz, 24-bit stereo parts at -6 dB. Place all seven at time zero. Dry, pre-fader, no room or mix automation. See mix.py for levels, hall and EQ. The finished 599-second film bed is separate.')
if __name__=='__main__':
    if '--parts' in sys.argv:
        stems()
    else:
        dry=wavfile.read(tmp/'dry-dialogue.wav')[1] if '--cached' in sys.argv else audition_voices()
        x=pcm(tmp/'album.wav')
        assert x.shape==(count(600),2)
        z=bed(x)
        write(dest/'Cut21-Music-Only.wav',z)
        dry+=z
        limit(dry,.77)
        # Tame the sibilant and die transient that overshoot in the delivery codec.
        env(dry,[(0,0),(211.12,0),(211.20,-2.4),(211.30,-2.4),(211.4,0),
                 (281.20,0),(281.31,-2.4),(281.44,-2.4),(281.57,0)])
        dry*=db(-1.26)  # leave room for AAC intersample peaks
        write(tmp/'dialogue.wav',dry)
        exports()
