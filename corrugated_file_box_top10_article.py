# -*- coding: utf-8 -*-
"""Top 10 Corrugated File Box Manufacturers — article module for CORRULINE.COM.

Ten corrugated file / archive box suppliers with verifiable public information.
Four standing brands (Pakoro, VantaPack, Corruline, Corruva) link to their own
websites; the other six are described from public company sources WITHOUT
publishing their company URLs, per the editorial rule for this guide.

Image note: every image is an original illustrative rendering of a corrugated
file-box scene, created for this guide to show the packaging category. The four
standing brands use article-only image files (cfsp-*.webp) so this guide's
imagery can change without affecting other Top 10 articles.
"""

from supplier_cta import build_supplier_cta

# has_url=True ONLY for the four standing brands. The six researched companies
# deliberately carry no source/image_source/company URL in this guide.
SUPPLIERS = [
    {
        "name": "Fellowes Brands (Bankers Box)",
        "short": "Fellowes",
        "location": "Itasca, Illinois, USA",
        "founded": "1917",
        "best_for": "Bankers Box corrugated record storage boxes, 450-850 lb stacking strength",
        "image": "cf-fellowes.webp",
        "image_alt": "Stacked kraft corrugated file boxes with attached lids and hand holes in an office archive room",
        "has_url": False,
        "facts": [
            "Fellowes traces the Bankers Box brand to 1917, when Harry Fellowes bought Walter Nickel's Liberty Record Storage Box idea for USD 121 and registered The Bankers Box Company. Fellowes describes itself as a fourth-generation family business and is headquartered in Itasca, Illinois.",
            "The Bankers Box Stor/File range uses a standard 10 x 12 x 15 in internal size for Letter and Legal files. The basic 00703 is rated 450 lb stacking strength with double ends, single sides and a double bottom; a FastFold version is rated 550 lb.",
            "Heavier lines include the 24 in legal box (10 x 15 x 24 in) rated 700 lb and the R-Kive heavy-duty box rated 800-850 lb with triple end walls and double sides. A drawer system and a 100% recycled series extend the range.",
            "Corrugated board made up roughly 98% of the original product and remains the core material; boxes are 100% recyclable, printed with water-based inks, and the mainstream line states 60% recycled content.",
            "Fellowes publishes stacking-strength ratings per series and generally recommends stacking three to four layers of the same product; the rating is a uniformly distributed load figure, not a guaranteed safe working load."
        ],
        "standout": "The reference brand for the category: a century-old corrugated file box line with published stacking ratings, a de facto 10 x 12 x 15 in size standard and a fast-fold range.",
        "check": "Stacking ratings are not directly comparable across brands because test methods and internal versus external dimensions differ. Confirm the internal size, wall construction and recycled content on the exact SKU you intend to buy.",
        "source_note": "Company heritage page, corporate contact page and published Stor/File product specifications, checked 21 December 2026."
    },
    {
        "name": "Smead Manufacturing Company",
        "short": "Smead",
        "location": "Hastings, Minnesota, USA",
        "founded": "1906",
        "best_for": "Expanding file boxes and record-storage organizers for letter and legal files",
        "image": "cf-smead.webp",
        "image_alt": "Expandable accordion file boxes and heavy board file organizers arranged on a clean office desk",
        "has_url": False,
        "facts": [
            "Smead was founded in 1906 by Charles Smead after his Bandless File invention and was family-owned for about 119 years. In June 2025 it was acquired by TOPS Products, an Atlas Holdings company, and is now headquartered in Hastings, Minnesota.",
            "The company is best known for file folders, hanging files and record-management supplies; its file-box line is built around expanding, heavy-board organizers rather than the standard corrugated shipping-style archive carton.",
            "A 19-pocket expanding file box in legal size measures about 15 x 10 x 5 in with 7/8 in pocket expansion and is stated to hold more than 1,400 letter or legal sheets. It uses reinforced poly edges, a flap and snap closure and a handle.",
            "The TUFF accordion range comes in 12- and 21-pocket versions in letter and legal sizes, uses redrope-style tear-resistant stock, is SFI-certified and made in the USA with 30% recycled content.",
            "Smead also makes a flip-top file box about 10 x 3.7 x 13 in with a metal label holder and FSC-certified materials, plus a polypropylene file box for buyers who do not need a corrugated carton."
        ],
        "standout": "A filing-systems specialist whose expanding boxes carry far more sheets per unit than a fixed-size archive carton — useful when a document set stays active rather than going into long-term storage.",
        "check": "Most Smead file boxes are heavy board, redrope stock or polypropylene, not corrugated shipping cartons. Confirm the material and wall construction before treating them as corrugated file boxes, and note the 2025 change of ownership.",
        "source_note": "Company history and acquisition announcement, product catalogue and published pocket dimensions, checked 21 December 2026."
    },
    {
        "name": "Staples, Inc.",
        "short": "Staples",
        "location": "Framingham, Massachusetts, USA",
        "founded": "1986",
        "best_for": "Own-brand corrugated file boxes from 350 lb basic duty to 1,500 lb triple wall",
        "image": "cf-staples.webp",
        "image_alt": "White and kraft corrugated letter file boxes with lift-off lids and hand holes arranged on a shelf",
        "has_url": False,
        "facts": [
            "Staples opened its first office-supply superstore in Brighton, Massachusetts on 1 May 1986. It is headquartered in Framingham, Massachusetts and has been owned by Sycamore Partners since 2017.",
            "Its own-brand corrugated file boxes span a basic-duty 10 x 12 x 15 in box rated 350 lb with EZ-fold assembly and a lift-off lid, to a medium-duty box rated 550 lb with 100% recycled content and five-high stacking.",
            "A long-format medium-duty letter box is about 10.75 x 13 x 25.12 in and rated 500 lb. A heavy-duty 10 x 12 x 15 in box uses interlocking lid flaps and is rated 725 lb.",
            "The top of the range is a triple-wall heavy-duty box about 10.5 x 13.12 x 16.62 in rated 1,500 lb, sold 12 per case. A string-and-button legal box is rated 750-850 lb.",
            "Staples states 60% recycled content for most of its own-brand boxes and sells Bankers Box products alongside them, so buyers can compare an own-brand rating against a named brand on the same shelf."
        ],
        "standout": "The widest published strength ladder among office retailers — 350, 500, 550, 725 and 1,500 lb — which makes it easy to match a box grade to a storage load and stack height.",
        "check": "Retail ratings are manufacturer claims and testing methods differ. A triple-wall carton priced per case may be poor value if you store short, light files; buy to the load rather than to the highest number.",
        "source_note": "Published own-brand product specifications and retailer catalogue listings, checked 21 December 2026."
    },
    {
        "name": "Office Depot (The ODP Corporation)",
        "short": "Office Depot",
        "location": "Boca Raton, Florida, USA",
        "founded": "1986",
        "best_for": "Standard and medium-duty corrugated storage boxes with lift-off lids and built-in handles",
        "image": "cf-officedepot.webp",
        "image_alt": "Kraft corrugated archive boxes with built-in hand holes and lids stacked in a tidy storage room",
        "has_url": False,
        "facts": [
            "Office Depot was incorporated in Delaware in 1986 and opened its first store in Fort Lauderdale, Florida on 9 October 1986. The parent, The ODP Corporation, is headquartered in Boca Raton, Florida and operates Office Depot, OfficeMax and the Veyer distribution business.",
            "Its standard-duty corrugated storage box is about 15 x 12 x 10 in in Letter and Legal formats, with a lift-off lid, built-in handle and 60% recycled content, sold in 12- or 15-packs.",
            "A standard-duty listing tested to 350 lb stacking is sized 10 x 12 x 15 in. The medium-duty range uses quick-set-up construction, SFI-certified board and 60% recycled content, typically 12 per case.",
            "Quick-set-up variants cover a 24 x 12 x 10 in letter box and a 24 x 15 x 10 in legal box, including a string-and-button lid version for files that are opened often.",
            "Office Depot also sells Bankers Box products, and some own-brand boxes are manufactured by Fellowes, so the same physical carton can appear under more than one label."
        ],
        "standout": "A broad, quick-assembly storage-box range with transparent pack counts and recycled-content figures, plus Bankers Box alongside it for side-by-side comparison.",
        "check": "ODP was taken private by Atlas Holdings in late 2025, so ownership and catalogue details may change. Confirm whether a box is own-brand or made by Fellowes before assuming the two listings are identical.",
        "source_note": "SEC 10-K filing, published product specifications and retailer catalogue listings, checked 21 December 2026."
    },
    {
        "name": "W. W. Grainger, Inc.",
        "short": "Grainger",
        "location": "Lake Forest, Illinois, USA",
        "founded": "1927",
        "best_for": "Industrial supply of branded file boxes with published SKU-level stacking ratings",
        "image": "cf-grainger.webp",
        "image_alt": "Industrial supply shelf holding labeled kraft corrugated file boxes beside packing tape and inventory tags",
        "has_url": False,
        "facts": [
            "William Wallace Grainger founded the business in Chicago in 1927 as a motor mail-order supplier and incorporated W. W. Grainger, Inc. in 1928. It is listed on the NYSE as GWW and headquartered in Lake Forest, Illinois.",
            "Grainger is a maintenance, repair and operations distributor rather than a box manufacturer. It sells file boxes under a File Folders & Boxes category, mostly from Bankers Box, Fellowes and an approved-vendor house brand.",
            "Listed SKUs include a Bankers Box Stor/File 10 x 12 x 15 in box rated 450 lb, a 100% recycled version rated 550 lb and an R-Kive box rated 850 lb, typically 12 per pack.",
            "A long 10 x 12 x 24 in string-and-button box is listed at 750 lb and a 10 x 15 x 24 in legal version at 550 lb. A Fellowes heavy-duty box is listed at 800 lb and a kraft approved-vendor box at 350 lb.",
            "Grainger publishes item numbers, dimensions, pack counts and recycled-content notes for each SKU, and serves business buyers through roughly 331 branches, 34 distribution facilities and its website."
        ],
        "standout": "A business-to-business channel that puts SKU-level ratings and certification notes next to each file box — useful for facilities teams standardising a storage carton across sites.",
        "check": "Grainger does not manufacture the boxes it lists. Model numbers and brands change with supplier agreements, so confirm the exact brand and current SKU before writing a specification around one item number.",
        "source_note": "Company history and public filings, published catalogue SKU specifications, checked 21 December 2026."
    },
    {
        "name": "Menasha Corporation",
        "short": "Menasha",
        "location": "Neenah, Wisconsin, USA",
        "founded": "1849",
        "best_for": "Custom corrugated containers, displays and PlastiCorr for high-volume packaging programs",
        "image": "cf-menasha.webp",
        "image_alt": "Modern corrugated box production line with stacked custom shipping cartons and printed display units",
        "has_url": False,
        "facts": [
            "Menasha Corporation began with a wooden pail factory in Menasha, Wisconsin in 1849 and entered the corrugated box business in 1927. It is a privately held, family-owned company headquartered in Neenah, Wisconsin.",
            "The group operates about 110 locations across North America and Europe with more than 7,500 employees and roughly USD 3 billion in annual sales, through Menasha Packaging Company and ORBIS Corporation.",
            "Menasha Packaging produces retail merchandising packaging and displays, corrugated packaging and shipping containers, folding cartons, and pack-out and fulfilment services.",
            "Its corrugated capability covers custom regular slotted containers from micro RSC to large cases, up to three-colour flexo printing, precision die-cutting and fanfold packaging for long products such as furniture parts and aluminium profiles.",
            "PlastiCorr is a reusable plastic alternative to fibre corrugated that runs on existing packaging equipment. Menasha does not publish a standard 10 x 12 x 15 in archive-box SKU; its cartons are made to customer specification."
        ],
        "standout": "A custom corrugated converter rather than an office-box seller — relevant when a file-box program needs printed cartons, display outer cases or a reusable transport solution at scale.",
        "check": "There is no off-the-shelf Menasha archive box to compare on a retail shelf. Treat it as a custom-manufacturing benchmark, and ask directly about minimum volume, print capability and structural design support.",
        "source_note": "Company mission and history pages, published capability descriptions, checked 21 December 2026."
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Printed file boxes and archive cartons at a 500-piece minimum",
        "image": "cfsp-pakoro.webp",
        "image_alt": "Printed kraft corrugated file box with a custom logo and internal document dividers on a studio background",
        "has_url": True,
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons and paper bags, which can be built as printed file boxes and archive cartons with dividers.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum with in-house offset printing suits a short run of branded file boxes or a trial archive-carton program.",
        "check": "Pakoro publishes carton and folding-box capability, not a standard file-box SKU. Confirm internal size, wall construction, lid style and divider layout in writing, and ask who certifies any recycled-content claim.",
        "source": "https://pakoro.com/company/",
        "image_source": "https://pakoro.com/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Export-grade file cartons with published tolerances and drop testing",
        "image": "cfsp-vantapack.webp",
        "image_alt": "Export corrugated archive carton with reinforced corners and a printed classification label in a warehouse",
        "has_url": True,
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry: published machine widths, tolerances and drop-test protocols let a buyer specify a file carton that survives a real export route.",
        "check": "VantaPack publishes corrugated shipping packaging, not archive-box retail products. Ask for ISTA reports tied to your pack-out and route, and confirm whether it can supply fitted dividers or only the outer carton.",
        "source": "https://vantapack.com/capabilities/",
        "image_source": "https://vantapack.com/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Founded in 2008",
        "best_for": "Specification-led file boxes, mailers and protective inserts",
        "image": "cfsp-corruline.webp",
        "image_alt": "Kraft corrugated file box with a lift-off lid and document dividers beside a written specification sheet",
        "has_url": True,
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. File boxes, dividers and protective inserts can be put on one written spec with the board grade named.",
        "check": "Corruline does not publish finished archive-box products. Ask for the legal entity and certificate numbers if your buyer requires them, and confirm divider layout against a physical sample.",
        "source": "https://corruline.com/about.html",
        "image_source": "https://corruline.com/",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk export file cartons and mailers for high-volume archive programs",
        "image": "cfsp-corruva.webp",
        "image_alt": "Pallet of uniform kraft corrugated file boxes shrink-wrapped and ready for export shipment",
        "has_url": True,
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons."
        ],
        "standout": "A bulk-order proposition with in-house board production and structural cartons, suited to an archive-brand program that needs large quantities of export shippers.",
        "check": "Corruva publishes corrugated cartons, not branded file-box retail lines. Confirm the exact flute and burst rating for your load, and ask for a physical sample before a volume run.",
        "source": "https://corruva.com/",
        "image_source": "https://corruva.com/",
        "source_label": "Official company page"
    },
]

