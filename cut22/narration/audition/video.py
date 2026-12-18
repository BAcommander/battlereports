from audition_mix import root,voices,ff,repo,write,sr,np
from PIL import Image,ImageDraw,ImageFont
from scipy.io import wavfile
folder=root
master=repo/'cut22/review/Blood-Angels-vs-Necrons-Cut22.mp4'
if not master.is_file():master=repo/'cut22/review/Review-720p.mp4'
def badge(name,i):
    f=Image.new('RGBA',(258*3,53*3))
    ink=ImageDraw.Draw(f)
    ink.line((0,3*26,45,3*26),fill='#c9a16b',width=3)
    ink.polygon([(69,59),(87,78),(69,97),(51,78)],fill='#c49d62')
    def label(x,y,t,font,pt,col):
        ink.text((x*3,y*3),t,font=ImageFont.truetype('C:/Windows/Fonts/'+font+'.ttf',3*pt),anchor='lm',fill=col)
    label(37,27,'0'+str(i+1),'consolab',21,'#d7bb87')
    label(74,27,name.upper(),'georgiab',23,'#f6ead0')
    f.resize((258,53),Image.Resampling.LANCZOS).save(root/(name+'.png'))
for i,name in enumerate(voices):
    badge(name,i)
video=root/'picture.mp4'
ff('-t',13,'-i',master,'-map','0:v:0','-an','-map_chapters',-1,'-vf','scale=1280:720:flags=lanczos,setsar=1','-frames:v',312,'-c:v','libx264','-preset','veryfast','-crf',15,'-pix_fmt','yuv420p','-movflags','+faststart',video)
ff('-i',video,'-i',root/'Sawyer-Dark.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',folder/'Sawyer-Dark.mp4')
wav=root/'compare.wav'
write(wav,np.concatenate([wavfile.read(root/(name+'-Dark.wav'))[1].astype('f')/32768 for name in voices]))
marks=root/'markers.txt'
marks.write_text(';FFMETADATA1\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={n*13000}\nEND={(n+1)*13000}\ntitle={v}\n' for n,v in enumerate(voices)))
inputs=[]
for name in voices:inputs+=['-i',root/(name+'.png')]
graph=''.join(f'[{n}:v][{3+n}:v]overlay=x=22:y=660:format=auto,format=yuv420p[o{n}];' for n in range(3))+'[o0][o1][o2]concat=n=3:v=1:a=0[o]'
ff('-i',video,'-i',video,'-i',video,*inputs,'-i',wav,'-i',marks,'-filter_complex',graph,'-map','[o]','-map','6:a','-map_chapters',7,'-c:v','libx264','-crf',16,'-preset','veryfast','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',folder/'Voice-Audition.mp4')
ff('-i',folder/'Voice-Audition.mp4','-vf',r'select=eq(n\,80)+eq(n\,509)+eq(n\,875),scale=760:-2,tile=1x3','-frames:v',1,'-q:v',2,root/'proof.jpg')
