from timeline import root,work
from subprocess import run
for name,vf in [('models','null'),('tray','eq=contrast=1.09:brightness=0.025,unsharp=5:5:0.86:3:3:0')]:
    folder=work/name
    folder.mkdir(exist_ok=True)
    run(['ffmpeg','-v','error','-y','-i',str(root/'shots'/(name+'.mp4')),'-vf',vf,'-q:v','1','-start_number','0',str(folder/('%03d.'+('png' if name=='tray' else 'jpg')))],check=True)
