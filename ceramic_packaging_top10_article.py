# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'Top 10 Ceramic Packaging Manufacturers' guide.

Four of the ten profiles are the standing brands included in every Top 10
article (Pakoro, VantaPack, Corruline, Corruva). The other six are real
manufacturers with a verifiable official page and a published ceramic /
tableware / tile packaging range: two European plants located in the ceramic
heartlands of Stoke-on-Trent and Castellon, and four Chinese packaging
factories serving the daily-use ceramic, sanitation-ware and tile clusters.
All facts were read from the linked pages on 20 December 2026; self-reported
figures are labelled as such. The order is editorial, not a ranking.

Honesty note: "ceramic packaging" has two meanings. It can be packaging MADE
OF ceramic, or packaging FOR ceramic products — the cartons, gift boxes,
presentation boxes and fitted inserts that protect and present tableware,
porcelain and ceramic tile. This guide covers the second meaning. The six
specialists below publish ceramic, glassware, tableware or tile packaging;
the four standing brands publish corrugated cartons, mailers and protective
inserts — the outer packaging that ships ceramic goods — and say so plainly.
No supplier is described as making a product family it does not publish.

Image note: every image in this article is an original illustrative rendering
of a ceramic-packaging scene — ceramic ware packed in gift boxes, mailers and
moulded-pulp trays — created for this guide to show the packaging category
rather than a real product made by the named supplier. The four standing brands
use article-only image files
(csp-*.webp) so that this guide's imagery can change without affecting other
Top 10 articles.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "Pelican Packaging Ltd.",
        "short": "Pelican Packaging",
        "location": "Longton, Stoke-on-Trent, Staffordshire, United Kingdom",
        "founded": "1984",
        "best_for": "Bespoke presentation and display boxes for ceramics, glassware and giftware",
        "image": "cp-pelican.webp",
        "image_alt": "Fine bone china dinner plates with gold rims in a cream rigid gift box, illustrative packaging image",
        "image_source": "https://pelican.eu.com/83-2/",
        "facts": [
            "The About page states Pelican Packaging was formed in 1984 by Jon Harris and Paul Tunstill and is based in Longton, Stoke-on-Trent, the UK ceramics district.",
            "It describes itself as a specialist in ceramic, glassware and giftware presentation boxes or packaging, with a full in-house design capability and over three decades of experience.",
            "The product list includes printed or plain solid board and corrugated cartons, laminated and foil-blocked cartons, covered and foil-blocked rigid presentation boxes, die-cut components and fittings, and protective packaging.",
            "The site states its boxes are sold through department stores, supermarkets, gift shops, Royal Palaces, high-street independents and DIY stores.",
            "It offers a bespoke service built around the customer's brief; the site gives no fixed MOQ or price, so these are quoted per project."
        ],
        "standout": "A packaging maker located inside the UK's ceramics cluster and specialising in the presentation end of ceramic and glassware boxes — useful when the box itself is part of the retail display.",
        "check": "The site publishes no MOQ, capacity or certification numbers. Ask for the minimum per box structure, rigid-box construction details, and drop or transit results if the piece is fragile.",
        "source": "https://pelican.eu.com/83-2/",
        "source_label": "Official About page"
    },
    {
        "name": "Cartonajes Europa, S.A.",
        "short": "Cartonajes Europa",
        "location": "Castellon province, Spain",
        "founded": "1990",
        "best_for": "Corrugated cartons and ceramic-tile packing with separators, built next to the tile mills",
        "image": "cp-cartonajes-europa.webp",
        "image_alt": "Glazed ceramic wall tiles separated by cardboard dividers in a kraft shipping carton, illustrative packaging image",
        "image_source": "https://www.cartonajeseuropa.es/en/about-us/",
        "facts": [
            "The official About page states Cartonajes Europa was founded in 1990 and manufactures corrugated cardboard boxes in central Castellon province, described as being among orange trees and ceramic tile factories.",
            "The company is organised into three divisions: Ceramics, Traditional Industry and Agriculture; the Ceramics division serves the local tile and ceramic sector.",
            "Its stated facilities total more than 22,000 square metres and hold the machinery needed to produce all types of corrugated cardboard box.",
            "The site states the company is self-sufficient in its paper supply and lists products including separators and accessories, large high-compression containers, display boxes and the PackMaster automated packing box.",
            "The site emphasises environmental protection and long-term customer relationships; it publishes no MOQ or price, so these are quoted per project."
        ],
        "standout": "A dedicated ceramics division and a location inside Spain's tile-producing region. The separators and high-compression containers are directly relevant to tile and sanitary-ware packing.",
        "check": "The site publishes no certification list or capacity figures. Ask for compression and burst data on the tile pack, the paper grades used, and the minimum run per box size.",
        "source": "https://www.cartonajeseuropa.es/en/about-us/",
        "source_label": "Official About page"
    },
    {
        "name": "Qingdao Vista Packaging Co., Ltd.",
        "short": "Qingdao Vista",
        "location": "Qingdao, Shandong, China",
        "founded": "1999",
        "best_for": "Custom printed corrugated boxes for ceramics with offset and flexo production in one plant",
        "image": "cp-vista.webp",
        "image_alt": "Terracotta ceramic mug in a colour-printed window gift box on a shelf, illustrative packaging image",
        "image_source": "https://www.cnvistapak.com/about.html",
        "facts": [
            "The About page states Qingdao Vista Packaging was established in 1999 and is a manufacturer of corrugated boxes, paper boxes, gift boxes and paper bags.",
            "The site lists a 'Custom Printed Paper Ceramics Packaging Box for Ceramics' among its products, alongside food, tea, coffee, wine, cosmetic and household boxes.",
            "It states a building area of 13,320 square metres, more than 150 staff and fixed assets of about RMB 0.12 billion. These are self-reported figures.",
            "The site states ISO 9001, ISO 14001 and OHSAS 18001 certification and describes one-stop offset and flexo corrugated production.",
            "Its product page for ceramic packaging advertises single and double wall options, a 7-15 day lead time, free stock samples and custom samples at about USD 100-300; confirm these terms against your own specification."
        ],
        "standout": "A published ceramic-packaging product page with named wall options, lead time and sample pricing — a concrete starting point for a printed ceramic shipper.",
        "check": "Check whether the stated ISO certificates are current and cover your product, and confirm the advertised sample price and lead time at your exact size, print and quantity.",
        "source": "https://www.cnvistapak.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Liling Huacai Packaging Co., Ltd. (\u534e\u5f69\u5305\u88c5)",
        "short": "Liling Huacai",
        "location": "Liling, Hunan, China",
        "founded": "Registered 2008-10-13; colour-printing business from 2006",
        "best_for": "Colour boxes and gift boxes for daily-use ceramics, with ISO 9001 and BSCI systems",
        "image": "cp-huacai.webp",
        "image_alt": "Porcelain tea set in a navy-blue rigid gift box with satin-lined insert, illustrative packaging image",
        "image_source": "http://www.hnhcbz.cn/about",
        "facts": [
            "The About page states Huacai Packaging mainly produces colour boxes and gift boxes for daily-use ceramics, electronic ceramics, fireworks and food, and states a colour-printing business from 2006 with registration in 2008.",
            "It states a site of more than 42,000 square metres, around 27,000 square metres of buildings, over 170 employees and 28 technical staff, with registered capital of RMB 8 million. These are self-reported figures.",
            "Equipment listed includes a German Heidelberg four-colour press, single-side corrugator, automatic laminator, varnishing and embossing machines, Heidelberg die-cutter and automatic folder-gluer.",
            "The site states it obtained a CQC quality certificate in 2012, passed the ISO 9001:2015 transition in 2018 and passed BSCI in 2025.",
            "It states that the colour boxes and gift boxes for the ceramics supplied to the 2008 Beijing Olympics, 2010 Guangzhou Asian Games and 2010 Shanghai World Expo were made by the company; it also names IKEA among customers. These are supplier claims."
        ],
        "standout": "A packaging factory rooted in the Liling ceramic cluster with a explicitly published daily-use ceramics focus and both ISO 9001 and BSCI — useful for audit-sensitive buyers.",
        "check": "The Olympic, Expo and IKEA references are supplier claims, not proof. Ask for certificate numbers and scope, and confirm the price and minimum at your exact box and finish.",
        "source": "http://www.hnhcbz.cn/about",
        "source_label": "Official About page"
    },
    {
        "name": "Foshan Dongda Packaging Co., Ltd. (\u4f5b\u5c71\u5e02\u4e1c\u5927\u5305\u88c5\u6709\u9650\u516c\u53f8)",
        "short": "Foshan Dongda",
        "location": "Gaoming District, Foshan, Guangdong, China",
        "founded": "1996-09-23",
        "best_for": "Corrugated cartons for ceramic and sanitary ware, with a published tile-packing patent",
        "image": "cp-dongda.webp",
        "image_alt": "Ceramic washbasin and tiles with cardboard inserts in a heavy double-wall carton, illustrative packaging image",
        "image_source": "http://www.tonetouchpaper.com.cn/",
        "facts": [
            "Company records state Dongda Packaging was founded on 23 September 1996, originally as a Nanhai Nanzhuang carton factory, and moved to Gaoming District, Foshan.",
            "Its business covers corrugated cartons and paper boxes for appliances, food and beverage, ceramics and sanitary ware, and hardware. It lists a patent for 'a corrugated board and packing box for ceramic tile packaging'.",
            "In 2020 it completed an A-round investment with Shanying International (stock code 600567), becoming a joint venture; it then invested over RMB 50 million in a digital carton printing demonstration workshop that entered production in 2022.",
            "It holds national high-technology enterprise status and Guangdong specialised-and-new SME recognition awarded in 2022; reported 2024 revenue was RMB 164 million.",
            "Equipment includes a high-speed corrugator, five high-speed printing die-cut slotting machines, a Taiwanese folder-stitcher and robotic stacking; the site addresses SAP, MES and WMS systems."
        ],
        "standout": "A tile-packing patent and a documented ceramics-and-sanitary-ware customer category make this a relevant shipper source for heavy, fragile ceramic goods.",
        "check": "The patent, revenue and recognition come from public company records rather than a product catalogue. Ask for the patent number, carton board grades and compression test data for your pack.",
        "source": "http://www.tonetouchpaper.com.cn/",
        "source_label": "Official company site"
    },
    {
        "name": "Guangdong Xinhong Packaging Industrial Co., Ltd. (\u5e7f\u4e1c\u4fe1\u5b8f\u5305\u88c5)",
        "short": "Guangdong Xinhong",
        "location": "Qingyuan High-Tech Zone, Guangdong, China (serving the Foshan ceramic cluster)",
        "founded": "2009-09-02",
        "best_for": "High-volume corrugated board and cartons for ceramic packaging with published daily output",
        "image": "cp-xinhong.webp",
        "image_alt": "Bulk stack of cream ceramic bowls wrapped in kraft paper in a large shipping carton, illustrative packaging image",
        "image_source": "http://www.gdxinhong.com.cn/",
        "facts": [
            "The company profile states Guangdong Xinhong Packaging was founded in 2009 and produces corrugated board and corrugated packaging, describing itself as a leading ceramic packaging supplier in the Foshan area.",
            "It states a site of 65,000 square metres in the Qingyuan High-Tech Development Zone, with two computer-controlled corrugator lines producing 2- to 7-ply board and six high-speed printing presses.",
            "Stated daily capacity is 350,000 metres of corrugated board and more than 700,000 square metres of corrugated cartons. These are self-reported figures.",
            "The site states ISO 9001:2015 certification through a third-party body and lists customers including Hongyu Group, Xinmingzhu Group, Jinyi Ceramics, Arrow Home and Oushennuo Ceramics.",
            "Ceramic packaging is named as one of its main customer sectors alongside food and beverage, furniture and home, daily goods and express delivery."
        ],
        "standout": "Published board and carton output plus a named ceramic-customer list give a buyer concrete scale indicators for a large, repeat tile or sanitary-ware carton programme.",
        "check": "The customer names, output and certification are supplier claims. Ask for the ISO certificate scope, ECT or burst data on the ceramic pack, and the real minimum per size.",
        "source": "http://www.gdxinhong.com.cn/",
        "source_label": "Official company profile"
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Printed ceramic gift cartons and folding boxes at a 500-piece minimum",
        "image": "csp-pakoro.webp",
        "image_alt": "Offset printing press running colourful printed ceramic packaging boxes, illustrative packaging image",
        "image_source": "https://pakoro.com/",
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons, cake and chocolate boxes and paper bags, which can serve as printed ceramic gift cartons and outer packaging.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum and in-house offset printing suit a short-run printed ceramic carton or the cartons that ship with a tableware set.",
        "check": "Pakoro publishes carton and folding-box capability, not ceramic products. Confirm structure, board grade and insert requirements in writing, and ask who certifies any direct-contact claim.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Audited export cartons and mailers for ceramics with published tolerances",
        "image": "csp-vantapack.webp",
        "image_alt": "A ceramic bowl being placed into a die-cut protective insert in a gift box, illustrative packaging image",
        "image_source": "https://vantapack.com/",
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry: published machine widths, tolerances and drop-test protocols let a buyer specify an export carton that protects fragile ceramics in transit.",
        "check": "VantaPack publishes corrugated shipping packaging, not ceramic goods. Ask for ISTA reports tied to your pack-out and route, and confirm whether it can supply fitted ceramic inserts or only the outer carton.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "best_for": "Specification-led outer cartons, mailers and protective inserts for ceramic goods",
        "image": "csp-corruline.webp",
        "image_alt": "Speckled ceramic plates in a kraft mailer box beside a printed shipping carton, illustrative packaging image",
        "image_source": "https://corruline.com/",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. The outer carton, dividers and protective inserts for a fragile ceramic set can be put on one written spec with the board grade named.",
        "check": "Corruline does not publish ceramic products. Ask for the legal entity and certificate numbers if your buyer requires them, and confirm insert layout against a physical ceramic sample.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk export cartons and mailers for high-volume ceramic packaging programmes",
        "image": "csp-corruva.webp",
        "image_alt": "Rustic stoneware coffee set in a kraft rigid gift box tied with ribbon, illustrative packaging image",
        "image_source": "https://corruva.com/",
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons."
        ],
        "standout": "A bulk-order proposition with in-house board production and structural cartons, suited to a ceramic brand that needs large quantities of export shippers and mailers.",
        "check": "Corruva publishes corrugated cartons rather than ceramic goods. Ask for the business licence, compression and burst test reports and FSC certificate scope before ordering.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    }
]

