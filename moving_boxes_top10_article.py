# -*- coding: utf-8 -*-
"""Top 10 Moving Box Companies — article module for CORRULINE.COM.

Ten moving-box suppliers with verifiable public information. Four standing
brands (Pakoro, VantaPack, Corruline, Corruva) link to their own websites;
the other six are described from public company sources WITHOUT publishing
their company URLs, per the editorial rule for this guide.

Image note: every image is an original illustrative rendering of a
moving-box scene, created for this guide to show the packaging category.
The four standing brands use article-only image files (mbsp-*.webp) so this
guide's imagery can change without affecting other Top 10 articles.
"""

from supplier_cta import build_supplier_cta

# has_url=True ONLY for the four standing brands. The six researched companies
# deliberately carry no source/image_source/company URL in this guide.
SUPPLIERS = [
    {
        "name": "U-Haul International (U-Haul Holding Company)",
        "short": "U-Haul",
        "location": "Phoenix, Arizona, USA",
        "founded": "1945",
        "best_for": "Moving and storage boxes, packing supplies and room-based moving kits",
        "image": "mb-uhual.webp",
        "image_alt": "Orange moving truck loaded with stacked kraft corrugated moving boxes and a hand truck",
        "has_url": False,
        "facts": [
            "U-Haul was founded in 1945 by L.S. and Anna Mary Carty Shoen in Ridgefield, Washington, and has been headquartered in Phoenix, Arizona since 1967. It is a publicly traded company (NYSE: UHAL).",
            "The company reports more than 25,000 rental locations across all 50 US states and 10 Canadian provinces, and a fleet of roughly 207,600 trucks, 136,500 trailers and 43,200 towing devices.",
            "Its published moving-box range uses standard corrugated sizes: Small (16-3/8 x 12-5/8 x 12-5/8 in), Medium (18-1/8 x 18 x 16 in), Large (18 x 18 x 24 in) and Extra-Large (24 x 18 x 24 in), plus a Book Box.",
            "U-Haul states its Large Moving Box holds up to 65 lb and is rated 32 ECT or 200 lb burst. It sells room-based kits — a 35-piece apartment kit and a 66-piece kit for one-to-two bedrooms — and dish/glass saver kits.",
            "Packing supplies published alongside the boxes include stretch wrap, furniture pads, packing paper, mattress bags, bubble cushion and tape, with free in-store pickup and an interactive packing planner."
        ],
        "standout": "The largest DIY moving network in North America, with box sizes, kit counts and pickup locations published in detail — a useful benchmark for what a complete moving-box range looks like.",
        "check": "Rental-location counts, fleet sizes and revenue are company figures that change year to year; confirm the latest investor release before citing them. Box prices and free-shipping thresholds vary by season and region.",
        "source_note": "Public company filings and published moving-supplies catalogue, checked 21 December 2026."
    },
    {
        "name": "Uline, Inc.",
        "short": "Uline",
        "location": "Pleasant Prairie, Wisconsin, USA",
        "founded": "1980",
        "best_for": "Packing and storage boxes, deluxe moving boxes and a published box-strength guide",
        "image": "mb-uline.webp",
        "image_alt": "A set of small, medium and large kraft moving boxes with tape and bubble wrap laid out on a floor",
        "has_url": False,
        "facts": [
            "Uline was founded in 1980 by Liz and Richard Uihlein from their home basement in Lake Forest, Illinois. Its first product was the H-101 carton sizer, still sold today. It is now headquartered in Pleasant Prairie, Wisconsin.",
            "The company is a privately held, family-owned distributor of shipping, packaging and industrial supplies, with a catalogue of more than 900 pages and tens of thousands of in-stock products.",
            "Its packing and storage boxes are 200 lb test corrugated C-flute, in sizes from Small (16 x 12 x 12 in, 1.5 cu ft) to X-Large (24 x 24 x 18 in, 6.0 cu ft), plus a 15 x 12 x 10 in storage file box.",
            "The Deluxe Moving Box line uses tabs that hold the flaps down for hands-free packing and a preprinted write-on panel, in 200 lb test grades and the same core size range.",
            "Uline publishes a strength guide: 32 ECT single-wall is recommended to about 30 lb, 200 lb test single-wall to about 40 lb, and 275 lb double-wall to about 80 lb, and states its medium packing box (S-4456) meets ASTM D5118."
        ],
        "standout": "A buyer-facing strength guide that explains 200 lb test versus ECT in plain terms, backed by a very large in-stock box range — useful when you need to match a box grade to a real load.",
        "check": "Uline is private and does not disclose audited revenue; figures in the press are estimates. Prices are per bundle and change with quantity breaks and freight class.",
        "source_note": "Company history page, published catalogue and product specifications, checked 21 December 2026."
    },
    {
        "name": "The Boxery",
        "short": "The Boxery",
        "location": "New York / New Jersey, USA",
        "founded": "1998",
        "best_for": "Online-only corrugated boxes, moving boxes and packing supplies",
        "image": "mb-boxery.webp",
        "image_alt": "Hands sealing the flaps of a filled kraft moving box with packing tape and a tape dispenser",
        "has_url": False,
        "facts": [
            "The Boxery is an online-only packaging supplier with listings that trace the business to 1998 and more than 25 years in operation. Public listings place its base in the New York / New Jersey area with additional warehouses in Nevada and Pennsylvania.",
            "The company states a catalogue of more than 1,000 box sizes and thousands of packaging products, sourced from manufacturers and shipped from multiple US warehouses.",
            "Its corrugated range includes standard shipping boxes, moving boxes, heavy double- and triple-wall boxes, tall and long boxes, cube boxes, side-loaders and flat mailers.",
            "Packing supplies sold alongside boxes include tape, stretch wrap, bubble roll, packing peanuts, kraft paper, mailing tubes and poly bags, plus an in-house LUX label.",
            "It offers custom box printing and logo printing on boxes, tape and labels, flat-rate freight on large orders and same-day dispatch on many in-stock items."
        ],
        "standout": "A broad online catalogue with custom print and multiple fulfilment warehouses — a benchmark for buyers who want moving boxes and all the consumables on one order.",
        "check": "Several unrelated US and Australian trading names use 'The Boxery' or 'Boxes To Go'; confirm the exact legal entity, state and founding year before relying on any one figure.",
        "source_note": "Public company listings and trade press coverage, checked 21 December 2026."
    },
    {
        "name": "UsedCardboardBoxes (UCBEnvironmental)",
        "short": "UsedCardboardBoxes",
        "location": "Los Angeles, California, USA",
        "founded": "2006",
        "best_for": "Reused moving-box kits and closed-loop box recovery",
        "image": "mb-ucb.webp",
        "image_alt": "Neatly stacked wall of flattened and assembled used kraft corrugated boxes in a clean warehouse",
        "has_url": False,
        "facts": [
            "Founder Marty Metro started Boomerang Boxes in 2002 and relaunched the business in 2006 as UsedCardboardBoxes.com; it is now part of the UCBEnvironmental group of reuse and waste-reduction companies.",
            "The company buys flattened used boxes by the truckload from large manufacturers before they reach a recycler, sorts them through a nationwide distribution network, and resells them for moving and storage.",
            "Its moving kits assemble used boxes in mixed sizes with tape, packing paper and scissors; a typical kit ships nationwide in two to three days.",
            "Trade coverage reports that the company pays roughly the recycler rate plus 20-30% for used boxes and resells a used box for about USD 0.80-0.90 against more than USD 1 for a new one.",
            "The group also handles bulk used gaylord totes and shipping boxes by the truckload and offers closed-loop return of boxes to original vendors for customers such as food and retail brands."
        ],
        "standout": "The reuse-led model: a moving-box supplier built on recovering and reselling boxes rather than making new ones — a relevant reference for any sustainability-led packaging programme.",
        "check": "Headcount, revenue and the number of distribution points are from profiles and trade press and change over time. Used-box grading and size consistency vary by batch; confirm condition before specifying.",
        "source_note": "Company 'How It Works' description, founder profiles and trade press, checked 21 December 2026."
    },
    {
        "name": "The New Haven Companies (New Haven Moving Equipment)",
        "short": "New Haven",
        "location": "Fredericksburg, Virginia, USA",
        "founded": "1911",
        "best_for": "Moving boxes, specialty cartons and reusable moving crates",
        "image": "mb-newhaven.webp",
        "image_alt": "Stacks of plain kraft corrugated moving boxes of assorted sizes in a residential room with packing paper",
        "has_url": False,
        "facts": [
            "The New Haven Companies traces its start to 1911, when David H. Levine opened the first store in New Haven, Connecticut. The family business describes more than a century of service to the moving industry.",
            "Company listings place the headquarters in Fredericksburg, Virginia, with around 17 locations across the United States and a workforce in the low hundreds.",
            "Its product range covers corrugated moving boxes and specialty household cartons — wardrobe, TV, mirror and mattress boxes — alongside furniture moving pads and dollies.",
            "New Haven sells and rents ECRATES, a patented reusable moving crate that the company describes as HIPAA-approved, used in moving, healthcare, museum and commercial relocation work.",
            "The catalogue also lists packing tape, stretch wrap, bubble roll, newsprint, cargo straps, ramps and floor protection, serving movers, storage, trucking, military and entertainment customers."
        ],
        "standout": "One of the oldest names in the category, combining corrugated moving boxes with reusable crates and moving equipment — useful when a move needs both boxes and handling gear.",
        "check": "HQ is listed as Virginia in current listings while some directories still show Illinois; confirm the legal entity and current address. Reusable-crate claims and patents should be checked against document numbers.",
        "source_note": "Company history, product catalogue and professional listings, checked 21 December 2026."
    },
    {
        "name": "Half Price Boxes",
        "short": "Half Price Boxes",
        "location": "Humble, Texas, USA",
        "founded": "2004",
        "best_for": "Discount moving boxes, moving kits and specialty cartons",
        "image": "mb-halfprice.webp",
        "image_alt": "Heavy-duty double-wall kraft moving carton with reinforced handles packed with books",
        "has_url": False,
        "facts": [
            "Half Price Boxes opened its first store on 12 July 2004 in The Woodlands, Texas, and lists a corporate office in Humble, Texas.",
            "The company operates around 13 locations across Texas and Oklahoma, covering Houston, Austin, San Antonio and surrounding suburbs, with local next-day delivery in Houston.",
            "Its published range includes moving boxes and kits, TV boxes, wardrobe boxes, dish boxes with inserts, file and lock boxes, plus guitar, lamp, mirror and picture shipping boxes.",
            "It also lists corrugated die-cut boxes and mailers, stock cartons, heavy-duty double-wall shipping boxes, kraft and poly mailers, bubble and foam rolls, and packing tape by the roll or case.",
            "The company states more than 200 different shipping boxes and supplies, a 100% buy-back policy on unused boxes, and shredding at selected locations."
        ],
        "standout": "A wide specialty-box range plus a buy-back policy on unused boxes — a practical example of a moving-box retailer reducing waste at the local level.",
        "check": "Store counts and the buy-back policy are company statements and can change by location. Directory revenue estimates for private firms are low-confidence; do not rely on them.",
        "source_note": "Company about page, store locator and published product categories, checked 21 December 2026."
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Printed moving cartons and packing boxes at a 500-piece minimum",
        "image": "mbsp-pakoro.webp",
        "image_alt": "Corrugated dish-and-glass moving box with internal cardboard dividers holding wrapped plates and cups",
        "has_url": True,
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons and paper bags, which can serve as printed moving cartons and packing boxes.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum and in-house offset printing suit a short run of printed moving cartons or custom packing boxes.",
        "check": "Pakoro publishes carton and folding-box capability, not moving-box products. Confirm structure, board grade and divider layout in writing, and ask who certifies any direct-contact claim.",
        "source": "https://pakoro.com/company/",
        "image_source": "https://pakoro.com/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Export-grade moving cartons with published tolerances and drop testing",
        "image": "mbsp-vantapack.webp",
        "image_alt": "Corrugated TV moving carton with foam corner protectors and a cardboard insert holding a flat-screen",
        "has_url": True,
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry: published machine widths, tolerances and drop-test protocols let a buyer specify a moving carton that survives a real transit route.",
        "check": "VantaPack publishes corrugated shipping packaging, not moving-box retail products. Ask for ISTA reports tied to your pack-out and route, and confirm whether it can supply fitted dividers or only the outer carton.",
        "source": "https://vantapack.com/capabilities/",
        "image_source": "https://vantapack.com/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Founded in 2008",
        "best_for": "Specification-led moving cartons, mailers and protective inserts",
        "image": "mbsp-corruline.webp",
        "image_alt": "Tall corrugated wardrobe moving box with a hanging rail and clothes inside beside standard kraft boxes",
        "has_url": True,
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. Moving cartons, dividers and protective inserts can be put on one written spec with the board grade named.",
        "check": "Corruline does not publish finished moving-box products. Ask for the legal entity and certificate numbers if your buyer requires them, and confirm insert layout against a physical sample.",
        "source": "https://corruline.com/about.html",
        "image_source": "https://corruline.com/",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk export cartons and mailers for high-volume moving-box programmes",
        "image": "mbsp-corruva.webp",
        "image_alt": "Stacks of corrugated moving boxes neatly arranged on a dolly in a self-storage aisle",
        "has_url": True,
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons."
        ],
        "standout": "A bulk-order proposition with in-house board production and structural cartons, suited to a moving-box brand that needs large quantities of export shippers.",
        "check": "Corruva publishes corrugated cartons, not branded moving-box retail lines. Confirm the exact flute and burst rating for your load, and ask for a physical sample before a volume run.",
        "source": "https://corruva.com/",
        "image_source": "https://corruva.com/",
        "source_label": "Official company page"
    },
]

