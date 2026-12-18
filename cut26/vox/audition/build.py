"""Build a standalone offline player, six synced dry/effected prints and a listening reel."""
import base64
import csv
import json
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from takes import here, root, film, slots, work, cast, events, words
from process import SR, n, np, wavfile, limit, fade, db, bp, loud, bell

sys.path.insert(0,str(film))
import teleport

def ff(args, raw=None):
    return subprocess.check_output(['ffmpeg','-v','error','-y',*map(str,args)],input=raw)

def clip(path,start,end):
    data=ff(['-ss',f'{start:.6f}','-i',path,'-t',f'{end-start:.6f}','-ar',SR,'-ac','2','-f','f32le','pipe:1'])
    y=np.frombuffer(data,'<f4').reshape(-1,2).astype(float)
    assert len(y)==n(end-start), (start,end,len(y))
    return y

def encode(y,dest=None):
    args=['-f','f32le','-ac',2,'-ar',SR,'-i','pipe:0','-map_metadata','-1']
    if dest and dest.suffix=='.wav':
        args += ['-c:a','pcm_s24le',dest]
    else:
        # A seekable file allows the encoder to describe exact delay and padding.
        path=dest or work/'scratch.mp3'
        args += ['-c:a','libmp3lame','-b:a','224k',path]
    ff(args,y.astype('<f4').tobytes())
    if not dest:return path.read_bytes()

def uri(mime,b):
    return 'data:'+mime+';base64,'+base64.b64encode(b).decode()

def asset(y):
    bins=np.array_split(y,256)
    v=np.array([np.sqrt(np.mean(block*block)) for block in bins])
    wave=np.clip(99*(v/(np.percentile(v,98)+1e-6))**.72,0,100).round().astype(int)
    return dict(src=uri('audio/mpeg',encode(y)),wave=wave.tolist(),seconds=len(y)/SR)

# Framing parameters are CSS image height, horizontal and vertical focus, in percent.
profiles = {
 'R006':('dread',183,51,26,'Iron sarcophagus','A low second voice resonates through steel plates. A servo opens the channel.'),
 'R007':('term',152,49,39,'Sealed helm','A distorted helmet speaker, a close metallic reflection and a second suit just behind.'),
 'R012':('guard',209,48,51,'Choir of the Guard','A fifth and an octave lift the order above a rush of air. The formation answers in harmony.'),
 'R014':('immortal',158,44,32,'Living metal','Two metallic pitches follow the words over a bank of mechanical harmonics.'),
 'R015':('termchap',245,47,39,'Battle sermon','A brass loudhailer drives the line. A deeper response echoes off the stone.'),
 'R021':('bike',278,77,44,'Open throttle','Rising engine noise, wind across the mic and a hard radio cutoff.'),
}

def visual(key):
    plate,h,x,y,preset,about=profiles[key]
    # Use the existing photographed miniatures from the production plates.
    path=root/'work/cut04/plates'/f'{plate}.png'
    if not path.is_file():raise FileNotFoundError('Run cut04/plates.py first')
    img=ff(['-i',path,'-vf',"scale=-2:min(ih\\,920)",'-frames:v',1,'-c:v','libwebp','-quality',91,'-f','webp','pipe:1'])
    return dict(photo=uri('image/webp',img),size=h,x=x,y=y,preset=preset,about=about)

def context(row,start,stop,current,new):
    # Reconstruct the cue itself with the original album, without layering over a legacy call.
    # The surrounding Sawyer lines are from the approved reference. No separated stems required.
    a,b=row['start'],row['end']
    span=clip(root/'cut22/review/The-Sixth-Point.mp3',start,stop)
    center=span.mean(axis=1)
    contour=bell(bell(center,1950,.81,-3.22),420,.72,-1.4)
    span+=(contour-center)[:,None]
    span*=db(-8.98)
    if row['id']=='R007':
        # The film's own enhanced teleport rises before the VOX and rings through it.
        fx=teleport.cinematic()
        offset=n(teleport.begin-start)
        span[offset:offset+len(fx)]+=fx
    lo=n(a-start)
    hi=n(b-start)
    assert hi-lo==len(new)
    span[lo:hi]+=new*db(-.5)
    t=np.arange(len(current))/SR+start
    blend=np.interp(t,[a-.126,a-.05,b+.073,b+.133],[0,1,1,0])
    assert np.min(blend[lo:hi])==1
    blend=(.5-.5*np.cos(np.pi*blend))[:,None]
    return limit(current*(1-blend)+span*blend,.78)

