# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'Top 10 tea set packaging manufacturers in China' guide.

Four of the ten profiles are the standing brands included in every Top 10
article (Pakoro, VantaPack, Corruline, Corruva). The other six are real tea
packaging manufacturers in China, selected for a live official page with a
named tea / tea-set packaging product range and checkable company facts. All
facts were read from the linked pages on 19 December 2026; self-reported
figures are labelled as such. The order is editorial, not a ranking.

Honesty note: a "tea set" can mean either a tea gift box (paperboard, rigid
box, paper tin or tinplate caddy) or a set of tea ware (teapot, cups, tray).
The six specialist suppliers below publish tea caddies, tea gift boxes and
tea packaging. The four standing brands publish corrugated cartons, mailers
and protective inserts — the outer packaging that ships a tea gift set or
fragile tea ware — and their profiles say so plainly. No supplier is described
as making a product family it does not publish.

Image note: every image in this article is an illustrative corrugated-box
photograph, used to show the packaging category rather than a product made by
the named supplier. The four standing brands use article-only image files
(tsp-*.webp) so that this guide's imagery can change without affecting other
Top 10 articles.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "Fujian Tianhui Industrial Co., Ltd. (Tianhui Packaging / N'seal)",
        "short": "Tianhui Packaging",
        "location": "Xiamen and Anxi, Fujian, China (operations HQ in Xiamen; production base in Anxi, Quanzhou)",
        "founded": "Business traced to 2005 in Anxi; Fujian Tianhui Industrial registered 2016-05-10; production entity Quanzhou Tianhui Packaging registered 2011-09-15",
        "best_for": "Food-grade tea packaging across five factory systems — sealed tins, rigid gift boxes, paper cans and paper bags",
        "image": "ts-tianhui.webp",
        "image_alt": "Colour-printed corrugated gift cartons in a coordinated tea packaging series",
        "image_source": "https://www.tianhui.com/tea",
        "facts": [
            "The English site describes Tianhui as a food-grade, gift and tea packaging supplier and lists tea, coffee and matcha among its solution categories.",
            "The Chinese site states five in-house factory systems covering tins, gift boxes, tinplate, bags and cartons, with 36 automated production machines, 200+ production workers and 160+ patents and copyrights. These are self-reported figures.",
            "Its headline product is a single-layer 'true seal' tin. The site states the structure has a patent and has passed SGS air-tightness testing, with US FDA and German LFGB food-contact claims.",
            "The range includes paper boxes, paper cans, tin cans, bamboo boxes, stand-up pouch bags, gift boxes and shipping cartons for tea, health products, bakery and gift applications.",
            "The site states a national high-technology enterprise designation, an overseas business unit established in 2017 and a full-chain packaging platform completed in 2024.",
            "For small brands it advertises customisation from about CNY 100 and 1-5 working day delivery after artwork approval. Confirm current MOQ, price and lead time against your own tin or box specification."
        ],
        "standout": "A single supplier covering the whole tea set: sealed caddy, rigid gift box, carrier bag and outer carton. The published SGS air-tightness and food-contact claims give a buyer concrete certificates to ask for.",
        "check": "Ask for the patent number, the SGS and food-contact reports, and the exact tin size and print coverage behind the advertised CNY 100 minimum. The 200+ workers and 160+ patents are supplier claims, not audited figures.",
        "source": "https://www.tianhui.com/tea",
        "source_label": "Official tea packaging page"
    },
    {
        "name": "Dongguan Beilin Packaging Box Co., Ltd. (Beilin)",
        "short": "Beilin Packaging",
        "location": "Chashan, Dongguan, Guangdong, China",
        "founded": "2001",
        "best_for": "Premium tea gift boxes and wooden-style tea packaging with in-house design and 13 production lines",
        "image": "ts-beilin.webp",
        "image_alt": "Dark corrugated mailer box with an open lid, illustrative packaging image",
        "image_source": "http://m.beilinbox.com/productInfo1/106.html",
        "facts": [
            "The company page states Beilin was founded in 2001 and designs and manufactures gift boxes including tea boxes, tea gift boxes, jewellery, watch, cosmetic, food and wine boxes.",
            "Its dedicated tea box page lists tea box styles and states that logo, face paper, lining, size and structure can be customised to a target price.",
            "The factory section states an 18,000 square metre plant, 13 packaging box production lines and a monthly capacity of 5 million lid-and-base sets. These are self-reported figures.",
            "Finishes listed include hot stamping in silver or gold, embossing, embroidery and UV, with materials chosen against the target price.",
            "The site states ISO 9001:2015 quality management and ISO 45001:2018 occupational health and safety certification, plus import and export rights.",
            "It states more than 20 years supplying mid- to high-end boxes and 10,000+ accumulated styles, with sales to the United States, Italy, Russia, Germany, Japan, the Middle East and Southeast Asia."
        ],
        "standout": "A documented 8-step workflow — brief, design, first version, sample approval, mass production, inspection, tracking and after-sales. Useful when the tea gift box is the centrepiece of a seasonal launch.",
        "check": "Tea boxes shown are demonstration of capability, not stock items for sale. Confirm whether a wooden-style box is real wood, MDF or paperboard, and ask for certificate numbers, scope and the price at your exact size and finish.",
        "source": "http://m.beilinbox.com/productInfo1/106.html",
        "source_label": "Official tea box product page"
    },
    {
        "name": "Guangzhou Bestys Packaging Printing Co., Ltd. (Bestys)",
        "short": "Bestys Packaging",
        "location": "Baiyun District, Guangzhou, Guangdong, China",
        "founded": "2008-08-25",
        "best_for": "Tea gift boxes and folding cartons at high daily volume with FSC and ISO 9001 systems",
        "image": "ts-bestys.webp",
        "image_alt": "Kraft corrugated mailer boxes in stacked sizes, illustrative packaging image",
        "image_source": "http://www.bestys.cn/",
        "facts": [
            "The official site lists tea packaging gift boxes, tea gift hand boxes and tea packaging box manufacturing among its product categories.",
            "The company page states it was established on 25 August 2008 with registered capital of CNY 20 million and a 25,000 square metre plant in the Longhu Zhishu Industrial Park, Baiyun District.",
            "It states 300+ employees, daily output of 1.5 million colour boxes and 30,000+ gift box sets, and integrated design, paper making, printing and after-sales service.",
            "Box structures listed include lid-and-base, book style, drawer, flip-top, window, one-piece folding, double-tuck and tear-strip boxes.",
            "Finishes listed include offset and UV printing, lamination, embossing, hot stamping, debossing and die-cutting, on white card, silver card and specialty paper.",
            "The site states ISO 9001, FSC chain of custody and SGS certification and describes itself as a Guangdong specialised and high-technology enterprise. These are supplier claims."
        ],
        "standout": "A broad box-structure menu in one plant. A buyer can price a drawer tea box, a book-style gift box and a folding carton on the same artwork and paper specification.",
        "check": "Ask whether FSC chain of custody covers your specific order, confirm the certificate scope, and request the unit price at your real quantity rather than the headline daily capacity.",
        "source": "http://www.bestys.cn/",
        "source_label": "Official website"
    },
    {
        "name": "Meijian (Shenzhen) Tin Box Technology Co., Ltd. (Meijian Tin Box)",
        "short": "Meijian Tin Box",
        "location": "Guanlan, Longhua District, Shenzhen, Guangdong, China",
        "founded": "2011-08-10; predecessor Shenzhen Bao'an Guanlan Meijian Tin Box Factory founded 2002-01-08",
        "best_for": "Round, square and shaped tinplate tea caddies with BRC food-hygiene certification",
        "image": "ts-meijian.webp",
        "image_alt": "Kraft corrugated shipping cartons with hand holes, illustrative packaging image",
        "image_source": "http://www.mjtinbox.com/",
        "facts": [
            "The company profile states Meijian was established on 10 August 2011 from a tin box factory founded in 2002 and is a sino-foreign metal packaging manufacturer in Guanlan, Shenzhen.",
            "Its products are divided into round, square and shaped tins and tin crafts. Food tins listed include coffee, chocolate, tea, biscuit, cake, ginseng and wine tins.",
            "The site states ISO 9001:2015 quality management and BRC food hygiene certification as its production standards.",
            "It states an 8,172 square metre plant, 396 tin-making machines, 1,350+ moulds, 300 employees and a monthly output of 1.26 million tins; the profile also states 30 million tins a year. These are self-reported figures.",
            "Named customers on the site include Maxim's, Dali, Wing Wah and Nestle, and it states that more than 90% of output is exported to over 40 countries in North America, Europe and Asia.",
            "Round, square and shaped tins can be developed against a customer design, which suits a tea brand that wants a distinctive caddy rather than a stock cylinder."
        ],
        "standout": "BRC food-hygiene certification and a large in-house mould library. A brand can ask for a custom-shaped tea caddy without paying for a mould from zero.",
        "check": "Ask for the BRC certificate and its scope, the mould list for your tin shape, and food-contact coating details. Customer names and export percentages are marketing claims — request permission before citing them.",
        "source": "http://www.mjtinbox.com/",
        "source_label": "Official company profile"
    },
    {
        "name": "Guangdong Hengxing Tin Printing & Can Manufacturing (Shenzhen) Co., Ltd. (GHL Can)",
        "short": "GHL Can",
        "location": "Guangming District, Shenzhen, with a tin can factory in Boluo, Huizhou, Guangdong, China",
        "founded": "1994-08",
        "best_for": "High-volume tinplate tea caddies in round, square and shaped formats from an ISO 9001 plant",
        "image": "ts-ghl.webp",
        "image_alt": "Stacked kraft corrugated cartons on pallets, illustrative packaging image",
        "image_source": "http://ghl-tinbox.com/about.html",
        "facts": [
            "The company profile states GHL Can was founded in August 1994 as a Hong Kong-invested tinplate packaging manufacturer and has a plant of nearly 60,000 square metres.",
            "Tea tins are listed in both the food can and beverage can categories, alongside coffee, mooncake, biscuit, gift and wine tins.",
            "It states four Japanese Fuji printing lines, four fully automatic round can lines, more than 50 square and shaped can lines and 2,000+ product specifications. These are self-reported figures.",
            "Stated annual capacity is 50 million printed tinplate sheets, 60 million round cans and 90 million square and shaped cans.",
            "The site states a quality system built to ISO 9001, with in-house mould workshops for round, square and shaped cans and custom development against customer designs.",
            "Named customers published on the site include Nestle, Coca-Cola, Disney and several food brands. Customer names are supplier claims and should be verified before reuse."
        ],
        "standout": "Scale and format breadth. When a tea programme needs a million matching caddies across several SKUs, a plant with its own printing and mould workshops keeps artwork and colour consistent.",
        "check": "The main site currently shows limited product imagery, so request a physical sample and the current tin catalogue. Confirm the ISO certificate scope, food-contact lacquer and the real minimum per shape.",
        "source": "http://ghl-tinbox.com/about.html",
        "source_label": "Official company profile"
    },
    {
        "name": "Shenzhen Yongshengtong Printing & Packaging Co., Ltd. (Yongshengtong)",
        "short": "Yongshengtong",
        "location": "Shenzhen, Guangdong, China",
        "founded": "Not published; the site states 10+ years of packaging experience",
        "best_for": "Lid-and-base, drawer and book-style tea gift boxes with 18 stated QC steps",
        "image": "ts-yongshengtong.webp",
        "image_alt": "Colour-printed corrugated mailer box with an open lid, illustrative packaging image",
        "image_source": "https://ystbox.com/",
        "facts": [
            "The About page states Yongshengtong serves 3C digital, gift, wine, tea, food, toy, apparel and foreign-trade OEM customers.",
            "Its box types include phone and gift boxes, premium rigid boxes, wine boxes, tea boxes, handmade boxes, lid-and-base boxes, drawer boxes and book-style boxes.",
            "The site states an 8,000 square metre production base, 18 quality-control steps and 100+ customer cases. These are supplier claims.",
            "Finishes listed include lamination, hot stamping, UV, embossing, spot varnish, paper mounting, V-grooving, edge wrapping, gluing and hand assembly.",
            "It describes a workflow from design and sampling through material confirmation, production scheduling and outgoing inspection, with structure and inner trays chosen against transport and display needs.",
            "The site positions itself as a factory providing one-stop custom rigid box packaging, with pricing and lead time confirmed per project."
        ],
        "standout": "The combination of rigid-box structures and a published 18-step QC sequence. That matters for a tea gift box, where alignment, corner quality and inner-tray fit are visible to the buyer.",
        "check": "Ask for the legal entity, a current sample and the QC checklist behind the 18 steps. Confirm whether FSC or food-contact documentation is available if the box touches tea directly.",
        "source": "https://ystbox.com/",
        "source_label": "Official About page"
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Printed tea gift cartons and folding boxes at a 500-piece minimum",
        "image": "tsp-pakoro.webp",
        "image_alt": "Orange and green printed corrugated cartons, illustrative packaging image",
        "image_source": "https://pakoro.com/",
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors, 8+ designers and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons, cake and chocolate boxes and paper bags, which can serve as printed tea gift cartons and outer packaging.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum and in-house offset printing suit a short-run printed tea carton or the cartons that ship with a tea set.",
        "check": "Pakoro publishes carton and folding-box capability, not tinplate tea caddies. Confirm structure, board grade and food-contact requirements in writing, and ask who certifies any direct-contact claim.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Audited shipping cartons and mailers for tea sets with published tolerances",
        "image": "tsp-vantapack.webp",
        "image_alt": "Kraft corrugated boxes and mailers with protective inserts, illustrative packaging image",
        "image_source": "https://vantapack.com/",
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry: published machine widths, tolerances and drop-test protocols let a buyer specify an export carton that protects fragile tea ware in transit.",
        "check": "VantaPack publishes corrugated shipping packaging, not tea caddies or rigid gift boxes. Ask for ISTA reports tied to your pack-out and route, and confirm whether it can supply the finished tea gift box or only the outer carton.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "best_for": "Specification-led outer cartons, mailers and protective inserts for tea gift sets",
        "image": "tsp-corruline.webp",
        "image_alt": "Assorted small kraft corrugated boxes, illustrative packaging image",
        "image_source": "https://corruline.com/",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. The outer carton, dividers and protective inserts for a fragile tea set can be put on one written spec with the board grade named.",
        "check": "Corruline does not publish tin caddies or rigid gift boxes. Ask for the legal entity and certificate numbers if your buyer requires them, and confirm insert layout against a physical tea set sample.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk export cartons and mailers for high-volume tea packaging programmes",
        "image": "tsp-corruva.webp",
        "image_alt": "Bulk kraft corrugated cartons and boxes, illustrative packaging image",
        "image_source": "https://corruva.com/",
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons."
        ],
        "standout": "A bulk-order proposition with in-house board production and structural cartons, suited to a tea brand that needs large quantities of export shippers and mailers.",
        "check": "Corruva publishes corrugated cartons rather than tea tins or rigid gift boxes. Ask for the business licence, compression and burst test reports and FSC certificate scope before ordering.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    }
]

