# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'Top 10 cardboard box manufacturers in China' guide.

Four of the ten profiles are China-based brands included by the user's standing
rule for every Top 10 article (Pakoro, VantaPack, Corruline, Corruva). The other
six are China-based cardboard / corrugated box manufacturers, all distinct from
the companies named in our separate 'carton box manufacturers in China' guide.
All facts were read from the linked official pages on 2026-12-16; self-reported
figures are labelled as such. The order is editorial, not a ranking.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "Jinzhou Yongtai Packaging Co., Ltd. (Yongtai Packaging)",
        "short": "Yongtai Packaging",
        "location": "Jinzhou, Shijiazhuang, Hebei, China",
        "founded": "Not published; the site describes a factory-direct manufacturing operation",
        "best_for": "Insulated and cold-chain corrugated cardboard boxes with laminated liners",
        "image": "cb-yongtai-insulated-box.webp",
        "image_alt": "Kraft corrugated cardboard mailer boxes, one with a reflective metallized PET insulated liner, shown on the Yongtai Packaging website",
        "image_source": "https://www.yongtaipack.com/products",
        "facts": [
            "The official site identifies the company as Jinzhou Yongtai Packaging Co., Ltd., a factory-direct manufacturer in Jinzhou, Shijiazhuang, Hebei.",
            "It states a 20,000+ m2 manufacturing site, four lamination machines, 100+ tons per day of laminated-paper output, an 8,000+ m2 base-paper warehouse and a 10,000+ m2 carton warehouse; these are self-reported figures.",
            "Its product range covers MPET/PET film-laminated base paper, insulated corrugated boxes, EPS-insulated boxes, pizza boxes and custom corrugated boxes including RSC, mailer, shipping and die-cut formats.",
            "The site states a 100M+ pieces per year carton production figure and lists export customers in North America, Europe, the Middle East, Latin America and Asia-Pacific.",
            "Published documentation includes ISO 9001, FSC, EU food-contact related test reports and RoHS; the exact certificate is confirmed per product and material structure.",
            "An FAQ states that selected short-run digital projects can start around 500 pieces while regular custom orders are typically 1,000 pieces or more."
        ],
        "standout": "Material transparency. The supplier explicitly names its reflective liner as metallized PET rather than solid aluminium foil, which helps a buyer specify the structure accurately and avoid a material mix-up.",
        "check": "Capacity and warehouse figures are self-reported. Confirm the liner construction (MPET versus foil), the food-contact test report for the exact structure, and which certificates cover your carton before placing an order.",
        "source": "https://www.yongtaipack.com/",
        "source_label": "Official site, products and factory pages"
    },
    {
        "name": "Forest Packing Group Co., Ltd. (Forest Packing)",
        "short": "Forest Packing",
        "location": "Wenling, Zhejiang, China",
        "founded": "1998 (listed on the Shanghai Stock Exchange, ticker 605500)",
        "best_for": "Large-volume corrugated board and carton programs from a listed paper-to-box group",
        "image": "cb-forest-factory.webp",
        "image_alt": "Headquarters building of Forest Packing Group in Wenling, Zhejiang, shown on the company website",
        "image_source": "https://www.forestpacking.com/cn/index",
        "facts": [
            "The official site identifies the company as Forest Packing Group Co., Ltd., stock code 605500, founded in 1998 and registered in Wenling, Zhejiang.",
            "It reports registered capital of about RMB 414 million, eight subsidiaries, nearly 1,000 mu of land and more than 1,700 employees; these figures come from the company profile.",
            "The business covers containerboard, corrugated board and corrugated cartons, and the site states an annual capacity of nearly 200 million square metres of cartons and 500,000 tons of base paper.",
            "Its quality page lists ISO 9001, ISO 14001, ISO 18001, Lloyd's / GMI, FSC, two-integration certification and China green product certification.",
            "The group is described as a top-20 enterprise in China's paper packaging industry and a vice-chair unit of the China Packaging Federation."
        ],
        "standout": "Public disclosure and integrated scale. A listed paper-to-box group files audited accounts and produces both the base paper and the finished carton, which reduces dependency on external board supply.",
        "check": "Most products and customers shown are domestic. Ask the export team which subsidiary and plant will serve an overseas order, confirm export documentation and whether the stated capacity covers cartons or board.",
        "source": "https://www.forestpacking.com/cn/index",
        "source_label": "Official company profile (Chinese)"
    },
    {
        "name": "Fushan Paper Packaging (Fushan Paper)",
        "short": "Fushan Paper",
        "location": "Ningbo, Zhejiang, China (six production bases across China plus one in Malaysia)",
        "founded": "1987",
        "best_for": "Heavy-duty triple-wall cartons and paper-to-wood export packaging",
        "image": "cb-fushan-heavy-carton.webp",
        "image_alt": "Heavy-duty double-wall corrugated cardboard shipping carton with internal partitions shown on the Fushan Paper website",
        "image_source": "https://www.fushanpaper.com/en",
        "facts": [
            "The official About page states Fushan Paper was founded in 1987 and has more than 30 years of packaging experience.",
            "It describes six production bases in China plus one overseas manufacturing facility in Malaysia, and lists 18 corrugated-board production lines, seven linkage lines and ten digital printing machines.",
            "The site states an annual corrugated-board capacity above 900 million square metres and more than 1,800 employees; these are self-reported figures.",
            "Its product range covers heavy-duty corrugated boxes (AAA seven-layer and AA five-layer board), colour printing, digital printing, paper-wood integrated boxes, wooden pallets and laminated greyboard.",
            "Quality assurance listed on the site includes quality management system certification, ISTA laboratory accreditation, green product certification and Bureau Veritas."
        ],
        "standout": "Heavy-duty and paper-replaces-wood focus. Buyers shipping machinery or dense industrial goods can discuss AAA/AA board and paper-wood hybrid crates with the same group.",
        "check": "Group scale figures are self-reported and some are stated in Chinese. Confirm the legal entity that will invoice you, the exact board grade and the certificate scope for the named production base.",
        "source": "https://www.fushanpaper.com/en/about",
        "source_label": "Official About page"
    },
    {
        "name": "HuaJie Packaging Technology (Shenzhen) Co., Ltd. (HuaJie Packaging)",
        "short": "HuaJie Packaging",
        "location": "Longgang and Pingshan Districts, Shenzhen, Guangdong, China",
        "founded": "January 2014",
        "best_for": "Structure-designed corrugated cardboard boxes, colour boxes and retail displays",
        "image": "cb-huajie-press.webp",
        "image_alt": "Die-cutting and printing press on the production floor of HuaJie Packaging in Shenzhen",
        "image_source": "http://hjpackaging.com.cn/en",
        "facts": [
            "The official English site states HuaJie Packaging Technology (Shenzhen) Co., Ltd. was established in January 2014 in Shenzhen.",
            "It offers one-stop custom packaging: structure and graphic design, sample making, performance testing, production, assembly and transportation for corrugated cardboard boxes, colour boxes, PDQs and display racks.",
            "The site lists flexo and offset printing, a full set of testing instruments for print suitability, physical strength and chemical properties, and states ISO9000, FSC and G7 certifications.",
            "Its headquarters is given at No. 31 Taihe Road, Pingdi Street, Longgang District, with a branch in the Baoshan Fourth Industrial Zone, Pingshan District.",
            "Business contacts and direct phone numbers are published, and the site describes a customer base served from design through delivery."
        ],
        "standout": "In-house structural design and testing. Buyers who need a custom die structure or a display-ready carton can ask for dielines and physical test data before production.",
        "check": "Certifications are stated on the site; ask for current certificate copies and confirm the scope covers the product you are buying. Request test reports tied to your own board grade and load requirement.",
        "source": "http://hjpackaging.com.cn/en",
        "source_label": "Official English site"
    },
    {
        "name": "Haining Jiashun Packaging Co., Ltd. (Jiashun Packaging)",
        "short": "Jiashun Packaging",
        "location": "Jiaxing, Zhejiang, China",
        "founded": "2018",
        "best_for": "Corrugated shipping cartons for e-commerce, produce and industrial goods",
        "image": "cb-jiashun-carton.webp",
        "image_alt": "Printed corrugated cardboard shipping cartons stacked inside the Jiashun Packaging workshop in Zhejiang",
        "image_source": "https://www.jiashunpack.com/corrugated-boxes",
        "facts": [
            "The official site states Haining Jiashun Packaging Co., Ltd. was established in 2018 in Jiaxing, Zhejiang, starting with a 1,200 m2 workshop and four employees.",
            "Its corrugated range includes printed kraft cartons, printable cardboard boxes, e-commerce shipping boxes, produce and agricultural cartons, and industrial and building-material packaging boxes.",
            "One product page describes 3-ply/5-ply high-strength corrugated board with a bursting strength of 120 kPa or above and a compressive load of 30-80 kg; treat these as supplier-stated figures.",
            "The site states the company integrates R&D, production and quality control, and serves e-commerce logistics, food, electronics, cosmetics, pharmaceuticals and industrial sectors.",
            "A banner on the site lists 1,200+ m2 workshop area and 8+ years of production experience."
        ],
        "standout": "A broad, clearly listed carton catalogue. Buyers shipping produce, lighting or building materials can match a container style to the product rather than adapting a generic mailer.",
        "check": "The 2018 founding date and the '8+ years' banner are not consistent; resolve this in writing. Ask for ECT or burst test reports for the exact board grade and confirm food-contact inks for produce cartons.",
        "source": "https://www.jiashunpack.com/corrugated-boxes",
        "source_label": "Official site and corrugated boxes page"
    },
    {
        "name": "Dongguan Hengyu Packaging Co., Ltd. (Hengyu Packaging)",
        "short": "Hengyu Packaging",
        "location": "Dongguan, Guangdong, China",
        "founded": "September 2005",
        "best_for": "General cartons, waterproof cartons and paper pallets for industrial supply chains",
        "image": "cb-hengyu-boxes.webp",
        "image_alt": "Assorted plain kraft corrugated cardboard cartons shown on the Dongguan Hengyu Packaging website",
        "image_source": "http://www.hypkg.com/",
        "facts": [
            "The official Chinese site states Dongguan Hengyu Packaging Co., Ltd. was established in September 2005.",
            "It develops, designs, produces and sells paper pallets, cartons, plastic hollow-board boxes, paper cushioning, protective corner board, PET strapping, PP strapping and LLDPE stretch film.",
            "Its product categories include standard cartons, waterproof and moisture-resistant cartons, eco-friendly cartons, paper pallets and paper corner protectors.",
            "The site lists in-house packaging machinery including high-speed three-colour printing and slotting machines, automatic box-gluing machines and paper compression testing equipment.",
            "Content on the site discusses carton compression and stacking test standards, indicating in-house strength testing activity."
        ],
        "standout": "Supply-chain cost focus. The supplier positions itself around optimising packaging to lower total supply-chain cost, which suits buyers consolidating cartons, pallets and protective products from one factory.",
        "check": "The site is primarily Chinese and publishes little export detail. Confirm English-language export support, the legal entity on the quotation, carton test values and any waterproof treatment compliance for your market.",
        "source": "http://www.hypkg.com/",
        "source_label": "Official company site (Chinese)"
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based cardboard box supplier",
        "founded": "2005",
        "best_for": "Low-MOQ printed cardboard boxes, mailers and folding cartons for market trials",
        "image": "pakoro-corrugated-boxes.webp",
        "image_alt": "Stacked corrugated cardboard cartons with Pakoro branding shown on the Pakoro website",
        "image_source": "https://pakoro.com/wp-content/uploads/2025/06/corrugated-box.webp",
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors, 8+ designers and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing / debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons, cake and chocolate boxes and paper bags.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published MOQ of 500 pieces is useful for a brand testing a printed cardboard box or mailer before committing to a full container programme.",
        "check": "Pakoro's catalogue mixes corrugated cartons with rigid boxes and paper bags. Confirm which items are corrugated, which liner grades are offered and the certificate numbers before an RFQ.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based cardboard box supplier",
        "founded": "2012",
        "best_for": "Audited cardboard boxes with published ECT, tolerances and test reports",
        "image": "vantapack-corrugator.webp",
        "image_alt": "Corrugator line inside the VantaPack factory in Shenzhen",
        "image_source": "https://vantapack.com/media/vantapack-factory-corrugator.webp",
        "facts": [
            "The website describes VantaPack as a corrugated cardboard box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance. The die library is stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard RSC production."
        ],
        "standout": "The most technically explicit entry. Publishing machine widths, tolerances and named test protocols lets a buyer ask precise questions instead of accepting generic strength claims.",
        "check": "All capacity and certification figures are self-reported. Ask for liner grade, ECT / BCT reports and test conditions tied to your carton size and shipping route.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based cardboard box supplier",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "best_for": "Specification-led cardboard boxes from a corrugated-only factory brand",
        "image": "corruline-factory-floor.webp",
        "image_alt": "Corrugated packaging production floor shown on the Corruline website",
        "image_source": "https://corruline.com/assets/img/factory-floor.webp",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging. It does not sell rigid boxes, jewellery boxes, gift boxes or paper bags.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, produce packaging, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clearly defined specification workflow. Buyers needing shipping cartons or outer cases can keep the RFQ to one packaging family.",
        "check": "Because the site withholds unverified certificates and scale figures, ask for the legal entity, certificate numbers and a factory audit before treating those items as confirmed.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based cardboard box supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk cardboard cartons and mailers with in-house corrugation",
        "image": "corruva-production-floor.webp",
        "image_alt": "Corruva production floor with corrugated board and paper rolls in Shenzhen",
        "image_source": "https://corruva.com/assets/img/hero-factory.webp",
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression / burst / drop testing and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons."
        ],
        "standout": "A straightforward bulk-order proposition: clear MOQ, in-house board production and a shipping and mailer carton range built for export.",
        "check": "No founding year or certificate numbers are published on the reviewed pages. Ask for the business licence, compression and burst test reports and FSC certificate scope before ordering.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    }
]

