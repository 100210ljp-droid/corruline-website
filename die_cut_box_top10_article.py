# -*- coding: utf-8 -*-
"""Top 10 Die Cut Box Manufacturers — article module for CORRULINE.COM.

Ten die-cut box and corrugated converting suppliers with verifiable public
information. The four standing brands (Pakoro, VantaPack, Corruline, Corruva)
are placed FIRST and are the only entries that link to their own websites. The
other six are described from public company sources WITHOUT publishing their
company URLs, per the editorial rule for this guide.

Image note: every image is an original illustrative rendering of a die-cut box
scene, created for this guide. Article-only file prefixes (dcbsp-*.webp and
dcb-*.webp) keep this guide's imagery independent of other Top 10 articles.
"""

from supplier_cta import build_supplier_cta

# Short, supplier-specific one-liners for this guide only.
PITCHES = {
    "Pakoro": "Need a die-cut box with offset print and a 500-piece minimum? Corruline quotes to your dieline.",
    "VantaPack": "Want tight die-cut tolerances and ISTA validation? Corruline specs board, crease and fit in writing.",
    "Corruline": "Have a dieline or product sample? Send Corruline the sizes and board grade for a factory quote.",
    "Corruva": "Rolling out a repeating die-cut carton program? Corruline prices bulk runs to your drawing.",
    "Boxes 4 Products": "Need a window or litho-laminated die-cut carton? Corruline quotes the structure and print together.",
    "Green Bay Packaging": "Sourcing integrated board-to-box supply? Corruline quotes die-cut corrugated to your spec.",
    "Garthwest": "After die-cut postal or shelf-ready boxes? Corruline builds self-locking formats to your size.",
    "Caps Cases": "Need crash-lock or divided die-cut cartons? Corruline quotes the pack-out and board grade.",
    "Janbox": "Using FEFCO die-cut constructions? Corruline matches your dieline and 3/5-ply board spec.",
    "Great Little Box Company": "Developing a windowed die-cut carton? Corruline quotes structural samples before production.",
}

