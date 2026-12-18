"""Run the approved same-game radio windows through the cached Vocal FT model."""
from session import *
from radio22 import source
from scipy.signal import stft,istft
import hashlib,onnxruntime as ort
model=w22/'Voc_FT.onnx'
assert hashlib.sha256(model.read_bytes()).hexdigest()=='534b2070fcc7df514b13ef660dc8cbb328679c2374d04354a5c42bb14ecce111'
so=ort.SessionOptions()
so.intra_op_num_threads=6
net=ort.InferenceSession(str(model),so,providers=['CPUExecutionProvider'])
def separate(y):
    # Two polarities, one centred 255-hop window, 44.1 kHz.
    nfft=7680
    extent=255*1024
    x=resample_poly(y.T,147,160,axis=-1)
    pad=(extent-x.shape[1])//2
    x=np.pad(x,((0,0),(pad,extent-x.shape[1]-pad)))
    z=stft(x,44100,nperseg=nfft,noverlap=nfft-1024,boundary='even')[2]*3840
    spec=np.stack([z.real,z.imag],axis=1).reshape(1,4,-1,256)[:,:,:3072,:].copy()
    spec[:,:,:3]=0
    batch=np.concatenate((spec,-spec))
    h=net.run(None,{'input':batch})[0]
    R=(h[0]-h[1])*.5
    z[:]=0
    z[:,:3072]=R[0::2]+1j*R[1::2]
    v=istft(z/3840,44100,nperseg=nfft,noverlap=nfft-1024)[1]
    return resample_poly(v[:,pad:extent-pad].T,160,147,axis=0)[:len(y)]
if __name__=='__main__':
    backing={14:repo/'work/cut14/backing-print.wav',20:repo/'work/cut20/backing.wav'}
    old={i:wavfile.read(src,mmap=True)[1] for i,src in backing.items()}
    clips=[]
    for i,(a,b,label) in enumerate(radio):
        if a in (150.74,166.58,521.25):continue
        origin,start=source(a)
        pad=.58
        x=portion(old[origin],start-pad,start+(b-a)+pad).astype('f')/32768
        z=separate(x)
        wavfile.write(w22/f'vox{i:02}.wav',sr,z)
        c=portion(z,pad-.035,pad+b-a+.07)
        clips.append(gate(unit(c),.019,.055)*.128)
        print(i,round(float(level(c)),4),label,flush=True)
    write(w22/'isolated.wav',np.concatenate(clips))
