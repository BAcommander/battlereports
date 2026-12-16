"""Regenerate missing or changed takes. Run from the project root."""
import csv, hashlib, json, subprocess, re, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro

here=Path("cut02")
takes=here/"voice"
takes.mkdir(exist_ok=True)
rows=list(csv.DictReader((here/"script.tsv").open(encoding="utf8"),delimiter="|"))
m=Kokoro("work/kokoro.onnx","work/voices.bin")
voice=sum(m.get_voice_style(name)*w for name,w in [('bm_george',.65),('bm_daniel',.23),('am_fenrir',.12)])
spoken={"Necrons":"Neck rons","Necron":"Neck ron","Sanguinary":"Sangwin airy","Nightbringer":"Night Bringer","Ophydian":"Oh fidian","Nekrosor":"Neck ro sore","Szeras":"Zeh rass","Plasmancer":"Plaz mancer","Ophydians":"Oh fidians","Reanimator":"Re animator"}
sr=24000
selected=set(map(int,sys.argv[1:]))
for row,nxt in zip(rows,rows[1:]+[dict(sec=415)]):
    start=int(row['sec'])
    if selected and start not in selected:continue
    dur=int(nxt['sec'])-start
    lines=row['narration'].split(" / ")
    clips=[]
    for line in lines:
        script=re.sub(r'\b\w+\b',lambda match:spoken.get(match[0],match[0]),line)
        cache=Path('work')/(hashlib.sha256((script+'v2').encode()).hexdigest()+'.wav')
        if not cache.exists():
            data,rate=m.create(script,voice=voice,speed=.94,lang="en-gb")
            assert rate==sr
            wavfile.write(cache,sr,data)
        y=wavfile.read(cache)[1]
        idx=np.flatnonzero(abs(y)>.004)
        y=y[max(0,idx[0]-1200):idx[-1]+2400]
        # Lower the register by a little over one semitone.
        y=resample_poly(y,107,100)
        clips.append(y*.105/np.sqrt(np.mean(y*y)))
    length=sum(map(len,clips))/sr
    gap=np.clip((dur-length-.7)/max(1,len(lines)-1),.18,.58)
    tempo=max(.96,length/(dur-.68-gap*(len(lines)-1)))
    track=np.concatenate([z for pair in zip(clips,[np.zeros(round(gap*sr*tempo))]*(len(clips)-1)+[np.zeros(0)]) for z in pair])
    wavfile.write("work/raw.wav",sr,track.astype('f'))
    dest=takes/f"{start:03}.wav"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i","work/raw.wav","-af",f"atempo={tempo},highpass=f=62,equalizer=f=145:t=q:w=1:g=1.8,equalizer=f=3200:t=q:w=1:g=1.4,acompressor=threshold=0.14:ratio=2:attack=12:release=155:makeup=1.23,alimiter=limit=0.88:latency=1","-c:a","pcm_s16le",str(dest)],check=True)
    elapsed=len(wavfile.read(dest)[1])/sr
    offset=min((dur-elapsed)/2,.75)
    assert offset>.09
    spans=[]
    scale=elapsed/(length+gap*tempo*(len(lines)-1))
    for clip,line in zip(clips,lines):
        end=offset+len(clip)/sr*scale
        spans.append([round(offset,3),round(end,3),line])
        offset=end+gap*tempo*scale
    dest.with_suffix(".json").write_text(json.dumps(spans,indent=2)+"\n")
    print(start,round(elapsed,2),round(tempo,3),flush=True)
