"""Cut 27. Build independent 48 kHz stems, then mix from those files alone."""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import shutil
import subprocess
import sys

import numpy as np
from scipy.io import wavfile

here = Path(__file__).resolve().parent
root = here.parent
work = root/'work/cut27'
out = here/'review'
prev = root/'cut26'
saved = prev/'vox/saved'
original_voice = root/'work/cut26/full-voice.wav'
title = 'Blood-Angels-vs-Necrons-Cut27'
film = out/(title+'.mp4')
rate = 48000
size = (599*rate, 2)
events = json.loads((prev/'full-timeline.json').read_text('utf8'))
calls = [r for r in events if r['kind']=='Radio']
reads = [r for r in events if r['kind']=='Narration']
manifest = json.loads((saved/'manifest.json').read_text('utf8'))['calls']
sys.path[:0] = [str(root/'cut25'),str(prev),str(prev/'vox/audition')]
import mix25
from mix25 import s
import teleport
from scipy.ndimage import maximum_filter1d, uniform_filter1d


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def n(seconds):
    return round(seconds*rate)


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def ff(*args):
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)


def decode(path):
    # FFmpeg honours the gapless encoder delay of the tracked standalone score.
    data = subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:a:0',
        '-ar','48000','-ac','2','-f','f32le','-'])
    return np.frombuffer(data,'<f4').reshape(-1,2)


def write(name, audio):
    require(audio.shape==size and np.isfinite(audio).all(), 'Invalid track '+name)
    wavfile.write(work/(name+'.wav'),rate,audio.astype('f',copy=False))


def read(name):
    sr, audio = wavfile.read(work/(name+'.wav'),mmap=True)
    require(sr==rate and audio.shape==size and audio.dtype==np.float32, 'Check '+name)
    return audio


def effects_and_table():
    """Replay the three deterministic effect passes in a new scratch directory."""
    import effects
    import speech
    fx = mix25.fx
    cache = work/'events'
    cache.mkdir(exist_ok=True)
    def check(cut):
        def rows(path):
            with path.open(newline='') as f:
                return list(csv.reader(f))
        require(rows(cache/'effects.csv')==rows(root/cut/'effects.csv'),cut+' event list changed')
        shutil.copyfile(cache/'effects.csv',cache/(cut+'.csv'))

    # Old scripts use module-level output paths. Confine all side effects to work/cut27.
    s.w22 = effects.root22 = cache
    effects.rng = np.random.default_rng(220)
    effects.create()
    check('cut22')
    fx.here = fx.work = cache
    fx.rng = np.random.default_rng(2401)
    fx.log.clear()
    fx.sound()
    check('cut24')
    shutil.copyfile(root/'cut25/frames.json', cache/'frames.json')
    mix25.here = mix25.base = mix25.work = cache
    sounds = mix25.corrected()
    check('cut25')
    # Cut 26 replaced the old three armour hits with the new arrival.
    sounds[n(117.08):n(118.804)] = 0
    t = s.clock(1.12)
    phase = 39*t+4.98*(1-np.exp(-10*t))
    hit = (s.sin(phase)+.27*s.sin(2*phase))*np.exp(-3.1*t)
    s.position(sounds,4.78,hit,-16.1,0,.03,.38)
    write('Effects',sounds)
    arrival = s.blank()
    burst = teleport.cinematic()
    arrival[n(teleport.begin):n(teleport.begin)+len(burst)] = burst
    write('Arrival',arrival)
    # Four live dice reactions and six table excerpts, sourced from the stream.
    speech.microphones()
    write('Table',s.load_track('Table'))


def music():
    import mix22
    album = decode(root/'cut22/review/The-Sixth-Point.mp3')
    require(len(album)==n(600),'Missing score samples')
    mix22.lines = [(r['start'],r['end'],r['text']) for r in events]
    mix22.spotlights = [(a,b,g) for a,b,g in mix22.spotlights if not 584<a<587]
    score = mix22.bed(album,True)
    s.env(score[:n(6)],[(0,0),(2.28,0),(2.87,-3.8),(4.58,-4.3),(5.39,0)])
    write('Music',score)


def radio():
    require([r['id'] for r in calls]==list(manifest) and len(calls)==22,'VOX inventory')
    vox = s.blank()
    for r in calls:
        m = manifest[r['id']]
        path = saved/m['stem']
        require(path.parent==saved/'stems' and digest(path)==m['stem_sha256'],'Check '+r['id'])
        sr, data = wavfile.read(path)
        span = vox[n(r['start']):n(r['end'])]
        require(sr==rate and data.dtype==np.int32 and data.shape==span.shape, r['id'])
        span[:] = data.astype('f')/2**31
    write('VOX',vox)


def backing(voice=None):
    """Original bus processing, with the isolated radio channel omitted."""
    y = read('Effects')+read('Table')
    y += read('Music')
    if voice is not None:
        y += voice
    y = s.limit(.98*np.tanh(s.filt(y,25,'highpass')*1.07),.698)
    y += read('Arrival')
    part = y[n(teleport.begin):n(teleport.begin)+len(teleport.cinematic())]
    part[:] = np.where(abs(part)<.63,part,np.sign(part)*(.63+.068*np.tanh((abs(part)-.63)/.068)))
    return s.gate(y,.004,.12)


