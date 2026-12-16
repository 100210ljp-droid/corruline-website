# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'best box companies' buyer's guide.

Six profiles are large corrugated and fibre-based packaging groups with
checkable official pages. Four profiles are the China-based brands reserved
by the user's standing rule for every Top 10 article. All facts were read
from the linked official pages on 2026-12-16; self-reported figures are
labelled as such. The order is editorial, not a revenue ranking.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "International Paper",
        "short": "International Paper",
        "location": "Memphis, Tennessee, USA - box plants across the United States",
        "founded": "1898 (IP) / combined with DS Smith in January 2025",
        "strength": "About 200 US box plants; corrugated, solid fibre, sheets, displays and bulk packaging",
        "best_for": "Nationwide US coverage and broad corrugated product range",
        "image": "best-ip-corrugated-boxes.webp",
        "image_alt": "Stacked printed corrugated pet food boxes shown on the International Paper website",
        "image_source": "https://www.internationalpaper.com/packaging/corrugated-packaging",
        "facts": [
            "The company describes itself as a leading corrugated packaging manufacturer and states a footprint of about 200 box plants across the United States for national coverage with local service.",
            "Its corrugated range covers custom boxes, corrugated sheets, fanfold, trays, retail packaging and displays, and bulk packaging solutions.",
            "Named product platforms include SpaceKraft bulk packaging for nonhazardous liquids, ClimaShield recyclable coatings, DryPack fish boxes, OptiBin poultry bulk shipping and the QuickUP and FlipUP display systems.",
            "Its packaging pages list services including structural design, graphic design, mechanical packaging, testing, fulfilment and the GoBox ordering and inventory tool.",
            "International Paper and DS Smith combined in January 2025 to form a global packaging group headquartered in Memphis, Tennessee and London."
        ],
        "standout": "The combination of a very large US box-plant network with an unusually broad set of named, documented product platforms makes specification work easier for buyers with several packaging lines.",
        "check": "Plant counts, product names and sustainability statements come from the company's own pages. Confirm the manufacturing entity, current plant list and product specifications for your programme; IP and DS Smith are now one group, as noted in the separate DS Smith profile.",
        "source": "https://www.internationalpaper.com/packaging/corrugated-packaging",
        "source_label": "Official corrugated packaging page"
    },
    {
        "name": "Packaging Corporation of America (PCA)",
        "short": "Packaging Corporation of America",
        "location": "Lake Forest, Illinois, USA - mills and converting plants mainly in the United States",
        "founded": "Since 1867 / more than 150 years",
        "strength": "Nine containerboard mills and 91 converting operations; third-largest North American producer by capacity",
        "best_for": "Large-volume corrugated programmes with integrated containerboard supply",
        "image": "best-pca-box-plant.webp",
        "image_alt": "PCA box plant and stacked corrugated boxes shown on the Packaging Corporation of America website",
        "image_source": "https://www.packagingcorp.com/wp-content/uploads/2023/03/Home-Page-Meta-Image.jpg",
        "facts": [
            "PCA's investor page describes it as the third largest producer of containerboard and corrugated packaging in North America by production capacity, with about 16,800 employees.",
            "The Packaging segment includes nine containerboard mills and 91 converting operations. Net sales for 2025 were reported as $9 billion, and headquarters is in Lake Forest, Illinois.",
            "The company says it produces kraft linerboard and corrugating semi-chemical medium for its own converting plants and for domestic and international customers, and that all PCA mills are SFI certified.",
            "Its corrugated page lists heavy-duty doublewall and triplewall grades and the BulkMaster, ExportPack and Grid-Lok container systems, plus ISTA 6-Amazon certified performance testing for e-commerce packaging.",
            "The 2025 Responsibility Report states a 12% reduction in greenhouse gas emissions intensity against a 2021 baseline and independently limited assurance on 2025 scope 1 and 2 emissions data."
        ],
        "standout": "Owning both containerboard mills and a large converting network gives buyers a single accountable supply chain, and the named heavy-duty systems make like-for-like quotations possible.",
        "check": "Capacity, employee and sales figures are company-published and change over time. Ask for current mill and plant lists, SFI certificate scope and test reports tied to your box size and board grade.",
        "source": "https://ir.packagingcorp.com/investor-relations",
        "source_label": "Official investor relations and corrugated pages"
    },
    {
        "name": "Pratt Industries",
        "short": "Pratt Industries",
        "location": "United States - plants across North America",
        "founded": "Serving North America since 1985",
        "strength": "World's largest privately held producer of 100% recycled containerboard; vertically integrated",
        "best_for": "Buyers who require 100% recycled fibre and closed-loop supply",
        "image": "best-pratt-plant.webp",
        "image_alt": "Pratt Industries corrugator plant in Rockwall, Texas, photographed for the company website",
        "image_source": "https://www.prattindustries.com/wp-content/uploads/rockwall-tx-corrugator-c.jpg",
        "facts": [
            "The homepage calls Pratt the fifth largest corrugated packaging company in the United States and the world's largest privately held producer of 100% recycled containerboard, serving North America since 1985.",
            "Its published division counts are 19 recycling facilities, 6 paper mills, 21 corrugating plants, 27 converting plants, 17 retail display facilities and 47 transportation facilities.",
            "The company describes a closed-loop model: Pratt Recycling recovers old corrugated containers, material recovery facilities sort them, its mills make 100% recycled paper, and its plants convert that paper into new corrugated sheets, packaging and displays.",
            "It states that it collects recyclable material on the return leg of box deliveries through a hub-and-spoke network and manages local, regional and national delivery through its own logistics division.",
            "In 2022 executive chairman Anthony Pratt pledged $5 billion in US recycling and clean-energy investment and 5,000 new manufacturing jobs by 2032; the company reports daily savings figures on its homepage."
        ],
        "standout": "The clearest closed-loop story in this guide: recycling, papermaking, corrugating, converting and delivery are all described as owned steps, which is useful for documented recycled-content requirements.",
        "check": "Division counts, rankings and the investment pledge are self-reported. Ask for current recycled-content documentation, mill certificates and the exact plant that will produce your order.",
        "source": "https://www.prattindustries.com/",
        "source_label": "Official homepage and plant gallery"
    },
    {
        "name": "DS Smith",
        "short": "DS Smith",
        "location": "London, England - operations across Europe, North America, Middle East and Africa",
        "founded": "1940s as a box-making business in East London",
        "strength": "430+ paper and packaging plants; 13 containerboard mills; Europe's largest paper and board recycler",
        "best_for": "European buyers wanting circular design and a dense plant network",
        "image": "best-ds-smith-plant.webp",
        "image_alt": "DS Smith corrugated packaging plant floor with stacked boxes and converting lines",
        "image_source": "https://www.dssmith.com/packaging",
        "facts": [
            "The company says DS Smith began in the 1940s as a box-making business in East London and later added papermaking and recycling.",
            "Its About page states more than 65,000 colleagues, operations in over 30 countries, and 430+ paper and packaging plants across North America and EMEA.",
            "It operates 13 corrugated case material mills - 11 in Europe and two in the United States - and describes itself as Europe's largest cardboard and paper recycler.",
            "The company promotes a circular model and a 'Box to Box in 14 Days' fibre cycle, and says it is working with customers to replace one billion pieces of plastic with fibre-based alternatives.",
            "International Paper and DS Smith combined in January 2025. DS Smith continues to publish its own regional site and packaging offer under the DS Smith name."
        ],
        "standout": "A dense European plant network plus in-house recycling and case-material mills makes it practical to specify fibre-based packaging with a short, controlled loop.",
        "check": "Because DS Smith is now part of International Paper, confirm which legal entity will quote, manufacture and invoice. Plant counts and circularity claims are self-reported; request current certificates and scope.",
        "source": "https://www.dssmith.com/om-os",
        "source_label": "Official About and packaging pages"
    },
    {
        "name": "Mondi",
        "short": "Mondi",
        "location": "Vienna, Austria - production sites in Europe, North America and Africa",
        "founded": "Not stated on the reviewed group pages",
        "strength": "100+ production sites in 30+ countries; Europe's leading virgin containerboard producer",
        "best_for": "Heavy-duty and hazard-packaging work backed by named plant certifications",
        "image": "best-mondi-mill.webp",
        "image_alt": "Aerial view of a Mondi paper and packaging mill beside a river",
        "image_source": "https://www.mondigroup.com/about-mondi/our-businesses",
        "facts": [
            "Mondi's About page reports 24,000 employees, more than 100 production sites and operations in over 30 countries, organised into Corrugated Packaging and Flexible Packaging business units.",
            "For the year ended 31 December 2025 it states leading positions including number one virgin containerboard producer in Europe, number one containerboard producer in emerging Europe and number one corrugated solutions producer in emerging Europe.",
            "Its Ansbach plant in Germany produces single, double and triple-wall corrugated board from 1.2 to 15 mm and describes itself as Europe's leading provider of heavy-duty and dangerous-goods packaging; the site was expanded in 2020 into Europe's biggest single plant for heavy-duty corrugated packaging.",
            "The Ansbach page lists FSC CoC and ISO 45001 certificates with stated validity dates. The Bad Rappenau plant lists FSC, BRC, ISO 9001, ISO 14001, ISO 45001 and ISO 50001.",
            "Mondi's sustainability commitments are set out in the Mondi Action Plan 2030."
        ],
        "standout": "Publishing board thickness ranges, heavy-duty and dangerous-goods capability, and named certificate numbers and expiry dates at individual plants gives a buyer concrete verification points.",
        "check": "Market-position claims and certificate validity dates are as published on the reviewed pages and must be rechecked before an order. Confirm the exact plant, certificate scope and test method for your load.",
        "source": "https://www.mondigroup.com/about-mondi/our-businesses",
        "source_label": "Official group, business and plant pages"
    },
    {
        "name": "Klabin",
        "short": "Klabin",
        "location": "Sao Paulo, Brazil - industrial units in Brazil and Argentina",
        "founded": "1899",
        "strength": "Brazil's largest packaging paper producer and exporter; 22 Brazilian industrial units plus one in Argentina",
        "best_for": "South American buyers and importers needing fibre-based packaging at scale",
        "image": "best-klabin-boxes.webp",
        "image_alt": "Assorted corrugated shipping boxes and paper bags shown on the Klabin website",
        "image_source": "https://www.klabin.com.br/o/adaptive-media/image/2496143/Preview-1000x0/slide_54_mix%20familias%20transporte%20correio_1.jpg",
        "facts": [
            "Klabin's official company description calls it the largest producer and exporter of packaging papers in Brazil and a leader in corrugated packaging, industrial sacks and paperboard.",
            "Founded in 1899 and headquartered in Sao Paulo, it states 22 industrial units in Brazil and one in Argentina, with annual production capacity of 4.5 million tonnes of market pulp and papers.",
            "The company says it is the only producer in Brazil offering short-fibre, long-fibre and fluff pulp, and that its operations cover forestry, pulp, paper and converting.",
            "Its packaging pages show corrugated solutions for transport and postal use, fruit and produce boxes, and e-commerce packaging.",
            "Klabin states that it has structured its processes to meet the European Union Deforestation Regulation (EUDR) and maps products back to their source."
        ],
        "standout": "Integrated forests, pulp, paper and converting at very large scale, with a stated EUDR traceability programme relevant to buyers exporting into Europe.",
        "check": "The scale and EUDR statements are company-published. For an import programme, confirm the converting plant, current certificates, EUDR documentation and Incoterms with a licensed broker.",
        "source": "https://www.klabin.com.br/",
        "source_label": "Official company description and packaging pages"
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based exporter for international buyers",
        "founded": "2005",
        "strength": "E-flute mailers and mixed paperboard; verify double or triple wall and ECT/BCT for heavy loads",
        "best_for": "Low-MOQ trials and lighter corrugated or mixed paper programmes",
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
        "standout": "A published 500-piece MOQ is useful for sampling and small runs before a programme is committed to a larger factory.",
        "check": "Pakoro is much smaller than the multinational groups in this guide and its catalogue is weighted towards mailers and paperboard. Ask for board grades, ECT / BCT data and the legal entity before comparing it on heavy-duty work.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based exporter for international buyers",
        "founded": "2012",
        "strength": "ISTA-certified in-house lab; BHS corrugator; published tolerances and ECT/BCT testing",
        "best_for": "Buyers who want named test protocols and documented factory capabilities",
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
        "standout": "Among the China-based entries, VantaPack publishes the most machine, tolerance and test detail, which makes technical comparison with a large group more practical.",
        "check": "All figures are self-reported. Request current certificates, test reports tied to your box and board grade, and confirmation of the exact legal entity.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based exporter for international buyers",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "strength": "Corrugated-only product range; written specification workflow; MOQ 5,000 units per design",
        "best_for": "Buyers who want a written specification before samples and production",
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
        "standout": "A single-product focus and a specification-first workflow suit buyers who want scope, board and load written down before a sample is approved.",
        "check": "No certificate numbers or scale figures are published, so request the legal entity, certificates, a factory audit and test data. Corruline's own MOQ is 5,000 units per design.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based exporter for international buyers",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "strength": "In-house corrugation, flexo and rotary die-cutting; compression, burst and drop testing",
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
        "standout": "In-house board production plus compression, burst and drop testing gives a direct route from a written specification to a test result.",
        "check": "No founding year or certificate numbers are published on the reviewed pages. Ask for the business licence, FSC certificate scope and test reports tied to your board grade.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    }
]

