"""Copy untouched groups of pictures, patch selected frames and remux the approved AAC."""
from pathlib import Path
from html import escape
import hashlib
import json
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
work = root / 'work/cut28'
out = work / 'final'
tag = 'Blood-Angels-vs-Necrons-Cut27-1080p'
src = root / 'work/cut27/final' / (tag + '.mp4')
target = out / src.name.replace('Cut27', 'Cut28')
count = 14376
layers = [
    ('titles', 144, 480, 1060, 64), ('szeras', 975, 1104, 1060, 64),
    ('cards', 1104, 11151, 1464, 326), ('profile', 4044, 4176, 120, 152),
    ('arrival', 2357, 2418, 800, 0)
]


def run(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-nostdin', '-xerror', '-y',
                    *map(str, args)], cwd=work, check=True)


def probe(path, *args):
    return json.loads(subprocess.check_output(['ffprobe', '-v', 'error', *args,
                                              '-of', 'json', str(path)], cwd=work))


def verify(path, n):
    v = probe(path, '-select_streams', 'v:0', '-show_streams', '-show_data_hash', 'sha256')['streams'][0]
    assert (v['width'], v['height'], v['r_frame_rate'], int(v['nb_frames']),
            v['start_pts'], v['duration_ts'], v['time_base']) == (1920, 1080, '24/1', n, 0, n*1000, '1/24000'), (path, v)
    return v['extradata_hash']


def span_list():
    with src.open('rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == '80ea7c46622c5fc8241e8e3746a16af36431b15370e0c04b76670f87ad63376c'
    packets = probe(src, '-select_streams', 'v:0', '-show_entries', 'packet=pts,flags')['packets']
    starts = [int(p['pts'])//1000 for p in packets if 'K' in p['flags']] + [count]
    assert starts[0] == 0 and len(packets) == count
    edits = [(l, r) for name, l, r, _, _ in layers if name != 'cards']
    edits.extend((a, b) for a, b, k in json.loads((work / 'cards.json').read_text()))
    spans = []
    for a, b in zip(starts, starts[1:]):
        # The first title frame (144) is solid black.
        change = any(max(l, 145) < b and r > a for l, r in edits)
        if spans and spans[-1][2] == change:
            spans[-1][1] = b
        else:
            spans.append([a, b, change])
    return spans


def patch(part, a, b, path):
    inputs = ['-i', part]
    filters = []
    label = '0:v'
    for name, start, end, x, y in layers:
        if start >= b or end <= a:
            continue
        j = len(filters) + 1
        inputs.extend(['-i', name + '.mov'])
        lo, hi = max(0, a-start), min(end, b)-start
        offset = max(0, start-a)
        filters.append(f'[{j}:v]trim=start_frame={lo}:end_frame={hi},settb=1/24,'
                       f'setpts=N+{offset},format=yuva420p[p{j}];'
                       f'[{label}][p{j}]overlay=x={x}:y={y}:eof_action=pass:repeatlast=0[v{j}]')
        label = f'v{j}'
    # Use the existing stream parameters so clean sections can be copied.
    run(*inputs, '-filter_complex_threads', '4', '-filter_complex', ';'.join(filters),
        '-map', f'[{label}]', '-frames:v', b-a, '-c:v', 'libx264', '-preset', 'fast',
        '-threads', '12', '-crf', '16', '-maxrate', '20M', '-bufsize', '24M',
        '-x264-params', f'zones=0,{b-a-1},b=2.2', '-pix_fmt', 'yuv420p',
        '-colorspace', 'bt709', '-color_trc', 'bt709', '-color_primaries', 'bt709',
        '-video_track_timescale', '24000', path)


def assemble():
    key = verify(src, count)
    spans = span_list()
    for name, a, b, x, y in layers:
        v = probe(name+'.mov', '-show_streams')['streams'][0]
        assert int(v['nb_frames']) == b-a, (name, v)
    print('Spans', spans, flush=True)
    run('-i', src, '-map', '0:v:0', '-map_chapters', '-1', '-c:v', 'copy',
        '-f', 'segment', '-segment_frames', ','.join(str(a) for a,b,_ in spans[1:]),
        '-reset_timestamps', '1', '-avoid_negative_ts', 'disabled',
        '-segment_format_options', 'video_track_timescale=24000', 'part%d.mp4')
    concat = []
    for i, (a,b,change) in enumerate(spans):
        part = f'part{i}.mp4'
        assert verify(part, b-a) == key
        if change:
            path = f'fixed{i}.mp4'
            print('Repairing', a, b, flush=True)
            patch(part, a, b, path)
            assert verify(path, b-a) == key
            part = path
        concat.append(f'file {part}\nduration {(b-a)/24:.9f}\n')
    join(key, concat)


def join(key, concat):
    (work / 'join.ffconcat').write_text(''.join(concat), encoding='ascii')
    run('-f', 'concat', '-safe', '0', '-auto_convert', '0', '-i', 'join.ffconcat',
        '-i', src, '-map', '0:v:0', '-map', '1:a:0', '-map_chapters', '1',
        '-metadata', 'title=Blood Angels vs Necrons | BA Commander · Cut 28 · 1080p',
        '-c', 'copy', '-movie_timescale', '1000', '-video_track_timescale', '24000',
        '-movflags', '+faststart', target)
    assert verify(target, count) == key
    assert probe(target, '-show_chapters') == probe(src, '-show_chapters')
    def sound(path):
        return subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:a:0',
                                        '-c:a','copy','-f','hash','-'])
    assert sound(target) == sound(src)
    print('Verified', target, sound(target).decode(), flush=True)


