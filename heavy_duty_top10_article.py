# -*- coding: utf-8 -*-
"""Data and HTML builder for the heavy duty corrugated box manufacturer guide.

Six profiles are US and UK heavy-duty corrugated specialists with checkable
official pages. Four profiles are the China-based brands reserved by the
user's standing rule for every Top 10 article. All facts were read from the
linked official pages on 2026-12-16. Statements described as "the site says"
or "self-reported" come from the supplier, not from independent audit.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "Ox Box (Ockerlund Industries)",
        "short": "Ox Box",
        "location": "Addison, Illinois; Denver, Colorado; Dallas, Texas, USA",
        "founded": "1945",
        "strength": "Single, double and triple wall; published ECT 67 to ECT 155 incl. weather-resistant 155 WR",
        "best_for": "Heavy and bulky industrial loads, export kits and Gaylord-style bulk bins",
        "image": "hd-oxbox-heavy-duty-boxes.webp",
        "image_alt": "Stacked heavy-duty corrugated pallet boxes shown on the Ox Box website",
        "image_source": "https://www.oxbox.com/wp-content/uploads/2023/06/OXBOX_Hero_1.webp",
        "facts": [
            "The About page says Ox Box was founded in 1945 as Ockerlund Industries in Addison, Illinois, and has grown into a national industrial corrugated supplier.",
            "It manufactures at three plants - Addison near Chicago, Denver and Dallas - and states that it ships to all 50 US states.",
            "Its heavy-duty page lists single, double and triple wall construction, with triple-wall grades from ECT 67 up to ECT 155, including super-duty puncture-resistant and weather-resistant ECT 155 WR options that it says meet ASTM-D-5168.",
            "Product lines include the E-Z Shipping Kit for sea containers and rack storage, eco-board weatherproof crates made with plastic from recycled water bottles, E-Z Crates, pallet boxes and Gaylord-style bulk bins.",
            "Orders start at 100 units and standard orders are stated to ship 5-10 business days after confirmation. Named industries include agriculture, air cargo, manufacturing, metal fabrication, moving and storage, and transportation."
        ],
        "standout": "The longest operating history in this guide, combined with an unusually specific published ECT grade range and three regional plants that shorten freight lanes for US buyers.",
        "check": "ECT grades and the ASTM reference are self-published. Request current test reports, confirm which plant will make your order, and note that 'since 1945' refers to the original Ockerlund Industries business.",
        "source": "https://www.oxbox.com/about-us/",
        "source_label": "Official About and heavy-duty corrugated pages"
    },
    {
        "name": "Tri-Wall UK Limited",
        "short": "Tri-Wall",
        "location": "Monmouth, Wales, United Kingdom - seven UK sites",
        "founded": "1950s",
        "strength": "Triple-wall corrugated pioneer; multi-material; UKAS-accredited in-house testing",
        "best_for": "Heavy, high-value and dangerous-goods loads that need accredited transit testing",
        "image": "hd-triwall-pallet-box.webp",
        "image_alt": "Heavy-duty corrugated pallet box with lid shown on the Tri-Wall website",
        "image_source": "https://cdn.prod.website-files.com/63f7399b01cd2e74d827ec4b/64649e0f67edd9d216419e29_Pallet-pack.avif",
        "facts": [
            "The company states it was the first manufacturer to bring triple-wall corrugated board to the UK and Europe, and gives a founding decade of the 1950s.",
            "Its homepage reports 170+ sites worldwide, 16,000 employees globally and 7 UK locations. The UK head office is at Wonastow Road, Monmouth, NP25 5TW.",
            "Its testing page says in-house facilities are UKAS accredited for fibreboard, timber and plastic combination boxes, and that it is one of only two packaging companies able to offer UKAS-accredited dangerous goods testing for corrugated boxes on site.",
            "The material range covers conventional and heavy-duty corrugated, timber, plywood, returnable plastic, steel, fabric and foam, including lithium-ion battery and dangerous-goods packs.",
            "The company states a commitment to reach net zero carbon by 2050 and says its facilities can test packaging for other companies, including competitors, under confidentiality."
        ],
        "standout": "UKAS-accredited testing under one roof is a rare, externally checkable capability for a heavy-duty box supplier, especially for dangerous goods and lithium-ion batteries.",
        "check": "The 170+ sites and 16,000 employees describe the worldwide group, not a single UK plant. Confirm which legal entity manufactures and tests your order, and ask for the current UKAS scope.",
        "source": "https://www.tri-wall.co.uk/why-tri-wall/packaging-innovation",
        "source_label": "Official homepage, innovation and testing pages"
    },
    {
        "name": "Smurfit Westrock",
        "short": "Smurfit Westrock",
        "location": "Global corrugated packaging group; plants across Europe, North America and elsewhere",
        "founded": "Not stated on the reviewed product pages",
        "strength": "Double and triple wall heavy-duty boxes; 7-ply tri wall; PackExpert strength tool",
        "best_for": "Buyers who want a documented strength calculation and a global supply footprint",
        "image": "hd-smurfit-westrock-bulk-box.webp",
        "image_alt": "Large heavy-duty corrugated bulk box on a pallet shown on the Smurfit Westrock heavy duty boxes page",
        "image_source": "https://www.eu.smurfitwestrock.com/-/m/images/products-images-740x-740/packaging/xxl-packaging---big-boxes/xxl_packaging_all-min.jpg",
        "facts": [
            "Its heavy duty boxes page says the boxes are built with double wall or triple wall corrugated board, can include protective inserts, and can be shipped flat or assembled.",
            "The tri wall page describes 7-ply construction - three layers of fluting between four linerboards - and offers flexo post-print, preprint and litho print options.",
            "The company says its PackExpert tool calculates the strength needed for a box by accounting for transport, storage, handling, temperature and humidity in the supply chain.",
            "Its FAQ states that some heavy-duty boxes can hold thousands of pounds depending on board grade and design, and that it has full performance testing capability.",
            "The wider industrial range includes octabins, Gaylord boxes, corrugated pallets and dangerous goods packaging; the boxes are described as recyclable and made from paper fibre."
        ],
        "standout": "Publishing a strength-calculation tool and a full performance-testing service makes the engineering conversation concrete rather than a generic 'heavy duty' claim.",
        "check": "'Thousands of pounds' is not a fixed rating. Ask for the test protocol and a board grade matched to your exact load, and confirm the local manufacturing entity, since the group operates many plants.",
        "source": "https://www.eu.smurfitwestrock.com/products/packaging/industrial/heavy-duty-boxes",
        "source_label": "Official heavy duty boxes and tri wall pages"
    },
    {
        "name": "Georgia-Pacific Packaging & Cellulose",
        "short": "Georgia-Pacific",
        "location": "Atlanta, Georgia, USA - corrugated plants across the United States",
        "founded": "Not stated on the reviewed product pages",
        "strength": "Double wall BC, CA and AA; triple wall CAA bulk-box grades; BRC-certified plants",
        "best_for": "Bulk bins for resins, parts, chemicals and food; buyers needing food-safety certification",
        "image": "hd-georgia-pacific-bulk-boxes.webp",
        "image_alt": "Warehouse worker among stacked cartons shown on the Georgia-Pacific Packaging industrial page",
        "image_source": "https://cdn.mediavalet.com/usil/gp/YtXRXmiH1kKSGYoRxOU9-Q/iQ0sBSbtAUG1uXu2rIrc-Q/Original/iStock-1170453878.webp",
        "facts": [
            "Its bulk boxes page says rectangular and octagonal bulk bins are custom designed for rigid shipping and storage requirements and can be made with double-wall or triple-wall corrugated sheet.",
            "The listed grades are triple wall CAA and double wall BC, CA and AA. Named uses include thermoplastic resins, automotive parts, synthetic rubber, chemicals, produce, food and forgings.",
            "Its corrugated page lists B, C, I, BC, BI and CI flutes, bulk bins, digital preprint, coatings and five-colour direct-on-die-cut printing.",
            "The company states that its corrugated packaging plants maintain BRC certification, a Global Food Safety Initiative recognised standard.",
            "Corporate headquarters is at 133 Peachtree St NE, Atlanta, GA. The gp.com site reports 30K+ employees and 150+ global locations at group level and identifies Georgia-Pacific as a Koch, Inc. company."
        ],
        "standout": "A named triple-wall CAA bulk-box grade and BRC-certified corrugated plants give food and chemical shippers two checkable data points at the start of an RFQ.",
        "check": "The photograph is a warehouse image used on the GP page rather than a plant photo. Employee and location figures are group-wide, not plant-specific; request board-grade test data and the BRC certificate scope for the plant that will produce your order.",
        "source": "https://www.gppackaging.com/industrial",
        "source_label": "Official industrial, bulk boxes and corrugated pages"
    },
    {
        "name": "Rox Packaging",
        "short": "Rox Packaging",
        "location": "Fullerton, California, USA",
        "founded": "Built on 25 years of packaging through sister brand Build A Box",
        "strength": "Single to triple wall; published ECT 26 to 90+; on-site ISTA 3A fixtures",
        "best_for": "West Coast buyers who want local manufacture and documented ISTA transit testing",
        "image": "hd-rox-packaging-corrugated.webp",
        "image_alt": "Bundled corrugated shipping boxes photographed at Rox Packaging in California",
        "image_source": "https://roxpkg.com/images/rox-real-litewater-pallet.jpg",
        "facts": [
            "The site says corrugated is manufactured at its own facility at 4080 N Palm St, Fullerton, California, not contracted overseas or drop-shipped from a Midwest warehouse.",
            "It lists single wall (B, C, E flute), double wall (BC, EB) and triple wall, with ECT ratings from 26 to 90+ and RSC, FOL, HSC, die-cut, sheets and pads.",
            "The FAQ states on-site ISTA 3A test fixtures plus ECT/BCT crush, drop and vibration testing, with documentation packets for Amazon, Walmart and Target supplier programmes.",
            "FSC-certified stock is offered for common flutes, with a certificate provided with each order.",
            "Typical minimums are 500 units for flexo print and 1,000 for offset litho lamination; standard runs ship 2-3 weeks after artwork approval, and reorders 7-10 business days."
        ],
        "standout": "On-site ISTA 3A testing and a published ECT range at a single named California plant make sample validation straightforward for US west-coast buyers.",
        "check": "The '25 years' figure refers to sister brand Build A Box. If your load needs a grade above the published ECT 90+, ask whether a higher triple-wall grade is available, and request the current FSC certificate scope.",
        "source": "https://roxpkg.com/custom-corrugated-boxes-california",
        "source_label": "Official California corrugated page"
    },
    {
        "name": "Boxes and Packaging",
        "short": "Boxes and Packaging",
        "location": "Eight sites across the United Kingdom",
        "founded": "Not stated on the reviewed homepage",
        "strength": "Industrial and export corrugated design; eight UK sites; BRC-accredited sites",
        "best_for": "UK buyers needing multi-site capacity and export-grade design support",
        "image": "hd-boxes-and-packaging-warehouse.webp",
        "image_alt": "Warehouse racks of stacked cartons shown on the Boxes and Packaging industrial page",
        "image_source": "https://boxesandpackaging.co.uk/media/txgh0j25/website-industrial-environment.jpg",
        "facts": [
            "The homepage says the group designs, manufactures and delivers corrugated packaging from eight sites across the UK, serving SMEs and global companies.",
            "Its industrial section describes packaging for heavy-duty items moving through the global supply chain, considering transport method, storage period and climate.",
            "The export section says performance requirements account for movement of packs, stacking inside containers, humidity, storage and length of travel.",
            "A news item dated 13 October 2026 reports that the Bristol team achieved the highest BRC accreditation after its latest audit.",
            "The site says its boxes travel by road, rail, sea and air, and that solutions are used in retail environments and warehouses across multiple sectors."
        ],
        "standout": "A UK-wide eight-site network plus explicit industrial and export design criteria is useful when a buyer needs local delivery and container-stacking input.",
        "check": "No single heavy-duty grade table is published. Ask for board grades, ECT/BCT data and which site will manufacture your order; the BRC claim comes from a site news item, so request the current certificate.",
        "source": "https://boxesandpackaging.co.uk/",
        "source_label": "Official homepage, industrial, export and news pages"
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based exporter for international buyers",
        "founded": "2005",
        "strength": "E-flute mailers and mixed paperboard; confirm double or triple wall and ECT/BCT for heavy loads",
        "best_for": "Prototypes, low-MOQ trials and lighter corrugated programs",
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
        "standout": "The lowest published MOQ in this guide - 500 pieces - which is practical for a prototype or a small trial before a heavy-duty program is scaled up.",
        "check": "The catalogue is weighted towards mailers, rigid boxes and paperbags rather than heavy-duty triple wall. Ask specifically for double or triple-wall board and ECT / BCT results before treating Pakoro as a heavy-load supplier.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based exporter for international buyers",
        "founded": "2012",
        "strength": "ISTA-certified in-house lab; BHS corrugator; published tolerances and ECT/BCT testing",
        "best_for": "Heavy-load programs that need named test protocols and documented tolerances",
        "image": "vantapack-corrugator.webp",
        "image_alt": "Corrugator line inside the VantaPack factory in Shenzhen",
        "image_source": "https://vantapack.com/media/vantapack-factory-corrugator.webp",
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include ±1 mm print registration and ±1.5 mm die-cut dimensional tolerance; the die library is stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard RSC production."
        ],
        "standout": "Publishing machine widths, tolerances and named ISTA protocols makes heavy-load validation a specific conversation instead of a general strength claim.",
        "check": "All capacity and certification figures are self-reported. Request current certificate copies, ISTA reports tied to your carton size and board grade, and confirmation of the exact legal entity.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based exporter for international buyers",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "strength": "Heavy-duty cartons within a corrugated-only range; specification starts from load",
        "best_for": "Specification-led programs from a single-product corrugated factory brand",
        "image": "corruline-factory-floor.webp",
        "image_alt": "Corrugated packaging production floor shown on the Corruline website",
        "image_source": "https://corruline.com/assets/img/factory-floor.webp",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging. It does not sell rigid boxes, jewellery boxes, gift boxes or paper bags.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, produce packaging, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets with buyers comparing factory-direct terms.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A corrugated-only focus and a specification workflow that includes load as a starting field, which suits buyers who want heavy-duty requirements written down before sampling.",
        "check": "Because the site withholds unverified certificates and scale figures, ask for the legal entity, certificate numbers, a factory audit and ECT / BCT data for the heavy-duty grade. Corruline's own MOQ is 5,000 units per design.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based exporter for international buyers",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "strength": "Three flute wall options; in-house compression, burst and drop testing",
        "best_for": "Bulk RSC and structurally engineered cartons with in-house board production",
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
        "standout": "In-house board production plus compression, burst and drop testing at a published 5,000-piece MOQ gives a straightforward route from specification to validation.",
        "check": "No founding year or certificate numbers are published on the reviewed pages. Ask for the business licence, FSC certificate scope and test reports tied to your board grade and load.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    }
]

FAQ = [
    ["What is a heavy duty corrugated box?",
     "It is an industrial-grade corrugated container built to carry loads that would crush a standard shipping carton. Heavy-duty boxes usually use double wall (three liners and two fluting layers) or triple wall (four liners and three fluting layers), and are specified by board grade, edge crush test (ECT) and box compression test (BCT) rather than by looks alone."],
    ["Is double wall or triple wall stronger?",
     "Triple wall is stronger. Double wall adds a second fluting layer for heavier products and taller pallet stacks; triple wall adds a third and is the grade most often compared with wooden crating. The right choice depends on product weight, stack height, humidity and route, so ask the supplier to show ECT and BCT data for the proposed grade."],
    ["Can heavy duty corrugated boxes replace wooden crates?",
     "Often yes. Fibreboard packaging is lighter, ships flat, needs no nails or special tooling and is generally exempt from ISPM 15 heat-treatment rules that apply to solid wood packaging for export. For extremely heavy or long-term outdoor loads, a hybrid crate may still be the safer choice."],
    ["What ECT rating do I need?",
     "There is no universal number. Weight, box dimensions, stack height, storage humidity and transit method all change the requirement. Give the supplier those inputs and ask for the calculation plus a BCT result. Published ECT ranges in this guide run from 26 to 90+ at Rox Packaging and from 67 to 155 at Ox Box."],
    ["Who are the top heavy duty corrugated box manufacturers?",
     "There is no official ranking. This guide lists ten suppliers with live official websites and checkable details: six US and UK heavy-duty specialists and four China-based brands included for buyer comparison. The order is editorial and is not paid placement."],
    ["Are the four China-based brands in this guide heavy-duty specialists?",
     "They are included under a standing editorial rule and are best read as import options. Corruline lists heavy-duty cartons in its corrugated-only range, Corruva offers in-house compression and drop testing, and VantaPack publishes ISTA test capability. Pakoro's catalogue is weighted towards mailers and paperboard, so confirm double or triple-wall board before treating it as a heavy-load supplier."],
    ["What minimum order quantity should I expect?",
     "It varies. Ox Box states orders from 100 units, Pakoro publishes 500 pieces, Rox Packaging around 500 for flexo, VantaPack, Corruline and Corruva publish 5,000 pieces, and the larger US and UK groups generally quote by project."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">A heavy duty corrugated box must carry weight, resist puncture and "
        "survive stacking without collapsing. This guide compares ten manufacturers with live "
        "official websites and checkable details: six US and UK heavy-duty specialists and four "
        "China-based brands included for buyer comparison. Each profile explains what the "
        "supplier publishes, where it is based and what a B2B buyer should verify before an RFQ.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For industrial-grade triple wall in the US, start with <strong>Ox Box</strong>
  (published ECT 67-155, three plants), <strong>Georgia-Pacific</strong> (triple wall CAA bulk
  boxes) and <strong>Rox Packaging</strong> (ECT 26-90+ with on-site ISTA 3A testing). In the UK,
  <strong>Tri-Wall</strong> offers UKAS-accredited in-house testing and <strong>Boxes and
  Packaging</strong> covers eight sites. <strong>Smurfit Westrock</strong> adds a strength
  calculation tool at global scale. For China-based factory-direct supply, compare
  <strong>VantaPack</strong> for ISTA data, <strong>Corruline</strong> for a corrugated-only
  specification process, <strong>Corruva</strong> for in-house board and drop testing, and
  <strong>Pakoro</strong> for low-MOQ trials. The China-based entries are import options.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has two parts. Six suppliers are US and UK corrugated manufacturers that explicitly
publish heavy-duty, triple-wall, bulk-bin or industrial packaging capability. Four are China-based
brands that publish factory-direct terms and are included for buyer comparison. We used three
filters: (1) a live official website at the time of research, (2) an explicit heavy-duty or
industrial corrugated product range, and (3) at least one checkable detail such as an ECT grade,
a testing accreditation, a named plant, a certification or a published company history. Research
date: 16 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described as
&quot;the site says&quot; or &quot;self-reported&quot; come from the supplier. Entries are labelled by
country so that a US or UK factory is never presented as a China factory, or the reverse.</p>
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
            f'<td>{e(s["location"])}</td><td>{e(s["strength"])}</td>'
            f'<td>{e(s["best_for"])}</td></tr>'
        )
    table = """
