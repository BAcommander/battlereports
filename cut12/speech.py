"""Use the established narrator blend and pronunciation dictionary."""
from edit import *
from pathlib import Path
# Load the common definitions, excluding the old scene loop.
source=(repo/'cut09/narrate.py').read_text(encoding='utf8')
exec(compile(source.split('cues=[')[0].replace("work/cut09/speech","work/cut12/speech"),'speech-tools','exec'))
for folder,style in [('voice',['bf_lily','bf_alice','af_nicole']),('alternate',['bm_george','bm_daniel','am_fenrir'])]:
    (root/folder).mkdir(exist_ok=True)
    for k,(length,_,_,lines) in inserts.items():
        if '--final' in sys.argv:
            if k!=406:continue
            lines=final_lines
        dry=np.zeros(length*sr,'f')
        spans=[]
        for (a,words),(b,_) in zip(lines,lines[1:]+[(length,'')]):
            y=say(words,style,b-a-.16)
            i=round(a*sr)
            dry[i:i+len(y)]=y
            spans.append([a,round(a+len(y)/sr,3),words])
        target=(repo/'cut14' if '--final' in sys.argv else root)/folder/f'{k:03}.wav'
        target.parent.mkdir(exist_ok=True,parents=True)
        audio=process(dry,'highpass=f=69,equalizer=f=220:t=q:w=1:g=-1,equalizer=f=2950:t=q:w=1:g=2.4,acompressor=threshold=0.11:ratio=2.3:attack=9:release=110:makeup=1.5,alimiter=limit=.87:latency=1')
        wavfile.write(target,sr,(audio*32767).astype('<i2'))
        target.with_suffix('.json').write_text(json.dumps(spans,indent=2)+'\n')
        print(folder,k,spans,flush=True)
