# -*- coding: utf-8 -*-
"""Top 10 Mailer Box Manufacturers — article module for CORRULINE.COM.

Ten mailer box and e-commerce corrugated postal-box suppliers with verifiable
public information. The four standing brands (Pakoro, VantaPack, Corruline,
Corruva) are placed FIRST and are the only entries that link to their own
websites. The other six are described from public company sources WITHOUT
publishing their company URLs, per the editorial rule for this guide.

Image note: every image is an original illustrative rendering of a mailer-box
scene, created for this guide. The four standing brands use article-only image
files (mbxsp-*.webp) so this guide's imagery can change without affecting other
Top 10 articles.
"""

from supplier_cta import build_supplier_cta

# Standing brands are listed FIRST (positions 1-4) and carry has_url=True.
# The six researched companies deliberately carry no company URL here.
SUPPLIERS = [
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Printed corrugated mailers with a published 500-piece minimum",
        "image": "mbxsp-pakoro.webp",
        "image_alt": "Open natural kraft corrugated mailer box with a two-tone geometric interior print and folded tissue paper",
        "has_url": True,
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons and rigid-style presentation boxes, so a brand can match a mailer to its retail cartons.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum combined with in-house offset printing suits a branded mailer test run or a multi-SKU subscription programme.",
        "check": "Pakoro publishes general carton and folding-box capability rather than a standard mailer size chart. Confirm internal dimensions, flute, roll-end tuck construction, inside print coverage and closure in writing.",
        "source": "https://pakoro.com/company/",
        "image_source": "https://pakoro.com/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Export-grade corrugated mailers with published tolerances and ISTA testing",
        "image": "mbxsp-vantapack.webp",
        "image_alt": "Closed and open brown B-flute corrugated mailer boxes with reinforced tuck flaps and blank shipping label areas",
        "has_url": True,
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry: published machine widths, tolerances and drop-test protocols let a buyer specify a mailer that survives the parcel route without an outer shipping carton.",
        "check": "VantaPack describes corrugated shipping packaging rather than only retail mailers. Ask for ISTA reports on the packed product, and confirm ECT, flute and lock retention for your exact size and weight.",
        "source": "https://vantapack.com/capabilities/",
        "image_source": "https://vantapack.com/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Founded in 2008",
        "best_for": "Specification-led die-cut mailers with inserts, partitions and inside print",
        "image": "mbxsp-corruline.webp",
        "image_alt": "Open kraft corrugated mailer box with dust flaps beside a blank specification sheet and a small steel ruler",
        "has_url": True,
        "facts": [
            "Corruline was founded in 2008 in Shenzhen, China, and focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, multi-depth boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. Mailer size, flute, inside print, self-locking closure and fitted inserts can all be put on one written spec.",
        "check": "Corruline does not publish a stock mailer size chart. Ask for the legal entity and certificate numbers if your buyer requires them, and confirm fit and lock performance with the actual product before a volume run.",
        "source": "https://corruline.com/about.html",
        "image_source": "https://corruline.com/",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk-run export mailers and matching master cartons for high-volume programmes",
        "image": "mbxsp-corruva.webp",
        "image_alt": "Uniform stack of kraft corrugated mailer boxes shrink-wrapped on a wooden export pallet with one top box open",
        "has_url": True,
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons that can be built to a buyer's dieline."
        ],
        "standout": "A bulk-order proposition with in-house board production, suited to an e-commerce brand that needs matching mailers and export master cartons on a repeating schedule.",
        "check": "Corruva publishes corrugated cartons rather than a branded mailer catalogue. Confirm the exact flute, ECT, lock style, print process and packed transit test on a physical sample before volume production.",
        "source": "https://corruva.com/",
        "image_source": "https://corruva.com/",
        "source_label": "Official company page"
    },
    {
        "name": "Packlane",
        "short": "Packlane",
        "location": "Sherman Oaks, California, USA",
        "founded": "2015",
        "best_for": "Online-configured custom mailers starting from a single box",
        "image": "mbx-packlane.webp",
        "image_alt": "Open white exterior kraft interior corrugated mailer box with colourful abstract print on the inside wall",
        "has_url": False,
        "facts": [
            "Packlane was founded in 2015 and is based in Sherman Oaks, California; it raised a $4M Series A and provides custom packaging through an online design tool.",
            "Its products include printed mailer boxes, shipping boxes and product boxes, with custom or standard dimensions and white or kraft-related material options.",
            "Printing can be specified outside, inside or on both sides, and its support documentation states that custom corrugated boxes can be ordered from one unit.",
            "The online configurator is aimed at businesses testing dimensions and artwork before committing to a larger production run; current product availability should be confirmed live when ordering."
        ],
        "standout": "A low-friction way to validate a mailer's size, artwork and unboxing sequence with a single printed prototype before scaling.",
        "check": "Packlane is a web-to-print supplier, not a heavy-duty export converter. Confirm board grade, ECT and drop performance separately if your mailer will carry dense or fragile goods through long parcel routes.",
        "source_note": "Company funding and profile records, online mailer configurator and support documentation, checked 23 December 2026."
    },
    {
        "name": "Packola",
        "short": "Packola",
        "location": "Van Nuys, California, USA",
        "founded": "2017",
        "best_for": "No-minimum digitally printed mailers with a free 3D design studio",
        "image": "mbx-packola.webp",
        "image_alt": "Compact white corrugated mailer box with bold blue and coral geometric print and an open tuck lid",
        "has_url": False,
        "facts": [
            "Packola was founded in 2017, is based in Van Nuys, California and manufactures all of its products in the United States.",
            "The company states no minimum order, a free online 3D Design Studio, real-time pricing and no additional charge for ink coverage, colour count, plates or dies on digital prints.",
            "It offers free PDF proofs within 24 business hours and lets buyers order a single custom sample of most box styles before placing a production order.",
            "Published corrugated options include standard white, premium white and brown kraft with E-flute (about 1/16 in) or B-flute (about 1/8 in); its shipping boxes are stated at 32 ECT with no box maker's certification stamp.",
            "Its mailer and literature-mailer pages list custom interior dimensions with no minimum, plus rush production of 4-5 business days noted in third-party directory coverage."
        ],
        "standout": "No minimum plus a single-piece custom sample makes it practical to check physical fit and 3D artwork before buying a production quantity.",
        "check": "A 32 ECT rating without a maker's certificate does not by itself prove parcel transit performance for heavy contents. Confirm the exact mailer style, closure and packed drop test for your product.",
        "source_note": "Company homepage, mailer and shipping box product pages and FAQ, plus a 2026 web-to-print directory profile, checked 23 December 2026."
    },
    {
        "name": "noissue",
        "short": "noissue",
        "location": "Auckland, New Zealand (global e-commerce packaging platform)",
        "founded": "2017 (company materials state 2017; press coverage notes late 2016 origins)",
        "best_for": "Recycled, FSC-certified and compostable-oriented mailer boxes for sustainability-led brands",
        "image": "mbx-noissue.webp",
        "image_alt": "Eco kraft corrugated mailer box with a soft sage botanical line illustration and unbleached tissue paper",
        "has_url": False,
        "facts": [
            "noissue is headquartered in Auckland, New Zealand with additional offices in Toronto, Sydney, London and New York; company materials state it was started in 2017, while press coverage dates its origins to late 2016.",
            "Its published Custom Mailer Box specification (SKU BCM) is a roll-end front tuck with dust flaps in E-flute, 32 ECT / 200 lb, kraft or white kraft, with 30% recycled fibre, FSC-certified paper and soy-based digital CMYK ink.",
            "Print options are inside only, outside only or inside and outside; the Premium Mailer Box (SKU BXCM-1) uses 85% recycled content with Pantone and CMYK offset or digital printing and water-based food-safe ink.",
            "The company offers free design proofing and an online design workflow, plus tiered quantity pricing for repeat distribution orders; custom sizing on some kraft mailer products carries a separate 15,000-unit minimum.",
            "Its product range also includes compostable and recyclable flexible kraft mailers, tissue paper, stickers and coordinated packaging accessories."
        ],
        "standout": "Unusually detailed published sustainability specifications — ECT, flute, recycled percentage, ink type and FSC status — let a buyer document packaging claims rather than rely on generic 'eco' wording.",
        "check": "Standard-size custom mailers and custom-sized or bespoke mailers have different minimums. Confirm compostability or curbside recyclability against the local waste stream where your customers actually dispose of the box.",
        "source_note": "Company help-centre product specification articles, custom kraft mailer product page, company about materials and business press coverage, checked 23 December 2026."
    },
    {
        "name": "PackMojo",
        "short": "PackMojo",
        "location": "Global online custom packaging platform (co-founded by Wendy Chan and Vincent Choi)",
        "founded": "2018",
        "best_for": "Self-serve mailers from 100 units with multi-quantity instant quotes and global shipping",
        "image": "mbx-packmojo.webp",
        "image_alt": "Open kraft corrugated mailer box with a fitted die-cut insert holding a small matte ceramic jar",
        "has_url": False,
        "facts": [
            "PackMojo was founded in 2018 by Wendy Chan and Vincent Choi as an online custom packaging platform; a 2026 company announcement reports more than 12 million units shipped for brands in 45 countries.",
            "Mailer boxes and folding cartons start from 100 units, with 40+ packaging formats, instant multi-quantity quotes, artwork upload and order tracking in one dashboard.",
            "Production and delivery is stated at 12-16 business days plus shipping, with air and ocean freight, split shipments and multiple-destination delivery available.",
            "Premium boxes use paper with at least 50% post-consumer recycled content and soy-based ink as standard; FSC-certified materials are available from 300 units, and the company lists FSC license code FSC-C198591.",
            "A physical sample kit is offered at USD 29 and ships within 7-10 business days; packaging engineering support and custom inserts are available for larger or more complex programmes."
        ],
        "standout": "Combines a low 100-unit entry with an engineering and sample workflow, so a brand can test a mailer and then scale without changing supplier.",
        "check": "The platform coordinates production through partner factories. Confirm which factory produces your order, the exact board grade and ECT, and the delivered lead time including freight to your market.",
        "source_note": "Company About, homepage and product pages, plus a July 2026 company announcement and founder origin post, checked 23 December 2026."
    },
    {
        "name": "Refine Packaging",
        "short": "Refine Packaging",
        "location": "Deerfield Beach, Florida, USA (global production network)",
        "founded": "2018",
        "best_for": "Consultative custom mailer and subscription packaging with structural design support",
        "image": "mbx-refine.webp",
        "image_alt": "Matte black and off-white litho-laminated corrugated mailer box with fine abstract gold-foil line decoration",
        "has_url": False,
        "facts": [
            "Refine Packaging was founded in 2018 and is headquartered in Deerfield Beach, Florida; a 2025 industry release reports that it has served more than 5,000 businesses worldwide.",
            "Its range covers custom mailer boxes, e-commerce packaging, subscription packaging, corrugated boxes, folding cartons, rigid boxes and specialty printed boxes.",
            "The company provides structural design consultation, packaging engineering, material sourcing, offset printing, specialty finishes and production management.",
            "It states minimum order quantities starting at 100 boxes and average turnaround of 8-10 business days, with a production network spanning the United States, China, Europe and Asia.",
            "The company reports accreditation with the BBB and is listed by Shopify as a recommended custom packaging supplier."
        ],
        "standout": "A supplier-led option for buyers who want engineering input on structure, inserts and finish rather than configuring a standard mailer online.",
        "check": "With a multi-region production network, the factory serving your order may vary. Ask which site will manufacture your mailers, and request the board specification and packed transit test for that site.",
        "source_note": "Packaging World industry release on the company's Packaging Optimization Initiative and third-party supplier listings, checked 23 December 2026."
    },
    {
        "name": "The BoxMaker",
        "short": "The BoxMaker",
        "location": "Kent / Seattle, Washington and Lowell, Arkansas, USA",
        "founded": "1981",
        "best_for": "Digitally printed REFT mailers and short-to-mid runs with die-less finishing",
        "image": "mbx-boxmaker.webp",
        "image_alt": "Sturdy double-wall corrugated mailer box with a tear strip and abstract cyan and orange graphics beside a flat die-cut blank",
        "has_url": False,
        "facts": [
            "The BoxMaker states it has been manufacturing corrugated boxes since 1981, with manufacturing plants near Seattle, Washington (Kent area) and in Lowell, Arkansas, plus distribution centres in Washington and Oregon.",
            "Its published box styles include RSC, HSC, FOL, OPF and REFT mailers, in F, E, B and C flutes, single or double wall, with 23 ECT to 82 ECT board combinations and kraft, white or black liners.",
            "It operates G7-certified digital presses including HP PageWide C500 with water-based inks, Scitex UV-curable presses for corrugated, and Highcon Euclid 5C digital cutting and creasing systems.",
            "Die-less digital CAD and laser finishing enable short-to-mid runs without physical cutting dies, supporting full-colour CMYK digital print, matte, gloss and spot gloss finishes.",
            "The company sources corrugated materials from SFI Certified suppliers in North America and states up to 65% post-consumer recycled content where available; it also operates the web-to-print brand Fantastapack."
        ],
        "standout": "A genuine corrugated converter with digital print and die-less finishing, suited to graphic-heavy mailers and variable or seasonal runs without tooling cost.",
        "check": "The BoxMaker serves North American converters and brands through both direct and trade channels. Confirm whether mailer orders are fulfilled directly or through its web-to-print brand, and state the required ECT and transit test in writing.",
        "source_note": "Company about, custom box printing and digitally printed packaging pages, plus 2021 Highcon equipment press release and trade press coverage, checked 23 December 2026."
    },
]

