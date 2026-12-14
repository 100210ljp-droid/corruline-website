# -*- coding: utf-8 -*-
import os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'markets')
keep = {'index.html', 'usa.html', 'canada.html', 'uk.html', 'australia.html', 'netherlands.html'}
for f in sorted(os.listdir(root)):
    if f.endswith('.html') and f not in keep:
        os.remove(os.path.join(root, f))
        print('removed', f)
