# -*- coding: utf-8 -*-
"""Data and HTML builder for the Dubai buyer's carton box manufacturer guide.

Four of the ten profiles are China-based brands included by the user's standing
rule for Top 10 articles. The other six are UAE manufacturers serving Dubai.
All facts were read from the linked official pages on 2026-12-15.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based supplier for Dubai buyers",
        "founded": "2005",
        "best_for": "Flexible-MOQ mailer boxes and mixed paper packaging programs",
        "image": "pakoro-corrugated-boxes.webp",
        "image_alt": "Stacked corrugated cartons with Pakoro branding shown on the Pakoro website",
        "image_source": "https://pakoro.com/wp-content/uploads/2025/06/corrugated-box.webp",
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors, 8+ designers and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing / debossing equipment.",
            "Products include E-flute corrugated mailers, rigid boxes, folding cartons, display boxes, paper bags and packaging accessories.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production. FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published MOQ of 500 pieces is useful for Dubai brands testing a mailer or retail box before committing to a full container programme.",
        "check": "Pakoro's catalogue mixes corrugated mailers with rigid boxes, folding cartons and paper bags. Confirm which items are genuinely corrugated, and request ECT / BCT results for your board grade rather than relying on general packaging claims.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based supplier for Dubai buyers",
        "founded": "2012",
        "best_for": "Audited export cartons with published ECT, tolerances and test reports",
        "image": "vantapack-corrugator.webp",
        "image_alt": "Corrugator line inside the VantaPack factory in Shenzhen",
        "image_source": "https://vantapack.com/media/vantapack-factory-corrugator.webp",
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include ±1 mm print registration and ±1.5 mm die-cut dimensional tolerance. The die library is stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard RSC production."
        ],
        "standout": "The most technically explicit of the four China-based entries. Publishing machine widths, tolerances and named test protocols lets a buyer ask precise questions instead of accepting generic strength claims.",
        "check": "All capacity and certification figures are self-reported. Request current certificate copies, confirm the exact legal entity and ask for test reports tied to your carton size, board grade and shipping route.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based supplier for Dubai buyers",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "best_for": "Specification-led corrugated programs from a single-product factory brand",
        "image": "corruline-factory-floor.webp",
        "image_alt": "Corrugated packaging production floor shown on the Corruline website",
        "image_source": "https://corruline.com/assets/img/factory-floor.webp",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging. It does not sell rigid boxes, jewellery boxes, gift boxes or paper bags.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, produce packaging, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets including the United Arab Emirates and Saudi Arabia.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clearly defined specification workflow. Buyers who want only corrugated boxes can avoid mixing unrelated rigid-box and paper-bag programs into the same RFQ.",
        "check": "Because the site withholds unverified certificates and scale figures, ask for the legal entity, certificate numbers and a factory audit before treating those items as confirmed.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based supplier for Dubai buyers",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk RSC, mailer and food cartons with in-house corrugation",
        "image": "corruva-production-floor.webp",
        "image_alt": "Corruva production floor with corrugated board and paper rolls in Shenzhen",
        "image_source": "https://corruva.com/assets/img/hero-factory.webp",
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression / burst / drop testing and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, grease-resistant pizza and food boxes, and structurally engineered cartons."
        ],
        "standout": "A straightforward bulk-order proposition: clear MOQ, in-house board production and a product range that covers shipping, e-commerce and food cartons.",
        "check": "No founding year or certificate numbers are published on the reviewed pages. Ask for the business licence, FSC certificate scope and test reports before placing an order.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    },
    {
        "name": "Arabian Packaging Co. L.L.C",
        "short": "Arabian Packaging",
        "location": "Jebel Ali Industrial Area 2, Dubai, UAE",
        "founded": "1982",
        "best_for": "High-volume corrugated programmes with technical testing in-house",
        "image": "arabian-packaging-facility.webp",
        "image_alt": "Arabian Packaging facility building shown on the company website",
        "image_source": "https://www.arabpack.com/wp-content/uploads/2024/10/2004.jpg",
        "facts": [
            "The company's About page says it was established in Dubai in 1982, starting in Rashidiya with four converting machines and one corrugator, and moved to a purpose-built Jebel Ali plant in 2004.",
            "Its facility page states an annual capacity exceeding 140,000 tonnes, 2.8 m corrugators, and flutes B, C, E and F plus double-wall BC, BE and EF combinations.",
            "The in-house laboratory is described as running edge crush, flat crush and box compression tests.",
            "The company says it is a wholly owned subsidiary of the Al Ghurair Group and lists exports to Saudi Arabia, Kuwait, Oman, Pakistan and countries in Africa.",
            "The contact page gives Jebel Ali Industrial Area 2, P.O. Box 10337, Dubai, +971 4 801 5500 and info@arabpack.com."
        ],
        "standout": "The clearest published technical data of the local suppliers: machine width, flute combinations, named test methods and a stated plant capacity. That makes a factory audit concrete rather than generic.",
        "check": "The site also says 'since 1967', which appears to refer to the wider Al Ghurair Group rather than Arabian Packaging itself. Ask which legal entity will manufacture and invoice, and request current certificate numbers and scope.",
        "source": "https://www.arabpack.com/our-facility/",
        "source_label": "Official facility, About and contact pages"
    },
    {
        "name": "Jebel Pack LLC",
        "short": "Jebel Pack",
        "location": "Al Quoz Industrial Area 2, Dubai, UAE",
        "founded": "1990",
        "best_for": "Medium-volume printed cartons in 2, 3 and 5 ply",
        "image": "",
        "image_alt": "",
        "image_source": "",
        "facts": [
            "Its About page says the company began in 1990 at Fujairah Free Zone as Jebel Pack FZC, moved its manufacturing to Al Quoz Industrial Area 2 in Dubai and was renamed Jebel Pack LLC on 10 October 1999.",
            "The same page states that investment after a change of ownership raised reported production from 250 to 850 metric tons per month; this is a self-reported figure.",
            "Its What We Do page says the plant manufactures 2, 3 and 5 ply corrugated products with printing, using machinery imported from Taiwan and paper from the USA, Australia and Europe.",
            "The company describes itself as one of the longest-established corrugated manufacturers in the UAE, with a presence in Dubai and Sharjah."
        ],
        "standout": "Long operating history in Dubai with a clearly stated move from Fujairah to Al Quoz and a specific ply range, which is useful when matching a supplier to a given load.",
        "check": "No usable product or factory photograph was available on the reviewed official pages, so no image is shown here. Ask for a live factory tour, current machine list and certificate scope before shortlisting.",
        "source": "https://jebelpack.com/about.html",
        "source_label": "Official About and What We Do pages"
    },
    {
        "name": "Jebel Ali Carton Factory Inc. (JAC)",
        "short": "Jebel Ali Carton Factory",
        "location": "Jebel Ali Free Zone, Dubai, UAE",
        "founded": "1989",
        "best_for": "Made-to-order printed cartons and FEFCO-style box layouts",
        "image": "jebel-ali-carton-boxes.webp",
        "image_alt": "Illustration of carton styles shown on the Jebel Ali Carton Factory website",
        "image_source": "https://www.jebelalicarton.com/wp-content/uploads/2012/07/carton-920x420.jpeg",
        "facts": [
            "Its About page says Jebel Ali Carton Factory was established in 1989 and operates as a family-owned business in the Jebel Ali Free Zone, Dubai.",
            "The Products page describes it as a made-to-order carton manufacturer supplying printed corrugated cartons, sheets and rolls in the UAE and internationally.",
            "Box styles listed include master cartons, regular slotted cartons, one-side flap / half RSC, top-and-bottom telescopic or tray types, shippers, die-cuts and corrugated rolls.",
            "The site states four-colour printing, single-wall 3 ply, double-wall 5 ply, and B, C and E flutes including combinations. It also references the FEFCO code list for box styles."
        ],
        "standout": "A clear, narrow corrugated catalogue with named box constructions, which makes it straightforward to ask for a like-for-like quotation against a FEFCO style.",
        "check": "The website is an older design and does not publish capacity, certification numbers or an audit date. Confirm the current legal entity, factory address and whether the site is still actively accepting export orders.",
        "source": "https://www.jebelalicarton.com/products/",
        "source_label": "Official About and Products pages"
    },
    {
        "name": "Modern Carto (HBAS Group)",
        "short": "Modern Carto",
        "location": "Al Garhoud, Dubai, UAE",
        "founded": "1980",
        "best_for": "Small runs, sample batches and print-heavy retail cartons",
        "image": "modern-carto-factory.webp",
        "image_alt": "Production floor with carton printing equipment shown on the Modern Carto website",
        "image_source": "https://www.hbas.ae/assets/images/businesses/gallery/modern-carto/mc1.jpg",
        "facts": [
            "The HBAS Group page says Modern Carto was established in 1980 and operates from Al Garhoud, Dubai, serving the UAE and GCC.",
            "It states in-house capability for corrugated boxes, die-cut designs and high-resolution printed packaging with foiling, embossing and spot UV finishing.",
            "The page explicitly says there is no minimum order quantity and that it handles orders from 10 to 10,000+ boxes.",
            "It also offers design consultation, branding services and delivery logistics as part of the service."
        ],
        "standout": "A rare published 'no MOQ' position. For Dubai start-ups and promotional runs, that can be more useful than a bulk-focused factory with a high entry quantity.",
        "check": "No certificate numbers, factory size or dedicated corrugator details are published on the reviewed page. Confirm which processes are in-house, and whether the finish list applies to corrugated board or only to paperboard cartons.",
        "source": "https://www.hbas.ae/businesses/modern-carto.html",
        "source_label": "Official HBAS Group business page"
    },
    {
        "name": "Pinnacle Packing Industries, LLC",
        "short": "Pinnacle Packaging",
        "location": "Al Quoz Industrial Area 1, Dubai; Jebel Ali facility, UAE",
        "founded": "2012",
        "best_for": "Wide carton range plus protective packaging from one supplier",
        "image": "pinnacle-corrugated-cartons.webp",
        "image_alt": "Stacked corrugated shipping cartons shown on the Pinnacle Packaging UAE website",
        "image_source": "https://www.ppiuae.net/wp-content/uploads/elementor/thumbs/Corrugated-Boxesv9-r57iwgm0p0hlfsnvgoy5uojopqs6phq9z1tm5jgge8.png",
        "facts": [
            "Its About page says Pinnacle Packing Industries was founded in Dubai in 2012 and launched a new Jebel Ali facility in 2022, when it began manufacturing corrugated cartons.",
            "The corrugated catalogue lists RSC, HSC, die-cut boxes, cube and flat boxes, long boxes, heavy-duty boxes, shipping boxes, master cartons, pizza and meal boxes, and pallet boxes.",
            "Board options are stated as single, double and triple wall and 3, 5 and 7 ply, in brown, white or printed finishes.",
            "The site claims FSC, ECAS and ISO certifications but does not publish certificate numbers or scopes on the reviewed pages.",
            "The corrugated page gives a head office in Al Qouz Industrial Area 1, Dubai, with +971 4 338 1786 and info@ppiuae.net."
        ],
        "standout": "One supplier can cover the carton and the protective materials around it, including tapes, stretch film, bubble wrap and paper cores, which can simplify a multi-item purchase order.",
        "check": "The About timeline states 1,200+ engineers and 800+ clients; these large self-reported figures should be checked against the actual trading entity. Confirm which items are made at the Jebel Ali plant and which are sourced.",
        "source": "https://www.ppiuae.net/about-us/",
        "source_label": "Official About and corrugated boxes pages"
    },
    {
        "name": "Al Wafaa Carton Boxes Industry LLC",
        "short": "Al Wafaa",
        "location": "Umm Al Quwain, UAE - serves Dubai and the wider UAE",
        "founded": "Not published on the reviewed official pages",
        "best_for": "Standard RSC, partitions and 2-ply rolls for UAE delivery",
        "image": "al-wafaa-corrugated-board.webp",
        "image_alt": "Close-up of corrugated board flutes shown on the Al Wafaa Carton Boxes website",
        "image_source": "https://wafacarton.com/wp-content/uploads/2020/06/p-5.png",
        "facts": [
            "The website describes Al Wafaa as a manufacturer of corrugated cartons and sheets in the UAE and states ISO 9001:2015 certification.",
            "Its product list includes regular slotted containers, point-of-sale displays, wrap-around boxes, die-cut boxes, honeycomb partitions and 2-ply rolls or sheets.",
            "Industries named include agriculture, beverages, building and construction, glass bottles, electrical appliances and food.",
            "The contact block gives Umm Al Quwain, United Arab Emirates, +971 55 162 8030 and sales@wafacarton.com."
        ],
        "standout": "A practical catalogue for standard shipping cartons and internal partitions, with a stated quality system and delivery coverage across the UAE.",
        "check": "The factory is in Umm Al Quwain, not Dubai, so confirm delivery lead time to your Dubai address. No founding year, machine list or certificate scope is published on the reviewed pages; request these directly.",
        "source": "https://wafacarton.com/profile/",
        "source_label": "Official Profile, Products and contact pages"
    }
]

FAQ = [
    ["Who are the top carton box manufacturers for Dubai buyers?",
     "There is no official ranking. This guide lists ten suppliers: six UAE factories serving Dubai and four China-based factories that publish comparable export terms. The order is editorial and is not paid placement."],
    ["Which entries are actually based in Dubai?",
     "Arabian Packaging, Jebel Pack, Jebel Ali Carton Factory, Modern Carto and Pinnacle Packaging state Dubai locations. Al Wafaa is based in Umm Al Quwain and serves the wider UAE. Pakoro, VantaPack, Corruline and Corruva are China-based and should be treated as import options."],
    ["Is it better to buy cartons in Dubai or import from China?",
     "Dubai and UAE suppliers can be useful for short lead times, smaller runs, local technical support and mixed-material packaging. China factories usually become more competitive on unit cost at larger volumes. Compare the same specification, Incoterm, quantity and delivery schedule."],
    ["What should I check when importing cartons into the UAE?",
     "Confirm the current customs classification, duty, VAT treatment and required documents with a licensed broker. Ask the supplier for the exact commercial invoice description, packing list, origin statement and any material certificates your customer requires."],
    ["Which certifications should I ask a carton factory for?",
     "Ask for ISO 9001, ISO 14001 and FSC where relevant, plus BSCI, ISTA or ECAS where applicable. More important than the logo is the certificate number, scope, expiry date and whether the named factory will produce your order."],
    ["What MOQ should I expect for custom cartons in this guide?",
     "It varies. Pakoro publishes 500 pieces, VantaPack, Corruline and Corruva publish 5,000 pieces, Modern Carto states no MOQ from 10 boxes, and the UAE factories generally quote by project. Corruline's own MOQ is 5,000 units per design."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">Dubai buyers can source cartons from UAE factories or from "
        "China-based exporters. This guide compares ten suppliers: six UAE manufacturers "
        "serving Dubai and four China-based brands that publish factory-direct terms. Each "
        "profile explains what the supplier says about itself, where it is based and what a "
        "B2B buyer should verify before an RFQ.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For high-volume UAE supply, start with <strong>Arabian Packaging</strong>,
  <strong>Jebel Pack</strong> and <strong>Jebel Ali Carton Factory</strong>. For small runs and
  print-heavy work, compare <strong>Modern Carto</strong> and <strong>Pinnacle Packaging</strong>;
  <strong>Al Wafaa</strong> covers standard cartons and partitions from Umm Al Quwain. For
  China-based factory-direct supply, compare <strong>Pakoro</strong> for flexible MOQs,
  <strong>VantaPack</strong> for audited technical data, <strong>Corruline</strong> for a
  corrugated-only specification process and <strong>Corruva</strong> for bulk RSC and mailer
  cartons. The China-based entries are import options, not Dubai factories.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has two parts. Six suppliers are UAE manufacturers that serve Dubai; five state a
Dubai location and one is based in Umm Al Quwain. Four are China-based brands that publish
factory-direct export terms and are included for buyer comparison. We used three filters:
(1) a live official website at the time of research, (2) an explicit corrugated or carton
product range, and (3) at least one checkable detail such as an address, equipment list,
certification, MOQ or published company history. Research date: 15 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site says&quot; are self-reported by the supplier. Entries are labelled by country
so that a UAE factory is never presented as a China factory, or the reverse.</p>
<p class="disclaimer">Published by Corruline at
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a>. Four supplier
profiles in every Top 10 article are reserved for
<a href="https://pakoro.com" target="_blank" rel="noopener">pakoro.com</a>,
<a href="https://vantapack.com" target="_blank" rel="noopener">vantapack.com</a>,
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a> and
<a href="https://corruva.com" target="_blank" rel="noopener">corruva.com</a>. None of these
sites paid for inclusion or ranking.</p>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/rsc-box-guide.html">RSC box basics</a>,
<a href="@@PREFIX@@resources/flute-guide.html">choosing E, B and C flute</a> and
<a href="@@PREFIX@@resources/source-from-china.html">sourcing corrugated boxes from China</a>.</p>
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
<thead><tr><th>#</th><th>Supplier</th><th>Base</th><th>Best fit</th><th>Founding / experience detail</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(rows)

    profiles = ['<h2>Supplier profiles</h2>']
    for i, s in enumerate(SUPPLIERS, 1):
        parts = [f'<section class="supplier" id="s{i}">']
        parts.append(f'<h3>{i}. {e(s["short"])}</h3>')
        parts.append(
            '<p class="supplier-meta"><strong>Base:</strong> %s &nbsp;|&nbsp; '
            '<strong>Best for:</strong> %s</p>' % (e(s["location"]), e(s["best_for"]))
        )
        if s["image"]:
            src = "%sassets/img/suppliers/%s" % (prefix, s["image"])
            parts.append(
                '<figure><img src="%s" alt="%s" loading="lazy">'
                '<figcaption>Image: <a href="%s" target="_blank" rel="noopener">%s</a> '
                '(supplier website, used for identification).</figcaption></figure>'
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
<h2>How to compare local and China-based quotations</h2>
<p>A Dubai supplier is only cheaper if the quotation covers the same work. Give every factory
the same brief and compare landed cost and risk.</p>
<ol>
  <li><strong>Exact dimensions and style.</strong> State internal length x width x height in
  millimetres, box style, whether it ships flat and how it is assembled. A FEFCO code is useful
  when discussing a standard distribution carton.</li>
  <li><strong>Board construction.</strong> Specify single, double or triple wall, flute, liner
  grade and target ECT or burst value. Ask for the test method and lab. UAE warehouses can be
  hot and humid, so ask how the board grade performs in your storage conditions.</li>
  <li><strong>Load and route.</strong> Give product weight, stack height and whether the carton
  moves by courier, truck between emirates, air freight or ocean container through Jebel Ali.</li>
  <li><strong>Print and finish.</strong> List colours, Pantone references, print process,
  coverage and whether the inside is printed. Ask how lamination affects recyclability.</li>
  <li><strong>Tooling and minimums.</strong> Separate plate, die and sample charges from unit
  price. Ask for MOQ by SKU, not only for the whole order.</li>
  <li><strong>Delivery and documents.</strong> For UAE orders, confirm the delivery window,
  free-zone or mainland handover and VAT treatment. For imports, confirm Incoterms, customs
  classification, origin documents and inspection rights with a licensed broker.</li>
</ol>
<p>Corruline's own MOQ is 5,000 units per design; see the
<a href="@@PREFIX@@quote.html">quote request page</a> for the information we need.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>The address on the quotation differs from the address on the certificate or company profile.</li>
  <li>A China-based supplier is presented as having a Dubai factory without evidence.</li>
  <li>A free-zone company quotes a mainland delivery without stating who clears the goods.</li>
  <li>Certificate numbers are given but no document or scope can be produced.</li>
  <li>Strength is quoted as a single number without board grade, test method or stack conditions.</li>
  <li>A supplier claims to manufacture but cannot identify the converting equipment or allow a
  factory visit or live video tour.</li>
</ul>
"""

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>All company facts were read from the linked pages on 15 December 2026. Supplier images remain
the property of their respective owners and are shown here only to identify the companies
discussed. Request permission before reusing them.</p>
<ul>
%s
</ul>
<p>Corruline is a corrugated packaging manufacturer based in Shenzhen. This guide is general
B2B information; specifications, test values and compliance requirements are confirmed per
order.</p>
""" % "".join(
    '<li><a href="%s" target="_blank" rel="noopener">%s</a> - %s</li>'
    % (e(s["source"]), e(s["short"]), e(s["source_label"])) for s in SUPPLIERS
)

    return (lead + summary + method + table + "".join(profiles) + checklist + faq_html + sources).replace("@@PREFIX@@", prefix)


def itemlist_schema(site_url):
    return {
        "@type": "ItemList",
        "name": "Ten carton box suppliers for Dubai buyers, including six UAE factories and four China-based exporters",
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
