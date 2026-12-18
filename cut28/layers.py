"""Cut 28. Render only portrait layer differences on the locked Cut 27 edit."""
from pathlib import Path
import itertools
import json
import os
import subprocess
import sys
from collections import Counter

import numpy as np
from scipy.ndimage import maximum_filter

import matte

root = Path(__file__).resolve().parents[1]
work = root / 'work/cut28'
out = work / 'final'
out.mkdir(exist_ok=True, parents=True)
os.chdir(root)
sys.path.insert(0, str(root / 'cut21'))
import plan21 as plan
import paint21
import brief
import render as m

f = m.legacy
assert f.photos is brief.m.photos
before = f.photos.copy()
after = matte.corrected()
FPS = 24


def card_time(i):
    # Cut 21 added the profiles. Earlier source seconds include the cold open
    # and a later 12-second ledger. The arrival and last ledger cover the card.
    if not 46*FPS <= i < 479*FPS or 2356 <= i < 2421 or 431*FPS <= i < 443*FPS:
        return None, None
    if 8226 <= i < 8544:
        return None, None
    p = next(p for p in plan.parts if round(FPS*p['sec']) <= i < round(FPS*p['end']))
    if 'start' not in p:
        return None, None
    a = p['start'] + (i - round(FPS*p['sec'])) / FPS
    t = a - (6 if a < 424 else 18)
    if not 60 <= t < 455:
        return None, None
    row = next(r for r in reversed(m.rows) if r['sec'] <= t)
    return f.portrait_at(t, row), t


def card(key, t):
    s = f.sk.Surface(232, 232)
    f.c = f.art.c = s.getCanvas()
    f.c.clear(f.col('050709'))
    f.medallion(key, 116, 116, 115, f.tone(key), t)
    return s.makeImageSnapshot().toarray()


def closeup(key):
    idx = f.keys.index(key)
    s = f.sk.Surface(232, 232)
    f.c = f.art.c = s.getCanvas()
    f.c.clear(f.col('050709'))
    f.token.cache_clear()
    f.draw(f.token(idx), 3, 3, 226, 226)
    return s.makeImageSnapshot().toarray()


def atlas():
    f.photos.update(after)
    f.token.cache_clear()
    s = f.sk.Surface(112*len(f.keys), 112)
    f.c = f.art.c = s.getCanvas()
    f.c.clear(f.col(f.D))
    for i in range(len(f.keys)):
        f.draw(f.token(i), 112*i, 0, 112, 112)
    (out / 'assets').mkdir(exist_ok=True)
    s.makeImageSnapshot().save(str(out / 'assets/Portraits.png'), f.sk.kPNG)


def delta(key, draw):
    f.photos[key] = before[key]
    old = draw()
    f.photos[key] = after[key]
    new = draw()
    # Ignore 1-level premultiplication differences. Include adjacent pixels
    # for a clean join at the edge of each repaired patch in YUV 4:2:0.
    d = np.abs(old.astype(np.int16) - new)
    mask = (d[..., 0] > 3) | (d[..., 1] > 3) | (d[..., 2] > 3)
    mask = maximum_filter(mask, size=3)
    new[..., 3] = mask.astype(np.uint8) * 255
    return new


def opening(i):
    if i < 13*FPS:
        name, t, key = 'title', i/FPS - 6, 'warden'
    elif i < 20*FPS:
        name, t, key = 'mission', i/FPS - 13, 'warden'
    else:
        name, t, key = 'necrons', i/FPS - 33, 'szeras'
    return delta(key, lambda: brief.frame(name, t, 16, []).toarray()[64:864, 1060:1920])


def write(name, w, h, frames):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra',
           '-s', f'{w}x{h}', '-framerate', '24', '-i', 'pipe:0',
           '-c:v', 'qtrle', '-pix_fmt', 'argb', str(work / (name + '.mov'))]
    blank = bytes(w*h*4)
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as p:
        for i, frame in enumerate(frames):
            if frame is None:
                p.stdin.write(blank)
            else:
                assert frame.shape == (h, w, 4)
                p.stdin.write(frame.tobytes())
        p.stdin.close()
        if p.wait():
            raise RuntimeError(name)
    print(name, i+1, 'frames', flush=True)

def cards():
    schedule = []
    static = {}
    for i in range(46*FPS, 11151):
        key, t = card_time(i)
        pause = next(((a, b, name) for a, b, name in
                      [(202, 208, 'night'), (257, 263, 'immortal')]
                      if a*FPS <= i < b*FPS), None)
        if pause:
            a, b, key = pause
            if key not in static:
                static[key] = delta(key, lambda: closeup(key))
            patch = static[key].copy()
            fade = m.ease(min((i/FPS-a)/.18, (b-i/FPS)/.24))
            patch[..., :3] = np.rint(patch[..., :3] * fade).astype('u1')
            y, x = 1, 2
        elif key in after:
            patch = delta(key, lambda: card(key, t))
            # Keep the existing cross-fade into and out of the Nightbringer.
            if 98*FPS <= i < 101*FPS:
                patch[..., 3] = np.rint(patch[..., 3] * (1 - m.ease((101-i/FPS)/.29))).astype('u1')
            y, x = 70, 3
        else:
            schedule.append(None)
            yield None
            continue
        schedule.append(key)
        canvas = np.zeros((304, 236, 4), np.uint8)
        canvas[y:y+232, x:x+232] = patch
        yield canvas
    print(Counter(schedule), flush=True)
    first = 46*FPS
    rows = []
    for k, group in itertools.groupby(schedule):
        end = first + len(list(group))
        if k:
            rows.append([first, end, k])
        first = end
    (work / 'cards.json').write_text(json.dumps(rows, indent=2))


def arrival(i):
    def draw():
        surface, c = paint21.inserts.start()
        m.arrival(i/FPS+8)
        return surface.makeImageSnapshot().toarray()[:986, 800:]
    return delta('night', draw)


def layers():
    atlas()
    write('cards', 236, 304, cards())
    write('titles', 860, 800, (opening(i) for i in range(6*FPS, 20*FPS)))
    write('szeras', 860, 800, (opening(i) for i in range(975, 46*FPS)))
    write('profile', 684, 684, (delta('night', lambda: paint21.profile(
        'shard', i/FPS).toarray()[152:836, 120:804]) for i in range(132)))
    # Only the fully visible frames. The dissolve also includes live board pixels.
    write('arrival', 1120, 986, (arrival(i) for i in range(2357, 2418)))


if __name__ == '__main__':
    layers()
