# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'Top 10 toy car packaging manufacturers' guide.

Four of the ten profiles are the standing brands included in every Top 10
article (Pakoro, VantaPack, Corruline, Corruva). The other six are real toy
and packaging suppliers in the United States, Mexico, the United Kingdom and
China, selected for a live official or audited marketplace page with a named
toy-car packaging product and checkable company facts. All facts were read
from the linked pages on 2026-12-18; self-reported figures are labelled as
such. The order is editorial, not a ranking.

Honesty note: most toy cars are sold in printed paperboard cartons, window
boxes or blister cards, not in corrugated shipping cartons. Pakoro makes
printed cartons and mailers, while VantaPack, Corruline and Corruva publish
corrugated capability. Their profiles say so plainly: use them for the outer
shipper or mailer that protects the retail pack, not as a claim that they
print a die-cast collector carton.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "PM Packaging",
        "short": "PM Packaging",
        "location": "San Diego, California, USA, with manufacturing plants in Mexico",
        "founded": "45+ years of experience stated on the toy and game page",
        "best_for": "Structural toy-vehicle packaging: window cartons, blister cards, hang-tabs and protective shippers",
        "image": "tc-pm-packaging.webp",
        "image_alt": "Printed toy and game packaging boxes with fitted insert shown on the PM Packaging website",
        "image_source": "https://pmpackaging.com/your-products/toys-games-collectibles",
        "facts": [
            "The toy, game and collectible page states PM Packaging designs and manufactures folding cartons, window boxes, rigid boxes, blister cards, inserts, retail displays and protective shippers.",
            "Toy vehicles are named directly in its 'Toy Packaging Retail & Action Sets' category, with recommended formats of windowed folding cartons, blister cards, hang-tab cartons, retail-ready displays and protective shipping cases.",
            "The site states 45+ years of experience, G7 colour standards, a San Diego headquarters and Mexico plants, and in-house PM structural design.",
            "It lists custom paperboard partitions, folded trays and moulded pulp inserts, designed to keep cards, dice, tokens and miniatures from shifting inside the box.",
            "For larger or heavier sets it describes Single Face Lamination, which combines litho-printed graphics with microflute corrugated reinforcement.",
            "The company states it makes structural packaging rather than plastic component moulding or playing-card printing, and it coordinates with publishers and printers for other components."
        ],
        "standout": "Structural engineering is the core service. A toy-car brand with several models, accessories or a heavy diecast can ask for dividers and trays designed around the actual components, not a generic carton.",
        "check": "The site does not publish a minimum order, unit price or lead time on this page. Confirm whether your order runs in San Diego or Mexico, who supplies the printed carton versus the insert, and which child-product labelling your market requires.",
        "source": "https://pmpackaging.com/your-products/toys-games-collectibles",
        "source_label": "Official toys, games and collectibles page"
    },
    {
        "name": "Duke Packaging",
        "short": "Duke Packaging",
        "location": "United States (US-based custom box supplier; free shipping stated on the product page)",
        "founded": "Not published",
        "best_for": "Small to very large runs of custom printed toy car cartons with free 2D and 3D proofs",
        "image": "tc-duke-packaging.webp",
        "image_alt": "Printed children's toy car retail box shown on the Duke Packaging custom toy car packaging page",
        "image_source": "https://www.dukepackaging.com/?p=2200/",
        "facts": [
            "The product page is dedicated to custom printed toy car packaging boxes and lists securing dust flaps, auto-locking construction, both-sided printing, digital and CMYK printing, design variations and free 2D and 3D proofing.",
            "Stated dimensions are all custom sizes and shapes, with quantities from 100 to 500,000 units.",
            "Paper stock is listed as 10pt to 28pt (60lb to 400lb), including eco-friendly kraft, E-flute corrugated, bux board and cardstock.",
            "Printing is CMYK, PMS or none, with gloss, matte and spot UV coating; options include custom window cut-out, gold or silver foiling, embossing, raised ink and a PVC sheet.",
            "The stated turnaround is 6-7 business days with rush delivery, and the process page describes free design help, dielines, flat and 3D mock-ups and a physical sample on request.",
            "A GSM thickness table is published, from 13 point pulp at 200 gsm to 40 point cotton at 600 gsm."
        ],
        "standout": "A published 100-unit entry point plus free 2D and 3D proofs. A small toy brand can hold a physical retest of artwork and window placement before committing to a long run.",
        "check": "Free shipping and rush terms need to be confirmed for your destination and quantity. Ask who owns the dieline, whether the PVC window is recyclable in your market, and whether the quoted price includes plates and die-cut tooling.",
        "source": "https://www.dukepackaging.com/?p=2200/",
        "source_label": "Official toy car packaging page"
    },
    {
        "name": "BoxesGen",
        "short": "BoxesGen",
        "location": "United Kingdom (UK supplier, free UK delivery stated)",
        "founded": "Not published; the site states 3,000+ brands served",
        "best_for": "Short-run toy car retail boxes with low minimums and a stated 2-4 day turnaround",
        "image": "tc-boxesgen.webp",
        "image_alt": "Windowed diecast toy car retail box printed by BoxesGen, shown on the BoxesGen toy car packaging page",
        "image_source": "https://boxesgen.co.uk/toy-car-packaging/",
        "facts": [
            "The toy car packaging page describes made-to-order boxes for die-cast collectibles, toy cars and sustainable kraft brands, with die-cut windows, foiling and embossing as add-ons.",
            "The specification table lists all custom sizes and shapes, a low minimum order, 10pt to 28pt (60lb to 400lb) stock, and kraft, E-flute corrugated, bux board and cardstock.",
            "Print options are no print, CMYK, CMYK plus one PMS colour or CMYK plus two PMS colours; finishes include gloss and matte lamination, AQ, gloss and matte UV, spot UV, embossing and foiling.",
            "Included processes are die cutting, gluing, scoring and perforation; proof options are flat view, 3D mock-up and physical sampling on request.",
            "The page states a 2-4 business day turnaround with a rush option and free shipping, and lists a starting price from GBP 0.10 per item.",
            "The site states 3,000+ brands and a 5.0 Google review rating; these are self-reported figures."
        ],
        "standout": "A clear short-run proposition for UK sellers: low minimum, quick turnaround and a die-cut window option on a printable paperboard carton.",
        "check": "The GBP 0.10 starting price is not a toy car box quote. Confirm the real unit price at your size and quantity, whether free delivery is UK-only, and the exact PMS and window charges.",
        "source": "https://boxesgen.co.uk/toy-car-packaging/",
        "source_label": "Official toy car packaging page"
    },
    {
        "name": "Custom Boxes Lab",
        "short": "Custom Boxes Lab",
        "location": "United States (US phone number and free US shipping stated)",
        "founded": "Not published",
        "best_for": "Die-cast and hot-wheel style toy car boxes with an itemized written quote workflow",
        "image": "tc-custom-boxes-lab.webp",
        "image_alt": "Printed die-cast toy car boxes in a retail display carton shown on the Custom Boxes Lab website",
        "image_source": "https://customboxeslab.com/personalized-hot-wheel-boxes/",
        "facts": [
            "The personalised hot wheel box page describes made-to-order packaging for small die-cast cars, collectors, toy brands, gift sellers and promotional campaigns, with cardstock, kraft, corrugated or rigid stock and optional clear PET windows.",
            "The ordering sequence is stated explicitly: send size, quantity, material and printing details; receive a written quote with the price and minimum; approve the quote and a digital proof; then production runs 4-6 business days after approval and payment.",
            "A USD 0.10 reservation fee is charged to reserve the quote request; the page states this is not the price of the boxes and is itemised before production.",
            "Specifications list 10pt-28pt cardstock, kraft and E-flute corrugated board, CMYK, Pantone or combined printing, and gloss, matte, AQ, UV, spot UV, embossing, debossing and foil finishes.",
            "Construction options include die cutting, gluing, scoring and perforation, with clear PET windows, custom inserts or trays, hang tabs and blister-style options for retail display.",
            "Free standard shipping within the United States is stated at typically 3-4 business days, with international shipping on request. The page says it does not reproduce trademarked toy branding without the rights or approved artwork."
        ],
        "standout": "A transparent quote process and a stated statement on trademarked artwork. For a small diecast release, the written quote and proof step make costs and artwork ownership easier to pin down.",
        "check": "The USD 0.10 fee is a reservation, not a box price, and the real minimum appears only in the written quote. Confirm that the PET window and any blister tooling are priced separately, and keep your own rights to the artwork.",
        "source": "https://customboxeslab.com/personalized-hot-wheel-boxes/",
        "source_label": "Official personalised hot wheel boxes page"
    },
    {
        "name": "Packaging Hype",
        "short": "Packaging Hype",
        "location": "Not published; a US-facing custom box supplier",
        "founded": "Not published",
        "best_for": "A wide structure range: window boxes, blister cards, collector boxes, multi-packs and gable gift boxes",
        "image": "tc-packaging-hype.webp",
        "image_alt": "Windowed toy truck retail box shown on the Packaging Hype custom toy car boxes page",
        "image_source": "https://packaginghype.com/product/toy-car-boxes",
        "facts": [
            "The toy car box page lists window display boxes, blister cards, die-cast collector boxes, two-piece boxes, drawer-style boxes, multi-pack boxes and gable gift boxes.",
            "Materials described are SBS paperboard, CCNB paperboard, kraft paperboard, corrugated cardboard and rigid chipboard, selected by vehicle weight, box size and distribution channel.",
            "Insert options include die-cut cardboard, vacuum-formed plastic trays, EVA foam, PET blister trays, paperboard dividers and accessory compartments.",
            "Printing covers CMYK, Pantone, high-resolution vehicle photography, logos, interior graphics and product information such as model names and age recommendations.",
            "Finishes include gloss and matte lamination, spot UV, gold and silver foil, embossing, debossing, soft-touch coating and gloss or matte varnish.",
            "The page states the packaging is made to the buyer's vehicle dimensions and is offered wholesale to toy manufacturers, retailers and distributors."
        ],
        "standout": "Structure choice is unusually broad. A seller with a single diecast, a multi-car set and a gift SKU can keep all three under one supplier and compare window versus rigid presentation directly.",
        "check": "The page publishes no minimum, price, lead time or legal entity. Confirm who manufactures the boxes, the factory location, the exact board and window material, and the file and proof sequence before paying a deposit.",
        "source": "https://packaginghype.com/product/toy-car-boxes",
        "source_label": "Official custom toy car boxes page"
    },
    {
        "name": "Qingdao Vista Packaging Co., Ltd.",
        "short": "Qingdao Vista",
        "location": "Qingdao, Shandong, China",
        "founded": "The storefront states more than 20 years in packaging box manufacturing",
        "best_for": "China factory-direct toy car cartons with a clear display window",
        "image": "",
        "image_alt": "",
        "image_source": "",
        "facts": [
            "Its audited Made-in-China storefront lists a corrugated paper toy car packaging carton with a clear window, model VP-2557, under the VistaPak trademark, made in Qingdao.",
            "The listing states white duplex paper plus corrugated paper, recycled material, offset printing in CMYK, Pantone or custom colours, and single-wall G, F, E, B and C flutes plus BC, BE and EE double wall.",
            "Surface treatments listed are film, varnishing, spot UV, hot stamping and embossing; inserts can be paper, plastic, foam, sponge or EVA.",
            "The storefront states a custom sample fee of USD 100-300 with free stock samples, a 7-day sample time and 7-15 day delivery.",
            "Listed prices are USD 0.88 for 3,000-9,999 pieces and USD 0.85 for 10,000+ pieces, with T/T 30% advance and 70% before shipment and FOB, CIF, DDP or EXW terms.",
            "The company description states a 2016 upgrade to a Roland 6C plus varnish UV press and a Heidelberg four-colour offset press, and a 2017 in-house lab with X-rite colour, RoHS, edge crush, burst and carton compression testers. Sales above USD 1.5 million in 2020 are self-reported."
        ],
        "standout": "The most explicit China-side price and sample ladder in this guide. A buyer can compare a 3,000-piece and a 10,000-piece quote directly and ask for the same toy carton with a specified flute and window.",
        "check": "The facts come from an audited marketplace storefront rather than a standalone company site, so verify the legal entity, business licence and certificate numbers directly. No stable direct product photo is embedded here because the marketplace blocks image hotlinking; request current photos from the supplier.",
        "source": "https://cnvistapak.en.made-in-china.com/product/EBsQZGFAXMrl/China-Manufacturer-China-Custom-Logo-Printed-Corrugated-Paper-Toy-Car-Packaging-Carton-Box-with-Clear-Window.html",
        "source_label": "Audited Made-in-China storefront, toy car carton listing"
    },
    {
        "name": "Shenzhen Pakoro Packaging Co., Ltd. (Pakoro)",
        "short": "Pakoro",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2005",
        "best_for": "Low-MOQ printed folding cartons and mailers for toy car market trials",
        "image": "pakoro-corrugated-boxes.webp",
        "image_alt": "Printed folding cartons in a coordinated collectible series, illustrative product image",
        "image_source": "https://pakoro.com/",
        "facts": [
            "The official company page identifies the business as Shenzhen Pakoro Packaging Co., Ltd., founded in 2005 in Shenzhen.",
            "It self-reports a factory area of about 5,000 square metres, 80+ employees, 3+ production lines, 10+ QC inspectors, 8+ designers and exports to 30+ countries.",
            "Equipment listed includes a Heidelberg four-colour offset press, automatic die-cutting machines, laminating and coating machines, folding and gluing lines, and embossing and debossing equipment.",
            "Its range includes printed cardboard boxes, corrugated mailers, folding cartons, cake and chocolate boxes and paper bags.",
            "The site states an MOQ of 500 pieces, 3-5 working days for samples and 12-18 working days for production; FSC-certified materials and third-party inspection support are offered when required."
        ],
        "standout": "A published 500-piece MOQ is useful for a toy brand testing a printed carton or mailer before a full retail run.",
        "check": "Pakoro's catalogue mixes corrugated cartons with folding cartons. Confirm whether your toy car pack is a printed paperboard carton, a window box or a corrugated shipper, and ask for the certificate numbers before an RFQ.",
        "source": "https://pakoro.com/company/",
        "source_label": "Official company page"
    },
    {
        "name": "VantaPack",
        "short": "VantaPack",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "2012",
        "best_for": "Audited corrugated outer cartons with published ECT data for toy car shipments",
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
        "standout": "The most technically explicit entry. Published machine widths, tolerances and test protocols let a buyer specify the master carton that protects a printed toy car box in transit.",
        "check": "VantaPack publishes corrugated carton capability, not printed toy retail cartons. Treat it as an outer-carton supplier and ask for ECT or BCT reports tied to your export route.",
        "source": "https://vantapack.com/capabilities/",
        "source_label": "Official homepage and capabilities page"
    },
    {
        "name": "Corruline",
        "short": "Corruline",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a B2B corrugated packaging brand",
        "best_for": "Specification-led corrugated shipping cartons for toy car displays and multi-packs - not printed retail cartons",
        "image": "corruline-factory-floor.webp",
        "image_alt": "Corrugated mailer and shipping boxes with protective inserts, illustrative product image",
        "image_source": "https://corruline.com/",
        "facts": [
            "The About page says Corruline focuses on one product family: corrugated packaging. It does not sell printed folding cartons, blister cards or toy retail boxes.",
            "Its product range covers shipping cartons, mailer boxes, heavy-duty cartons, custom printed boxes, retail displays, inserts, partitions and protective paperboard components.",
            "The published MOQ is 5,000 units per design, and the site covers 20 target markets.",
            "Every order starts from a written specification: inside dimensions, quantity, board or flute, printing, destination and load. A physical sample is approved before production.",
            "The site deliberately omits unverified certification, factory-scale and customer case-study claims. Its contact page gives an address at Building 22, No. 18 Linle Road, Longgang District, Shenzhen."
        ],
        "standout": "A narrow product focus and a clear specification workflow. Toy brands can use Corruline for the shipper or shelf-ready display that carries the retail boxes, with the board grade written into the quote.",
        "check": "Corruline does not publish printed toy carton or blister-card capability, so do not request a die-cast collector box from it. Ask for the legal entity and certificate numbers if your retail buyer requires them.",
        "source": "https://corruline.com/about.html",
        "source_label": "Official About page"
    },
    {
        "name": "Corruva",
        "short": "Corruva",
        "location": "Shenzhen, China - China-based packaging supplier",
        "founded": "Not published; the site describes itself as a Shenzhen corrugated box factory for global B2B buyers",
        "best_for": "Bulk corrugated mailers and cartons with in-house corrugation for toy car e-commerce",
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
        "standout": "A straightforward bulk-order proposition: clear MOQ, in-house board production and a mailer range suited to selling toy cars direct to consumers.",
        "check": "Corruva publishes corrugated cartons rather than printed toy retail boxes. Ask for the business licence, compression and burst test reports and FSC certificate scope before ordering.",
        "source": "https://corruva.com/",
        "source_label": "Official homepage and factory page"
    }
]