# Standing brands are listed FIRST (positions 1-4) and carry has_url=True.
# The six researched companies deliberately carry no company URL here.
SUPPLIERS = [
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Offset-printed die-cut boxes with a published 500-piece minimum",
        "image": "dcbsp-pakoro.webp",
        "image_alt": "Open self-locking die-cut corrugated mailer box in natural kraft with geometric interior print and precision locking tabs",
        "has_url": True,
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors and exports to 30+ countries.",
            "Listed equipment includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range covers printed cardboard boxes, corrugated mailers, folding cartons and rigid-style presentation boxes, so a die-cut retail carton can be matched to its shipping outer.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum plus in-house offset printing and automatic die-cutting makes it practical to validate a printed dieline before scaling.",
        "check": "Pakoro publishes general carton capability rather than a standard dieline library. Confirm crease direction, window patching, lock retention and folded artwork on a physical sample.",
        "source": "https://pakoro.com/company/",
        "image_source": "https://pakoro.com/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Precision die-cut export cartons with published tolerances and ISTA testing",
        "image": "dcbsp-vantapack.webp",
        "image_alt": "Flat die-cut corrugated board blank with cut slots and score lines beside an assembled self-locking kraft shipping box",
        "has_url": True,
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry for die-cut work: published machine widths, dimensional tolerances and an active die library let a buyer specify fit and repeatability rather than hope for them.",
        "check": "Confirm whether your structure needs a flat-bed steel-rule die or a rotary die, and request an ISTA report on the packed product rather than on an empty carton.",
        "source": "https://vantapack.com/capabilities/",
        "image_source": "https://vantapack.com/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Founded in 2008",
        "best_for": "Specification-led die-cut boxes with fitted inserts, partitions and inside print",
        "image": "dcbsp-corruline.webp",
        "image_alt": "Open die-cut corrugated box with a fitted corrugated insert and divider partitions beside a steel ruler and blank specification sheet",
        "has_url": True,
        "facts": [
            "Corruline was founded in 2008 in Shenzhen, China, and focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, multi-depth boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow: dieline, flute, lock style, inside print and fitted corrugated inserts can all be resolved on one written spec and one physical sample.",
        "check": "Corruline does not publish a stock dieline catalogue. Ask for the legal entity and certificate numbers if your buyer requires them, and confirm crease and lock performance with the real product before volume production.",
        "source": "https://corruline.com/about.html",
        "image_source": "https://corruline.com/",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk-run die-cut cartons built to a buyer's dieline with in-house board production",
        "image": "dcbsp-corruva.webp",
        "image_alt": "Uniform stack of folded flat die-cut corrugated cartons on a wooden export pallet with one top carton opened to show hand holes and locking structure",
        "has_url": True,
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons that can be built to a buyer's dieline."
        ],
        "standout": "A bulk-order proposition with in-house board production and rotary die-cutting, suited to a repeating programme where a buyer already owns an approved dieline.",
        "check": "Confirm the exact flute, ECT, die-cut tolerance, crease quality and packed transit test on a physical sample before releasing a volume order.",
        "source": "https://corruva.com/",
        "image_source": "https://corruva.com/",
        "source_label": "Official company page"
    },
    {
        "name": "Boxes 4 Products",
        "short": "Boxes 4 Products",
        "location": "United States (US manufacturing facility)",
        "founded": "30+ years of production (exact founding year not stated on the pages checked)",
        "best_for": "US-made litho-laminated and custom die-cut retail boxes with low minimums",
        "image": "dcb-boxes4products.webp",
        "image_alt": "Custom die-cut corrugated retail box with a rectangular display window and teal and cream geometric litho-laminated print",
        "has_url": False,
        "facts": [
            "The company describes itself as a minority-owned, second-generation custom box manufacturer and label supplier producing custom product boxes for US brands for more than 30 years.",
            "Its facility is stated at 255,000 square feet, with litho, offset, digital and flexo printing in-house plus design, pre-press and manufacturing.",
            "Capabilities explicitly include custom die cuts, inserts and closures, alongside box styles such as RSC, straight tuck, six-sided, front and side rollover, PDQ trays, club-store trays, gable top with auto bottom and catering trays.",
            "Litho-lamination combines high-resolution lithographic print with corrugated board for shelf presentation; its sites list G7 Master Colorspace Qualified Facility, FSC and Sustainable Forestry Initiative marks.",
            "The company states low minimum order quantities and a 7-10 business day lead time, with no stock templates and structural design customised to product weight and shipping method."
        ],
        "standout": "Unusual breadth of die-cut structures under one US roof — from folding cartons to six-sided cartons and PDQ trays — with litho-lamination for retail-grade graphics.",
        "check": "Low minimums and short lead times suit launches, but confirm the board grade, ECT and packed drop performance separately for heavy or long-route shipments, and verify current capacity before a seasonal peak.",
        "source_note": "Company homepage, style of boxes and capabilities pages, and certification listings, checked 25 December 2026."
    },
    {
        "name": "Green Bay Packaging",
        "short": "Green Bay Packaging",
        "location": "Green Bay, Wisconsin, USA (41 facilities across 16 states)",
        "founded": "1933",
        "best_for": "Vertically integrated containerboard-to-die-cut corrugated supply at national scale",
        "image": "dcb-greenbay.webp",
        "image_alt": "Heavy-duty double-wall die-cut corrugated shipping box with integrated hand holes and an internal grid divider",
        "has_url": False,
        "facts": [
            "Founded in 1933 and headquartered in Green Bay, Wisconsin, Green Bay Packaging is a family-owned, vertically integrated manufacturer employing over 4,600 team members across 41 facilities in 16 states.",
            "Its operations include corrugated container plants, a folding carton facility, recycled and virgin containerboard mills, pressure-sensitive label roll stock plants, timberlands, a paper slitting operation and a sawmill.",
            "Equipment and capacity investments include a new PM 4 paper machine with Voith OnQuality QCS, a twin-box slitter that doubles flexo folder-gluer output for small-to-medium boxes, and a 270,000 sq ft Germantown, Wisconsin plant with a 6+1 colour RDC press and litho-laminator.",
            "The integrated mill-to-box model gives control over containerboard quality and supply for corrugated shipping containers, retail packaging and die-cut structures.",
            "The company won the 2022 Wisconsin Manufacturers & Commerce Manufacturer of the Year grand award."
        ],
        "standout": "Owning containerboard mills as well as converting plants makes it a strong fit for high-volume, specification-consistent die-cut programmes that need mill-to-box traceability.",
        "check": "A large multi-plant network means equipment and die-cut tolerances can vary by site. Confirm which plant will produce your order, the specific dieline, and the board grade at that facility.",
        "source_note": "Voith 2023 PM 4 press release, BW Papersystems 2024 twin-box slitter milestone, 2024 Germantown expansion trade report, 2022 WMC award coverage and company background, checked 25 December 2026."
    },
    {
        "name": "Garthwest",
        "short": "Garthwest",
        "location": "Hull, East Yorkshire, United Kingdom",
        "founded": "1964",
        "best_for": "UK-made die-cut packaging, self-seal postal boxes and shelf-ready packaging",
        "image": "dcb-garthwest.webp",
        "image_alt": "Self-seal die-cut corrugated postal box beside a shelf-ready corrugated tray with a die-cut front display lip",
        "has_url": False,
        "facts": [
            "Garthwest was founded in 1964 in Hull, Yorkshire, and remains an independent, family-owned UK manufacturer with in-house design, production and distribution.",
            "Company materials state it produces over 1.5 million boxes per week, supplying conventional, die-cut and shelf-ready cardboard packaging, self-seal postal boxes, performance packaging and POS displays.",
            "It lists BRCGS, Sedex and FSC certification, with FSC-certified corrugated packaging (FSC C161010) available at no additional cost on request; raw papers include virgin Kraft and recycled Testliner.",
            "Its stated sectors include retail and FMCG, health and beauty, e-commerce and subscription, food and drink, pharmaceuticals, electronics and automotive.",
            "A consultative design service and fast UK turnarounds are positioned as alternatives to offshore sourcing."
        ],
        "standout": "A genuinely independent UK die-cut converter combining transit boxes, self-seal postal formats and shelf-ready trays with BRCGS and FSC documentation.",
        "check": "UK onshore production suits shorter lead times and local replenishment. Confirm die-cut tolerances, ECT and palletised stack performance for long or humid storage, and check whether FSC and BRCGS apply to your specific product.",
        "source_note": "Company homepage, packaging solutions and sustainability pages, plus its onshore manufacturing blog and supplier profiles, checked 25 December 2026."
    },
    {
        "name": "Caps Cases",
        "short": "Caps Cases",
        "location": "Newmarket, Glasgow and Northampton, United Kingdom",
        "founded": "1982",
        "best_for": "Multi-site UK die-cutting, crash-lock bases and trade production",
        "image": "dcb-capscases.webp",
        "image_alt": "Two die-cut crash-lock base corrugated cartons, one folded and one flat showing auto-lock tabs, beside interlocking divider grids",
        "has_url": False,
        "facts": [
            "Caps Cases was established in Newmarket in 1982, starting in a 5,000 sq ft unit with six employees making pads and divisions; it is now a family-run, multi-site UK corrugated manufacturer with facilities in Newmarket, Baillieston (Glasgow) and Northampton.",
            "Its published history records a first semi-automatic die cutter in 1997, a 3-colour stand-alone print machine and rotary die cutter in 2008, a digital printer and Zund high-speed CAD system in 2016, and a new high-speed die cutter plus 5-colour casemaker in 2018.",
            "In 2000 the company patented the Klikstor archive box design; it later became the UK's largest supplier of large-format crash-lock or pop-up boxes according to its company timeline.",
            "Certifications listed in public directories include FSC Chain of Custody, ISO 9001:2015, ISO 14001:2015 and BRCGS for Packaging Materials, alongside Sedex membership and a carbon-neutral business commitment.",
            "Trade services include finishing printed die-cut blanks, gluing and taping, returnable packaging, assembled divisions and quick-erect e-commerce formats."
        ],
        "standout": "Deep die-cutting and crash-lock expertise backed by documented machinery investment across three UK sites, plus a trade service for converters and distributors.",
        "check": "Confirm which site holds your dieline and runs your repeat orders, and request the current certificate numbers for FSC, ISO and BRCGS rather than relying on directory summaries.",
        "source_note": "Company timeline and trade services pages, plus third-party business directory certification listings, checked 25 December 2026."
    },
    {
        "name": "Janbox",
        "short": "Janbox",
        "location": "Poland",
        "founded": "2002",
        "best_for": "European FEFCO-standard die-cut corrugated and punched paperboard boxes",
        "image": "dcb-janbox.webp",
        "image_alt": "European FEFCO-style die-cut corrugated boxes in rectangular and hexagonal shapes with crisp tuck flaps",
        "has_url": False,
        "facts": [
            "Janbox states it has specialised since 2002 in manufacturing corrugated board and paperboard boxes, including custom die-cut boxes made with punching equipment.",
            "Its product range covers 3- and 5-layer corrugated boxes, stapled or glued, made in accordance with the FEFCO international classification, alongside die-cut boxes in complex shapes and non-standard dimensions.",
            "The company offers box design services based on customer specifications and describes its raw materials as ecological and fully recyclable.",
            "Its customer portfolio is stated to include large industrial companies as well as individual buyers, with made-to-order dimensions and requirements."
        ],
        "standout": "A straightforward European FEFCO-based option for non-standard die-cut constructions and punched paperboard boxes without the scale of a multinational group.",
        "check": "The public English-language pages give limited detail on ECT grades, tolerances and certifications. Request written board specifications, die-cut tolerance and any FSC or food-contact documentation before ordering.",
        "source_note": "Company English-language homepage and die-cut boxes description, checked 25 December 2026."
    },
    {
        "name": "Great Little Box Company",
        "short": "Great Little Box Company",
        "location": "Richmond, British Columbia and Edmonton, Alberta, Canada",
        "founded": "1982",
        "best_for": "Structural-design-led die-cut cartons and custom displays with award-winning print quality",
        "image": "dcb-glbc.webp",
        "image_alt": "Precision die-cut folding carton with a hexagonal display window beside a matching corrugated counter display box",
        "has_url": False,
        "facts": [
            "Great Little Box Company Ltd. (GLBC) began operations in 1982 in Burnaby, British Columbia with 3 employees and a 5,000 sq ft plant; it now operates from a 250,000 sq ft headquarters on Mitchell Island in Richmond, BC and a manufacturing location opened in Edmonton, Alberta in 2024.",
            "The company employs 300+ people and operates in-house structural design and prepress teams for custom corrugated boxes, retail displays, folding cartons, protective packaging and labels, plus offices in Victoria, Kelowna and Everett, Washington.",
            "At the 2026 Canadian Printing Awards, GLBC won in the Folding Carton Packaging, Digital category for the Cascadia Skincare Soap Box — a hexagon-window carton requiring precise alignment between structural features, artwork and product visibility — and an Honourable Mention in the Offset category for the Rev Gum Sleeve.",
            "Published award coverage specifically credits clean die-cutting and collaboration between structural design, prepress and production teams.",
            "Its 2020 BC's Top Employers recognition notes 15 selections and a workforce of roughly 300."
        ],
        "standout": "Strong evidence of precision window and die-cut execution on graphic-led folding cartons, backed by in-house structural design and prepress rather than a stock-catalogue approach.",
        "check": "GLBC is strongest for Western Canadian and Pacific Northwest supply. Confirm delivered freight to your market and request the board grade and packed transit test for corrugated die-cut shippers.",
        "source_note": "Company history page, 2026 Canadian Printing Awards release and 2020 BC's Top Employers release, checked 25 December 2026."
    },
]

