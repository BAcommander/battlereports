"""From the prepared Cut 08 checkout run python cut09/build.py. Keep prior cuts intact."""
import sys,subprocess,os,shutil
from pathlib import Path
repo=Path(__file__).resolve().parents[1]
os.chdir(repo)
if (repo/'work/ffmpeg.exe').exists():
    os.environ['PATH']=str(repo/'work')+os.pathsep+os.environ['PATH']
def run(number,cmd):
    subprocess.run([sys.executable,'cut09/'+cmd.split()[0],*cmd.split()[1:]],
                   env={**os.environ,'BA_PASS':str(number)},check=True)
for number in [9,10,11]:
    if number==9 and '--speech' in sys.argv:
        run(9,'narrate.py')
        run(9,'narrate.py --male')
    folder=repo/f'cut{number:02}'/'review'
    folder.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(repo/'cut08/review/Poster.jpg',folder/'Poster.jpg')
    if number==10:
        # The picture pass preserves Cut 09 sound and text sample-for-sample.
        cache=repo/'work/cut10'
        cache.mkdir(parents=True,exist_ok=True)
        for f in ('master.wav','male.wav','backing.wav'):
            shutil.copyfile(repo/'work/cut09'/f,cache/f)
        shutil.copyfile(repo/'cut09/review/Blood-Angels-vs-Necrons-Cut09.srt',folder/'Blood-Angels-vs-Necrons-Cut10.srt')
    else:run(number,'mix.py')
    run(number,'review.py --cards --audio')
    run(number,'handoff.py')
    run(number,'check.py --timeline')
    if number==11:
        run(11,'audit.py')
        run(11,'progress.py')
    run(number,'render.py render')
    run(number,'render.py assemble')
    run(number,'render.py proxy')
    if number<11:run(number,'check.py --master --decode')
    else:
        for cmd in ('compare.py','review.py --pack','check.py --master --decode --pack','delivery.py'):
            run(11,cmd)