FAQ = [
    ("What size is a standard corrugated file box?",
     "The de facto office standard is about 15 in deep x 12 in wide x 10 in high internally, sized to hold both Letter and Legal files standing upright. A longer 24 in deep version holds two rows of files. Confirm whether a listing quotes internal or external dimensions, because the carton wall adds roughly half an inch on each side."),
    ("What does the stacking strength rating on a file box mean?",
     "It is a compression figure, usually a uniformly distributed load under controlled test conditions, not a guaranteed safe working load. Basic boxes are around 350-450 lb, medium duty 500-700 lb, heavy duty 725-850 lb and triple-wall boxes can reach 1,500 lb. Match the grade to the weight of the files and the number of boxes you will stack."),
    ("Is a file box the same as an archive box?",
     "In practice the terms overlap. File box often means a carton for active documents with a lift-off lid or string-and-button closure, while archive box is used for long-term storage. Both are usually single-wall corrugated board; records-retention buyers may ask for triple-wall, a lid, hand holes and a label panel."),
    ("How many layers of file boxes can I stack?",
     "Follow the manufacturer's stated limit. Many brands recommend three to four layers of the same product, while heavy-duty lines may allow five. Stacking capacity falls if boxes are misaligned, stored in humidity or loaded unevenly, so keep like sizes together and do not mix grades in one stack."),
    ("What board construction should I look for?",
     "Basic cartons use double end walls, single side walls and a double bottom. Better grades add a third end wall, a second side wall or a double wall of corrugated board. Ask for the edge crush test or burst rating, the flute and the liner weights, not just a marketing duty label."),
    ("Can I get file boxes printed with my company branding?",
     "Yes. Flexo and offset printing can add a logo, label panel, internal divider and custom size. Minimums differ sharply: short-run printers may start at a few hundred pieces, while large factories commonly quote 5,000 per design or size. Confirm whether the print is one, two or full colour before comparing prices."),
    ("How do I compare file-box suppliers fairly?",
     "Fix the brief first: internal dimensions, board grade and wall, lid style, hand holes, dividers, print colours, recycled content and delivered quantity. Then compare landed cost per usable box and ask each supplier for a physical sample, because published ratings use different test methods."),
    ("When should I insist on a physical sample?",
     "Always test a sample before a volume order if the boxes will carry heavy files, be stacked high or go through export shipping. Check internal fit, lid engagement, handle strength, edge crush and a packed drop test. A written specification cannot replace a packed trial."),
]


