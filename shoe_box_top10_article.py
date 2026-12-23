# -*- coding: utf-8 -*-
"""Top 10 Shoe Box Manufacturers — article module for CORRULINE.COM.

Ten shoe box and footwear packaging suppliers with verifiable public information.
The four standing brands (Pakoro, VantaPack, Corruline, Corruva) are placed FIRST
and are the only entries that link to their own websites. The other six are
described from public company sources WITHOUT publishing their company URLs,
per the editorial rule for this guide.

Image note: every image is an original illustrative rendering of a shoe-box
scene, created for this guide. The four standing brands use article-only image
files (sbxsp-*.webp) so this guide's imagery can change without affecting other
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
        "best_for": "Printed retail and rigid shoe boxes at a 500-piece minimum",
        "image": "sbxsp-pakoro.webp",
        "image_alt": "Printed kraft shoe box with a ribbon pull tab and an open lid revealing fitted compartment inserts",
        "has_url": True,
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons and rigid-style presentation boxes, which can be built as lid-and-base, drawer or mailer shoe boxes.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum with in-house offset printing suits a short run of branded sneaker or dress-shoe boxes and a multi-size footwear range.",
        "check": "Pakoro publishes general carton and folding-box capability, not a standard shoe-box SKU list. Confirm internal dimensions per shoe size, board or flute, lid style, tissue or inserts and print colours in writing.",
        "source": "https://pakoro.com/company/",
        "image_source": "https://pakoro.com/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Export-grade corrugated shoe shippers with published tolerances and drop testing",
        "image": "sbxsp-vantapack.webp",
        "image_alt": "Export-grade corrugated shoe box with reinforced corners and a blank shipping label, lid open showing an inner compartment",
        "has_url": True,
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry: published machine widths, tolerances and drop-test protocols let a buyer specify a shoe shipper that survives the e-commerce parcel route without an outer carton.",
        "check": "VantaPack publishes corrugated shipping packaging rather than finished retail shoe boxes. Ask for ISTA reports tied to your shoe weight and route, and confirm whether the box needs a separate mailer or can ship as a one-piece box.",
        "source": "https://vantapack.com/capabilities/",
        "image_source": "https://vantapack.com/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Founded in 2008",
        "best_for": "Specification-led shoe boxes, mailers and protective inserts",
        "image": "sbxsp-corruline.webp",
        "image_alt": "Kraft corrugated shoe box with an open lid and internal dividers beside a blank specification sheet and a pencil",
        "has_url": True,
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. Shoe box dimensions, flute, mailer construction and protective inserts can be put on one written spec.",
        "check": "Corruline does not publish finished shoe-box products. Ask for the legal entity and certificate numbers if your buyer requires them, and confirm fit with the actual pair of shoes before a volume run.",
        "source": "https://corruline.com/about.html",
        "image_source": "https://corruline.com/",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk export shoe boxes and master cartons for high-volume footwear programs",
        "image": "sbxsp-corruva.webp",
        "image_alt": "Pallet of uniform kraft corrugated shoe boxes shrink-wrapped and ready for export shipment",
        "has_url": True,
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons that can be built as shoe boxes and footwear master cartons."
        ],
        "standout": "A bulk-order proposition with in-house board production, suited to a footwear brand that needs matching shoe boxes and export master cartons at volume.",
        "check": "Corruva publishes corrugated cartons, not branded footwear retail lines. Confirm the exact flute, burst rating, lid fit and insert design against a physical sample before a volume run.",
        "source": "https://corruva.com/",
        "image_source": "https://corruva.com/",
        "source_label": "Official company page"
    },
    {
        "name": "Packhelp SA",
        "short": "Packhelp",
        "location": "Warsaw, Poland (European Union)",
        "founded": "2015",
        "best_for": "Two-piece corrugated shoe boxes with published FEFCO styles, sizes and a 1,500-piece minimum",
        "image": "sbx-packhelp.webp",
        "image_alt": "Two-piece kraft corrugated shoe boxes with shallow and deep lids arranged on a clean studio table",
        "has_url": False,
        "facts": [
            "Packhelp was founded in 2015 and is headquartered at Kolejowa 5/7, 01-217 Warsaw, Poland; its help centre states that products for EU customers are manufactured in the EU, almost all in Poland.",
            "Its dedicated Custom Shoe Box page specifies two-piece corrugated boxes in E-flute, 360-380 gsm, made from 90% recycled content, in natural kraft or standard white.",
            "Two lid styles are published: FEFCO 300 (shallow lid) and FEFCO 306 (deeper lid covering the sides), both glued at all four corners; five standard outside sizes are listed, from 250 x 120 x 90 mm to 350 x 200 x 120 mm.",
            "The published minimum for custom shoe boxes is 1,500 pieces. Printing is offset or 4-colour flexographic in CMYK or Pantone, with optional matt, gloss, UV or spot varnish lamination and hot stamping on offset orders.",
            "The company offers a sample pack of up to 5 boxes with the sample fee refunded on the first order."
        ],
        "standout": "The clearest published shoe-box specification in this guide: FEFCO style numbers, flute, grammage, five exact sizes and the 1,500-piece minimum are all on one product page.",
        "check": "The five listed sizes are outside dimensions and cover flats, heels and sneakers rather than tall boots. Confirm internal clearance with tissue, shoe bags or inserts, and check whether offset finishing is needed for your artwork.",
        "source_note": "Company custom shoe box product page, specifications and FAQ, company Impressum and help centre, checked 22 December 2026."
    },
    {
        "name": "Fantastapack",
        "short": "Fantastapack",
        "location": "Seattle, Washington and Lowell, Arkansas, USA",
        "founded": "2015",
        "best_for": "Short-run digitally printed corrugated shoe boxes with no minimum order",
        "image": "sbx-fantastapack.webp",
        "image_alt": "Digitally printed full-colour corrugated shoe box with a separate lid on a clean white studio background",
        "has_url": False,
        "facts": [
            "Fantastapack was launched in 2015 by The BoxMaker as a web-to-pack supplier of digitally printed custom corrugated boxes, and produces 100% of orders in-house at its two US facilities in Seattle, WA and Lowell, AR.",
            "It runs HP PageWide C500 digital presses with water-based inks and states no minimum order requirement for digital production; a 5-business-day rush turnaround is offered for orders of 5 or more boxes, with samples in 3-5 business days.",
            "Corrugated stock is sourced from SFI Certified suppliers in North America, contains approximately 30% to 50% recycled material and is described as 100% curbside recyclable; HP's water-based inks hold UL ECOLOGO certification.",
            "Published finishes include PurePrint Premium, PurePrint Matte, and white-outside/kraft-inside or kraft-outside/white-inside combinations, supporting full-colour shoe box graphics without printing plates.",
            "The company is listed among US-made digitally printed corrugated shoe box suppliers in footwear packaging sourcing guides."
        ],
        "standout": "Digital printing removes plate and tooling cost, making it practical to test a sneaker launch or a seasonal colourway in small quantities before committing to an offset run.",
        "check": 'No minimum order applies to digital production, but unit economics change sharply at volume. Confirm box style, board grade, exact dimensions and whether "no minimum" applies to the specific shoe-box structure you need.',
        "source_note": "Company manufacturing, about and sustainability pages, plus third-party footwear packaging sourcing guides, checked 22 December 2026."
    },
    {
        "name": "Accurate Box Company",
        "short": "Accurate Box Company",
        "location": "Paterson, New Jersey, USA",
        "founded": "1944",
        "best_for": "High-graphic litho-laminated corrugated shoe boxes for North American programs",
        "image": "sbx-accuratebox.webp",
        "image_alt": "High-graphic litho-laminated corrugated shoe box with a full-colour printed lid in a clean studio setting",
        "has_url": False,
        "facts": [
            "Accurate Box Company was founded in 1944 by Henry Hirsh in Newark, New Jersey as a folding carton maker, moved to Paterson in 1983, and is now a fourth-generation, women-owned manufacturer of litho-laminated corrugated packaging.",
            "It was an early US adopter of litho-lamination, installing one of the first Asitrade in-line corrugator/laminators, and phased out folding cartons in 1995 to focus on litho-laminated corrugated.",
            "Its 400,000 sq ft Paterson facility runs seven-colour offset presses plus UV coating in a single pass, with a reported 99.95% customer acceptance rate; ISO 9001 certification for design and manufacture was obtained in 1999.",
            "The company states all boxes are sustainability-sourced, 100% recyclable and printed with eco-friendly inks, with rooftop solar supplying about 20% of its power needs.",
            "It is listed in footwear packaging sourcing guides for litho-laminated corrugated shoe box programs and larger North American runs, serving club store, e-commerce and quick-service restaurant customers."
        ],
        "standout": "Litho-lamination combines offset print quality with a corrugated substrate — useful for retail shoe boxes that need crisp brand graphics plus stacking strength.",
        "check": "Accurate Box is a broad corrugated converter rather than a shoe-box-only specialist. Confirm the exact structure, board grade, print registration tolerance and minimum run for your footwear program.",
        "source_note": "Company history, anniversary releases and press coverage of its Paterson operations, plus third-party shoe box sourcing guides, checked 22 December 2026."
    },
    {
        "name": "Arka",
        "short": "Arka",
        "location": "San Francisco, California, USA",
        "founded": "2015",
        "best_for": "Sustainable mailer and shipping-oriented shoe boxes for direct-to-consumer brands",
        "image": "sbx-arka.webp",
        "image_alt": "Kraft corrugated mailer-style shoe box with a tuck flap and minimal printed design on a light desk",
        "has_url": False,
        "facts": [
            "Arka was founded in 2015 and is headquartered at 1 Bluxome Street, San Francisco, California; it provides custom packaging across mailer boxes, shipping boxes and product boxes.",
            "Its products are made from sustainable materials and offered in multiple sizes and designs, serving e-commerce and direct-to-consumer brands.",
            "Footwear packaging sourcing guides list Arka specifically for e-commerce and shipping-oriented shoe boxes aimed at growing DTC brands.",
            "The company holds multiple patents and operates as a packaging procurement and custom-box supplier for small and mid-sized brands."
        ],
        "standout": "A DTC-oriented angle: mailer and shipping boxes sized for footwear that can go straight into the parcel stream without a second outer carton.",
        "check": "Arka's public shoe-box detail is less specification-heavy than Packhelp's. Ask for internal dimensions, flute or board strength, closure type and recycle content, and run a packed transit test with your actual shoe and parcel route.",
        "source_note": "Company profile and funding records, plus third-party footwear packaging sourcing guides, checked 22 December 2026."
    },
    {
        "name": "NEWSTEP Packaging",
        "short": "NEWSTEP",
        "location": "China - export-oriented custom packaging manufacturer",
        "founded": "1997 (company states 'Since 1997')",
        "best_for": "Rigid, foldable and corrugated shoe boxes with a published 2,000-piece MOQ",
        "image": "sbx-newstep.webp",
        "image_alt": "Deluxe grey folding shoe box and a black corrugated shoe box arranged on a clean light studio surface",
        "has_url": False,
        "facts": [
            "NEWSTEP states it has produced custom luxury packaging since 1997 and lists FSC Certification, FSSC 22000 Food Safety, EcoVadis Rating, Sedex Membership and an LVMH Social Audit on its shoe box page.",
            "Its dedicated shoe box range covers sneakers, dress shoes, heels and other footwear in rigid, foldable and corrugated structures, with custom sizes, materials, printing and premium finishes.",
            "Published shoe box styles include foldable rigid boxes, lid-and-base boxes, drawer boxes, flip-top boxes, cylinder and round boxes, and mailer boxes.",
            "The stated MOQ for custom shoe boxes is 2,000 pieces per design, with Pantone colour matching, foil stamping, embossing, debossing, spot UV and soft-touch lamination available.",
            "The company also supplies coordinated shoe-packaging components such as paper bags, dust bags, tissue paper, ribbons and hang tags."
        ],
        "standout": "A wide structure range under one roof, plus coordinated bags and tissue for brands that want consistent footwear presentation across every touchpoint.",
        "check": "The 1997 date and certification list are self-published on the company site. Request certificate numbers and audit dates, and confirm which structures ship flat versus assembled and how that affects freight.",
        "source_note": "Company custom shoe boxes product page, shoe box FAQ and certification statements, checked 22 December 2026."
    },
    {
        "name": "Alya Packaging",
        "short": "Alya Packaging",
        "location": "Istanbul, Turkey (export brand serving Europe and the UK)",
        "founded": "1988",
        "best_for": "Luxury rigid and folding presentation boxes for export footwear brands",
        "image": "sbx-alyapackaging.webp",
        "image_alt": "Elegant rigid presentation shoe box with a magnetic lid open to show fitted compartments on a studio surface",
        "has_url": False,
        "facts": [
            "Alya Packaging began with a small print shop in Istanbul in 1988 and operates an 8,000 m2 manufacturing facility in Turkey, exporting bespoke printed packaging to more than 40 countries.",
            "Its published monthly capacity includes 20 million folding boxes and 500,000 rigid boxes, alongside paper bags, postal boxes and printed tissue paper.",
            "Products are made to order with spot UV, embossing and lamination, and the company provides in-house graphic design support and prototypes or samples where required.",
            "It is listed among luxury rigid shoe box manufacturers for premium footwear packaging and supplies white-label packaging to resellers and agencies.",
            "The company states it uses ethically sourced materials, offers recyclable paper options and handles both small and large runs with international door-to-door delivery."
        ],
        "standout": "A Turkey-based export manufacturer with published rigid and folding-box capacity, useful for European footwear brands seeking an alternative to Far East lead times.",
        "check": "Alya publishes general luxury packaging capacity rather than a shoe-box size chart. Confirm the exact rigid or folding construction, board thickness, minimum quantity and delivered lead time to your market.",
        "source_note": "Company About and product pages, plus third-party luxury shoe box manufacturer listings, checked 22 December 2026."
    },
]

FAQ = [
    ("What is the difference between a retail shoe box and a shoe shipping box?",
     "A retail shoe box is built for shelf presentation and usually uses a two-piece lid-and-base or hinged paperboard or rigid-board construction. A shoe shipping box is built to survive parcel or master-carton transit, often using E-flute or B-flute corrugated board and a self-locking mailer or one-piece 'one box' design. Some suppliers make both; confirm which one your quote covers."),
    ("Which board and flute should I specify for a shoe box?",
     "Folding paperboard and rigid greyboard suit retail presentation and lighter shoes, while corrugated E-flute (about 1.5 mm) suits mailers and lighter sneakers and B-flute (about 3 mm) handles heavier boots or longer parcel routes. Give the supplier the shoe weight, size range and distribution route rather than asking generically for 'strong cardboard'."),
    ("Why do internal dimensions matter more than shoe size?",
     "Two pairs in the same labelled size can differ in outsole width, midsole thickness, heel height or boot shaft. Tissue paper, shoe bags, toe supports and inserts also take space. Always specify internal dimensions and approve a physical sample packed with the actual shoe, not just a dieline."),
    ("What is litho-lamination, and when is it worth paying for?",
     "Litho-lamination bonds a high-resolution offset-printed sheet to corrugated board, giving near-litho graphics with corrugated strength. It suits retail shoe boxes and club-store or display programs with larger runs. For short runs, digital printing avoids plate and tooling cost."),
    ("What minimum order quantity should I expect for custom shoe boxes?",
     "Published minimums in this guide range from 1,500 pieces at Packhelp and 2,000 pieces per design at NEWSTEP to 5,000 pieces per design at VantaPack, Corruline and Corruva. Fantastapack states no minimum for digital production. Because shoe boxes come in multiple sizes, ask for the minimum per design and per size."),
    ("How do I protect shoes during e-commerce shipping?",
     "Match the box to the shoe weight and route, then control movement inside with tissue paper, paperboard dividers, toe supports or moulded-fibre inserts. For a one-piece shipping shoe box, ask for drop and vibration testing on the packed pair, not on an empty box."),
    ("Which sustainability claims should I ask a shoe box supplier to substantiate?",
     "Ask for recycled-content percentages, chain-of-custody certificates such as FSC, and clarification of any coating or lamination that could affect recyclability. A claim such as 'eco-friendly' is not enough; request the certificate number and the exact board or paper specification for your SKU."),
    ("How should I compare shoe box quotations fairly?",
     "Send the same brief to every supplier: shoe type and size range, internal dimensions, box structure, board grade and flute, print colours and finishes, inserts, quantity per size, master-carton and pallet plan, destination and delivery date. Compare landed cost per packed pair and test a physical sample before approving volume production."),
]


def build_body(prefix, esc):
    P = "@@PREFIX@@"
    lead = """
