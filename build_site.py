# -*- coding: utf-8 -*-
"""Build the Corruline static B2B website."""
import os, json, html, re, datetime, email.utils
from content_data import PRODUCTS, INDUSTRIES, ARTICLES as _ALL_ARTICLES, MARKETS as _ALL_MARKETS
from deepen import apply_deepen
from flute_types_article import build_body as build_flute_types_body
from measure_box_article import build_body as build_measure_box_body
from ect_rating_article import build_body as build_ect_rating_body
from wall_strength_article import build_body as build_wall_strength_body
from box_size_chart_article import build_body as build_box_size_chart_body
from choose_flute_article import build_body as build_choose_flute_body
from box_weight_capacity_article import build_body as build_box_weight_capacity_body
from food_dubai_top10_article import build_body as build_food_dubai_top10_body
from food_dubai_top10_article import itemlist_schema as food_dubai_top10_itemlist_schema
from cardboard_china_top10_article import build_body as build_cardboard_china_top10_body
from cardboard_china_top10_article import itemlist_schema as cardboard_china_top10_itemlist_schema
from cosmetic_gift_box_top10_article import build_body as build_cosmetic_gift_box_top10_body
from cosmetic_gift_box_top10_article import itemlist_schema as cosmetic_gift_box_top10_itemlist_schema
from toy_car_packaging_top10_article import build_body as build_toy_car_packaging_top10_body
from toy_car_packaging_top10_article import itemlist_schema as toy_car_packaging_top10_itemlist_schema
from blind_box_packaging_top10_article import build_body as build_blind_box_packaging_top10_body
from blind_box_packaging_top10_article import itemlist_schema as blind_box_packaging_top10_itemlist_schema
from corrugated_display_top10_article import build_body as build_corrugated_display_top10_body
from corrugated_display_top10_article import itemlist_schema as corrugated_display_top10_itemlist_schema
from tea_set_packaging_top10_article import build_body as build_tea_set_packaging_top10_body
from tea_set_packaging_top10_article import itemlist_schema as tea_set_packaging_top10_itemlist_schema
from ceramic_packaging_top10_article import build_body as build_ceramic_packaging_top10_body
from ceramic_packaging_top10_article import itemlist_schema as ceramic_packaging_top10_itemlist_schema
from moving_boxes_top10_article import build_body as build_moving_boxes_top10_body
from moving_boxes_top10_article import itemlist_schema as moving_boxes_top10_itemlist_schema
from corrugated_file_box_top10_article import build_body as build_corrugated_file_box_top10_body
from corrugated_file_box_top10_article import itemlist_schema as corrugated_file_box_top10_itemlist_schema
from surprise_box_top10_article import build_body as build_surprise_box_top10_body
from surprise_box_top10_article import itemlist_schema as surprise_box_top10_itemlist_schema
from fruit_packaging_top10_article import build_body as build_fruit_packaging_top10_body
from fruit_packaging_top10_article import itemlist_schema as fruit_packaging_top10_itemlist_schema
from shoe_box_top10_article import build_body as build_shoe_box_top10_body
from shoe_box_top10_article import itemlist_schema as shoe_box_top10_itemlist_schema
from mailer_box_top10_article import build_body as build_mailer_box_top10_body
from mailer_box_top10_article import itemlist_schema as mailer_box_top10_itemlist_schema
from pack_shoes_article import build_body as build_pack_shoes_body
from fragile_pack_article import build_body as build_fragile_pack_body
from die_cut_box_top10_article import build_body as build_die_cut_box_top10_body
from die_cut_box_top10_article import itemlist_schema as die_cut_box_top10_itemlist_schema
from double_wall_upgrade_article import build_body as build_double_wall_upgrade_body
from gaylord_box_guide_article import build_body as build_gaylord_box_guide_body
from ship_candles_article import build_body as build_ship_candles_body
from rsc_box_design_article import build_body as build_rsc_box_design_body
from corrugated_pads_article import build_body as build_corrugated_pads_body
from snowboard_shipping_article import build_body as build_snowboard_shipping_body
from insulated_shipping_article import build_body as build_insulated_shipping_body
from top10_article import build_body as build_top10_body, itemlist_schema as top10_itemlist_schema
from singapore_top10_article import build_body as build_sg_top10_body, itemlist_schema as sg_top10_itemlist_schema
from dubai_top10_article import build_body as build_dubai_top10_body, itemlist_schema as dubai_top10_itemlist_schema
from heavy_duty_top10_article import build_body as build_heavy_duty_top10_body, itemlist_schema as heavy_duty_top10_itemlist_schema
from best_box_top10_article import build_body as build_best_box_top10_body, itemlist_schema as best_box_top10_itemlist_schema

# Published guides. Add new slugs here after the article data is ready.
ARTICLES = [a for a in _ALL_ARTICLES if a['slug'] in
            ('rsc-box-guide', 'flute-guide', 'ect-vs-burst', 'cost-factors', 'source-from-china',
             'top-carton-box-manufacturers-china',
             'top-carton-box-manufacturers-singapore',
             'top-carton-box-manufacturers-dubai',
             'top-heavy-duty-corrugated-box-manufacturers',
             'top-best-box-companies',
             'types-of-flutes-in-corrugated-boxes',
             'measure-corrugated-box',
             'ect-rating-chart',
             'single-vs-double-wall-weight-capacity',
             'corrugated-box-size-chart',
             'how-to-choose-the-right-flute',
             'how-much-weight-can-a-corrugated-box-hold',
             'top-food-packaging-companies-dubai',
             'top-cardboard-box-manufacturers-china',
             'top-cosmetic-gift-box-manufacturers',
             'top-toy-car-packaging-manufacturers',
             'top-blind-box-packaging-manufacturers',
             'top-corrugated-display-manufacturers',
             'top-tea-set-packaging-manufacturers',
             'top-ceramic-packaging-manufacturers',
             'top-moving-box-companies',
             'top-corrugated-file-box-manufacturers',
             'top-surprise-box-manufacturers',
             'top-fruit-packaging-companies',
             'top-shoe-box-manufacturers',
             'top-mailer-box-manufacturers',
             'how-to-pack-shoes-for-shipping',
             'how-to-pack-fragile-items-in-corrugated-boxes',
             'top-die-cut-box-manufacturers',
             'double-wall-corrugated-boxes-upgrade',
             'gaylord-box-bulk-buyers-guide',
             'how-to-ship-candles-case-pack',
             'corrugated-pads-layer-pads',
             'how-to-ship-a-snowboard-adjustable-carton',
             'insulated-shipping-boxes-spec')]

# Publish all 20 country market pages.
MARKETS = _ALL_MARKETS

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, 'assets', 'img')
PREFIX = ''
# Production URL. Override with env var SITE_URL if the site is served elsewhere.
SITE = {
    'url': os.environ.get('SITE_URL', 'https://corruline.com'),
    'name': 'Corruline',
    'email': 'bpf2000@foxmail.com',
    'whatsapp_display': '+86 150 9981 7100',
    'whatsapp_link': 'https://wa.me/8615099817100',
    'address': 'Building 22, No. 18 Linle Road, Longgang District, Shenzhen, Guangdong 518116, China',
    'moq': '5,000 units'
}

def esc(s):
    return html.escape(str(s), quote=True)

# ---------- normalize image names ----------
RENAMES = {
    'Photorealistic_wide_industrial_': 'factory-floor.png',
    'Photorealistic_product_photogr_': 'shipping-boxes.png',
    'Photorealistic_product_photo_o_': 'mailer-boxes.png',
    'Photorealistic_industrial_prod_': 'heavy-duty-boxes.png',
    'Photorealistic_photograph_insi_': 'flexo-printing.png',
    'Extreme_close_up_macro_photogr_': 'board-flutes.png',
    'Photorealistic_quality_control_': 'quality-testing.png',
    'Photorealistic_photograph_of_f_': 'container-loading.png',
}
if os.path.isdir(IMG):
    for f in os.listdir(IMG):
        for p, new in RENAMES.items():
            if f.startswith(p) and f != new:
                try:
                    os.rename(os.path.join(IMG, f), os.path.join(IMG, new))
                except OSError:
                    pass
                break

# Asset version stamp from the newest image file's mtime, used to bust caches.
def _img_ver():
    try:
        return str(int(max(os.path.getmtime(os.path.join(IMG, f))
                           for f in os.listdir(IMG) if f.endswith('.webp'))))
    except Exception:
        return '1'
IMG_VER = _img_ver()

def img(name, alt=''):
    if name == 'produce-packaging.png':
        name = 'shipping-boxes.png'
    name = name[:-4] + '.webp' if name.endswith('.png') else name
    return '<img src="%sassets/img/%s?v=%s" alt="%s" loading="lazy">' % (PREFIX, esc(name), IMG_VER, esc(alt))

# Cache-busting version stamp from the source file's modification time.
def asset_ver(rel):
    fp = os.path.join(ROOT, rel)
    try:
        return str(int(os.path.getmtime(fp)))
    except OSError:
        return '1'
JS_VER = asset_ver('assets/js/main.js')
CSS_VER = asset_ver('assets/css/style.css')

# ---------- navigation / chrome ----------
NAV = [
    ('Products', 'products.html'), ('Industries', 'industries.html'),
    ('Solutions', 'solutions.html'), ('Resources', 'resources.html'),
    ('Global Markets', 'markets.html'), ('About', 'about.html'), ('Contact', 'contact.html')
]

def header():
    links = ''.join('<a href="%s%s">%s</a>' % (PREFIX, u, t) for t, u in NAV)
    return '''
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="%sindex.html"><img src="%sassets/img/logo.svg" alt="Corruline - Corrugated Packaging Manufacturer" class="brand-logo"></a>
    <nav class="main-nav" aria-label="Main navigation">%s<a class="nav-cta" href="%squote.html">Get a Quote</a></nav>
    <button class="menu-toggle" aria-label="Menu" aria-expanded="false">&#9776;</button>
  </div>
</header>''' % (PREFIX, PREFIX, links, PREFIX)