FAQ = [
    ["Which is the best box company?",
     "There is no single best company for every buyer. Large groups such as International Paper, Packaging Corporation of America, Pratt Industries, DS Smith and Mondi offer scale, mill ownership and dense plant networks. Direct factories such as Corruline, VantaPack, Corruva and Pakoro can be more flexible on specification and smaller programmes. The right choice depends on volume, destination, board grade and service requirements."],
    ["How were these ten box companies selected?",
     "We used three filters: a live official website at the time of research, an explicit corrugated or fibre-based packaging product range, and at least one checkable detail such as a plant count, mill, equipment list, test capability, certification or published company history. Research date: 16 December 2026. This is an editorial guide, not a revenue ranking or paid placement."],
    ["Which of these companies are the largest?",
     "International Paper and DS Smith combined in January 2025 and report more than 65,000 colleagues between them. PCA reports about 16,800 employees, nine containerboard mills and 91 converting operations. Mondi reports 24,000 employees and 100+ production sites. Klabin reports 22 industrial units in Brazil and one in Argentina. These are company-published figures."],
    ["Are the four China-based brands among the world's largest box companies?",
     "No. Pakoro, VantaPack, Corruline and Corruva are included under a standing editorial rule and are presented as factory-direct options, not as the world's largest producers. They are listed with their own published capabilities and MOQs so that buyers can compare them on equal terms."],
    ["Should I buy from a large packaging group or a direct factory?",
     "Large groups usually offer denser local delivery networks, integrated mills and formal test laboratories. Direct factories often publish lower minimums and simpler specification workflows. Compare the same dimensions, board grade, print, quantity, Incoterm and delivery schedule before deciding."],
    ["What should I compare in a box-company quotation?",
     "Compare inside dimensions, box style, wall construction, liner and flute, target ECT or BCT, print coverage, tooling charges, MOQ per size, sample cost, lead time, delivery terms and certificate scope. A lower unit price is not comparable if the board grade or freight term differs."],
    ["Which certifications should I ask for?",
     "Ask for ISO 9001 and FSC Chain of Custody where relevant, plus BRC or SFI for food and fibre sourcing, ISTA for transit testing, and ISO 14001 or 45001 for environmental and occupational management. The certificate number, scope, expiry date and named factory matter more than the logo."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">The best box company for your business depends on volume, board grade, "
        "destination and service - not on name recognition alone. This guide compares ten companies "
        "with live official websites and checkable details: six large corrugated and fibre-based "
        "packaging groups and four China-based brands included for buyer comparison. Each profile "
        "explains what the company publishes and what to verify before an RFQ.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For integrated mills and dense plant networks, compare <strong>International Paper</strong>,
  <strong>Packaging Corporation of America</strong>, <strong>Pratt Industries</strong>,
  <strong>DS Smith</strong> and <strong>Mondi</strong>; <strong>Klabin</strong> adds large-scale
  integrated fibre supply from Brazil. For factory-direct programmes from China, compare
  <strong>VantaPack</strong> for published test data, <strong>Corruline</strong> for a
  specification-first workflow, <strong>Corruva</strong> for in-house board and testing, and
  <strong>Pakoro</strong> for low-MOQ trials. International Paper and DS Smith combined in January
  2025; both are shown here because both still publish separate regional offers.</p>
</div>"""

    method = """
<h2>How these ten companies were selected</h2>
<p>The list has two parts. Six are large corrugated and fibre-based packaging groups with published
plant, mill, equipment or certification details. Four are China-based brands that publish
factory-direct terms and are included for buyer comparison. We used three filters: (1) a live
official website at the time of research, (2) an explicit corrugated or fibre-based packaging
product range, and (3) at least one checkable detail such as a plant count, mill, equipment list,
test capability, certification or company history. Research date: 16 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described as
&quot;the company says&quot; or &quot;self-reported&quot; come from the supplier. Company figures change over
time, so recheck them before a purchase decision. Note that International Paper and DS Smith
combined in January 2025; the two profiles reflect distinct operating brands and regional sites.</p>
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
<thead><tr><th>#</th><th>Company</th><th>Base</th><th>Published scale / capability</th><th>Best fit</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(rows)

    profiles = ['<h2>Company profiles</h2>']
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
        parts.append('<h4>What the company publishes</h4><ul>')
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
<h2>How to compare box companies fairly</h2>
<p>A quotation from a multinational and one from a direct factory are only comparable when the
brief is identical. Send the same data to every company.</p>
<ol>
  <li><strong>Specification.</strong> Inside dimensions in millimetres, box style, board construction,
  flute, liner grade and target ECT or BCT. State the test method.</li>
  <li><strong>Load and route.</strong> Product weight, units per box, pallet pattern, stack height,
  storage humidity and whether the box moves by parcel, LTL, air or ocean container.</li>
  <li><strong>Print and finish.</strong> Number of colours, Pantone references, print process,
  coverage, coatings and whether the inside is printed.</li>
  <li><strong>Minimums and tooling.</strong> Separate plate, die and sample charges from unit price.
  Ask for MOQ by size, not only for the whole order.</li>
  <li><strong>Delivery and documents.</strong> Confirm Incoterms, lead time, delivery windows,
  certificates with scope and expiry, and inspection or factory-audit rights.</li>
  <li><strong>Accountability.</strong> Ask which legal entity quotes, manufactures and invoices, and
  which plant will run your order. This matters especially where groups have merged.</li>
</ol>
<p>Corruline's own MOQ is 5,000 units per design; see the
<a href="@@PREFIX@@quote.html">quote request page</a> for the information we need.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A supplier is described as independent when it is part of a larger group, without disclosure.</li>
  <li>Capacity or ranking figures are quoted with no date or source.</li>
  <li>A certificate logo is shown but no number, scope or expiry date is available.</li>
  <li>Unit prices are compared without checking board grade, test method or freight terms.</li>
  <li>A trading company presents itself as a mill or factory and cannot arrange a plant visit.</li>
  <li>Recycled-content claims are made with no chain-of-custody documentation.</li>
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
        "name": "Ten box companies, including six large corrugated and fibre-based packaging groups and four China-based direct suppliers",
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
