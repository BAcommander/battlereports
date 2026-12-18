"""Local Kokoro only. Cache natural performances before fitting them to picture."""
from script23 import *
import onnxruntime as ort,hashlib,re,numpy as np
from scipy.io import wavfile
from kokoro_onnx import Kokoro
from functools import lru_cache
@lru_cache(None)
def engine():
    cfg=ort.SessionOptions()
    cfg.intra_op_num_threads=5
    cfg.inter_op_num_threads=1
    session=ort.InferenceSession(str(repo/'work/kokoro.onnx'),sess_options=cfg,providers=['CPUExecutionProvider'])
    return Kokoro.from_session(session,str(repo/'work/voices.bin'))
phon={'Necrons':'Neckrons','Necron':'Neckron','Ballistus':'ballista','Ophydian':'Oh fidian','Ophydians':'Oh fidians','Nekrosor':'Neck ro sore','Szeras':'Zeh rass','Plasmancer':'Plaz mancer','Reanimator':'Re animator','Thunderstrike':'Thunder Strike','Inceptors':'In ceptors','Nightbringer':'Night Bringer','BA':'B. A.','CP':'C P','Sanguinius':'Sang gwinius','Johns':"John's"}
def ipa_for(r):
    line=r['text'].strip().replace('C’tan','Catan').replace('9" charge','nine-inch charge').replace(' & ',' and ').replace('Turn 2:','Turn two.').replace('  ',' ')
    script=re.sub(r'\b\w+\b',lambda m:phon.get(m[0],m[0]),line)
    ipa=engine().tokenizer.phonemize(script,"en-gb")
    ipa=ipa.replace("bɐlˈɪstə","bəlˈɪstəs").replace("kˈatən","ktˈan")
    if r['id']=='N001':ipa=engine().tokenizer.phonemize('Even the sons of','en-gb')+' sæŋɡwˈɪniəs…'
    return ipa
styles={'voice':['bm_george','bm_daniel','am_fenrir'],'alternate':['bf_lily','bf_alice','af_nicole']}
def run(folder):
    directory=work/folder
    directory.mkdir(exist_ok=True)
    pool=work/'speech'
    pool.mkdir(exist_ok=True)
    blend=styles[folder]
    style=sum(engine().get_voice_style(n)*w for n,w in zip(blend,[.65,.23,.12]))
    p={}
    for r in narr:
        k=r['id']
        ipa=ipa_for(r)
        stem=hashlib.sha256((ipa+str(blend)).encode()).hexdigest()+'.wav'
        f=pool/stem
        if not f.exists():
            # Previous local takes use the same blend, IPA and engine speed.
            prev=list((repo/'work').glob('cut??/speech/'+stem))
            if prev: f=prev[0]
            else:
                y,rate=engine().create(ipa,is_phonemes=True,voice=style,speed=1.07,lang='en-gb')
                assert rate==24000
                wavfile.write(f,rate,y)
        rate,y=wavfile.read(f)
        assert y.dtype==np.float32 and rate==24000
        idx=np.flatnonzero(abs(y)>.002)
        y=y[max(0,idx[0]-450):idx[-1]+1100].copy()
        assert len(y)>2400
        wavfile.write(directory/(k+'.wav'),rate,y)
        p[k]=[round(len(y)/rate,5),ipa,r['text']]
        if int(k[1:])%10==0:print(folder,k,flush=True)
    dump(work/(folder+'.json'),p)
if __name__=='__main__':run(sys.argv[1])