def footer():
    prod = ''.join('<li><a href="%sproducts/%s.html">%s</a></li>' % (PREFIX, p['slug'], esc(p['title'])) for p in PRODUCTS[:6])
    ind = ''.join('<li><a href="%sindustries/%s.html">%s</a></li>' % (PREFIX, i['slug'], esc(i['title'])) for i in INDUSTRIES)
    res = ''.join('<li><a href="%sresources/%s.html">%s</a></li>' % (PREFIX, a['slug'], esc(a['title'][:38])) for a in ARTICLES[:6])
    return '''
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h4>Corruline</h4>
        <p>Chinese manufacturer of custom corrugated boxes, mailer boxes and retail packaging for B2B importers and brands worldwide. MOQ 5,000 units per design.</p>
        <p><a href="%squote.html" style="color:#fff;text-decoration:underline">Request a quote &rarr;</a></p>
      </div>
      <div><h4>Products</h4><ul>%s</ul></div>
      <div><h4>Solutions</h4><ul>%s</ul></div>
      <div><h4>Resources</h4><ul>%s</ul></div>
      <div class="footer-contact">
        <h4>Contact</h4>
        <div class="qr-pair">
          <a class="qr-item" href="%s" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">
            <img src="%sassets/img/whatsapp-qr.webp?v=%s" alt="WhatsApp QR code - scan to chat with Corruline">
            <span>WhatsApp</span>
          </a>
          <div class="qr-item">
            <img src="%sassets/img/wechat-qr.webp?v=%s" alt="WeChat QR code - scan to add Corruline on WeChat">
            <span>WeChat</span>
          </div>
        </div>
        <p class="qr-email">Email: <a href="mailto:%s">%s</a></p>
      </div>
    </div>
    <div class="footer-bottom">
      <div>&copy; <span id="year">2026</span> Corruline. All rights reserved.</div>
      <div>%s &nbsp;|&nbsp; <a href="mailto:%s">%s</a> &nbsp;|&nbsp; <a href="%s" target="_blank" rel="noopener">WhatsApp %s</a></div>
    </div>
  </div>
</footer>
<div class="float-contact" aria-label="Quick contact">
  <a class="float-btn float-wa" href="%s" target="_blank" rel="noopener" aria-label="Chat on WhatsApp" title="Chat on WhatsApp">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884"/></svg>
  </a>
  <a class="float-btn float-mail" href="mailto:%s" aria-label="Send us an email" title="Email us">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2Zm0 2v.4l9 5.4 9-5.4V8H3Zm18 2.6-8.48 5.09a1 1 0 0 1-1.04 0L3 10.6V18h18v-7.4Z"/></svg>
  </a>
  <a class="float-btn float-quote" href="%squote.html" aria-label="Get a quote" title="Get a quote">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 2H4a2 2 0 0 0-2 2v18l4-4h14a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2Zm-1 12H6v-2h13v2Zm0-4H6V8h13v2Zm0-4H6V4h13v2Z"/></svg>
  </a>
</div>
<script src="%sassets/js/main.js?v=%s"></script>
</body></html>''' % (PREFIX, prod, ind, res,
                     SITE['whatsapp_link'], PREFIX, IMG_VER,
                     PREFIX, IMG_VER, SITE['email'], SITE['email'],
                     esc(SITE['address']), SITE['email'], SITE['email'], SITE['whatsapp_link'], esc(SITE['whatsapp_display']),
                     SITE['whatsapp_link'], SITE['email'], PREFIX, PREFIX, JS_VER)

def breadcrumb(items):
    parts = ['<a href="%sindex.html">Home</a>' % PREFIX]
    for label, url in items:
        if url:
            parts.append('<a href="%s%s">%s</a>' % (PREFIX, url, esc(label)))
        else:
            parts.append('<span>%s</span>' % esc(label))
    return '<nav class="breadcrumbs container" aria-label="Breadcrumb">%s</nav>' % ' <span aria-hidden="true">/</span> '.join(parts)

def page(path, title, desc, body, schema=None, crumbs=None, og_type='website'):
    global PREFIX
    PREFIX = '../' * path.count('/')
    canonical = SITE['url'] + '/' + path
    ld = []
    if schema:
        ld.append(schema)
    crumbs = crumbs or []
    ld.append({
        '@type': 'BreadcrumbList',
        'itemListElement': [{'@type': 'ListItem', 'position': n+1, 'name': label,
                             'item': SITE['url'] + '/' + (url or path)}
                            for n, (label, url) in enumerate([('Home', 'index.html')] + crumbs)]
    })
    ldjson = json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False)
    body = apply_deepen(path, body)
    out = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s | Corruline</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<link rel="alternate" type="application/rss+xml" title="Corruline Packaging Guides" href="%sfeed.xml">
<link rel="icon" href="%sassets/img/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:site_name" content="Corruline">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">%s</script>
<link rel="stylesheet" href="%sassets/css/style.css?v=%s">
</head>
<body>
%s
<main>
%s
</main>
%s''' % (esc(title), esc(desc), canonical, PREFIX, PREFIX, og_type, esc(title), esc(desc), canonical, ldjson, PREFIX, CSS_VER, header(), body, footer())
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(out)
    return path

def faq_block(faqs):
    if not faqs:
        return ''
    items = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in faqs)
    return '<div class="faq">%s</div>' % items

def faq_schema(faqs):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q,
            'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}

def cta_band(title='Ready to quote your corrugated boxes?', text='Share your box dimensions, quantity and destination. MOQ 5,000 units per design.'):
    return '''
<section class="tint"><div class="container"><div class="cta-band">
  <div><h2>%s</h2><p>%s</p></div>
  <div style="display:flex;gap:12px;flex-wrap:wrap">
    <a class="btn btn-primary" href="%squote.html">Request a Quote</a>
    <a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">WhatsApp Us</a>
  </div>
</div></div></section>''' % (esc(title), esc(text), PREFIX, SITE['whatsapp_link'])

def sidebar(product_links, title='Related Products'):
    lis = ''.join('<li><a href="%sproducts/%s.html">%s</a></li>' % (PREFIX, slug, esc(nm)) for slug, nm in product_links)
    return '''<aside class="sidebar">
      <div class="card"><h3>%s</h3><ul>%s</ul></div>
      <div class="card"><h3>Talk to our sales team</h3><p style="font-size:14px;color:var(--muted)">Response by email or WhatsApp. Include your box size and quantity for a faster quotation.</p>
      <a class="btn btn-whatsapp btn-sm" href="%s" target="_blank" rel="noopener" style="width:100%%">WhatsApp %s</a>
      <p style="font-size:12px;color:var(--muted);margin-top:10px">MOQ %s per design</p></div>
    </aside>''' % (esc(title), lis, SITE['whatsapp_link'], esc(SITE['whatsapp_display']), SITE['moq'])

# ---------- HOME ----------
def home():
    global PREFIX
    PREFIX = ''
    prod_cards = ''.join('''<article class="card product-card">%s<div class="card-body"><h3><a href="%sproducts/%s.html">%s</a></h3><p>%s</p><span class="link-arrow">View details</span></div></article>''' %
        (img(p['image'], p['h1']), PREFIX, p['slug'], esc(p['title']), esc(p['intro'][:150] + '...')) for p in PRODUCTS[:4])
    apps = [('Contain', 'Shipping cartons engineered to move products through distribution and storage without damage.', 'contain'),
            ('Protect', 'Inserts, partitions and multi-wall boards that protect what is inside the carton.', 'protect'),
            ('Promote', 'Printed cartons and displays that turn packaging into a brand touchpoint.', 'promote')]
    app_cards = ''.join('''<div class="card"><div class="card-icon">%s</div><h3>%s</h3><p>%s</p><a class="link-arrow" href="%ssolutions.html#%s">Explore</a></div>''' %
        (['&#9635;','&#9673;','&#9733;'][n], t, esc(d), PREFIX, anchor) for n, (t, d, anchor) in enumerate(apps))
    ind_cards = ''.join('''<article class="card"><h3><a href="%sindustries/%s.html">%s</a></h3><p>%s</p><a class="link-arrow" href="%sindustries/%s.html">See solutions</a></article>''' %
        (PREFIX, i['slug'], esc(i['title']), esc(i['intro'][:130] + '...'), PREFIX, i['slug']) for i in INDUSTRIES[:6])
    regions = {}
    for m in MARKETS:
        regions.setdefault(m['region'], []).append(m)
    market_html = ''
    for r, items in regions.items():
        links = ''.join('<a href="%smarkets/%s.html">%s<span>Custom corrugated boxes</span></a>' % (PREFIX, m['slug'], esc(m['country'])) for m in items)
        market_html += '<div class="region-block"><h3>%s</h3><div class="market-list">%s</div></div>' % (esc(r), links)
    art_cards = ''.join('''<li><a href="%sresources/%s.html">%s</a></li>''' % (PREFIX, a['slug'], esc(a['title'])) for a in ARTICLES[:5])
    body = '''
<section class="hero"><div class="container hero-inner">
  <div>
    <span style="color:#e7b87a;letter-spacing:2px;font-size:12px;font-weight:800">CHINA CORRUGATED BOX MANUFACTURER</span>
    <h1>Custom Corrugated Boxes Built for Global B2B Buyers</h1>
    <p class="lead">Shipping boxes, mailer boxes and printed cartons manufactured in China for importers, distributors, brands and manufacturers in 20 target markets. MOQ 5,000 units per design.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="%squote.html">Get a Corrugated Box Quote</a>
      <a class="btn btn-ghost" href="%sproducts.html">Browse Products</a>
      <a class="btn btn-ghost" href="#size-matcher">Find My Box Size</a>
    </div>
    <div class="hero-proof">
      <div><strong>5,000</strong><span>Units MOQ per design</span></div>
      <div><strong>20</strong><span>Global markets served</span></div>
      <div><strong>Custom</strong><span>Sizes, flutes &amp; printing</span></div>
      <div><strong>Direct</strong><span>Factory supply from China</span></div>
    </div>
  </div>
  <div class="hero-media">%s</div>
</div></section>

<section class="alt"><div class="container"><div class="section-head">
  <span class="eyebrow">Packaging applications</span><h2>Corrugated packaging for every business need</h2>
  <p>Following the way packaging buyers think, we organise our capability around what a box must do, not only its shape.</p>
</div><div class="grid g3">%s</div></div></section>

<section><div class="container"><div class="section-head">
  <span class="eyebrow">Products</span><h2>Corrugated boxes and packaging we manufacture</h2>
  <p>From standard shipping cartons to custom printed mailers, every product is made to your specification and checked before shipment.</p>
</div><div class="grid g4">%s</div>
<div class="center" style="margin-top:32px"><a class="btn btn-outline" href="%sproducts.html">View all products</a></div></div></section>

<section class="tint"><div class="container"><div class="section-head">
  <span class="eyebrow">How we work</span><h2>From inquiry to container, clearly defined</h2>
  <p>A straightforward process designed for B2B procurement teams.</p>
