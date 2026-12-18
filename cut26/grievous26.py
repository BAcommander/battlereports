"""Re-render The last chance at native resolution using the legacy board clock."""
import sys
from pathlib import Path
import subprocess

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"cut21"))
import paint21
import accents
import timeline
import visuals

work=root/"work/cut26"
work.mkdir(exist_ok=True,parents=True)
shot="s283"
spec=paint21.P.by[shot]
assert spec["sec"]==291 and spec["length"]==14
offset=spec["sec"]-(spec["start"]-6)
assert offset==14
# Keep the five point award, scoreboard change and portrait on the film clock.
award=291.956
start=award-offset
idx=next(i for i,r in enumerate(timeline.ledger) if r[3]=="A Grievous Blow")
assert timeline.ledger[idx]==(279.96,34,49,"A Grievous Blow")
assert accents.old_panel.__globals__["score"].__globals__["ledger"] is timeline.ledger
timeline.ledger[idx]=(start,34,49,"A Grievous Blow")
visuals.slots["@abomination"]=(294.721-offset,297.004-offset)
assert timeline.score(timeline.board_time(start-.02))[1:]==(29,49)
assert timeline.score(timeline.board_time(start+.02))[1:]==(34,49)
# The old automatic placement switches edges at board second 280. Keep the
# whole banner on the lower edge, clear of the models near the top.
def toast(t):
    age=t-start
    if 0<=age<2.22:
        f=visuals.ease(min(age/.21,(2.22-age)/.27))
        x=visuals.X+visuals.BW/2
        y=visuals.Y+visuals.BH-84+14*(1-f)
        h=visuals.R
        visuals.box(x-439,y-55,878,110,visuals.D,.96*f)
        for d in [-1,1]:
            visuals.line(x-439,y+d*55,x+439,y+d*55,h,f*.86,2)
            visuals.gem(x+439*d,y,9,h,f)
        visuals.txt('JOHN   /   SCORE',x-395,y-13,23,h,'bold',f,-1,525,3)
        visuals.txt(timeline.ledger[idx][3],x-395,y+30,33,visuals.F,'serif',f,-1,598)
        visuals.line(x+222,y-32,x+222,y+32,h,f*.68,1.5)
        visuals.txt('+5 VP',x+410,y+17,47,h,'bold',f,1,166)
    elif t>=282.57:
        visuals.toast(t)

paint21.m.core.toast=toast

def render():
    target=work/"grievous.mp4"
    cmd=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s","1920x1080","-framerate","24",
         "-i","pipe:0","-an","-c:v","libx264","-threads","6","-preset","veryfast","-crf","14",
         "-vf","scale=out_color_matrix=bt709","-colorspace","bt709","-color_trc","bt709",
         "-color_primaries","bt709","-pix_fmt","yuv420p","-video_track_timescale","12288",target]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for frame in range(14*24):
            proc.stdin.write(paint21.frame21(shot,frame/24).tobytes())
        proc.stdin.close()
        if proc.wait(): raise RuntimeError("Failed to render the Grievous Blow insert")
    print("Rendered",target)

if __name__=="__main__":render()
