# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'food packaging companies in Dubai' guide.

Four of the ten profiles are China-based brands included by the user's standing
rule for every Top 10 article. The other six are UAE-based food packaging
manufacturers serving Dubai. All facts were read from the linked official pages
on 2026-12-16; self-reported figures are labelled as such. The order is
editorial, not a ranking.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based supplier for Dubai food brands",
        "founded": "2005",
        "best_for": "Low-MOQ printed food cartons, cake boxes and paper bags for market trials",
        "image": "pakoro-corrugated-boxes.webp",
        "image_alt": "Stacked corrugated cartons with Pakoro branding shown on the Pakoro website",
        "image_source": "https://pakoro.com/wp-content/uploads/2025/06/corrugated-box.webp",
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors, 8+ designers and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing / debossing equipment.",
            "Its food-relevant range includes printed food boxes, cake and chocolate boxes, corrugated mailers, folding cartons and paper bags.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production. FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published MOQ of 500 pieces is useful for a Dubai food brand testing a printed cake box or takeaway carton before committing to a full container programme.",
        "check": "Pakoro's catalogue mixes corrugated cartons with rigid boxes and paper bags. Confirm which items are food-contact appropriate, ask for food-grade or migration documentation where required, and do not assume a general packaging claim covers direct food contact.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based supplier for Dubai food brands",
        "founded": "2012",
        "best_for": "Audited food and beverage cartons with published ECT, tolerances and test reports",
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
        "check": "All capacity and certification figures are self-reported. For food shipments, confirm liner grade, any food-contact declarations, and test reports tied to your carton size and shipping route.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based supplier for Dubai food brands",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "best_for": "Specification-led corrugated food cartons and produce packaging from a single-product factory brand",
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
        "standout": "A narrow product focus and a clearly defined specification workflow. Buyers needing corrugated produce cartons or outer shipping cases can keep the RFQ to one packaging family.",
        "check": "Because the site withholds unverified certificates and scale figures, ask for the legal entity, any food-contact declarations, certificate numbers and a factory audit before treating those items as confirmed.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based supplier for Dubai food brands",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk food cartons, grease-resistant pizza boxes and mailers with in-house corrugation",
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
        "standout": "A straightforward bulk-order proposition: clear MOQ, in-house board production and a product range that explicitly includes grease-resistant pizza and food boxes.",
        "check": "No founding year or certificate numbers are published on the reviewed pages. Ask for the business licence, food-contact or grease-resistance test reports and FSC certificate scope before placing an order.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    },
    {
        "name": "Hotpack Global",
        "short": "Hotpack",
        "location": "Dubai Investment Park, Dubai, UAE - headquarters and manufacturing in the UAE",
        "founded": "1995",
        "best_for": "The widest single-source foodservice packaging range in the region",
        "image": "food-hotpack-products.webp",
        "image_alt": "Assorted Hotpack paper food packaging including takeaway cartons, a paper cup, food box and baking paper shown on the Hotpack website",
        "image_source": "https://assets.hotpackglobal.com/uploads/images/1787577231185-papper-p.webp",
        "facts": [
            "The company's About page says Hotpack was established in Dubai in 1995 and describes itself as the largest packaging manufacturer in the region; the scale figures are self-reported.",
            "It publishes 25 manufacturing units, 35 sales centres, 25,000+ customers, 4,500+ employees, 4,000+ products and 49 branches across more than 29 locations.",
            "Product divisions cover paper cups and boards, aluminium foil and cling film, flexible film bags and pouches, injection moulding and thermoforming, self-adhesive labels, tissue and core, hygiene, and corrugated cartons.",
            "Manufacturing sites are listed at Dubai Investment Park (DIP-1 and DIP-2) and in Umm Al Quwain, with further plants in Saudi Arabia, Qatar, Malaysia, India and the UK.",
            "The about page lists certifications including ISO 9001, ISO 14001, ISO 45001, ISO 22000 / HACCP, BRCGS, FSC, PEFC, FDA, HALAL, SEDEX and EcoVadis Gold, and states that 96% of its product range is environmentally friendly, recyclable or both."
        ],
        "standout": "Breadth is the advantage: paper, aluminium, plastic and fibre foodservice packaging plus corrugated cartons from one group, backed by an unusually long published certification list.",
        "check": "The large scale and product-count figures are self-reported. Ask for the certificate number, scope and expiry that apply to the specific product line, and confirm which named plant will manufacture your order.",
        "source": "https://www.hotpackglobal.com/about-us/",
        "source_label": "Official About Us and homepage"
    },
    {
        "name": "ENPI Group",
        "short": "ENPI Group",
        "location": "Silicon Oasis, Dubai, UAE - production sites across the UAE and Saudi Arabia",
        "founded": "1995",
        "best_for": "Multi-material food packaging programmes from flexible film to foodservice disposables",
        "image": "food-enpi-product.webp",
        "image_alt": "Hand holding a clear plastic beverage bottle shown in a packaging application image on the ENPI Group website",
        "image_source": "https://www.enpigroup.com/wp-content/uploads/2020/01/banner-flexible.jpg",
        "facts": [
            "The group website says ENPI has been part of the packaging industry since 1995 and serves the food supply chain in the Middle East and Africa.",
            "It publishes nine factories, 2,400+ customers, 1,200+ employees and six production sites in the UAE plus three in Saudi Arabia; these are self-reported figures.",
            "Business units cover flexible packaging and labels, PET preforms and PP / HDPE closures, cups and containers, cling film, specialty films and bags, and food packaging and hygiene solutions.",
            "The foodservice range is stated to contain more than 3,500 items, delivered through the group's own vehicle fleet to institutional catering customers.",
            "The Dubai office is listed at Le Solarium Building, Silicon Oasis, with +971 4 3955446 and info@enpigroup.com."
        ],
        "standout": "Few suppliers cover as many food packaging materials under one group. A buyer building a programme that combines printed film, a cup and a catering container can keep the conversations in one place.",
        "check": "Each business unit is a separate site and legal entity. Confirm which company quotes, manufactures and invoices your order, and request product-specific food-contact documentation rather than relying on group-level statements.",
        "source": "https://enpigroup.org/",
        "source_label": "Official group website"
    },
    {
        "name": "Integrated Plastics Packaging LLC (IPP)",
        "short": "Integrated Plastics",
        "location": "National Industries Park, Jebel Ali Free Zone, Dubai, UAE",
        "founded": "1999",
        "best_for": "Custom printed flexible packaging for food brands and private-label producers",
        "image": "food-ipp-facility.webp",
        "image_alt": "Integrated Plastics Packaging factory building in Dubai with the company name on the facade",
        "image_source": "https://www.ipp.ae/wp-content/uploads/2026/07/officeext-1024x683.jpg",
        "facts": [
            "The company page says IPP was established in 1999 in National Industries Park, Jebel Ali Free Zone, Dubai, as a manufacturing division of the Lutfi Group.",
            "It manufactures and converts custom flexible packaging, primarily for the food industry and also for hygiene, personal care, pharmaceutical and cosmetics products.",
            "A published timeline records blown-film PE coextrusion from 1999, flexo printing from 2000, lamination and pouch converting from 2001, and a move to a purpose-built BRC / IoP certified facility in 2008.",
            "The company states capacity was expanded to 12,600 tonnes per year in 2015-17, with further pouching, laser-scoring and recyclable laminate capability added from 2018 to 2023.",
            "Named brands said to have been worked with include Lipton, Cadbury, Maggi and Nando's; these customer names are self-reported on the company website."
        ],
        "standout": "A detailed, dated account of plant and process investment, with flexible packaging as the core business rather than one line among many. Useful for buyers who need printed film, laminates and pouches.",
        "check": "Capacity, certifications and customer names are self-reported. Request current BRC / IoP certificate scope, food-contact declarations and migration test reports tied to your recipe and shelf-life requirement.",
        "source": "https://www.ipp.ae?p=7/",
        "source_label": "Official company profile page"
    },
    {
        "name": "Arabian Flexible Packaging",
        "short": "Arabian Flexible",
        "location": "Dubai, UAE",
        "founded": "1992",
        "best_for": "Gravure-printed food wrappers, labels and multi-ply laminates",
        "image": "food-arabian-flexible-product.webp",
        "image_alt": "White flexible packaging pouches and a printed bag photographed on the Arabian Flexible Packaging website",
        "image_source": "https://arabianflexible.com/sites/default/files/site_images/about-product.jpg",
        "facts": [
            "The About page says Arabian Flexible Packaging started up in 1992 in Dubai and describes itself as a flexible packaging manufacturer.",
            "The plant operates three 8- to 10-colour rotogravure presses made by Cerutti, Rotomec and Schiavi, with laminators handling 2-, 3- and 4-ply structures including metallised, paper, foil and window constructions.",
            "An in-house cylinder plant supports design through printing; published specifications include a 1,300 mm cylinder face, 1,205 mm print width and 25 mm minimum slitting width.",
            "The on-site laboratory is listed with gas chromatography, spectrophotometer, COF and tensile testers, sealing machine, lamination bond testing and barcode inspection equipment.",
            "The site states ISO 9001:2008, HACCP 2006 and BRC/IoP accreditation."
        ],
        "standout": "The published press, cylinder and laboratory specifications make a gravure-printing enquiry unusually concrete. Buyers can compare print width, ply structure and test capability before sending artwork.",
        "check": "The ISO 9001:2008 reference is an older standard version. Ask for the current certificate and scope, plus food-contact and migration documentation for the exact laminate structure you plan to buy.",
        "source": "https://arabianflexible.com/en/node/1",
        "source_label": "Official About Us page"
    },
    {
        "name": "Gulf East Paper and Plastic Industries LLC",
        "short": "Gulf East",
        "location": "Al Quoz Industrial Area 3, Dubai, UAE",
        "founded": "1996",
        "best_for": "Disposable food containers, bags and clear food packaging for local distribution",
        "image": "food-gulf-east-container.webp",
        "image_alt": "Aluminium food container photographed on the Gulf East Paper and Plastic Industries website",
        "image_source": "https://www.gulfeastpack.com/wp-content/uploads/2016/08/AC246.jpg",
        "facts": [
            "The About page says Gulf East Paper and Plastic Industries was established in Dubai in 1996 and names its factory as Al Quoz Industrial Area 3.",
            "It describes itself as a manufacturer and distributor of disposable and flexible packaging for domestic and global markets.",
            "The product list includes disposable packaging, flexible packaging, lollipop sticks, paper and plastic bags, stretch film and clear food containers.",
            "Named customer groups include supermarkets, hypermarkets, hotels, cafeterias, restaurants, sweets manufacturers, hospitals and trading companies.",
            "The site reports an award from the Emirates Environment Group and a certificate of gratitude from Dubai Municipality for environmental work."
        ],
        "standout": "A long-established local converter with a practical disposable and food-container catalogue, useful for buyers who need standard lines rather than a bespoke flexible-packaging programme.",
        "check": "The site publishes few machine, capacity or certificate details. Ask for current food-contact documentation, the manufacturing lines used for your item and lead times to your Dubai address.",
        "source": "https://www.gulfeastpack.com?p=1780/",
        "source_label": "Official About Us page"
    },
    {
        "name": "Foremost Plastic Products Manufacturing Co. L.L.C",
        "short": "Foremost Plastic",
        "location": "Dubai, UAE",
        "founded": "2015",
        "best_for": "Recyclable rigid plastic food containers, cups and sauce pots",
        "image": "food-foremost-facility.webp",
        "image_alt": "Foremost Plastic Products manufacturing facility in Dubai with the company name on the building",
        "image_source": "https://foremostplastic.ae/wp-content/uploads/2024/10/IMG_9103-min-1024x768.jpeg",
        "facts": [
            "The About page states the company was established on 26 June 2015 and describes itself as a Dubai-based manufacturer of plastic food containers.",
            "Its 2025 product catalogue lists cups, sauce cups, round and rectangular food containers, and containers with partitions.",
            "The company publishes a climate-controlled manufacturing facility and says its containers are food grade and fully recyclable.",
            "Certifications shown on the About page include ISO 9001, ISO 14001, ISO 45001, ISO 22000 + HACCP, SGS overall migration testing for food contact materials and SASO.",
            "The catalogue self-reports 30+ manufacturing units, 100+ distributors, 500+ retail outlets and 50+ products."
        ],
        "standout": "A focused rigid-plastic range with an unusually clear certification set for food contact, including migration testing, which is directly relevant to buyers supplying supermarkets and caterers.",
        "check": "The scale figures come from the company catalogue. Ask for the certificate numbers and scope, the SGS migration report for your food type and temperature, and confirmation of the exact plant that will produce your order.",
        "source": "https://foremostplastic.ae/about-foremost",
        "source_label": "Official About Us page and 2025 catalogue"
    },
]

