"""Source-aware alpha for photographic layers in the Skia film renderer."""
from pathlib import Path
import subprocess
import numpy as np
import skia as sk
from scipy import ndimage as nd

PLATES = Path(__file__).resolve().parents[1] / 'work/cut04/plates'
KEYED = ('warden', 'szeras', 'captain', 'ophydian', 'immortal', 'jump',
         'vets', 'nekrosor', 'barge', 'thunder', 'speeder', 'night')

# In cut04/photos.json crop coordinates. White paint touches the white
# sweep at some edges so a flood fill alone cannot separate them.
PROTECT = {
    'szeras': [[(444,193),(462,176),(479,182),(486,217),(466,232),(442,221)]],
    'captain': [
        [(355,95),(394,78),(426,111),(395,147),(361,151)],
        [(505,137),(530,101),(553,78),(565,56),(572,73),(577,97),
         (578,129),(573,152),(562,181),(542,188),(533,163)]],
    'warden': [[(852,199),(914,199),(926,313),(892,331),(856,314)],
               [(866,400),(919,400),(916,454),(869,454)]],
    'ophydian': [[(86,56),(93,44),(99,46),(105,56),(98,65),(90,62)],
                 [(54,52),(71,43),(74,51),(58,58)],
                 [(101,27),(111,31),(130,30),(126,39),(109,43)]],
    'immortal': [[(90,28),(102,30),(107,46),(100,56),(90,48)]],
}


def read_plate(key):
    # The legacy white key wrote straight RGBA. RGB survives even under
    # zero alpha. Read it before Skia premultiplies and loses this detail.
    path = PLATES / (key + '.png')
    im = sk.Image.open(str(path))
    data = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(path),
                                    '-pix_fmt', 'rgba', '-f', 'rawvideo', '-'])
    return np.frombuffer(data, np.uint8).reshape(im.height(), im.width(), 4)


def backdrop(key, rgb):
    h, w = rgb.shape[:2]
    low = rgb.min(axis=2)
    chroma = rgb.max(axis=2) - low
    threshold, spread = {'vets': (220, 22), 'thunder': (166, 55)}.get(key, (244, 11))
    white = (low >= threshold) & (chroma < spread)
    guard = np.zeros_like(white)
    if key in PROTECT:
        surface = sk.Surface(w, h)
        canvas = surface.getCanvas()
        canvas.clear(0)
        for poly in PROTECT[key]:
            path = sk.Path()
            path.addPoly(poly, True)
            canvas.drawPath(path, sk.Paint(Color=sk.ColorWHITE))
        guard = surface.makeImageSnapshot().toarray()[:, :, 3] != 0
        white &= ~guard

    # Keep the continuous sweep and real openings between weapons and limbs.
    # Reject isolated gloss, teeth, lettering and reflected light.
    labels, _ = nd.label(white)
    sizes = np.bincount(labels.ravel())
    keep = sizes >= {'thunder': 3000, 'vets': 300, 'immortal': 260,
                     'ophydian': 160, 'captain': 650, 'jump': 250,
                     'warden': 120, 'szeras': 9, 'barge': 13}.get(key, 25)
    keep[0] = False
    return keep[labels], guard


def replacement(key):
    rgba = read_plate(key)
    rgb, old = rgba[:, :, :3], rgba[:, :, 3]
    alpha = np.full_like(old, 255)
    if key != 'speeder':
        bg, guard = backdrop(key, rgb)
        # Follow *only* the silhouette fringe into the legacy antialiasing.
        # Leave all detail inside the paint opaque, even near-white highlights.
        fringe = nd.binary_dilation(bg, structure=np.ones((3, 3)), iterations=5,
                                    mask=(old < 255) & ~guard)
        alpha[fringe] = old[fringe]
    result = rgba.copy()
    result[:, :, 3] = alpha
    result[:, :, :3] = ((rgb.astype(np.uint16) * alpha[:, :, None] + 127) // 255).astype(np.uint8)
    return sk.Image.fromarray(result, colorType=sk.ColorType.kRGBA_8888_ColorType,
                              alphaType=sk.AlphaType.kPremul_AlphaType, copy=True)


def corrected():
    return {k: replacement(k) for k in KEYED}
