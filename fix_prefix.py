# -*- coding: utf-8 -*-
import io
p = r'C:\Users\26878\WorkBuddy\2026-12-14-16-43-14\site\build_site.py'
s = io.open(p, encoding='utf-8').read()
if "PREFIX = ''\nSITE" not in s:
    s = s.replace('SITE = {', "PREFIX = ''\nSITE = {", 1)
targets = {
  'def home():': "    global PREFIX\n    PREFIX = ''\n",
  'def products_index():': "    global PREFIX\n    PREFIX = ''\n",
  'def product_page(p):': "    global PREFIX\n    PREFIX = '../'\n",
  'def industries_index():': "    global PREFIX\n    PREFIX = ''\n",
  'def industry_page(i):': "    global PREFIX\n    PREFIX = '../'\n",
  'def solutions():': "    global PREFIX\n    PREFIX = ''\n",
  'def resources_index():': "    global PREFIX\n    PREFIX = ''\n",
  'def article_page(a):': "    global PREFIX\n    PREFIX = '../'\n",
  'def markets_index():': "    global PREFIX\n    PREFIX = ''\n",
  'def market_page(m):': "    global PREFIX\n    PREFIX = '../'\n",
  'def about():': "    global PREFIX\n    PREFIX = ''\n",
  'def contact():': "    global PREFIX\n    PREFIX = ''\n",
  'def quote():': "    global PREFIX\n    PREFIX = ''\n",
}
for k, v in targets.items():
    if s.count(k) == 1:
        s = s.replace(k + '\n', k + '\n' + v, 1)
s = s.replace('.factory information', 'factory information')
io.open(p, 'w', encoding='utf-8').write(s)
print('prefix fixes inserted')