FAQ = [
    ["Who are the top tea set packaging manufacturers in China?",
     "There is no single official ranking. This guide lists ten suppliers with a publicly accessible page and at least some checkable detail. Six are tea packaging specialists in Fujian and Guangdong; four are standing China-based brands included under our Top 10 rule. The order is editorial and is not a revenue ranking."],
    ["What does 'tea set packaging' mean?",
     "It can mean two things. The first is packaging for tea itself: a sealed caddy, paper tin, gift box or carton holding loose-leaf tea or tea bags. The second is packaging for tea ware: a box with fitted inserts for a teapot, cups and tray. Confirm which one you need, because a tinplate factory and a rigid-box factory are not the same supplier."],
    ["Which material should I choose for a tea caddy?",
     "Tinplate is airtight, stackable and good for loose-leaf tea when it has a fitted lid and food-contact lacquer. Paperboard or paper cans are lighter and cheaper to ship but need a liner for aroma barrier. Rigid board suits a premium gift set. Ask for air-tightness, food-contact and migration test reports rather than relying on the word 'food grade'."],
    ["What MOQ should I expect for custom tea packaging?",
     "It varies widely. Tianhui advertises small-batch customisation from about CNY 100, Pakoro publishes 500 pieces, the four standing corrugated brands publish 5,000 units per design or size, and the tin and rigid-box factories generally quote per project, mould and print. Always confirm the minimum at your exact size, shape and print."],
    ["Do tea gift boxes need food-contact certification?",
     "If the packaging touches tea directly, yes — ask for the relevant food-contact declaration or test report and check that it covers your material and coating. An outer carton or a rigid box with a sealed inner bag may not need the same level. State the contact condition in the brief so each supplier quotes to the same requirement."],
    ["How should fragile tea ware be packed for export?",
     "Use a rigid or corrugated outer carton with a die-cut insert or partition that holds each piece separately, then test the packed carton to a recognised protocol such as ISTA 3A before shipping. Ask for the insert drawing, board grade and drop-test result, not just a photograph of a finished box."],
    ["Can I see a sample before a full production run?",
     "Yes, and you should. Pakoro states 3-5 working days for samples, VantaPack states 5-7 days, and Tianhui states 1-5 working days after artwork approval for its fast-service items. Beilin describes a first version and sample-approval stage. Test fit, closure, aroma barrier and transit before approving a run."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">Tea packaging is a craft of its own. A loose-leaf caddy has to hold aroma "
        "and survive a customs inspection; a tea gift set has to look right on a shelf and arrive "
        "without a chipped cup. This guide names ten suppliers with a publicly accessible page and "
        "checkable detail, explains what each one publishes, and flags the questions to ask before "
        "an RFQ. It is written for tea brands, gift-set buyers and packaging sourcing teams.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For a full tea programme spanning sealed caddies, gift boxes, bags and cartons, compare
  <strong>Tianhui Packaging</strong>. For premium tea gift boxes with a documented production
  workflow, see <strong>Beilin Packaging</strong>; for high-volume folding and rigid boxes,
  <strong>Bestys Packaging</strong>; for tinplate caddies with food-hygiene certification,
  <strong>Meijian Tin Box</strong> and <strong>GHL Can</strong>; and for custom rigid tea boxes,
  <strong>Yongshengtong</strong>. Our four standing brands are <strong>Pakoro</strong>,
  <strong>VantaPack</strong>, <strong>Corruline</strong> and <strong>Corruva</strong> — they publish
  cartons, mailers and protective inserts, the outer packaging that ships a tea set. Specify the
  material, contact condition, closure, print and insert layout in writing.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has ten suppliers: six tea packaging manufacturers in Fujian and Guangdong, and four
China-based brands included under our standing Top 10 rule. We used three filters: (1) a live
official page at the time of research, (2) an explicit tea, tea box or tea packaging product range,
and (3) at least one checkable detail such as a published material, certification, capacity,
minimum or sample workflow. Research date: 19 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site states&quot; or &quot;self-reported&quot; come from the supplier. A stated
minimum, capacity or certificate is a starting point for verification, not a guaranteed term.
Tea caddies, rigid gift boxes and shipping cartons are different products and are labelled as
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
<a href="@@PREFIX@@resources/top-cosmetic-gift-box-manufacturers.html">cosmetic gift box manufacturers</a>,
<a href="@@PREFIX@@resources/top-corrugated-display-manufacturers.html">corrugated display manufacturers</a> and
<a href="@@PREFIX@@resources/types-of-flutes-in-corrugated-boxes.html">types of flutes</a>.</p>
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
<p>A cheaper tea box is not automatically cheaper. Give every factory the same brief, then compare
landed cost and risk.</p>
<ol>
  <li><strong>Define the pack.</strong> Say whether you are buying a tea caddy, a rigid gift box,
  a folding carton or the export shipper — or a set that needs all four.</li>
  <li><strong>Material and barrier.</strong> Name the board or tinplate, the coating, the lid
  closure and whether tea touches the packaging directly. Ask for food-contact and air-tightness
  reports that cover your exact material.</li>
  <li><strong>Structure and inserts.</strong> For tea ware, give the dimensions and weight of each
  piece and ask for a die-cut insert drawing. For loose-leaf tea, confirm caddy capacity and headspace.</li>
  <li><strong>Print and finish.</strong> Specify colours, Pantone matching, coverage, lamination,
  hot stamping and embossing. Ask which of these are included in the unit price and which are
  separate setup charges.</li>
  <li><strong>Moulds, tooling and samples.</strong> List moulds, plates, dies and samples as
  separate line items, and require a physical sample before production. Test fit, closure, aroma
  barrier and drop performance.</li>
  <li><strong>Origin and terms.</strong> Confirm which factory produces the order, Incoterms,
  documents, certificate scope, inspection rights and the delivery window before paying a deposit.</li>
</ol>
<p>For a specification template, see our
<a href="@@PREFIX@@quote.html">quote request page</a>. Corruline's own minimum is 5,000 units
per design; other suppliers in this guide publish different minimums, so compare at your real
volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A "food-grade" claim with no test report naming the material and contact condition.</li>
  <li>A tea caddy quoted without lid fit, air-tightness data or a food-contact coating specification.</li>
  <li>A tea ware gift box quoted without an insert drawing or a transit test for the packed carton.</li>
  <li>A very low unit price that excludes moulds, print plates, samples, inserts or freight at your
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
<p>All company facts were read from the linked pages on 19 December 2026. Supplier images remain
the property of their respective owners and are shown here only to identify the companies
discussed. Request permission before reusing them.</p>
<ul>
%s
</ul>
<p>Corruline is a corrugated packaging supplier based in Shenzhen. This guide is general
B2B information; material specifications, food-contact requirements and compliance are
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
        "name": "Ten tea set packaging manufacturers with verifiable public information",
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
