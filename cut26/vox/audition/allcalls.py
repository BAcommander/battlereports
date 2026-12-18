"""Level the full cast against the actual release. Keep the original film and six auditions intact."""
import csv
import json
import subprocess
from zipfile import ZipFile, ZIP_DEFLATED
from takes import root, here, film, slots, events, words, np, wavfile
from process import SR,n,limit,loud,db,fade,metal,delay,norm,bp
from direct import extra, studio, dialogue
import combat
from underlay import folder,bed
from build import encode,asset,visual

selected = dict(zip(extra,[0,1,1,2,1,0,3,0,2,2,1,3,2,1,2,1],strict=True))
pitch = dict(zip(extra,[-2.65,-4.0,-3.4,-2.15,-4.6,-4.6,-4.2,-4.4,-2.5,-5.0,
                        -3.8,-2.15,-4.5,-4.25,-5.35,-3.35],strict=True))
source = film/'review/Sawyer-Full-720p.mp4'
review = here/'Cut26-VOX-Review-720p.mp4'
calls = [r for r in events if r['kind']=='Radio']
accepted = {r['id']:r for r in json.loads((here/'feedback-combat.json').read_text(encoding='utf8'))['calls']}
roles = {k:v[0] for k,v in extra.items()} | {k:k for k in combat.selected}
assert set(accepted)==set(combat.selected) and len(calls)==22
for key,r in accepted.items():
    assert r['words']==words(key) and r['verdict']=='keep' and r['voice'].endswith(f'{key} take {combat.selected[key]}')

def label(k):
    return accepted[k]['unit'] if k in accepted else slots[k]['text'].split(']')[0][1:].title()

def voice(k):
    if k=='R020': return 'Qwen3 VoiceDesign / R020 No Mercy take 2'
    return f'Qwen3 VoiceDesign / {k} take {selected.get(k,combat.selected.get(k))}'

def length(k):
    r=slots[k]
    return r['end']-r['start']

def take(k):
    if k=='R020':
        return combat.render(k,role=roles[k],take=selected[k],timing=(.636,-5.1,.023),destination=folder)
    if k in accepted:
        sr,y=wavfile.read(studio/(k+'-combat.wav'))
        assert sr==SR
        return y.astype(float)
    dur=length(k)
    lead=min(.043,dur*.035)
    target=dur-lead-min(.112,dur*.093)
    return combat.render(k,role=roles[k],take=selected[k],timing=(target,pitch[k],lead),destination=folder)

def colour(k,y):
    if roles[k]=='R014':
        # Resonant steel in parallel with the approved lead. The source drives the
        # pitched reflections directly, without introducing a vocoder or buzz.
        x=y.mean(axis=1)
        ring=metal(x,[(318,20,.6),(647,29,.84),(1180,37,.7),(2031,43,.51),(3370,47,.3)])
        rim=metal(bp(x,290,5700),[(474,34,.78),(947,37,.87),(2436,45,.65)])
        tint=np.column_stack([.22*delay(ring,a)+.13*delay(rim,b)
                              for a,b in ((.011,.04),(.018,.052))])
        y=y+fade(tint,.005,.066)*np.sqrt(np.mean(y*y))
    if k=='R022':
        # A squad answering behind the lead.
        y=y+.21*fade(np.column_stack((delay(y[:,0],.037),delay(y[:,1],.056))),.005,.067)
    return y

def print_stem(sound, gain):
    # Tame only the highest transients. A long lookahead limiter alone can
    # flatten an entire syllable in the shortest orders, especially R019.
    x=sound*db(gain)
    return np.where(abs(x)<.49,x,np.sign(x)*(.49+.15*np.tanh((abs(x)-.49)/.15)))

def level_to_scene(reference,background,sound):
    """Solve for gain on a new stereo VOX or effect, leaving the bed at its authored level."""
    assert reference.shape==background.shape==sound.shape
    target=loud(reference)
    assert loud(background)<target, 'Check cue boundaries and the effect stem'
    gain=target-loud(sound)
    for _ in range(16):
        stem=print_stem(sound,gain)
        mix=limit(background+stem,.664)
        error=target-loud(mix)
        if abs(error)<.025: break
        gain+=1.15*error
    assert abs(error)<.06 and np.isfinite(mix).all()
    return stem,mix,gain

