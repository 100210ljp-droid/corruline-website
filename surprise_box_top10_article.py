# -*- coding: utf-8 -*-
"""Top 10 Surprise Box Manufacturers — article module for CORRULINE.COM.

Ten surprise / mystery / reveal box suppliers with verifiable public information.
The four standing brands (Pakoro, VantaPack, Corruline, Corruva) are placed FIRST
and are the only entries that link to their own websites. The other six are
described from public company sources WITHOUT publishing their company URLs,
per the editorial rule for this guide.

Image note: every image is an original illustrative rendering of a surprise-box
scene, created for this guide. The four standing brands use article-only image
files (sbsp-*.webp) so this guide's imagery can change without affecting other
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
        "best_for": "Printed surprise and mystery boxes at a 500-piece minimum",
        "image": "sbsp-pakoro.webp",
        "image_alt": "Printed kraft surprise box with a ribbon pull tab and reveal compartments on a studio background",
        "has_url": True,
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons and paper bags, which can be built as surprise boxes, mystery cartons and reveal boxes with custom inserts.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum with in-house offset printing suits a short run of branded surprise boxes or a trial mystery-box program.",
        "check": "Pakoro publishes carton and folding-box capability, not a standard surprise-box SKU. Confirm the internal size, reveal mechanism, insert layout and print colours in writing, and ask who certifies any recycled-content claim.",
        "source": "https://pakoro.com/company/",
        "image_source": "https://pakoro.com/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Export-grade surprise and reveal boxes with published tolerances and drop testing",
        "image": "sbsp-vantapack.webp",
        "image_alt": "Sturdy export-grade reveal box with reinforced corners and a printed classification label in a warehouse",
        "has_url": True,
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry: published machine widths, tolerances and drop-test protocols let a buyer specify a surprise box that survives a real export route.",
        "check": "VantaPack publishes corrugated shipping packaging, not finished surprise-box retail products. Ask for ISTA reports tied to your pack-out and route, and confirm whether it can supply fitted inserts or only the outer carton.",
        "source": "https://vantapack.com/capabilities/",
        "image_source": "https://vantapack.com/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Founded in 2008",
        "best_for": "Specification-led surprise boxes, mailers and protective inserts",
        "image": "sbsp-corruline.webp",
        "image_alt": "Kraft surprise box with an open reveal lid and internal compartments beside a written specification sheet",
        "has_url": True,
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. Surprise boxes, reveals and protective inserts can be put on one written spec with the board grade named.",
        "check": "Corruline does not publish finished surprise-box products. Ask for the legal entity and certificate numbers if your buyer requires them, and confirm the reveal mechanism against a physical sample.",
        "source": "https://corruline.com/about.html",
        "image_source": "https://corruline.com/",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk export surprise boxes and mailers for high-volume programs",
        "image": "sbsp-corruva.webp",
        "image_alt": "Pallet of uniform kraft surprise boxes shrink-wrapped and ready for export shipment",
        "has_url": True,
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons that can be built as surprise or reveal boxes."
        ],
        "standout": "A bulk-order proposition with in-house board production and structural cartons, suited to a surprise-box program that needs large quantities of export shippers.",
        "check": "Corruva publishes corrugated cartons, not branded surprise-box retail lines. Confirm the exact flute and burst rating for your load, and ask for a physical sample before a volume run.",
        "source": "https://corruva.com/",
        "image_source": "https://corruva.com/",
        "source_label": "Official company page"
    },
    {
        "name": "Guangzhou Huaisheng Packaging Co., Ltd.",
        "short": "Huaisheng Packaging",
        "location": "Guangzhou, Guangdong, China",
        "founded": "2015 (business registration; the company also cites 18+ years of packaging experience)",
        "best_for": "Advent calendar and blind-box style surprise boxes with published 500-piece minimums",
        "image": "sb-huaisheng.webp",
        "image_alt": "Assorted numbered advent calendar surprise boxes with small drawer compartments on a clean studio table",
        "has_url": False,
        "facts": [
            "The company's own site describes Guangzhou Huaisheng Packaging as a custom paper gift-box factory near the Port of Huangpu, working in handmade paper packaging for 18+ years; the business registration on file dates to 4 February 2015.",
            "It maintains a dedicated Calendar Blind Box product category covering 24- and 25-door Christmas countdown boxes, birthday monthly surprise grids, wedding 17-day drawer boxes, Halloween and Easter surprise boxes, and collectible toy blind boxes.",
            "Most calendar and blind-box listings state a minimum order of 500 pieces, with unit prices roughly USD 0.10-1.29; a double-door premium advent box is listed at USD 0.80-1.29 per piece.",
            "One published premium advent-calendar specification (item HS-240625-G) gives a double-door shape, 1+1C print with matte lamination, custom size and material, and a 15-20 day mass-production time.",
            "The site lists greyboard, 157 gsm coated paper, specialty paper, kraft and corrugated board, with EVA, sponge and flocked inserts, and states FSC, RoHS, SVHC and MSDS documentation is available."
        ],
        "standout": "The widest published surprise-box catalogue here: a dedicated blind-box category, clear 500-piece minimums and a documented 15-20 day production window.",
        "check": "The founder's experience claim, workshop area and registration year are stated differently across company pages. Confirm the legal entity, the exact MOQ for your size and who issues any FSC or CE document before ordering.",
        "source_note": "Company website product and FAQ pages, B2B platform product listings and public business registration, checked 21 December 2026."
    },
    {
        "name": "Hannpack (Jiangmen) Packaging Co., Ltd.",
        "short": "Hannpack",
        "location": "Jiangmen, Guangdong, China",
        "founded": "B2B platform storefront opened 2024; founder cites 24 years in packaging",
        "best_for": "Low-MOQ mystery and advent calendar blind boxes from 100 pieces",
        "image": "sb-hannpack.webp",
        "image_alt": "Small recyclable mystery blind box with a numbered countdown lid and ribbon pull on a light desk",
        "has_url": False,
        "facts": [
            "Hannpack is a paper and gift-box packaging supplier based in the Jiangmen area of Guangdong; its B2B platform storefront opened in 2024 and the founder is described as a packaging engineering graduate with 24 years in the industry.",
            "Its published product 'Recyclable Custom Digital Printing DIY Mystery Paper Surprise Christmas Advent Calendar Countdown Blind Gift Box Packaging' is a 6 x 6 x 4 cm board box with a stated minimum order of 100 pieces.",
            "The same advent-calendar blind box is listed with sponge, magnetic, ribbon and handle options, and the company quotes magnetic boxes from 500 sets and gift boxes from 100 units for digital print or 1,000 units for offset.",
            "The storefront states SGS verification, dual ISO 9001 and FSC systems, recyclable and degradable board, and reports a repeat-purchase rate and completed order history on the platform.",
            "Production for magnetic and rigid styles is quoted at 10-20 days; the company supports artwork-based customization, raw-material traceability and finished-goods inspection."
        ],
        "standout": "The lowest published entry point: a 100-piece minimum on a mystery advent box, useful for a market test before committing to a large run.",
        "check": "Hannpack (Jiangmen) is often confused with a Vietnamese plastic-bag maker of a similar name and with a Shenzhen plastic packager. Confirm the full legal name and factory address, and ask for certificate numbers rather than trusting platform badges.",
        "source_note": "Company website and B2B platform storefront product pages and certifications, checked 21 December 2026."
    },
    {
        "name": "Dongguan ARK Packaging Products Co., Ltd.",
        "short": "ARK Packaging",
        "location": "Dongguan, Guangdong, China",
        "founded": "2007 per company profile (a platform audit page lists 2012)",
        "best_for": "Advent calendar and mystery boxes with 24-25 compartments at volume",
        "image": "sb-ark.webp",
        "image_alt": "Large advent calendar surprise box with 25 numbered drawers arranged in rows on a clean background",
        "has_url": False,
        "facts": [
            "ARK Packaging is a Dongguan-based paper packaging manufacturer in the Chang'an area; its company profile gives a 2007 start, while one audited platform page lists 2 August 2012.",
            "Its published range includes advent calendars with 25 inner boxes, 12/24/25-drawer formats, book-style 24-compartment boxes and Ramadan countdown boxes, alongside mystery and surprise boxes.",
            "An audited profile states a minimum order of 1,000 pieces, a monthly capacity of about 100,000 pieces, five automatic lines and a workforce of roughly 200, though other pages quote smaller figures.",
            "Materials listed include paperboard, greyboard, corrugated board, specialty paper and kraft paper, with FSC, SGS and Bureau Veritas documentation cited on its audited pages.",
            "The company produces custom sizes, structures and printing for retail and promotional surprise-box programs and exports through B2B platforms."
        ],
        "standout": "A wide advent-calendar structure library at a 1,000-piece minimum, backed by audited capacity figures for buyers who need a repeatable volume program.",
        "check": "Founding year, workshop area and headcount differ across ARK's own pages. Use the audited profile figures, confirm the exact drawer count and verify any FSC or BV certificate by number before placing a volume order.",
        "source_note": "Company website product pages and audited B2B platform profile, checked 21 December 2026."
    },
    {
        "name": "Dongguan Pomall Packaging Product Co., Ltd.",
        "short": "Pomall Packaging",
        "location": "Dongguan, Guangdong, China",
        "founded": "15+ years of operation per company profile",
        "best_for": "Advent calendar and surprise gift boxes at a 500-piece minimum",
        "image": "sb-pomall.webp",
        "image_alt": "Rigid advent calendar surprise box with magnetic lid and a grid of small numbered compartments",
        "has_url": False,
        "facts": [
            "Pomall Packaging is a Dongguan-based paper box manufacturer in the Daojiao area, describing itself as a gift-box factory with more than 15 years of operation.",
            "Its product range includes advent calendar boxes for jewellery and chocolate, magnetic beauty-countdown boxes and children's gift-set surprise boxes, plus mystery and blind-box styles.",
            "A stated minimum order is 500 pieces, with some complex styles quoted at 3,000 pieces; the company cites a monthly capacity of about 600,000 pieces and 100% finished-goods inspection.",
            "Materials listed include recycled paper, art paper, kraft paper and metallic card, with SGS, FSC and ISO 9001 documentation cited on its profiles.",
            "The factory produces rigid, magnetic, folding and drawer structures and exports through B2B platforms to retail and promotional buyers."
        ],
        "standout": "A mid-volume rigid-box factory with a 500-piece minimum, a magnetic-advent structure line and a stated 100% finished-goods inspection step.",
        "check": "Pomall's stated years in business and factory area vary between pages. Confirm the legal entity and exact structure, and verify SGS, FSC and ISO 9001 certificate numbers before treating them as guaranteed.",
        "source_note": "Company website product pages and B2B platform supplier profile, checked 21 December 2026."
    },
    {
        "name": "Shanghai Yansheng Printing Co., Ltd.",
        "short": "Yansheng Printing",
        "location": "Shanghai, China",
        "founded": "1998 (registered 24 January 1998)",
        "best_for": "High-end reveal and unboxing gift boxes with interactive drawer mechanisms",
        "image": "sb-yansheng.webp",
        "image_alt": "Premium interactive reveal gift box with a slide-out drawer mechanism and embossed detail on a studio background",
        "has_url": False,
        "facts": [
            "Shanghai Yansheng Printing was registered on 24 January 1998 in the Songjiang district of Shanghai; public registration gives a registered capital of CNY 50 million and legal representative Yang Zhixun.",
            "The company describes a factory of about 117 mu with roughly 79,600 square metres of floor area, 560+ employees, 400+ global customers and an annual production capacity of about CNY 1.5 billion; these are company figures.",
            "Its gift-box line is positioned around 'unboxing experience', and published award work includes a 'chocolate claw-machine lucky box' — a drawer box whose internal mechanism releases one chocolate at a time, each with a different message.",
            "Other reveal concepts include a two-way linked drawer gift box and a single-lens 'magic mirror' box that reveals an image only when lit; a linked-drawer gift box won a 2021 global printing award.",
            "The company lists ISO 9001, ISO 14001, ISO 45001, FSC, PEFC, BRCGS PM, G7 and GMI certifications, and reports more than 50 patents."
        ],
        "standout": "The design-led entry: award-winning reveal structures and interactive mechanisms for brands that want the opening moment to be the product story.",
        "check": "Yansheng does not publish a blind-box or advent-calendar SKU or a public MOQ — its work is custom project-based. Treat it as a high-end custom designer, and confirm tooling, minimum volume and unit cost directly.",
        "source_note": "Business registration record, company website and history page, packaging association report and published award entries, checked 21 December 2026."
    },
    {
        "name": "Belpac Ltd",
        "short": "Belpac",
        "location": "Wombourne, West Midlands, United Kingdom",
        "founded": "Business founded 1976; current company registered 21 January 2013",
        "best_for": "Recyclable RPET trays and inserts for advent calendar and surprise gift programs",
        "image": "sb-belpac.webp",
        "image_alt": "Recyclable clear RPET advent calendar trays and gift inserts arranged in a clean packaging workshop",
        "has_url": False,
        "facts": [
            "Belpac traces its business to 1976 as The Belbroughton Packaging Company, was renamed Belpac in 1980 and moved to Wombourne in 1985; the current company, number 08369337, was registered on 21 January 2013.",
            "It is a thermoforming specialist, making recyclable RPET trays, inserts and lids for fresh food, bakery, confectionery, cosmetics and technology products rather than folding paper cartons.",
            "Published work includes recyclable RPET tray inserts for a Christmas 'Big Daddy' advent calendar, chocolate baton and champagne pearl trays, and a folding Easter confectionery box.",
            "The company states in-house design and tooling and says it can run quantities from a few thousand upwards.",
            "Belpac reports whole-site BRC certification since 2007 and a recent BRCGS AA grade with no minor non-conformities, and lists beauty brands among its customers."
        ],
        "standout": "The component specialist: if your surprise box needs a recyclable formed insert to hold chocolates, cosmetics or collectibles, Belpac supplies the tray rather than the outer carton.",
        "check": "Belpac makes thermoformed plastic inserts, not finished surprise-box cartons, and the 1976 date is a business heritage figure while the legal entity dates to 2013. Confirm which part of the assembly you are buying and ask for the current BRCGS report.",
        "source_note": "UK Companies House record, company website and published trade posts, checked 21 December 2026."
    },
]

FAQ = [
    ("What is a surprise box manufacturer?",
     "It is a supplier that makes packaging whose opening is part of the experience: blind boxes, mystery boxes, advent calendar boxes, drawers with hidden compartments or pop-open reveal structures. Some suppliers sell finished boxes; others are converters that build a structure to your brief. Confirm which one you are dealing with before comparing prices."),
    ("What is the difference between a blind box and an advent calendar box?",
     "A blind box hides its contents until purchase and is usually a single sealed carton, common for collectibles. An advent calendar box has many numbered compartments opened one at a time over a countdown, typically 24 or 25 doors or drawers. Both rely on concealment, but the structures, quantities and print artwork are different."),
    ("What minimum order should I expect for surprise boxes?",
     "Published minimums in this guide range from 100 pieces (Hannpack, digital print) and 500 pieces (Pakoro, Huaisheng, Pomall) to 1,000 pieces (ARK) and 5,000 pieces per design (VantaPack, Corruline, Corruva). Design-led and fully custom projects often have no published MOQ, so ask for the figure at your exact size."),
    ("Which materials are used for surprise and mystery boxes?",
     "Rigid greyboard and coated art paper dominate premium rigid and magnetic boxes; corrugated board and kraft are used for mailers and shipping outer cartons; EVA, sponge, paper pulp and thermoformed RPET trays serve as inserts. Ask for the board grade, lining and insert material, not just the phrase 'eco-friendly'."),
    ("How long does production usually take?",
     "Published windows vary: one Huaisheng advent specification quotes 15-20 days for mass production, Hannpack quotes 10-20 days for magnetic and rigid styles, and Corruline and Corruva state roughly 12-18 and 12-15 working days respectively. Add artwork approval, tooling and shipping time before you promise a launch date."),
    ("What should I check before approving a surprise-box sample?",
     "Test the reveal mechanism repeatedly, not just once: drawer travel, door hinges, magnetic closure and the way the hidden item sits in its insert. Check internal fit, print registration, edge crush on a packed box and a packed drop test if the box ships directly to a customer."),
    ("Can I add printing, foil or a custom insert?",
     "Yes. Digital and offset printing, lamination, foil stamping, embossing, spot UV and formed or die-cut inserts are common. Confirm how many colours are included in the quoted price, whether a plate or tooling fee applies, and whether the insert is charged separately."),
    ("How do I compare surprise-box suppliers fairly?",
     "Fix the brief first: outer size, number of compartments, reveal structure, board grade and lining, insert type, print colours, certification, MOQ and delivery quantity. Then compare a physical sample and landed cost per usable box. Published claims use different terms, so a like-for-like spec matters more than a headline unit price."),
]


def build_body(prefix, esc):
    P = "@@PREFIX@@"
    lead = """
