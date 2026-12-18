# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'Top 10 cosmetic gift box manufacturers' guide.

Four of the ten profiles are the standing brands included in every Top 10
article (Pakoro, VantaPack, Corruline, Corruva). The other six are real
cosmetic / rigid gift box manufacturers in Italy, the United States, China and
Vietnam, selected for having a live official site with checkable company facts.
All facts were read from the linked official pages on 2026-12-17; self-reported
figures are labelled as such. The order is editorial, not a ranking.

Honesty note: rigid gift boxes (greyboard wrapped in art paper) and corrugated
shipping cartons are different products. Corruline, VantaPack and Corruva are
corrugated specialists; their profiles state that fit plainly rather than
claiming rigid-box capability they do not publish.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "Pozzoli S.p.A.",
        "short": "Pozzoli",
        "location": "Italy (headquarters and production in Europe)",
        "founded": "1968",
        "best_for": "Prestige fragrance and cosmetics rigid boxes, folding boxes and gift sets",
        "image": "cg-pozzoli-thalgo-boxes.webp",
        "image_alt": "Gold and white printed cosmetic gift boxes made by Pozzoli for the Thalgo brand, shown on the Pozzoli website",
        "image_source": "https://pozzolispa.com/en/cosmetics-perfumery-packaging/",
        "facts": [
            "The official site states Pozzoli was founded in 1968 and describes itself as a maker of tailor-made packaging with a focus on cosmetics and perfumery.",
            "For the beauty sector it lists rigid boxes, folding boxes and gift sets, and states that minimum order quantity varies from a few hundred to several thousand pieces depending on design, materials and complexity.",
            "Named beauty work on its portfolio includes box sets for L'OCCITANE, the Cosmic fragrance box sets for Kylie Jenner, Advent packaging for Dr. Vranjes Firenze and packaging for Thalgo and Obvious Parfumes.",
            "It publishes patented structures including B-lock, Twist2Open and Flat Box, and lists finishes such as high-deposit UV, soft-touch varnish, sculptured embossing, special hot foils and PLA lamination.",
            "FSC or PEFC-certified products, recycled materials and compostable inks are available on request. Its in-house quality department states spectrophotometer, transport, drop, Amazon Shipping, light-chamber and climate-chamber testing.",
            "The site states around four weeks on average for design, prototyping and production kick-off on a luxury project."
        ],
        "standout": "Patented structural designs and a named beauty-brand portfolio. Buyers can ask for a specific patented opening or gift-set format rather than a generic rigid box.",
        "check": "This is a premium European supplier, so MOQ, unit cost and lead time will differ sharply from an Asian factory. Confirm which plant makes your order, the exact patent licence and the certification scope before an RFQ.",
        "source": "https://pozzolispa.com/en/cosmetics-perfumery-packaging/",
        "source_label": "Official cosmetics and perfumery page"
    },
    {
        "name": "Teal Packaging",
        "short": "Teal Packaging",
        "location": "United States (US-based supplier, ships within the US)",
        "founded": "Not published; the site describes a US custom packaging supplier",
        "best_for": "Low-volume and no-minimum luxury skincare rigid boxes for US beauty brands",
        "image": "cg-teal-skincare-rigid-box.webp",
        "image_alt": "Red two-piece rigid gift box with green interior and a printed brand logo shown on the Teal Packaging website",
        "image_source": "https://tealpackaging.com/product/luxury-skincare-packaging",
        "facts": [
            "The product page describes Teal Packaging as a US-based supplier of made-to-order rigid setup boxes, folding cartons, drawer boxes, shopping bags and pouches for beauty products.",
            "Rigid setup boxes are stated to have no minimum order; most other products, including folding cartons, start at 50 units. Bulk pricing is stated from about USD 0.44 per unit.",
            "Specifications listed are 1.5-2.5 mm wrapped rigid chipboard, full-colour CMYK printing, magnetic flap or lift-off lid, and foam or EVA cavity inserts for bottles and jars.",
            "Finishing options include soft-touch lamination, foil stamping, emboss and deboss, spot UV and ribbon pull; an FSC-certified paper option is offered.",
            "Standard production is stated at about 7 business days after proof approval, with a rush option on qualified jobs. Free design help and free US shipping are included; a sample kit costs USD 50 and is credited to the first order.",
            "The page lists contact details of info@tealpackaging.com and a US phone number."
        ],
        "standout": "No minimum on rigid boxes and fast domestic turnaround. This suits a small US beauty brand testing a premium box without committing to a container-load order.",
        "check": "Free shipping is US-only. If you are outside the United States, confirm international freight and whether the quoted lead time still applies. Verify the FSC document scope for the specific paper used.",
        "source": "https://tealpackaging.com/product/luxury-skincare-packaging",
        "source_label": "Official luxury skincare packaging page"
    },
    {
        "name": "Fullbright Industry Co., Ltd.",
        "short": "Fullbright",
        "location": "Dongguan, Guangdong, China and Hai Phong, Vietnam",
        "founded": "2009",
        "best_for": "One-stop cosmetic and gift packaging with a China plant and a Vietnam alternative origin",
        "image": "cg-fullbright-factory.webp",
        "image_alt": "Fullbright factory building with the company logo, shown on the Fullbright official website",
        "image_source": "http://www.paper-products.com.cn/",
        "facts": [
            "The official site identifies the company as Fullbright Industry Co., Ltd., established in 2009, with two manufacturing sites in Dongguan, China and Hai Phong, Vietnam.",
            "It states about 215,000 square feet of total area, 300+ sets of equipment and OEM packaging for 600+ brands; these are self-reported figures.",
            "Its product range covers cosmetic packaging boxes, wine, candle, jewellery, electronic, food and apparel packaging, plus greeting cards and paper bags.",
            "The site lists FSC, ISO 9001, BSCI, SEDEX, Disney FAMA, NBCU, LVMH and Macy's among its certifications and customer compliance programmes.",
            "It states a 24-hour mock-up sampling service and delivery within seven days at the fastest, with quality checks at incoming material, production and final inspection.",
            "The Vietnam plant is described as an alternative-origin hub with Vietnam certificate of origin available, managed on site by the Chinese team."
        ],
        "standout": "Dual-country production. A brand facing tariff exposure on China-origin goods can ask for the Vietnam origin line while keeping the same management system and audit standards.",
        "check": "Capacity, brand counts and speed figures are self-reported. Confirm which factory produces your order, the exact certificate numbers and what the Vietnam certificate of origin covers for your product.",
        "source": "http://www.paper-products.com.cn/",
        "source_label": "Official company website"
    },
    {
        "name": "Yongjian (cosmetic rigid box manufacturer)",
        "short": "Yongjian",
        "location": "China (factory-direct cosmetic rigid box manufacturer)",
        "founded": "Not published; the site states 25 years of in-house paper packaging production",
        "best_for": "Factory-direct magnetic, two-piece and drawer rigid boxes for skincare and makeup sets",
        "image": "cg-yongjian-cosmetic-rigid-box.webp",
        "image_alt": "Open cream-and-serum cosmetic gift set in a fitted rigid box with a moulded insert, shown on the Yongjian website",
        "image_source": "https://yongjianbox.com/cosmetic-rigid-boxes",
        "facts": [
            "The official page describes Yongjian as a cosmetic rigid box manufacturer and OEM/ODM supplier producing magnetic, two-piece and drawer structures for skincare, makeup and beauty brands.",
            "It states 25 years of in-house paper packaging production, with printing, cutting, folding, assembly and packing done in its own factory rather than by a trading company.",
            "Insert options listed include die-cut EVA, moulded pulp, flocked trays and velvet-wrapped board, engineered to jar, dropper, compact and tube drawings.",
            "Materials stated include 1200-2000 gsm greyboard core, 128-157 gsm coated art paper wrap, and specialty wraps such as linen, laid, metallic and soft-touch paper; finishes include foil stamping, embossing and spot UV.",
            "The site lists FSC certification, ISO 9001, low MOQ and three-day sampling, with a stated 10-15 day lead time.",
            "It also offers recycled-content greyboard, kraft wraps and moulded pulp inserts as lower-plastic options."
        ],
        "standout": "Insert engineering is treated as part of the box design. Buyers shipping glass droppers or compacts can have the cavity built to the component drawing instead of adding loose filler.",
        "check": "The page gives no legal entity name or factory address. Ask for the business licence, the exact certificate numbers and a physical sample with your real components before placing a bulk order.",
        "source": "https://yongjianbox.com/cosmetic-rigid-boxes",
        "source_label": "Official cosmetic rigid boxes page"
    },
    {
        "name": "Dongguan Topvisio Packaging Co., Ltd. (Topvisio)",
        "short": "Topvisio",
        "location": "Dongguan, Guangdong, China",
        "founded": "2010",
        "best_for": "Export-oriented rigid gift boxes with PPWR and FSC documentation for EU retail",
        "image": "cg-topvisio-inspection.webp",
        "image_alt": "Automated quality inspection machine on the Topvisio gift box production floor in Dongguan",
        "image_source": "http://topvisio.com/",
        "facts": [
            "The official site identifies the company as Dongguan Topvisio Packaging Co., Ltd., a custom luxury gift box manufacturer in Dongguan, Guangdong, in business since 2010.",
            "It states 14+ automated lines, a 20,000 m2 production floor, 400+ skilled workers and eight packaging designers; these are self-reported figures.",
            "Its cosmetic and skincare range covers holiday gift boxes, anniversary editions and PR boxes for prestige beauty brands, with magnetic, drawer and book-style closures.",
            "The site states samples are ready in seven working days and says production runs at ISO 9001, ISO 14001 and SEDEX audited facilities, with FSC on request.",
            "It says PPWR compliance documentation is prepared for orders shipped into the EU and chain-of-custody documentation for certified orders.",
            "The site says it serves beauty, wine, chocolate and luxury brands across Europe, North America and the Middle East."
        ],
        "standout": "Documentation focus for regulated markets. Buyers selling into the EU can ask for PPWR and FSC paperwork as part of the order rather than after it.",
        "check": "Company scale and audit claims are self-reported. Confirm the legal entity, the named audit body and certificate numbers, and whether PPWR documentation applies to your specific box and market.",
        "source": "http://topvisio.com/",
        "source_label": "Official company website"
    },
    {
        "name": "Caiye Packaging",
        "short": "Caiye Packaging",
        "location": "China and Vietnam (production in both countries)",
        "founded": "Not published; the site states over 20 years of experience",
        "best_for": "Magnetic gift sets and luxury skincare packaging with a China or Vietnam production option",
        "image": "cg-caiye-magnetic-gift-box.webp",
        "image_alt": "Black two-piece rigid magnetic gift box with gold foil logo shown on the Caiye Packaging website",
        "image_source": "https://packyourbrand.com/custom-cosmetic-packaging",
        "facts": [
            "The official page describes Caiye Packaging as a maker of custom cosmetic packaging for beauty brands in Europe, North America and the Middle East, with over 20 years of experience.",
            "Structures stated in-house include magnetic closure rigid boxes, lift-off lid boxes, drawer boxes, folding cartons and flip-top boxes for fragrance samples.",
            "Materials listed include FSC-certified paperboard or greyboard wrapped in printed art paper, with soft-touch or gloss lamination, spot UV, hot foil stamping, embossing and custom-colour EVA or foam inserts.",
            "The site lists ISO 9001, FSC chain of custody, BSCI and SMETA certification, and in-process quality checks during printing, die-cutting and assembly plus a final inspection.",
            "Its stated standard minimum is 1,000 units per SKU, and it offers an unprinted white sample first, then a printed sample before mass production.",
            "It states production from both China and Vietnam facilities, giving brands flexibility on origin and tariffs for EU and UK orders."
        ],
        "standout": "A clear sampling sequence and a stated per-SKU minimum. A brand can confirm structure with a white sample before paying for printed tooling.",
        "check": "The page gives no legal entity name or plant address, and the 1,000-unit figure is self-reported. Confirm which facility makes the order, the certificate scope and the definition of one SKU before an RFQ.",
        "source": "https://packyourbrand.com/custom-cosmetic-packaging",
        "source_label": "Official cosmetic packaging page"
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Low-MOQ printed folding cartons and boxes for beauty market trials",
        "image": "pakoro-corrugated-boxes.webp",
        "image_alt": "Printed folding cartons in a coordinated collectible series, illustrative product image",
        "image_source": "https://pakoro.com/",
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors, 8+ designers and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing / debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons, cake and chocolate boxes and paper bags.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece MOQ is useful for a beauty brand testing printed cartons or a mailer before committing to a full production run.",
        "check": "Pakoro's catalogue mixes corrugated cartons with folding cartons and paper bags. Confirm whether your cosmetic gift box is a rigid box or a folding carton, which materials are offered and the certificate numbers before an RFQ.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Audited corrugated outer cartons with published ECT and test data for beauty shipments",
        "image": "vantapack-corrugator.webp",
        "image_alt": "Corrugated display trays and shipping cartons, illustrative product image",
        "image_source": "https://vantapack.com/",
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance. The die library is stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The most technically explicit entry. Published machine widths, tolerances and named test protocols let a buyer protect a rigid gift box in transit with a specified outer carton.",
        "check": "VantaPack publishes corrugated carton capability, not rigid gift boxes. Treat it as an outer-carton supplier, and ask for ECT or BCT reports tied to your export route.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "best_for": "Specification-led corrugated shipping cartons and mailers for beauty gift sets - not rigid boxes",
        "image": "corruline-factory-floor.webp",
        "image_alt": "Corrugated mailer and shipping boxes with protective inserts, illustrative product image",
        "image_source": "https://corruline.com/",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging. It does not sell rigid boxes, jewellery boxes, gift boxes or paper bags.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, produce packaging, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. Cosmetic brands can use Corruline for the corrugated shipper or mailer that carries a rigid gift set.",
        "check": "Corruline does not publish rigid gift box capability, so do not request a wrapped greyboard box from it. Ask for the legal entity and certificate numbers if those matter to your retail buyer.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk corrugated mailers and cartons with in-house corrugation for cosmetic e-commerce",
        "image": "corruva-production-floor.webp",
        "image_alt": "Bulk corrugated cartons and mailer boxes, illustrative product image",
        "image_source": "https://corruva.com/",
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression / burst / drop testing and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons."
        ],
        "standout": "A straightforward bulk-order proposition: clear MOQ, in-house board production and a shipping and mailer carton range suited to cosmetic e-commerce dispatch.",
        "check": "Corruva publishes corrugated cartons rather than rigid gift boxes. Ask for the business licence, compression and burst test reports and FSC certificate scope before ordering.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    }
]