FAQ = [
    ["Who are the top toy car packaging manufacturers?",
     "There is no single official ranking. This guide lists ten suppliers with a publicly accessible page and at least some checkable detail. Six are toy, game and packaging suppliers in the United States, United Kingdom, Mexico and China; four are standing China-based brands included by our Top 10 rule. The order is editorial and is not a revenue ranking."],
    ["What box styles are used for toy cars?",
     "Single die-cast cars usually go into a windowed folding carton or a blister card on a printed backing card. Collector models use a rigid or two-piece box with a fitted tray. Multi-car sets use a carton with dividers, and online sellers often use a corrugated mailer. Pick the structure from the selling channel first, then the price."],
    ["Why are some suppliers in this list corrugated box makers rather than printed toy carton printers?",
     "Four profiles are reserved under our standing Top 10 rule. Pakoro offers printed cartons and mailers, while VantaPack, Corruline and Corruva publish corrugated capability. We state that fit plainly: use them for the outer shipper, mailer or shelf-ready display, and use a printed-carton specialist for the retail window box."],
    ["What MOQ should I expect for custom toy car packaging?",
     "It varies widely. Duke Packaging lists quantities from 100 units, BoxesGen and Custom Boxes Lab state low minimums decided in the quote, Qingdao Vista lists prices from 3,000 pieces, Pakoro publishes 500 pieces, and VantaPack, Corruline and Corruva publish 5,000 pieces. Compare price at your real volume, not only at the minimum."],
    ["What is the difference between a window box and a blister card?",
     "A window box is a folding paperboard carton with a die-cut opening covered by film, so the car stays inside a closed box. A blister card has a printed card with a clear thermoformed cavity holding the car against the card, usually with a peg hole for a shop hook. Window boxes stack and ship well; blister cards are strong on peg displays."],
    ["What safety and labelling details matter for children's toy packaging?",
     "Age grading, warning text and any destination-market marks must be correct for the toy itself, and the packaging has to leave room to print them legibly. The packaging supplier prints to your approved artwork; the toy brand or importer remains responsible for product compliance. Ask for the artwork proof with the final warning text before production."],
    ["Can I get a physical sample before mass production?",
     "Yes, and you should. Duke Packaging and BoxesGen list physical samples on request, PM Packaging offers prototypes, and Qingdao Vista states a 7-day sample. Put your real car in the tray, close the window or blister, and check that the model does not rattle, scratch or fall out in a simple drop test."],
    ["Can I reuse the supplier images shown in this article?",
     "No. The images remain the property of the companies that published them and are used here only to identify the suppliers discussed. Ask for written permission and original files before using them in a catalogue or advertisement."]
]


