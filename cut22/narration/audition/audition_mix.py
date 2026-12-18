"""Cut 22 opening audition. Local files only, never calls the speech service."""
import sys,subprocess,json,hashlib,os,re
from pathlib import Path
archive=Path(__file__).resolve().parent
repo=archive.parents[2]
root=repo/'work/sawyer/audition'
root.mkdir(parents=True,exist_ok=True)
os.environ["PATH"]=str(repo/"work")+os.pathsep+os.environ["PATH"]
sys.path.insert(0,str(repo/'cut22'))
from session import count,load_track,sr,level,gate,position,unit,db,bell,filt,limit,write,np
duration=13
size=count(duration)
voices=['Sawyer','Eldrin','Wyatt']
# All boundaries fall in silence. Keep the complete consonants around each pause.
edits={'Sawyer':[0,2.50,5.12,7.42,11.20],'Eldrin':[0,2.84,5.45,7.79,11.76],'Wyatt':[0,2.56,4.98,7.28,11.04]}
script=json.loads((archive/'lines.json').read_text(encoding="utf-8"))[0]['lines']
def ff(*args,raw=None):
    return subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*map(str,args)],input=raw,capture_output=True,check=True).stdout
def meter(y):
    response=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar','48000','-ac','2','-i','pipe:','-af','ebur128=peak=true','-f','null','-'],input=y.astype('<f4').tobytes(),capture_output=True,check=True).stderr.decode()
    return float(re.findall(r'I:\s+([\-0-9.]+) LUFS',response)[-1])
def track(k):
    x=load_track(k)[:size]
    return x.astype('f')/32768 if x.dtype==np.int16 else x.copy()
def make(name,dark,ref):
    info=json.loads((archive/(name+'.json')).read_text(encoding="utf-8"))
    assert info['text']==' '.join(row[2] for row in script)
    audio=(archive/(name+'.mp3')).read_bytes()
    assert hashlib.sha256(audio).hexdigest()==info['sha256']
    src=np.frombuffer(ff('-i','pipe:0','-ar',sr,'-ac',1,'-f','f32le','pipe:1',raw=audio),'<f4')
    bus=np.zeros((size,2),'f')
    for n,((a,b,t),lo,hi) in enumerate(zip(script,edits[name],edits[name][1:])):
        z=src[count(lo):count(hi)].copy()
        idx=np.flatnonzero(abs(z)>.0021)
        z=z[max(0,idx[0]-count(.021)):idx[-1]+count(.046)]
        z=filt(z,70,'highpass')
        # Pitch down only the optional alternate mix. Allow the read to slow naturally.
        if dark:
            z=np.frombuffer(ff('-f','f32le','-ar',sr,'-ac',1,'-i','pipe:0','-af','asetrate=44900,aresample=48000','-f','f32le','pipe:1',raw=z.tobytes()),'<f4').copy()
            core=filt(filt(unit(z),95,'highpass'),1470)
            z=unit(z)+.17*filt(np.tanh(core*3.7),3800)
            z=bell(bell(z,155,.75,1.55),435,.81,-1.35)
        z=bell(z,2220,.9,1.64)
        z=np.tanh(unit(z)*.241)*.65
        z*=min(db(-17.67)/level(z),.755/np.max(abs(z)))
        # Preserve the two title cues and keep the attack clear of the score hit.
        start=min(a,[2.93,5.27,9.23,12.83][n]-len(z)/sr)
        assert start>=0 and start>= (end+.035 if n else .03),(name,start,n)
        end=start+len(z)/sr
        position(bus,start,z,0,0,.003,.019)
        room=filt(z,3600)
        for j,dt in enumerate((.031,.043,.074,.095,.13,.177)):
            position(bus,start+dt,room,(-24 if dark else -25.5)-j*1.54,.85*(-1)**j,.006,.026)
    bus*=db(ref-meter(bus))
    return bus
def main():
    common=sum(track(k) for k in ('Music','Effects','Radio','Table'))
    current=track('Narrator')
    ref=meter(current)
    for name in voices+['Original']:
        for mode in (['Mix','Dark'] if name!='Original' else ['Mix']):
            bus=make(name,mode=='Dark',ref) if name!='Original' else current.copy()
            if mode=='Mix':
                write(root/(name+'-Solo.wav'),gate(bus.copy(),.004,.065))
            y=limit(.98*np.tanh(filt(common+bus,25,'highpass')*1.07),.698)
            gate(y,.005,.148)
            assert np.isfinite(y).all()
            print(name,mode,'VO',meter(bus),'mix',meter(y),'peak',round(float(abs(y).max()),3))
            write(root/(name+'-'+mode+'.wav'),y)
    for f in root.glob('*-*.wav'):
        ff('-i',f,'-c:a','libmp3lame','-b:a','224k',f.with_suffix('.mp3'))
if __name__=='__main__':main()
