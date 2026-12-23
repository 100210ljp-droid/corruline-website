# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'Top 10 corrugated display manufacturers' guide.

Four of the ten profiles are the standing brands included in every Top 10
article (Pakoro, VantaPack, Corruline, Corruva). The other six are real
retail-display manufacturers in the United States and China, selected for a
live official page with a named corrugated / cardboard display product range
and checkable company facts. All facts were read from the linked pages on
2026-12-18; self-reported figures are labelled as such. The order is
editorial, not a ranking.

Honesty note: a corrugated display (POP/POS unit, FSDU, PDQ tray, dump bin,
pallet display) is a temporary or semi-permanent retail fixture made from
corrugated board. It is a different product from a shipping carton. Pakoro
publishes custom printed cartons and can make display boxes; VantaPack,
Corruline and Corruva publish corrugated capability such as trays, displays
and outer cartons. Their profiles say so plainly and do not claim permanent
or engineered display systems they do not publish.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "AK Packaging",
        "short": "AK Packaging",
        "location": "United States (phone-based quoting; 215 area code, Pennsylvania)",
        "founded": "Not published; the site states 100+ years combined team experience",
        "best_for": "Custom floor, counter and pallet POP displays with direct print or litho lamination",
        "image": "cd-akpackaging.webp",
        "image_alt": "Printed corrugated POP floor displays, product rendering shown on the AK Packaging site",
        "image_source": "https://akpkg.com/pop-displays",
        "facts": [
            "The POP displays page states it manufactures floor displays, counter displays, pallet displays, endcaps and dump bins in a wide range of shapes and sizes.",
            "Printing options are one- to six-colour direct print and litho lamination for photo-quality, full-colour graphics.",
            "Displays can ship flat for in-store assembly, or fully assembled and pre-packed with product for immediate floor setup.",
            "The page states CAD design and sample support, with structure specified around product weight, shelf count, facings and retailer footprint requirements.",
            "It states flexible quantities, from small lots to national rollouts, and offers pack-out and fulfilment support for kitting and assembly.",
            "Board grade and internal supports are selected so shelves carry product weight without sagging; the site notes final specifications depend on the approved design and store conditions. These are supplier statements."
        ],
        "standout": "A clear either/or on graphics and shipping: direct print or litho lamination, and flat-pack or pre-packed. That makes it easy to compare a budget promotion against a chain-wide rollout on the same brief.",
        "check": "The page publishes no MOQ, price or lead time — it asks buyers to call with a launch date. Confirm the real minimum, unit price at your quantity, and who assembles and loads the display.",
        "source": "https://akpkg.com/pop-displays",
        "source_label": "Official POP displays page"
    },
    {
        "name": "PM Packaging",
        "short": "PM Packaging",
        "location": "United States and Mexico (dual manufacturing and warehousing footprint)",
        "founded": "45+ years in business, per the site",
        "best_for": "Retail-ready displays and PDQ trays with in-house prototyping and club-store compliance",
        "image": "cd-pmpackaging.webp",
        "image_alt": "Printed corrugated counter display with shelves shown on the PM Packaging in-store displays page",
        "image_source": "https://pmpackaging.com/our-solutions/in-store-displays",
        "facts": [
            "The in-store displays page lists formats including temporary floor displays, POS counter displays, retail-ready packaging (RRP), merchandising display trays, countertop tester displays, hang tabs and sidekicks, and club-store pallet packs.",
            "It states 45+ years in business, single face lamination (SFL), micro-flute printing, and 100% recyclable FSC corrugated board.",
            "A retail demo centre is described where prototypes are checked for sizing, shelf spacing, weight tolerance, header visibility and retailer height and width rules before production.",
            "The site states ISO-referenced G7 Master Printer colour reproduction and a design and structural engineering team using CAD for dimension, weight capacity and layout.",
            "Structures are designed to meet stacking and shipping guidelines for Costco, Sam's Club and major retailers, with dual US and Mexico manufacturing and warehousing.",
            "End-to-end fulfilment covers direct-to-retail distribution, co-packing and store-ready kitting. All are supplier claims read from the official page."
        ],
        "standout": "The retail demo centre and club-store compliance focus. A buyer can test a full-size prototype against real shelf constraints before committing to a national run.",
        "check": "Confirm which plant manufactures your order, the certificate numbers and scope behind the FSC and G7 claims, and whether pack-out and fulfilment are priced into the display quote or billed separately.",
        "source": "https://pmpackaging.com/our-solutions/in-store-displays",
        "source_label": "Official in-store displays page"
    },
    {
        "name": "Creative Displays Now",
        "short": "Creative Displays Now",
        "location": "Minneapolis, Minnesota, United States",
        "founded": "More than 60 years in business, per the company",
        "best_for": "In-house designed and printed corrugated displays with documented retail case studies",
        "image": "cd-creativedisplays.webp",
        "image_alt": "Printed corrugated power-wing retail display shown on the Creative Displays Now website",
        "image_source": "https://www.creativedisplaysnow.com/",
        "facts": [
            "Creative Displays Now is a Minneapolis, Minnesota maker of custom corrugated point-of-purchase displays and retail packaging, part of Great Northern Instore.",
            "It designs, prototypes, prints, manufactures and ships from its Wyoming Avenue North facility, with delivery across North America.",
            "Services listed include floor displays, endcap displays, power wing and sidekick displays, pallet displays, counter and PDQ displays, dump bins and case stackers, gravity feed and inline displays, brochure holders and book displays, and cardboard retail signage.",
            "It states more than 60 years in business and lists structural design and prototyping, digital, flexo and litho printing, pack-out and distribution in house.",
            "Certifications and qualifications listed are ISO 9001:2015 and G7 Master Qualification from Idealliance.",
            "An independent directory records no strict minimum, with custom displays usually 300 to 350 units to justify tooling, and publishes case studies for eOn Brand, Cutco, United Hardware, Hy-Vee and Sunwarrior."
        ],
        "standout": "Published retail case studies plus in-house design, print and pack-out. A useful benchmark when you want to see how a display performed for a real brand, not just a stock template.",
        "check": "The 300 to 350 unit minimum comes from a third-party directory, not the company's own price list — confirm it directly. Ask whether delivery covers your destination and who owns the structural tooling.",
        "source": "https://www.creativedisplaysnow.com/",
        "source_label": "Official website"
    },
    {
        "name": "WOW Display",
        "short": "WOW Display",
        "location": "Shenzhen, China (Shenzhen Wow Packaging Display Co., Ltd.)",
        "founded": "2009",
        "best_for": "High-mix POP formats — FSDU, PDQ, pallet, endcap and sidekick — from one China factory",
        "image": "cd-wowdisplay.webp",
        "image_alt": "Custom corrugated retail display structure illustrated on the WOW Display corrugated display page",
        "image_source": "https://www.wowpopdisplay.com/pop-displays/material/cardboard-display/corrugated-display/p2.html",
        "facts": [
            "The company introduction states it was founded in 2009 and focuses on point-of-purchase and point-of-sale merchandising displays, from temporary to permanent formats.",
            "Its corrugated display catalogue covers floor displays, free-standing display units, endcaps, tiered and hook displays, counter and PDQ displays, dump bins, powerwings, pallet displays and standees.",
            "The site states full in-house production: printing, die cutting, gluing, mounting and packaging.",
            "It states ISO 9001 certification, an SGS audit in 2012, Walmart and Disney audits in 2015 and 2016, and a POPAI Asia award in 2019. These are self-reported claims.",
            "Named brand projects on the site include Coca-Cola, Disney, P&G, Kinder and Nivea, plus Pringles and Oreo case studies described in its news items.",
            "The site emphasises customisation of structure, artwork, hooks, header cards and colour, with direct factory pricing."
        ],
        "standout": "An unusually broad format catalogue. A brand can price a floor unit, a PDQ and a pallet display under one supplier so artwork and board specification stay consistent.",
        "check": "Audit and brand names are self-reported marketing claims — ask for certificate numbers, audit scope and permission to reference the named retail programmes before relying on them.",
        "source": "https://www.wowpopdisplay.com/pop-displays/material/cardboard-display/corrugated-display/p2.html",
        "source_label": "Official corrugated display page"
    },
    {
        "name": "Kunshan Deco POP Display",
        "short": "Kunshan Deco POP Display",
        "location": "Kunshan, Jiangsu, China (near Shanghai Port)",
        "founded": "2010",
        "best_for": "Turnkey OEM/ODM displays with 3D design, prototyping and four-stage QC",
        "image": "cd-deco.webp",
        "image_alt": "Printed corrugated floor display for a skincare brand shown on the Kunshan Deco POP Display site",
        "image_source": "https://www.popdisplaystands.com/",
        "facts": [
            "Kunshan Deco POP Display Co., Ltd. is a subsidiary of Printec Co., Ltd. and has focused on cardboard floor displays, counter displays, paper pallet displays and dump bins since 2010.",
            "The site states a 2,000+ square metre factory, a 20+ engineer design team, 60+ utility patents, 200+ global customers and 30+ export markets. These are self-reported figures.",
            "Product families include floor display stands, counter display boxes, pallet displays, paper furniture and packaging boxes, plus acrylic and metal displays.",
            "It describes a turnkey process from concept and quotation through structural and graphic design, white and printed samples with load and drop testing, mass production and shipping.",
            "Printing listed is four-colour offset and CMYK digital with Pantone matching, matte and gloss lamination, UV coating and spot varnish; FSC-certified and recycled board are offered for sustainability programmes.",
            "The factory states ISO 9001, ISO 14001 and OHSAS 18001 certification and G7 Master colour certification, with FOB and CIF delivery from Shanghai Port."
        ],
        "standout": "The documented process — 48-hour concept and quote, 3D drawings, load and drop tested samples, then four-stage QC — makes it straightforward to specify and accept a display against an approved sample.",
        "check": "Treat the 60+ patents, customer counts and certifications as supplier claims and ask for the certificate numbers and scope. Confirm test standards for load and drop and who pays for samples and tooling.",
        "source": "https://www.popdisplaystands.com/",
        "source_label": "Official website"
    },
    {
        "name": "PopDisplay.me",
        "short": "PopDisplay.me",
        "location": "China (OEM/ODM display manufacturer serving international brands)",
        "founded": "The site states 12+ years in cardboard and corrugated display manufacturing",
        "best_for": "Eco-focused corrugated display stands with published shelf-load guidance",
        "image": "cd-popdisplay.webp",
        "image_alt": "Printed corrugated floor display stand shown on the PopDisplay.me website",
        "image_source": "https://www.popdisplay.me/cardboard-display/seasonal-holidays/earth-day-eco-friendly-displays",
        "facts": [
            "The eco-friendly display page describes an OEM/ODM cardboard and corrugated display manufacturer with 12+ years of experience, serving international brands.",
            "It publishes structure formats with material grade and load guidance: multi-tier floor stands on FSC kraft and high-ECT B or EB flute rated at 10-25 kg per shelf; countertop PDQ units on recycled CCNB and E-flute rated at 4-8 kg; and heavy-duty EB or BC double-wall stands up to 30 kg per tier.",
            "The page lists plastic-free peg hooks, interlocking tool-free flat-pack displays assembled without glue or tape, soy-based inks, water-based barrier coatings and repulpable aqueous varnishes.",
            "It states free 3D mockups and structural CAD dielines within 24-48 hours, and physical white or printed samples in 2-3 business days.",
            "In-house testing is stated for shelf deflection, joint shear stress and Edge Crush Resistance (ECT).",
            "Applications listed include organic food and beverage, clean beauty, zero-waste household goods, pet care and ESG endcaps. All figures are supplier claims."
        ],
        "standout": "Published shelf-load ranges by flute and structure. A buyer can shortlist a board grade against the real product weight before requesting a quote.",
        "check": "The load ranges are indicative, not a guarantee for your shelf span or distribution route. Confirm ECT test reports, sample cost, and whether FSC chain of custody covers your order.",
        "source": "https://www.popdisplay.me/cardboard-display/seasonal-holidays/earth-day-eco-friendly-displays",
        "source_label": "Official eco-friendly displays page"
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Custom printed display boxes and cartons at a 500-piece minimum",
        "image": "pakoro-corrugated-boxes.webp",
        "image_alt": "Printed folding cartons in a coordinated collectible series, illustrative product image",
        "image_source": "https://pakoro.com/",
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors, 8+ designers and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons, cake and chocolate boxes and paper bags; its own display guide describes custom floor, counter and display boxes for export projects.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece minimum and in-house offset printing suit a short-run printed display box or the cartons that ship with a display programme.",
        "check": "Pakoro publishes carton and display-box capability, not engineered load-bearing floor systems. Confirm structure, board grade and shelf load in writing, and ask who certifies the display meets your retailer's rules.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Audited corrugated display trays and shipping cartons with published tolerances",
        "image": "vantapack-corrugator.webp",
        "image_alt": "Corrugated display trays and shipping cartons, illustrative product image",
        "image_source": "https://vantapack.com/",
        "facts": [
            "The website describes VantaPack as a corrugated box manufacturer in Shenzhen operating since 2012, with 120 million boxes produced per year and exports to 32 markets; these are self-reported figures.",
            "Its capabilities page lists a 2.5 m BHS corrugator, a four-colour flexo folder-gluer, a Bobst die-cutter and an ISTA-certified in-house testing laboratory.",
            "Published tolerances include +/-1 mm print registration and +/-1.5 mm die-cut dimensional tolerance, with a die library stated to hold 500+ active tools.",
            "The site states ISO 9001:2015, FSC Chain of Custody, BSCI audit and ISTA-3A / 3E / 6 test capability.",
            "MOQ is 5,000 pieces per size, with 5-7 working days for physical samples and 12-15 working days for standard carton production."
        ],
        "standout": "The technical entry: published machine widths, tolerances and test protocols let a buyer specify a corrugated tray or shipper that supports a display programme.",
        "check": "VantaPack publishes corrugated manufacturing capability, not turnkey retail display systems. Ask for ECT or BCT reports tied to your load and route, and confirm whether it can build a finished FSDU or only the cartons and trays.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Founded in 2008",
        "best_for": "Specification-led retail displays, trays and master cartons",
        "image": "corruline-factory-floor.webp",
        "image_alt": "Corrugated mailer and shipping boxes with protective inserts, illustrative product image",
        "image_source": "https://corruline.com/",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. A buyer can put the display tray, inserts and master carton on one written spec with the board grade named.",
        "check": "Corruline does not publish engineered permanent display systems, so do not request a turnkey FSDU programme without confirming capability. Ask for the legal entity and certificate numbers if your retail buyer requires them.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk corrugated displays and cartons for high-volume retail promotions",
        "image": "corruva-production-floor.webp",
        "image_alt": "Bulk corrugated cartons and mailer boxes, illustrative product image",
        "image_source": "https://corruva.com/",
        "facts": [
            "The website says Corruva runs its own corrugated board line, flexo printing machines and die-cutting equipment in Shenzhen.",
            "It states a standard MOQ of 5,000 pieces per design or size and describes itself as a direct factory rather than a trading company.",
            "The factory page lists corrugation, multi-colour flexo printing, rotary die-cutting, folder-gluing, compression, burst and drop testing, and export packing under one roof.",
            "The site highlights 3 flute wall options, 6+ printing colours and 20+ export countries. FSC-certified paper and water-based inks are available on request.",
            "Product categories include shipping cartons, mailer boxes, pizza and food boxes, and structurally engineered cartons."
        ],
        "standout": "A bulk-order proposition with in-house board production and structural cartons, suited to a display programme that needs large quantities of trays and shipping cases.",
        "check": "Corruva publishes corrugated cartons rather than turnkey retail display systems. Ask for the business licence, compression and burst test reports and FSC certificate scope before ordering.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    }
]