FAQ = [
    ["Who are the top cosmetic gift box manufacturers?",
     "There is no single official ranking. This guide lists ten suppliers with a live official website, an explicit cosmetic or gift box product range and at least some checkable company detail. Six are independent cosmetic and rigid box manufacturers in Italy, the United States, China and Vietnam; four are standing China-based brands included by our Top 10 rule. The order is editorial and is not a revenue ranking."],
    ["What is the difference between a rigid gift box and a folding carton?",
     "A rigid gift box is a thick greyboard shell wrapped in printed paper, supplied assembled with a lift-off lid, magnetic flap or drawer. A folding carton is a thinner paperboard box shipped flat and folded at the packing line. Rigid boxes feel more premium and cost more per unit and in freight; folding cartons suit high-volume SKUs."],
    ["Why are some suppliers in this list corrugated box makers rather than rigid box makers?",
     "Four profiles are reserved under our standing Top 10 rule. Pakoro offers printed cartons and mailers, while VantaPack, Corruline and Corruva publish corrugated capability, not wrapped rigid gift boxes. We state that fit plainly: use them for the outer shipper, mailer or protective carton, and use a rigid-box specialist for the presentation box."],
    ["What MOQ should I expect for custom cosmetic gift boxes?",
     "It varies widely. Teal Packaging states no minimum on rigid boxes and 50 units on most other products; Pakoro publishes 500 pieces; Caiye Packaging states 1,000 units per SKU; VantaPack, Corruline and Corruva publish 5,000 pieces. Compare unit price at your real volume, because a lower MOQ often means a higher unit cost."],
    ["Which certifications matter for cosmetic packaging?",
     "ISO 9001 covers the quality management system and FSC Chain of Custody covers fibre sourcing. BSCI or SMETA relate to social compliance. A supplier's own retail customer approvals, such as LVMH or Disney FAMA programmes, are project-specific and should not be assumed to cover your order. Ask for the exact certificate and its scope."],
    ["Can I get a physical sample before mass production?",
     "Yes, and you should. Pozzoli states at least one physical sample before production, Caiye offers a white sample then a printed sample, and most suppliers in this guide will make one. Test the sample with your real bottles, jars or compacts in the insert, and check closure, rub resistance and colour against your brand standard."],
    ["How do I verify a cosmetic gift box manufacturer is real?",
     "Check the legal entity name, factory address, business licence, certificate numbers and audit reports. Ask for a live video tour or a third-party inspection, and compare the factory address on the quotation with the address on the certificate. Be cautious of sites that use unrelated stock photos as factory evidence."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">Cosmetic gift boxes are a different product from shipping cartons: "
        "they are presentation packaging, usually a greyboard shell wrapped in printed paper "
        "with a fitted insert for bottles, jars or palettes. This guide names ten manufacturers "
        "with a publicly accessible site and at least some checkable detail, explains what each "
        "one publishes, and flags the questions to ask before sending an RFQ. It is written for "
        "beauty brands, importers and packaging buyers, not for retail shoppers.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For prestige fragrance and patented structures, look at <strong>Pozzoli</strong> in Italy.
  For no-minimum rigid boxes and fast US delivery, consider <strong>Teal Packaging</strong>.
  For dual China-Vietnam production, review <strong>Fullbright</strong> and
  <strong>Caiye Packaging</strong>; for engineered cosmetic inserts, <strong>Yongjian</strong>;
  and for EU documentation, <strong>Topvisio</strong>. Our four standing brands are
  <strong>Pakoro</strong> (low-MOQ cartons), <strong>VantaPack</strong>, <strong>Corruline</strong>
  and <strong>Corruva</strong> (audited, specification-led and bulk corrugated outer cartons) —
  these three publish corrugated capability, not wrapped rigid gift boxes. Confirm structure,
  insert, MOQ, finish and destination in writing before ordering.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has ten suppliers: six independent cosmetic and rigid box manufacturers in Italy,
the United States, China and Vietnam, and four China-based brands included under our standing
Top 10 rule. We used three filters: (1) a live official website at the time of research,
(2) an explicit cosmetic, gift box or packaging product range, and (3) at least one checkable
detail such as a founding year, factory area, equipment list, certification, named client or
published MOQ. Research date: 17 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site states&quot; or &quot;self-reported&quot; come from the supplier. Figures from an
audited report carry more weight than marketing text, but all figures should be re-checked
before you commit an order. Rigid gift boxes and corrugated shipping cartons are separate
products and are labelled as such throughout.</p>
<p class="disclaimer">Published by Corruline at
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a>. Four supplier
profiles in every Top 10 article are reserved for
<a href="https://pakoro.com" target="_blank" rel="noopener">pakoro.com</a>,
<a href="https://vantapack.com" target="_blank" rel="noopener">vantapack.com</a>,
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a> and
<a href="https://corruva.com" target="_blank" rel="noopener">corruva.com</a>. None of these
sites paid for inclusion or ranking.</p>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/top-best-box-companies.html">best box companies</a>,
<a href="@@PREFIX@@resources/top-cardboard-box-manufacturers-china.html">cardboard box manufacturers in China</a> and
<a href="@@PREFIX@@resources/source-from-china.html">sourcing packaging from China</a>.</p>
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
                '<figcaption>Illustrative product image. Visit <a href="%s" target="_blank" rel="noopener">%s</a> '
                'for official products and specifications.</figcaption></figure>'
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
  <li><strong>Structure and style.</strong> State whether you need a wrapped rigid box, a folding
  carton or a corrugated mailer, and name the closure: lift-off lid, magnetic flap or drawer.</li>
  <li><strong>Insert and components.</strong> Send drawings or samples of your bottles, jars,
  compacts and tubes. Specify EVA, moulded pulp or flocked tray, and test the fit yourself.</li>
  <li><strong>Board and finish.</strong> Specify greyboard weight, wrap paper, lamination, foil,
  emboss and spot UV. Note that lamination and plastic inserts can affect recyclability.</li>
  <li><strong>Print and brand standard.</strong> State CMYK or Pantone, coverage, inside print and
  your brand's colour tolerance. Ask who proofs the ingredient and net-content panels.</li>
  <li><strong>Quantity and tooling.</strong> List quantities per SKU separately. Ask exactly which
  costs cover dielines, plates, moulds, samples and freight.</li>
  <li><strong>Origin and terms.</strong> Confirm which factory and country produce the order,
  Incoterms, documents, certificate scope and inspection rights before paying a deposit.</li>
</ol>
<p>For a specification template, see our
<a href="@@PREFIX@@quote.html">quote request page</a>. Corruline's own minimum is 5,000 units
per design; other suppliers in this guide publish different minimums, so compare at your real
volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>The page shows a rigid box portfolio but the quotation is for a corrugated carton, or the
  other way round.</li>
  <li>Factory photos are unrelated stock images, or the address on the quotation does not match
  the address on the certificate.</li>
  <li>Certificate numbers are given but no document is produced, or the scope covers trading
  rather than manufacturing.</li>
  <li>A sample is made on a different line from bulk production, or no physical sample is offered
  at all.</li>
  <li>A "no minimum" offer is quoted without a unit price at your actual quantity and shipping
  cost.</li>
</ul>
"""

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>All company facts were read from the linked pages on 17 December 2026. Supplier images remain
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
        "name": "Ten cosmetic gift box manufacturers with verifiable public information",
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
