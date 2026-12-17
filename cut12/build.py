"""Rebuild the three cuts from a prepared Cut 11 workstation."""
from edit import *
import subprocess
def run(args):
    print('Building',args,flush=True)
    subprocess.run([sys.executable,'cut12/'+args.split()[0],*args.split()[1:]],check=True)
if '--speech' in sys.argv:
    run('speech.py')
    run('speech.py --final')
run('reuse.py')
run('inserts.py')
run('inserts.py --final')
run('soundtrack.py')
for n in [12,13,14]:
    if n==13:
        run('motion.py')
        run('battlefield.py')
    if n==14:run('broadcast.py')
    run(f'export.py {n}')
    run(f'peaks.py {n}')
    if n==14:run('pairs.py')
    run(f'player.py {n} --pack')
    run(f'verify.py {n}')
