#!/usr/bin/env python3
"""Turn the Fusion captures into the images used by the manual.

    uv run --with pillow --with numpy --with scipy python tools/prepare_board_images.py CAPTURE_DIR

Corrects model colors that differ from the real parts: K1 is black, J5 is a darker green,
DB37 contacts are dark. Closes the see-through vias, removes the CAD library logo from J5,
and draws the open metal pads of the three test points (positions from the board file).
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

SRC = Path(sys.argv[1])
OUT = Path(__file__).resolve().parents[1] / 'docs/assets/images'
DARK = (30, 30, 28)


def region(shape, points):
    m = Image.new('1', (shape[1], shape[0]))
    ImageDraw.Draw(m).polygon(points, fill=1)
    return np.array(m)


def prepare(name, hole_px, relay, contacts=None, logo=None, pads=()):
    a = np.array(Image.open(SRC / f'{name}.png').convert('RGBA')).astype(float)
    rgb, alpha = a[..., :3], a[..., 3]
    # Small enclosed openings are vias. Mounting holes stay open.
    labels, n = ndimage.label(alpha < 250)
    size = ndimage.sum_labels(np.ones_like(alpha), labels, range(n + 1))
    small = (size < hole_px)[labels] & (labels > 0)
    f = alpha[small, None] / 255
    rgb[small] = rgb[small] * f + np.array(DARK) * (1 - f)
    alpha[small] = 255
    lum = rgb.mean(-1)
    rgb[region(lum.shape, relay)] *= .36
    if contacts:
        x0, y0, x1, y1 = contacts
        part = rgb[y0:y1, x0:x1]
        part[part.mean(-1) > 60] = (14, 14, 14)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    green = (g > r * 1.12) & (g > b * 1.12) & (g > 70)
    if logo:
        face = region(lum.shape, logo)
        rgb[face] = np.median(rgb[face & green], axis=0)
        green |= face
    rgb[green] *= (.53, .73, .62)
    yy, xx = np.ogrid[:lum.shape[0], :lum.shape[1]]
    for x, y in pads:  # 1.5 mm pad, 0.9 mm hole, 62.92 px per mm
        d = np.hypot(xx - x, yy - y)
        rgb[(d < 47) & (d > 28)] = (190, 186, 174)
    return Image.fromarray(np.dstack([rgb, alpha]).clip(0, 255).astype('uint8'))


if __name__ == '__main__':
    shots = {
        'top': dict(hole_px=6000, relay=[(3600, 890), (3940, 890), (3940, 2100), (3600, 2100)],
                    contacts=(940, 5680, 4180, 6010),
                    pads=[(4832, 2712), (4832, 3341), (4832, 3624)]),
        'iso': dict(hole_px=150, relay=[(1415, 1220), (1739, 1334), (1739, 1425), (1727, 1462), (1697, 1485), (1550, 1434), (1540, 1438),
                           (1528, 1434), (1519, 1423), (1372, 1372), (1372, 1287), (1387, 1244)],
                    logo=[(1726, 1651), (1739, 1621), (1758, 1590), (1766, 1591), (1765, 1599), (1748, 1626), (1733, 1653)]),
        'j5': dict(hole_px=500, relay=[(936, 416), (1629, 539), (1631, 748), (1623, 811), (1577, 857), (1264, 801), (1243, 814), (1216, 810),
                          (1199, 789), (882, 733), (882, 544), (891, 461)],
                   logo=[(1752, 1097), (1754, 1068), (1768, 1036), (1774, 1010), (1790, 977), (1799, 982), (1797, 1005),
                         (1777, 1047), (1760, 1097)]),
    }
    for name, options in shots.items():
        out = OUT / f'board-{name}.webp'
        prepare(name, **options).save(out, quality=92, method=4, exact=False)
        print(out.name, out.stat().st_size // 1024, 'KB')
