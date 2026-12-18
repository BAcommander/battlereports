"""Make the chaptered 720p checkout copy from the approved native release."""
from pathlib import Path
import shutil
import subprocess
import sys

from finish import out, root, target, work

here = Path(__file__).resolve().parent
review = here / 'review'
movie = review / target.name.replace('1080p', '720p')
shared = {
    'full-data.js': 'cut26/review/full-data.js',
    'photos.json': 'cut04/photos.json',
    'blood.txt': 'references/blood.txt',
    'necrons.txt': 'references/necrons.txt',
    'Photo-checklist.csv': 'cut26/vox/Photo-checklist.csv',
    'The-Sixth-Point.mp3': 'cut22/review/The-Sixth-Point.mp3',
}


def encode():
    for n in (1, 2):
        print('Encoding review pass', n, flush=True)
        args = ['ffmpeg', '-v', 'error', '-xerror', '-y', '-nostdin', '-i', str(target),
                '-map', '0:v:0', '-vf', 'scale=1280:720:flags=lanczos', '-pix_fmt', 'yuv420p',
                '-c:v', 'libx264', '-preset', 'medium', '-threads', '16', '-b:v', '990k',
                '-colorspace', 'bt709', '-video_track_timescale', '24000',
                '-pass', str(n), '-passlogfile', 'review720']
        if n == 1:
            args += ['-an', '-map_chapters', '-1', '-f', 'null', '-']
        else:
            args += ['-map', '0:a:0', '-c:a', 'copy', '-map_chapters', '0', '-movflags', '+faststart',
                     '-metadata', 'title=Blood Angels vs Necrons | BA Commander · Cut 28 · 720p review',
                     str(movie)]
        subprocess.run(args, cwd=work, check=True)
    assert movie.stat().st_size < 100 * 1024**2


def package():
    html = (out / 'Review.html').read_text('utf8').replace('1080p', '720p').replace('final-1080', 'review-720')
    credits = (out / 'Credits.txt').read_text('utf8')
    for key, rel in shared.items():
        assert (root / rel).is_file()
        html = html.replace('assets/' + key, '../../' + rel)
        credits = credits.replace('assets/' + key, '../../' + rel)
    for name in ('Portraits.png', 'Poster.jpg'):
        shutil.copyfile(out / 'assets' / name, review / name)
        html = html.replace('assets/' + name, name)
    assert 'assets/' not in html
    (review / 'Review.html').write_text(html, encoding='utf8')
    (review / 'Credits.txt').write_text(credits, encoding='utf8')
    shutil.copyfile(target.with_suffix('.srt'), movie.with_suffix('.srt'))
    shutil.copyfile(out / 'Portrait-check.png', review / 'Portrait-check.png')


if __name__ == '__main__':
    review.mkdir(exist_ok=True)
    if '--package-only' not in sys.argv:
        encode()
    package()
