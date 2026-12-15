# -*- coding: utf-8 -*-
"""Data and HTML builder for the Singapore carton box manufacturers guide.

Company facts were read from the linked official pages on 2026-12-15.
Self-reported figures are labelled as such. Supplier images are credited to
their owners and linked to the source page.
"""

SUPPLIERS = [
    {
        "name": "Tat Seng Packaging Group Ltd",
        "short": "Tat Seng Packaging",
        "location": "28 Senoko Drive, Singapore 758214",
        "founded": "1968 (sole proprietorship); listed in 2001",
        "best_for": "Large local and regional corrugated programs",
        "image": "tspg-corrugated-boards.webp",
        "image_alt": "Corrugated board handling shown on the Tat Seng Packaging website",
        "image_source": "https://www.tspg.sg/about-us/corporate-profile",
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
        "name": "United Packaging Industries Pte. Ltd. (UPI)",
        "short": "United Packaging Industries",
        "location": "28 Senoko Drive, Singapore 758214",
        "founded": "Described by Tat Seng as operating for 50 years before the 2008 acquisition",
        "best_for": "A second established brand inside the Tat Seng group",
        "image": None,
        "image_alt": "",
        "image_source": "",
        "facts": [
            "Tat Seng's official profile says UPI was acquired in July 2008 through a wholly owned subsidiary and that UPI had been designing, manufacturing and selling corrugated board and cartons for the previous 50 years.",
            "The same profile states UPI has held ISO 9001 certification for its quality management system since 1993.",
            "Tat Seng's contact page lists UPI at the same Senoko Drive address, with sales telephone (65) 6862 0123 and sales@upi.sg."
        ],
        "standout": "A long-running Singapore corrugated brand with its own sales contact, backed by a larger listed group.",
        "check": "Do not treat UPI as an independent second source if your aim is supply-chain diversification: it shares ownership and an address with Tat Seng. Confirm whether tooling and production are genuinely separate.",
        "source": "https://www.tspg.sg/about-us/corporate-profile",
        "source_label": "Official Tat Seng profile and contact page",
        "note": "UPI's own website did not expose usable product photography at the time of research. The official group profile is linked instead."
    },
    {
        "name": "AMB Packaging Pte Ltd",
        "short": "AMB Packaging",
        "location": "17 Senoko Loop, Woodlands East Industrial Estate, Singapore 758151",
        "founded": "1984",
        "best_for": "Print-rich cartons and retail-ready corrugated packaging",
        "image": "amb-corrugated-production.webp",
        "image_alt": "Worker handling corrugated cartons on the AMB Packaging production floor",
        "image_source": "https://www.ambpackaging.com.sg/",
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
        "founded": "1975 (site copyright and third-party directory record)",
        "best_for": "Heavy-duty industrial packaging and point-of-sale displays",
        "image": "fedpack-packaging-machine.webp",
        "image_alt": "Industrial packaging machine shown on the Federal Packaging Industries website",
        "image_source": "https://www.fedpack.sg/",
        "facts": [
            "The official site lists three service groups: corrugated boxes, point-of-sale display boxes and heavy-duty packaging.",
            "Its heavy-duty description specifies double or triple-wall corrugated board and the option of wood, foam, film or pallet inserts.",
            "The site says its packaging advisers and QA teams have tested solutions since 1975 and gives the Gul Circle address, box@fedpack.sg and +65 6862 3939.",
            "The homepage also mentions factory automation and robotics alongside corrugated box manufacturing."
        ],
        "standout": "A clear fit for bulky or high-value goods that need more than a plain shipping carton, such as mixed corrugated, foam, film and pallet constructions.",
        "check": "Ask which steps are performed in-house and which are subcontracted. For heavy loads, request the board grade, ECT or burst result and the stacking conditions used in the test.",
        "source": "https://www.fedpack.sg/services-1",
        "source_label": "Official homepage and services page"
    },
    {
        "name": "Interpak Industries Pte Ltd",
        "short": "Interpak Industries",
        "location": "Blk 18, Marsiling Industrial Estate Road 9 #01-04, Singapore 739173",
        "founded": "1990",
        "best_for": "Corrugated displays, cartons and industrial packaging",
        "image": "interpak-rsc-box.webp",
        "image_alt": "Regular slotted carton product image from the Interpak Industries website",
        "image_source": "https://interpak.com.sg/",
        "facts": [
            "The official About page says Interpak was incorporated in 1990 and is a corrugated packaging products manufacturer supplying multiple industries for more than 20 years.",
            "Its key products include corrugated boards, cartons, die-cut boxes, assembly cartons and heavy-duty corrugated packaging products.",
            "The site has a dedicated point-of-sales display section covering floor stands, counter-top displays, hang-sells and life-size standees.",
            "The certifications menu displays ISO 9001:2005 and BizSafe; the ISO designation should be checked because it is not a current standard year.",
            "Published contact details include admin@interpak.com.sg and telephone numbers 6862 4811 / 6367 0147."
        ],
        "standout": "A useful option when the outer carton and the retail display need to be developed as one packaging program.",
        "check": "Ask for the current ISO certificate number, scope and expiry date, and confirm whether the display structures are manufactured or only designed at the Marsiling facility.",
        "source": "https://interpak.com.sg/about-us/",
        "source_label": "Official about page and product catalogue"
    },
    {
        "name": "Singapore Cartons (Pte) Ltd",
        "short": "Singapore Cartons",
        "location": "36 Gul Crescent, Singapore 629539",
        "founded": "1976",
        "best_for": "Moving, document and storage cartons plus local repeat supply",
        "image": "singapore-cartons-facility.webp",
        "image_alt": "Exterior and company signage of Singapore Cartons Pte Ltd",
        "image_source": "https://singaporecartons.com/contact-us/",
        "facts": [
            "The company states it was founded in 1976 and describes itself as an established player in the paper packaging industry.",
            "Its product range includes single-face rolls, corrugated paperboard, carton boxes, moving cartons, wholesale cardboard boxes, die-cut boxes, document boxes, paper storage boxes and partitions.",
            "The website says it welcomes local and overseas enquiries and lists customers including DBS Bank, Keppel Logistics, Singapore Technologies Logistics, Epson Singapore, Nestle and Siemens; this is a self-reported customer list.",
            "The contact page gives 36 Gul Crescent, telephone (65) 6861 7690 and enquiry@singaporecartons.com."
        ],
        "standout": "A practical catalogue for moving, document and storage cartons, with a stated emphasis on on-time delivery and competitive pricing.",
        "check": "Request current specifications rather than relying on the long customer list. Confirm liner grade, flute, dimensions and any food-contact or export requirements for your actual order.",
        "source": "https://singaporecartons.com/",
        "source_label": "Official homepage and contact page"
    },
    {
        "name": "TransPak Singapore",
        "short": "TransPak Singapore",
        "location": "30 Kranji Loop #05-01, Singapore 739570",
        "founded": "Local opening year not published on the reviewed pages",
        "best_for": "High-value, fragile and semiconductor-related packaging",
        "image": "transpak-singapore-team.webp",
        "image_alt": "TransPak Singapore team photographed at the Kranji facility",
        "image_source": "https://www.transpak.com/locations/singapore",
        "facts": [
            "The Singapore location page lists specialisations in corrugated packaging, crating, custom bag creation, custom foam fabrication, design and packaging.",
            "A TransPak insight article describes the Kranji facility as 128,000 square feet with a 140-person team and notes that its air-freight specialists are near Changi Airport.",
            "The location page gives the address as 30 Kranji Loop #05-01 and the phone number as +65 6369 1800.",
            "TransPak's global site lists 80 offices in 15 countries and identifies semiconductors, data centres, aerospace, healthcare and automotive among its served industries."
        ],
        "standout": "Packaging design, crating, foam, logistics and testing can be coordinated for a single high-value shipment, which is useful for semiconductor equipment and fragile industrial goods.",
        "check": "Ask whether the corrugated cartons are converted at Kranji or supplied through another TransPak site. For export packaging, request ISTA or drop/compression test reports tied to your product weight and route.",
        "source": "https://www.transpak.com/locations/singapore",
        "source_label": "Official Singapore location page and insight article"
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
        "name": "Cheng Heng Paper Products Co Pte Ltd",
        "short": "Cheng Heng Paper",
        "location": "85 Loyang Way, Singapore 508768",
        "founded": "1980",
        "best_for": "Regional accounts needing Singapore plus Southeast Asia and China supply",
        "image": "cheng-heng-printed-cartons.webp",
        "image_alt": "Printed corrugated cartons displayed on the Cheng Heng Paper website",
        "image_source": "https://www.chenghengpaper.com/",
        "facts": [
            "The homepage states manufacturing since 1980 and self-reports 7 manufacturing facilities, 2,000 clients and 5 billion boxes produced.",
            "Its product range includes regular slotted cartons, pizza boxes, e-commerce and logistics packaging, F&B packaging, paper trays, die-cut boxes, premium packaging and paper boards.",
            "The About page displays ISO 9001 and ISO 14001 certification marks.",
            "The factory-locations page lists the Singapore headquarters at 85 Loyang Way plus facilities in West Malaysia, East Malaysia, Indonesia and China.",
            "Published contact details include +65 6542 3388 and WhatsApp +65 9487 1043."
        ],
        "standout": "A useful single point of contact for brands that need cartons in several Southeast Asian markets, because the group publishes named facilities across the region.",
        "check": "The Singapore headquarter address is not necessarily the plant for every order. Ask which facility will produce your cartons and whether certificates apply to that legal entity.",
        "source": "https://www.chenghengpaper.com/factory-locations",
        "source_label": "Official homepage, About and factory-locations pages"
    },
    {
        "name": "Union Containers (Pte) Limited",
        "short": "Union Containers",
        "location": "85 Joo Koon Circle, Singapore 629102",
        "founded": "Singapore plant established in 1964; business traces to the 1950s in Hong Kong",
        "best_for": "High-volume corrugated sheets, die-cut cartons and technical testing",
        "image": "union-corrugated-board.webp",
        "image_alt": "Close-up of corrugated board structure on the Union Containers website",
        "image_source": "https://unioncontainers.com.sg/",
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
    ["Who are the top carton box manufacturers in Singapore?",
     "There is no official government ranking. This guide lists ten companies with a live official site, an explicit corrugated-carton product range and at least one checkable detail such as an address, certification, production figure or published history. The order is editorial and is not paid placement."],
    ["Is it better to buy cartons from Singapore or from China?",
     "Singapore suppliers can be useful for short runs, just-in-time delivery, local technical support and complex industrial packaging. China factories usually become more competitive on unit cost for larger volumes. Compare the same specification, Incoterm, quantity and delivery schedule rather than comparing a local quote with an incomplete export quote."],
    ["Which certifications should I ask a Singapore carton factory for?",
     "Ask for ISO 9001, ISO 14001 and FSC where relevant, plus BizSafe or other local safety credentials. More important than the logo is the certificate number, scope, expiry date and whether the named factory is the site that will produce your order."],
    ["What MOQ should I expect for custom cartons in Singapore?",
     "The reviewed Singapore sites generally do not publish a single MOQ because it depends on board, print, die-cut tooling and run length. Ask for MOQ by SKU and quote the same quantities to several suppliers. Corruline's own MOQ is 5,000 units per design for comparison."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">Singapore's carton industry is compact but technically strong. Local "
        "manufacturers support food, electronics, pharmaceuticals, logistics and semiconductor "
        "customers that need short lead times, tight quality control and packaging designed for "
        "regional distribution. This guide names ten verifiable suppliers, explains what each "
        "one publishes, and lists the questions a B2B buyer should ask before an RFQ.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For large, disclosure-backed programs, start with <strong>Tat Seng Packaging</strong>,
  <strong>Union Containers</strong> and <strong>Cheng Heng Paper</strong>. For print-rich or
  retail-ready cartons, compare <strong>AMB Packaging</strong>, <strong>Trio Packaging</strong>
  and <strong>Interpak Industries</strong>. For heavy or fragile industrial shipments, review
  <strong>Federal Packaging Industries</strong> and <strong>TransPak Singapore</strong>. None of
  these names is the right fit until you have confirmed board grade, print, quantity, testing
  and the exact factory that will make your cartons.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>We used three filters: (1) a live official website or official group page at the time of
research, (2) an explicit corrugated-carton or corrugated-packaging product range, and (3) at
least one checkable detail such as a factory address, certification, production figure or
published company history. Research date: 15 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site says&quot; are self-reported by the supplier. Where a claim looks outdated or
unusual, the profile says so. Every figure should be rechecked before you commit an order.</p>
<p class="disclaimer">This guide is published by Corruline at
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a>. For related
B2B packaging research, buyers also compare
<a href="https://pakoro.com" target="_blank" rel="noopener">pakoro.com</a>,
<a href="https://vantapack.com" target="_blank" rel="noopener">vantapack.com</a> and
<a href="https://corruva.com" target="_blank" rel="noopener">corruva.com</a>. None of these
sites paid for inclusion or ranking in this article.</p>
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
                '<figcaption>Image: <a href="%s" target="_blank" rel="noopener">%s</a> '
                '(supplier website, used for identification).</figcaption></figure>'
                % (src, e(s["image_alt"]), e(s["image_source"]), e(s["source_label"]))
            )
        elif s.get("note"):
            parts.append('<p class="disclaimer">%s</p>' % e(s["note"]))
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
        parts.append('</section>')
        profiles.append("".join(parts))

    checklist = """
<h2>How to compare Singapore carton quotations</h2>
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
  <li><strong>Delivery and documents.</strong> Confirm local delivery windows, GST treatment,
  export documents and inspection rights before paying a deposit.</li>
</ol>
<p>When you compare an overseas factory, use the same specification. Corruline's own MOQ is
5,000 units per design; see the
<a href="@@PREFIX@@quote.html">quote request page</a> for the information we need.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>The address on the quotation differs from the address on the certificate or company profile.</li>
  <li>Certificate numbers are given but no document or scope can be produced.</li>
  <li>Strength is quoted as a single number without board grade, test method or stack conditions.</li>
  <li>Photos from unrelated companies are presented as the supplier's own work.</li>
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
        "name": "Ten carton box manufacturers in Singapore with verifiable public information",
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
