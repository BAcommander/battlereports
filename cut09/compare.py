"""60 seconds of synchronised Cut 08 / Cut 11 pairs. Audio follows Cut 11."""
import subprocess
from timeline import *
from cut06.render import *
assert version==11
scenes=[
 (140.75,148.75,'Two charges, one intervention','Follow the Destroyers to the ATV, then watch the portrait when the Chaplain speaks.'),
 (165.75,172,'The Guard advance','The camera follows the Guard down the left. Their portrait lights up for the radio call.'),
 (185.25,192.5,'Nine thunder hammers','The dice stay in the tray. The six hits light up when John calls them.'),
 (291.75,300.25,'The last saves','Listen for the two throws, the verdict and the pause before the shard bursts.'),
 (330.75,337.5,'A move on the left','The Land Speeder gets its own shot before Andrew spends a command point.'),
 (380.5,393,'How Andrew goes thirteen ahead','Engage and No Prisoners take Andrew to 66. Forward Position makes it 71–58.'),
 (455,465.75,'Three objectives, six points','The third objective depends on the last Destroyer falling. The primary cap limits the reward.')]
assert sum(b-a for a,b,*_ in scenes)==60
def plate(i,start,title,description):
    surf=surface()
    c=legacy.c=art.c
    c.clear(col('080d10'))
    glow(213,6,653,'882422',.26)
    glow(1682,871,694,'126657',.14)
    txt('BA COMMANDER    /    EDIT REVIEW',41,66,25,A,'bold',1,-1,1190,5)
    txt('FILM   '+tc(int(start))[3:],1877,66,27,A,'mono',1,1,482,3)
    txt(title,39,161,67,F,'serif',1,-1,1800)
    for x,name,color in [(36,'CUT 08',grey),(972,'CUT 11',A)]:
        txt(name,x+2,237,32,color,'bold',1,-1,470,4)
        line(x+187,225,x+912,225,color,.62,1.6)
        corners(x-2,264,916,518)
    txt(description,960,882,36,F,'sans',1,0,1824)
    rule(39,936,1842)
    txt('AUDIO   /   CUT 11',41,1013,25,A,'bold',1,-1,721,4)
    txt(f'{i+1:02}   /   07',1878,1013,26,A,'mono',1,1,310,2)
    for j in range(7):
        gem(960+48*(j-3),1002,11,A,1 if i==j else .42,0 if i==j else 2)
    dest=work/f'plate{i}.png'
    surf.makeImageSnapshot().save(str(dest),sk.kPNG)
    return dest
def render(i,a,b,title,note):
    pic=plate(i,a,title,note)
    cmd=['ffmpeg','-v','error','-y','-filter_complex_threads','3']
    for d in (v8.out,out):
        cmd+=['-threads','2','-ss',str(a),'-t',str(b-a),'-i',str(d/('Blood-Angels-vs-Necrons-'+d.parent.name.capitalize()+'.mp4'))]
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
