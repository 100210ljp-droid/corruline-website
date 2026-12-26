# -*- coding: utf-8 -*-
"""Content and HTML builder for 'Double Wall Corrugated Boxes: When Does the Upgrade Pay Off?'.

A B2B upgrade-decision guide written from a China corrugated factory perspective.
Planning numbers are industry starting ranges and clearly labelled assumptions;
final board grade, dimensions and test criteria are confirmed on a physical sample.
"""

FAQ = [
    ["What is a double wall corrugated box?",
     "A double wall corrugated box is made from five-layer board: three flat liner sheets with two fluted mediums bonded between them. The most common flute pairing is BC, where a thicker C flute provides cushioning and column height and a finer B flute adds puncture resistance and a smoother print face. EB is a shallower, more printable alternative; AC is thicker and used where extra cushioning dominates. Double wall board is typically about 0.25 in (6.4 mm) thick, roughly twice a single wall C-flute sheet."],
    ["When does upgrading from single wall to double wall actually pay off?",
     "The upgrade pays off when the bottom box in a stack carries more load than a single wall board can hold after safety factor, creep and humidity allowances; when contents are dense, sharp or point-loaded; when a carton spends weeks in storage or travels through ocean export handling; or when a damage claim, re-pack labour cost or product value exceeds the extra board cost. It does not pay off for a light parcel whose real problem is internal movement, poor corner sealing or an oversized box."],
    ["How much weight can a double wall corrugated box hold?",
     "There is no single number. Gross content weight depends on board grade, box perimeter, flute direction, dimensions, sealing and handling. Common double wall grades such as 44, 48, 51 and 61 ECT are often used as starting points for heavier freight, but a grade alone is not a safe load rating. Calculate the bottom-box stack load from your unit weight and stack height, estimate box compression with the McKee equation, apply a safety factor of 2.5-3 for road distribution or 3-4 for humid ocean storage, and verify on a packed sample with ASTM D642 and ISO 2234."],
    ["Is double wall always better than a stronger single wall board?",
     "No. A high-grade single wall C-flute carton can outperform a low-grade double wall carton in some stacking tasks at lower material cost and smaller cube. Conversely, double wall resists puncture, edge crush and rough multi-leg handling better because it has two independent flute layers and a centre liner. Compare specific ECT and caliper values against your actual load and route rather than deciding by wall count alone."],
    ["How much thicker is double wall, and does it change freight cost?",
     "BC double wall is typically around 0.25-0.28 in (6.4-7 mm) thick versus roughly 0.125-0.16 in (3-4 mm) for single wall B or C flute. Each wall adds roughly 3-4 mm to outside length and width for the same inside dimensions. That extra caliper and tare weight can change cartons per pallet layer and, for courier parcels, may move a shipment into a higher dimensional weight bracket. Recalculate the pallet pattern and chargeable weight before approving the upgrade."],
    ["What should I specify when requesting a double wall quote?",
     "Provide inside length x width x height, unit weight and units per carton, stack layers and storage duration, route and humidity exposure, target ECT or burst requirement, flute preference, print and handling marks, pallet footprint, and annual volume. State clearly that Corruline's MOQ is 5,000 units per design, and ask for a board alternative comparison plus a physical sample and compression test plan rather than a single price."],
]