</div><div class="steps">
  <div class="step"><h4>Inquiry</h4><p>Send size, quantity, board and destination.</p></div>
  <div class="step"><h4>Specification</h4><p>We confirm structure, flute and print details.</p></div>
  <div class="step"><h4>Sample</h4><p>Physical sample reviewed and approved.</p></div>
  <div class="step"><h4>Production</h4><p>Mass production with in-process checks.</p></div>
  <div class="step"><h4>Export</h4><p>Packing, documents and shipment arranged.</p></div>
</div></div></section>

<section class="alt"><div class="container"><div class="section-head">
  <span class="eyebrow">Industries</span><h2>Solutions by industry</h2>
  <p>Different products face different risks in transit. We design corrugated packaging around the conditions your goods actually see.</p>
</div><div class="grid g3">%s</div></div></section>

<section><div class="container"><div class="content-layout">
  <div><span class="eyebrow">Knowledge</span><h2>Technical guides for packaging buyers</h2>
  <p class="lead">Practical answers on box styles, board selection, strength testing and sourcing from China.</p>
  <ul class="article">%s</ul>
  <a class="link-arrow" href="%sresources.html">Visit the resource centre</a></div>
  <div class="card"><h3>Quick specification checklist</h3>
    <ul class="article"><li>Inside length x width x height</li><li>Box style and board / flute</li><li>Print colours and artwork</li><li>Quantity (MOQ 5,000)</li><li>Destination country</li><li>Product weight and stacking need</li></ul>
    <a class="btn btn-primary btn-sm" href="%squote.html" style="width:100%%;margin-top:8px">Send your specification</a>
  </div>
</div></div></section>

<section class="tint"><div class="container"><div class="section-head">
  <span class="eyebrow">Global Markets</span><h2>Serving importers in 20 target countries</h2>
  <p>Every market page explains the local demand profile, product fit and the real logistics route from our production base in China. We do not claim local factories, offices or warehouses.</p>
</div>%s</div></section>

%s
''' % (PREFIX, PREFIX, img('factory-floor.png', 'Corrugated box manufacturing workshop'), app_cards, prod_cards, PREFIX, ind_cards, art_cards, PREFIX, PREFIX, market_html, cta_band())
    schema = {
        '@type': 'Organization', '@id': SITE['url'] + '/#org',
        'name': SITE['name'], 'url': SITE['url'], 'foundingDate': '2008',
        'description': 'Manufacturer of custom corrugated boxes, mailer boxes and printed cartons for B2B buyers.',
        'email': SITE['email'], 'telephone': SITE['whatsapp_display'],
        'address': {'@type': 'PostalAddress', 'streetAddress': SITE['address'], 'addressCountry': 'CN'},
        'contactPoint': {
            '@type': 'ContactPoint', 'contactType': 'sales',
            'email': SITE['email'], 'telephone': SITE['whatsapp_display'],
            'availableLanguage': ['English', 'Chinese'],
            'areaServed': ['North America', 'Europe', 'Oceania', 'Asia', 'Middle East', 'Africa']
        },
        'knowsAbout': [
            'corrugated boxes', 'shipping boxes', 'mailer boxes', 'custom printed cartons',
            'double wall and triple wall corrugated board', 'E flute', 'B flute', 'C flute',
            'RSC regular slotted cartons', 'die-cut packaging', 'corrugated inserts and partitions',
            'e-commerce packaging', 'produce packaging', 'heavy duty cartons'
        ]
    }
    website = {'@type': 'WebSite', '@id': SITE['url'] + '/#website', 'url': SITE['url'], 'name': SITE['name'], 'publisher': {'@id': SITE['url'] + '/#org'}}
    page('index.html', 'Corrugated Box Manufacturer | Custom Shipping & Mailer Boxes', 
         'Corruline is a Chinese corrugated box manufacturer supplying custom shipping boxes, mailer boxes and printed cartons to B2B buyers in 20 countries. MOQ 5,000 units.',
         body, schema=website, crumbs=[])
    # add Organization to home schema separately by rewriting
    p = os.path.join(ROOT, 'index.html')
    s = open(p, encoding='utf-8').read()
    s = s.replace('"@graph": [', '"@graph": [' + json.dumps(schema, ensure_ascii=False) + ',', 1)
    open(p, 'w', encoding='utf-8').write(s)

# ---------- PRODUCTS ----------
def products_index():
    global PREFIX
    PREFIX = ''
    cards = ''.join('''<article class="card product-card">%s<div class="card-body"><h3><a href="%sproducts/%s.html">%s</a></h3><p>%s</p><span class="link-arrow">View product</span></div></article>''' %
        (img(p['image'], p['h1']), PREFIX, p['slug'], esc(p['title']), esc(p['intro'][:160] + '...')) for p in PRODUCTS)
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Products</div>
<h1>Corrugated Boxes &amp; Packaging Products</h1>
<p>Custom corrugated shipping boxes, mailer boxes, heavy-duty cartons and printed packaging manufactured in China. MOQ 5,000 units per design.</p></div></section>
<section><div class="container"><div class="grid g3">%s</div></div></section>
%s''' % (breadcrumb([('Products', '')]), cards, cta_band())
    page('products.html', 'Corrugated Box Products | Custom Packaging Manufacturer',
         'Explore custom corrugated shipping boxes, mailer boxes, heavy-duty cartons, printed boxes and protective packaging. Factory supply, MOQ 5,000.',
         body, crumbs=[('Products', '')])

def product_page(p):
    global PREFIX
    PREFIX = '../'
    feats = ''.join('<div class="feature-item"><h3>%s</h3><p>%s</p></div>' % (esc(t), esc(d)) for t, d in p['features'])
    struct_rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(esc(x) for x in r) for r in p['structures'])
    spec_rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (esc(a), esc(b)) for a, b in p['specs'])
    related = [(x['slug'], x['title']) for x in PRODUCTS if x['slug'] != p['slug']][:5]
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Products / %s</div>
<h1>%s</h1><p>%s</p></div></section>
%s
<section><div class="container content-layout"><article class="article">
  <h2>Product overview</h2><p class="lead">%s</p>
  <h2>Key features</h2><div class="grid g2">%s</div>
  <h2>Box types and structures</h2>
  <table><thead><tr><th>Structure</th><th>Description</th><th>Typical use</th></tr></thead><tbody>%s</tbody></table>
  <h2>Specification and customization</h2>
  <table><thead><tr><th>Item</th><th>Options / requirement</th></tr></thead><tbody>%s</tbody></table>
  <div class="note">All specifications, lead times and test values are confirmed against your drawing, sample and order. We do not publish unverified performance figures.</div>
  <h2>Frequently asked questions</h2>%s
</article>%s</div></section>
%s''' % (breadcrumb([('Products', 'products.html'), (p['title'], '')]), esc(p['title']), esc(p['h1']), esc(p['intro'][:200]),
         '<section style="padding:34px 0 0"><div class="container">' + img(p['image'], p['h1']) + '</div></section>',
         esc(p['intro']), feats, struct_rows, spec_rows, faq_block(p['faq']), sidebar(related), cta_band())
    schema = {'@type': 'Product', 'name': p['h1'], 'description': p['intro'],
              'brand': {'@type': 'Brand', 'name': 'Corruline'},
              'manufacturer': {'@id': SITE['url'] + '/#org'},
              'audience': {'@type': 'BusinessAudience'},
              'url': SITE['url'] + '/products/' + p['slug'] + '.html'}
    path = 'products/%s.html' % p['slug']
    page(path, p['h1'], p['meta'], body, schema=faq_schema(p['faq']), crumbs=[('Products', 'products.html'), (p['title'], '')])
    fp = os.path.join(ROOT, path)
    s = open(fp, encoding='utf-8').read()
    s = s.replace('"@graph": [', '"@graph": [' + json.dumps(schema, ensure_ascii=False) + ',', 1)
    open(fp, 'w', encoding='utf-8').write(s)

# ---------- INDUSTRIES ----------
def industries_index():
    global PREFIX
    PREFIX = ''
    cards = ''.join('''<article class="card product-card">%s<div class="card-body"><h3><a href="%sindustries/%s.html">%s</a></h3><p>%s</p><span class="link-arrow">View solutions</span></div></article>''' %
        (img(i['image'], i['h1']), PREFIX, i['slug'], esc(i['title']), esc(i['intro'][:150] + '...')) for i in INDUSTRIES)
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Industries</div>
<h1>Industries We Serve</h1><p>Corrugated packaging solutions built around the handling, protection and presentation needs of specific industries.</p></div></section>
<section><div class="container"><div class="grid g3">%s</div></div></section>
%s''' % (breadcrumb([('Industries', '')]), cards, cta_band())
    page('industries.html', 'Industries Served | Corrugated Packaging Solutions',
         'Corrugated packaging for e-commerce, food and beverage, agriculture, electronics, automotive and retail industries. Custom boxes, MOQ 5,000.',
         body, crumbs=[('Industries', '')])