FAQ = [
    ("What is a moving box made of?",
     "Most moving boxes are single-wall corrugated board, rated either by edge crush test (ECT) or burst strength (lb test). A common moving carton is 32 ECT or 200 lb test; heavier loads use 275 lb double-wall. The rating tells you stacking or bursting strength, not a guaranteed weight limit."),
    ("What moving box sizes should I expect?",
     "A typical range runs from a small 16 x 12 x 12 in book box to a large 24 x 18 x 24 in carton, with medium 18 x 18 x 16 in and large 18 x 18 x 24 in sizes in between. Specialty boxes include wardrobe, TV, mirror, mattress and dish-pack cartons with dividers."),
    ("How strong does a moving box need to be?",
     "Match the grade to the load and the journey. Published guidelines put 32 ECT single-wall around 30 lb for shipping, 200 lb test single-wall around 40 lb, and 275 lb double-wall around 80 lb. For stacking in storage, ask for ECT and compression data at your stack height."),
    ("Are reusable or used moving boxes a real option?",
     "Yes. Reuse specialists collect flattened boxes from manufacturers and resell sorted, graded boxes in mixed sizes, often with a lower unit cost than new cartons. Condition and size consistency vary by batch, so confirm grading before you specify them."),
    ("What should a moving-box kit include?",
     "A complete kit mixes carton sizes with the consumables that make packing work: packing tape, packing paper, bubble or cushion wrap, mattress bags and a marker. Room-based kits (studio, apartment, multi-bedroom) are a simple way to match box counts to a property."),
    ("Can I get moving boxes printed with my brand?",
     "Yes. Corrugated producers can print boxes in flexo or offset, add a write-on panel or handle die-cuts, and build custom inserts. Minimum quantities differ sharply: short-run printers may start at a few hundred pieces, while large factories commonly quote 5,000 per design."),
    ("How do I compare prices from different moving-box companies?",
     "Normalise the brief first: exact inside dimensions, board grade, wall, print colours, dividers or inserts, kit contents, and delivered quantity. Then compare landed cost per usable box, including freight, because moving boxes are bulky and freight can dominate."),
    ("When should I insist on a physical sample?",
     "Always test a sample before a volume order if the box carries fragile, heavy or oddly shaped items. Check internal fit, closure, handle strength and a packed drop test. A specification on paper cannot replace a packed trial."),
]


