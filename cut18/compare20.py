"""Compare the same events, plus the new scenes paired with the passages they explain."""
import sequence20 as E
from render import *
work,out,stem=E.paths(20)
scenes=[
 (198,207,'The interrupt','Two command points buy a chance to strike. Watch the Veterans fall from five to two.'),
 (207,210.5,'Across the table','Follow the change of focus to Immortals I on the left flank.'),
 (247,253,'A full firing line','The narrator connects the surviving Immortals in the centre to the danger facing the bikes.'),
 (478,488,'Two scoring cards','Track Beacon and Outflank as each edge scores five points.'),
 (495,505,'Three objectives','The conditional home objective and the cap are shown on the same board.'),
 (505,511,'The winning margin','Four points for Burden of Trust settle the final score.'),
 (534,544,'The other landing','Compare the corner and the proposed centre as the players talk it through.'),
 (573.25,578.75,'Your call','The two positions return for the closing question.')]
reference=[s[0] for s in scenes]
assert sum(b-a for a,b,*_ in scenes)==60
def plate(i,start,title,description):
    surf=surface()
    c=legacy.c=art.c
    c.clear(col('080d10'))
    glow(213,6,653,'882422',.26)
    glow(1682,871,694,'126657',.14)
    txt('BA COMMANDER    /    EDIT REVIEW',41,66,25,A,'bold',1,-1,1190,5)
    txt('CUT 20   '+tc(int(start))[3:],1877,66,27,A,'mono',1,1,482,3)
    txt(title,39,161,67,F,'serif',1,-1,1800)
    for x,name,color in [(36,'CUT 17',grey),(972,'CUT 20',A)]:
        txt(name,x+2,237,32,color,'bold',1,-1,470,4)
        line(x+187,225,x+912,225,color,.62,1.6)
        corners(x-2,264,916,518)
    txt(description,960,882,36,F,'sans',1,0,1824)
    rule(39,936,1842)
    txt('AUDIO   /   CUT 20',41,1013,25,A,'bold',1,-1,721,4)
    txt(f'{i+1:02}   /   08',1878,1013,26,A,'mono',1,1,310,2)
    for j in range(8):
        gem(960+48*(j-3.5),1002,11,A,1 if i==j else .42,0 if i==j else 2)
    dest=work/f'plate{i}.png'
    surf.makeImageSnapshot().save(str(dest),sk.kPNG)
    return dest
def render(i,a,b,title,note):
    pic=plate(i,a,title,note)
    cmd=['ffmpeg','-v','error','-y','-filter_complex_threads','3']
    for d in (E.base,out):
        cmd+=['-threads','2','-ss',str(reference[i] if d==E.base else a),'-t',str(b-a),'-i',str(d/('Blood-Angels-vs-Necrons-'+d.parent.name.capitalize()+'.mp4'))]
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
