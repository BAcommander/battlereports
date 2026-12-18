"""Rebuild both performances independently from the approved takes. No mixed sound input."""
from session import *

def voice_channel(folder):
    parts={}
    for f in sorted(repo.glob('cut??/'+folder+'/*.json')):
        rows=json.loads(f.read_text('utf8'))
        for u,v,text in rows:
            zero=rows[0][0] if int(f.parents[1].name[-2:])<=9 else 0
            parts[text]=(f.with_suffix('.wav'),u-zero,v-zero)
    out=blank()
    total=0
    for a,b,s in lines:
        if s.startswith('['):continue
        f,u,v=parts[s]
        r,x=wavfile.read(f)
        assert x.ndim==1 and x.dtype==np.int16
        y=x[round(u*r):round(v*r)].astype('f')/32768
        if abs(len(y)/r-(v-u))>.03:raise AssertionError((f,u,v,len(y)/r))
        z=resample_poly(y,sr,r)
        # The legacy alternate voice occasionally runs past the caption. Preserve
        # the end consonant with a pitch-neutral stretch, always from the same take.
        if len(z)>count(b-a+.018):
            rate=(len(z)/sr)/(b-a-.016)
            timed=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','pipe:0','-af',f'atempo={rate:.7f}','-f','f32le','pipe:1'],input=z.tobytes()),'<f4')
            z=timed[:count(b-a)]
        assert level(z)>.002
        z=filt(z,78,'highpass')
        z=bell(z,235,.88,-.66 if folder=='voice' else -1.3)
        z=bell(z,2220,.9,1.64)
        z=np.tanh(unit(z)*.241)*.65
        z*=min(db(-17.67 if folder=='voice' else -17.43)/level(z),.755/np.max(abs(z)))
        position(out,a,z,0,0,.004,.023)
        room=filt(z,3600)
        for j,dt in enumerate((.031,.043,.074,.095,.13,.177)):
            position(out,a+dt,room,-25.5-j*1.54,.85*(-1)**j,.006,.026)
        total+=1
    assert total==144
    save('Narrator' if folder=='voice' else 'Alternate',out)
def microphones():
    out=blank()
    def place_mic(a,y,g):
        y=bell(filt(y,85,'highpass'),2350,1.15,2.18)
        z=np.tanh(unit(y)*.24)*.66
        z*=min(db(g)/level(z),.78/np.max(abs(z)))
        position(out,a,z,0,0,.008,.032)
    rides={'ones':[(0,-56),(.17,-56),(.27,0),(6.89,0),(7.15,-80)],
           'hits':[(0,-4),(.48,-4),(.62,-8),(1.26,-8),(1.49,-3),(3.2,-3),(3.34,0)],
           'eight':[(0,0),(.78,0),(.95,-7.7),(1.52,-7.7),(1.71,0)],
           'rise':[(0,0),(1.7,0),(1.78,-4),(2,-4),(2.13,0)]}
    for a,key,g in [(189.526,'hits',-20.9),(241.83,'rise',-18.8),(280.092,'eight',-19.5),(305.83,'ones',-18.4)]:
        y=pcm(repo/f'cut04/shots/{key}.wav')
        env(y[:,None],rides[key])
        place_mic(a,y,g)
    for a,key in [(202.14,'interrupt-0'),(203.88,'interrupt-1'),(342.92,'purge-0'),(544.21,'debrief-0'),(548.48,'debrief-1'),(557.49,'debrief-2')]:
        f=repo/f'cut15/table/{key}.wav'
        y=pcm(f)
        if key=='debrief-2':
            y=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-af','atrim=end=8.17,atempo=.91','-f','f32le','pipe:1']),'<f4')
        place_mic(a,y,-17.9)
    save('Table',out)
if __name__=='__main__':
    microphones()
    for folder in ['voice','alternate']:voice_channel(folder)
