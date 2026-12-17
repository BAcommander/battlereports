"""Render both Cut 08 narrators to identical windows. Preserve recorded table and radio slots."""
from pathlib import Path
import sys, json, hashlib, subprocess, re, os
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent))
from cut07 import timeline as old
sr=24000
cache=root.parent/'work/cut08/speech'
cache.mkdir(exist_ok=True,parents=True)
engine=Kokoro(str(root.parent/'work/kokoro.onnx'),str(root.parent/'work/voices.bin'))
phon={'Necrons':'Neckrons','Necron':'Neckron','Ballistus':'ballista','Ophydian':'Oh fidian','Ophydians':'Oh fidians','Nekrosor':'Neck ro sore','Szeras':'Zeh rass','Plasmancer':'Plaz mancer','Reanimator':'Re animator','ATV':'A.T.V.','Thunderstrike':'Thunder Strike','Inceptors':'In ceptors','Nightbringer':'Night Bringer','BA':'B. A.'}
def process(audio,filt):
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','pipe:0','-af',filt,'-f','f32le','pipe:1'],input=audio.astype('<f4').tobytes()),'<f4')
def say(words,blend,available):
    script=re.sub(r'\b\w+\b',lambda m:phon.get(m[0],m[0]),words.replace('C’tan','Catan'))
    ipa=engine.tokenizer.phonemize(script,"en-gb")
    ipa=ipa.replace("bɐlˈɪstə","bəlˈɪstəs").replace("kˈatən","ktˈan")
    f=cache/(hashlib.sha256((ipa+str(blend)).encode()).hexdigest()+'.wav')
    if not f.exists():
        style=sum(engine.get_voice_style(n)*w for n,w in zip(blend,[.65,.23,.12]))
        y,rate=engine.create(ipa,is_phonemes=True,voice=style,speed=1.07,lang='en-gb')
        assert rate==sr
        wavfile.write(f,sr,y)
    y=wavfile.read(f)[1]
    idx=np.flatnonzero(abs(y)>.002)
    y=resample_poly(y[max(0,idx[0]-440):idx[-1]+750],106,100)
    pace=max(.955,len(y)/(sr*(available-.06)))
    if pace>1.21:print('Fast',round(pace,2),words,flush=True)
    y=process(y,f'atempo={pace:.5f}')
    if len(y)>int(sr*available):y=resample_poly(y,1000,1000+int(1000*(len(y)/(sr*available)-1))+2)
    return y*.105/np.sqrt(np.mean(y*y))
cues=[(float(line.split()[0]),line.split(' ',1)[1]) for line in (root/'lines.txt').read_text(encoding='utf8').splitlines() if line and not line.startswith('#')]
male='--male' in sys.argv
folder='alternate' if male else 'voice'
style=['bm_george','bm_daniel','am_fenrir'] if male else ['bf_lily','bf_alice','af_nicole']
radio={'@wrath':('None shall stand!',1.48),'@gold':('On wings of fire!',1.67)}
if not male:
    for k,(line,d) in radio.items():
        y=say(line,['bm_daniel','am_fenrir','bm_george'] if k=='@wrath' else ['bm_george','am_fenrir','am_michael'],d-.08)
        wavfile.write(root/'voice'/(k[1:]+'.wav'),sr,(np.clip(y,-1,1)*32767).astype('<i2'))
for r in old.rows:
    sec=r['sec']
    if '--trim' in sys.argv and sec not in (133,381):continue
    if sec not in (133,146,159,197,277,291,331,381,393,442,480,510):continue
    if sec==442:r["end"]=461
    if sec>=455:
        sec+=6
        r["end"]+=6
    if sec==516:r["end"]=539
    selected=[(t,s) for t,s in cues if sec<=t<r['end']]
    start=selected[0][0]
    dry=np.zeros(round((r['end']-start)*sr),'f')
    spans=[]
    for (t,line),(nxt,_) in zip(selected,selected[1:]+[(r['end'],'')]):
        room=nxt-t-.15
        if line.startswith('@'):
            if line in radio:length=radio[line][1]
            else:
                a,b=old.slots[line]
                assert abs(a-t)<.001 or line=='@forward'
                length=b-a
            assert length<=nxt-t
        else:
            y=say(line,style,room)
            i=round((t-start)*sr)
            dry[i:i+len(y)]=y
            length=len(y)/sr
        spans.append([round(t-sec,3),round(t-sec+length,3),line])
    dest=root/f'{folder}/{sec:03}.wav'
    audio=process(dry,'highpass=f=69,equalizer=f=220:t=q:w=1:g=-1,equalizer=f=2950:t=q:w=1:g=2.4,acompressor=threshold=0.11:ratio=2.3:attack=9:release=110:makeup=1.5,alimiter=limit=.87:latency=1')
    wavfile.write(dest,sr,(audio*32767).astype('<i2'))
    dest.with_suffix('.json').write_text(json.dumps(spans,indent=2)+'\n')
    print(folder,sec,flush=True)