def industry_page(i):
    global PREFIX
    PREFIX = '../'
    needs = ''.join('<div class="feature-item"><h3>%s</h3><p>%s</p></div>' % (esc(t), esc(d)) for t, d in i['needs'])
    plinks = [(p['slug'], p['title']) for p in PRODUCTS if p['slug'] in i['products']]
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Industries / %s</div>
<h1>%s</h1><p>%s</p></div></section>
<section style="padding:34px 0 0"><div class="container">%s</div></section>
<section><div class="container content-layout"><article class="article">
<h2>What this market needs from corrugated packaging</h2><div class="grid g2">%s</div>
<h2>Recommended products</h2>
<ul>%s</ul>
<h2>How we support your programme</h2>
<p>We start from your product dimensions, weight and distribution route, then confirm board grade, box structure, printing and internal protection. A physical sample is approved before production. Every order has a minimum of %s units per design, and export documents and shipping terms are agreed before dispatch.</p>
<div class="note">Material compliance, test requirements and delivery terms depend on the destination market and are confirmed in writing for each project.</div>
</article>%s</div></section>
%s''' % (breadcrumb([('Industries', 'industries.html'), (i['title'], '')]), esc(i['title']), esc(i['h1']), esc(i['intro']),
         img(i['image'], i['h1']), needs,
         ''.join('<li><a href="%sproducts/%s.html">%s</a></li>' % (PREFIX, s, esc(n)) for s, n in plinks), SITE['moq'],
         sidebar(plinks), cta_band())
    page('industries/%s.html' % i['slug'], i['h1'], i['meta'], body, crumbs=[('Industries', 'industries.html'), (i['title'], '')])

# ---------- SOLUTIONS ----------
def solutions():
    global PREFIX
    PREFIX = ''
    blocks = [('contain','Contain','Shipping cartons built to move goods through warehouses, ports and last-mile networks. Reliable dimensions, consistent board and efficient pallet patterns.'),
              ('protect','Protect','Inserts, partitions, layer pads and multi-wall constructions that reduce damage from movement, stacking and handling.'),
              ('promote','Promote','Printed cartons, mailers and retail displays that carry your brand from the distribution centre to the shelf.')]
    secs = ''.join('''<div id="%s" style="margin-bottom:34px"><h3>%s</h3><p>%s</p><a class="link-arrow" href="%sproducts.html">Explore products</a></div>''' %
        (a, t, esc(d), PREFIX) for a, t, d in blocks)
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Solutions</div>
<h1>Corrugated Packaging Solutions</h1><p>We organise our manufacturing capability the way buyers specify packaging: by what the box must contain, protect and promote.</p></div></section>
<section><div class="container content-layout"><article class="article">%s
<h2>By industry</h2><p>Each industry has different handling and presentation requirements. Start from the industry page that matches your business, then follow the linked product pages.</p>
<ul>%s</ul>
<h2>By board and structure</h2><p>Single wall, double wall and triple wall constructions; E, B and C flute; RSC, die-cut, mailer, full overlap and display structures. Selection is based on product weight, box size, stack height and print requirement.</p>
<a class="link-arrow" href="%sresources/flute-guide.html">Read the flute selection guide</a>
</article>%s</div></section>
%s''' % (breadcrumb([('Solutions', '')]), secs,
         ''.join('<li><a href="%sindustries/%s.html">%s</a></li>' % (PREFIX, i['slug'], esc(i['title'])) for i in INDUSTRIES),
         PREFIX, sidebar([(p['slug'], p['title']) for p in PRODUCTS[:5]]), cta_band())
    page('solutions.html', 'Corrugated Packaging Solutions | Contain, Protect, Promote',
         'Custom corrugated solutions organised by application: contain, protect and promote. Industry-specific packaging from a China manufacturer.',
         body, crumbs=[('Solutions', '')])

# ---------- RESOURCES ----------
def resources_index():
    global PREFIX
    PREFIX = ''
    rows = ''.join('''<tr><td><a href="%sresources/%s.html">%s</a></td><td>%s</td></tr>''' % (PREFIX, a['slug'], esc(a['title']), esc(a['meta'][:90] + '...')) for a in ARTICLES)
    rows = '''<tr><td><a href="%sresources/glossary.html">Corrugated Packaging Glossary</a></td><td>Plain-English definitions of RSC, E/B/C flute, ECT, burst strength, die-cut, linerboard and 20+ packaging terms.</td></tr>''' % PREFIX + rows
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Resources</div>
<h1>Resources &amp; Packaging Guides</h1><p>Technical explanations and buyer guides on corrugated boxes, board selection, strength testing and sourcing from China.</p></div></section>
<section><div class="container"><table class="article" style="background:#fff;border:1px solid var(--line);padding:20px;border-radius:10px">
<thead><tr><th>Guide</th><th>What it covers</th></tr></thead><tbody>%s</tbody></table></div></section>
%s''' % (breadcrumb([('Resources', '')]), rows, cta_band())
    page('resources.html', 'Corrugated Packaging Resources | Technical Guides',
         'Free technical guides on RSC boxes, flute selection, ECT and burst testing, box measurement, sourcing from China and export packaging.',
         body, crumbs=[('Resources', '')])

def article_page(a):
    global PREFIX
    PREFIX = '../'
    secs = ''.join('<h2>%s</h2><p>%s</p>' % (esc(h), esc(t)) for h, t in a['sections'])
    related = [(p['slug'], p['title']) for p in PRODUCTS[:5]]
    crumbs = [('Resources', 'resources.html'), (a['title'], '')]
    if a.get('custom_builder') in ('top10', 'singapore_top10', 'dubai_top10', 'heavy_duty_top10', 'best_box_top10', 'flute_types', 'measure_box', 'ect_rating', 'wall_strength', 'box_size_chart', 'choose_flute', 'box_weight_capacity', 'food_dubai_top10', 'cardboard_china_top10', 'cosmetic_gift_box_top10', 'toy_car_packaging_top10', 'blind_box_packaging_top10', 'corrugated_display_top10', 'tea_set_packaging_top10', 'ceramic_packaging_top10', 'moving_boxes_top10', 'corrugated_file_box_top10', 'surprise_box_top10', 'fruit_packaging_top10', 'shoe_box_top10', 'mailer_box_top10', 'pack_shoes', 'fragile_pack', 'die_cut_box_top10', 'double_wall_upgrade', 'gaylord_box_guide', 'ship_candles', 'rsc_box_design', 'corrugated_pads', 'snowboard_shipping', 'insulated_shipping'):
        custom_body = (build_sg_top10_body if a.get('custom_builder') == 'singapore_top10'
                       else build_dubai_top10_body if a.get('custom_builder') == 'dubai_top10'
                       else build_heavy_duty_top10_body if a.get('custom_builder') == 'heavy_duty_top10'
                       else build_best_box_top10_body if a.get('custom_builder') == 'best_box_top10'
                       else build_flute_types_body if a.get('custom_builder') == 'flute_types'
                       else build_measure_box_body if a.get('custom_builder') == 'measure_box'
                       else build_ect_rating_body if a.get('custom_builder') == 'ect_rating'
                       else build_wall_strength_body if a.get('custom_builder') == 'wall_strength'
                       else build_box_size_chart_body if a.get('custom_builder') == 'box_size_chart'
                       else build_choose_flute_body if a.get('custom_builder') == 'choose_flute'
                       else build_box_weight_capacity_body if a.get('custom_builder') == 'box_weight_capacity'
                       else build_food_dubai_top10_body if a.get('custom_builder') == 'food_dubai_top10'
                       else build_cardboard_china_top10_body if a.get('custom_builder') == 'cardboard_china_top10'
                       else build_cosmetic_gift_box_top10_body if a.get('custom_builder') == 'cosmetic_gift_box_top10'
                       else build_toy_car_packaging_top10_body if a.get('custom_builder') == 'toy_car_packaging_top10'
                       else build_blind_box_packaging_top10_body if a.get('custom_builder') == 'blind_box_packaging_top10'
                       else build_corrugated_display_top10_body if a.get('custom_builder') == 'corrugated_display_top10'
                       else build_tea_set_packaging_top10_body if a.get('custom_builder') == 'tea_set_packaging_top10'
                       else build_ceramic_packaging_top10_body if a.get('custom_builder') == 'ceramic_packaging_top10'
                       else build_moving_boxes_top10_body if a.get('custom_builder') == 'moving_boxes_top10'
                       else build_corrugated_file_box_top10_body if a.get('custom_builder') == 'corrugated_file_box_top10'
                       else build_surprise_box_top10_body if a.get('custom_builder') == 'surprise_box_top10'
                       else build_fruit_packaging_top10_body if a.get('custom_builder') == 'fruit_packaging_top10'
                       else build_shoe_box_top10_body if a.get('custom_builder') == 'shoe_box_top10'
                       else build_mailer_box_top10_body if a.get('custom_builder') == 'mailer_box_top10'
                       else build_pack_shoes_body if a.get('custom_builder') == 'pack_shoes'
                       else build_fragile_pack_body if a.get('custom_builder') == 'fragile_pack'
                       else build_die_cut_box_top10_body if a.get('custom_builder') == 'die_cut_box_top10'
                       else build_double_wall_upgrade_body if a.get('custom_builder') == 'double_wall_upgrade'
                       else build_gaylord_box_guide_body if a.get('custom_builder') == 'gaylord_box_guide'
                       else build_ship_candles_body if a.get('custom_builder') == 'ship_candles'
                       else build_rsc_box_design_body if a.get('custom_builder') == 'rsc_box_design'
                       else build_corrugated_pads_body if a.get('custom_builder') == 'corrugated_pads'
                       else build_snowboard_shipping_body if a.get('custom_builder') == 'snowboard_shipping'
                       else build_insulated_shipping_body if a.get('custom_builder') == 'insulated_shipping'
                       else build_top10_body)(PREFIX, esc)
        body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Resources / Article</div>
<h1>%s</h1><p>%s</p></div></section>
<section><div class="container content-layout"><article class="article">
%s
<p style="font-size:13px;color:var(--muted)">This guide is provided for general B2B packaging information. Product specifications, test values and compliance requirements are confirmed per order.</p>
</article>%s</div></section>
%s''' % (breadcrumb(crumbs), esc(a['title']), esc(a['meta']),
         custom_body, sidebar(related), cta_band())
    else:
        guide_order = ('rsc-box-guide', 'flute-guide', 'types-of-flutes-in-corrugated-boxes',
                       'single-double-triple-wall', 'ect-vs-burst', 'source-from-china')
        guide_titles = {x['slug']: x['title'] for x in ARTICLES}
        guides = [(s, guide_titles[s]) for s in guide_order if s in guide_titles and s != a['slug']][:4]
        guide_html = '<h2>Related guides</h2><ul>%s</ul>' % ''.join(
            '<li><a href="../resources/%s.html">%s</a></li>' % (s, esc(t)) for s, t in guides)
        body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Resources / Article</div>
