"""Estimate the shared mix using the two recorded narrations and their known dry stems."""
from audio import *
from scipy.signal import correlate
work.mkdir(parents=True,exist_ok=True)
for folder,source in [('voice','Review-720p.mp4'),('alternate','Male-narration.m4a')]:
    audio=work/(folder+'.raw')
    if not audio.exists():
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(old.out/source),'-vn','-ar','48000','-ac','2','-f','f32le',str(audio)],check=True)
    file=work/(folder+'.npy')
    if not file.exists():np.save(file,narrator(folder,old))
    track=np.memmap(audio,mode='r',dtype='f').reshape(-1,2)[:size]
    speech=np.load(file,mmap_mode='r')
    for i in (1,120,315,475):
        x,y=track[i*sr:i*sr+96000,0],speech[i*sr:i*sr+96000,0]
        print(folder,i,np.argmax(correlate(x,y))-len(y)+1,np.corrcoef(x,y)[0,1],np.std(x-y*.945),np.std(x),flush=True)