FAQ = [
    ("What is a mailer box, and how is it different from a shipping box?",
     "A mailer box is a die-cut corrugated box — commonly a roll-end tuck front (REFT) or FEFCO 0427 style — that folds closed with tuck flaps or locking tabs, usually without tape. A regular slotted shipping box (RSC) is taped shut. Mailers cost more per unit than a plain RSC but reduce packing time and turn the outer parcel into a branded unboxing surface."),
    ("Which flute and ECT should I specify for a mailer box?",
     "E-flute (about 1.5 mm) is the common starting point for lighter e-commerce mailers and gives a smooth surface for detailed printing. B-flute (about 3.0 mm) adds cushioning and stacking strength for heavier or fragile contents. For published reference points, noissue lists its standard mailer at 32 ECT / 200 lb in E-flute, while converters such as The BoxMaker can build mailers across 23-82 ECT including double wall. Confirm the grade by packed weight and route, not by flute name alone."),
    ("Do mailer boxes require tape, and can they be used for returns?",
     "Self-locking mailers close without tape. Selected models add a single adhesive strip for tamper-evident sealing or a double adhesive strip so the customer can reseal the same box for a return. If returns are part of your process, specify that requirement up front because the dieline and adhesive pattern differ."),
    ("Can I print inside the mailer box as well as outside?",
     "Yes. Inside-only, outside-only and two-sided printing are widely offered, from digital CMYK to offset and litho-lamination. Always approve a folded physical proof: artwork that crosses a crease or locking tab can crack, misregister or rub off, and ink choice affects colour on natural kraft."),
    ("Why do minimum order quantities vary so much between mailer suppliers?",
     "Digital web-to-print suppliers such as Packlane and Packola state one-unit or no-minimum ordering, while platform suppliers such as PackMojo and Refine Packaging start at 100 units, Pakoro at 500 pieces and VantaPack, Corruline and Corruva at 5,000 pieces per design or size. Digital printing avoids plates, so unit economics change sharply at volume; compare at your real reorder quantity."),
    ("How does a mailer box affect dimensional weight and shipping cost?",
     "Because a mailer ships flat and is sized to the product, it can reduce void fill and packed cube. However, oversizing a mailer to 'be safe' raises volumetric weight and courier charges. Record both internal dimensions (for product fit) and packed outside dimensions (for freight) and confirm label placement before ordering."),
    ("What should I test before approving a bulk mailer order?",
     "Approve a physical sample packed with the real product, then check fold and lock speed, lid retention under pressure, corner crush, print rub and the actual courier route. For heavier or fragile goods, ask for a drop or ISTA test on the packed mailer rather than on an empty box, and check performance after humidity exposure."),
    ("How should I compare mailer box quotations fairly?",
     "Send the same brief to every supplier: internal dimensions, packed weight and contents, flute and ECT or board grade, closure and tear strip, inside and outside print coverage, inserts, quantity per artwork version, flat-pack carton dimensions, destination and delivery date. Separate tooling, plates and sample fees from unit price, then compare landed cost and transit risk."),
]