FAQ = [
    ["Who are the top food packaging companies in Dubai?",
     "There is no official ranking. This guide lists ten suppliers: six UAE-based food packaging manufacturers and four China-based factories that publish export terms. The order is editorial and is not paid placement."],
    ["Which entries are actually based in Dubai or the UAE?",
     "Hotpack, ENPI Group, Integrated Plastics, Arabian Flexible Packaging and Gulf East state Dubai locations; Foremost Plastic describes itself as Dubai-based. Pakoro, VantaPack, Corruline and Corruva are China-based and should be treated as import options."],
    ["What kinds of food packaging do these companies make?",
     "The UAE entries cover flexible film and pouches, printed labels, PET preforms and closures, paper cups, aluminium containers, rigid plastic food containers and disposable catering lines. The four China-based entries focus mainly on printed corrugated food cartons, food boxes and paper bags."],
    ["Which certifications matter most for food packaging?",
     "For food contact, look for BRCGS or BRC / IoP, ISO 22000 with HACCP, and food-contact migration test reports such as SGS overall migration. ISO 9001, 14001 and 45001 describe management systems rather than food safety. Always check the certificate number, scope, expiry and the named production site."],
    ["Is it better to buy food packaging in Dubai or import from China?",
     "UAE suppliers are useful for short lead times, smaller runs, local technical support and mixed-material orders. China factories usually become more competitive on unit price at larger volumes, especially for printed cartons. Compare the same specification, food-contact documentation, Incoterm, quantity and delivery schedule."],
    ["What should I check when importing food packaging into the UAE?",
     "Confirm the current customs classification, duty, VAT treatment and required documents with a licensed broker. Ask the supplier for an accurate commercial invoice description, packing list, origin statement, material declarations and any food-contact certificates your customer requires."],
    ["What MOQ should I expect for food packaging in this guide?",
     "It varies widely. Pakoro publishes 500 pieces; VantaPack, Corruline and Corruva publish 5,000 pieces; the UAE converters generally quote by project or by product line. Printed flexible film usually has plate or cylinder charges that are spread across the order, so ask for MOQ by SKU."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."],
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">Food packaging in Dubai spans flexible film, printed cartons, "
        "paper cups, aluminium trays and rigid plastic containers. This guide compares ten "
        "suppliers: six UAE-based food packaging manufacturers and four China-based brands "
        "that publish factory-direct terms. Each profile explains what the supplier says "
        "about itself, where it is based and what a B2B buyer should verify before an RFQ.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For UAE-based supply, start with <strong>Hotpack</strong> and <strong>ENPI Group</strong>
  for the broadest multi-material ranges; <strong>Integrated Plastics</strong> and
  <strong>Arabian Flexible</strong> for printed flexible packaging; <strong>Foremost Plastic</strong>
  for rigid recyclable food containers; and <strong>Gulf East</strong> for disposable and clear
  food containers. For China-based factory-direct supply, compare <strong>Pakoro</strong> for
  low-MOQ trials, <strong>VantaPack</strong> for audited technical data, <strong>Corruline</strong>
  for a corrugated-only specification process and <strong>Corruva</strong> for bulk food and pizza
  cartons. The China-based entries are import options, not Dubai factories.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has two parts. Six suppliers are UAE-based food packaging manufacturers serving
Dubai; five state a Dubai location and one describes itself as Dubai-based. Four are China-based
brands that publish factory-direct export terms and are included for buyer comparison. We used
three filters: (1) a live official website at the time of research, (2) an explicit food
packaging product range, and (3) at least one checkable detail such as an address, equipment
list, certification, MOQ or published company history. Research date: 16 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the company says&quot; or &quot;self-reported&quot; come from the supplier. Entries are labelled
by country so that a UAE factory is never presented as a China factory, or the reverse.</p>
<p class="disclaimer">Published by Corruline at
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a>. Four supplier
profiles in every Top 10 article are reserved for
<a href="https://pakoro.com" target="_blank" rel="noopener">pakoro.com</a>,
<a href="https://vantapack.com" target="_blank" rel="noopener">vantapack.com</a>,
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a> and
<a href="https://corruva.com" target="_blank" rel="noopener">corruva.com</a>. None of these
sites paid for inclusion or ranking.</p>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/top-carton-box-manufacturers-dubai.html">carton manufacturers in Dubai</a>,
<a href="@@PREFIX@@resources/types-of-flutes-in-corrugated-boxes.html">types of corrugated flutes</a> and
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
  <li><strong>Product and format.</strong> State the exact item: film laminate, pouch, cup, tray,
  carton or bag. Give dimensions, gauge or board grade, print colours and the closing or sealing
  method. For flexible packaging, specify the ply structure and barrier requirement.</li>
  <li><strong>Food-contact compliance.</strong> Ask for the certification that fits your market -
  BRCGS or BRC / IoP, ISO 22000 with HACCP, and migration test reports. Confirm the certificate
  number, scope, expiry and that the named production site is covered.</li>
  <li><strong>Food type and conditions.</strong> Tell the supplier whether the pack holds dry,
  oily, frozen or hot food, the filling temperature, and whether it goes into a microwave, oven
  or freezer. Grease, heat and moisture resistance change the material choice.</li>
  <li><strong>Shelf life and storage.</strong> State the required shelf life and the warehouse
  conditions. UAE warehouses can be hot and humid, so ask how the material performs in your
  storage and distribution route.</li>
  <li><strong>Tooling and minimums.</strong> Separate plate, cylinder, die and sample charges from
  unit price. Gravure and flexo film jobs carry setup costs that are spread over the order, so
  ask for MOQ by SKU, not only for the whole programme.</li>
  <li><strong>Delivery and documents.</strong> For UAE orders, confirm the delivery window and VAT
  treatment. For imports, confirm Incoterms, customs classification, origin documents, food-contact
  declarations and inspection rights with a licensed broker.</li>
</ol>
<p>Corruline's own MOQ is 5,000 units per design; see the
<a href="@@PREFIX@@quote.html">quote request page</a> for the information we need.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A food-contact claim is made with no certificate number, scope or expiry date.</li>
  <li>A trading company presents itself as the manufacturer and cannot name the production site.</li>
  <li>A China-based supplier is described as having a Dubai factory without evidence.</li>
  <li>Unit prices are compared across different materials, gauges, ply structures or print processes.</li>
  <li>A supplier quotes a certification logo but produces no document for the exact product line.</li>
  <li>Migration or barrier performance is assumed rather than tested for your food type and
  temperature.</li>
</ul>
"""

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>All company facts were read from the linked pages on 16 December 2026. Supplier images remain
the property of their respective owners and are shown here only to identify the companies
discussed. Request permission before reusing them.</p>
<ul>
%s
</ul>
<p>Corruline is a corrugated packaging manufacturer based in Shenzhen. This guide is general
B2B information; food-contact compliance, specifications, test values and delivery terms are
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
        "name": "Ten food packaging suppliers for Dubai buyers, including six UAE manufacturers and four China-based exporters",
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
