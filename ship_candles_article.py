# -*- coding: utf-8 -*-
"""Content and HTML builder for 'How to Ship Candles: Test a Case Pack for Glass Jars'.

B2B case-pack engineering guide for candle brands, importers and fulfilment teams.
All dimensions and thermal figures are clearly marked as starting points to be
confirmed on the buyer's own jar and wax formulation.
"""

FAQ = [
    ["Can you ship candles through USPS, UPS and FedEx?",
     "Yes. A finished candle made of solid wax is normally shipped as an ordinary parcel; the glass vessel, not the wax, is the main packaging risk. Rules change when a box also contains fragrance oils, reed diffuser liquid, room sprays or lighters. Those items can be regulated as flammable or combustible liquids depending on flashpoint. Check the current carrier rules — for USPS, Publication 52 — and the product safety data sheet (SDS) before mixing them into a candle shipment."],
    ["What is the best box for shipping glass jar candles?",
     "For one or two jars, a snug corrugated mailer with a die-cut insert is efficient and presents well. For three or more jars, or wholesale case packs, use a B or C flute shipping carton with full-height dividers or a multi-cell die-cut insert, plus a corrugated base pad and head pad. Size the outer box from the insert and the jar measured with its lid on, not from the bare glass. Confirm the exact internal size and board grade with a packed sample."],
    ["How much cushioning does a candle jar need?",
     "A common starting point for retail parcel packs is 1-2 in (2.5-5 cm) of cushioning between the jar and the outer carton wall, with extra protection at the base and rim, where glass jars usually fail. For multi-jar wholesale cases, the insert or divider cell should hold each jar upright with roughly 0.2-0.3 in (5-8 mm) clearance so it drops in without force, and the case should show zero movement in a three-axis shake test. Verify against your own drop test rather than relying on thickness alone."],
    ["How do I stop candle jars from hitting each other?",
     "Never pack glass against glass or glass against a bare corrugated wall. Give every jar its own cell using a die-cut corrugated insert or full-height cross-divider that rises above the jar shoulder, then add a top and bottom pad so the cells cannot shift vertically. In a retail box, put each jar in its own folding carton before placing it in the master case. The shake test is the pass/fail check: if anything rattles, the pack is not ready."],
    ["How do I keep candles from melting or sweating in summer?",
     "Wax type, blend and fragrance load determine heat tolerance, so ask your wax supplier for the melt range and test your own product. Many soy and coconut blends soften around 120-130°F (49-54°C), and paraffin generally a little higher. Pack only fully cured candles, ship early in the week to avoid weekend dwell in hot depots, use a faster service on hot lanes, and add an insulated liner for soft wax or wax melts. Do not put a leaking cold pack in direct contact with wax or labels."],
    ["What should I test before ordering 5,000 custom candle cartons?",
     "Freeze the jar and wax specification, build three physical samples, run a three-axis shake test and progressive drops on base, rim and corner, check a loaded stack for wall bulge, run a seasonal heat-lane trial and ship tracked samples on the real carrier service. Where formal validation is required, use ASTM D1596 for cushioning, ISTA 3A for parcel or ISTA 3E for unitised loads, ASTM D642 / ISO 12048 for carton compression and ISO 2234 for stacking. Fix dimensions, ECT, insert, tape and labelling only after the samples pass."],
]