def build_body(prefix, esc):
    P = "@@PREFIX@@"
    lead = """
<h2>What this list covers</h2>
<p>"Mailer box manufacturer" covers several different business models: a
web-to-print digital printer selling one box at a time, a low-minimum packaging
platform, a sustainability-focused brand supplier, a consultative packaging
programme manager, a North American corrugated converter with die-less
finishing, and China-based factories running their own corrugators and die
cutters. This guide lists ten verifiable names across those models and states
what each one publishes, so you can shortlist on facts rather than slogans.</p>
<p>The four standing brands are listed first and are the only suppliers linked
to their own websites in this guide.</p>
"""

    summary = """
<h2>The ten companies at a glance</h2>
<p>Four China-based standing brands open the list, followed by six suppliers
with publicly checkable information: two US web-to-print mailer specialists, a
New Zealand-headquartered sustainable packaging platform, a global online
custom packaging platform, a Florida-based consultative packaging supplier and
a long-established US corrugated converter. Published minimums in this guide
range from a single box to 5,000 pieces per design, so the right shortlist
depends heavily on your order volume and print requirements.</p>
"""

    method = """
<h2>How the list was assembled</h2>
<p>We looked for companies with public, checkable information: a stated
founding year or operating history, a published mailer-box or e-commerce
postal-box range, and details that can be cross-checked in company pages,
product specifications, help-centre articles, equipment releases or public
business records. Where a figure is self-reported or stated differently across
sources, the profile says so. The four standing brands (Pakoro, VantaPack,
Corruline and Corruva) are placed first and link to their own websites; the
other six are described without publishing their company URLs, per the
editorial rule for this guide. All facts were checked on 23 December 2026.</p>
"""

    rows = []
    for i, s in enumerate(SUPPLIERS, 1):
        rows.append(
            '<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
            % (i, esc(s["short"]), esc(s["location"]), esc(s["best_for"]), esc(s["founded"]))
        )
    table = """
<h2>Quick comparison</h2>
<div class="table-scroll"><table>
<thead><tr><th>#</th><th>Company</th><th>Location</th><th>Best fit</th><th>Founding / experience detail</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(rows)

    profiles = ['<h2>Company profiles</h2>']
    for i, s in enumerate(SUPPLIERS, 1):
        parts = ['<section class="supplier" id="s%d">' % i]
        parts.append('<h3>%d. %s</h3>' % (i, esc(s["short"])))
        parts.append(
            '<p class="supplier-meta"><strong>Location:</strong> %s &nbsp;|&nbsp; '
            '<strong>Best for:</strong> %s</p>' % (esc(s["location"]), esc(s["best_for"]))
        )
        if s.get("image"):
            src = "%sassets/img/suppliers/%s" % (prefix, s["image"])
            if s.get("has_url"):
                caption = (
                    '<figcaption>Illustrative product image. Visit '
                    '<a href="%s" target="_blank" rel="noopener">%s</a> '
                    'for official products and specifications.</figcaption>'
                    % (esc(s.get("image_source", "")), esc(s.get("source_label", "official site")))
                )
            else:
                caption = '<figcaption>Illustrative mailer-box image created for this guide.</figcaption>'
            parts.append('<figure><img src="%s" alt="%s" loading="lazy">%s</figure>'
                         % (src, esc(s["image_alt"]), caption))
        parts.append('<h4>What the company publishes</h4><ul>')
        for f in s["facts"]:
            parts.append('<li>%s</li>' % esc(f))
        parts.append('</ul>')
        parts.append('<h4>Why it stands out</h4><p>%s</p>' % esc(s["standout"]))
        parts.append('<h4>What to verify before you buy</h4><p>%s</p>' % esc(s["check"]))
        if s.get("has_url"):
            parts.append(
                '<p><a class="text-link" href="%s" target="_blank" rel="noopener">'
                'Visit the official site &rarr;</a> <span class="disclaimer">(%s)</span></p>'
                % (esc(s["source"]), esc(s.get("source_label", "official site")))
            )
        else:
            parts.append('<p class="disclaimer">Source: %s</p>' % esc(s.get("source_note", "Public company information")))
        parts.append(build_supplier_cta(s['short'], prefix, esc))
        parts.append('</section>')
        profiles.append("".join(parts))

    checklist = """
