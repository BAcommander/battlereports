"""Verify all the one-shots used by the arrangement, including edition one."""
import sys, json, concurrent.futures
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
import fetch
data=json.loads((here/'instruments.json').read_text())
assert data['commit']==fetch.meta['commit']
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        missing=list(filter(None,pool.map(fetch.fetch,(fetch.meta['notes']|data['notes']).items())))
    if missing:raise SystemExit(f'Missing {missing}')
    print('Verified both manifests.')
