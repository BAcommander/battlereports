"""Verify the tracked review and make offline review and YouTube handoffs."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys
import zipfile

here = Path(__file__).resolve().parent
root = here.parent
launch = here / 'launch'
review = here / 'review'
work = root / 'work/cut28'
native = work / 'final/Blood-Angels-vs-Necrons-Cut28-1080p.mp4'
movie = review / 'Blood-Angels-vs-Necrons-Cut28-720p.mp4'
approved = {
    movie.name: 'f46e686c18d47879741eb327a6e059d573f2a9cb0d7ea643e7019c1a6d63af53',
    native.name: 'f39c0de92e949187ba69448e672797d3e294747b2dd99d52ab021ebd423f704c',
}
aac = 'f4edbfdc188a02d3bd24423c33831a989f05af9ad1e8f0a814ffb7274e28cbeb'
sys.path.insert(0, str(root / 'skills/ba-battle-report/scripts'))
from check_media import check


def validate(path, chapters):
    with path.open('rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == approved[path.name], path
    streams = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(path)]))['streams']
    v, = [s for s in streams if s['codec_type'] == 'video']
    a, = [s for s in streams if s['codec_type'] == 'audio']
    assert (v['codec_name'], v['pix_fmt'], v['r_frame_rate']) == ('h264', 'yuv420p', '24/1')
    assert (v['width'], v['height']) == ((1920, 1080) if path == native else (1280, 720))
    assert (a['codec_name'], a['sample_rate'], a['channels']) == ('aac', '48000', 2)
    actual = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(path), '-map',
                                      '0:a:0', '-c:a', 'copy', '-f', 'hash', '-']).decode().strip()
    assert actual == 'SHA256=' + aac, actual
    captions = path.with_suffix('.srt').read_text('utf8')
    assert captions.count(' --> ') == 193 and 'No Mercy!' in captions
    assert captions == (root / 'cut27/review/Blood-Angels-vs-Necrons-Cut27.srt').read_text('utf8')
    check(path, 14376, 1, chapters=chapters)


def copy_and_art():
    read = lambda name: (launch / (name + '.txt')).read_text('utf8').strip()
    desc = read('description')
    tags = read('tags').split(', ')
    assert read('title') == 'Warhammer 40K on Your Coffee Break | Blood Angels vs Necrons'
    assert len(read('title')) <= 100 and len(desc) <= 5000
    assert len(','.join(tags)) + 2*sum(' ' in t for t in tags) <= 500
    times = [60*int(m)+int(s) for m,s in re.findall(r'^(\d\d):([0-5]\d) ', desc, re.M)]
    assert len(times) == 16 and times[0] == 0
    assert all(b-a >= 10 for a,b in zip(times,times[1:] + [599]))
    p = launch / 'Thumbnail.jpg'
    cover = p.read_bytes()
    assert hashlib.sha256(cover).hexdigest() == '399af2cc889069bcbdf0904f4ff00c916911cadec9f40226df2ae375f663e986'
    assert cover == (launch / 'quick/FiveRounds.jpg').read_bytes() == (review / 'Poster.jpg').read_bytes()
    image = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams',
                                              '-of', 'json', str(p)]))['streams'][0]
    assert (image['width'], image['height']) == (3840, 2160) and len(cover) < 2_000_000
    print('Selected F cover and title, review poster, tags and 16 chapter starts checked.')


def pack():
    work.mkdir(exist_ok=True, parents=True)
    # Replace only the paths in the package. The tracked player shares source
    # evidence and the standalone score with earlier cuts.
    html = (review / 'Review.html').read_text('utf8')
    credits = (review / 'Credits.txt').read_text('utf8')
    from review28 import shared
    name = work / 'Cut28-Review.zip'
    with zipfile.ZipFile(name, 'w') as archive:
        for file, rel in shared.items():
            archive.write(root / rel, 'assets/' + file)
            html = html.replace('../../'+rel, 'assets/'+file)
            credits = credits.replace('../../'+rel, 'assets/'+file)
        assert '../../' not in html + credits
        archive.writestr('Review.html', html)
        archive.writestr('Credits.txt', credits)
        for path in [movie, movie.with_suffix('.srt'), review/'Portraits.png',
                     review/'Poster.jpg', review/'Portrait-check.png']:
            archive.write(path, path.name)
    with zipfile.ZipFile(name) as archive:
        assert archive.testzip() is None
    print(name)
    bundle = work / '40K-in-10-YouTube.zip'
    with zipfile.ZipFile(bundle, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for p in [*sorted(launch.glob('*.txt')), launch/'Thumbnail.jpg',
                  launch/'Kit.html', movie.with_suffix('.srt')]:
            archive.write(p, 'Captions.srt' if p.suffix == '.srt' else p.name)
    with zipfile.ZipFile(bundle) as archive:
        assert archive.testzip() is None
        assert [n for n in archive.namelist() if n.endswith('.jpg')] == ['Thumbnail.jpg']
        assert archive.read('Thumbnail.jpg') == (launch / 'quick/FiveRounds.jpg').read_bytes()
        assert archive.read('title.txt') == (launch / 'title.txt').read_bytes()
    print(bundle)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--native', action='store_true')
    parser.add_argument('--pack', action='store_true')
    args = parser.parse_args()
    edit = (root / 'cut26/review/full-data.js').read_text('utf8')
    chapters = json.loads(edit.split('=',1)[1].strip().rstrip(';'))['chapters']
    copy_and_art()
    validate(movie, chapters)
    if args.native:
        assert (native.parent / 'assets/Poster.jpg').read_bytes() == (launch / 'Thumbnail.jpg').read_bytes()
        validate(native, chapters)
    if args.pack:
        pack()