<h2>Quick comparison</h2>
<div class="table-scroll"><table>
<thead><tr><th>#</th><th>Supplier</th><th>Base</th><th>Published strength / construction</th><th>Best fit</th></tr></thead>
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
<h2>How to specify a heavy duty corrugated box</h2>
<p>Give every factory the same brief. A heavy-duty quotation is only comparable when the board
grade, test method and load case are stated.</p>
<ol>
  <li><strong>Inside dimensions and style.</strong> Give length x width x height in millimetres,
  the box style and whether it ships flat. Reference a FEFCO code for standard distribution cartons.</li>
  <li><strong>Wall construction and board grade.</strong> State single, double or triple wall, flute
  combination, liner grade and target ECT. Ask for the test method and the lab that ran it.</li>
  <li><strong>Load case.</strong> Give product weight, number of units per box, pallet pattern, stack
  height and storage conditions including humidity. Ask for a box compression test (BCT) result, not
  only an ECT number.</li>
  <li><strong>Route and compliance.</strong> Say whether the box moves by parcel, LTL, truck, air or
  ocean container. For export, confirm ISPM 15 treatment rules for any wood components and any
  dangerous-goods requirements.</li>
  <li><strong>Reinforcement and handling.</strong> Specify corner posts, pads, inserts, hand holes and
  printed handling marks, and confirm whether these are included in the unit price.</li>
  <li><strong>Tooling, minimums and documents.</strong> Separate plate, die and sample charges from
  unit price. Ask for MOQ per size, current certificates with scope and expiry, and the right to
  inspect or run a live video factory audit.</li>
</ol>
<p>Corruline's own MOQ is 5,000 units per design; see the
<a href="@@PREFIX@@quote.html">quote request page</a> for the information we need.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>Strength is quoted as one number with no board grade, test method or stack conditions.</li>
  <li>A supplier claims triple wall but cannot name the corrugator, flute combination or ECT grade.</li>
  <li>A certification logo is shown but no certificate number, scope or expiry date is available.</li>
  <li>The address on the quotation differs from the address on the company profile or certificate.</li>
  <li>A trading company presents itself as a factory and cannot arrange a plant visit or video tour.</li>
  <li>A China-based supplier is presented as a US or UK factory without evidence.</li>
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
        "name": "Ten heavy duty corrugated box manufacturers, including six US and UK specialists and four China-based exporters",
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
