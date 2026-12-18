"""Reprint only the keyframe groups with changed VOX captions in the listening copy."""
import json
import subprocess
import sys
from takes import root, slots, work


def captioned(source, changes):
    sys.path.insert(0,str(root/'cut23'))
    from picture23 import footer
    dest=work/'allcalls'/'caption'
    dest.mkdir(parents=True,exist_ok=True)
    # Keyframes of Sawyer-Full-720p.mp4. Check the split before rejoining.
    groups={'R015':(7062,7312),'R020':(9794,10044)}
    assert changes.keys()==groups.keys()
    cuts=[p for pair in groups.values() for p in pair]
    def run(*args,data=None):
        subprocess.run(['ffmpeg','-v','error','-y',*map(str,args)],cwd=dest,input=data,check=True)
    def check(name):
        args=['ffprobe','-v','error','-select_streams','v:0','-show_data_hash','sha256',
              '-show_entries','stream=nb_frames,start_time,r_frame_rate,extradata_hash','-of','json',name]
        info=json.loads(subprocess.check_output(args,cwd=dest))['streams'][0]
        assert info['r_frame_rate']=='24/1' and float(info['start_time'])==0, info
        return int(info['nb_frames']),info['extradata_hash']
    run('-i',source,'-map','0:v:0','-map_chapters','-1','-c','copy','-f','segment',
        '-segment_frames',','.join(map(str,cuts)),'-reset_timestamps','1','-avoid_negative_ts','disabled',
        '-segment_format_options','video_track_timescale=12288','part%d.mp4')
    # Same 1920 x 90 caption strip, type and placement as preview26.picture.
    # The whole strip fits above the progress bar, which stays in the source.
    parts=[f'part{i}.mp4' for i in range(len(cuts)+1)]
    counts=[b-a for a,b in zip([0]+cuts,cuts+[14376])]
    for i,(key,(start,end)) in enumerate(groups.items()):
        row=slots[key]
        first,last=[round(row[k]*24) for k in ('start','end')]
        assert start<=first<last<=end
        raw=footer(dict(row,text=changes[key]))
        band=('[1:v]scale=1280:60:flags=lanczos,format=yuv420p[cap];'
              f"[0:v][cap]overlay=0:658:enable='between(n,{first-start},{last-start-1})'[out]")
        part=2*i+1
        run('-i',parts[part],'-f','rawvideo','-s','1920x90','-pix_fmt','rgb24','-framerate','24','-i','pipe:0',
            '-filter_complex',band,'-map','[out]','-frames:v',end-start,'-c:v','libx264','-preset','fast',
            '-threads','12','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-video_track_timescale',
            '12288',key+'.mp4',data=raw)
        parts[part]=key+'.mp4'
    info=[check(p) for p in parts]
    assert [x[0] for x in info]==counts and len({x[1] for x in info})==1,info
    (dest/'join.ffconcat').write_text(''.join(f'file {p}\nduration {c/24:.9f}\n' for p,c in zip(parts,counts)),encoding='ascii')
    run('-f','concat','-safe','0','-auto_convert','0','-i','join.ffconcat','-map','0:v:0','-c:v','copy','patched.mp4')
    assert check('patched.mp4')[0]==14376
    return dest/'patched.mp4'