FAQ = [
    ["Who are the top cardboard box manufacturers in China?",
     "There is no single official ranking. This guide lists ten suppliers with a publicly accessible website, an explicit corrugated cardboard box product range and at least some checkable company or production information. Six are independent Chinese cardboard box factories; four are China-based brands included by our standing Top 10 rule. The order is editorial and is not a revenue ranking."],
    ["What is the difference between a cardboard box and a carton box?",
     "In B2B packaging the two terms are used almost interchangeably for corrugated fibreboard shipping containers. 'Cardboard' is the common buyer term; 'carton' is the trade term. Both usually mean single, double or triple-wall corrugated board. Rigid greyboard gift boxes are a different product and should be specified separately."],
    ["Which Chinese cardboard box factory is best for heavy-duty shipping?",
     "Start with suppliers that publish board construction and test capability. Fushan Paper lists AAA seven-layer and AA five-layer board, Forest Packing produces its own base paper and board, and VantaPack publishes an in-house ISTA testing lab. Confirm ECT or BCT values for the exact board you intend to buy."],
    ["What MOQ should I expect from a cardboard box manufacturer in China?",
     "It varies widely. In this guide Pakoro publishes 500 pieces, Yongtai says selected digital short runs can start around 500 pieces, while VantaPack, Corruline and Corruva publish 5,000 pieces. Always compare unit price at the same volume, because a lower MOQ often means a higher unit cost."],
    ["How do I verify a Chinese cardboard box factory is real?",
     "Check the legal entity name, factory address, business licence, certificate numbers and audit reports. Ask for a live video tour or a third-party inspection, and compare the factory address on the quotation with the address on the certificate."],
    ["Which certifications matter for corrugated cardboard boxes?",
     "For general packaging, ISO 9001 describes the quality management system and FSC Chain of Custody covers fibre sourcing. For food or produce cartons, ask for food-contact or migration test reports for the specific inks and liners. BRCGS or ISO 22000 apply mainly where the supplier handles food packing, not ordinary empty cartons."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."],
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">China produces more corrugated cardboard boxes than any other "
        "country, but only a subset of factories publishes enough verifiable detail for an "
        "overseas buyer to shortlist them safely. This guide names ten of them, explains what "
        "each one publicly claims, and flags the questions to ask before sending an RFQ. It is "
        "written for importers, packaging distributors and brand procurement teams, not for "
        "retail shoppers.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For integrated paper-to-box scale, consider <strong>Forest Packing</strong> and
  <strong>Fushan Paper</strong>. For insulated and cold-chain formats, look at
  <strong>Yongtai Packaging</strong>. For structure design and displays, review
  <strong>HuaJie Packaging</strong>; for e-commerce and produce cartons,
  <strong>Jiashun Packaging</strong>; and for cartons plus paper pallets,
  <strong>Hengyu Packaging</strong>. Our four standing China-based brands are
  <strong>Pakoro</strong> (low-MOQ trials), <strong>VantaPack</strong> (audited technical data),
  <strong>Corruline</strong> (corrugated-only specification process) and
  <strong>Corruva</strong> (bulk cartons). None is a fit until board grade, ECT / BCT,
  artwork, quantity and destination are confirmed in writing.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has ten China-based suppliers. Six are independent cardboard box factories;
four are China-based brands included under our standing Top 10 rule. We used three filters:
(1) a live official website at the time of research, (2) an explicit corrugated cardboard
box product range, and (3) at least one checkable detail such as a factory address,
equipment list, certification, capacity figure, stock code or published MOQ. The six
independent factories here are different from those named in our separate
<a href="@@PREFIX@@resources/top-carton-box-manufacturers-china.html">carton box
manufacturers in China</a> guide. Research date: 16 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site states&quot; or &quot;self-reported&quot; come from the supplier. Figures from a stock
exchange filing carry more weight than marketing text, but all figures should be re-checked
before you commit an order.</p>
<p class="disclaimer">Published by Corruline at
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a>. Four supplier
profiles in every Top 10 article are reserved for
<a href="https://pakoro.com" target="_blank" rel="noopener">pakoro.com</a>,
<a href="https://vantapack.com" target="_blank" rel="noopener">vantapack.com</a>,
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a> and
<a href="https://corruva.com" target="_blank" rel="noopener">corruva.com</a>. None of these
sites paid for inclusion or ranking.</p>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/top-carton-box-manufacturers-china.html">carton box manufacturers in China</a>,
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
<thead><tr><th>#</th><th>Supplier</th><th>Location</th><th>Best fit</th><th>Founding / experience detail</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(rows)

    profiles = ['<h2>Supplier profiles</h2>']
    for i, s in enumerate(SUPPLIERS, 1):
        parts = [f'<section class="supplier" id="s{i}">']
        parts.append(f'<h3>{i}. {e(s["short"])}</h3>')
        parts.append(
            '<p class="supplier-meta"><strong>Location:</strong> %s &nbsp;|&nbsp; '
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
<h2>How to compare quotations on the same basis</h2>
<p>A lower unit price is not automatically cheaper. Give every factory the same brief, then
compare landed cost and risk.</p>
<ol>
  <li><strong>Inside dimensions and box style.</strong> State length x width x height in
  millimetres, plus the style (RSC, mailer, die-cut) and whether boxes ship flat.</li>
  <li><strong>Board construction.</strong> Specify flute, wall count, liner grade and the
  target ECT or burst value. Ask for the test method and the lab that performed it.</li>
  <li><strong>Load and stack.</strong> Give product weight, stack height, storage humidity and
  mode of transport. A strength number without these conditions is not meaningful.</li>
  <li><strong>Print and finish.</strong> State print process, number of colours, coverage,
  Pantone references and whether the inside is printed. Lamination can affect recyclability.</li>
  <li><strong>Quantity and tooling.</strong> List quantities per SKU separately. Ask exactly
  which costs cover plates, dies, samples and freight.</li>
  <li><strong>Destination and terms.</strong> Confirm Incoterms, port of loading, documents and
  inspection rights before paying a deposit.</li>
</ol>
<p>For a deeper spec template, see our
<a href="@@PREFIX@@quote.html">quote request page</a>. Corruline's own minimum is 5,000 units
per design; other suppliers in this guide publish different minimums, so compare at your real
volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>The factory address on the quotation does not match the address on the certificate.</li>
  <li>Certificate numbers are given but no document can be produced, or the scope covers only
  trading rather than manufacturing.</li>
  <li>Strength claims are given as a single number with no board grade, test standard or
  stacking conditions.</li>
  <li>Product photos from unrelated companies are reused as the supplier's own work.</li>
  <li>A &quot;factory&quot; cannot provide a live video tour, inspection records or loading
  photos.</li>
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

    return (lead + summary + method + table + "".join(profiles) + checklist + faq_html + sources).replace(
        "@@PREFIX@@", prefix)


def itemlist_schema(site_url):
    return {
        "@type": "ItemList",
        "name": "Ten cardboard box manufacturers in China with verifiable public information",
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