def build_body(prefix, esc):
    e = esc
    slug = 'double-wall-corrugated-boxes-upgrade'
    cta_href = '%squote.html?source=%s' % (prefix, slug)

    def cta(text, heading='Specify the right board for your load'):
        return ('<div class="answer-box" style="margin:24px 0">'
                '<h3>%s</h3><p>Send your carton dimensions, filled weight, stack height and route. '
                'We will compare single wall and double wall options for a 5,000+ unit custom order '
                'and prepare a sample for compression verification.</p>'
                '<p><a class="btn btn-primary" href="%s">%s</a></p></div>' % (e(heading), cta_href, e(text)))

    def fig(img, alt, caption):
        return ('<figure style="margin:22px 0"><img src="%sassets/img/%s" alt="%s" '
                'loading="lazy" style="width:100%%;height:auto;border-radius:8px;border:1px solid var(--line)">'
                '<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">%s</figcaption></figure>'
                % (prefix, img, e(alt), e(caption)))

    lead = (
        "<p class=\"lead\">Double wall corrugated boxes cost more per carton and take more cube than single wall, "
        "yet for dense, stacked or export freight they are often the cheaper choice once crushed cartons, "
        "re-packing and damaged goods are counted. The upgrade pays off when the stack load, storage time, "
        "humidity or puncture risk exceeds what a specific single wall grade can carry — not simply because "
        "a product is 'heavy'. This guide gives the construction facts, a worked screening calculation, "
        "the hidden freight costs and a sample approval checklist for B2B orders from China.</p>"
    )

    short_answer = """
<div class="answer-box">
  <h2>Short answer: when the double wall upgrade pays off</h2>
  <p><strong>Upgrade to double wall corrugated boxes</strong> when a bottom-box stack load exceeds the
  allowable load of a specified single wall grade after a 2.5-4 safety factor, when contents are dense
  or sharp enough to puncture a 3-ply wall, when cartons sit stacked for weeks in humid storage, or when
  an ocean / multi-leg export route adds repeated handling. <strong>Stay on single wall</strong> when
  packed weight is moderate, stack height is low and the actual failure is internal movement, a weak tape
  seam or an oversized carton. Always confirm the choice on a physical packed sample with a compression
  test (ASTM D642 / ISO 12048) and a loaded stack test (ISO 2234) at your real duration and humidity.</p>
</div>
"""

    construction = """
<h2 id="construction">What actually changes in a double wall box</h2>
<p>"Double wall" describes board construction, not a load rating. A single wall sheet has two flat
linerboards with one fluted medium between them (3-ply). A double wall sheet adds a third liner and a
second fluted medium (5-ply). The centre liner separates the two flute layers so each arch structure
works independently under compression, while the added caliper improves stiffness and puncture
resistance.</p>
<p>Flute letters describe the height and count of the corrugated arches, not quality. For double wall
board, three combinations cover most industrial shipments:</p>
<div class="table-scroll"><table>
<thead><tr><th>Double wall flute</th><th>Approx. caliper</th><th>What it favours</th><th>Typical B2B use</th></tr></thead>
<tbody>
<tr><td><strong>BC</strong></td><td>0.25-0.28 in (6.4-7 mm)</td><td>Balanced stack strength, puncture resistance and cushioning; the default industrial pairing</td><td>Automotive parts, hardware, glass and liquids, export cartons, palletised freight</td></tr>
<tr><td><strong>EB</strong></td><td>0.18-0.20 in (4.5-5 mm)</td><td>Smoother print face and smaller outside cube with two-wall stiffness</td><td>Printed retail shipper cartons, premium kits, dense but compact goods</td></tr>
<tr><td><strong>AC</strong></td><td>0.28-0.31 in (7-8 mm)</td><td>More cushioning height from A flute; lower flat crush resistance than BC</td><td>Fragile, shock-sensitive goods with internal cushioning rather than sharp point loads</td></tr>
</tbody></table></div>
<p>ECT (Edge Crush Test, TAPPI T811) measures the edgewise compressive strength of the board in
lb/in (or kN/m). Common double wall ECT levels are 44, 48, 51 and 61 lb/in, roughly 7.7, 8.4, 8.9
and 10.7 kN/m. A higher ECT usually means a stronger board, but ECT is a <em>material</em> property;
the assembled carton's compression strength also depends on its perimeter, caliper, box style,
flute direction, sealing and moisture content. See our <a href="@@PREFIX@@resources/ect-rating-chart">ECT
rating chart</a> and <a href="@@PREFIX@@resources/types-of-flutes-in-corrugated-boxes">flute types guide</a>
for the underlying definitions.</p>
"""

    photo1 = fig('dwb-upgrade-single-vs-double-wall.webp',
                 'Single wall versus double wall corrugated boxes with visible five-layer BC flute edge',
                 'Illustrative product configuration: a single wall carton beside a thicker double wall carton with two flute layers and a centre liner.')

    cta1 = cta('Compare single wall and double wall options', 'Not sure whether your carton needs a second wall?')

    decision = """
<h2 id="decision">Four triggers that justify the upgrade</h2>
<p>Board upgrades solve compression and puncture problems. They do not fix a carton that is too large,
a product that slides, or a seam that splits on a corner drop. Use these four triggers to decide
whether the extra wall earns its cost.</p>
<h3>1. Bottom-box stack load after safety factor</h3>
<p>Calculate the load on the lowest carton as <strong>(stack layers - 1) x filled carton weight</strong>.
Then compare it with an estimated box compression strength (BCT) reduced by a safety factor. The
industry screening form of the McKee equation is:</p>
<div class="note"><p style="margin:0"><strong>BCT (lbf) ≈ 5.19 x ECT (lb/in) x √(Z x t)</strong><br>
where <em>Z</em> = 2 x (inside length + inside width) in inches, and <em>t</em> = board caliper in inches.
To convert lbf to kgf, multiply by 0.4536.</p></div>
<p><strong>Worked example (screening only, not a test result):</strong> a 16 x 12 x 10 in carton
weighing 18 kg (39.7 lb) filled, stacked 6 high on a pallet, road distribution with moderate humidity.
Bottom-box load ≈ 5 x 18 = 90 kg (198 lb). Perimeter Z = 2 x (16 + 12) = 56 in.
For single wall C flute 32 ECT at t ≈ 0.16 in: BCT ≈ 5.19 x 32 x √(56 x 0.16) ≈ 197 lbf (89 kgf).
With a 3x safety factor for sustained warehouse stacking, allowable load is only about 30 kg —
far below the 90 kg requirement. For BC double wall 48 ECT at t ≈ 0.25 in: BCT ≈ 5.19 x 48 x
√(56 x 0.25) ≈ 294 lbf (133 kgf), about 44 kg allowable at the same 3x factor. Even that needs a
taller stack check or a stronger grade, fewer layers, or a smaller carton footprint. This is why
companies often move to double wall <em>and</em> improve the pallet pattern together. Where carton
tiers need load spreading between layers, our
<a href="@@PREFIX@@resources/corrugated-pads-layer-pads">corrugated pads guide</a> covers layer
pad flute, caliper and ECT selection.</p>
<p class="disclaimer">Assumptions: uniformly distributed top load, column-aligned stacking, dry
conditioned board, and no forklift impact. McKee is a screening estimate. Corrugated board loses
compression strength under sustained load and high relative humidity — published industry guidance
suggests roughly 65% retention after 30 days and 55% after 90 days, with significantly greater loss
near 85% RH. Confirm the real specification on a packed sample.</p>

<h3>2. Dense, sharp or point-loaded contents</h3>
<p>A small carton of metal parts, tools, ceramic tiles or bottles concentrates weight on a small base
area and can push through a single flute wall during vibration or conveyor transfers. The second
flute layer and centre liner of BC double wall add puncture and edge-crush resistance. If the product
has sharp corners, also add die-cut corrugated pads or edge guards; a stronger outer wall alone will
not spread a concentrated point load.</p>

<h3>3. Long dwell time and humid storage</h3>
<p>Warehouse racking, unconditioned containers and coastal summer storage all apply constant vertical
force for days or weeks. Creep reduces board strength over time, and absorbed moisture softens the
kraft fibres. Double wall provides more structural reserve than a single wall sheet of the same
outside size, and a water-resistant liner or moisture-barrier coating can be discussed where
condensation is expected. Use a safety factor of 2.5-3 for road distribution and 3-4 for ocean or
humid storage, and store pallets off concrete floors.</p>

<h3>4. Export and multi-leg handling</h3>
<p>Export cartons may be handled by forklift, pallet jack, conveyor, LTL cross-dock and container
stacking before reaching the destination. Each transfer adds edge strikes and corner drops. A double
wall RSC or full-overlap carton (FEFCO 0201 / 0203 style) with H-taping and properly aligned pallet
columns tolerates that handling better than a light single wall carton. Our
<a href="@@PREFIX@@resources/source-from-china">sourcing corrugated boxes from China guide</a> covers export
packing, container humidity, palletisation and documentation.</p>
"""

    diagram1 = fig('dwb-upgrade-decision-flow.webp',
                   'Schematic decision flow for upgrading from single wall to double wall corrugated boxes',
                   'Original schematic, not to scale: screening logic for board selection. Final grade is confirmed on a physical sample.')

    comparison = """
<h2 id="comparison">Single wall vs double wall: specification comparison</h2>
<div class="table-scroll"><table>
<thead><tr><th>Attribute</th><th>Single wall (3-ply)</th><th>Double wall (5-ply, BC / EB)</th></tr></thead>
<tbody>
<tr><td>Layers</td><td>2 liners + 1 flute</td><td>3 liners + 2 flutes</td></tr>
<tr><td>Typical caliper</td><td>3-4 mm (0.125-0.16 in) for B / C flute</td><td>4.5-7 mm (0.18-0.28 in) for EB / BC</td></tr>
<tr><td>Common ECT range</td><td>26 / 32 / 40 / 44 lb/in</td><td>44 / 48 / 51 / 61 lb/in</td></tr>
<tr><td>Stack performance</td><td>Adequate for light-medium, short-duration stacks</td><td>Better column strength for tall or long-duration stacks</td></tr>
<tr><td>Puncture / edge crush</td><td>Good for general merchandise</td><td>Stronger against dense, sharp or shifting contents</td></tr>
<tr><td>Outside cube for same inside size</td><td>Lower</td><td>+3-4 mm per wall; recheck pallet pattern and courier cube</td></tr>
<tr><td>Print surface</td><td>B / C flute good for flexo; E flute best for graphics</td><td>EB gives the smoothest double wall face; BC suits bold flexo marks</td></tr>
<tr><td>Best starting use</td><td>Parcel fulfilment, light retail goods, master cartons with low stack</td><td>Heavy parts, glass, liquids, industrial export, long warehouse storage</td></tr>
</tbody></table></div>
<p>For direct certified gross weight and bottom-box capacity figures by board grade, see our
<a href="@@PREFIX@@resources/single-vs-double-wall-weight-capacity">single vs double wall weight capacity
guide</a> and <a href="@@PREFIX@@resources/how-much-weight-can-a-corrugated-box-hold">weight capacity
guide</a>. Those tables provide starting values; your own packed sample remains the control document.</p>
"""

    diagram2 = fig('dwb-upgrade-board-cross-section.webp',
                   'Three-ply single wall and five-ply double wall corrugated board cross-section schematic',
                   'Original schematic, not to scale: layer structure of single wall and BC double wall corrugated board.')

    photo2 = fig('dwb-upgrade-column-stack-pallet.webp',
                 'Column-stacked double wall corrugated cartons with hand holes on a wooden pallet',
                 'Illustrative pallet configuration: aligned column stacking with die-cut hand holes on a GMA pallet.')

    cta2 = cta('Request a board comparison and sample', 'Send your stack load and pallet pattern')

    when_not = """
<h2 id="when-not">When single wall is still the smarter buy</h2>
<p>Adding a second wall increases board material, tare weight and outside dimensions. On a parcel
lane, that can push a shipment across a dimensional weight threshold or a carrier size break, costing
more in freight than the damage it prevents. Before upgrading, check these four common non-board
failures:</p>
<ul>
  <li><strong>Internal movement.</strong> A jar, part or pouch that rattles inside an oversized carton
  fails from impact, not from low stack strength. Resize the carton and add a fitted insert or
  partition first.</li>
  <li><strong>Unsealed edge seams.</strong> A single centre strip of tape splits on edge drops. H-tape
  the centre seam and both edge seams top and bottom with 48 mm tape before paying for a heavier board.</li>
  <li><strong>Pallet overhang or misaligned columns.</strong> Vertical load travels through the four
  corners. A box that overhangs the pallet deck or a top carton that lands mid-panel loses column
  strength regardless of wall count.</li>
  <li><strong>Uncontrolled humidity.</strong> If cartons sit in rain or on wet floors, a moisture
  barrier, desiccant and store hygiene will do more than an extra flute layer.</li>
</ul>
<p>A practical approach for 5,000+ unit programmes is to request two board quotes on the same inside
dimensions — for example 32 ECT single wall C flute and 48 ECT BC double wall — then run a loaded
stack and drop comparison on physical samples before locking the specification.</p>

<h2 id="quoting">What changes a double wall quotation</h2>
<p>Bulk quotations from a China corrugated factory are built from measurable inputs, not from a wall
label. Include the following in your RFQ so offers can be compared on equal terms:</p>
<div class="table-scroll"><table>
<thead><tr><th>RFQ input</th><th>Why it moves the quote</th><th>Example of a clear statement</th></tr></thead>
<tbody>
<tr><td>Inside dimensions (L x W x H)</td><td>Drives sheet area, die size and pallet pattern</td><td>406 x 305 x 254 mm inside, ±3 mm tolerance</td></tr>
<tr><td>Filled weight and units per carton</td><td>Sets stack load and board grade screening</td><td>18 kg filled, 12 units per carton</td></tr>
<tr><td>Stack layers and dwell time</td><td>Determines creep and safety factor</td><td>6 high, 45 days in warehouse before dispatch</td></tr>
<tr><td>Route and climate</td><td>Influences grade, coating and moisture protection</td><td>Ocean to Los Angeles, unconditioned container</td></tr>
<tr><td>Flute pairing and target ECT</td><td>Sets liner and medium paper weights</td><td>BC double wall, target 48 ECT, kraft liners</td></tr>
<tr><td>Print and finishes</td><td>Plate, ink and liner choice (white top vs kraft)</td><td>2-colour flexo, handling icons on 2 sides</td></tr>
<tr><td>Internal fitments</td><td>Extra die-cutting and assembly</td><td>Corrugated divider, 3 x 4 cells, base pad</td></tr>
<tr><td>Quantity and delivery terms</td><td>Setup amortisation and export packing</td><td>20,000 units, FOB Shenzhen, MOQ 5,000 per design</td></tr>
</tbody></table></div>
<p>Corruline is a China-based manufacturer of custom corrugated packaging, founded in 2008, with a
minimum order quantity of <strong>5,000 units per design</strong>. We quote board grade, flute,
dimensions, print, fitments and export packing as separate lines so you can see the cost of each
upgrade. Ask for volume tiers at 5,000, 20,000 and 50,000 units and confirm who owns tooling and
printing plates before signing off.</p>

<h2 id="validation">Sample approval and acceptance checklist</h2>
<ol>
  <li><strong>Agree the test basis in writing.</strong> Specify ECT (TAPPI T811) or burst, target
  value, board caliper tolerance and the assembled carton compression test method (ASTM D642 or
  ISO 12048).</li>
  <li><strong>Test a packed sample, not an empty box.</strong> Load it with the real product and
  internal fitments, seal with the intended tape, and condition it at the expected temperature and
  humidity.</li>
  <li><strong>Run a loaded stack test.</strong> Verify with ISO 2234 at your real stack height and
  duration; record wall bulge, flap separation and permanent deflection.</li>
  <li><strong>Run distribution handling checks.</strong> Use ISTA 3A for parcel or ISTA 3E for
  unitised loads where transit simulation is required, and check corner drops and seam integrity.</li>
  <li><strong>Verify pallet and container fit.</strong> Confirm cartons per layer, column alignment,
  overhang and total loaded height before the first production run.</li>
  <li><strong>Freeze the golden sample.</strong> Retain one signed sample with the board specification
  as the reference for incoming inspection and repeat orders.</li>
</ol>
<p>Related technical reading: <a href="@@PREFIX@@resources/measure-corrugated-box">internal vs external box
measurement</a>, <a href="@@PREFIX@@resources/cost-factors">custom box cost factors</a>, and our
<a href="@@PREFIX@@products/heavy-duty-corrugated-boxes">heavy-duty corrugated boxes</a> and
<a href="@@PREFIX@@products/corrugated-shipping-boxes">corrugated shipping boxes</a> product ranges. For
a broader overview of board construction, start at the <a href="@@PREFIX@@resources">Resources hub</a>.</p>
"""

    cta3 = cta('Send your double wall specification', 'Ready to quote a 5,000+ unit custom order?')

    sources = """
<h2 id="sources">Standards and references</h2>
<ul style="font-size:13px;color:var(--muted)">
  <li>TAPPI T811, <em>Edge Crush of Corrugated Fiberboard</em> — <a href="https://www.tappi.org/" target="_blank" rel="noopener">tappi.org</a></li>
  <li>ASTM D642, <em>Standard Test Method for Determining Compressive Resistance of Shipping Containers, Components, and Unit Loads</em> — <a href="https://www.astm.org/" target="_blank" rel="noopener">astm.org</a></li>
  <li>ISO 12048, <em>Packaging — Complete, filled transport packages — Compression and stacking tests using a compression tester</em>; ISO 2234, <em>Stacking tests</em> — <a href="https://www.iso.org/" target="_blank" rel="noopener">iso.org</a></li>
  <li>ISTA 3A / 3E, <em>General Simulation Performance Tests for Parcel and Unitized Loads</em> — <a href="https://ista.org/" target="_blank" rel="noopener">ista.org</a></li>
  <li>FEFCO Code 0201 (Regular Slotted Container) and 0203 (Full Overlap) — <a href="https://www.fefco.org/" target="_blank" rel="noopener">fefco.org</a></li>
  <li>McKee et al., <em>Compression Strength of Corrugated Fiberboard</em>, 1963 — the industry screening equation used above.</li>
</ul>
<p style="font-size:13px;color:var(--muted)">All calculations in this guide are illustrative screening
examples with stated assumptions. Corruline does not publish unverified capacity, price or test
claims; product specifications and test values are confirmed per order.</p>
"""

    faq_html = '<h2>FAQ</h2><div class="faq">%s</div>' % ''.join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + short_answer + construction + photo1 + cta1 + decision + diagram1
            + comparison + diagram2 + photo2 + cta2 + when_not + cta3 + sources + faq_html).replace("@@PREFIX@@", prefix)