<h2>What this list covers</h2>
<p>"Shoe box manufacturer" can mean several different businesses: a converter of
corrugated footwear mailers, a printer of two-piece retail shoe boxes, a maker of
rigid presentation boxes for luxury footwear, or an export factory supplying
matched shoe boxes and master cartons. This guide lists ten verifiable names
across those categories and explains what each one publishes, so you can
shortlist on facts rather than on advertising.</p>
<p>The four standing brands are listed first and are the only suppliers linked
to their own websites in this guide.</p>
"""

    summary = """
<h2>The ten companies at a glance</h2>
<p>Four China-based standing brands open the list, followed by six suppliers with
publicly checkable information: a European online-configured corrugated box
specialist, two US corrugated converters, a US DTC packaging supplier, a
China-based luxury and corrugated packaging exporter and a Turkey-based luxury
printed packaging manufacturer. Five of the ten publish a minimum, a standard
size, a flute or a certification you can compare directly.</p>
"""

    method = """
<h2>How the list was assembled</h2>
<p>We looked for companies with public, checkable information: a stated founding
year or experience record, a published shoe box or footwear packaging range,
and facts that can be cross-checked in company pages, product specifications,
registrations or public business records. Where a figure is self-reported or
differs between pages, the profile says so. The four standing brands (Pakoro,
VantaPack, Corruline and Corruva) are placed first and link to their own
websites; the other six are described without publishing their company URLs,
per the editorial rule for this guide. All facts were checked on 22 December 2026.</p>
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
                caption = '<figcaption>Illustrative shoe-box image created for this guide.</figcaption>'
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
<h2>How to compare shoe boxes on the same basis</h2>
<p>A cheaper box is not always cheaper. Give every supplier the same brief,
then compare landed cost and risk.</p>
<ol>
  <li><strong>Fix the footwear range.</strong> List every style and size that needs a box, with the actual shoe weight and any tissue, dust bag or insert that must fit inside.</li>
  <li><strong>Choose retail, shipping, or one box for both.</strong> Decide whether you need a two-piece presentation box, a self-locking mailer, or a single corrugated 'one box' that serves as both retail box and parcel shipper.</li>
  <li><strong>Name the board and flute.</strong> Ask for substrate type, thickness or flute, lid fit tolerance and recycled content rather than a generic 'high-quality cardboard' description.</li>
  <li><strong>Specify print and finishing.</strong> State colour mode, Pantone references, print method, lamination and any foil, emboss or spot UV; approve physical swatches before volume production.</li>
  <li><strong>Test the packed pair.</strong> Check fit, stacking, compression and drop performance with the real shoes, tissue and inserts on your actual delivery route.</li>
  <li><strong>Confirm delivery.</strong> Shoe boxes are bulky and come in many sizes. Compare delivered cost, lead time, units per pallet and carton count at your real volume.</li>
</ol>
<p>For a written brief, see our <a href="%squote.html">quote request page</a>.
Corruline's own minimum is 5,000 units per design; other suppliers in this guide
publish different minimums, so compare at your real volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A quotation based on shoe size alone with no internal dimensions or physical sample.</li>
  <li>No distinction between a retail presentation box and a parcel-rated shipping box.</li>
  <li>Recycled-content or certification claims with no certificate number or issuing body.</li>
  <li>A minimum quoted per design when your range has eight shoe sizes, without clarifying per-size minimums.</li>
  <li>A headline unit price that excludes lids, inserts, printing plates, tooling, freight or master cartons.</li>
</ul>
""" % P

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>Company facts were read from public company pages, product specification sheets,
business records and industry sourcing guides on 22 December 2026. Only the
four standing brands publish their company URLs here; the other six are credited
by source type without a link. Images are original illustrative renderings created
for this guide and remain the property of their creator; they are not product
photos of the named companies.</p>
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
        "name": "Ten shoe box manufacturers with verifiable public information",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(SUPPLIERS),
        "itemListElement": elements
    }