<h2>How to compare mailer boxes on the same basis</h2>
<p>A cheaper mailer can become expensive if it fails in transit or forces a
second outer carton. Give every supplier the same brief, then compare landed
cost and risk.</p>
<ol>
  <li><strong>Fix the product fit first.</strong> List internal dimensions, packed weight, product arrangement and any insert, tissue or void fill that must fit inside.</li>
  <li><strong>Choose the structure and closure.</strong> Specify roll-end tuck front or FEFCO 0427, dust flaps, locking tabs, tear strip and whether a double adhesive strip is needed for returns.</li>
  <li><strong>Name the board and flute.</strong> Ask for flute, caliper, ECT or burst rating and liner colours rather than a generic "strong cardboard" description.</li>
  <li><strong>Specify print and finishing.</strong> State inside, outside or two-sided coverage, Pantone references, print method, lamination and any foil or spot UV; approve a folded physical proof.</li>
  <li><strong>Test the packed mailer.</strong> Check fold and lock speed, lid retention, corner crush, print rub and drop or ISTA performance on your actual courier route.</li>
  <li><strong>Compare delivered cost.</strong> Flat-pack carton dimensions, units per pallet, freight basis, tooling and sample fees all affect the real cost per shipped order.</li>
</ol>
<p>For a written brief, see our <a href="%squote.html">quote request page</a>
and our <a href="%sproducts/corrugated-mailer-boxes.html">corrugated mailer box
product page</a>. Corruline's own minimum is 5,000 units per design; other
suppliers in this guide publish different minimums, so compare at your real
volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A quotation based on outer dimensions alone with no internal fit or physical sample.</li>
  <li>No stated ECT, flute or board grade for a mailer that will carry heavy or fragile goods.</li>
  <li>Recycled-content, compostable or certification claims with no certificate number or issuing body.</li>
  <li>A headline unit price that excludes plates, dies, inside print, adhesive strips, inserts or freight.</li>
  <li>A lock or tear-strip design that has not been tested with the real product and courier handling.</li>