FAQ = [
    ("What is a die-cut box, and how is it different from a regular slotted carton (RSC)?",
     "A die-cut box is cut and scored from a flat sheet using a custom cutting die, so it can include self-locking flaps, hand holes, windows, crash-lock bases, partitions or shaped panels. An RSC is made by slotting and creasing a simple rectangular blank and is closed with tape. Die-cutting costs more in tooling but reduces packing time, removes or reduces tape, and lets the structure match the product rather than the other way round."),
    ("What is the difference between rotary, flat-bed and die-less digital die-cutting?",
     "Rotary die-cutting runs a cylindrical die on a high-speed flexo folder-gluer and is economical for long runs of shipping cartons and regular shapes. Flat-bed (steel-rule) die-cutting uses a flat die on a platen and suits shorter runs, thicker double-wall board, windows and intricate shapes. Die-less digital cutting uses CAD, laser or digital cutting tables with no physical tool, ideal for prototypes and short graphic-heavy runs. Ask which method a supplier will use for your structure."),
    ("Which dieline standards should I ask about?",
     "FEFCO codes are the common European reference for corrugated constructions — for example FEFCO 0427 for a roll-end tuck-front mailer, plus FEFCO classifications for 3- and 5-layer regular cases and internal fittings. Many suppliers also hold their own libraries of active dies (VantaPack, for instance, states 500+ active tools). If you already have a dieline, send it as a layered CAD or DXF file with crease and cut lines on separate layers; if not, ask the converter to develop one from your product dimensions."),
    ("What dimensional tolerance is realistic for die-cut boxes?",
     "Published reference points vary by process and board thickness: VantaPack states +/-1.5 mm die-cut dimensional tolerance and +/-1 mm print registration. Thicker double-wall board and complex multi-panel folds generally need wider tolerances than a simple single-wall mailer. Agree the tolerance, measurement method and acceptance sample in writing before production, especially when the box must fit a rigid product or an automated packing line."),
    ("Which flute is best for die-cut boxes?",
     "E-flute (about 1.5 mm) gives crisp creases and a smooth surface for detailed print, making it common for folding cartons, mailers and window boxes. B-flute (about 3 mm) balances cushioning and die-cut strength for e-commerce and retail shippers. C-flute adds stacking strength, while BC or EB double wall is used for heavier or palletised goods. Fine, intricate die-cut details are easier on thinner single-wall board, so confirm the flute with the converter before finalising the dieline."),
    ("How do cutting dies affect MOQ and unit price?",
     "A custom steel-rule or rotary die is a one-off tooling cost that must be amortised over the order, which is why suppliers with an existing die library can offer lower minimums on standard constructions. Digital die-less cutting removes tooling cost for prototypes and short runs but has a higher per-unit cost at volume. Always separate tooling, plate, sample and freight charges from the unit price when comparing quotations, and ask who owns the die."),
    ("How should I prepare artwork for a die-cut box?",
     "Work on the supplier's exact dieline, not a guessing rectangle. Mark cut lines, crease lines, glue flaps, window cut-outs and safe print margins on separate layers; allow bleed beyond the cut line and keep critical text and barcodes away from creases and locking tabs. Ink can crack across a deeply scored crease or rub on natural kraft, so approve a folded physical proof with the real product inside before signing off."),
    ("How do I verify die-cut box quality before a bulk order?",
     "Approve a physical sample made on the intended production method and board, then check: dimensional accuracy against the dieline, clean cut edges with no tearing, crease sharpness without cracking, lock or crash-lock retention, window alignment and print registration, and ECT or burst plus stack performance. For shipping cartons, run a packed-sample drop or ISTA 3A / 3E test on the intended route rather than testing an empty box."),
]