def narrator():
    """Only the isolated processed voice exported by cut26/sound26.py."""
    require(digest(original_voice)=='2b3c9aa9a3055476e04694b0325be0306f21a41e3e0fff95cbb2a13a7278c2db',
            'Restore the original isolated Sawyer export from the recording PC')
    sr,pcm = wavfile.read(original_voice)
    require(sr==rate and pcm.shape==size and pcm.dtype==np.int16,'Expected the full Sawyer voice stem')
    # Room reflections on the narrator channel run to 177 ms after each line.
    # Reject full mixes, misplaced tracks and any unexpected speech in gaps.
    silence = np.ones(size[0],bool)
    require(len(reads)==144,'Narration inventory')
    for r in reads:
        a,b = n(r['start']),n(r['end'])
        require(np.max(abs(pcm[a:b].astype('f')))>1200,'Missing '+r['id'])
        silence[a-n(.09):b+n(.27)] = False
    require(not pcm[silence].any(),'Unexpected audio outside Sawyer and his room reflections')
    for r in calls:
        require(not pcm[n(r['start']+.18):n(r['end']-.08)].any(),'Radio in narration '+r['id'])
    write('Sawyer',pcm.astype('f')/32767)


def mix():
    """One new mix from the six project tracks. No soundtrack or picture file input."""
    base = backing(read('Sawyer'))
    vox = read('VOX')
    # The matched stems already carry their final gain. Limit only in each cue
    # with the same lookahead as the audition. Outside the cue the base is intact.
    for r in calls:
        span = slice(n(r['start']),n(r['end']))
        x = base[span]+vox[span]
        peak = maximum_filter1d(np.max(abs(x),axis=1),n(.042))
        gain = np.minimum(1,.664/np.maximum(1.e-6,peak))
        base[span] = x*uniform_filter1d(gain,n(.022),mode='nearest')[:,None]
    require(np.max(abs(base))<1,'Master overload')
    write('Mix',base)
    ff('-i',work/'Mix.wav','-map','0:a:0','-c:a','pcm_s24le',work/(title+'.wav'))


def export():
    """Mux a video-only picture and the new WAV. Derive chapters from the script."""
    picture = root/'work/vox6/allcalls/caption/patched.mp4'
    if not picture.is_file():
        # Run separately since Cut 23 and the audition use different modules named takes.
        subprocess.run([sys.executable,'-c',
            "from call_picture import captioned; from takes import film; "
            "captioned(film/'review/Sawyer-Full-720p.mp4',"
            "{'R015':'[CHAPLAIN]  The abomination shall be brought low!',"
            "'R020':'[TERMINATOR]  No Mercy!'})"],cwd=prev/'vox/audition',check=True)
    streams = subprocess.check_output(['ffprobe','-v','error','-show_entries',
        'stream=codec_type','-of','csv=p=0',str(picture)]).decode().splitlines()
    require(streams==['video'],'Expected a silent picture master')
    captions = (prev/'review/Sawyer-Full.srt').read_text('utf8')
    for r in calls:
        m = manifest[r['id']]
        require(r['text'] in captions,'Missing caption '+r['id'])
        captions = captions.replace(r['text'],f"[{m['unit'].upper()}]  {m['line']}")
    film.with_suffix('.srt').write_text(captions,encoding='utf8')
    data = (prev/'review/full-data.js').read_text('utf8')
    chapters = json.loads(data.split('=',1)[1].strip().rstrip(';'))['chapters']
    bounds = [round(t*1000) for t,_ in chapters]+[599000]
    meta = [';FFMETADATA1']
    for i,(_,heading) in enumerate(chapters):
        meta += ['[CHAPTER]','TIMEBASE=1/1000',f'START={bounds[i]}',f'END={bounds[i+1]}','title='+heading]
    (work/'chapters.txt').write_text('\n'.join(meta)+'\n',encoding='utf8')
    ff('-i',picture,'-i',work/(title+'.wav'),'-i',work/'chapters.txt',
       '-map','0:v:0','-map','1:a:0','-map_chapters','2',
       '-metadata','title=Blood Angels vs Necrons | BA Commander · Cut 27',
       '-metadata:s:a:0','handler_name=Sawyer · Combat VOX','-metadata:s:a:0','language=eng',
       '-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart','-movie_timescale','1000',film)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tracks',action='store_true',help='Prepare the five reusable tracks only')
    args = parser.parse_args()
    work.mkdir(parents=True,exist_ok=True)
    out.mkdir(exist_ok=True)
    print('Rendering effects, microphones, music and VOX', flush=True)
    effects_and_table()
    music()
    radio()
    if not args.tracks:
        narrator()
        mix()
        export()
        print('Master ready',film,flush=True)
