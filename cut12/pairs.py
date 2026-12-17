"""Compare the same events, plus the new scenes paired with the passages they explain."""
import edit as E
from render import *
work,out,stem=E.paths(14)
scenes=[
 (0,6,'The first six seconds','The opening now previews the landing gap before the armies are introduced.'),
 (145,153,'Two charges','The same attack, with staggered movement, larger labels and a turn indicator.'),
 (191.5,198.5,'Nine hammers','The tray fills more of the screen. Rings mark the six retained hits on the call.'),
 (245,252,'Reanimation','Watch the returning Immortals and the camera move into the central ruins.'),
 (372,377,'Caught in the open','The new angle keeps the shooters and their targets in view.'),
 (412,424,'The turnaround','The right side adds a breakdown of the twenty-one points scored in a single turn.'),
 (473,480,'A possible tie','The new sequence shows how four pending points would leave the scores level.'),
 (511,519,'A different screen','Compare the reconstructed position with a hypothetical alternative for the ATV.')]
reference=[0,139,185.5,239,366,394,448,478]
assert sum(b-a for a,b,*_ in scenes)==60
def plate(i,start,title,description):
    surf=surface()
    c=legacy.c=art.c
    c.clear(col('080d10'))
    glow(213,6,653,'882422',.26)
    glow(1682,871,694,'126657',.14)
    txt('BA COMMANDER    /    EDIT REVIEW',41,66,25,A,'bold',1,-1,1190,5)
    txt('CUT 14   '+tc(int(start))[3:],1877,66,27,A,'mono',1,1,482,3)
    txt(title,39,161,67,F,'serif',1,-1,1800)
    for x,name,color in [(36,'CUT 11',grey),(972,'CUT 14',A)]:
        txt(name,x+2,237,32,color,'bold',1,-1,470,4)
        line(x+187,225,x+912,225,color,.62,1.6)
        corners(x-2,264,916,518)
    txt(description,960,882,36,F,'sans',1,0,1824)
    rule(39,936,1842)
    txt('AUDIO   /   CUT 14',41,1013,25,A,'bold',1,-1,721,4)
    txt(f'{i+1:02}   /   08',1878,1013,26,A,'mono',1,1,310,2)
    for j in range(8):
        gem(960+48*(j-3.5),1002,11,A,1 if i==j else .42,0 if i==j else 2)
    dest=work/f'plate{i}.png'
    surf.makeImageSnapshot().save(str(dest),sk.kPNG)
    return dest
def render(i,a,b,title,note):
    pic=plate(i,a,title,note)
    cmd=['ffmpeg','-v','error','-y','-filter_complex_threads','3']
    for d in (E.old,out):
        cmd+=['-threads','2','-ss',str(reference[i] if d==E.old else a),'-t',str(b-a),'-i',str(d/('Blood-Angels-vs-Necrons-'+d.parent.name.capitalize()+'.mp4'))]
    dur=b-a
    vf=('''[0:v]scale=912:514:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[old];'''
        '''[1:v]scale=912:514:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[new];'''
        '''[2:v][old]overlay=36:266:shortest=1[left];[left][new]overlay=972:266:shortest=1,format=yuv420p[v];'''
        f'''[1:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={dur-.06}:d=0.06[a]''')
    fn=work/f'pair{i}.mkv'
    subprocess.run(cmd+['-loop','1','-framerate','24','-i',str(pic),'-filter_complex',vf,
        '-map','[v]','-map','[a]','-t',str(dur),'-c:v','libx264','-threads','6','-preset','veryfast',
        '-crf','16','-c:a','pcm_s16le',str(fn)],check=True)
    return fn.name
if __name__=='__main__':
    files=[]; meta=[';FFMETADATA1']; cursor=0
    for i,row in enumerate(scenes):
        filename=render(i,*row)
        files.append('file '+filename)
        end=cursor+int((row[1]-row[0])*1000)
        meta.extend(['[CHAPTER]','TIMEBASE=1/1000',f'START={cursor}',f'END={end}',f'title={row[2]}'])
        cursor=end
        print(row[2],flush=True)
    (work/'pairs.txt').write_text('\n'.join(files)+'\n')
    (work/'reel.txt').write_text('\n'.join(meta)+'\n',encoding='utf8')
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(work/'pairs.txt'),
        '-i',str(work/'reel.txt'),'-map','0:v','-map','0:a','-map_chapters','1','-c:v','copy','-c:a','aac',
        '-b:a','192k','-t','60','-movflags','+faststart',str(out/'Highlights.mp4')],check=True)
