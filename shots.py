import subprocess as sp,imageio_ffmpeg as ff,sys,io
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
def shot(t):
 data=sp.check_output([ff.get_ffmpeg_exe(),"-loglevel","error","-ss",str(t),"-threads","2","-i","work/battle.mp4","-frames:v","1","-f","image2pipe","-c:v","png","-"])
 im=Image.open(io.BytesIO(data)).convert("RGB")
 im.save(f"work/{t}.jpg",quality=96)
 ImageDraw.Draw(im).text((10,10),str(t),fill="yellow",stroke_width=2,stroke_fill="black",font_size=22)
 return im
ts=list(map(int,sys.argv[2:]))
out=Image.new("RGB",(1280,360*((len(ts)+1)//2)))
with ThreadPoolExecutor(6) as pool:
 for i,im in enumerate(pool.map(shot,ts)):out.paste(im,((i%2)*640,(i//2)*360))
out.save("work/"+sys.argv[1]+".jpg",quality=93)