def check_stems():
    """Reproduce the saved VOX from dry takes and gain numbers alone. No film input."""
    saved=here.parent/'saved'
    manifest=json.loads((saved/'manifest.json').read_text(encoding='utf8'))
    for key,entry in manifest['calls'].items():
        if key in combat.selected:
            # These six passed through a float32 file during the original Combat review.
            y=combat.render(key,destination=folder).astype('f').astype(float)
        else:
            y=take(key)
        stem=print_stem(colour(key,y),entry['gain_db']).astype('f')
        rate,pcm=wavfile.read(saved/entry['stem'])
        # SciPy left-aligns 24-bit PCM in a signed int32. Allow one quantisation step.
        if rate!=SR or pcm.dtype!=np.int32 or pcm.shape!=stem.shape:
            raise ValueError('Unexpected format for '+key)
        if np.max(abs(pcm.astype(float)/2**31-stem))>2**-23:
            raise ValueError('Cannot reproduce '+key+' from the selected performance')
    print('Reproduced all 22 stems without loading any reference recordings.')

def decode(path,name):
    raw=folder/(name+'.f32')
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(path),'-map','0:a:0','-ar',str(SR),
                    '-ac','2','-f','f32le',str(raw)],check=True)
    return np.memmap(raw,dtype='<f4',mode='r').reshape(-1,2)[:n(599)]

def window(r):
    return slice(n(r['start']),n(r['end']))

def mixdown():
    from call_picture import captioned
    changes={k:f'[{label(k).upper()}]  {dialogue(k)}' for k in ('R015','R020')}
    picture=captioned(source,changes)
    original=decode(source,'source')
    assert len(original)==n(599)
    mix=original.copy()
    gains={}
    for r in calls:
        k=r['id']
        y=colour(k,take(k))
        lo,hi=window(r).start,window(r).stop
        span=bed(k)
        guard=n(.25)
        stem,part,gain=level_to_scene(original[lo:hi],span[guard:-guard],y)
        gains[k]=gain
        wavfile.write(folder/(k+'-matched.wav'),SR,stem.astype('f'))
        span[guard:-guard]=part
        # Fade only within the gap between speakers. The old radio had short
        # pre-roll and echo outside its caption. Do not double those transients.
        i=events.index(r)
        left=min(.107,r['start']-events[i-1]['end']-.031)
        right=min(.118,events[i+1]['start']-r['end']-.028)
        assert min(left,right)>.08
        t=np.arange(len(span))/SR-.25
        u=length(k)
        alpha=np.interp(t,[-left,-.037,u+.065,u+right],[0,1,1,0])
        alpha=(.5-.5*np.cos(np.pi*alpha))[:,None]
        dst=mix[lo-guard:hi+guard]
        dst[:]=dst*(1-alpha)+span*alpha
        print(k,'target',round(loud(original[lo:hi]),2),'gain',round(gain,2),flush=True)
    for r in events:
        if r['kind']!='Radio':
            assert np.array_equal(original[window(r)],mix[window(r)]),r['id']
    (folder/'gain.json').write_text(json.dumps(gains))
    wavfile.write(folder/'matched-film.wav',SR,mix)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(picture),'-i',str(folder/'matched-film.wav'),'-i',str(source),
                    '-map','0:v:0','-map','1:a:0','-map_chapters','2','-map_metadata','2','-c:v','copy','-c:a','aac',
                    '-b:a','320k','-movflags','+faststart',str(review)],check=True)
    decode(review,'result')
    captions=(film/'review/Sawyer-Full.srt').read_text(encoding='utf8')
    for k,text in changes.items():
        old=slots[k]['text']
        assert captions.count(old)==1
        captions=captions.replace(old,text)
    review.with_suffix('.srt').write_text(captions,encoding='utf8')
    # An immediate listening check, with the surrounding Sawyer lines.
    subprocess.run(['ffmpeg','-v','error','-y','-ss','410.083333','-i',str(review),'-t','7.875',
                    '-map','0:v','-map','0:a','-map_chapters','-1','-c:v','libx264','-preset','fast',
                    '-crf','15','-c:a','aac','-b:a','288k','-af','afade=t=in:d=0.03,afade=t=out:st=7.80:d=0.075',
                    '-movflags','+faststart',str(here/'No-Mercy.mp4')],check=True)

