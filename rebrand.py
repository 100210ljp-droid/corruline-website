# -*- coding: utf-8 -*-
import io, os
root = os.path.dirname(os.path.abspath(__file__))
files = ['build_site.py', 'content_data.py', 'main.js', 'style.css']
for name in files:
    p = os.path.join(root, 'assets', 'js', name) if name == 'main.js' else (
        os.path.join(root, 'assets', 'css', name) if name == 'style.css' else os.path.join(root, name))
    s = io.open(p, encoding='utf-8').read()
    s2 = s.replace('flutepack.com', 'corruline.com').replace('FlutePack', 'Corruline')
    if s2 != s:
        io.open(p, 'w', encoding='utf-8').write(s2)
        print('rebranded', p)
