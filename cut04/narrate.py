"""Kokoro performance for the fourth cut. Archive only narration in the dry stem."""
import csv,sys,re,hashlib,json,subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
from voices import comms,live,spoken
comms={**comms,**live}

root=Path(__file__).resolve().parent
tmp=root.parent/'work'
cache=tmp/'cut04'/'phrases'
cache.mkdir(exist_ok=True,parents=True)
takes=root/'voice'
takes.mkdir(exist_ok=True)
rows=list(csv.DictReader((root/'script.tsv').open(encoding="utf8"),delimiter='|'))
m=Kokoro(str(tmp/'kokoro.onnx'),str(tmp/'voices.bin'))
alt='--male' in sys.argv
if alt:sys.argv.remove('--male')
style=[('bm_george',.65),('bm_daniel',.23),('am_fenrir',.12)] if alt else [('bf_lily',.65),('bf_alice',.23),('af_nicole',.12)]
voice=sum(m.get_voice_style(name)*w for name,w in style)
phon={"Necrons":"Neck rons","Necron":"Neck ron","Sanguinary":"Sanguinary","Nightbringer":"Night Bringer","Ophydian":"Oh fidian","Nekrosor":"Neck ro sore","Szeras":"Zeh rass","Plasmancer":"Plaz mancer","Plasmancers":"Plaz mancers","Ophydians":"Oh fidians","Reanimator":"Re animator","ATV":"A.T.V.","Thunderstrike":"Thunder Strike","Counteroffensive":"counter offensive","Inceptors":"In ceptors","Ballistus":"Ba listus"}
sr=24000
def say(line,speed):
    if line in comms:return np.zeros(round(sr*comms[line][3]),'f')
    script=re.sub(r'\b\w+\b',lambda match:phon.get(match[0],match[0]),line)
    file=cache/(hashlib.sha256(repr((script,style,speed)).encode()).hexdigest()+'.wav')
    if not file.exists():
        y,rate=m.create(script,voice=voice,speed=speed,lang='en-gb')
        assert rate==sr
        wavfile.write(file,sr,y)
    y=wavfile.read(file)[1]
    idx=np.flatnonzero(abs(y)>.003)
    y=y[max(0,idx[0]-650):idx[-1]+1350]
    # Keep the narrator's register but move faster through the line.
    y=resample_poly(y,106,100)
    return y*.104/np.sqrt(np.mean(y*y))

def compress(y,tempo):
    if tempo<1.002:return y
    raw=subprocess.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','pipe:0','-af',f'atempo={tempo}','-f','f32le','pipe:1'],input=y.astype('<f4').tobytes())
    return np.frombuffer(raw,'<f4')

wanted=set(map(int,sys.argv[1:]))
for r,nxt in zip(rows,rows[1:]+[dict(sec=520)]):
    sec=int(r['sec'])
    if wanted and sec not in wanted:continue
    dur=int(nxt['sec'])-sec
    lines=r['narration'].split(' / ')
    pace=1.035 if sec in (0,10,20,50,98,277,455,510) else 1.075
    clips=[say(s,pace) for s in lines]
    spoken_time=sum(len(y) for y,s in zip(clips,lines) if s not in comms)/sr
    slots=sum(len(y) for y,s in zip(clips,lines) if s in comms)/sr
    # Pause for an order before returning to the narrator. Never time-stretch game dialogue.
    weights=np.array([1.32 if s in comms or n in comms else 1.0 for s,n in zip(lines,lines[1:])])
    lead=.36 if sec else .95
    tempo=max(1.028,spoken_time/(dur-lead-.37-slots-.235*weights.sum()))
    yy=[y if s in comms else compress(y,tempo) for y,s in zip(clips,lines)]
    spare=dur-lead-sum(len(y) for y in yy)/sr
    gap=min(.36 if sec>=60 else .44,(spare-.25)/weights.sum())
    assert gap>.1,(sec,gap)
    extra=spare-gap*weights.sum()
    lead+=min(.47,max(0,extra-.45)*.33)
    gaps=list(gap*weights)
    # Leave room for score changes and specific effects, especially around the interrupt.
    if sec==98 and extra>1.1:
        gaps[1]+=(extra-.55)*.59
        gaps[2]+=(extra-.55)*.33
    elif extra>1.15:
        bridges={0:1,10:1,73:1,85:2,185:0,197:0,221:2,233:0,259:1,
                 277:2,291:0,307:1,350:1,363:1,374:1}
        if sec in bridges:gaps[bridges[sec]]+=min(extra*.46,1.20)
    if alt:
        timings=json.loads((takes/f"{sec:03}.json").read_text())
        assert [e[2] for e in timings]==lines
        synced=[]
        for (a,b,text),y in zip(timings,yy):
            target=round((b-a)*sr)
            if text not in comms:
                y=compress(y,max(1,len(y)/target))
            synced.append(np.pad(y[:target],(0,max(0,target-len(y)))))
        yy=synced
        gaps=[b[0]-a[1] for a,b in zip(timings,timings[1:])]
        lead=timings[0][0]
    samples=[];spans=[];now=lead
    for j,(y,s) in enumerate(zip(yy,lines)):
        end=now+len(y)/sr
        spans.append([round(now,3),round(end,3),s])
        samples.append(y)
        if j<len(gaps):
            samples.append(np.zeros(round(gaps[j]*sr),'f'))
            now=end+gaps[j]
    dest=(root/'alternate' if alt else takes)/f'{sec:03}.wav'
    assert end<dur,(sec,end)
    data=np.concatenate(samples)
    # Gentle saturation and a firm consonant band, without the old bass boost.
    args=['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','pipe:0','-af','highpass=f=69,equalizer=f=220:t=q:w=1:g=-1,equalizer=f=2950:t=q:w=1:g=2.4,acompressor=threshold=0.11:ratio=2.3:attack=9:release=110:makeup=1.5,alimiter=limit=.87:latency=1','-c:a','pcm_s16le',str(dest)]
    subprocess.run(args,input=data.astype('<f4').tobytes(),check=True)
    if not alt:dest.with_suffix('.json').write_text(json.dumps(spans,indent=2)+'\n')
    print(sec,'tempo',round(tempo,3),'tail',round(dur-end,2),flush=True)