def read(name):
    return np.memmap(folder/(name+'.f32'),dtype='<f4',mode='r').reshape(-1,2)[:n(599)]

def report():
    ref=read('source')
    out=read('result')
    gains=json.loads((folder/'gain.json').read_text())
    assert out.shape==ref.shape and np.max(abs(out))<1
    with (film/'vox/Cut26-VOX-audit.csv').open(encoding='utf-8-sig') as f:
        origins={r[0]:('Kokoro' if r[5]=='Kokoro' else 'Dawn of War IV') for r in list(csv.reader(f))[1:]}
    rows=[]
    for r in calls:
        k=r['id']
        a,b=(loud(y[window(r)]) for y in (ref,out))
        rows.append([k,label(k),dialogue(k),origins[k],r['start'],r['end'],round(a,3),round(b,3),
                     round(b-a,3),round(gains[k],2),voice(k),'keep' if k=='R020' else accepted.get(k,{}).get('verdict','')])
    worst=max(abs(x[8]) for x in rows)
    print('Largest decoded error',worst,'LU')
    assert worst<.25, [(x[0],x[8]) for x in rows if abs(x[8])>=.25]
    with (here/'Matched-VOX.csv').open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f)
        w.writerow(['Cue','Unit','Line','Previous source','In (s)','Out (s)','Original K-weighted LUFS (ungated)',
                    'New K-weighted LUFS (ungated)','Delta LU','Gain before limiting (dB)','Voice','Prior decision'])
        w.writerows(rows)
    return rows

def page(cards):
    template=(here/'player.html.in').read_text(encoding='utf8')
    data=json.dumps(cards,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    (here/'All-Calls.html').write_text(template.replace('/*AUDITIONS*/',data),encoding='utf8')

def package(rows):
    old,new=read('source'),read('result')
    cards=[]
    photos={k:visual(k) for k in combat.selected}
    added=[]
    entire=[]
    sep=np.zeros((n(.445),2))
    with ZipFile(here/'Matched-VOX-WAV.zip','w',compression=ZIP_DEFLATED) as archive:
        for r,line in zip(calls,rows,strict=True):
            k=r['id']
            previous=accepted.get(k,{})
            i=events.index(r)
            lo,hi=window(r).start,window(r).stop
            start=max(n(events[i-1]['start']-.06),lo-n(4.1))
            end=min(n(events[i+1]['end']+.06),hi+n(4.1))
            role=roles[k]
            card=dict(id=k,name=label(k),old=r['text'].split(']')[0][1:].title(),line=dialogue(k),original=words(k),
                      start=r['start'],stop=r['end'],at=(lo-start)/SR,actor=voice(k),source=line[3],
                      prior=previous.get('verdict',''),decision=line[-1],note=previous.get('notes',''),
                      levels=line[6:9],**photos[role])
            # Both A/B buttons play the actual AAC mix under the same picture frames.
            for mode,data in [('grim',new),('ref',old)]:
                excerpt=fade(data[lo:hi],.003,.006)
                card[mode]=[asset(np.pad(excerpt,((n(.12),n(.18)),(0,0)))),
                            asset(fade(data[start:end],.028,.044))]
            cards.append(card)
            sr,stem=wavfile.read(folder/(k+'-matched.wav'))
            assert sr==SR and len(stem)==hi-lo
            printfile=folder/(k+'-'+label(k).replace(' ','-')+'.wav')
            encode(stem,printfile)
            archive.write(printfile,printfile.name)
            entire.extend((stem,sep))
            if not previous: added.extend((stem,sep))
            print(k,label(k),line[8],'LU',flush=True)
        archive.write(here/'Matched-VOX.csv','Matched-VOX.csv')
    for fname,sequence in [('New-16',added),('All-22',entire)]:
        encode(np.vstack([sep[:n(.15)],*sequence]),here/(fname+'.mp3'))
    (folder/'cards.json').write_text(json.dumps(cards,ensure_ascii=False),encoding='utf8')
    page(cards)

if __name__=='__main__':
    import sys
    if '--check-stems' in sys.argv:
        check_stems()
    elif '--page' in sys.argv:
        page(json.loads((folder/'cards.json').read_text(encoding='utf8')))
    else:
        if '--package' not in sys.argv: mixdown()
        package(report())