def build_body(prefix, esc):
    P = "@@PREFIX@@"
    lead = """
<h2>What this list covers</h2>
<p>"Die-cut box manufacturer" spans several different capabilities: a
China-based factory with automatic die-cutters and offset printing, a precision
converter publishing dimensional tolerances and ISTA lab results, a US
litho-lamination specialist with low minimums, a vertically integrated
containerboard-to-box group, UK independent die-cut and crash-lock converters,
a Polish FEFCO-based producer, and a Canadian structural-design house. This
guide lists ten verifiable names and states what each publishes so you can
shortlist on evidence rather than slogans.</p>
<p>The four standing brands are listed first and are the only suppliers linked
to their own websites in this guide.</p>
"""

    summary = """
<h2>The ten companies at a glance</h2>
<p>Four China-based standing brands open the list, followed by six suppliers
with publicly checkable information across the United States, the United
Kingdom, Poland and Canada. Minimums in this guide range from a 500-piece
printed die-cut run to large integrated mill-to-box programmes, so the right
shortlist depends on your structure, print finish, tolerances and reorder
volume.</p>
"""

    method = """
<h2>How the list was assembled</h2>
<p>We looked for companies with public, checkable information: a stated
operating history, published die-cutting or structural-converting capability,
and details that can be cross-checked in company pages, equipment releases,
award announcements or public business records. Where a figure is self-reported
or differs across sources, the profile says so. The four standing brands
(Pakoro, VantaPack, Corruline and Corruva) are placed first and link to their
own websites; the other six are described without publishing their company
URLs, per the editorial rule for this guide. All facts were checked on 25
December 2026.</p>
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
                caption = '<figcaption>Illustrative die-cut box image created for this guide.</figcaption>'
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
        parts.append(build_supplier_cta(s['short'], prefix, esc, PITCHES))
        parts.append('</section>')
        profiles.append("".join(parts))

    checklist = """
