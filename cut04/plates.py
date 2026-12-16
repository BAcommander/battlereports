"""Prepare unaltered faction photographs for Skia. No armour recolouring."""
import json,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
dest=root.parent/'work'/'cut04'/'plates'
dest.mkdir(exist_ok=True,parents=True)
for key,spec in json.loads((root/'photos.json').read_text()).items():
    src=root/spec['file']
    filters=['format=rgba']
    if key in ('barge','szeras','warden','speeder','thunder'):
        filters.append('colorkey=white:0.106:0.09')
    if spec['crop']:
        x,y,w,h=spec['crop']
        filters.append(f"crop={w}:{h}:{x}:{y}")
        if key in ('vets','jump','night','immortal','ophydian','captain','nekrosor'):
            filters.append('colorkey=white:0.089:0.094')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(src),'-vf',','.join(filters),'-frames:v','1',str(dest/(key+'.png'))],check=True)