def assemble(combat=False):
    if combat:
        from combat import selected, treatments
    folder=work/'combat' if combat else work
    edition='Combat-VOX' if combat else 'Six-VOX'
    results=[]
    package=folder/'Masters'
    package.mkdir(exist_ok=True,parents=True)
    playlist=[]
    manifest=[]
    for item in cast:
        key=item['id']
        row=slots[key]
        i=events.index(row)
        a,b=row['start'],row['end']
        start=round(events[i-1]['start']-.07,3)
        stop=round(events[i+1]['end']+.065,3)
        assert start<=a-.14 and stop>=b+.14
        # Endpoints comprise exactly one line of Sawyer on either side.
        original=clip(film/'review/Sawyer-Full.mp3',start,stop)
        off=n(a-start)
        orig=original[off:off+n(b-a)]
        speaker=row['text'].split(']')[0][1:].title()
        card=dict(id=key,name=item['unit'],old=speaker,line=words(key),scene=row['title'],
                  source='Kokoro' if key=='R012' else 'Dawn of War IV',
                  voice=item['local'].split('_')[1].title(),start=a,stop=b,
                  at=round(a-start,3),**visual(key))
        filename=key+'-'+item['unit'].replace(' ','-')
        voice=item['local']
        if combat:
            voice=f'Qwen3 VoiceDesign / {key} take {selected[key]}'
            card.update(actor=voice, direction=treatments[key][0], delivery=treatments[key][1])
        manifest.append([key,item['unit'],voice,a,b,n(b-a),words(key)])
        prints={}
        for mode in (['combat','grim','dry','ref'] if combat else ['grim','dry','ref']):
            if mode=='ref':
                solo=fade(orig,.006,.008)
                scene=original
            else:
                source=work if mode=='grim' else folder
                sr,solo=wavfile.read(source/f'{key}-{mode}.wav')
                assert sr==SR and len(solo)==n(b-a) and solo.shape[1]==2
                prints[mode]=solo
                if source==folder:
                    encode(solo,package/(filename+'-'+mode+'.wav'))
                scene=context(row,start,stop,original,solo)
            card[mode]=[asset(np.pad(solo,((n(.12),n(.18)),(0,0)))),asset(fade(scene,.041,.052))]
        pause=np.zeros((n(.54),2))
        playlist.extend([prints['combat' if combat else 'grim'],pause])
        if combat:
            assert abs(loud(prints['combat'])-loud(prints['grim']))<.25, key
            if key=='R014':
                edge=pause[:n(.18)]
                encode(np.vstack((edge,prints['grim'],pause,prints['combat'],edge)),
                       here/'Immortal-AB.mp3')
        results.append(card)
        print(key,words(key),round(b-a,3),'seconds',flush=True)
    with (package/'Cues.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['Cue','Audition role','Local voice','Start seconds','End seconds','Samples (48 kHz)','Spoken text'])
        writer.writerows(manifest)
    reel=here/(edition+'.mp3')
    encode(np.vstack([np.zeros((n(.20),2)),*playlist]),reel)
    with ZipFile(here/(edition+'-WAV.zip'),'w',compression=ZIP_DEFLATED) as z:
        for rec in manifest:
            for path in sorted(package.glob(rec[0]+'-*.wav')):z.write(path,path.name)
        z.write(package/'Cues.csv','Cues.csv')
    if (here/'player.html.in').is_file():
        doc=(here/'player.html.in').read_text(encoding='utf8')
        assert doc.count('/*AUDITIONS*/')==1
        page=doc.replace('/*AUDITIONS*/',json.dumps(results,ensure_ascii=False,separators=(',',':')))
        (here/('Combat.html' if combat else 'Listen.html')).write_text(page,encoding='utf8')
    (folder/'cards.json').write_text(json.dumps(results,ensure_ascii=False),encoding='utf8')

if __name__=='__main__':
    assemble('--combat' in sys.argv)
