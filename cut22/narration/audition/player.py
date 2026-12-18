from pathlib import Path
import json,base64
archive=Path(__file__).resolve().parent
root=archive.parents[2]/'work/sawyer/audition'
blob=lambda f:base64.b64encode(f.read_bytes()).decode()
sounds={f.stem:blob(f) for f in root.glob('*-*.mp3') if f.stem.split('-')[-1] in ('Dark','Mix','Solo')}
assert len(sounds)==11
page=(archive/'player.html').read_text(encoding='utf-8')
(root/'Compare.html').write_text(page.replace('%%VIDEO%%',blob(root/'picture.mp4')).replace('%%SOUNDS%%',json.dumps(sounds)),encoding='utf-8')
