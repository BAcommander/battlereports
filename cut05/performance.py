"""Rebuild only the new entrance, from the same Kokoro blends as Cut 04."""
from pathlib import Path
import json, subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
root=Path(__file__).resolve().parent
work=root.parent/'work'
sr=24000
take=[
 (.35,2.22,'Andrew scores ten more.'),
 (2.55,5.80,"Behind the Angels’ lines, something ancient stirs."),
 (6.05,8.55,'A fragment of a murdered god.'),
 (8.98,10.66,'The Nightbringer.'),
 (11.70,13.266,'@contact'),
 (13.79,16.85,'Three Ophydian Destroyers follow.'),
 (17.14,19.21,'The ATV holds the objective.'),
 (19.38,21.79,'Beyond the wall, open ground.'),
]
m=Kokoro(str(work/'kokoro.onnx'),str(work/'voices.bin'))
for folder,blend in [('voice',['bf_lily','bf_alice','af_nicole']),('alternate',['bm_george','bm_daniel','am_fenrir'])]:
    voice=sum(m.get_voice_style(n)*w for n,w in zip(blend,[.65,.23,.12]))
    dry=np.zeros(round((take[-1][1]-take[0][0])*sr),'f')
    for a,b,line in take:
        if line.startswith('@'):continue
        words=line.replace('Nightbringer','Night Bringer').replace('Ophydian','Oh fidian').replace('ATV','A.T.V.')
        y,hz=m.create(words,voice=voice,speed=1.025 if a<10 else 1.09,lang='en-gb')
        idx=np.flatnonzero(abs(y)>.003)
        y=resample_poly(y[max(0,idx[0]-440):idx[-1]+870],106,100)
        y=y*.10/np.sqrt(np.mean(y*y))
        limit=round((b-a)*sr)
        pace=max(.947 if a<11 else 1.0,len(y)/(limit-.047*sr))
        raw=subprocess.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','pipe:0','-af',f'atempo={pace}','-f','f32le','pipe:1'],input=y.astype('<f4').tobytes())
        clip=np.frombuffer(raw,'<f4')
        assert len(clip)<=limit+96,(a,len(clip),limit)
        i=round((a-take[0][0])*sr)
        dry[i:i+min(len(clip),limit)]=clip[:limit]
        print(folder,a,round(pace,3),round(len(clip)/sr,2),flush=True)
    dest=root/f'{folder}/098.wav'
    dest.parent.mkdir(exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','pipe:0','-af','highpass=f=69,equalizer=f=220:t=q:w=1:g=-1,equalizer=f=2950:t=q:w=1:g=2.4,acompressor=threshold=0.11:ratio=2.3:attack=9:release=110:makeup=1.5,alimiter=limit=.87:latency=1','-c:a','pcm_s16le',str(dest)],input=dry.tobytes(),check=True)
(root/'voice/098.json').write_text(json.dumps(take,indent=2)+'\n')
