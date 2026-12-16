import csv, hashlib, re
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from kokoro_onnx import Kokoro

model=Kokoro("work/kokoro.onnx","work/voices.bin")
rows=list(csv.DictReader(open("timeline.tsv",encoding="utf8"),delimiter="|"))
voice="bm_george"
for row,nxt in zip(rows,rows[1:]+[{"sec":300}]):
    t=int(row["sec"])
    duration=int(nxt["sec"])-t
    script=row["narration"].replace("Necrons","Neckrons").replace("Nekrosor","Neck ro sore").replace("Ballistus","Ballistus").replace("Sanguinary","Sangwin airy").replace("Nightbringer","Night Bringer")
    key=hashlib.md5((script+voice).encode()).hexdigest()
    dest=Path("work/"+key+".wav")
    if dest.exists():
        sr,samples=wavfile.read(dest)
    else:
        samples,sr=model.create(script,voice=voice,speed=1,lang="en-gb")
        wavfile.write(dest,sr,samples)
    ratio=len(samples)/sr/(duration-1.1)
    print(t,round(len(samples)/sr,2),round(ratio,2),flush=True)
    wavfile.write(f"work/v{t}.wav",sr,samples)