def package():
    def revise(text):
        for prefix in ('cut', 'Cut ', 'Cut', 'CUT ', 'Cut-'):
            text = text.replace(prefix+'27', prefix+'28')
        return text
    assets = out / 'assets'
    assets.mkdir(exist_ok=True)
    for path in (src.parent / 'assets').iterdir():
        if path.name not in ('Portraits.png', 'Poster.jpg'):
            shutil.copyfile(path, assets / path.name)
    launch = root / 'cut28/launch'
    shutil.copyfile(launch / 'Thumbnail.jpg', assets / 'Poster.jpg')
    shutil.copyfile(src.with_suffix('.srt'), target.with_suffix('.srt'))
    credits = revise((src.parent / 'Credits.txt').read_text('utf8'))
    (out / 'Credits.txt').write_text(credits, encoding='utf8')
    html = revise((src.parent / 'Review.html').read_text('utf8'))
    title = escape((launch / 'title.txt').read_text('utf8').strip())
    html = html.replace('Blood Angels vs Necrons · BA Commander</title>', title + ' · BA Commander</title>')
    opts = ''.join(f'<option value="{t}">{t//60:02d}:{t%60:02d} · {k}</option>'
                   for t,k in [(14, 'Royal Warden'), (44, 'Illuminor Szeras'),
                               (49, 'Jump Captain'), (105, 'Ophydian Destroyers')])
    html = html.replace('Review a moment</option>', 'Review a moment</option>'
                        '<optgroup label="Restored portraits">'+opts+'</optgroup>')
    (out / 'Review.html').write_text(html, encoding='utf8')
    qa = revise((root / 'cut27/browser.cjs').read_text('utf8'))
    qa = qa.replace("__dirname,'review'", "__dirname,'final'").replace('Cut28.mp4', 'Cut28-1080p.mp4')
    qa = qa.replace("    await page.click('#rolls')", """    assert.deepEqual(
      await page.locator('video').evaluate(v => [v.videoWidth, v.videoHeight]), [1920, 1080])
    for (const t of [14,44,49,105]) {
      await page.selectOption('#moments', String(t))
      await page.waitForFunction(t => !v.seeking && Math.abs(v.currentTime-t)<0.8 && v.readyState>=2,t)
      await page.evaluate(() => v.pause())
    }
    await page.click('#rolls')""")
    (work / 'test1080.cjs').write_text(qa, encoding='utf8')


if __name__ == '__main__':
    if '--package-only' not in sys.argv:
        assemble()
    package()