<h2>How to compare die-cut boxes on the same basis</h2>
<p>A die-cut carton can look identical on a flat drawing and still fail in
production if the crease, flute or lock is wrong. Send every supplier the same
brief, then compare landed cost and risk.</p>
<ol>
  <li><strong>Fix the function first.</strong> State whether the box is a self-locking mailer, crash-lock base, window carton, hand-hole shipper, shelf-ready tray or fitted insert — and whether it needs to be taped or resealable.</li>
  <li><strong>Send a real dieline.</strong> Provide inside dimensions, cut and crease layers, glue flaps, window cut-outs and the product's packed dimensions and weight. If you have no dieline, ask the converter to develop one from the product sample.</li>
  <li><strong>Name the board and flute.</strong> Ask for flute, caliper, ECT or burst rating, liner colour and grain direction rather than a generic "strong cardboard" description.</li>
  <li><strong>Specify cutting method and tolerance.</strong> State whether you are quoting rotary, flat-bed steel-rule or digital die-less cutting, and agree a dimensional tolerance and print registration target in writing.</li>
  <li><strong>Approve a folded physical proof.</strong> Check cut edge cleanliness, crease cracking, lock retention, window alignment, print rub and fit with the real product before authorising production.</li>
  <li><strong>Separate tooling from unit price.</strong> List die, plate, sample and freight charges separately, and ask who owns the cutting die. Compare at your real reorder volume, not at the minimum.</li>
</ol>
<p>For a written brief, see our <a href="%squote.html">quote request page</a>
and our <a href="%sproducts/corrugated-inserts-partitions.html">corrugated
inserts and partitions page</a>. Corruline's own minimum is 5,000 units per
design; other suppliers in this guide publish different minimums, so compare at
your real volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A quotation based on a generic stock template with no dieline, crease or tolerance details.</li>
  <li>No stated flute, ECT or board grade for a die-cut shipper that will carry weight or stack on a pallet.</li>
  <li>Artwork approved only as a flat PDF with no folded physical proof across creases and locking tabs.</li>
  <li>Sustainability or certification claims with no certificate number or issuing body.</li>
  <li>A headline unit price that excludes the cutting die, plates, window patching, inserts or freight.</li>
</ul>
""" % (P, P)

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>Company facts were read from public company pages, capability and history
pages, equipment press releases, award announcements and business records on
25 December 2026. Only the four standing brands publish their company URLs
here; the other six are credited by source type without a link. Images are
original illustrative renderings created for this guide and remain the property
of their creator; they are not product photos of the named companies.</p>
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
        "name": "Ten die-cut box manufacturers with verifiable public information",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(SUPPLIERS),
        "itemListElement": elements
    }
