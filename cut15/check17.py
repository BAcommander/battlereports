"""Run full frame, audio peak and track checks for the selected review."""
import reel as S
import sys,argparse
sys.path.insert(0,str(S.repo/'skills/ba-battle-report/scripts'))
from check_media import check
def verify(v,review_only=False):
    w,out,stem=S.paths(v)
    frames=round(S.duration*24)
    if not review_only:
        check(out/(stem+'.mp4'),frames,3)
    check(out/'Male-narration.m4a',frames,1,True)
    check(out/'Review-720p.mp4',frames,1)
    if v==17:check(out/'Highlights.mp4',1440,1)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version',type=int,choices=(15,16,17))
    parser.add_argument('--review-only',action='store_true',help='Check the tracked media after a fresh pull.')
    args=parser.parse_args()
    verify(args.version,args.review_only)