def build_body(prefix, esc):
    P = "@@PREFIX@@"
    lead = """
<h2>What this list covers</h2>
<p>"Moving box company" can mean three different businesses: a self-move rental
network that sells boxes and supplies, a packaging distributor with a large
catalogue of stock cartons, or a corrugated factory that makes the boxes behind
a moving brand. This guide lists ten verifiable names across those categories
and explains what each one publishes, so you can shortlist on facts rather than
on advertising.</p>
<p>Read the strength notes carefully. A moving carton is a corrugated box first;
the label "moving box" is a use case, not a separate material standard.</p>
"""

    summary = """
<h2>The ten companies at a glance</h2>
<p>Six are moving-box retailers, distributors or reuse specialists; four are
China-based corrugated suppliers who make the cartons, mailers and inserts that
moving-box brands ship in. Nine of the ten publish a box-strength rating or a
size system you can compare directly.</p>
"""

    method = """
<h2>How the list was assembled</h2>
<p>We looked for companies with public, checkable information: a stated founding
year, a published box-size or product range, and facts that can be cross-checked
in company pages, filings, catalogues or trade press. Where a figure is
self-reported or an estimate, the profile says so. Four standing brands
(Pakoro, VantaPack, Corruline and Corruva) link to their own websites; the other
six are described without publishing their company URLs, per the editorial rule
for this guide. All facts were checked on 21 December 2026.</p>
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
                caption = '<figcaption>Illustrative moving-box image created for this guide.</figcaption>'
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
<h2>How to compare moving boxes on the same basis</h2>
<p>A cheaper box is not always cheaper. Give every supplier the same brief,
then compare landed cost and risk.</p>
<ol>
  <li><strong>Fix the dimensions.</strong> List inside length x width x height for each box you need, not just small / medium / large.</li>
  <li><strong>Name the grade.</strong> Ask for ECT or burst rating, wall (single or double), flute and liner weights. Relate the grade to the actual load and stack height.</li>
  <li><strong>Specify the inserts.</strong> For dishes, glasses, TVs and mirrors, request a divider, partition or foam-corner drawing and confirm headspace.</li>
  <li><strong>Define the kit.</strong> If you are buying a kit, list the box count by size and the consumables included — tape, paper, bubble wrap, bags and marker.</li>
  <li><strong>Confirm reuse grading.</strong> For used boxes, agree what condition is acceptable, how sizes are mixed and what the return or buy-back terms are.</li>
  <li><strong>Check delivery.</strong> Moving boxes are bulky. Compare delivered cost, lead time, pickup options and any freight or liftgate charges at your real quantity.</li>
</ol>
<p>For a written brief, see our <a href="%squote.html">quote request page</a>.
Corruline's own minimum is 5,000 units per design; other suppliers in this guide
publish different minimums, so compare at your real volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A box quoted without a grade — no ECT, burst rating, wall or flute named.</li>
  <li>A "65 lb" or similar claim with no test basis or pack-out description behind it.</li>
  <li>A used-box kit sold as new, or mixed-size boxes with no grading standard.</li>
  <li>A very low unit price that excludes tape, inserts, freight or liftgate at your quantity.</li>
  <li>Revenue, capacity or famous-customer claims with no number, date or source to check them against.</li>
</ul>
""" % P

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>Company facts were read from public company pages, filings, catalogues and
trade press on 21 December 2026. Only the four standing brands publish their
company URLs here; the other six are credited by source type without a link.
Images are original illustrative renderings created for this guide and remain
the property of their creator; they are not product photos of the named
companies.</p>
<ul>
%s
</ul>
<p>Corruline is a corrugated packaging supplier based in Shenzhen. This guide is
general B2B information; box grades, dimensions and compliance are confirmed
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
        "name": "Ten moving box companies with verifiable public information",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(SUPPLIERS),
        "itemListElement": elements
    }