<h1>%s</h1><p>%s</p></div></section>
<section style="padding:34px 0 0"><div class="container">%s</div></section>
<section><div class="container content-layout"><article class="article">
<p class="lead">%s</p>%s
%s
<h2>FAQ</h2>%s
<p style="font-size:13px;color:var(--muted)">This guide is provided for general B2B packaging information. Product specifications, test values and compliance requirements are confirmed per order.</p>
</article>%s</div></section>
%s''' % (breadcrumb(crumbs), esc(a['title']), esc(a['meta']),
         img(a['image'], a['title']), esc(a['intro']), secs, guide_html,
         faq_block(a['faq']), sidebar(related), cta_band())
    schema = {'@type': 'Article', 'headline': a['title'], 'description': a['meta'],
              'publisher': {'@id': SITE['url'] + '/#org'}, 'author': {'@id': SITE['url'] + '/#org'},
              'datePublished': a.get('date_published', '2026-12-14'),
              'dateModified': a.get('date_modified', '2026-12-14'),
              'inLanguage': 'en', 'articleSection': 'Corrugated Packaging Guide',
              'about': {'@type': 'Thing', 'name': 'corrugated packaging'},
              'mainEntityOfPage': SITE['url'] + '/resources/' + a['slug'] + '.html'}
    schemas = [schema]
    if a.get('faq'):
        schemas.append(faq_schema(a['faq']))
    if a.get('itemlist'):
        itemlist_fn = {
            'singapore_top10': sg_top10_itemlist_schema,
            'dubai_top10': dubai_top10_itemlist_schema,
            'heavy_duty_top10': heavy_duty_top10_itemlist_schema,
            'best_box_top10': best_box_top10_itemlist_schema,
            'food_dubai_top10': food_dubai_top10_itemlist_schema,
            'cardboard_china_top10': cardboard_china_top10_itemlist_schema,
            'cosmetic_gift_box_top10': cosmetic_gift_box_top10_itemlist_schema,
            'toy_car_packaging_top10': toy_car_packaging_top10_itemlist_schema,
            'blind_box_packaging_top10': blind_box_packaging_top10_itemlist_schema,
            'corrugated_display_top10': corrugated_display_top10_itemlist_schema,
            'tea_set_packaging_top10': tea_set_packaging_top10_itemlist_schema,
            'ceramic_packaging_top10': ceramic_packaging_top10_itemlist_schema,
            'moving_boxes_top10': moving_boxes_top10_itemlist_schema,
            'corrugated_file_box_top10': corrugated_file_box_top10_itemlist_schema,
            'surprise_box_top10': surprise_box_top10_itemlist_schema,
            'fruit_packaging_top10': fruit_packaging_top10_itemlist_schema,
            'shoe_box_top10': shoe_box_top10_itemlist_schema,
            'mailer_box_top10': mailer_box_top10_itemlist_schema,
            'die_cut_box_top10': die_cut_box_top10_itemlist_schema
        }.get(a.get('custom_builder'), top10_itemlist_schema)
        schemas.append(itemlist_fn(SITE['url']))
    path = 'resources/%s.html' % a['slug']
    page(path, a['title'], a['meta'], body, crumbs=crumbs)
    fp = os.path.join(ROOT, path)
    s = open(fp, encoding='utf-8').read()
    for sc in schemas:
        s = s.replace('"@graph": [', '"@graph": [' + json.dumps(sc, ensure_ascii=False) + ',', 1)
    open(fp, 'w', encoding='utf-8').write(s)

# ---------- MARKETS ----------
def markets_index():
    global PREFIX
    PREFIX = ''
    regions = {}
    for m in MARKETS:
        regions.setdefault(m['region'], []).append(m)
    html_blocks = ''
    for r, items in regions.items():
        links = ''.join('<a href="%smarkets/%s.html">%s<span>%s</span></a>' % (PREFIX, m['slug'], esc(m['country']), esc(m['region'])) for m in items)
        html_blocks += '<div class="region-block"><h3>%s</h3><div class="market-list">%s</div></div>' % (esc(r), links)
    faq = [
        ['Do you have a factory or office in my country?', 'No. All products are manufactured in China and exported. We do not claim a local factory, office, warehouse or local staff in any target country.'],
        ['Can you ship to my country?', 'We serve the 20 countries listed on this page. Shipping routes, ports, transit time and trade terms are confirmed per order with your freight forwarder.'],
        ['What is the minimum order quantity?', 'The MOQ is 5,000 units per design for custom corrugated boxes.'],
        ['Are the market pages based on verified data?', 'Each page describes demand drivers and logistics considerations. Trade figures should be checked against current HS 481910 data from UN Comtrade or ITC Trade Map before commercial decisions.']
    ]
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Global Markets</div>
<h1>Global Markets We Serve</h1><p>Corruline manufactures corrugated packaging in China and exports to 20 target countries. Each market page explains local demand, product fit and the real shipping route.</p></div></section>
<section><div class="container">%s</div></section>
<section class="alt"><div class="container content-layout"><article class="article"><h2>Sourcing from China: common questions</h2>%s</article>%s</div></section>
%s''' % (breadcrumb([('Global Markets', '')]), html_blocks, faq_block(faq), sidebar([(p['slug'], p['title']) for p in PRODUCTS[:5]]), cta_band())
    page('markets.html', 'Global Markets | Corrugated Boxes Exported from China',
         'Custom corrugated boxes exported from China to 20 markets: United States, Canada, UK, Europe, Australia, Middle East, South Africa and Mongolia.',
         body, schema=faq_schema(faq), crumbs=[('Global Markets', '')])

def market_page(m):
    global PREFIX
    PREFIX = '../'
    plinks = [(p['slug'], p['title']) for p in PRODUCTS if p['slug'] in m['products']]
    ind_html = ''.join('<span class="tag">%s</span>' % esc(x) for x in m['industries'])
    faq = [
        ['Do you have a local factory, office or warehouse in %s?' % m['country'], 'No. All boxes are manufactured at our production base in China and exported. We do not claim a local facility, local phone number or local team in %s.' % m['country']],
        ['What is the MOQ for orders to %s?' % m['country'], 'The minimum order quantity is %s per design. Mixed designs can be discussed, but each design has its own minimum.' % SITE['moq']],
        ['How is shipping to %s arranged?' % m['country'], '%s Transit time, freight cost and delivery terms depend on the carrier schedule, season and customs clearance, and are confirmed per order.' % esc(m['logistics'])],
        ['Can you produce custom printed boxes for %s?' % m['country'], 'Yes. We supply printed shipping cartons, mailers and retail packaging. Printing method, artwork requirements and colour approval are agreed before production.'],
        ['What documents are needed to import into %s?' % m['country'], 'A commercial invoice, packing list and bill of lading are standard. Your customs broker can confirm destination-specific requirements, duties and product labelling rules.'],
        ['How do I get a quotation?', 'Send your box dimensions, quantity, board or flute requirement, printing details and destination through the quote form or WhatsApp. We will confirm missing specifications with you.']
    ]
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Global Markets / %s</div>
<h1>%s</h1><p>Custom corrugated packaging manufactured in China for importers, distributors, manufacturers and brands in %s. Share your box dimensions, board requirements and order quantity to receive a tailored quotation.</p>
<div style="margin-top:18px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-primary" href="%squote.html">Request a Corrugated Box Quote</a><a class="btn btn-ghost" href="%sproducts.html">Explore Products</a></div></div></section>
<section><div class="container"><div class="facts">
<div class="fact"><strong>%s</strong><span>Units MOQ per design</span></div>
<div class="fact"><strong>China</strong><span>Production base</span></div>
<div class="fact"><strong>Custom</strong><span>Sizes, board &amp; print</span></div>
<div class="fact"><strong>Export</strong><span>Documented shipment</span></div>
</div></div></section>
<section><div class="container content-layout"><article class="article">
<h2>Market demand in %s</h2><p class="lead">%s</p><p>%s</p>
<h2>Key buyer groups</h2><p>%s</p><div>%s</div>
<h2>Product solutions</h2><p>Based on the demand profile in %s, the following product ranges are the most relevant starting point. Each is made to your dimensions and board requirement.</p>
<ul>%s</ul>
<h2>Importing from China</h2><p>%s</p>
<h2>Specifications and customization</h2><p>We confirm inside dimensions, board layers, E / B / C flute selection, liner combinations, printing, die-cutting, hand holes, vents and partitions against your drawing or sample. Strength-related requirements such as ECT, burst or box compression are defined and tested per order.</p>
<h2>Transport and delivery</h2><p>%s</p>
<div class="note">%s</div>
<h2>Quality and testing</h2><p>Incoming material checks, dimensional verification, print approval and in-process inspection are standard. Test reports are provided against the agreed specification; no untested performance values are claimed.</p>
<h2>Frequently asked questions</h2>%s
</article>%s</div></section>
%s''' % (breadcrumb([('Global Markets', 'markets.html'), (m['country'], '')]), esc(m['country']), esc(m['h1']), esc(m['country']), PREFIX, PREFIX,
         SITE['moq'], esc(m['country']), esc(m['intro']), esc(m['demand']), esc(m['buyer']), ind_html, esc(m['country']),
         ''.join('<li><a href="%sproducts/%s.html">%s</a></li>' % (PREFIX, s, esc(n)) for s, n in plinks),
         esc(m['intro']), esc(m['logistics']), esc(m['research']), faq_block(faq), sidebar(plinks), cta_band())
    schema = {'@type': 'Service', 'name': 'Corrugated box supply to ' + m['country'],
              'provider': {'@id': SITE['url'] + '/#org'}, 'description': m['intro'],
              'areaServed': {'@type': 'Country', 'name': m['country']}}
    path = 'markets/%s.html' % m['slug']
    page(path, m['h1'], 'Custom corrugated boxes for businesses in %s. Manufactured in China for importers and brands, with export shipping and MOQ 5,000. Get a quote.' % m['country'],
         body, schema=faq_schema(faq), crumbs=[('Global Markets', 'markets.html'), (m['country'], '')])
    fp = os.path.join(ROOT, path)
    s = open(fp, encoding='utf-8').read()
    s = s.replace('"@graph": [', '"@graph": [' + json.dumps(schema, ensure_ascii=False) + ',', 1)
    open(fp, 'w', encoding='utf-8').write(s)

# ---------- ABOUT / CONTACT / QUOTE ----------
def about():
    global PREFIX
    PREFIX = ''
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / About Us</div>
<h1>About Corruline</h1><p>Founded in 2008 in Shenzhen, China. A B2B corrugated packaging brand focused on custom manufacturing and export supply to international buyers.</p></div></section>
<section style="padding:34px 0 0"><div class="container">%s</div></section>
<section><div class="container content-layout"><article class="article">
<h2>Our focus</h2><p class="lead">Founded in 2008, Corruline is dedicated to one product family: corrugated packaging. We do not sell rigid boxes, jewellery boxes, gift boxes or paper bags. This focus lets us keep specifications, production and quality checks consistent for buyers who purchase boxes in container-load quantities.</p>
<h2>What we supply</h2><p>Corrugated shipping boxes, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, produce packaging, inserts and partitions, and protective paperboard components. Every design is made to customer dimensions, board grade and print requirements.</p>
<h2>How we work with buyers</h2><p>We work from a clear specification: inside dimensions, quantity, board or flute, printing, destination and the load the box must carry. A physical sample is approved before production. Inspection records and any agreed test reports accompany the project. Export documents and trade terms are agreed before shipment.</p>
<h2>Commercial terms</h2><p>The minimum order quantity is %s per design. Sample cost, production lead time, payment terms and shipping arrangements are confirmed in writing per order. We do not publish unverified certifications, factory scale claims or customer case studies.</p>
<h2>Global reach</h2><p>Our website covers 20 target countries across North America, Europe, Oceania, the Middle East, Africa and Asia. Each market page explains how goods move from our production base in China to the destination, without implying local facilities we do not have.</p>
<div class="note">Company registration details, certifications andfactory information can be added here once verified documents are supplied. We have deliberately left out claims that cannot be substantiated.</div>
</article>%s</div></section>
%s''' % (breadcrumb([('About', '')]), img('factory-floor.png', 'Corruline corrugated box production workshop'), SITE['moq'],
         sidebar([(p['slug'], p['title']) for p in PRODUCTS[:5]]), cta_band())
    page('about.html', 'About Corruline | Corrugated Packaging Manufacturer',
         'Learn about Corruline: a B2B corrugated packaging manufacturer in China supplying custom boxes to 20 global markets. MOQ 5,000.',
         body, crumbs=[('About', '')])

