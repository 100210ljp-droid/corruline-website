# -*- coding: utf-8 -*-
"""Data and HTML builder for the Singapore buyer's carton box manufacturer guide.

Four of the ten supplier profiles are China-based brands included by the user's
standing rule for Top 10 articles. The other six are Singapore manufacturers.
All facts were read from the linked official pages on 2026-12-15.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based supplier for Singapore buyers",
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
        "standout": "An unusually low published MOQ for a custom packaging manufacturer, which is useful for Singapore brands testing a new mailer or retail box before a larger run.",
        "check": "Pakoro's catalogue mixes corrugated mailers with rigid boxes, folding cartons and paper bags. Confirm which items are genuinely corrugated, and request ECT / BCT results for your board grade rather than relying on general packaging claims.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based supplier for Singapore buyers",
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
        "location": "Shenzhen, China - China-based supplier for Singapore buyers",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "best_for": "Specification-led corrugated programs from a single-product factory brand",
        "image": "corruline-factory-floor.webp",
        "image_alt": "Corrugated packaging production floor shown on the Corruline website",
        "image_source": "https://corruline.com/assets/img/factory-floor.webp",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging. It does not sell rigid boxes, jewellery boxes, gift boxes or paper bags.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, produce packaging, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets across North America, Europe, Oceania, the Middle East, Africa and Asia.",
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
        "location": "Shenzhen, China - China-based supplier for Singapore buyers",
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
        "name": "Tat Seng Packaging Group Ltd",
        "short": "Tat Seng Packaging",
        "location": "28 Senoko Drive, Singapore 758214",
        "founded": "1968 (sole proprietorship); listed in 2001",
        "best_for": "Large local and regional corrugated programs",
        "image": "tspg-corrugated-boards.webp",
        "image_alt": "Corrugated board handling shown on the Tat Seng Packaging website",
        "image_source": "https://www.tspg.sg/images/banners/corporate_profile.jpg",
        "facts": [
            "The official corporate profile says Tat Seng designs, manufactures and sells corrugated paper boards, cartons, die-cut boxes, assembly cartons and heavy-duty corrugated products.",
            "It began in 1968 as a sole proprietorship, incorporated the private company in 1977 and changed its name for listing in 2001.",
            "The group serves food and beverage, electronics, pharmaceuticals, chemicals, plastic and metal stamping, and other export-related industries.",
            "Its Integrated Management System covers ISO 9001 quality management and ISO 14001 environmental management.",
            "Singapore operations are supported by China plants in Suzhou, Nantong Rugao, Nantong Tongzhou, Hefei and Tianjin."
        ],
        "standout": "Public-company transparency. As an SGX-listed group, Tat Seng offers a level of corporate disclosure that most private carton factories do not publish.",
        "check": "Ask which legal entity and which plant will manufacture, invoice and ship your order. A group with Singapore and China facilities can quote very different lead times and origin terms.",
        "source": "https://www.tspg.sg/about-us/corporate-profile",
        "source_label": "Official corporate profile"
    },
    {
        "name": "AMB Packaging Pte Ltd",
        "short": "AMB Packaging",
        "location": "17 Senoko Loop, Woodlands East Industrial Estate, Singapore 758151",
        "founded": "1984",
        "best_for": "Print-rich cartons and retail-ready corrugated packaging",
        "image": "amb-corrugated-production.webp",
        "image_alt": "Worker handling corrugated cartons on the AMB Packaging production floor",
        "image_source": "https://www.ambpackaging.com.sg/wp-content/uploads/2026/01/Corrugated-Boxes-1024x683.webp",
        "facts": [
            "AMB's website says it has supplied corrugated packaging since 1984 and describes itself as a one-stop Singapore manufacturer.",
            "Its About page states that corrugators cover F, E, C and B flutes, and that finishing includes multi-colour flexo printing, flat-bed die cutting, automatic fold-and-glue, stitching and assembly.",
            "The company states it is the only Singapore facility offering flexo, offset and litho-laminated services under one roof; this is a self-reported claim.",
            "Its product list includes RSC, HSC, die-cut cartons, document boxes, heavy-duty boxes, corrugated partitions and dividers, facer rolls and offset-printed boxes."
        ],
        "standout": "Unusual process breadth for a local facility. A buyer can compare direct flexo print with litho-laminated graphics inside one factory rather than across several vendors.",
        "check": "Confirm which print process is actually quoted, ask for the FSC certificate scope, and check whether lamination affects the recyclability target of your finished carton.",
        "source": "https://www.ambpackaging.com.sg/about/",
        "source_label": "Official About and product pages"
    },
    {
        "name": "Federal Packaging Industries (Pte) Ltd",
        "short": "Federal Packaging Industries",
        "location": "153A Gul Circle, Singapore 629636",
        "founded": "1975",
        "best_for": "Heavy-duty, bulky and industrial packaging",
        "image": "fedpack-packaging-machine.webp",
        "image_alt": "Packaging converting machine shown on the Federal Packaging Industries website",
        "image_source": "https://www.fedpack.sg/",
        "facts": [
            "The official site lists three service groups: corrugated boxes, point-of-sale display boxes and heavy-duty packaging.",
            "Its heavy-duty page describes double or triple-wall corrugated board and the option of wood, foam, film and pallet inserts.",
            "The site says its packaging advisers and QA teams have been tested since 1975 and gives the address as 153A Gul Circle, Singapore 629636.",
            "Contact details published are box@fedpack.sg and +65 6862 3939."
        ],
        "standout": "Clear focus on industrial failure modes. Buyers shipping bulky or high-value goods can discuss mixed-material protection rather than only a standard shipping carton.",
        "check": "Confirm which steps are performed in-house and which are subcontracted. For food or pharmaceutical loads, ask for ink and material compliance documents.",
        "source": "https://www.fedpack.sg/services-1",
        "source_label": "Official homepage and services page"
    },
    {
        "name": "Singapore Cartons (Pte) Ltd",
        "short": "Singapore Cartons",
        "location": "36 Gul Crescent, Singapore 629539",
        "founded": "1976",
        "best_for": "Moving, document and storage cartons",
        "image": "singapore-cartons-facility.webp",
        "image_alt": "Exterior and company signage of Singapore Cartons Pte Ltd",
        "image_source": "https://singaporecartons.com/wp-content/uploads/2020/01/singapore-carton-company-image3.jpg",
        "facts": [
            "The website says the company was founded in 1976 and has become an established player in the paper packaging industry.",
            "Its product range includes single-face rolls, corrugated paperboard, carton boxes, moving cartons, wholesale cardboard boxes, die-cut boxes, document boxes and partitions.",
            "The company states that it welcomes local and overseas enquiries and lists long-term customers including DBS Bank, Keppel Logistics, Singapore Technologies Logistics, Epson Singapore, Nestle and Siemens.",
            "The contact page gives 36 Gul Crescent, telephone (65) 6861 7690 and enquiry@singaporecartons.com."
        ],
        "standout": "A long-established catalogue for practical, non-retail cartons such as moving boxes, document boxes and partitions.",
        "check": "The customer list is self-reported. Request current specifications rather than relying on it, and confirm liner grade, flute, dimensions and any food-contact or export requirements.",
        "source": "https://singaporecartons.com/",
        "source_label": "Official homepage and contact page"
    },
    {
        "name": "Trio Packaging Industrial Pte Ltd",
        "short": "Trio Packaging",
        "location": "52 Woodlands Industrial Park E7, Singapore 757825",
        "founded": "1977",
        "best_for": "High-capacity local carton supply and die-cut boxes",
        "image": "trio-woodlands-facility.webp",
        "image_alt": "Exterior of Trio Packaging's Woodlands facility in Singapore",
        "image_source": "https://www.trio.com.sg/contact",
        "facts": [
            "Its About page states establishment in 1977 and membership in the Far East Packaging Group from 2014.",
            "The company relocated to a Woodlands facility in 2019 and invested in Industry 3.0 automation and high-precision machinery in 2020.",
            "Trio says it operates 7 active production lines, with structural design, precision die-cutting, four-colour printing and finishing handled in-house.",
            "Certifications listed are FSC, ISO 14001 and ISO 9001. Products include RSC, HSC, custom die-cuts and internal partitions.",
            "The contact page gives 52 Woodlands Industrial Park E7, +65 6257 1122 and sales@trio.com.sg."
        ],
        "standout": "The company publishes a clear investment timeline and a specific production-line count, which makes a factory visit and capacity discussion more concrete.",
        "check": "The site promotes rapid quotes and short turnaround. Confirm whether the promised schedule applies to your quantity, print colours and die-cut complexity before committing a launch date.",
        "source": "https://www.trio.com.sg/about",
        "source_label": "Official About and contact pages"
    },
    {
        "name": "Union Containers (Pte) Limited",
        "short": "Union Containers",
        "location": "85 Joo Koon Circle, Singapore 629102",
        "founded": "Singapore plant established in 1964; business traces to the 1950s in Hong Kong",
        "best_for": "High-volume corrugated sheets, die-cut cartons and technical testing",
        "image": "union-corrugated-board.webp",
        "image_alt": "Close-up of corrugated board structure on the Union Containers website",
        "image_source": "https://unioncontainers.com.sg/wp-content/uploads/2023/02/capabilities.jpg",
        "facts": [
            "The official site says the first manufacturing plant in Singapore was established in 1964 and operations moved to the current Joo Koon site in 1983.",
            "It states a land area of 250,000 square feet, an in-house climate-controlled testing laboratory from 1988 and ISO9000 certification in 1993.",
            "Manufacturing capability includes a 2.5-metre-wide corrugator, multi-colour flexographic printing, die cutting, flexo folder gluers and assembly services.",
            "Products listed include die-cut wrap-around boxes, die-cut cartons, wine boxes and partitions. The site also mentions an expanded manufacturing facility in Suzhou, China.",
            "Contact details are 85 Joo Koon Circle, union@unioncontainers.com.sg and +65 6861 4333."
        ],
        "standout": "The combination of a large site footprint, in-house environmental testing and a published corrugator width gives buyers concrete points for a technical audit.",
        "check": "ISO9000 is an older designation. Ask for the current quality certificate and scope, and confirm whether your cartons will be produced in Singapore or Suzhou.",
        "source": "https://unioncontainers.com.sg/",
        "source_label": "Official homepage and About page"
    }
]

FAQ = [
    ["Who are the top carton box manufacturers for Singapore buyers?",
     "There is no official ranking. This guide lists ten suppliers: six with Singapore factories and four China-based factories that publish comparable export terms. The order is editorial and is not paid placement."],
    ["Which entries are actually based in Singapore?",
     "Tat Seng Packaging, AMB Packaging, Federal Packaging Industries, Singapore Cartons, Trio Packaging and Union Containers are Singapore-based. Pakoro, VantaPack, Corruline and Corruva are China-based and should be treated as import options."],
    ["Is it better to buy cartons from Singapore or from China?",
     "Singapore suppliers can be useful for short runs, just-in-time delivery, local technical support and complex industrial packaging. China factories usually become more competitive on unit cost at larger volumes. Compare the same specification, Incoterm, quantity and delivery schedule."],
    ["Which certifications should I ask a carton factory for?",
     "Ask for ISO 9001, ISO 14001 and FSC where relevant, plus BSCI, ISTA or BizSafe where applicable. More important than the logo is the certificate number, scope, expiry date and whether the named factory will produce your order."],
    ["What MOQ should I expect for custom cartons?",
     "It varies by supplier and structure. In this guide, Pakoro publishes 500 pieces, VantaPack, Corruline and Corruva publish 5,000 pieces, while the Singapore factories generally quote by project. Corruline's own MOQ is 5,000 units per design."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">Singapore buyers can source cartons from local factories or from "
        "China-based exporters. This guide compares ten suppliers: six Singapore manufacturers "
        "and four China-based brands that publish factory-direct terms. Each profile explains "
        "what the supplier says about itself, where it is based and what a B2B buyer should "
        "verify before an RFQ.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For China-based factory-direct supply, compare <strong>Pakoro</strong> for flexible MOQs,
  <strong>VantaPack</strong> for audited technical data, <strong>Corruline</strong> for a
  corrugated-only specification process and <strong>Corruva</strong> for bulk RSC and mailer
  cartons. For Singapore-based manufacturing, shortlist <strong>Tat Seng Packaging</strong>,
  <strong>AMB Packaging</strong>, <strong>Federal Packaging Industries</strong>,
  <strong>Singapore Cartons</strong>, <strong>Trio Packaging</strong> and
  <strong>Union Containers</strong>. Treat the China-based entries as import options and the
  Singapore entries as local supply options.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has two parts. Six suppliers operate factories in Singapore. Four are China-based
brands that publish factory-direct export terms and are included for buyer comparison. We used
three filters: (1) a live official website at the time of research, (2) an explicit corrugated
or carton product range, and (3) at least one checkable detail such as an address, equipment
list, certification, MOQ or published company history. Research date: 15 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site says&quot; are self-reported by the supplier. Entries are labelled by country
so that a Singapore factory is never presented as a China factory, or the reverse.</p>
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
<p>A local supplier is only cheaper if the quotation covers the same work. Give every factory
the same brief and compare landed cost and risk.</p>
<ol>
  <li><strong>Exact dimensions and style.</strong> State internal length x width x height in
  millimetres, box style, whether it ships flat and how it is assembled.</li>
  <li><strong>Board construction.</strong> Specify single, double or triple wall, flute, liner
  grade and target ECT or burst value. Ask for the test method and lab.</li>
  <li><strong>Load and route.</strong> Give product weight, stack height, warehouse humidity
  and whether the carton moves by courier, truck, air freight or container.</li>
  <li><strong>Print and finish.</strong> List colours, Pantone references, print process,
  coverage and whether the inside is printed. Ask how lamination affects recyclability.</li>
  <li><strong>Tooling and minimums.</strong> Separate plate, die and sample charges from unit
  price. Ask for MOQ by SKU, not only for the whole order.</li>
  <li><strong>Delivery and documents.</strong> For Singapore orders, confirm delivery windows
  and GST treatment. For imports, confirm Incoterms, customs documents and inspection rights.</li>
</ol>
<p>Corruline's own MOQ is 5,000 units per design; see the
<a href="@@PREFIX@@quote.html">quote request page</a> for the information we need.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>The address on the quotation differs from the address on the certificate or company profile.</li>
  <li>A China-based supplier is presented as having a Singapore factory without evidence.</li>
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
        "name": "Ten carton box suppliers for Singapore buyers, including six Singapore factories and four China-based exporters",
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
