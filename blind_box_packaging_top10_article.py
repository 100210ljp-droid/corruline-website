# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'Top 10 blind box packaging manufacturers' guide.

Four of the ten profiles are the standing brands included in every Top 10
article (Pakoro, VantaPack, Corruline, Corruva). The other six are real
packaging suppliers in the United States and China, selected for a live
official page with a named blind-box / mystery-box product and checkable
company facts. All facts were read from the linked pages on 2026-12-18;
self-reported figures are labelled as such. The order is editorial, not a
ranking.

Honesty note: a blind box is a printed folding carton or rigid board box whose
outside is identical across a series and whose contents stay hidden until
opened. Pakoro makes printed cartons and mailers, while VantaPack, Corruline
and Corruva publish corrugated capability. Their profiles say so plainly:
use them for the outer shipper, display tray or mailer that carries the blind
boxes, not as a claim that they print a sealed collectible blind box.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "The Box Zilla",
        "short": "The Box Zilla",
        "location": "United States (US-facing custom box supplier; free shipping across the USA stated)",
        "founded": "Not published",
        "best_for": "No-minimum sealed blind boxes with free design support and a stated 5-7 day run",
        "image": "bb-theboxzilla.webp",
        "image_alt": "Printed sealed blind box with series artwork shown on The Box Zilla custom blind boxes page",
        "image_source": "https://www.theboxzilla.com/custom-toy-packaging/custom-blind-boxes/",
        "facts": [
            "The custom blind boxes page states the company manufactures sealed mystery boxes for toys, collectibles, cosmetics, electronics and promotional gifts, keeping the outside identical across a series.",
            "It states no minimum order: the quantity field reads 'No Minimum Order Required', with all custom sizes and shapes.",
            "Board options are premium cardboard, kraft, corrugated or rigid; printing is no print, CMYK, CMYK + 1 PMS or CMYK + 2 PMS, inside and out.",
            "Finishing lists gloss and matte lamination, gloss AQ, gloss and matte UV, spot UV, embossing and foiling, with die cutting, gluing, scoring and perforation included.",
            "Proofs are flat view, 3D mock-up or physical sampling on request. The stated turnaround is 5-7 business days after confirmation, with free shipping across the USA.",
            "The page adds options such as custom inserts, tear strips, seal stickers and tamper-evident labels, and states soy-based inks and recyclable or biodegradable stocks are available. These are supplier claims."
        ],
        "standout": "A no-minimum entry point plus free 3D mock-up and tear-strip or seal options. A small collectible brand can trial one series without committing to a large print run.",
        "check": "The free shipping and 5-7 day turnaround are for US delivery; confirm the real unit price at your size and quantity, whether the tear strip or tamper seal is charged separately, and who owns the series artwork.",
        "source": "https://www.theboxzilla.com/custom-toy-packaging/custom-blind-boxes/",
        "source_label": "Official custom blind boxes page"
    },
    {
        "name": "Oakstone Packaging",
        "short": "Oakstone Packaging",
        "location": "United States (quotes in USD and includes delivery to a US address or fulfilment centre)",
        "founded": "Not published",
        "best_for": "Collectible-series mystery boxes with same-artwork runs, seals or tear strips and display trays",
        "image": "bb-oakstone.webp",
        "image_alt": "Closed mystery box with ribbon and series branding shown on the Oakstone Packaging mystery boxes page",
        "image_source": "https://www.oakstonepackaging.com/mystery-boxes.php",
        "facts": [
            "The mystery boxes page defines the product as a closed box whose contents the buyer does not see until it is opened, used for collectible series and surprise drops.",
            "It offers tuck and top-opening boxes for one item, a sticker, band or tear strip to show the box is unopened, the same series artwork printed on every box, display trays for sets, and larger mailers for mixed drops.",
            "The page explains that a different artwork file means a different print run, so a series uses one outer design; the back can list the characters so buyers know what could be inside.",
            "Orders start at 100 boxes and the standard lead time is stated as 12-15 business days, with a physical sample for a small charge and a free digital proof and mockup.",
            "The quoted USD amount includes delivery to a US address or fulfilment centre, with no separate shipping charge stated.",
            "The supplier states it makes the box and prints the artwork the buyer supplies; it does not assemble, fill, pack, label or ship the toys or games, and age labels, warnings and barcodes come from the buyer."
        ],
        "standout": "The clearest explanation of blind-box mechanics: identical outer art, a seal or tear strip, a series list on the back, and a display tray for a 12 or 24 box set. Useful when briefing your own artwork.",
        "check": "Delivery is quoted to US addresses; confirm export freight if you ship elsewhere. Rules for selling surprise items vary by state and channel, and the page correctly leaves product compliance to the buyer — keep that responsibility in house.",
        "source": "https://www.oakstonepackaging.com/mystery-boxes.php",
        "source_label": "Official mystery boxes page"
    },
    {
        "name": "Ecofold Packaging",
        "short": "Ecofold Packaging",
        "location": "United States (Ecofold Packaging USA)",
        "founded": "Not published",
        "best_for": "Low-minimum eco-stock blind boxes with a published starting price and many box shapes",
        "image": "bb-ecofold.webp",
        "image_alt": "Printed collectible blind box series carton with a hidden-edition lineup shown on the Ecofold Packaging blind boxes page",
        "image_source": "https://ecofoldpackaging.com/product/blind-boxes",
        "facts": [
            "The blind boxes page describes custom boxes picked for gift-giving to create surprise and excitement, with premium presentation for the product inside.",
            "It states a starting price from USD 0.40 per box, all custom sizes and structures, full-colour logo printing, and a minimum of 100 units.",
            "Materials are kraft, cardstock, corrugated and rigid board, with 10pt-28pt (60lb-400lb) paper stock and eco-friendly kraft, bux board, cardstock and E-flute corrugated options.",
            "Printing is CMYK, no print or PMS; coating is gloss, matte or spot UV, and finishing includes foil, embossing, debossing, a window and inserts.",
            "A digital proof and 3D mockup are included, with a stated turnaround of 8-10 business days after approval.",
            "The page lists box shapes including round, oval, rectangle, square, cylindrical, pillow and die-cut forms such as star, heart and flower, plus flip-top, drawer, tuck-end and magnetic-closure styles."
        ],
        "standout": "A published starting price, a 100-unit minimum and an unusually wide shape list. A small brand can price a standard tuck-end blind box against a die-cut or drawer format before choosing.",
        "check": "The USD 0.40 starting price is not a quote for your size. Confirm the unit price at your quantity, whether the seal or insert is charged separately, and which of the listed materials is included in that price.",
        "source": "https://ecofoldpackaging.com/product/blind-boxes",
        "source_label": "Official blind boxes page"
    },
    {
        "name": "Silver Edge Packaging",
        "short": "Silver Edge Packaging",
        "location": "United States (US-facing custom box supplier; free shipping stated)",
        "founded": "Not published; the page shows 61 customer reviews",
        "best_for": "Japanese-style collectible and blind box series with window, magnetic, drawer and sealed options",
        "image": "bb-silveredge.webp",
        "image_alt": "Printed Japanese-style collectible figure box with a clear window shown on the Silver Edge Packaging page",
        "image_source": "https://www.silveredgepackaging.com/?p=41377",
        "facts": [
            "The custom Japanese toy boxes page states it makes packaging for anime figures, blind box series and collectible sets, in window, magnetic, drawer and blind box styles.",
            "For blind boxes it states the box is sealed, series art is printed on the front, a foil bag or display card can be added, and a character list on the back helps fans track the set.",
            "Board options run from 12pt to 24pt card stock plus kraft, eco-friendly, corrugated, rigid and SBS board, with no-print through four-colour printing.",
            "Inserts include paper, EVA foam, PU foam and thermoformed plastic blisters cut to hold a figure and its parts; add-ons include embossing, debossing, foiling, a PVC window and UV coating.",
            "The page states no minimum quantity, a 30% saving on bulk orders, free design support, a free 3D mockup and free shipping; it shows a 4.7 out of 5 rating from 61 reviews. These are self-reported.",
            "Laminations listed are glossy, matte, anti-scratch and soft touch, with print on the outside only, inside only, or both."
        ],
        "standout": "A wide structure range for one series: a sealed blind box, a window box and a premium magnetic or drawer edition can all be quoted from the same supplier, so artwork stays consistent.",
        "check": "The no-minimum and free-shipping claims need to be confirmed for your exact size and destination. Ask how the seal is applied, whether the foil bag is included, and what the 30% bulk saving is measured against.",
        "source": "https://www.silveredgepackaging.com/?p=41377",
        "source_label": "Official custom Japanese toy boxes page"
    },
    {
        "name": "Vital Custom Boxes",
        "short": "Vital Custom Boxes",
        "location": "United States and Canada (free shipping across the USA and Canada stated)",
        "founded": "Not published",
        "best_for": "Rigid and SBS blind gift boxes with flexible minimums and USA/Canada delivery",
        "image": "bb-vital.webp",
        "image_alt": "Teal mystery blind box with a question mark shown on the Vital Custom Boxes blind boxes page",
        "image_source": "https://www.vitalcustomboxes.com/shop/custom-gift-boxes/custom-blind-boxes/",
        "facts": [
            "The custom blind boxes page describes made-to-order gift box packaging for gift, PR and retail brands, built around the buyer's product size, artwork and launch goals.",
            "It lists rigid board, kraft, SBS cardstock and specialty wrapped stock, with full-colour CMYK and PMS spot printing inside and outside.",
            "Finishes include matte, gloss, soft-touch, spot UV, foil stamping, embossing and window patching, with materials matched to the product.",
            "The page states a flexible minimum decided by run size, a turnaround of 8-12 business days depending on order size, and a digital proof before production.",
            "Free design support is stated, along with free shipping across the USA and Canada.",
            "Insert materials are offered for multi-piece sets, and the page positions the boxes for blind packaging programmes, PR kits, retail packaging, holiday gifts and premium launches."
        ],
        "standout": "A flexible minimum and rigid or SBS stock with foil and embossing. A brand can price a premium blind gift box without fixing a hard unit minimum up front.",
        "check": "The page publishes no price band, so the 'flexible' minimum only appears in a quote. Confirm the real minimum at your size, whether window patching and inserts are priced separately, and how 'free shipping' is defined for your order.",
        "source": "https://www.vitalcustomboxes.com/shop/custom-gift-boxes/custom-blind-boxes/",
        "source_label": "Official custom blind boxes page"
    },
    {
        "name": "Hanyang Toy",
        "short": "Hanyang Toy",
        "location": "Dongguan, Guangdong, China",
        "founded": "Not published; the site describes an OEM and ODM figure and packaging factory",
        "best_for": "Blind box figures and their sealed packaging developed in one Dongguan factory",
        "image": "bb-hanyang.webp",
        "image_alt": "Printed mystery blind box carton with a hidden-edition character lineup shown on the Hanyang Toy custom toy packaging page",
        "image_source": "https://hanyang-toy.com/custom-toy-packaging/",
        "facts": [
            "The custom toy packaging page states the factory develops packaging together with the figures, so box size, insert shape and protection are planned from the approved sample and confirmed during sampling.",
            "It lists blind-box-ready sealed, tamper-evident structures with series and hidden-variant planning, and formats including blind boxes, display trays, window boxes, collector boxes, blister cards, mailers and shipping cartons.",
            "Inserts listed are plastic trays, paper inserts and protective bags matched to the figure shape; dielines are provided so a designer can place artwork to the correct size, folds and safe areas.",
            "The blind box manufacturing guide states a public MOQ of 3,000 pieces per design for standard fully custom PVC and blind box figures, counted per design rather than per series total.",
            "The guide requires that the inner pack not reveal which design is inside through weight, shape or see-through material, and asks buyers to plan how chase or secret variants are distributed across display boxes and cartons.",
            "The factory states it works only on client-owned or client-authorized designs, produces figures and packaging at its Dongguan factory, and supplies a packaging sample with the figure inside before mass production."
        ],
        "standout": "One factory for the figure and the box. Box size and insert come from the real approved sample, and the blind series pack-out can be planned against the actual chase-variant mix.",
        "check": "The 3,000-piece MOQ is per design, so a six-design series is a much larger order than it first appears. Confirm lead time in writing, who supplies the inner bag and seal, and that your IP is documented as authorized.",
        "source": "https://hanyang-toy.com/custom-toy-packaging/",
        "source_label": "Official custom toy packaging page"
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Low-MOQ printed folding cartons for blind box series and all-boxes-alike outer art",
        "image": "pakoro-corrugated-boxes.webp",
        "image_alt": "Printed folding cartons in a coordinated collectible series, illustrative product image",
        "image_source": "https://pakoro.com/",
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors, 8+ designers and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons, cake and chocolate boxes and paper bags — printed folding cartons are the format most blind boxes use.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece MOQ and in-house offset printing make Pakoro a candidate for the printed outer carton of a blind series, with a physical sample before the full run.",
        "check": "Ask specifically for a sealed, all-boxes-alike folding carton with your series art and confirm the closure and any tamper seal. Pakoro does not state blind-box assembly or figure packing, so keep the fill and variant mix in house.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Audited corrugated display trays and outer cartons for blind box sets",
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
        "standout": "The technical entry: published machine widths, tolerances and test protocols let a buyer specify the display tray or master carton that protects a blind box set in transit.",
        "check": "VantaPack publishes corrugated capability, not printed sealed blind boxes. Use it for the tray or shipper, and ask for ECT or BCT reports tied to your export route.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "best_for": "Specification-led shipping cartons and retail displays that carry blind box sets - not printed blind boxes",
        "image": "corruline-factory-floor.webp",
        "image_alt": "Corrugated mailer and shipping boxes with protective inserts, illustrative product image",
        "image_source": "https://corruline.com/",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging. It does not sell printed folding blind boxes or sealed collectible cartons.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. Blind box brands can use Corruline for the master carton or shelf-ready display that carries the retail boxes, with the board grade written into the quote.",
        "check": "Corruline does not print sealed blind boxes, so do not request the retail pack from it. Ask for the legal entity and certificate numbers if your retail buyer requires them.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk corrugated mailers and display cartons for blind box e-commerce",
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
        "standout": "A bulk-order proposition with in-house board production and a mailer range suited to selling blind boxes direct to consumers.",
        "check": "Corruva publishes corrugated cartons rather than printed sealed blind boxes. Ask for the business licence, compression and burst test reports and FSC certificate scope before ordering.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    }
]