def build_body(prefix, esc):
    P = "@@PREFIX@@"
    lead = """
<h2>What this list covers</h2>
<p>"Corrugated file box manufacturer" can mean four different businesses: a
brand owner that designs a standard archive carton, an office retailer selling
its own-brand boxes, an industrial distributor listing branded SKUs, or a
corrugated factory that makes cartons to a customer's specification. This guide
lists ten verifiable names across those categories and explains what each one
publishes, so you can shortlist on facts rather than on advertising.</p>
<p>Read the strength notes carefully. A file box is a corrugated box first; the
rating printed on the lid is a compression figure, not a guaranteed safe load.</p>
"""

    summary = """
<h2>The ten companies at a glance</h2>
<p>Six are file-box brand owners, office retailers, distributors or custom
converters; four are China-based corrugated suppliers who make the cartons,
mailers and dividers that file-box brands ship in. Eight of the ten publish a
size system or a strength rating you can compare directly.</p>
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
                caption = '<figcaption>Illustrative file-box image created for this guide.</figcaption>'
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
<h2>How to compare corrugated file boxes on the same basis</h2>
<p>A cheaper box is not always cheaper. Give every supplier the same brief,
then compare landed cost and risk.</p>
<ol>
  <li><strong>Fix the internal size.</strong> State inside length x width x height for both Letter and Legal files, and ask whether quoted dimensions are internal or external.</li>
  <li><strong>Name the grade.</strong> Ask for ECT or burst rating, wall construction, flute and liner weights. Relate the grade to the file weight and the stack height you actually need.</li>
  <li><strong>Specify the closure.</strong> Choose between a lift-off lid, attached lid, string-and-button or interlocking flaps, and confirm how the lid engages after repeated opening.</li>
  <li><strong>Add the useful details.</strong> Hand holes, label panels, internal dividers and a write-on panel cost little but decide whether a box works in daily use.</li>
  <li><strong>Check recycled content.</strong> Ask for the total and post-consumer percentages and who certifies them, not just a "recyclable" claim.</li>
  <li><strong>Confirm delivery.</strong> File boxes are bulky. Compare delivered cost, lead time, pack count per case and any freight charges at your real quantity.</li>
</ol>
<p>For a written brief, see our <a href="%squote.html">quote request page</a>.
Corruline's own minimum is 5,000 units per design; other suppliers in this guide
publish different minimums, so compare at your real volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A box quoted with a duty label but no ECT, burst rating, wall or flute named.</li>
  <li>A stacking number with no test basis, internal dimensions or stack-height guidance behind it.</li>
  <li>Internal and external dimensions mixed in the same comparison table.</li>
  <li>A very low unit price that excludes lids, dividers, freight or liftgate at your quantity.</li>
  <li>Recycled-content or certification claims with no percentage, certificate number or date to check them against.</li>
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
        "name": "Ten corrugated file box manufacturers with verifiable public information",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(SUPPLIERS),
        "itemListElement": elements
    }