FAQ = [
    ["Who are the top ceramic packaging manufacturers?",
     "There is no single official ranking. This guide lists ten suppliers with a publicly accessible page and at least some checkable detail. Six are ceramic, tableware or tile packaging specialists in Spain, the UK and China; four are standing China-based brands included under our Top 10 rule. The order is editorial and is not a revenue ranking."],
    ["What does 'ceramic packaging' mean?",
     "It can mean packaging made of ceramic, or packaging for ceramic products. This guide covers the second: the cartons, colour boxes, rigid presentation boxes and fitted inserts that protect and present tableware, porcelain, sanitary ware and ceramic tile. Confirm which one you need, because a tile carton factory and a rigid gift-box workshop are not the same supplier."],
    ["What box should I use for fragile ceramic tableware?",
     "Use a rigid or double-wall corrugated outer carton with a die-cut insert, partition or moulded tray that holds each piece separately. For export, test the packed carton to a recognised protocol such as ISTA 3A. Ask for the insert drawing, board grade and drop-test result, not just a photograph of a finished box."],
    ["How is ceramic tile packed for shipping?",
     "Tile and sanitary ware are heavy and edge-sensitive, so suppliers use high-compression corrugated cartons, separators, corner protection and often a palletised pack. Suppliers such as Cartonajes Europa and Dongda publish a ceramics or tile packing focus. Ask for compression and burst data on your exact tile size and pack height."],
    ["What MOQ should I expect for custom ceramic packaging?",
     "It varies widely. Pakoro publishes a 500-piece minimum, the four standing corrugated brands publish 5,000 units per design or size, and the specialist factories generally quote per project, print and tooling. Always confirm the minimum at your exact size, structure and print."],
    ["Can I get a printed gift box for a ceramic set?",
     "Yes. Huacai, Vista and Pelican all publish colour or presentation boxes suitable for tableware sets. Give each supplier the same artwork, paper and finish brief, then compare unit price, sample cost and lead time rather than the headline claim."],
    ["Can I see a sample before a full production run?",
     "Yes, and you should. Pakoro states 3-5 working days for samples, VantaPack states 5-7 days, and Qingdao Vista advertises free stock samples with custom samples around USD 100-300. Test fit, closure and transit protection before approving a run."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">Ceramic goods are awkward to pack: a dinner plate chips at the rim, a vase "
        "has a narrow neck, and a pallet of tile is heavy at the edge. Packaging for ceramics is a "
        "specialism of its own, from the printed gift box on the shelf to the high-compression shipper "
        "that gets the goods across an ocean. This guide names ten suppliers with a publicly accessible "
        "page and checkable detail, explains what each one publishes, and flags the questions to ask "
        "before an RFQ. It is written for tableware brands, tile exporters and packaging sourcing teams.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For ceramic and glassware presentation boxes, compare <strong>Pelican Packaging</strong> in the UK.
  For ceramic-tile cartons built next to the tile mills, see <strong>Cartonajes Europa</strong> in Spain,
  and for patented tile packing and a ceramics customer base, <strong>Foshan Dongda</strong> and
  <strong>Guangdong Xinhong</strong> in China. For printed ceramic boxes and a published sample workflow,
  <strong>Qingdao Vista</strong> and <strong>Liling Huacai</strong> are worth a first quote. Our four
  standing brands are <strong>Pakoro</strong>, <strong>VantaPack</strong>, <strong>Corruline</strong> and
  <strong>Corruva</strong> — they publish cartons, mailers and protective inserts, the outer packaging
  that ships ceramic goods. Specify the structure, board grade, insert layout and transit test in writing.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has ten suppliers: six ceramic, tableware or tile packaging manufacturers in Spain, the UK
and China, and four China-based brands included under our standing Top 10 rule. We used three filters:
(1) a live official page at the time of research, (2) an explicit ceramic, tableware, glassware or tile
packaging range, and (3) at least one checkable detail such as a published material, certification,
capacity, minimum or sample workflow. Research date: 20 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site states&quot; or &quot;self-reported&quot; come from the supplier. A stated
minimum, capacity or certificate is a starting point for verification, not a guaranteed term.
Gift boxes, tile shippers and corrugated outers are different products and are labelled as
such throughout.</p>
<p class="disclaimer">Published by Corruline at
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a>. Four supplier
profiles in every Top 10 article are reserved for
<a href="https://pakoro.com" target="_blank" rel="noopener">pakoro.com</a>,
<a href="https://vantapack.com" target="_blank" rel="noopener">vantapack.com</a>,
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a> and
<a href="https://corruva.com" target="_blank" rel="noopener">corruva.com</a>. None of these
sites paid for inclusion or ranking.</p>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/top-tea-set-packaging-manufacturers.html">tea set packaging manufacturers</a>,
<a href="@@PREFIX@@resources/top-cosmetic-gift-box-manufacturers.html">cosmetic gift box manufacturers</a> and
<a href="@@PREFIX@@resources/top-heavy-duty-corrugated-box-manufacturers.html">heavy-duty corrugated boxes</a>.</p>
"""

    rows = []
    for i, s in enumerate(SUPPLIERS, 1):
        rows.append(
            f'<tr><td>{i}</td><td><a href="#s{i}">{e(s["short"])}</a></td>'
            f'<td>{e(s["location"])}</td><td>{e(s["best_for"])}</td>'
            f'<td>{e(s["founded"])}</td></tr>'
        )
    table = """
<h2>Quick comparison</h2>
<div class="table-scroll"><table>
<thead><tr><th>#</th><th>Supplier</th><th>Location</th><th>Best fit</th><th>Founding / experience detail</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(rows)

    profiles = ['<h2>Supplier profiles</h2>']
    for i, s in enumerate(SUPPLIERS, 1):
        parts = [f'<section class="supplier" id="s{i}">']
        parts.append(f'<h3>{i}. {e(s["short"])}</h3>')
        parts.append(
            '<p class="supplier-meta"><strong>Location:</strong> %s &nbsp;|&nbsp; '
            '<strong>Best for:</strong> %s</p>' % (e(s["location"]), e(s["best_for"]))
        )
        if s["image"]:
            src = "%sassets/img/suppliers/%s" % (prefix, s["image"])
            parts.append(
                '<figure><img src="%s" alt="%s" loading="lazy">'
                '<figcaption>Illustrative product image. Visit <a href="%s" target="_blank" rel="noopener">%s</a> '
                'for official products and specifications.</figcaption></figure>'
                % (src, e(s["image_alt"]), e(s["image_source"]), e(s["source_label"]))
            )
        parts.append('<h4>What the supplier publishes</h4><ul>')
        for f in s["facts"]:
            parts.append(f'<li>{e(f)}</li>')
        parts.append('</ul>')
        parts.append(f'<h4>Why it stands out</h4><p>{e(s["standout"])}</p>')
        parts.append(f'<h4>What to verify before an RFQ</h4><p>{e(s["check"])}</p>')
        parts.append(
            '<p><a class="text-link" href="%s" target="_blank" rel="noopener">'
            'Visit the official site &rarr;</a> <span class="disclaimer">(%s)</span></p>'
            % (e(s["source"]), e(s["source_label"]))
        )
        parts.append(build_supplier_cta(s['short'], prefix, e))
        parts.append('</section>')
        profiles.append("".join(parts))

    checklist = """
<h2>How to compare quotations on the same basis</h2>
<p>A cheaper ceramic box is not automatically cheaper. Give every factory the same brief, then compare
landed cost and risk.</p>
<ol>
  <li><strong>Define the pack.</strong> Say whether you are buying a presentation box, a printed carton,
  a tile shipper or the export outer — or a set that needs more than one.</li>
  <li><strong>Structure and inserts.</strong> Give the dimensions and weight of each ceramic piece and
  ask for a die-cut insert, partition or moulded-tray drawing. Confirm headspace and how pieces are separated.</li>
  <li><strong>Board grade and strength.</strong> Name the flute, wall and liner. For tile and sanitary ware
  ask for ECT or burst data and a compression result at your stack height.</li>
  <li><strong>Print and finish.</strong> Specify colours, Pantone matching, coverage, lamination,
  hot stamping and embossing. Ask which are included in the unit price and which are separate setup charges.</li>
  <li><strong>Tooling, samples and testing.</strong> List dies, plates and samples as separate line items,
  require a physical sample before production, and test fit, closure and drop performance on the packed carton.</li>
  <li><strong>Origin and terms.</strong> Confirm which factory produces the order, Incoterms,
  documents, certificate scope, inspection rights and the delivery window before paying a deposit.</li>
</ol>
<p>For a specification template, see our
<a href="@@PREFIX@@quote.html">quote request page</a>. Corruline's own minimum is 5,000 units
per design; other suppliers in this guide publish different minimums, so compare at your real
volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A fragile ceramic item quoted without an insert drawing or a transit test for the packed carton.</li>
  <li>A tile or sanitary-ware carton quoted without compression or burst data at your pack height.</li>
  <li>A "food-grade" or certificate claim with no report naming the material and contact condition.</li>
  <li>A very low unit price that excludes dies, print plates, samples, inserts or freight at your
  real quantity.</li>
  <li>Certificates, famous brand names or capacity figures presented as proof, with no number,
  scope or permission to reference them.</li>
</ul>
"""

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>All company facts were read from the linked pages on 20 December 2026. Supplier images remain
the property of their respective owners and are shown here only to identify the companies
discussed. Request permission before reusing them.</p>
<ul>
%s
</ul>
<p>Corruline is a corrugated packaging supplier based in Shenzhen. This guide is general
B2B information; material specifications, structural strength and compliance are
confirmed per order.</p>
""" % "".join(
    '<li><a href="%s" target="_blank" rel="noopener">%s</a> - %s</li>'
    % (e(s["source"]), e(s["short"]), e(s["source_label"])) for s in SUPPLIERS
)

    return (lead + summary + method + table + "".join(profiles) + checklist + faq_html + sources).replace(
        "@@PREFIX@@", prefix)


def itemlist_schema(site_url):
    return {
        "@type": "ItemList",
        "name": "Ten ceramic packaging manufacturers with verifiable public information",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(SUPPLIERS),
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i,
                "name": s["name"],
                "url": s["source"]
            }
            for i, s in enumerate(SUPPLIERS, 1)
        ]
    }