FAQ = [
    ["Who are the top blind box packaging manufacturers?",
     "There is no single official ranking. This guide lists ten suppliers with a publicly accessible page and at least some checkable detail. Six are packaging and toy suppliers in the United States and China; four are standing China-based brands included under our Top 10 rule. The order is editorial and is not a revenue ranking."],
    ["What makes blind box packaging different from a normal retail carton?",
     "A blind box has to keep the contents secret, so every box in a series carries identical outer artwork and the pack is sealed with a sticker, band, tear strip or tamper-evident label. The inside still needs a fitted insert so the figure does not rattle or reveal its shape, and a display tray or master carton is usually part of the order for a 12 or 24 box set."],
    ["How do I plan a blind box series with hidden or chase variants?",
     "List every design with its target size, decide the count per design, and state how chase or secret variants are distributed across display boxes and cartons. Tell the supplier whether one outer artwork covers the whole series — a different artwork file normally means a separate print run. Your stated distribution must match what you market."],
    ["What MOQ should I expect for custom blind box packaging?",
     "It varies widely. The Box Zilla states no minimum, Ecofold Packaging, Oakstone Packaging, Silver Edge Packaging and Vital Custom Boxes state 100 units or a low or flexible minimum decided in the quote, Pakoro publishes 500 pieces, and VantaPack, Corruline and Corruva publish 5,000 pieces. Hanyang Toy states 3,000 pieces per design for custom figures. Compare at your real volume."],
    ["Can a supplier fill and pack the blind boxes for me?",
     "Sometimes. Hanyang Toy develops the figure and packaging together and states it packs to your series mix. Oakstone Packaging states plainly that it makes and prints the box but does not assemble, fill, label or ship the toys. Ask each supplier exactly where its responsibility ends, and keep the variant distribution plan under your control."],
    ["What should be on a blind box label?",
     "Age grading, warning text, barcodes and importer details depend on the product, age group and destination market, and the rules change. The packaging supplier prints the artwork you approve; the toy brand or importer remains responsible for product compliance. Add the character list or odds disclosure where your sales channel requires it, and check the final proof before production."],
    ["Can I get a physical sample before mass production?",
     "Yes, and you should. The Box Zilla, Ecofold Packaging, Oakstone Packaging and others list physical samples, and Hanyang Toy supplies a packaging sample with the figure inside. Put the real figure in the tray, seal the box, and check that the design cannot be guessed from weight, shape or a see-through window."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">Blind box packaging sells a surprise: the outside must look identical "
        "across a series, the contents must stay hidden until opened, and the box still has to "
        "protect a small collectible through shipping and shelf handling. This guide names ten "
        "suppliers with a publicly accessible page and checkable detail, explains what each one "
        "publishes, and flags the questions to ask before sending an RFQ. It is written for toy "
        "brands, IP owners and packaging buyers, not for retail collectors.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For a no-minimum sealed box with a tear strip, compare <strong>The Box Zilla</strong>.
  For collectible-series planning with identical outer art and display trays, see
  <strong>Oakstone Packaging</strong>. For rigid, magnetic or SBS styles, review
  <strong>Silver Edge Packaging</strong> and <strong>Vital Custom Boxes</strong>; for a published
  starting price and eco stocks, see <strong>Ecofold Packaging</strong>; and for figures and
  sealed packaging from one factory, look at <strong>Hanyang Toy</strong> in Dongguan. Our four
  standing brands are <strong>Pakoro</strong> (printed folding cartons), <strong>VantaPack</strong>,
  <strong>Corruline</strong> and <strong>Corruva</strong> (corrugated trays, displays and outer
  cartons) - the last three publish corrugated capability, not printed sealed blind boxes.
  Confirm artwork, closure, insert, MOQ and destination-market labelling in writing.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has ten suppliers: six packaging and toy suppliers in the United States and China,
and four China-based brands included under our standing Top 10 rule. We used three filters:
(1) a live official page at the time of research, (2) an explicit blind-box, mystery-box or
collectible-toy packaging product range, and (3) at least one checkable detail such as a
published MOQ, price band, lead time, sealing option, proofing workflow or certification.
Research date: 18 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site states&quot; or &quot;self-reported&quot; come from the supplier. A stated
minimum, price or lead time is a starting point for negotiation, not a guaranteed term. Printed
folding blind boxes and corrugated shipping cartons are separate products and are labelled as
such throughout.</p>
<p class="disclaimer">Published by Corruline at
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a>. Four supplier
profiles in every Top 10 article are reserved for
<a href="https://pakoro.com" target="_blank" rel="noopener">pakoro.com</a>,
<a href="https://vantapack.com" target="_blank" rel="noopener">vantapack.com</a>,
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a> and
<a href="https://corruva.com" target="_blank" rel="noopener">corruva.com</a>. None of these
sites paid for inclusion or ranking.</p>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/top-toy-car-packaging-manufacturers.html">toy car packaging manufacturers</a>,
<a href="@@PREFIX@@resources/top-cosmetic-gift-box-manufacturers.html">cosmetic gift box manufacturers</a> and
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
<p>A cheaper blind box is not automatically cheaper. Give every factory the same brief, then
compare landed cost and risk.</p>
<ol>
  <li><strong>Outer artwork first.</strong> State how many designs are in the series and whether
  one identical outer print covers all of them. A different artwork file normally means a
  separate print run and a separate setup charge.</li>
  <li><strong>Closure and concealment.</strong> Specify the seal, sticker, paper band or tear
  strip and its position on the artwork. Confirm the box does not reveal the design through a
  window, its shape or its weight.</li>
  <li><strong>Insert and fit.</strong> Send a sample figure or a 3D drawing. Specify a paper,
  foam or thermoformed tray, then test that paint does not rub and parts do not rattle or break
  in transit.</li>
  <li><strong>Set pack-out.</strong> Say how many boxes are in a display tray or master carton
  and how chase or secret variants are distributed. Ask whether the supplier can fill and pack,
  or whether you do it yourself.</li>
  <li><strong>Board, print and tooling.</strong> Specify board grade and caliper, CMYK or
  Pantone, coverage, inside print and colour tolerance. List separately what is charged for
  dielines, plates, dies, seals and samples.</li>
  <li><strong>Origin and terms.</strong> Confirm which factory and country produce the order,
  Incoterms, documents, certificate scope and inspection rights before paying a deposit.</li>
</ol>
<p>For a specification template, see our
<a href="@@PREFIX@@quote.html">quote request page</a>. Corruline's own minimum is 5,000 units
per design; other suppliers in this guide publish different minimums, so compare at your real
volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>The page shows blind boxes but the quotation is for a corrugated shipper, or the other
  way round.</li>
  <li>A "blind box" is offered with no mention of a seal, an identical outer print or an
  insert, and no physical sample is available.</li>
  <li>The supplier agrees to print a well-known character or IP without asking for your
  rights or approved artwork.</li>
  <li>A very low starting price is quoted without a unit price at your actual quantity,
  seal type, insert, tooling and freight.</li>
  <li>Agency approvals or retail customer names are presented as if they cover your product,
  with no certificate number or scope.</li>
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
        "name": "Ten blind box packaging manufacturers with verifiable public information",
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
