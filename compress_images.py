# -*- coding: utf-8 -*-
import os
from PIL import Image
imgdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'img')
for f in sorted(os.listdir(imgdir)):
    if not f.endswith('.png'):
        continue
    src = os.path.join(imgdir, f)
    dst = os.path.join(imgdir, f[:-4] + '.webp')
    im = Image.open(src).convert('RGB')
    im.save(dst, 'WEBP', quality=82, method=6)
    print('%-28s %8.1f KB -> %8.1f KB' % (f, os.path.getsize(src)/1024, os.path.getsize(dst)/1024))
