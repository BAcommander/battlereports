"""Validate the packaged Cut 27 master, with optional checks of the local source tracks."""
from pathlib import Path
import csv
import hashlib
import json
import subprocess
import sys

import numpy as np
from scipy.io import wavfile

here = Path(__file__).resolve().parent
root = here.parent
prev = root/'cut26'
work = root/'work/cut27'
film = here/'review/Blood-Angels-vs-Necrons-Cut27.mp4'
saved = prev/'vox/saved'
ledger = here/'audio.json'
sys.path[:0] = [str(prev/'vox/audition'),str(root/'skills/ba-battle-report/scripts')]
from process import loud, n
from check_media import check


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def demand(ok,message):
    if not ok:
        raise RuntimeError(message)


def load(path):
    return json.loads(path.read_text(encoding='utf8'))


def command(*args):
    return subprocess.check_output(list(map(str,args)))


def track(path):
    rate,x = wavfile.read(path,mmap=True)
    demand(rate==48000 and x.shape==(n(599),2),path)
    return x


def local():
    # The only private input to this edit is a voice-only export, never a film mix.
    original = root/'work/cut26/full-voice.wav'
    speech = track(original)
    voice = track(work/'Sawyer.wav')
    vox = track(work/'VOX.wav')
    table = track(work/'Table.wav')
    require_quiet = np.ones(n(599),bool)
    for r in events:
        a,b = n(r['start']),n(r['end'])
        if r['kind']=='Narration':
            demand(loud(voice[a:b])>-35,'Missing '+r['id'])
            demand(np.array_equal(voice[a:b],speech[a:b].astype('f')/32767),'Voice changed '+r['id'])
        if r['kind']=='Table':
            if r['id']=='T014':
                # A short response followed by the scripted silence before the drop.
                # The faded microphone floor stays below half a PCM16 step.
                demand(abs(table[a:a+n(.1)]).max()>.04 and abs(table[n(313):b]).max()<.5/32768,
                       'Missing table response or interrupted pause')
            else:
                demand(loud(table[a:b])>-42,'Check table '+r['id'])
        if r['kind']!='Radio':
            continue
        require_quiet[a:b] = False
        demand(not voice[a+n(.18):b-n(.08)].any() and not table[a:b].any(),r['id']+' overlap')
        entry = manifest[r['id']]
        stem = saved/entry['stem']
        demand(digest(stem)==entry['stem_sha256'],r['id']+' source changed')
        rate,pcm = wavfile.read(stem)
        demand(rate==48000 and np.array_equal(vox[a:b],pcm.astype('f')/2**31),r['id']+' VOX mismatch')
    demand(not vox[require_quiet].any(),'Extra radio audio')
    for cut in ('cut22','cut24','cut25'):
        demand((work/'events'/(cut+'.csv')).read_text()==(root/cut/'effects.csv').read_text(),
               cut+' effects changed')
    paths = [original,root/'cut22/review/The-Sixth-Point.mp3',saved/'manifest.json',
             root/'cut21/music/guard.wav',root/'cut21/music/veteran.wav']
    paths += [root/'cut04/shots'/(k+'.wav') for k in ('hits','rise','eight','ones')]
    paths += sorted((root/'cut15/table').glob('*.wav'))
    paths += [root/'work/score21/notes'/(k+'.wav') for k in ('iron','pipe')]
    paths += [work/(k+'.wav') for k in ('Sawyer','VOX','Music','Table','Effects','Arrival')]
    paths += [work/(film.stem+'.wav')]
    print('Verified 144 narrator cues, 27 table captions, 22 exact VOX inserts and three effects lists.')
    return {p.relative_to(root).as_posix():digest(p) for p in paths}


if __name__=='__main__':
    events = load(prev/'full-timeline.json')
    manifest = load(saved/'manifest.json')['calls']
    metadata = json.loads((prev/'review/full-data.js').read_text('utf8').split('=',1)[1].strip().rstrip(';'))
    chapters = metadata['chapters']
    demand(len(chapters)==33 and film.stat().st_size<100_000_000,'Check chapters or movie size')
    picture = command('ffmpeg','-v','error','-i',film,'-map','0:v:0','-c','copy','-f','hash','-').decode().strip()
    demand(picture=='SHA256=53ee1a81222e9ef1fbb5860e80469e8a6a6f4a51f43b400268a03543620f720f',
           'Picture differs from the approved VOX review')
    info = json.loads(command('ffprobe','-v','error','-show_chapters','-show_streams','-of','json',film))
    demand([c['tags']['title'] for c in info['chapters']]==[c[1] for c in chapters],'Chapter titles')
    demand([s['codec_type'] for s in info['streams']]==['video','audio','data'],'Unexpected streams')
    subs = film.with_suffix('.srt').read_text('utf8').strip().split('\n\n')
    prior = (prev/'review/Sawyer-Full.srt').read_text('utf8').strip().split('\n\n')
    for r,old,new in zip(events,prior,subs,strict=True):
        text = r['text'].strip()
        if r['kind']=='Radio':
            m = manifest[r['id']]
            text = f"[{m['unit'].upper()}]  {m['line']}"
        demand(new==old.rsplit('\n',1)[0]+'\n'+text,r['id']+' captions')
    audio = np.frombuffer(command('ffmpeg','-v','error','-i',film,'-map','0:a:0','-f','f32le','-'),'<f4').reshape(-1,2)
    with (saved/'Matched-VOX.csv').open(encoding='utf-8-sig',newline='') as f:
        levels = {}
        for row in csv.DictReader(f):
            a,b = [n(float(row[k])) for k in ('In (s)','Out (s)')]
            levels[row['Cue']] = round(float(loud(audio[a:b]))-float(row['New K-weighted LUFS (ungated)']),3)
    worst = max(abs(delta) for delta in levels.values())
    print('Maximum absolute change from the matched review across 22 VOX windows',worst,'LU')
    demand(len(levels)==22 and worst<.25,'Check VOX level changes '+str(levels))
    check(film,14376,1,chapters=chapters)
    result = dict(movie_sha256=digest(film),picture=picture,delta_lu=levels)
    if '--write' in sys.argv:
        result['tracks'] = local()
        ledger.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    else:
        ref = load(ledger)
        if '--tracks' in sys.argv:
            demand(ref['tracks']==local(),'Source files or printed tracks differ')
        demand(result['movie_sha256']==ref['movie_sha256'],'Released file changed')
    print('Verified picture, captions and single programme soundtrack.')
