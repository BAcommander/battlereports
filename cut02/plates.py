"""Prepare photographic layers for the compositor with FFmpeg."""
from pathlib import Path
import json, subprocess
plates=Path("work/plates")
plates.mkdir(exist_ok=True,parents=True)
for key,spec in json.loads(Path("cut02/photos.json").read_text()).items():
    src=Path("cut02/assets/photos")/spec['file']
    filters=['format=rgba']
    if spec['crop']:
        x,y,w,h=spec['crop']
        filters.append(f"crop={w}:{h}:{x}:{y}")
        # Exclude neighbouring figures in the multi-model group photographs.
        if key=='bike':
            filters.append('drawbox=x=417:y=0:w=130:h=105:color=white:t=fill')
        if key=='chaplain':
            filters.append('drawbox=x=205:y=0:w=270:h=136:color=white:t=fill')
        if key not in ('guard','gold'):
            filters.append('colorkey=white:0.089:0.094')
        if key in ('bike','vets','speeder','term','dread'):
            filters.append('colorchannelmixer=rr=0.25:rg=0.10:rb=0.88:gr=0.53:gg=0.37:gb=0.04:br=0.40:bg=0.31:bb=0.11')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(src),'-vf',','.join(filters),'-frames:v','1',str(plates/(key+'.png'))],check=True)
