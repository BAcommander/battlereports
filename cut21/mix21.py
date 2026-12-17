"""Replace music from the ground up, retaining only dialogue and selected sync effects."""
import plan21 as P
from plan21 import Q,shift,repo,root,work
import sound20
from soundtrack import audio,place,sr,wavfile,resample_poly,np,subprocess,clean,scale
audio.size=sr*P.duration
def read(cut,file):
    rate,x=wavfile.read(repo/f'work/cut{cut}/{file}.wav',mmap=True)
    assert rate==sr
    return x.astype('f')/32768
def cut(buf,a,b):return buf[round(a*sr):round(b*sr)]
def music():
    out=np.zeros((audio.size,2),'f')
    cues=[
      (0,13.6,'Five Armies',117.9,-22,.02,1.5),
      (12.1,94,'The Descent',8,-24,1.5,3.8),
      (90.7,175,'Clash Defiant',45,-24.8,3,2.8),
      (172.7,231.6,'Volatile Reaction',13,-24,1.85,2.4),
      (229.15,313.04,'The Descent',101,-24.2,2.45,1.3),
      (314.64,420,'Clash Defiant',173,-24,2.2,3),
      (416.9,537,'Five Armies',34.7,-23.6,2.8,4.5),
      (534.7,569.5,'Clash Defiant',5,-28,2.3,3.1),
      (566.6,599,'The Descent',159.1,-23.6,2.9,2.1)]
    for a,b,name,ss,db,attack,release in cues:
        cmd=['ffmpeg','-v','error','-ss',str(ss),'-t',str(b-a),'-i',str(root/'music'/(name+'.mp3')),
             '-af','highpass=f=42,equalizer=f=2000:t=q:w=0.72:g=-3,acompressor=threshold=0.14:ratio=2:attack=20:release=260','-ac','2','-ar','48000','-f','f32le','-']
        x=np.frombuffer(subprocess.check_output(cmd),'<f4').reshape(-1,2)
        assert len(x)>sr*(b-a-.08),name
        place(out,a,scale(x,db,.63),0,attack,release)
    # Extra space for the men at the table and the radio calls. Crescendos in pauses.
    env=np.ones(P.duration*100,'f')*1.17
    for a,b,line in P.labels():
        gain=.53 if line.startswith(('[TABLE]','[JOHN]','[ANDREW]')) else .67 if line.startswith('[') else .83
        v=env[max(0,int(a*100)-6):int(b*100)+8]
        np.minimum(v,gain,out=v)
    for a,b in [(5.2,6.25),(32.78,33.16),(312.5,313.76),(519.9,521.12),(596.62,599)]:
        env[int(a*100):int(b*100)]=1.48
    env=audio.uniform_filter1d(env,26)
    out*=env.repeat(480)[:,None]
    return out
def common(bed):
    out=music()
    # Voice segments live on the inherited shared effects print. No old underscore between cues.
    windows=[]
    for a,b,s in Q.labels():
        if not s.startswith('[') or not P.keep(a,b):continue
        if windows and a-windows[-1][1]<.42:windows[-1][1]=b
        else:windows.append([a,b])
    for a,b in windows:
        extra=.052 if b<303 or b>304 else .015
        place(out,shift(a)-.05,cut(bed,a-.05,b+extra),0,.038,extra*.84)
    prior=read(14,'backing-print')
    for a,b,s,t in P.radio:
        place(out,a-.04,cut(prior,t-.04,t+b-a+.082),0,.03,.07)
    for a,b,s,t in P.relocated:
        place(out,shift(a)-.032,cut(bed,t-.032,t+b-a+.07),0,.02,.055)
    for a,b,db in [(72.49,78.93,1.5),(97.15,101.49,-1.8),(110,111.86,-2),
                   (112.75,115.16,-2),(125.23,129.76,-1),(134.72,138,-1),
                   (143.87,146.22,-3),(155,157.88,-2),(164.21,170.17,-.5),
                   (171.23,175.11,-2),(198.34,204.2,-1.8),(209,213.53,-2),
                   (257.36,262.1,-1),(275.69,280.64,-2),(303.51,307.07,.3),
                   (316.18,322.2,-1),(324.9,327.45,-2),(329.32,331.88,-2),
                   (353.47,356.82,-1),(366,369.39,-3),(372.6,375.8,-.8),
                   (382.2,387,-1),(389.17,392.44,-.8),(410.7,413.61,-2),
                   (443,448.71,-2),(477.5,480.17,-2)]:
        if a==316.18:a=317.87
        place(out,shift(a),cut(bed,a,b)*audio.db(db),0,.115,.19)
    for a,name,db,pan in [(321.72,'veteran',-21,.28),(392.29,'guard',-22.4,-.25)]:
        r,y=wavfile.read(root/f'music/{name}.wav');assert r==sr
        place(out,shift(a),scale(y.astype('f')/32768,db,.57),pan,.025,.11)
    return out
def speech(k,voice):
    rate,y=wavfile.read(root/f'{voice}/{k}.wav')
    dry=resample_poly(y.astype('f')/32768,2,1)
    low=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','pipe:0','-af','rubberband=pitch='+('.848' if voice=='voice' else '.816')+':formant=shifted:pitchq=quality,lowpass=f=1480,highpass=f=76','-f','f32le','pipe:1'],input=dry.tobytes()),'<f4')
    dry[:len(low)]+=.094*np.tanh(3.1*low[:len(dry)])
    return np.tanh(dry*1.83)*.68
def render():
    bed=read(20,'backing')
    backing=common(bed)
    for file,voice in [('backing',None),('master','voice'),('male','alternate')]:
        out=backing.copy()
        if voice:
            existing=read(20,file)-bed
            # Work against the backed-up performance. Slice by sentence, never under a replacement.
            for a,b,s in Q.labels():
                if s.startswith('[') or not P.keep(a,b):continue
                place(out,shift(a)-.04,cut(existing,a-.04,b+.064),0,.026,.05)
            for k,(a,b,seq) in P.edits.items():
                y=speech(k,voice)
                place(out,a,y,0,.01,.05)
                for j,dt in enumerate([.031,.044,.076,.097,.131,.178]):
                    place(out,a+dt,y*(.065*.86**j),(-1)**j*.98)
            del existing
        wavfile.write(work/(file+'.wav'),sr,audio.tail(out,1.015))
        print(file,flush=True)
if __name__=='__main__':render()
