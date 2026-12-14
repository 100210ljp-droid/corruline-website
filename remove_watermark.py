# -*- coding: utf-8 -*-
"""Remove the WorkBuddy 'AI生成 / WORKBUDDY' watermark from generated images.

The watermark is a semi-transparent white mark fixed in the bottom-right corner.
Strategy: replace the watermark rectangle with a patch transplanted from the
region directly above (same paper-board texture), then feather-blend the edges.
Works from the original PNG for best quality, then writes the site's WebP.
"""
import os
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, 'assets', 'img')

# Watermark rectangle expressed as fractions of image size (bottom-right corner).
# Includes a small safety margin around the visible mark.
FX0, FX1 = 0.895, 1.0   # x from 89.5% to right edge
FY0, FY1 = 0.910, 1.0   # y from 91% to bottom edge

# Region directly above used as the texture source, offset upward.
SRC_DY = 0.075          # shift source up by 7.5% of height

NAMES = [
    'factory-floor', 'shipping-boxes', 'mailer-boxes', 'heavy-duty-boxes',
    'flexo-printing', 'board-flutes', 'quality-testing', 'container-loading',
]


def feather_mask(w, h, feather):
    """Feather only the top and left edges (toward the image interior).
    Right and bottom sit on the image border and must stay fully opaque so
    the watermark is completely covered all the way to the edge."""
    m = Image.new('L', (w, h), 255)
    px = m.load()
    for y in range(h):
        if y < feather:
            a = int(255 * y / feather)
            for x in range(w):
                px[x, y] = min(px[x, y], a)
    for x in range(w):
        if x < feather:
            a = int(255 * x / feather)
            for y in range(h):
                px[x, y] = min(px[x, y], a)
    return m


def process(name, write=True, test=False):
    png = os.path.join(IMG, name + '.png')
    if not os.path.exists(png):
        png = os.path.join(IMG, name + '.webp')
    im = Image.open(png).convert('RGB')
    W, H = im.size
    x0, x1 = int(W * FX0), int(W * FX1)
    y0, y1 = int(H * FY0), int(H * FY1)
    pw, ph = x1 - x0, y1 - y0

    # Source patch: same horizontal span, taken SRC_DY above the watermark.
    sy1 = y0 - 2
    sy0 = sy1 - ph
    if sy0 < 0:
        sy0, sy1 = 0, ph
    patch = im.crop((x0, sy0, x1, sy1))

    # Feather and paste the patch over the watermark.
    feather = max(6, min(pw, ph) // 5)
    mask = feather_mask(pw, ph, feather).filter(ImageFilter.GaussianBlur(2))
    im.paste(patch, (x0, y0), mask)

    if test:
        out = os.path.join(ROOT, '..', '.tmp', 'wm-test-' + name + '.png')
        im.save(out)
        print('test saved:', os.path.abspath(out))
        return out

    if write:
        # Save cleaned PNG ( replaces original so the source is clean too )
        im.save(os.path.join(IMG, name + '.png'))
        # Write optimized WebP for the site
        im.save(os.path.join(IMG, name + '.webp'), 'WEBP', quality=82, method=6)
        print('cleaned:', name, '->', pw, 'x', ph, 'patch')


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        process('factory-floor', write=False, test=True)
    else:
        for n in NAMES:
            process(n)