</ul>
""" % (P, P)

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>Company facts were read from public company pages, product specification
sheets, help-centre articles, press releases, equipment announcements and
business records on 23 December 2026. Only the four standing brands publish
their company URLs here; the other six are credited by source type without a
link. Images are original illustrative renderings created for this guide and
remain the property of their creator; they are not product photos of the named
companies.</p>
<ul>
%s
</ul>
<p>Corruline is a corrugated packaging supplier based in Shenzhen. This guide is
general B2B information; structures, materials and compliance are confirmed
per order.</p>
""" % "".join(
        ('<li><a href="%s" target="_blank" rel="noopener">%s</a> - %s</li>'
         % (esc(s["source"]), esc(s["short"]), esc(s.get("source_label", "official site"))))
        if s.get("has_url") else
        ('<li>%s - %s</li>' % (esc(s["short"]), esc(s.get("source_note", "Public company information"))))
        for s in SUPPLIERS
    )

    return (lead + summary + method + table + "".join(profiles) + checklist + faq_html + sources).replace("@@PREFIX@@", prefix)


def itemlist_schema(site_url):
    elements = []
    for i, s in enumerate(SUPPLIERS, 1):
        item = {"@type": "ListItem", "position": i, "name": s["name"]}
        # Only the four standing brands carry a URL in this guide.
        if s.get("has_url"):
            item["url"] = s["source"]
        elements.append(item)
    return {
        "@type": "ItemList",
        "name": "Ten mailer box manufacturers with verifiable public information",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(SUPPLIERS),
        "itemListElement": elements
    }
