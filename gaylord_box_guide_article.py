# -*- coding: utf-8 -*-
"""Content and HTML builder for 'What Is a Gaylord Box? A Guide for Bulk Material Buyers'.

B2B specification guide for new, custom-manufactured corrugated bulk bins. Distinguishes
generic bulk containers from archival brand names and used-bin resale, and states
assumptions and verification requirements explicitly.
"""

FAQ = [
    ["What is a Gaylord box?",
     "A Gaylord box is a large, pallet-sized corrugated bulk container used to ship, store and handle loose or bulk material. Most are built on a 48 x 40 in (1219 x 1016 mm) GMA pallet footprint with heights around 24-48 in, multi-wall corrugated side panels, and a full-flap, four-flap or recessed base. The term is used generically for heavy bulk bins, often called pallet boxes, bulk bins or skid boxes. It is unrelated to the Gaylord Archival brand of museum and preservation storage boxes."],
    ["Why is it called a Gaylord box?",
     "The name is generally traced to the Gaylord Container Corporation, which popularised large corrugated bulk containers in the United States. In procurement today, 'Gaylord' is a generic category name for a pallet-sized corrugated bulk bin — new or used, rectangular or octagonal — and is not a single manufacturer's product specification."],
    ["How much weight can a Gaylord box hold?",
     "There is no universal rating. Capacity depends on wall count, liner and medium weights, flute direction, base construction, pallet support, load distribution, stack height and dwell time. Listed capacities for used bins vary widely with condition, and a used container that has been stacked or exposed to moisture is weaker than a new one. For a new custom bulk bin, specify the maximum filled weight, stack layers and duration, then confirm the design with a compression test (ASTM D642 / ISO 12048) and a loaded stack test (ISO 2234 / ISTA 3E) on a physical sample."],
    ["What is the difference between a Gaylord box and a pallet box?",
     "In most North American purchasing conversations, they are the same category: a pallet-sized corrugated bulk container. 'Gaylord' is the common trade name, especially in the US and for resale of used bins; 'pallet box' or 'bulk bin' is more common in new-build industrial specifications. Some suppliers use 'half Gaylord' for a shorter bin around 24 in tall and 'octagonal Gaylord' for an eight-sided design that resists bulging."],
    ["Can a Gaylord box hold liquids or wet scrap?",
     "An ordinary corrugated Gaylord is not a liquid container. Dry bulk solids such as pellets, resin, dry ingredients, parts and recyclables are the normal application. If contents are damp, oily or liquid, a polyethylene liner or barrier bag may control leakage for short handling, but a truly liquid fill requires a purpose-built, tested bulk-liquid container — not a standard corrugated bin. Confirm food-contact or regulatory requirements separately."],
    ["Should I buy new custom Gaylord boxes or used ones?",
     "Used Gaylords can be economical for non-critical, short-cycle domestic handling when you can inspect each unit and accept variable condition. New custom-manufactured bins are the better fit when you need consistent dimensions, a verified load rating, a specific base or liner, custom printing for inventory control, or export supply in container quantities. Corruline manufactures new bulk bins to specification with an MOQ of 5,000 units per design; we do not trade used boxes."],
]