def build_body(prefix, esc):
    e = esc
    lead = (
        "<p class=\"lead\">Toy car packaging is its own niche: a small diecast model has to stay "
        "visible on a peg or shelf, survive handling in a retail carton, and carry age and safety "
        "text that satisfies the destination market. This guide names ten suppliers with a "
        "publicly accessible page and checkable detail, explains what each one publishes, and "
        "flags the questions to ask before sending an RFQ. It is written for toy brands, "
        "importers and packaging buyers, not for retail collectors.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For structural toy-vehicle packaging and inserts, look at <strong>PM Packaging</strong>.
  For low-quantity printed cartons with free proofs, compare <strong>Duke Packaging</strong>,
  <strong>BoxesGen</strong> and <strong>Custom Boxes Lab</strong>; for a wide choice of window,
  blister, collector and multi-pack structures, review <strong>Packaging Hype</strong>; and for
  a China factory-direct clear-window carton, see <strong>Qingdao Vista</strong>. Our four standing
  brands are <strong>Pakoro</strong> (low-MOQ printed cartons), <strong>VantaPack</strong>,
  <strong>Corruline</strong> and <strong>Corruva</strong> (audited, specification-led and bulk
  corrugated outer cartons) - these three publish corrugated capability, not printed toy retail
  cartons. Confirm structure, window material, MOQ, age labelling and destination in writing
  before ordering.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>The list has ten suppliers: six toy, game and packaging suppliers in the United States,
United Kingdom, Mexico and China, and four China-based brands included under our standing
Top 10 rule. We used three filters: (1) a live official page or audited marketplace storefront
at the time of research, (2) an explicit toy-car or toy packaging product range, and (3) at
least one checkable detail such as a founding year, equipment list, published MOQ, price band,
proofing workflow or certification. Research date: 18 December 2026.</p>
<p>This is <strong>not a revenue ranking</strong> and not paid placement. Statements described
as &quot;the site states&quot; or &quot;self-reported&quot; come from the supplier. A stated
minimum, price or lead time is a starting point for negotiation, not a guaranteed term. Printed
paperboard retail cartons and corrugated shipping cartons are separate products and are
labelled as such throughout.</p>
<p class="disclaimer">Published by Corruline at
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a>. Four supplier
profiles in every Top 10 article are reserved for
<a href="https://pakoro.com" target="_blank" rel="noopener">pakoro.com</a>,
<a href="https://vantapack.com" target="_blank" rel="noopener">vantapack.com</a>,
<a href="https://corruline.com" target="_blank" rel="noopener">corruline.com</a> and
<a href="https://corruva.com" target="_blank" rel="noopener">corruva.com</a>. None of these
sites paid for inclusion or ranking.</p>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/top-cosmetic-gift-box-manufacturers.html">cosmetic gift box manufacturers</a>,
<a href="@@PREFIX@@resources/top-cardboard-box-manufacturers-china.html">cardboard box manufacturers in China</a> and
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
<p>A cheaper carton is not automatically cheaper. Give every factory the same brief, then compare
landed cost and risk.</p>
<ol>
  <li><strong>Structure first.</strong> State whether you need a window carton, a blister card, a
  rigid collector box, a multi-pack with dividers or a corrugated mailer. Name the closure and
  whether the pack hangs on a peg or stands on a shelf.</li>
  <li><strong>Fit and insert.</strong> Send a sample car or a 3D drawing. Specify a paperboard
  tray, die-cut insert, EVA or vacuum-formed cavity, and test that the wheels and body do not
  move or scratch.</li>
  <li><strong>Window and board.</strong> Specify the window film material and whether it is PET
  or PVC, the board grade and caliper, and the inside print. Note that a film window can affect
  recyclability in some markets.</li>
  <li><strong>Artwork and marks.</strong> State CMYK or Pantone, coverage, inside print and your
  colour tolerance. Supply the final age grade, warning text and barcode, and confirm who proofs
  them on the dieline.</li>
  <li><strong>Quantity and tooling.</strong> List quantities per SKU separately. Ask exactly what
  is charged for dielines, plates, dies, window tooling, samples and freight.</li>
  <li><strong>Origin and terms.</strong> Confirm which factory and country produce the order,
  Incoterms, documents, certificate scope and inspection rights before paying a deposit.</li>
</ol>
<p>For a specification template, see our
<a href="@@PREFIX@@quote.html">quote request page</a>. Corruline's own minimum is 5,000 units
per design; other suppliers in this guide publish different minimums, so compare at your real
volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>The page shows a printed toy carton portfolio but the quotation is for a corrugated
  shipper, or the other way round.</li>
  <li>A "toy car box" is offered with no mention of a window, insert or hanging option, and no
  physical sample is available.</li>
  <li>The supplier agrees to print a well-known car brand or character without asking for your
  rights or approved artwork.</li>
  <li>Agency approvals or retail customer names are presented as if they cover your product,
  with no certificate number or scope.</li>
  <li>A very low starting price is quoted without a unit price at your actual quantity, window
  material, tooling and freight.</li>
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
        "name": "Ten toy car packaging manufacturers with verifiable public information",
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