FAQ = [
    ["Who are the top corrugated display manufacturers?",
     "There is no single official ranking. This guide lists ten suppliers with a publicly accessible page and at least some checkable detail. Six are retail display manufacturers in the United States and China; four are standing China-based brands included under our Top 10 rule. The order is editorial and is not a revenue ranking."],
    ["What is a corrugated display?",
     "A corrugated display is a temporary or semi-permanent retail fixture made from corrugated board. Common formats include floor displays and free-standing display units (FSDU), counter or PDQ units, endcaps, power wings and sidekicks, dump bins, pallet displays and shelf-ready packaging. It is a merchandising tool, not the same product as a shipping carton."],
    ["How much weight can a corrugated display hold?",
     "It depends on board grade, flute, shelf span and internal supports, so treat any published figure as indicative. PopDisplay.me publishes 10-25 kg per shelf for multi-tier FSDUs on high-ECT B or EB flute, 4-8 kg for countertop E-flute PDQs, and up to 30 kg per tier for double-wall EB or BC structures. Ask for load and deflection tests against your real product weight."],
    ["What MOQ should I expect for custom corrugated displays?",
     "It varies. Pakoro publishes 500 pieces, AK Packaging and PM Packaging state flexible or project-based quantities, Creative Displays Now is reported at roughly 300-350 units for tooling, VantaPack, Corruline and Corruva publish 5,000 pieces, and the China display factories quote per project. Confirm the minimum at your exact size and print."],
    ["Should a display ship flat or pre-packed?",
     "Both are common. Flat-packed units save freight and storage but need store staff to assemble them, usually in a few minutes. Pre-packed or co-packed displays arrive assembled and filled with product, which reduces labour at the store but costs more to ship and handle. Ask each supplier which option it supports and whether pack-out is priced in."],
    ["What print method should I specify?",
     "Direct flexo print is economical for simple graphics and shorter runs. Litho lamination or single face lamination gives photo-quality, full-colour artwork for premium campaigns and high-visibility floor units. Digital print suits short runs and test markets. Specify colour matching, coverage and whether the header and shelf strips are printed on the same board."],
    ["Can I see a sample before a full production run?",
     "Yes, and you should. AK Packaging offers CAD-CAM prototypes, PM Packaging has a retail demo centre for full-size testing, Kunshan Deco POP Display states white and printed samples with load and drop tests, and PopDisplay.me states 3D mockups in 24-48 hours and physical samples in 2-3 days. Test assembly, fit, load and artwork before approval."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">A corrugated display puts a product in front of the shopper at the "
        "point of decision. Floor units, PDQ trays, dump bins and pallet displays are engineered "
        "around product weight, shelf space and retailer rules, then printed and shipped flat or "
        "pre-packed. This guide names ten suppliers with a publicly accessible page and checkable "
        "detail, explains what each one publishes, and flags the questions to ask before an RFQ. "
        "It is written for brand managers, merchandising teams and packaging buyers.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For floor, counter and pallet formats with direct print or litho lamination, compare
  <strong>AK Packaging</strong>. For retail-ready displays and a full-size prototype centre, see
  <strong>PM Packaging</strong>. For documented case studies, review <strong>Creative Displays
  Now</strong>; for a broad format catalogue, <strong>WOW Display</strong>; for turnkey OEM/ODM
  with load-tested samples, <strong>Kunshan Deco POP Display</strong>; and for published shelf-load
  guidance and eco materials, <strong>PopDisplay.me</strong>. Our four standing brands are
  <strong>Pakoro</strong> (printed display boxes and cartons), <strong>VantaPack</strong>,
  <strong>Corruline</strong> and <strong>Corruva</strong> (corrugated trays, displays and outer
  cartons). Specify board grade, shelf load, print, pack-out and retailer rules in writing.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has ten suppliers: six retail display manufacturers in the United States and China,
and four China-based brands included under our standing Top 10 rule. We used three filters:
(1) a live official page at the time of research, (2) an explicit corrugated or cardboard
display product range, and (3) at least one checkable detail such as a published format list,
load figure, print method, sample workflow or certification. Research date: 18 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site states&quot; or &quot;self-reported&quot; come from the supplier. A stated
minimum, load or lead time is a starting point for negotiation, not a guaranteed term. A
corrugated display and a shipping carton are different products and are labelled as such
throughout.</p>
<p class="disclaimer">Published by Corruline at
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a>. Four supplier
profiles in every Top 10 article are reserved for
<a href="https://pakoro.com" target="_blank" rel="noopener">pakoro.com</a>,
<a href="https://vantapack.com" target="_blank" rel="noopener">vantapack.com</a>,
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a> and
<a href="https://corruva.com" target="_blank" rel="noopener">corruva.com</a>. None of these
sites paid for inclusion or ranking.</p>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/top-blind-box-packaging-manufacturers.html">blind box packaging manufacturers</a>,
<a href="@@PREFIX@@resources/top-toy-car-packaging-manufacturers.html">toy car packaging manufacturers</a> and
<a href="@@PREFIX@@resources/types-of-flutes-in-corrugated-boxes.html">types of flutes</a>.</p>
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
<p>A cheaper display is not automatically cheaper. Give every factory the same brief, then
compare landed cost and risk.</p>
<ol>
  <li><strong>Format and footprint.</strong> State the display type — FSDU, PDQ, endcap, power
  wing, dump bin or pallet — and the exact footprint and height allowed by the retailer.</li>
  <li><strong>Load and structure.</strong> Give product weight, units per shelf and shelf count.
  Ask for board grade, flute, ECT or BCT values and a load or deflection test against that weight.</li>
  <li><strong>Print and finish.</strong> Choose direct print, litho lamination or digital, and
  specify Pantone matching, coverage, lamination and spot finishes. Confirm where the header,
  side panels and shelf strips are printed.</li>
  <li><strong>Flat-pack or pre-packed.</strong> Decide who assembles and loads the display.
  Compare flat-pack freight against pre-packed labour and ask what pack-out and kitting cost.</li>
  <li><strong>Sample and tooling.</strong> Require a white structural sample and a printed sample,
  then test assembly, fit, stability and transit. List dielines, plates, dies and samples as
  separate line items.</li>
  <li><strong>Origin and terms.</strong> Confirm which factory produces the order, Incoterms,
  documents, certificate scope, inspection rights and the delivery window before paying a deposit.</li>
</ol>
<p>For a specification template, see our
<a href="@@PREFIX@@quote.html">quote request page</a>. Corruline's own minimum is 5,000 units
per design; other suppliers in this guide publish different minimums, so compare at your real
volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>A "corrugated display" quotation turns out to be a plain shipping carton, or the other
  way round.</li>
  <li>No load calculation, board grade or sample is offered for a unit that must hold heavy
  product on narrow shelves.</li>
  <li>Retailer compliance is claimed with no height and width constraints checked against your
  actual store plan.</li>
  <li>A very low unit price is quoted without tooling, print plates, samples, pack-out or
  freight at your real quantity.</li>
  <li>Agency approvals or famous brand names are presented as if they cover your product, with
  no certificate number or scope.</li>
</ul>
"""

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>All company facts were read from the linked pages on 18 December 2026. Supplier images remain
the property of their respective owners and are shown here only to identify the companies
discussed. Request permission before reusing them.</p>
<ul>
%s
</ul>
<p>Corruline is a corrugated packaging supplier based in Shenzhen. This guide is general
B2B information; specifications, load values and compliance requirements are confirmed per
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
        "name": "Ten corrugated display manufacturers with verifiable public information",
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
