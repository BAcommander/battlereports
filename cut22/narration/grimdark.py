"""Reproduce the selected 13-second Sawyer mix from the original dry take, offline."""
import os
import subprocess
import json
import re
import sys
from pathlib import Path
from plan import SPLITS, opening, ROOT

here = Path(__file__).resolve().parent
os.environ["PATH"] = str(ROOT / "work") + os.pathsep + os.environ["PATH"]
sys.path.insert(0, str(ROOT / 'cut22'))
from session import count, load_track, sr, level, gate, position, unit, db, bell, filt, limit, write, np

size = count(13)


def ff(*args, raw=None):
    return subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', *map(str,args)],
                          input=raw, capture_output=True, check=True).stdout


def meter(y):
    response=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar','48000','-ac','2','-i','pipe:','-af','ebur128=peak=true','-f','null','-'],input=y.astype('<f4').tobytes(),capture_output=True,check=True).stderr.decode()
    return float(re.findall(r'I:\s+([\-0-9.]+) LUFS',response)[-1])
def track(k):
    x=load_track(k)[:size]
    return x.astype('f')/32768 if x.dtype==np.int16 else x.copy()
def render_opening(source):
    src=np.frombuffer(ff('-i',source,'-ar',sr,'-ac',1,'-f','f32le','pipe:1'),'<f4')
    script=json.loads((here/'opening.json').read_text(encoding='utf-8'))['lines']
    target=[(.32,2.93),(3.03,5.27),(6.55,9.23),(9.38,12.83)]
    bus=np.zeros((size,2),'f')
    for n,((a,stop),lo,hi) in enumerate(zip(target,SPLITS,SPLITS[1:])):
        z=src[count(lo):count(hi)].copy()
        idx=np.flatnonzero(abs(z)>.0021)
        z=z[max(0,idx[0]-count(.021)):idx[-1]+count(.046)]
        z=filt(z,70,'highpass')
        # Lower the pitch a little and add parallel saturation in the low mids.
        z=np.frombuffer(ff('-f','f32le','-ar',sr,'-ac',1,'-i','pipe:0','-af','asetrate=44900,aresample=48000','-f','f32le','pipe:1',raw=z.tobytes()),'<f4').copy()
        core=filt(filt(unit(z),95,'highpass'),1470)
        z=unit(z)+.17*filt(np.tanh(core*3.7),3800)
        z=bell(bell(z,155,.75,1.55),435,.81,-1.35)
        z=bell(z,2220,.9,1.64)
        z=np.tanh(unit(z)*.241)*.65
        z*=min(db(-17.67)/level(z),.755/np.max(abs(z)))
        # Preserve the two title cues and keep the attack clear of the score hit.
        start=min(a,stop-len(z)/sr)
        assert start>=0 and start>= (end+.035 if n else .03),(script[n],start,n)
        end=start+len(z)/sr
        position(bus,start,z,0,0,.003,.019)
        room=filt(z,3600)
        for j,dt in enumerate((.031,.043,.074,.095,.13,.177)):
            position(bus,start+dt,room,(-24)-j*1.54,.85*(-1)**j,.006,.026)
    bus*=db(meter(track('Narrator'))-meter(bus))
    return bus


if __name__ == '__main__':
    source = next(iter(opening().values()))['audio']
    if not source:
        raise SystemExit('Restore the saved Sawyer.mp3 opening from the local archive before mixing.')
    bus = render_opening(ROOT / source)
    common = sum(track(k) for k in ('Music', 'Effects', 'Radio', 'Table'))
    mix = limit(.98*np.tanh(filt(common+bus,25,'highpass')*1.07),.698)
    destination = ROOT / 'work/sawyer'
    destination.mkdir(parents=True, exist_ok=True)
    write(destination / 'Sawyer-Dark.wav', gate(mix,.005,.148))
    print('Opening rebuilt offline in work/sawyer')