def quote_form():
    return '''
<form class="form-card" id="inquiry-form" onsubmit="return false">
  <div class="form-grid">
    <div><label for="inq-name">Your Name *</label><input id="inq-name" type="text" placeholder="Full name"></div>
    <div><label for="inq-company">Company</label><input id="inq-company" type="text" placeholder="Company name"></div>
    <div><label for="inq-whatsapp">Phone or WhatsApp number</label><input id="inq-whatsapp" type="text" placeholder="+86 ... or your country code"></div>
    <div><label for="inq-email">Your Email</label><input id="inq-email" type="email" placeholder="name@company.com"></div>
    <div class="full"><label for="inq-message">Box size / message</label><textarea id="inq-message" placeholder="Inside dimensions, board or flute, printing needs, destination port, or anything else we should know."></textarea></div>
    <div class="full"><label for="inq-files">Attach artwork or drawing (optional)</label>
      <label class="file-drop" for="inq-files">
        <input id="inq-files" type="file" multiple accept=".pdf,.ai,.cdr,.eps,.dxf,.dwg,.jpg,.jpeg,.png,.tif,.tiff,.bmp,.zip,.doc,.docx,.xls,.xlsx,.txt,.svg">
        <span class="file-drop-text"><strong>Click to choose files</strong> or drag and drop here</span>
        <span class="file-drop-hint">PDF, AI, CDR, EPS, DXF, JPG, PNG, ZIP, Office files &middot; up to 5 files, 10 MB each</span>
      </label>
      <ul class="file-list" id="file-list"></ul>
    </div>
  </div>
  <div style="position:absolute;left:-9999px" aria-hidden="true"><label for="inq-website">Website</label><input id="inq-website" type="text" tabindex="-1" autocomplete="off"></div>
  <p class="form-note">Please provide either a phone/WhatsApp number or your email. You may send partial details; our sales team will confirm the missing specifications. MOQ is 5,000 units per design. You can attach your artwork, drawing or specification sheet directly above &mdash; no need to send a separate email.</p>
  <div class="form-actions">
    <button type="button" class="btn btn-primary" id="send-email">Send Inquiry</button>
    <button type="button" class="btn btn-whatsapp" id="send-whatsapp">Send via WhatsApp</button>
  </div>
  <div class="form-status" id="form-status"></div>
</form>'''

def contact():
    global PREFIX
    PREFIX = ''
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Contact</div>
<h1>Contact Corruline</h1><p>Tell us what box you need. Our sales team will confirm specifications, MOQ and shipping details by email or WhatsApp.</p></div></section>
<section><div class="container content-layout">
<div>
  <h2>Send an inquiry</h2>
  %s
</div>
<aside class="sidebar">
  <div class="card"><h3>Contact details</h3>
    <ul class="contact-list">
      <li><strong>Email</strong><a href="mailto:%s">%s</a></li>
      <li><strong>Phone / WhatsApp / WeChat</strong><a href="%s" target="_blank" rel="noopener">%s</a></li>
      <li><strong>Factory address</strong>%s</li>
      <li><strong>Minimum order</strong>%s per design</li>
    </ul>
    <a class="btn btn-whatsapp btn-sm" href="%s" target="_blank" rel="noopener" style="width:100%%">Chat on WhatsApp</a>
  </div>
  <div class="card"><h3>What to include</h3><ul class="article"><li>Inside box dimensions</li><li>Quantity and destination</li><li>Board / flute requirement</li><li>Printing and artwork</li><li>Product weight</li></ul></div>
</aside>
</div></section>
''' % (breadcrumb([('Contact', '')]), quote_form(), SITE['email'], SITE['email'], SITE['whatsapp_link'], esc(SITE['whatsapp_display']), esc(SITE['address']), SITE['moq'], SITE['whatsapp_link'])
    page('contact.html', 'Contact Corruline | Corrugated Box Manufacturer',
         'Contact Corruline for custom corrugated box quotations. Email bpf2000@foxmail.com or WhatsApp +86 150 9981 7100. MOQ 5,000 units.',
         body, crumbs=[('Contact', '')])

def quote():
    global PREFIX
    PREFIX = ''
    steps = [('1','Send inquiry','Use the form with your basic box details.'),('2','Confirm specification','We review dimensions, board, print and quantity.'),('3','Approve sample','A physical sample is reviewed before production.'),('4','Produce and inspect','Mass production with in-process quality checks.'),('5','Ship','Packing, documents and export arranged.')]
    st = ''.join('<div class="step"><h4>%s. %s</h4><p>%s</p></div>' % (n, esc(t), esc(d)) for n, t, d in steps)
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Get a Quote</div>
<h1>Request a Corrugated Box Quote</h1><p>Share what you know. Our team will confirm the missing details. MOQ 5,000 units per design.</p></div></section>
<section><div class="container content-layout">
<div>%s
<div style="margin-top:38px"><span class="eyebrow">What happens next</span><h2>A simple, transparent process</h2><div class="steps" style="grid-template-columns:repeat(2,1fr)">%s</div></div>
</div>
<aside class="sidebar">
<div class="card"><h3>Prefer WhatsApp?</h3><p style="font-size:14px;color:var(--muted)">Send your box details directly and get a faster response.</p>
<a class="btn btn-whatsapp btn-sm" href="%s" target="_blank" rel="noopener" style="width:100%%">%s</a></div>
<div class="card"><h3>Email</h3><p style="font-size:14px"><a href="mailto:%s">%s</a></p><p style="font-size:12px;color:var(--muted)">For drawings, artwork and large files, please email or send by WhatsApp.</p></div>
<div class="card"><h3>MOQ</h3><p style="font-size:14px">%s per design. This keeps setup, tooling and printing economical for B2B orders.</p></div>
</aside>
</div></section>
''' % (breadcrumb([('Get a Quote', '')]), quote_form(), st, SITE['whatsapp_link'], esc(SITE['whatsapp_display']), SITE['email'], SITE['email'], SITE['moq'])
    page('quote.html', 'Get a Quote | Custom Corrugated Boxes',
         'Request a custom corrugated box quote from Corruline. Simple inquiry form with WhatsApp. MOQ 5,000 units per design.',
         body, crumbs=[('Get a Quote', '')])

# ---------- GLOSSARY (answer-first content for SEO & GEO) ----------
GLOSSARY = [
    ('Corrugated box', 'A shipping container made from corrugated fiberboard: a fluted paper core sandwiched between two flat linerboards. The flutes give the board stiffness and cushioning while keeping it lightweight and recyclable.'),
    ('Corrugated fiberboard', 'Paper-based board made by bonding one or more fluted sheets (medium) to flat linerboards. Also called combined board. grades are single wall, double wall and triple wall.'),
    ('RSC (Regular Slotted Carton)', 'The most common corrugated box style. All four flaps are the same length and meet at the centre when folded, creating a flat top and bottom. RSC boxes ship flat and are inexpensive to produce.'),
    ('E flute', 'A fine corrugated flute about 1.5 mm thick. E flute has a smooth print surface and is used for mailer boxes, retail packaging and die-cut cartons where appearance matters more than stacking strength.'),
    ('B flute', 'A medium corrugated flute about 3 mm thick. B flute offers good crush resistance and a reasonably smooth surface, common in shipping cartons, mailers and display packaging.'),
    ('C flute', 'A coarser corrugated flute about 4 mm thick. C flute provides the best combination of stacking strength and cushioning, and is the standard choice for shipping cartons and heavier products.'),
    ('Double wall board', 'Corrugated board with two layers of fluting between three liner sheets. It is thicker and stronger than single wall board and is used for heavier or larger cartons and long distribution routes.'),
    ('Triple wall board', 'Corrugated board with three layers of fluting between four liner sheets. Used as a heavy-duty alternative to wooden crates for large, heavy or industrial products.'),
    ('Linerboard', 'The flat outer and inner sheets bonded to the fluted medium in corrugated board. Kraft linerboard is known for strength; white-top linerboard is used when high-quality printing is required.'),
    ('Flute (corrugation)', 'The wave-shaped paper core between linerboards. The flute profile (E, B, C and combinations) determines board thickness, stiffness, cushioning and print quality.'),
    ('ECT (Edge Crush Test)', 'A measure of a corrugated board\'s stacking strength, expressed in kN/m or lb/in. ECT measures the force needed to crush a board edge and is widely used to specify shipping cartons.'),
    ('Burst strength', 'The pressure, measured in kPa or psi, needed to rupture corrugated board. Burst strength indicates resistance to sudden impact and is another common board specification.'),
    ('Box compression test (BCT)', 'A test that measures the maximum compressive load an empty box can carry before collapsing. BCT is used to verify stacking performance under warehouse loads.'),
    ('MOQ (Minimum Order Quantity)', 'The smallest quantity a manufacturer will produce in one order. Corruline\'s MOQ is 5,000 units per design, which keeps tooling, setup and printing economical.'),
    ('Die-cut box', 'A carton cut into a custom shape by a steel-rule die, allowing self-locking tabs, hand holes, vents and special structures that a standard RSC cannot provide.'),
    ('Mailer box', 'A self-locking corrugated box used for e-commerce and subscription shipping. Mailer boxes usually use E or B flute for a good print surface and need no tape to close.'),
    ('Produce carton', 'A ventilated corrugated box designed for fresh fruit and vegetables. Vents allow airflow and cooling, and the board must resist moisture through the cold chain.'),
    ('Insert / partition', 'A corrugated internal component that separates products inside a carton or protects them from movement. Partitions are common for bottles, glass and fragile goods.'),
    ('Flexographic printing', 'A high-speed printing method that uses flexible relief plates and fast-drying inks. It is the standard printing process for corrugated boxes and suits large production runs.'),
    ('Litho-laminated printing', 'A process where a high-quality printed paper sheet is laminated onto corrugated board. It delivers near-offset print quality for premium retail packaging.'),
    ('FSC / recycled fibre', 'FSC is a certification for responsibly sourced fibre. Recycled fibre content reduces virgin material use. Certification and recycled content must be confirmed per order and are not assumed.'),
    ('HS 481910', 'The Harmonised System customs code for cartons, boxes and cases of corrugated paper or paperboard. It is the standard code used in international trade statistics for corrugated shipping boxes.'),
    ('Container load (FCL / LCL)', 'FCL means a full container load; LCL means less than a container load shared with other cargo. Corrugated boxes ship flat to reduce volume, and the choice affects freight cost per unit.'),
]

