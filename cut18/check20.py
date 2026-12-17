"""Run full frame, audio peak and track checks for the selected review."""
import sequence20 as S
import sys,argparse
sys.path.insert(0,str(S.repo/'skills/ba-battle-report/scripts'))
from check_media import check
def verify(v,review_only=False):
    w,out,stem=S.paths(v)
    frames=round(S.duration*24)
    if not review_only:
        check(out/(stem+'.mp4'),frames,3)
    import subprocess,re
    for file in (['Review-720p.mp4'] if review_only else ['Review-720p.mp4',stem+'.mp4']):
        log=subprocess.run(['ffmpeg','-hide_banner','-i',str(out/file)],capture_output=True).stderr.decode('utf8','replace')
        chapters=re.findall(r'Chapter #0:\d+: start ([0-9.]+), end ([0-9.]+)',log)
        assert [round(float(a)*1000) for a,b in chapters]==[round(t*1000) for t,n in S.track['chapters']],(file,chapters)
        assert float(chapters[-1][1])==S.duration
        print(file,len(chapters),'chapters, Purge at',chapters[11][0])
    check(out/'Male-narration.m4a',frames,1,True)
    check(out/'Review-720p.mp4',frames,1)
    if v==20:check(out/'Highlights.mp4',1440,1)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version',type=int,choices=(18,19,20))
    parser.add_argument('--review-only',action='store_true',help='Check the tracked media after a fresh pull.')
    args=parser.parse_args()
    verify(args.version,args.review_only)
