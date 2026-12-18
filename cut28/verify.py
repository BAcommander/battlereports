"""Verify the picture lock and generate a 1:1 before/after sheet from decoded video."""
import json
import sys
import subprocess
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from finish import root, out, work, src, target, count

sys.path.insert(0, str(root / 'skills/ba-battle-report/scripts'))
from check_media import check

shots = [(14, 1618, 172, 'Royal Warden'), (44, 1270, 206, 'Illuminor Szeras'),
         (49, 1450, 380, 'Jump Captain'), (105, 1450, 380, 'Ophydian Destroyers')]


def extract(path, t, x, y, side=264):
    data = subprocess.check_output(['ffmpeg', '-v', 'error', '-threads', '3', '-ss', str(t),
                                    '-i', str(path), '-frames:v', '1', '-vf',
                                    f'crop={side}:{side}:{x}:{y},format=rgb24',
                                    '-f', 'rawvideo', '-'])
    return np.frombuffer(data, np.uint8).reshape(side, side, 3)


def comparison():
    frames = [extract(path, t, x, y) for path in (src, target) for t,x,y,_ in shots]
    # One source pixel per output pixel, including the 1080p fine detail.
    graph = ['tile=4x2:padding=10:color=0x0b1013', 'pad=1204:624:112:70:0x0b1013']

    def label(text, x, y, size, colour):
        n = len(graph)
        (work / f'label{n}.txt').write_text(text, encoding='utf8')
        graph.append(r"drawtext=fontfile='C\:/Windows/Fonts/segoeuib.ttf':"
                     f"textfile=label{n}.txt:expansion=none:fontsize={size}:fontcolor={colour}:x={x}:y={y}")

    for j, (t, x, y, name) in enumerate(shots):
        label(f'{t//60:02}:{t%60:02}', 118+274*j, 12, 16, '0xe7be7c')
        label(name, 118+274*j, 34, 22, '0xfff1d9')
    label('BEFORE', 20, 192, 18, '0xb8b9b9')
    label('CUT 28', 20, 466, 18, '0x74dfbf')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pixel_format', 'rgb24',
                    '-s', '264x264', '-i', 'pipe:0', '-vf', ','.join(graph), '-frames:v', '1',
                    str(out / 'Portrait-check.png')], check=True, cwd=work,
                   input=b''.join(frame.tobytes() for frame in frames))


def cards():
    def evaluate(row):
        a,b,k = row
        t = (a+b)/48
        cy = 443 if 202 <= t < 208 or 257 <= t < 263 else 512
        old, new = [extract(path, t, 1464, cy-118, 236).astype('f') for path in (src, target)]
        # Count large increases in luminance inside the portrait, ignoring the dial.
        y,x = np.mgrid[-118:118, -118:118]
        area = x*x + y*y < (88 if cy == 443 else 111)**2
        diff = (new-old).mean(axis=2)
        return [a, b, k, t, int(np.sum(area & (diff > 50)))]
    rows = json.loads((work / 'cards.json').read_text())
    # 'The interrupt' is on a separate, smaller dial, with the same image on
    # either side of the pause. Test all three shots separately.
    if [4776, 5064, 'night'] in rows:
        i = rows.index([4776, 5064, 'night'])
        rows[i:i+1] = [[4776, 4848, 'night'], [4848, 4992, 'night'], [4992, 5064, 'night']]
    with ThreadPoolExecutor(4) as pool:
        result = list(pool.map(evaluate, rows))
    (work / 'appearance-check.json').write_text(json.dumps(result, indent=2))
    print('Changes in', sum(r[-1]>0 for r in result), 'of', len(result), 'affected card shots')
    assert all(r[-1] > 0 for r in result), [r for r in result if not r[-1]]


if __name__ == '__main__':
    data = (out / 'assets/full-data.js').read_text('utf8')
    edit = json.loads(data.split('=',1)[1].strip().rstrip(';'))
    assert len(edit['roster']) == 23 and len(edit['chapters']) == 33
    assert src.with_suffix('.srt').read_bytes() == target.with_suffix('.srt').read_bytes()
    comparison()
    cards()
    check(target, count, 1, chapters=edit['chapters'])
