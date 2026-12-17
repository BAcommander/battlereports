"""Compare the same events, plus the new scenes paired with the passages they explain."""
import reel as E
from render import *
work,out,stem=E.paths(17)
scenes=[
 (59,65,'First move','The armies deploy twenty seconds earlier. The first move begins inside a minute.'),
 (84,90,'The landing lane','The open space beyond the ATV is marked before the Nightbringer arrives.'),
 (192,198,'The interrupt','Hear the decision at the table with the Nightbringer on three wounds.'),
 (247,253,'The firing line','The central Immortals have recovered. The first bike squad is in their sights.'),
 (332.75,346,'First Purge','The table confirms the first kill on John’s turn. Each scoring card has its own line.'),
 (469,475,'Two ways in','The agreed finish starts with the bikes on one edge and room for the Inceptors opposite.'),
 (504.25,511,'The final margin','The last four points for Burden of Trust settle the margin at six.'),
 (534,544,'The alternative landing','John and Andrew discuss the corner. The centre marker shows a hypothetical landing.')]
reference=[59,98,204,249,331,457,489.25,519]
assert sum(b-a for a,b,*_ in scenes)==60
def plate(i,start,title,description):
    surf=surface()
    c=legacy.c=art.c
    c.clear(col('080d10'))
    glow(213,6,653,'882422',.26)
    glow(1682,871,694,'126657',.14)
    txt('BA COMMANDER    /    EDIT REVIEW',41,66,25,A,'bold',1,-1,1190,5)
    txt('CUT 17   '+tc(int(start))[3:],1877,66,27,A,'mono',1,1,482,3)
    txt(title,39,161,67,F,'serif',1,-1,1800)
    for x,name,color in [(36,'CUT 14',grey),(972,'CUT 17',A)]:
        txt(name,x+2,237,32,color,'bold',1,-1,470,4)
        line(x+187,225,x+912,225,color,.62,1.6)
        corners(x-2,264,916,518)
    txt(description,960,882,36,F,'sans',1,0,1824)
    rule(39,936,1842)
    txt('AUDIO   /   CUT 17',41,1013,25,A,'bold',1,-1,721,4)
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
