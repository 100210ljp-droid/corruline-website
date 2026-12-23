# -*- coding: utf-8 -*-
"""Top 10 Fruit Packaging Companies — article module for CORRULINE.COM.

Ten fruit and fresh-produce packaging suppliers with verifiable public information.
The four standing brands (Pakoro, VantaPack, Corruline, Corruva) are placed FIRST
and are the only entries that link to their own websites. The other six are
described from public company sources WITHOUT publishing their company URLs,
per the editorial rule for this guide.

Image note: every image is an original illustrative rendering of a fruit-packaging
scene, created for this guide. The four standing brands use article-only image
files (fpsp-*.webp) so this guide's imagery can change without affecting other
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
        "best_for": "Printed fruit cartons and produce boxes at a 500-piece minimum",
        "image": "fpsp-pakoro.webp",
        "image_alt": "Printed kraft fruit carton with vent holes and an open flap revealing packed fruit on a studio background",
        "has_url": True,
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons and paper bags, which can be built as vented fruit cartons, produce boxes and retail punnets.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum with in-house offset printing suits a short run of branded fruit cartons or a trial produce-box program.",
        "check": "Pakoro publishes carton and folding-box capability, not a standard fruit-box SKU. Confirm the internal size, vent pattern, board grade and print colours in writing, and ask who certifies any food-contact or recycled-content claim.",
        "source": "https://pakoro.com/company/",
        "image_source": "https://pakoro.com/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Export-grade fruit cartons with published tolerances and drop testing",
        "image": "fpsp-vantapack.webp",
        "image_alt": "Export-grade corrugated fruit carton with vent holes and reinforced corners in a produce packing warehouse",
        "has_url": True,
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry: published machine widths, tolerances and drop-test protocols let a buyer specify a fruit carton that survives a real export route.",
        "check": "VantaPack publishes corrugated shipping packaging, not finished fruit-retail products. Ask for ISTA reports tied to your pack-out and route, and confirm whether the carton includes vents, coatings and food-contact documentation.",
        "source": "https://vantapack.com/capabilities/",
        "image_source": "https://vantapack.com/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Founded in 2008",
        "best_for": "Specification-led fruit cartons, mailers and protective inserts",
        "image": "fpsp-corruline.webp",
        "image_alt": "Kraft fruit carton with vent holes and a fitted protective insert beside a written specification sheet",
        "has_url": True,
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. Fruit cartons, vents and protective inserts can be put on one written spec with the board grade named.",
        "check": "Corruline does not publish finished fruit-box products. Ask for the legal entity and certificate numbers if your buyer requires them, and confirm vent layout and insert design against a physical sample.",
        "source": "https://corruline.com/about.html",
        "image_source": "https://corruline.com/",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk export fruit cartons and produce shippers for high-volume programs",
        "image": "fpsp-corruva.webp",
        "image_alt": "Pallet of uniform vented kraft fruit cartons shrink-wrapped and ready for export shipment",
        "has_url": True,
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons that can be built as vented fruit and produce shippers."
        ],
        "standout": "A bulk-order proposition with in-house board production and structural cartons, suited to a fruit-export program that needs large quantities of shippers.",
        "check": "Corruva publishes corrugated cartons, not branded fruit-retail lines. Confirm the exact flute, burst rating and vent pattern for your fruit and load, and ask for a physical sample before a volume run.",
        "source": "https://corruva.com/",
        "image_source": "https://corruva.com/",
        "source_label": "Official company page"
    },
    {
        "name": "Smurfit Westrock plc",
        "short": "Smurfit Westrock",
        "location": "Dublin, Ireland (NYSE/LSE: SW)",
        "founded": "1934 (Smurfit origins); Smurfit Westrock formed by merger in July 2024",
        "best_for": "Paper-based fruit and vegetable trays, punnets and corrugated shippers",
        "image": "fp-smurfitwestrock.webp",
        "image_alt": "Paperboard fresh produce punnets and a corrugated fruit tray arranged on a clean produce packing table",
        "has_url": False,
        "facts": [
            "Smurfit Westrock traces its roots to a carton plant opened by Jefferson Smurfit in Rathmines, Dublin in 1934; Smurfit Kappa formed in 2005 and merged with WestRock on 5 July 2024 to create Smurfit Westrock.",
            "The company is headquartered in Dublin with a North American operating base in Atlanta and European, MEA and APAC headquarters in Amsterdam.",
            "Its Fresh Produce Tray (P84) is a corrugated fruit and vegetable tray family that stacks mixed loads and sizes, provides ventilation for humidity changes, is available in all flute combinations and can be made to a bespoke height.",
            "The EverGrow range covers paper-based punnets, trays, tills, totes, clamshells and carriers for berries, grapes, tomatoes, citrus, apples and stone fruit, with die-cut air holes, optional moisture barrier coatings and inner and outer print.",
            "The company states that 100% of the paper it produces and sources is FSC, PEFC or SFI Chain of Custody certified, and that about 90% of packaging supplied to customers is certified."
        ],
        "standout": "The broadest paper-based produce portfolio here: stackable P84 trays plus EverGrow punnets and clamshells, with published Chain of Custody figures.",
        "check": "The 1934 date is the Smurfit origin, not the current merged entity. Confirm which legal entity quotes your order, the exact tray footprint and flute, and whether a barrier coating is food-contact approved for your fruit.",
        "source_note": "Company fruit and vegetable packaging pages, product specifications and Chain of Custody statements, checked 21 December 2026."
    },
    {
        "name": "Sonoco Products Company",
        "short": "Sonoco",
        "location": "Hartsville, South Carolina, USA (NYSE: SON)",
        "founded": "1899",
        "best_for": "Thermoformed PET berry clamshells and tubs with published item numbers and dimensions",
        "image": "fp-sonoco.webp",
        "image_alt": "Clear PET berry clamshells and tubs with vent holes stacked on a clean produce packing line",
        "has_url": False,
        "facts": [
            "Sonoco was founded on 10 May 1899 in Hartsville, South Carolina as the Southern Novelty Company, initially making conical paper yarn tubes, and adopted the Sonoco name in 1923. It is listed on the NYSE as SON.",
            "Its blueberry packaging spans 4.4 oz clamshells to 4.5 lb tubs, with side-slot vents, perimeter locks, denesting lugs and compatibility with a 5-down footprint; published items include H5044-2 (4.4 oz) and H5344-4 (pint).",
            "The strawberry range runs from pints to 4 lb clamshells, with sidewall, top and bottom vents and insertable tubs and lids for weight adjustment, designed for 5-, 6- and 8-down footprints.",
            "Published strawberry items include H6250 (8 oz modular hinged lid, 140 x 103 x 64 mm), H7247 (14 oz clamshell, 184 x 121 x 69 mm) and H7252 (specialty produce clamshell).",
            "Sonoco states its berry containers are made in the USA from up to 100% recycled PET drink bottles and meet international resin codes and major retailers' sustainable packaging requirements; it acquired Clear Lam and Peninsular Packaging in 2017 to expand produce packaging."
        ],
        "standout": "The most complete published specification table here: item numbers, millimetre dimensions, case counts and pallet patterns for berry clamshells and tubs.",
        "check": "Published items are stock formats and availability varies by region. Confirm current item numbers, resin content and retailer requirements with the supplier, and check whether a moulding tool is needed for your footprint.",
        "source_note": "Company blueberry and strawberry packaging specification sheets, company history and public filings, checked 21 December 2026."
    },
    {
        "name": "Huhtamäki Oyj",
        "short": "Huhtamaki",
        "location": "Espoo, Finland (Nasdaq Helsinki: HUH1V)",
        "founded": "1920",
        "best_for": "Moulded-fiber apple, stone-fruit and berry trays with published dimensions",
        "image": "fp-huhtamaki.webp",
        "image_alt": "Moulded fiber apple trays and berry punnets stacked in a clean fruit packing facility",
        "has_url": False,
        "facts": [
            "Huhtamaki was founded in 1920 in Kokkola, Finland by Heikki Huhtamaki as a confectionery maker that also produced wooden boxes, listed in Helsinki in 1960 and focused on food packaging from 2014. It is headquartered in Espoo.",
            "Its FruitPak line for stone fruit (FruitPak 250, 500 and 1000) uses 100% recycled fibre and supports custom print.",
            "Published apple and fruit tray dimensions include the Aporo Tray MK4 at 480 x 313 mm, 67 g and 1.85 mm high, the Apple Tray MK6 at 300 x 400 mm, and Tray MK7, MK7 Abate Fetal and MK9 at 600 x 400 mm.",
            "The range also covers pomegranate and stone-fruit trays at 300 x 400 mm, apple and pear trays in 60 x 40, 30 x 40 and 50 x 30 cm formats, and five sizes of open berry punnet from 250 g to 1 kg.",
            "The company states its fibre fruit packaging is made mainly from post-industrial and post-consumer recycled paper, is recyclable, and products made in Europe are certified for OK compost HOME and OK compost INDUSTRIAL."
        ],
        "standout": "A fibre-based alternative with unusually precise published tray sizes and weights, useful when matching an existing crate or caliper standard.",
        "check": "Availability and formats vary by country, and the compost certifications apply to products made in Europe. Confirm the exact tray for your fruit calibre and whether your market accepts the certification cited.",
        "source_note": "Company molded-fiber fruit packaging product pages and fruit packaging solutions pages, checked 21 December 2026."
    },
    {
        "name": "TekniPlex (Dolco Packaging)",
        "short": "TekniPlex",
        "location": "Wayne, Pennsylvania, USA",
        "founded": "TekniPlex 1967; Dolco Packaging 1966",
        "best_for": "Foam and fibre apple, pear and mushroom trays with drainage channels",
        "image": "fp-tekniplex.webp",
        "image_alt": "Foam apple and pear trays with drainage channels stacked on a clean packing line",
        "has_url": False,
        "facts": [
            "TekniPlex was founded in Brooklyn, New York in 1967 and is headquartered in Wayne, Pennsylvania; its Dolco Packaging business began in 1966 and describes itself as the first US company to make foam boxes for perishable food.",
            "Dolco's apple and pear trays come in Standard Apple Tray, CellPak, Euro Cell Pack and Euro Tray types in multiple sizes, in polystyrene foam, with patented channels and drainage holes for hot and humid climates.",
            "The trays are designed to go directly from the shipping case to display without restacking, and to stack without a polyethylene foam pad between layers, reducing labour and material use in packing houses.",
            "Dolco also makes ProPak mushroom trays in PS and PET, and expanded its moulded-fibre produce range by acquiring Fibro Corporation's pulp assets in 2022.",
            "TekniPlex states Dolco operates multiple US plants and opened a new molded-fibre facility in Van Wert, Ohio in 2025; materials include PS, PET, rPET and moulded fibre."
        ],
        "standout": "A packaging-house efficiency angle: trays that move from case to display without restacking, with drainage built in for humid climates.",
        "check": "Foam polystyrene formats face different recycling rules by market. Confirm which material your buyer accepts, the exact tray type and whether the drainage design suits your fruit and climate.",
        "source_note": "Company product articles, anniversary release and acquisition announcement about Dolco Packaging, checked 21 December 2026."
    },
    {
        "name": "Waddington Europe (Novolex)",
        "short": "Waddington Europe",
        "location": "Milton Keynes, United Kingdom",
        "founded": "Business traced to 1950; current legal entity registered 2015",
        "best_for": "Recyclable rPET soft-fruit punnets with integrated cushion technology",
        "image": "fp-waddington.webp",
        "image_alt": "Clear recycled PET soft fruit punnets with vented lids arranged on a clean packing table",
        "has_url": False,
        "facts": [
            "Waddington Europe traces its business to 1950; the current legal entity, number 09573517, was registered on 5 May 2015, and the group was acquired by Novolex in 2019. It is based in Milton Keynes with plants in Milton Keynes, Bridgwater and Arklow, Ireland.",
            "It makes thermoformed soft-fruit punnets and punnet boxes for strawberries, blackberries, blueberries and raspberries; a long-standing UK berry grower is reported to receive about 42 million punnets a year.",
            "The Eco Blend Pura range uses 100% post-consumer recycled PET for thermoformed trays, collation trays, punnet boxes and pots, and is fully recyclable; Eco Blend 100 blends post-consumer and post-industrial recycled content.",
            "Its MONOAIR cushion is integrated into the base of the rPET punnet, removing the separate bubble pad and cutting plastic content by about 30% while allowing the whole punnet to go into recycling.",
            "The company reports its three plants hold Valpak Zero Waste to Landfill certification and participates in Recoup, the UK Plastic Pact and Operation Clean Sweep."
        ],
        "standout": "The recycled-content specialist: a mono-material rPET punnet that removes the bubble pad and is designed to re-enter food-grade rPET recycling.",
        "check": "The 1950 date is a business heritage figure while the legal entity dates to 2015, and the brand has been renamed in some markets. Confirm the current entity, rPET content and whether the MONOAIR design suits your fruit and packing line.",
        "source_note": "Company packaging pages, UK Companies House record, industry trade reports on punnet launches, checked 21 December 2026."
    },
    {
        "name": "Maxco Supply, Inc.",
        "short": "Maxco Supply",
        "location": "Tipp City, Ohio, USA (founded in Parlier, California)",
        "founded": "1972",
        "best_for": "Custom corrugated boxes for table grapes, citrus, berries and tree fruit",
        "image": "fp-maxco.webp",
        "image_alt": "Stacks of vented corrugated grape and citrus boxes with display-ready lids in a clean produce packing warehouse",
        "has_url": False,
        "facts": [
            "Maxco Supply was founded in 1972 in Parlier, California and is now based in Tipp City, Ohio, serving fresh produce growers and packers primarily in California.",
            "Its product range covers custom corrugated grape boxes, citrus packaging, berry containers, tree fruit boxes and long-term-storage (LTS) boxes for fruit held in cold storage.",
            "The company also makes MaxPlastik plastic crates, clamshell boxes and display-ready packaging that can move from the packing line to the retail shelf.",
            "Maxco states it holds Primus Labs food-safety certification and USDA / APHIS approval for export programs, and it peaks at more than 400 employees during harvest season.",
            "Boxes are built to the customer's fruit, pack weight and pack-out line, so sizes, vents and print are specified per program rather than sold as a single standard SKU."
        ],
        "standout": "A produce-only converter with a full box family for grapes, citrus, berries and tree fruit, including long-storage and display-ready formats.",
        "check": "Maxco's boxes are made to order, so there is no catalogue price to compare. Confirm the legal entity, food-safety and export documents for your destination, and the exact box for your fruit and pack-out line.",
        "source_note": "Company product and about pages, public business filings and food-safety certification statements, checked 21 December 2026."
    },
]

FAQ = [
    ("What does a fruit packaging company actually supply?",
     "The term covers several products: corrugated shipping cartons and trays, fibre or plastic punnets, clamshells and tubs, moulded-fibre trays, and the inserts or liners that protect fruit. Some suppliers make the outer carton, some make the retail container, and some make both. Confirm which part of the pack you are buying before comparing prices."),
    ("Why is ventilation important in fruit packaging?",
     "Fresh fruit keeps respiring after harvest. Vents such as die-cut air holes, side slots or drainage channels let heat and moisture escape, slow spoilage and help the fruit reach the buyer in good condition. The pattern depends on the fruit, the pack size and the cold-chain route, so ask for the vent specification rather than a generic 'breathable' claim."),
    ("What is the difference between a punnet, a clamshell and a tray?",
     "A punnet is a small open or lidded basket, traditionally for berries, now made in fibre or PET. A clamshell is a hinged two-part container that closes around the fruit. A tray is an open shallow pack, often put into a carton or sleeve. Each suits different fruit, pack weights and retail presentation."),
    ("Should I choose fibre-based or plastic fruit packaging?",
     "Fibre punnets and trays are recyclable in paper streams and some are composting-certified, while PET clamshells offer strong visibility and are often made with high recycled content. The right choice depends on your market's collection rules, retailer requirements and the fruit's shelf life. Ask for certificates and confirm what local recycling accepts."),
    ("What food-contact documentation should a supplier provide?",
     "Ask for a food-contact declaration for the exact material and any coating or ink, plus the relevant certifications such as FSC, PEFC or SFI Chain of Custody for fibre and resin-content statements for PET. A general 'food grade' claim is not enough; request the declaration tied to your SKU and destination market."),
    ("What minimum order should I expect for fruit packaging?",
     "Published minimums vary widely in this guide: 500 pieces at Pakoro, 5,000 pieces per design at VantaPack, Corruline and Corruva. Large converters such as Smurfit Westrock, Sonoco and Huhtamaki usually quote per program or per tooled format rather than a simple piece count, so ask at your real volume."),
    ("How do I compare fruit packaging suppliers fairly?",
     "Fix the brief first: fruit type and calibre, pack weight, container format, vent pattern, board or resin grade, print colours, food-contact documents, MOQ and delivered quantity. Then compare a packed sample and landed cost per usable pack. Published catalogue items are rarely like-for-like across suppliers."),
    ("When should I insist on a packed sample?",
     "Always test a packed sample before a volume order. Check that the fruit sits securely, vents work at your stack height, lids close on the packing line, and the pack survives a drop and vibration test on your real route. A written specification cannot replace a packed trial with the actual fruit."),
]


def build_body(prefix, esc):
    P = "@@PREFIX@@"
    lead = """