<h2>What this list covers</h2>
<p>"Surprise box manufacturer" covers several different businesses: a printer of
blind boxes for collectibles, a factory making advent calendar boxes with dozens
of compartments, a designer building a reveal mechanism for a premium gift, a
corrugated supplier producing the outer carton, and a component maker supplying
the formed insert. This guide lists ten verifiable names across those roles and
explains what each one publishes, so you can shortlist on facts rather than on
advertising.</p>
<p>The four standing brands are listed first and are the only suppliers linked
to their own websites in this guide.</p>
"""

    summary = """
<h2>The ten companies at a glance</h2>
<p>Four China-based standing brands open the list, followed by six suppliers with
publicly checkable information: gift-box and advent-calendar factories in southern
China, a high-end Shanghai printer, and a UK thermoforming specialist for recyclable
inserts. Eight of the ten publish a minimum order, a production window or a
named material so you can compare directly.</p>
"""

    method = """
<h2>How the list was assembled</h2>
<p>We looked for companies with public, checkable information: a stated founding
year, a published surprise, blind-box or advent product range, and facts that can
be cross-checked in company pages, registrations, audited platform profiles or
award records. Where a figure is self-reported or differs between pages, the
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
                caption = '<figcaption>Illustrative surprise-box image created for this guide.</figcaption>'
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
<h2>How to compare surprise boxes on the same basis</h2>
<p>A cheaper box is not always cheaper. Give every supplier the same brief,
then compare landed cost and risk.</p>
<ol>
  <li><strong>Fix the structure.</strong> State the outer size, the number of compartments, the reveal mechanism and how the customer opens it. A blind box, a 24-door advent box and a drawer reveal are different products.</li>
  <li><strong>Name the materials.</strong> Ask for the board grade and lining, the insert material and the closure. Relate them to the weight and fragility of what the box will hold.</li>
  <li><strong>Specify the print.</strong> Say how many colours, what surface finishes and whether foil, embossing or spot UV are included in the quoted price. Confirm any plate or tooling fee.</li>
  <li><strong>Add the useful details.</strong> Numbered doors, ribbon pulls, magnetic closures and fitted trays cost little but decide whether the reveal works in real use.</li>
  <li><strong>Check certification.</strong> Ask for certificate numbers and issuing bodies for FSC, ISO, BRCGS or platform-audited claims, not just a badge on a profile page.</li>
  <li><strong>Confirm delivery.</strong> Surprise boxes are bulky and often seasonal. Compare delivered cost, lead time, pack count and any freight charges at your real quantity and required delivery date.</li>
</ol>
<p>For a written brief, see our <a href="%squote.html">quote request page</a>.
Corruline's own minimum is 5,000 units per design; other suppliers in this guide
publish different minimums, so compare at your real volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A reveal structure quoted with no sample, no drawer or hinge detail and no packed trial.</li>
  <li>A headline unit price that excludes inserts, printing, tooling, freight or seasonal surcharges.</li>
  <li>Certification badges with no certificate number, issuing body or expiry date.</li>
  <li>Founding year, factory area or headcount that changes between the supplier's own pages.</li>
  <li>Similar company names presented as one factory — common among gift-box and packaging suppliers in southern China.</li>
</ul>
""" % P

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>Company facts were read from public company pages, registrations, audited
platform profiles, association reports and award records on 21 December 2026.
Only the four standing brands publish their company URLs here; the other six
are credited by source type without a link. Images are original illustrative
renderings created for this guide and remain the property of their creator;
they are not product photos of the named companies.</p>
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
        "name": "Ten surprise box manufacturers with verifiable public information",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(SUPPLIERS),
        "itemListElement": elements
    }
