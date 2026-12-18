"""Cache only the individual orchestral notes in the score's CC0 manifest."""
from pathlib import Path
import hashlib,json,urllib.parse,urllib.request,concurrent.futures,time
src=Path(__file__).resolve().parent
cache=src.parent/'work/score21/notes'
cache.mkdir(parents=True,exist_ok=True)
meta=json.loads((src/'instruments.json').read_text())
def fetch(item):
    k,(name,size,digest)=item
    out=cache/(k+'.wav')
    def verify(data):
        return len(data)==size and hashlib.sha1(f'blob {size}\0'.encode()+data).hexdigest()==digest
    if out.exists() and verify(out.read_bytes()):return
    for rev in (meta['commit'],'master',meta['commit']):
        url=f"https://raw.githubusercontent.com/sgossner/VSCO-2-CE/{rev}/"+urllib.parse.quote(name)
        try:
            with urllib.request.urlopen(url,timeout=40) as stream:data=stream.read()
            if not verify(data):raise ValueError(k)
            out.write_bytes(data)
            return
        except Exception as exc:
            print(k,str(exc)[:65],flush=True)
            time.sleep(.5)
    return k
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(9) as pool:
        failed=list(filter(None,pool.map(fetch,meta['notes'].items())))
    if failed:raise SystemExit(f'Missing {failed}')
    print('Verified',len(meta['notes']),'instruments and articulations')