def build_body(prefix, esc):
    e = esc
    slug = 'how-to-ship-candles-case-pack'
    cta_href = '%squote.html?source=%s' % (prefix, slug)

    def cta(text, heading='Build a tested candle case pack'):
        return ('<div class="answer-box" style="margin:24px 0">'
                '<h3>%s</h3><p>Send your jar dimensions with the lid on, filled weight, units per case '
                'and shipping lane. Corruline manufactures custom corrugated mailers, master cases and '
                'die-cut inserts in China with an MOQ of 5,000 units per design.</p>'
                '<p><a class="btn btn-primary" href="%s">%s</a></p></div>' % (e(heading), cta_href, e(text)))

    def fig(img, alt, caption):
        return ('<figure style="margin:22px 0"><img src="%sassets/img/%s" alt="%s" '
                'loading="lazy" style="width:100%%;height:auto;border-radius:8px;border:1px solid var(--line)">'
                '<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">%s</figcaption></figure>'
                % (prefix, img, e(alt), e(caption)))

    lead = (
        "<p class=\"lead\">Glass jar candles fail in transit for predictable reasons: jars slide, "
        "glass strikes glass, the base or rim takes a corner drop, or warm wax softens during a long "
        "hot lane. A dependable candle shipment is not built by adding more bubble wrap — it is a "
        "repeatable case pack with a fitted cell for every jar, a base and head pad, the right outer "
        "board grade, and a sample test on the real carrier lane. This guide gives the packaging "
        "architecture, starting dimensions and a validation workflow for B2B candle programmes.</p>"
    )

    short_answer = """
<div class="answer-box">
  <h2>Short answer: how to ship candles without broken jars</h2>
  <ol>
    <li><strong>Cap and seal every candle.</strong> Ship with the lid on (or a dust cover), tape or
    shrink-band loose lids, and pack only fully cured candles.</li>
    <li><strong>Give each jar its own cell.</strong> Use a die-cut corrugated insert or full-height
    partition so glass never touches glass; allow about 0.2-0.3 in (5-8 mm) clearance per cell.</li>
    <li><strong>Build a snug outer carton.</strong> Start with 1-2 in (2.5-5 cm) cushioning around
    retail parcels, a corrugated base pad and head pad, and H-tape all seams with 48 mm tape.</li>
    <li><strong>Test a physical sample.</strong> Shake in three axes until silent, drop on base, rim
    and corner, check a loaded stack and run a tracked live parcel on your actual lane.</li>
    <li><strong>Plan for heat and rules.</strong> Finished solid wax candles ship as ordinary parcels;
    check the SDS and carrier rules for fragrance oils, diffusers and sprays, and shorten transit
    time or insulate soft wax in summer.</li>
  </ol>
</div>
"""

    failure = """
<h2 id="failure">What actually breaks a candle in transit</h2>
<p>A filled 8 oz glass jar weighs close to a pound before its retail carton, and most of that mass
sits low. When a parcel drops, the jar's weight drives its base or rim into whatever is underneath.
Four failure modes account for most claims:</p>
<div class="table-scroll"><table>
<thead><tr><th>Failure mode</th><th>What happens</th><th>Design response</th></tr></thead>
<tbody>
<tr><td><strong>Glass on glass</strong></td><td>Jars in a multi-pack knock together during sortation; one crack becomes a chain reaction</td><td>Die-cut cells or full-height dividers; every jar separated, never bare glass against glass</td></tr>
<tr><td><strong>Base and rim impact</strong></td><td>A jar drops onto its bottom edge or threaded rim, where glass is thinnest</td><td>Corrugated base pad under each cell, head pad above the lid, and wrap or sleeve around the vessel</td></tr>
<tr><td><strong>Internal movement</strong></td><td>A jar slides even half an inch before hitting the carton wall, concentrating force on a small area</td><td>Size the carton from the insert; fill all six sides; zero movement on a three-axis shake test</td></tr>
<tr><td><strong>Stack compression and crush</strong></td><td>An oversized, thin carton collapses in a truck or warehouse stack and loads the jar from above</td><td>Match board grade to stack height and duration; align pallet columns; keep cartons square</td></tr>
<tr><td><strong>Heat and wax softening</strong></td><td>Wax softens, the top sinks, the wick leans or fragrance sweats onto the label</td><td>Cure fully, seal the lid, reduce summer transit time, and use insulation for low-melt blends</td></tr>
</tbody></table></div>
<p>Design the pack so the outer carton carries stack load and the insert or cushion absorbs impact.
Air pillows and loose fill occupy space but do not carry vertical load; on hot lanes, inflatable
fill can also lose firmness, so paper, honeycomb kraft or corrugated structures are more reliable
for anything structural.</p>
"""

    photo1 = fig('ship-candles-jar-case-pack.webp',
                 'Kraft corrugated mailer with die-cut two-cell insert holding glass jar candles',
                 'Illustrative case pack: two glass jar candles held in a die-cut corrugated insert with honeycomb kraft surround.')

    cta1 = cta('Request a candle insert and case quote', 'Shipping candle jars in volume?')

    architecture = """
<h2 id="architecture">Choose the pack architecture by order type</h2>
<p>Most candle brands use two layers: a retail box that presents the jar, and an outer corrugated
carton that survives the carrier network. The right combination depends on order quantity and
channel.</p>
<div class="table-scroll"><table>
<thead><tr><th>Shipping scenario</th><th>Recommended structure</th><th>Starting board / insert</th><th>Key control point</th></tr></thead>
<tbody>
<tr><td>Single 8-10 oz jar, direct-to-consumer</td><td>Snug E-flute mailer with one-hole die-cut insert</td><td>E flute mailer; corrugated insert, base and head pad</td><td>Zero rattle; base and rim protected</td></tr>
<tr><td>Two jars in a gift set</td><td>E or B flute mailer with two-cell insert</td><td>Die-cut insert with at least 0.5 in (12 mm) between jars</td><td>Jars never touch; lid cannot spin off</td></tr>
<tr><td>3-6 jars, wholesale or subscription</td><td>B or C flute shipping carton with cross-divider</td><td>Full-height divider rising above jar shoulder, plus base pad</td><td>Divider cannot shift sideways in transit</td></tr>
<tr><td>12-24 jars, master case for distribution</td><td>Regular slotted case, palletised</td><td>B or C flute; double wall BC if stacked high or exported</td><td>Carton ECT, pallet column and humidity</td></tr>
<tr><td>Premium or oversized vessel</td><td>Box-in-box: inner fitted carton inside outer shipper</td><td>~2-3 in (5-7.5 cm) cushion around inner box</td><td>Check dimensional weight before approving</td></tr>
<tr><td>Tins, pillars, wax melts</td><td>Close-fitting mailer or case with separator</td><td>Less glass protection needed; secure lids and scuff barrier</td><td>Dents, popped lids and heat softening</td></tr>
</tbody></table></div>
<p class="disclaimer">Starting structures only. Measure the actual jar with its lid on, then build
and test a physical sample before freezing an artwork dieline or ordering tooling.</p>
"""

    photo2 = fig('ship-candles-divider-cells.webp',
                 'Overhead view of corrugated cross-divider cells separating glass candle jars',
                 'Illustrative wholesale case: full-height corrugated partitions give every jar its own cell above the shoulder.')

    diagram1 = fig('ship-candles-case-pack-diagram.webp',
                   'Cross-section schematic of a glass jar candle case pack with dividers and pads',
                   'Original schematic, not to scale: six-sided cushion, divider cells, base and head pads, and H-tape.')

    sizing = """
<h2 id="sizing">Starting dimensions, board and clearance</h2>
<p>Size the box from the insert, not from the bare jar. Measure diameter and height with the lid
fitted, add the insert wall thickness and cushion, then state the result as <strong>inside
dimensions</strong> on the quotation. Outside dimensions grow by roughly 3-4 mm per wall for B or C
flute and 6-7 mm for BC double wall — enough to change a pallet pattern or courier cube charge.</p>
<div class="table-scroll"><table>
<thead><tr><th>Example load</th><th>Indicative inside box size</th><th>Starting board</th><th>Insert / divider</th></tr></thead>
<tbody>
<tr><td>1 jar, 8-10 oz straight tumbler</td><td>approx. 6 x 6 x 5 in (152 x 152 x 127 mm)</td><td>E flute mailer</td><td>One-hole die-cut insert with base and head pad</td></tr>
<tr><td>2 jars, 8-10 oz</td><td>approx. 9 x 6 x 5 in (229 x 152 x 127 mm)</td><td>E flute mailer</td><td>Two-hole insert, jars separated by at least 0.5 in</td></tr>
<tr><td>1 jar, 14-16 oz</td><td>approx. 7 x 7 x 6 in (178 x 178 x 152 mm)</td><td>E or B flute mailer</td><td>Thicker insert, reinforced base pad</td></tr>
<tr><td>4-6 jars, wholesale</td><td>approx. 12 x 9 x 6 in (305 x 229 x 152 mm)</td><td>B flute shipping carton</td><td>3 x 2 cell divider, full height above shoulder</td></tr>
<tr><td>12-24 jars, export master case</td><td>built to pallet pattern</td><td>C flute or BC double wall</td><td>Divided tray or layer pads; verify stack load</td></tr>
</tbody></table></div>
<p>These are planning starting points for straight-sided tumblers, not a stock list. For jar
clearance in a die-cut cell, a common starting tolerance is about 0.2-0.3 in (5-8 mm) wider than
the jar diameter so it drops in without force but cannot travel far enough to strike the wall. For
cushioned retail parcels, keep roughly 1-2 in (2.5-5 cm) of resilient cushion between the wrapped
jar and the outer wall, with the thickest protection under the base and at the rim.</p>
<p>Seal every seam with at least 48 mm tape: centre seam plus both edge seams top and bottom
(H-taping). Water-activated kraft tape adds a stiffer, tamper-evident seam for export cases. Place
the carrier barcode flat on the top face, clear of seams and tape, and put handling marks on the
top and two sides. For more on board structure, see our
<a href="@@PREFIX@@resources/how-to-choose-the-right-flute">flute selection guide</a> and
<a href="@@PREFIX@@resources/measure-corrugated-box">internal vs external measurement guide</a>.</p>
"""

    cta2 = cta('Send your jar dimensions for a sample', 'Need a fitted insert and master case?')

    heat = """
<h2 id="heat">Heat, wax and carrier rules</h2>
<h3>Heat is a route problem as much as a packaging problem</h3>
<p>Wax softens well below the temperature inside a parked delivery truck on a summer afternoon.
Many soy and coconut blends soften somewhere around 120-130°F (49-54°C), and paraffin generally
higher, but the exact value depends on the formulation and fragrance load. Ask your wax supplier
for the melt range and test your finished candle in its own box. Practical controls:</p>
<ul>
  <li>Pack only candles that have fully cured at room temperature; soft wax inside shifts and can
  pull away from the jar.</li>
  <li>Ship Monday to Wednesday so parcels do not sit in a depot over a hot weekend.</li>
  <li>Use a faster service on long summer lanes to cut hours in transit.</li>
  <li>Add an insulated liner or thermal wrap only for soft wax, wax melts and hot lanes; hard
  container candles in a snug fitted box usually need less. For how the outer carton and liner
  system are specified as a complete assembly, see our
  <a href="@@PREFIX@@resources/insulated-shipping-boxes-spec">insulated shipping boxes guide</a>.</li>
  <li>Do not place a leaking gel pack directly against wax or a printed label; if cold packs are
  used, they must be sealed and isolated from the product.</li>
</ul>
<h3>Know what is regulated and what is not</h3>
<p>A finished solid wax candle is normally treated as ordinary merchandise by USPS, UPS and FedEx
and does not carry a hazardous-materials marking. The adjacent products in a candle line often do:
fragrance oils, reed diffuser liquid, room sprays and lighters can fall under flammable or
combustible liquid rules depending on flashpoint. For USPS, the controlling reference is
<em>Publication 52, Hazardous, Restricted, and Perishable Mail</em>; always check the current
edition and the carrier's own rules for your destination country. Keep the supplier's safety data
sheet (SDS) on file and ship restricted liquids separately unless you have confirmed the exact
packaging and marking requirements.</p>
<p>For the candle label itself, the US industry reference is <strong>ASTM F2058</strong>, the
standard specification for candle fire safety labelling, summarised by the National Candle
Association. Production labelling requirements vary by market; confirm local rules for the UK,
Canada, Australia and the EU separately.</p>
"""

    diagram2 = fig('ship-candles-validation-workflow.webp',
                   'Seven-step validation workflow for candle case packs before bulk production',
                   'Original schematic, not to scale: physical sample validation sequence for a 5,000+ unit custom case pack.')

    validation = """
<h2 id="validation">Test a case pack before ordering 5,000 cartons</h2>
<p>A drawing cannot prove a candle pack will survive sortation. Run this sequence on three physical
samples built with the final jar, insert, board and tape:</p>
<ol>
  <li><strong>Freeze the SKU envelope.</strong> Record jar diameter and height with lid on, filled
  weight, wax melt range, retail carton size and SDS status.</li>
  <li><strong>Three-axis shake test.</strong> Seal the packed case and shake firmly along each axis.
  Any rattle or jar rotation means add cushion or tighten the cell.</li>
  <li><strong>Progressive drop test.</strong> Drop on the base, rim, corner and largest side from
  heights matched to your parcel or case weight. Inspect glass, lids, dividers, pads and tape seams.</li>
  <li><strong>Loaded stack and humidity check.</strong> Stack filled cases at your real warehouse
  height and duration; record wall bulge, flap separation and permanent deflection. Corrugated board
  loses compression strength under sustained load and high humidity.</li>
  <li><strong>Seasonal heat-lane trial.</strong> Hold a packed sample in a warm vehicle or chamber
  representative of your summer lane, then inspect the wax top, wick and label.</li>
  <li><strong>Live carrier trial.</strong> Ship tracked samples through the actual carrier and route,
  including a hot-weather cycle where relevant, and inspect on arrival.</li>
  <li><strong>Sign off the specification.</strong> Fix inside dimensions, flute and ECT, insert
  dieline, base and head pad, tape pattern and marking layout as the golden sample for production.</li>
</ol>
<p>Where formal lab validation is required, reference <strong>ASTM D1596</strong> for cushion
cushioning curves, <strong>ISTA 3A</strong> for parcel shipments or <strong>ISTA 3E</strong> for
unitised loads, <strong>ASTM D642 / ISO 12048</strong> for empty or packed carton compression, and
<strong>ISO 2234</strong> for loaded stacking. Pass criteria — no contact damage, no internal shift,
intact dividers and intact seals — are agreed before testing begins. See our
<a href="@@PREFIX@@resources/how-to-pack-fragile-items-in-corrugated-boxes">fragile items packing guide</a>
for the wider cushioning methodology.</p>
"""

    quote = """
<h2 id="quote">What drives a bulk candle carton quotation</h2>
<p>Unit cost is built from board area, flute and liner grade, die-cut tooling, print, assembly of
inserts or dividers, and export packing. These are the inputs that change the quote most:</p>
<div class="table-scroll"><table>
<thead><tr><th>Variable</th><th>Why it matters</th><th>What to send us</th></tr></thead>
<tbody>
<tr><td>Jar envelope and count per case</td><td>Sets carton size, cells and dimensional weight</td><td>Lid-on dimensions, weight, units per pack and per case</td></tr>
<tr><td>Insert type</td><td>Die-cut tooling, folding labour and material differ</td><td>Single-hole insert, multi-cell insert, or full-height cross-divider</td></tr>
<tr><td>Outer board grade</td><td>Parcel cases and stacked pallet cases need different ECT</td><td>Stack layers, storage days, sea or road route</td></tr>
<tr><td>Print and finish</td><td>Plates, ink coverage and white-top liner cost</td><td>1-2 colour flexo, handling icons, barcode panel</td></tr>
<tr><td>Assembly and kitting</td><td>Pre-glued inserts or pre-assembled trays add labour</td><td>Whether inserts ship flat or assembled</td></tr>
<tr><td>Order volume and Incoterms</td><td>Setup amortisation and export freight per unit</td><td>Annual volume, delivery port, MOQ 5,000 per design</td></tr>
</tbody></table></div>
<p>Corruline was founded in 2008 and manufactures custom corrugated packaging in China with a
minimum order quantity of <strong>5,000 units per design</strong>. We quote the mailer or master
carton, die-cut insert and divider as separate lines so you can compare a fully paper-based
case pack against a wrap-and-void-fill alternative on equal terms. Related products:
<a href="@@PREFIX@@products/corrugated-inserts-partitions">corrugated inserts &amp; partitions</a>,
<a href="@@PREFIX@@products/corrugated-mailer-boxes">corrugated mailer boxes</a> and
<a href="@@PREFIX@@products/honeycomb-protective-packaging">honeycomb protective packaging</a>.</p>
<p>For more guidance, see our <a href="@@PREFIX@@resources/corrugated-box-size-chart">size chart</a>,
<a href="@@PREFIX@@resources/cost-factors">cost factors guide</a>, and the
<a href="@@PREFIX@@resources">Resources hub</a> or <a href="@@PREFIX@@solutions.html">solutions overview</a>.</p>
"""

    cta3 = cta('Start a candle case-pack quote', 'Ready to test a 5,000+ unit custom run?')

    sources = """
<h2 id="sources">Standards and references</h2>
<ul style="font-size:13px;color:var(--muted)">
  <li>USPS Publication 52, <em>Hazardous, Restricted, and Perishable Mail</em> — <a href="https://pe.usps.com/" target="_blank" rel="noopener">pe.usps.com</a> (check the current edition and carrier rules)</li>
  <li>ASTM F2058, <em>Standard Specification for Candle Fire Safety Labeling</em> — <a href="https://www.astm.org/" target="_blank" rel="noopener">astm.org</a>; National Candle Association — <a href="https://nationalcandle.org/" target="_blank" rel="noopener">nationalcandle.org</a></li>
  <li>ASTM D1596, <em>Standard Test Method for Shock Absorbing Characteristics of Packaging Materials</em>; ASTM D642, <em>Compressive Resistance of Shipping Containers</em> — <a href="https://www.astm.org/" target="_blank" rel="noopener">astm.org</a></li>
  <li>ISTA 3A / 3E, <em>General Simulation Performance Tests for Parcel and Unitized Loads</em> — <a href="https://ista.org/" target="_blank" rel="noopener">ista.org</a></li>
  <li>ISO 12048 (compression) and ISO 2234 (stacking) — <a href="https://www.iso.org/" target="_blank" rel="noopener">iso.org</a></li>
</ul>
<p style="font-size:13px;color:var(--muted)">All dimensions, clearances and melt-range figures are
planning starting points, not certified values. Corruline does not publish unverified test results,
prices or compliance claims; final pack design and acceptance criteria are confirmed per order.</p>
"""

    faq_html = '<h2>FAQ</h2><div class="faq">%s</div>' % ''.join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + short_answer + failure + photo1 + cta1 + architecture + photo2 + diagram1
            + sizing + cta2 + heat + diagram2 + validation + quote + cta3 + sources + faq_html).replace("@@PREFIX@@", prefix)