GLOSSARY_FAQ = [
    ['What is the most common corrugated box style?', 'The Regular Slotted Carton (RSC) is the most common style. All four flaps are the same length and meet at the centre when folded. RSC boxes ship flat, cost less to produce and suit most shipping applications.'],
    ['Which flute should I choose: E, B or C?', 'Choose E flute (about 1.5 mm) for printed mailer and retail boxes, B flute (about 3 mm) for general shipping cartons with good print, and C flute (about 4 mm) for maximum stacking strength and cushioning in shipping cartons. Double wall combines flutes for heavier loads.'],
    ['What does ECT mean on a corrugated box specification?', 'ECT stands for Edge Crush Test. It measures the stacking strength of corrugated board in kN/m or lb/in. A higher ECT rating means the board resists compression better, which matters for stacked shipping cartons.'],
    ['What is the minimum order quantity for custom corrugated boxes?', 'The minimum order quantity at Corruline is 5,000 units per design. Mixed designs can be discussed, but each design has its own minimum of 5,000 units.'],
    ['How many units fit in a container?', 'It depends on box dimensions, board thickness and whether the boxes ship flat or assembled. Corrugated boxes normally ship flat (knocked down) to maximise container utilisation. Send your dimensions and we will calculate the loading quantity per 20ft or 40ft container.'],
]

def glossary():
    global PREFIX
    PREFIX = '../'
    terms = ''.join('<h2>%s</h2><p>%s</p>' % (esc(term), esc(defn)) for term, defn in GLOSSARY)
    body = '''%s
<section class="page-hero"><div class="container"><div class="crumb">Home / Resources / Glossary</div>
<h1>Corrugated Packaging Glossary</h1><p>Plain-English definitions of the terms used in corrugated box specifications, board selection and export packaging. Written for B2B buyers, not engineers.</p></div></section>
<section><div class="container content-layout"><article class="article">
<p class="lead">This glossary defines the corrugated packaging terms that appear most often in quotations, drawings and specifications. Each definition is written to be understood without an engineering background.</p>
%s
<h2>Frequently asked questions</h2>%s
<p style="font-size:13px;color:var(--muted)">Definitions are provided for general B2B packaging information. Board grades, test values and compliance requirements are confirmed per order.</p>
</article>%s</div></section>
%s''' % (breadcrumb([('Resources', 'resources.html'), ('Glossary', '')]), terms, faq_block(GLOSSARY_FAQ), sidebar([(p['slug'], p['title']) for p in PRODUCTS[:5]]), cta_band())
    page('resources/glossary.html', 'Corrugated Packaging Glossary | Box Terms Defined',
         'Plain-English definitions of 23 corrugated packaging terms: RSC, E/B/C flute, ECT, burst strength, double wall board, die-cut, MOQ and more.',
         body, schema=faq_schema(GLOSSARY_FAQ), crumbs=[('Resources', 'resources.html'), ('Glossary', '')])

