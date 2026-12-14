# -*- coding: utf-8 -*-
import os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resources')
keep = {'index.html', 'rsc-box-guide.html', 'flute-guide.html', 'source-from-china.html'}
for f in sorted(os.listdir(root)):
    if f.endswith('.html') and f not in keep:
        os.remove(os.path.join(root, f))
        print('removed', f)