<h2>What this list covers</h2>
<p>"Fruit packaging company" can mean four different businesses: a converter of
corrugated fruit cartons, a maker of fibre or plastic punnets and trays, a
specialist in clamshells and tubs, or a supplier of moulded-fibre packs for a
specific fruit. This guide lists ten verifiable names across those categories
and explains what each one publishes, so you can shortlist on facts rather than
on advertising.</p>
<p>The four standing brands are listed first and are the only suppliers linked
to their own websites in this guide.</p>
"""

    summary = """
<h2>The ten companies at a glance</h2>
<p>Four China-based standing brands open the list, followed by six suppliers with
publicly checkable information: a global paper-based packaging group, a US berry
container maker, a Finnish moulded-fibre producer, a US foam and fibre tray maker,
a UK recycled-PET punnet specialist and a US produce-box converter. Eight of the
ten publish a size, a minimum, a material or a certification you can compare
directly.</p>
"""

    method = """
<h2>How the list was assembled</h2>
<p>We looked for companies with public, checkable information: a stated founding
year, a published fruit or produce packaging range, and facts that can be
cross-checked in company pages, product specification sheets, registrations or
public filings. Where a figure is self-reported or differs between pages, the
profile says so. The four standing brands (Pakoro, VantaPack, Corruline and
Corruva) are placed first and link to their own websites; the other six are
described without publishing their company URLs, per the editorial rule for this
guide. All facts were checked on 21 December 2026.</p>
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
                caption = '<figcaption>Illustrative fruit-packaging image created for this guide.</figcaption>'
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
<h2>How to compare fruit packaging on the same basis</h2>
<p>A cheaper pack is not always cheaper. Give every supplier the same brief,
then compare landed cost and risk.</p>
<ol>
  <li><strong>Fix the fruit and pack weight.</strong> State the fruit type, calibre, pack weight and target shelf life. A punnet for berries and a carton for apples are different products.</li>
  <li><strong>Name the format and vents.</strong> Choose between a punnet, clamshell, tub, tray or shipping carton, and specify the vent pattern and any drainage channels for your fruit and climate.</li>
  <li><strong>Name the material.</strong> Ask for the board grade and flute, the resin and recycled content, and any coating or liner. Relate them to stack height and cold-chain conditions.</li>
  <li><strong>Get food-contact documents.</strong> Request a declaration for the exact material, ink and coating, plus FSC, PEFC, SFI or recycled-content evidence tied to your SKU.</li>
  <li><strong>Confirm the packing line.</strong> Check lid closure, denesting and footprint compatibility with your equipment, and whether the pack arrives flat or assembled.</li>
  <li><strong>Confirm delivery.</strong> Fruit packaging is bulky and seasonal. Compare delivered cost, lead time, pack count and freight at your real volume and required delivery date.</li>
</ol>
<p>For a written brief, see our <a href="%squote.html">quote request page</a>.
Corruline's own minimum is 5,000 units per design; other suppliers in this guide
publish different minimums, so compare at your real volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A pack quoted with a "breathable" claim but no vent pattern or drainage detail.</li>
  <li>Food-contact or recycled-content claims with no declaration, certificate number or issuing body.</li>
  <li>A heritage year presented as the current company's registration year.</li>
  <li>Catalogue dimensions given for a different fruit calibre or pack weight than yours.</li>
  <li>A headline unit price that excludes lids, inserts, tooling, freight or seasonal surcharges.</li>
</ul>
""" % P

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>Company facts were read from public company pages, product specification sheets,
registrations, public filings and industry reports on 21 December 2026. Only the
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
        "name": "Ten fruit packaging companies with verifiable public information",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(SUPPLIERS),
        "itemListElement": elements
    }