# ---------- LLM DISCOVERY FILES (llms.txt standard) ----------
def write_llms():
    base = SITE['url']
    core = [
        ('Home', 'index.html', 'Corrugated box manufacturer profile, products and 20 export markets'),
        ('Products', 'products.html', 'Nine corrugated box and packaging product ranges'),
        ('Industries', 'industries.html', 'Industry-specific packaging solutions'),
        ('Solutions', 'solutions.html', 'Custom packaging capabilities and options'),
        ('Resources', 'resources.html', 'Technical guides and buyer resources'),
        ('Custom Multi Depth Boxes', 'products/multi-depth-boxes.html', 'Adjustable-height corrugated boxes with multiple score lines — one carton fits several product heights, cutting box SKUs, void fill and dimensional weight; 2-4 depths, single or double wall, custom dieline and print, MOQ 5,000'),
        ('Corrugated Packaging Glossary', 'resources/glossary.html', 'Definitions of 23 corrugated packaging terms'),
        ('RSC Box Guide', 'resources/rsc-box-guide.html', 'Regular Slotted Carton styles and uses'),
        ('Flute Selection Guide', 'resources/flute-guide.html', 'How to choose E, B and C flute'),
        ('ECT vs Burst Test', 'resources/ect-vs-burst.html', 'Edge crush versus Mullen burst, with the McKee stacking equation and an interactive compression calculator'),
        ('Custom Box Cost Factors', 'resources/cost-factors.html', 'How board, tooling, print, setup and freight change across 5,000, 20,000 and 50,000 unit quantities'),
        ('Types of Flutes in Corrugated Boxes', 'resources/types-of-flutes-in-corrugated-boxes.html', 'A, B, C, E and F flute compared by thickness, flute count, strength and print surface, plus double wall combinations and a selection guide'),
        ('How to Measure a Corrugated Box', 'resources/measure-corrugated-box.html', 'Internal vs external dimensions, the external = internal + 2t board caliper formula, worked flute conversions, an interactive converter and an RFQ template'),
        ('ECT Rating Chart: 32 / 40 / 44 ECT', 'resources/ect-rating-chart.html', 'What 32, 40 and 44 ECT mean in lb/in and kN/m, burst duty classes, Box Maker\'s Certificate limits and a side-by-side McKee stacking comparison'),
        ('Single Wall vs Double Wall Weight Capacity', 'resources/single-vs-double-wall-weight-capacity.html', 'Certified gross weight and stacking capacity by board grade for single and double wall boxes, with a side-by-side board checker'),
        ('Corrugated Box Size Chart', 'resources/corrugated-box-size-chart.html', 'Common stock sizes in inches and mm with applications, board suggestions, pallet-fit rules and an interactive size matcher'),
        ('How to Choose the Right Flute for Your Product', 'resources/how-to-choose-the-right-flute.html', 'Product-driven flute selection by weight, fragility, print, route and cube, with a decision flow, 12-category product matrix and interactive flute selector'),
        ('How Much Weight Can a Corrugated Box Hold?', 'resources/how-much-weight-can-a-corrugated-box-hold.html', 'Certified gross weight vs bottom-box stacking capacity by grade, time and humidity effects, four failure modes and a reverse calculator for maximum stack layers'),
        ('Sourcing from China', 'resources/source-from-china.html', 'Guide to importing corrugated boxes from China'),
        ('Top 10 Carton Box Manufacturers in China', 'resources/top-carton-box-manufacturers-china.html', 'Ten Chinese carton factories with verifiable websites, factory facts and official images'),
        ('Top 10 Carton Box Manufacturers in Singapore', 'resources/top-carton-box-manufacturers-singapore.html', 'Ten Singapore carton factories with official sources, factory facts and supplier images'),
        ('Top 10 Carton Box Manufacturers in Dubai', 'resources/top-carton-box-manufacturers-dubai.html', 'Six UAE carton factories serving Dubai and four China-based suppliers, with verified facts and images'),
        ('Top 10 Heavy Duty Corrugated Box Manufacturers', 'resources/top-heavy-duty-corrugated-box-manufacturers.html', 'Six US and UK heavy-duty corrugated specialists and four China-based suppliers, with ECT grades, testing data and official images'),
        ('Top 10 Best Box Companies', 'resources/top-best-box-companies.html', 'Six large corrugated and fibre-based packaging groups and four China-based direct suppliers, with plant, mill, certification and MOQ data'),
        ('Top 10 Food Packaging Companies in Dubai', 'resources/top-food-packaging-companies-dubai.html', 'Six UAE food packaging manufacturers and four China-based suppliers, with product ranges, certifications, factory data and official images'),
        ('Top 10 Cardboard Box Manufacturers in China', 'resources/top-cardboard-box-manufacturers-china.html', 'Six Chinese cardboard box factories and four China-based brands, with board grades, certifications, capacity figures and official images'),
        ('Top 10 Cosmetic Gift Box Manufacturers', 'resources/top-cosmetic-gift-box-manufacturers.html', 'Six cosmetic and rigid gift box manufacturers in Italy, the US, China and Vietnam and four standing China-based brands, with structures, MOQs, certifications and official images'),
        ('Top 10 Toy Car Packaging Manufacturers', 'resources/top-toy-car-packaging-manufacturers.html', 'Six toy and packaging suppliers in the US, UK, Mexico and China and four standing China-based brands, with window boxes, blister cards, MOQs and official images'),
        ('Top 10 Blind Box Packaging Manufacturers', 'resources/top-blind-box-packaging-manufacturers.html', 'Six blind box and collectible packaging suppliers in the US and China and four standing China-based brands, with sealed-box structures, MOQs and official images'),
        ('Top 10 Corrugated Display Manufacturers', 'resources/top-corrugated-display-manufacturers.html', 'Six retail display manufacturers in the US and China and four standing China-based brands, with FSDU, PDQ, pallet formats, load data and official images'),
        ('Top 10 Tea Set Packaging Manufacturers in China', 'resources/top-tea-set-packaging-manufacturers.html', 'Six tea caddy, gift box and rigid box manufacturers in Fujian and Guangdong and four standing China-based brands, with materials, certifications, MOQs and official images'),
        ('Top 10 Ceramic Packaging Manufacturers', 'resources/top-ceramic-packaging-manufacturers.html', 'Six ceramic, tableware and tile packaging manufacturers in Spain, the UK and China and four standing China-based brands, with presentation boxes, tile shippers, MOQs and official images'),
        ('Top 10 Moving Box Companies', 'resources/top-moving-box-companies.html', 'Ten moving box companies — self-move networks, box distributors, reuse specialists and China-based corrugated factories — with box sizes, strength grades, kit contents and what to verify before purchase'),
        ('Top 10 Corrugated File Box Manufacturers', 'resources/top-corrugated-file-box-manufacturers.html', 'Ten corrugated file box manufacturers — archive carton brands, office retailers, distributors and China-based factories — with sizes, strength ratings and what to verify before purchase'),
        ('Top 10 Surprise Box Manufacturers', 'resources/top-surprise-box-manufacturers.html', 'Ten surprise box manufacturers — blind boxes, mystery boxes, advent calendars and reveal packaging — with structures, MOQs, materials and what to verify before purchase'),
        ('Top 10 Fruit Packaging Companies', 'resources/top-fruit-packaging-companies.html', 'Ten fruit packaging companies — corrugated fruit cartons, punnets, clamshells and moulded-fibre trays — with sizes, materials, MOQs and what to verify before purchase'),
        ('Top 10 Shoe Box Manufacturers', 'resources/top-shoe-box-manufacturers.html', 'Ten shoe box manufacturers — corrugated mailers, two-piece retail boxes, rigid presentation boxes and export cartons — with sizes, MOQs and what to verify before purchase'),
        ('Top 10 Mailer Box Manufacturers', 'resources/top-mailer-box-manufacturers.html', 'Ten mailer box manufacturers — web-to-print digital printers, low-minimum platforms, sustainable suppliers and China-based corrugated factories — with MOQs, flutes, print options and what to verify before purchase'),
        ('How to Pack Shoes for Shipping', 'resources/how-to-pack-shoes-for-shipping.html', 'Eight-step shoe packing workflow, outer carton sizing and board grade tables, cushioning choices, volumetric weight and an interactive packing calculator'),
        ('How to Pack Fragile Items in Corrugated Boxes', 'resources/how-to-pack-fragile-items-in-corrugated-boxes.html', 'Critical G, cushion thickness, die-cut cradles and partitions, board grade by route, interactive pack calculator and ISTA/ASTM validation'),
        ('Top 10 Die Cut Box Manufacturers', 'resources/top-die-cut-box-manufacturers.html', 'Ten die-cut box suppliers — offset-printed mailers, precision ISTA-validated converters, litho-laminated cartons and crash-lock bases — with dielines, tolerances, MOQs and what to verify'),
        ('Double Wall Corrugated Boxes: When Does the Upgrade Pay Off?', 'resources/double-wall-corrugated-boxes-upgrade.html', 'Five-ply construction, McKee stack screening, hidden cube and freight costs, and a sample approval checklist for 5,000+ unit orders'),
        ('What Is a Gaylord Box? A Guide for Bulk Material Buyers', 'resources/gaylord-box-bulk-buyers-guide.html', 'Pallet-sized corrugated bulk bins: 48 x 40 GMA footprint, wall count, base, pallet, liner, material matching and load verification'),
        ('How to Ship Candles: Test a Case Pack for Glass Jars', 'resources/how-to-ship-candles-case-pack.html', 'Fitted inserts and dividers, starting case dimensions, board grade, heat and carrier rules, and a seven-step sample validation workflow'),
        ('RSC Box Design: Specify Dimensions, Flaps and Board Grade', 'resources/rsc-box-guide.html', 'Regular slotted container (FEFCO 0201) inside dimensions, flap geometry, flute and ECT selection, closure and sample validation'),
        ('Corrugated Pads: How to Choose a Layer Pad for Pallet Loads', 'resources/corrugated-pads-layer-pads.html', 'Layer pad footprint, B/C/BC flute and ECT selection, fiber vs PP pad comparison, anti-slip control and loaded-pallet validation'),
        ('How to Ship a Snowboard: Adjustable Cartons for Multiple Sizes', 'resources/how-to-ship-a-snowboard-adjustable-carton.html', 'Adjustable pre-scored and telescoping long cartons, edge guards, tip/tail blocks, carrier size rules and a repeatable pack-out'),
        ('Insulated Shipping Boxes: Specify the Corrugated Outer and Liner System', 'resources/insulated-shipping-boxes-spec.html', 'Usable cavity sizing, outer carton ECT, EPS vs foil-lined vs molded fiber liners, moisture control and thermal qualification'),
        ('Global Markets', 'markets.html', '20 country market pages'),
        ('About', 'about.html', 'Company and manufacturing overview'),
        ('Contact', 'contact.html', 'Email, WhatsApp and address'),
        ('Get a Quote', 'quote.html', 'Inquiry form with WhatsApp, MOQ 5,000'),
    ]
    lines = [
        '# Corruline',
        '',
        '> B2B manufacturer of custom corrugated boxes, shipping cartons, mailer boxes and printed packaging in China. MOQ 5,000 units per design. Exports to 20 countries.',
        '',
        '## Key facts',
        '',
        '- Founded in 2008. Manufacturer, not a retailer. Production base in Shenzhen, Guangdong, China.',
        '- Products: corrugated shipping boxes, mailer boxes, heavy duty cartons, custom printed boxes, corrugated displays, inserts and partitions, produce packaging, honeycomb protective packaging, multi-depth (adjustable-height) boxes.',
        '- Board options: single wall, double wall and triple wall; E, B and C flute.',
        '- Minimum order quantity: 5,000 units per design.',
        '- All products are manufactured in China and exported. No local factory, office or warehouse is claimed in any destination country.',
        '- Trade references are to HS 481910 (cartons and boxes of corrugated paper or paperboard).',
        '',
        '## Documentation',
        '',
    ]
    lines += ['- [%s](%s/%s): %s' % (t, base, p, d) for t, p, d in core]
    lines += ['', '## Country market pages', '']
    for m in MARKETS:
        lines.append('- [%s](%s/markets/%s.html): %s' % (m['country'], base, m['slug'], m['intro'][:150]))
    with open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')

    # llms-full.txt: fuller per-page summaries
    full = ['# Corruline - full content index', '',
            '> Custom corrugated packaging manufacturer in China. MOQ 5,000 units per design.', '']
    for t, p, d in core:
        full += ['## %s' % t, 'URL: %s/%s' % (base, p), d, '']
    for m in MARKETS:
        full += ['## %s market' % m['country'], 'URL: %s/markets/%s.html' % (base, m['slug']),
                 'Demand: ' + m['demand'], 'Logistics: ' + m['logistics'], '']
    with open(os.path.join(ROOT, 'llms-full.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(full) + '\n')

# ---------- SITEMAP / ROBOTS ----------
all_paths = []
def collect():
    global PREFIX
    for fn in ['index.html','products.html','industries.html','solutions.html','resources.html','markets.html','about.html','contact.html','quote.html']:
        all_paths.append(fn)
    for p in PRODUCTS: all_paths.append('products/%s.html' % p['slug'])
    for i in INDUSTRIES: all_paths.append('industries/%s.html' % i['slug'])
    for a in ARTICLES: all_paths.append('resources/%s.html' % a['slug'])
    all_paths.append('resources/glossary.html')
    for m in MARKETS: all_paths.append('markets/%s.html' % m['slug'])

def write_sitemap():
    urls = ''.join('<url><loc>%s/%s</loc><changefreq>weekly</changefreq><priority>%s</priority></url>' %
                   (SITE['url'], p, '1.0' if p == 'index.html' else '0.7') for p in all_paths)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % urls
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f: f.write(xml)
    with open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write('User-agent: *\nAllow: /\n\n'
                '# AI search crawlers are welcome to read and cite this site.\n'
                'User-agent: GPTBot\nAllow: /\n\n'
                'User-agent: ChatGPT-User\nAllow: /\n\n'
                'User-agent: OAI-SearchBot\nAllow: /\n\n'
                'User-agent: PerplexityBot\nAllow: /\n\n'
                'User-agent: ClaudeBot\nAllow: /\n\n'
                'User-agent: Google-Extended\nAllow: /\n\n'
                'Sitemap: %s/sitemap.xml\n' % SITE['url'])

# ---------- RSS FEED ----------
def write_feed():
    items = []
    for a in reversed(ARTICLES):
        link = SITE['url'] + '/resources/' + a['slug'] + '.html'
        date = a.get('date_modified', a.get('date_published', '2026-12-14'))
        items.append(
            '<item><title>%s</title><link>%s</link><guid>%s</guid>'
            '<pubDate>%s</pubDate><description>%s</description></item>' % (
                html.escape(a['title']), link, link,
                email.utils.format_datetime(datetime.datetime.strptime(date, '%Y-%m-%d').replace(tzinfo=datetime.timezone.utc)),
                html.escape(a['meta'])))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<rss version="2.0"><channel>'
           '<title>Corruline Packaging Guides</title>'
           '<link>https://corruline.com/</link>'
           '<description>Technical guides and supplier research for B2B corrugated packaging buyers.</description>'
           '<language>en</language>'
           '%s</channel></rss>\n') % ''.join(items)
    with open(os.path.join(ROOT, 'feed.xml'), 'w', encoding='utf-8') as f:
        f.write(xml)

# ---------- CLEAN URL NORMALIZATION ----------
# Cloudflare Pages serves every built .html file at its extensionless "clean" URL
# and 308-redirects the .html form. Emit clean URLs everywhere (canonical, OG,
# JSON-LD, sitemap, internal links, llms files) so Google crawls one hop only and
# canonicals never point to a redirecting URL.
def clean_urls_in_text(s):
    # Absolute internal URLs first: canonical, og:url, JSON-LD, sitemap, llms
    s = re.sub(r'(https://corruline\.com/)([^"\'<>\s]*?)index\.html', r'\1\2', s)
    s = re.sub(r'(https://corruline\.com/)([^"\'<>\s]*?)\.html', r'\1\2', s)
    # Relative Home links -> site root
    s = re.sub(r'href="[^"]*index\.html(#[^"]*)?"', 'href="/"', s)
    # Relative page links in href attributes (including #anchor forms)
    s = re.sub(r'href="([^"]+)\.html(#[^"]*)?"', lambda m: 'href="' + m.group(1) + (m.group(2) or '') + '"', s)
    # Relative internal URLs inside JSON-LD (e.g. "../resources/top-....html#id")
    s = re.sub(r'(\.\./[^"\'<>\s]*?)\.html', r'\1', s)
    s = re.sub(r'("(?:resources|products|industries|markets)/[^"\'<>\s]*?)\.html', r'\1', s)
    return s

def normalize_clean_urls():
    targets = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in ('.tmp', 'functions', 'assets', '.git')]
        for fn in filenames:
            if fn.endswith('.html') or fn in ('sitemap.xml', 'feed.xml', 'llms.txt', 'llms-full.txt'):
                targets.append(os.path.join(dirpath, fn))
    for p in targets:
        with open(p, 'r', encoding='utf-8') as f:
            old = f.read()
        new = clean_urls_in_text(old)
        if new != old:
            with open(p, 'w', encoding='utf-8') as f:
                f.write(new)

# ---------- RUN ----------
collect()
home()
products_index()
for p in PRODUCTS: product_page(p)
industries_index()
for i in INDUSTRIES: industry_page(i)
solutions()
resources_index()
for a in ARTICLES: article_page(a)
glossary()
markets_index()
for m in MARKETS: market_page(m)
about()
contact()
quote()
write_sitemap()
write_feed()
write_llms()
normalize_clean_urls()
print('Built %d pages + sitemap.xml + feed.xml + robots.txt + llms.txt + llms-full.txt' % len(all_paths))