def build_body(prefix, esc):
    e = esc
    slug = 'gaylord-box-bulk-buyers-guide'
    cta_href = '%squote.html?source=%s' % (prefix, slug)

    def cta(text, heading='Specify a new bulk bin for your material'):
        return ('<div class="answer-box" style="margin:24px 0">'
                '<h3>%s</h3><p>Share your material, bulk density, footprint, wall count and stack plan. '
                'Corruline manufactures custom corrugated bulk bins in China with an MOQ of 5,000 units '
                'per design, and prepares a physical sample before production.</p>'
                '<p><a class="btn btn-primary" href="%s">%s</a></p></div>' % (e(heading), cta_href, e(text)))

    def fig(img, alt, caption):
        return ('<figure style="margin:22px 0"><img src="%sassets/img/%s" alt="%s" '
                'loading="lazy" style="width:100%%;height:auto;border-radius:8px;border:1px solid var(--line)">'
                '<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">%s</figcaption></figure>'
                % (prefix, img, e(alt), e(caption)))

    lead = (
        "<p class=\"lead\">A Gaylord box is a large, pallet-sized corrugated bulk container used to move "
        "and store loose material, parts and recyclables. Despite the name, it is a generic packaging "
        "category — not a single brand or a fixed load rating. For a bulk buyer, the useful question is "
        "not 'what is it called' but how to specify footprint, wall count, base, pallet, liner and "
        "verified load capacity for the material you actually handle. This guide covers those decisions "
        "from a China corrugated factory perspective.</p>"
    )

    short_answer = """
<div class="answer-box">
  <h2>Short answer: what a Gaylord box is</h2>
  <p>A <strong>Gaylord box</strong> (also called a pallet box, bulk bin or skid box) is a heavy
  multi-wall corrugated container sized to a pallet footprint — commonly <strong>48 x 40 in
  (1219 x 1016 mm)</strong> with heights from <strong>24 to 48 in</strong> — used for bulk solids,
  industrial parts, resin, recyclables and dry ingredients. Walls are typically 3 to 6 plies of
  corrugated board, with a full-flap, four-flap or recessed base and an optional wood pallet, PE
  liner or separate lid. The name comes from the Gaylord Container Corporation and is now generic;
  it is unrelated to Gaylord Archival preservation boxes. Capacity must be specified and verified
  per application, not inferred from the word "Gaylord".</p>
</div>
"""

    origin = """
<h2 id="origin">The name, the category and a common confusion</h2>
<p>In US industrial purchasing, "Gaylord" is shorthand for a pallet-sized corrugated bulk bin. The
term is widely associated with the Gaylord Container Corporation, which helped popularise these
containers; today it is used generically for both new and used bulk bins from many suppliers. You
will also see the same product listed as a <strong>bulk bin</strong>, <strong>pallet box</strong>,
<strong>skid box</strong>, <strong>bin box</strong> or <strong>corrugated bulk container</strong>.
A "half Gaylord" usually means a shorter bin around 24 in high, while an "octagonal Gaylord" has
eight side panels that resist outward bulging under dense loads.</p>
<p><strong>Important disambiguation:</strong> a search for "Gaylord" also returns
<em>Gaylord Archival</em>, a separate brand of acid-free preservation and museum storage boxes.
Those archival cartons are not bulk industrial bins, and they should not be used as a specification
reference for palletised freight. Likewise, most "Gaylord box" search results are used-box
resellers quoting variable condition and local truckload quantities — a different buying channel
from new factory-manufactured bulk bins.</p>
"""

    photo1 = fig('gaylord-box-bulk-bin-pallet.webp',
                 'Large multi-wall corrugated Gaylord bulk bin on a 48 by 40 inch wooden pallet',
                 'Illustrative configuration: a new rectangular multi-wall corrugated bulk bin on a GMA pallet.')

    cta1 = cta('Get a new bulk bin specification quote', 'Buying new custom Gaylord boxes?')

    anatomy = """
<h2 id="anatomy">Construction: the seven items that define a bulk bin</h2>
<p>Two bins both called "48 x 40 x 36 Gaylord" can behave very differently. Lock down these seven
specification items before comparing prices:</p>
<div class="table-scroll"><table>
<thead><tr><th>Specification item</th><th>Common options</th><th>What it affects</th></tr></thead>
<tbody>
<tr><td><strong>1. Footprint</strong></td><td>48 x 40 in (1219 x 1016 mm) GMA; 40 x 40 in; 40 x 48 in; custom</td><td>Pallet compatibility, warehouse slotting, container loading pattern</td></tr>
<tr><td><strong>2. Height</strong></td><td>24, 30, 36, 40, 48 in (approx. 610-1219 mm)</td><td>Filled volume, stacked height, centre of gravity and tip risk</td></tr>
<tr><td><strong>3. Wall count &amp; board</strong></td><td>3-wall, 4-wall, 5-wall, 6-wall; kraft liner and medium weights specified per ply</td><td>Compression strength, bulge resistance, puncture and handling life</td></tr>
<tr><td><strong>4. Shape</strong></td><td>Rectangular (4 panels) or octagonal (8 panels)</td><td>Octagonal shapes distribute outward pressure from dense or flowing contents</td></tr>
<tr><td><strong>5. Base style</strong></td><td>Full flap, four-flap (openable), recessed / tray bottom</td><td>Forklift support, bottom discharge, leakage and stacking stability</td></tr>
<tr><td><strong>6. Pallet / skids</strong></td><td>Bin glued or strapped to a wood GMA pallet; separate skids; no pallet</td><td>Forklift and pallet-jack entry, floor bearing, export ISPM 15 requirements</td></tr>
<tr><td><strong>7. Liner &amp; closure</strong></td><td>PE bag or tubular liner, separate corrugated lid, dust cover, strapping</td><td>Moisture control, contamination, content retention during stacking</td></tr>
</tbody></table></div>
<p>Unlike a standard shipping carton that ships flat and is assembled at the pack line, a large
bulk bin is often delivered set-up and strapped to pallets, or flattened in bundles for export.
Confirm the delivered form, cartons per truck or container, and unloading method with your
freight forwarder before release.</p>
"""

    diagram1 = fig('gaylord-box-footprint-anatomy.webp',
                   'Schematic of Gaylord box 48 by 40 inch GMA pallet footprint and specification items',
                   'Original schematic, not to scale: standard GMA footprint and the seven items to lock down in a bulk bin RFQ.')

    photo2 = fig('gaylord-box-multiwall-edge.webp',
                 'Macro detail of multi-wall corrugated board edge showing separate liner and flute layers',
                 'Illustrative material detail: three to five distinct corrugated layers in a heavy multi-wall bulk bin wall.')

    materials = """
<h2 id="materials">Matching the bin to the material</h2>
<p>Bulk density, flow behaviour, abrasion and moisture content decide the wall and base more than
the product name does. The table below gives starting design questions, not guaranteed load
ratings.</p>
<div class="table-scroll"><table>
<thead><tr><th>Material group</th><th>Key handling risk</th><th>Starting specification questions</th></tr></thead>
<tbody>
<tr><td><strong>Plastic resin, pellets, granules</strong></td><td>Outward bulge, static, contamination</td><td>4-5 wall rectangular or octagonal; PE liner; full-flap base strapped to a GMA pallet; verify filled weight and stack height</td></tr>
<tr><td><strong>Metal scrap, castings, machine parts</strong></td><td>Point impact, puncture, heavy local load</td><td>5-6 wall board, reinforced base, pallet with adequate deck boards; never rely on nominal "used bin" capacities</td></tr>
<tr><td><strong>Dry food ingredients, grain, seed</strong></td><td>Moisture, pest entry, food-contact compliance</td><td>Clean new board, food-grade liner, sealed closure and lid; confirm applicable food-contact documentation for your market</td></tr>
<tr><td><strong>Industrial components, fasteners, textiles</strong></td><td>Stacking creep, mixed-SKU sorting</td><td>3-4 wall bin, optional printed identification panels, separate lid for dust protection</td></tr>
<tr><td><strong>Recyclables, OCC, (corrugated) offcuts</strong></td><td>Variable density and rough handling</td><td>3-4 wall bin sized to forklift and dock; used bins may be acceptable if inspected</td></tr>
<tr><td><strong>Damp, oily or liquid contents</strong></td><td>Board softening, leakage, contamination</td><td>Do not use a standard corrugated Gaylord for liquids; specify a tested bulk-liquid container or consult an engineer for a lined system</td></tr>
</tbody></table></div>
<p>If your material is dense and free-flowing, ask for a bulge and side-wall deflection check on
the loaded sample. An octagonal wall or internal corner posts can help distribute lateral pressure
that a flat four-panel wall concentrates at the seams.</p>
"""

    diagram2 = fig('gaylord-box-base-liner-options.webp',
                   'Schematic of Gaylord box full flap, four-flap and recessed base configurations',
                   'Original schematic, not to scale: base styles, pallet support and liner options for bulk bins.')

    cta2 = cta('Send your material and load data', 'Need a bulk bin matched to your material?')

    load = """
<h2 id="load">Load planning: static, dynamic and stacked</h2>
<p>Three separate checks keep a bulk bin programme out of trouble:</p>
<ol>
  <li><strong>Static filled weight and floor bearing.</strong> A bin loaded with dense metal or
  pellets can exceed what a warehouse slab, mezzanine or standard pallet deck was designed for.
  Confirm the filled weight including pallet and liner with your facilities team.</li>
  <li><strong>Dynamic handling.</strong> Forklift tine entry, abrupt stops and pallet-jack lifts
  load the base and lower side panels differently from a static stack. Strapping or gluing the bin
  to the pallet is common, but the strap must not cut into bare carton edges; use edge protectors
  where needed.</li>
  <li><strong>Stacked dwell time and humidity.</strong> Corrugated board loses compression strength
  under sustained load and high relative humidity. Published industry guidance suggests roughly 65%
  strength retention after 30 days and 55% after 90 days, with further loss near 85% RH. Apply a
  safety factor of 3-4 for long-duration or humid storage, and avoid stacking beyond the verified
  rating of the lowest bin.</li>
</ol>
<p>Verification methods are the same ones used for heavy shipping cartons: ASTM D642 / ISO 12048
for compression resistance, ISO 2234 for loaded stacking, and ISTA 3E for unitised distribution
simulation. For basic compression principles, see our
<a href="@@PREFIX@@resources/how-much-weight-can-a-corrugated-box-hold">weight capacity guide</a> and
<a href="@@PREFIX@@resources/ect-vs-burst">ECT vs burst guide</a>.</p>
"""

    new_vs_used = """
<h2 id="new-vs-used">New custom factory bins vs used domestic stock</h2>
<div class="table-scroll"><table>
<thead><tr><th>Decision factor</th><th>New custom bulk bin (factory)</th><th>Used Gaylord (reseller)</th></tr></thead>
<tbody>
<tr><td>Dimensional consistency</td><td>Specified and produced to drawing</td><td>Varies by 1-2 in or more; condition varies</td></tr>
<tr><td>Load confidence</td><td>Grade and sample test agreed per order</td><td>Prior use, moisture and damage unknown unless inspected</td></tr>
<tr><td>Base, liner and print</td><td>Custom base, PE liner, lid, part/SKU markings available</td><td>Limited to what is in local stock</td></tr>
<tr><td>Minimum quantity</td><td>Typical factory MOQ 5,000 units per design (Corruline)</td><td>Often sold by pallet or truckload</td></tr>
<tr><td>Lead time and freight</td><td>Production plus ocean freight from China</td><td>Local delivery, often faster</td></tr>
<tr><td>Best fit</td><td>Recurring industrial programmes, export supply, controlled specs</td><td>Short-term domestic use where variable condition is acceptable</td></tr>
</tbody></table></div>
<p>Used bins are a legitimate choice for low-risk domestic loops. For a repeatable supply chain —
especially one supplying multiple plants or exporting packaging with your own components — the
ability to specify board, base, liner and markings and to verify a sample is worth more than the
unit savings on inconsistent stock. Our <a href="@@PREFIX@@resources/source-from-china">China sourcing
guide</a> explains the sampling, inspection and export steps for new custom production.</p>
"""

    rfq = """
<h2 id="rfq">Buyer checklist and copy-ready RFQ brief</h2>
<p>Before releasing a bulk order, confirm each point below and attach a drawing or sample of the
current bin if one exists:</p>
<ul>
  <li>Material description, bulk density (kg/m³ or lb/ft³), maximum filled weight per bin</li>
  <li>Inside or outside footprint and height; target volume in litres or cubic feet</li>
  <li>Wall count, preferred board grade or ECT, rectangular vs octagonal</li>
  <li>Base style, pallet type and whether the bin is strapped or glued to the pallet</li>
  <li>Stack layers, storage duration, indoor/outdoor exposure and humidity range</li>
  <li>PE liner, barrier coating, lid and any printed part or barcode identification</li>
  <li>Delivered form (set-up on pallets or flat-packed), Incoterms and destination port</li>
  <li>Acceptance tests: compression, loaded stack, and a live handling trial</li>
</ul>
<div class="note">
<p style="margin:0 0 8px"><strong>Copy-paste RFQ template for a new Gaylord / bulk bin</strong></p>
<p style="margin:0;font-family:monospace;font-size:13px;white-space:pre-wrap">Product: new corrugated Gaylord / pallet bulk bin
Material: ___ ; bulk density ___ kg/m3 ; max filled weight ___ kg
Footprint: 48 x 40 in GMA / other ___ ; height ___ in (___ mm)
Wall count / board: ___ wall, target ECT ___ lb/in orburst ___ psi
Shape / base: rectangular / octagonal ; full flap / four-flap / recessed
Pallet: wood GMA, ISPM 15 where required ; strapped / glued / none
Liner &amp; lid: PE bag ___ gauge / none ; separate lid yes / no
Stacking: ___ high for ___ days ; indoor / outdoor ; humidity ___ %RH
Handling: forklift / pallet jack / bottom discharge ; delivered set-up / flat
Validation: ASTM D642 / ISO 12048 + ISO 2234 (loaded stack) + ISTA 3E if unitised
Volume: ___ units per order, ___ units per year ; MOQ 5,000 per design
Destination: ___ port / plant ; Incoterms ___</p>
</div>
<p>Related reading: <a href="@@PREFIX@@resources/corrugated-box-size-chart">corrugated box size chart</a>,
<a href="@@PREFIX@@resources/single-vs-double-wall-weight-capacity">board weight capacity</a>, and our
<a href="@@PREFIX@@products/heavy-duty-corrugated-boxes">heavy-duty corrugated boxes</a> and
<a href="@@PREFIX@@products/corrugated-shipping-boxes">corrugated shipping boxes</a> ranges. For an
overview of all technical guides, visit the <a href="@@PREFIX@@resources">Resources hub</a> or our
<a href="@@PREFIX@@solutions.html">packaging solutions page</a>.</p>
"""

    cta3 = cta('Request a bulk bin quotation', 'Planning a 5,000+ unit bulk bin order?')

    sources = """
<h2 id="sources">Standards and references</h2>
<ul style="font-size:13px;color:var(--muted)">
  <li>ASTM D642, <em>Standard Test Method for Determining Compressive Resistance of Shipping Containers, Components, and Unit Loads</em> — <a href="https://www.astm.org/" target="_blank" rel="noopener">astm.org</a></li>
  <li>ISO 12048 and ISO 2234, <em>Compression and Stacking Tests for Complete, Filled Transport Packages</em> — <a href="https://www.iso.org/" target="_blank" rel="noopener">iso.org</a></li>
  <li>ISTA 3E, <em>General Simulation Performance Test for Unitized Loads</em> — <a href="https://ista.org/" target="_blank" rel="noopener">ista.org</a></li>
  <li>TAPPI T811, <em>Edge Crush of Corrugated Fiberboard</em> — <a href="https://www.tappi.org/" target="_blank" rel="noopener">tappi.org</a></li>
  <li>GMA (Grocery Manufacturers Association) 48 x 40 in pallet dimensions, widely used as the North American pallet footprint for bulk bins.</li>
</ul>
<p style="font-size:13px;color:var(--muted)">Load-retention percentages are published industry
screening guidance, not Corruline test results. Capacity, board grade and compliance documents
are confirmed per order on a physical sample.</p>
"""

    faq_html = '<h2>FAQ</h2><div class="faq">%s</div>' % ''.join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + short_answer + origin + photo1 + cta1 + anatomy + diagram1 + photo2
            + materials + diagram2 + cta2 + load + new_vs_used + rfq + cta3 + sources + faq_html).replace("@@PREFIX@@", prefix)
