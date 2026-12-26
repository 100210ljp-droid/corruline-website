# -*- coding: utf-8 -*-
"""Content and HTML builder for 'How to Ship a Snowboard: Adjustable Cartons for Multiple Sizes'.

B2B pack-out and carton-specification guide for snowboard brands, shops,
resellers and fulfilment teams. All dimensions are planning starting points.
"""

FAQ = [
    ["What size box do I need to ship a snowboard?",
     "Use a rigid corrugated carton sized from the longest board you ship plus tip and tail cushioning. A common planning allowance is 50-100 mm (2-4 in) of total extra internal length for end blocks, and roughly 25-50 mm (1-2 in) of width beyond the board waist plus edge guards. Round up to the carrier's billing increment and check the carrier's maximum length and length-plus-girth rules before buying labels."],
    ["Should I remove snowboard bindings before shipping?",
     "For new or resold boards, removing bindings is usually safer: metal hardware creates pressure points that can dent the topsheet or punch through a thin carton, and the bindings can be bagged with their hardware in a separate inner carton. If bindings stay mounted, fold and secure the brakes, pad each high point, and block the board so metal never bears directly on the carton wall."],
    ["Can I ship a snowboard in a soft board bag?",
     "A padded bag protects against scuffs but has no rigid structure; on its own it can snag on conveyor equipment and may trigger carrier packaging surcharges. For parcel shipping, use a corrugated box — either a board-only carton or a padded bag inside a fitted corrugated outer carton for high-value setups."],
    ["How do I stop a snowboard's steel edges from cutting through cardboard?",
     "Cover both full-length metal edges with folded kraft cardboard edge strips, foam tubing, or a corrugated sleeve before wrapping. Add tip and tail blocks so the board cannot slide, and choose double-wall board for long cartons that flex when carried by one end. Tape the long seam along the carton's full length."],
    ["How can one carton size fit several snowboard lengths?",
     "Two approaches work in production: a pre-scored multi-depth long carton with two or three length positions, or a two-piece telescoping sleeve with a sliding inner body plus matching end caps. Both reduce carton SKUs, but make sure the unused score line or overlap does not create a weak panel, and always check dimensional weight when shipping a shorter board in a longer box."],
    ["What should I test before ordering 5,000 custom snowboard cartons?",
     "Freeze the board length range and binding configuration, build three physical samples at the shortest and longest settings, run a three-axis shake test (no end-to-end movement), progressive drops on ends and long edges, a loaded stack check, and a tracked carrier trial on the real lane. For formal validation use ASTM D642 / ISO 12048 for compression, ISO 2234 for stacking and ISTA 3A or 3E for parcel or unitised simulation."],
]


def build_body(prefix, esc):
    e = esc
    slug = 'how-to-ship-a-snowboard-adjustable-carton'
    cta_href = '%squote.html?source=%s' % (prefix, slug)

    def cta(text, heading='Build a snowboard carton programme'):
        return ('<div class="answer-box" style="margin:24px 0">'
                '<h3>%s</h3><p>Send your board length range, waist width, binding configuration, '
                'units per shipment and destination countries. Corruline manufactures custom '
                'long-length corrugated cartons, die-cut end caps and inserts in China with an '
                'MOQ of 5,000 units per design.</p>'
                '<p><a class="btn btn-primary" href="%s">%s</a></p></div>' % (e(heading), cta_href, e(text)))

    def fig(img, alt, caption):
        return ('<figure style="margin:22px 0"><img src="%sassets/img/%s" alt="%s" '
                'loading="lazy" style="width:100%%;height:auto;border-radius:8px;border:1px solid var(--line)">'
                '<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">%s</figcaption></figure>'
                % (prefix, img, e(alt), e(caption)))

    lead = (
        "<p class=\"lead\">Snowboards fail in parcel transit for three predictable reasons: the "
        "board slides end to end and smashes the tip or tail, the steel edges cut through thin "
        "cardboard, and a long, light carton flexes or attracts oversize fees. For brands, shops "
        "and fulfilment teams shipping more than a few units a month, the answer is a repeatable "
        "pack-out inside an adjustable-length corrugated carton — not a fresh box per board size. "
        "This guide covers carton geometry, protection layers and sample validation.</p>"
    )

    short_answer = """
<div class="answer-box">
  <h2>Short answer: how to ship a snowboard</h2>
  <ol>
    <li><strong>Clean and dry the board</strong> and photograph condition before packing; remove snow, soil and moisture from edges and bindings.</li>
    <li><strong>Decide on bindings.</strong> Remove them when possible and bag hardware in a separate inner carton; otherwise fold and pad the brakes.</li>
    <li><strong>Shield the edges and ends.</strong> Run folded kraft edge strips along both steel edges; add tip and tail blocks so the board cannot slide.</li>
    <li><strong>Use a rigid long carton.</strong> Double-wall corrugated is a common starting point for long boards; allow roughly 50-100 mm (2-4 in) total extra internal length for end cushioning and keep extra width minimal.</li>
    <li><strong>Seal and rate correctly.</strong> H-tape every seam along the long axis, measure the packed carton, round up, and check the carrier's current length, girth and dimensional-weight rules.</li>
  </ol>
</div>
"""

    problem = """
<h2 id="problem">Why long cartons need their own specification</h2>
<p>A snowboard carton is not a scaled-up shipping box. Its length-to-width ratio makes it behave
differently on a packing line and in a carrier network:</p>
<div class="table-scroll"><table>
<thead><tr><th>Risk</th><th>What happens in transit</th><th>Design response</th></tr></thead>
<tbody>
<tr><td><strong>Tip and tail impact</strong></td><td>Longitudinal acceleration drives the board into the carton end; noses and tails crack or delaminate</td><td>Die-cut end caps or folded corrugated blocks at both ends; zero movement on shake test</td></tr>
<tr><td><strong>Edge cut-through</strong></td><td>Steel edges act like blades against a single-wall wall or wrap layer</td><td>Full-length kraft edge strips or foam tubing, plus double-wall board</td></tr>
<tr><td><strong>Carton flex</strong></td><td>A long, thin carton bows when lifted at one end or supported only at the middle</td><td>Double-wall flute, correct flute orientation, reinforced long seams and end caps</td></tr>
<tr><td><strong>Binding pressure points</strong></td><td>Metal high points dent the topsheet or puncture the carton side</td><td>Remove bindings or pad each high point and block against side movement</td></tr>
<tr><td><strong>Dimensional weight and surcharges</strong></td><td>A long box with extra unused width or length bills on cube and can cross carrier size thresholds</td><td>Right-size the carton, use adjustable scores, check current carrier tariff before labelling</td></tr>
</tbody></table></div>
<p>Carrier size and surcharge thresholds change by service and region. Do not rely on a number
copied from an old packing guide: measure the finished carton, round each side up to the carrier's
 billing unit, and confirm the current UPS, FedEx, USPS, DHL or regional carrier tariff for your
origin and destination.</p>
"""

    photo1 = fig('snowboard-adjustable-long-carton.webp',
                 'Long double-wall kraft corrugated snowboard carton with die-cut end cap and pre-scored length lines',
                 'Illustrative long carton: die-cut end cap, reinforced long seams and pre-scored length adjustment lines.')

    cta1 = cta('Request a snowboard carton quote', 'Shipping boards in volume?')

    sizes = """
<h2 id="sizes">Adjustable carton designs that cover multiple board lengths</h2>
<p>A snowboard line commonly spans junior boards through 160 cm+ models. Holding a separate
dieline for every length multiplies carton SKUs, storage space and minimum orders. Three
structures are used in production:</p>
<div class="table-scroll"><table>
<thead><tr><th>Structure</th><th>How it adjusts</th><th>Best for</th><th>Watch-out</th></tr></thead>
<tbody>
<tr><td><strong>Pre-scored multi-depth long carton</strong></td><td>Two or three transverse score sets let operators fold the carton to a shorter internal length and close with end caps</td><td>Brands with 2-3 distinct length bands and a single packing station</td><td>Check end-cap retention at the shortest setting; unused creases reduce wall stiffness</td></tr>
<tr><td><strong>Telescoping two-piece sleeve</strong></td><td>An inner body slides inside an outer sleeve to match the board length, with separate fitted end caps</td><td>Wide length range, mixed SKUs, repeat packing in a warehouse</td><td>Two components per shipment; more tare and assembly time</td></tr>
<tr><td><strong>Single-length dedicated carton</strong></td><td>One fixed inside length per board family</td><td>High-volume flagship SKUs where cube optimisation matters most</td><td>More carton SKUs and separate tooling per length</td></tr>
</tbody></table></div>
<h3>Planning geometry, not fixed dimensions</h3>
<p>Measure the longest and widest boards in the range with bindings fitted (or removed, if that
is your standard process). A practical <strong>planning starting point</strong> is 50-100 mm
(2-4 in) of total extra internal length for tip and tail blocks, and 25-50 mm (1-2 in) extra
width beyond the board waist after edge guards. Keep height close to board thickness plus
blocking so you do not pay for empty air.</p>
<div class="table-scroll"><table>
<thead><tr><th>Example board band</th><th>Adjustment approach</th><th>Starting board</th><th>End protection</th></tr></thead>
<tbody>
<tr><td>Junior / short boards (~130-145 cm)</td><td>Shortest score setting</td><td>B flute or BC double wall</td><td>Folded corrugated tip/tail blocks</td></tr>
<tr><td>Standard adult boards (~150-160 cm)</td><td>Middle score setting or standard sleeve</td><td>BC double wall</td><td>Die-cut end caps + kraft edge strips</td></tr>
<tr><td>Long / wide boards (160 cm+)</td><td>Full score extension or dedicated length</td><td>BC double wall; verify stack load</td><td>Die-cut end caps, reinforced long seam</td></tr>
<tr><td>Board + boots / bindings in one parcel</td><td>Separate inner carton fixed inside main box</td><td>BC double wall</td><td>Block all hardware away from topsheet</td></tr>
</tbody></table></div>
<p class="disclaimer">These are design starting points for a physical sample, not stock sizes or
guaranteed carrier approval. Confirm inside dimensions, flute and closure on a packed sample.</p>
"""

    photo2 = fig('snowboard-edge-guard-packout.webp',
                 'Snowboard with kraft edge strips and tip blocks packed inside an open long corrugated carton',
                 'Illustrative pack-out: steel edges shielded by kraft strips, tip and tail blocked, bindings removed.')

    diagram1 = fig('snowboard-length-scores.webp',
                   'Schematic of adjustable score lines, end caps and clearance in a snowboard carton',
                   'Original schematic, not to scale: planning geometry for a pre-scored adjustable-length carton.')

    packout = """
<h2 id="packout">A repeatable six-step pack-out</h2>
<p>Write the pack-out as a station instruction, not a verbal habit. Every unit should leave the
line in the same state:</p>
<ol>
  <li><strong>Clean, dry, photograph.</strong> Remove snow, grit and water; dry steel edges and binding hardware to prevent rust and to satisfy destination biosecurity rules on organic residue (for example Australia and New Zealand enforce strict cleaning requirements on used sporting goods — confirm current import rules).</li>
  <li><strong>Handle bindings.</strong> Remove them into a padded inner carton with bagged screws when your process allows. If mounted, fold and strap the brakes so they cannot snag or puncture the carton.</li>
  <li><strong>Protect edges and base.</strong> Run folded kraft strips or foam tubing along both steel edges from tip to tail, then wrap the base with a soft protective layer. Add extra cushion at nose and tail, where impacts concentrate.</li>
  <li><strong>Block in the carton.</strong> Set the board at the correct score setting, install tip and tail blocks, and fill side gaps with firm paper or corrugated pads. Shake firmly along all three axes: any movement means add blocking before taping.</li>
  <li><strong>Seal and mark.</strong> H-tape the centre seam and both edge seams on top and bottom with 48 mm tape; reinforce the ends of a long carton. Place the shipping label flat on a broad face, clear of seams, and put a copy of the address inside.</li>
  <li><strong>Measure, weigh and rate.</strong> Measure the packed carton at its longest and widest points, round up, and rate against the carrier's current tariff and insurance limits for high-value boards.</li>
</ol>
<p>For boards travelling with boots or outerwear, compare one larger carton against two separate
parcels on dimensional weight before choosing. Boots are dense and often cheaper to ship in
their own box, alongside a padded accessories carton.</p>
"""

    cta2 = cta('Send your board range for a sample carton', 'Need end caps and adjustable scores?')

    diagram2 = fig('snowboard-packout-workflow.webp',
                   'Six-step snowboard pack-out and carrier validation workflow',
                   'Original schematic, not to scale: repeatable station sequence from cleaning to tracked sample shipment.')

    validation = """
<h2 id="validation">Validate before ordering 5,000 cartons</h2>
<p>Build three physical samples at the shortest and longest adjustment settings using production
board, end caps and tape. Run this check:</p>
<ul>
  <li><strong>Shake test:</strong> three axes, firm but realistic handling; zero end-to-end travel and no edge strip migration.</li>
  <li><strong>Progressive drops:</strong> drop on both ends, the long edge and a corner from heights matched to packed weight, then inspect cracks, delamination, tape seams and end-cap retention.</li>
  <li><strong>Lift and flex check:</strong> lift the loaded carton by one end and by the middle; watch for wall bowing or seam splitting.</li>
  <li><strong>Loaded stack:</strong> stack filled cartons at your warehouse height and duration; record permanent deflection and humidity effects.</li>
  <li><strong>Live carrier trial:</strong> ship tracked samples on the actual domestic or export lane and inspect on arrival.</li>
</ul>
<p>Formal lab references include <strong>ASTM D642 / ISO 12048</strong> for compression,
<strong>ISO 2234</strong> for stacking, <strong>ISTA 3A</strong> for parcel simulation and
<strong>ISTA 3E</strong> for unitised loads. For related cushioning principles, see our
<a href="@@PREFIX@@resources/how-to-pack-fragile-items-in-corrugated-boxes">fragile items packing guide</a>
and <a href="@@PREFIX@@resources/how-to-choose-the-right-flute">flute selection guide</a>.</p>
"""

    quote = """
<h2 id="quote">What drives a bulk snowboard carton quotation</h2>
<div class="table-scroll"><table>
<thead><tr><th>Variable</th><th>Why it matters</th><th>What to send us</th></tr></thead>
<tbody>
<tr><td>Length band and adjustment method</td><td>Sets blank size, score pattern and tooling</td><td>Shortest and longest board lengths, preferred adjustment style</td></tr>
<tr><td>Board grade and wall count</td><td>Long cartons flex; double wall is often the starting point</td><td>Packed weight, stack height, export or domestic lane</td></tr>
<tr><td>End caps and inserts</td><td>Die-cut tooling and assembly labour</td><td>Flat-packed or pre-assembled caps, edge strips, binding inner box</td></tr>
<tr><td>Print and labelling</td><td>Plate setup, ink coverage and barcode panel placement</td><td>1-2 colour flexo, handling icons, destination labels</td></tr>
<tr><td>Volume and shipping format</td><td>Setup amortisation and container loading</td><td>Annual quantity, flat-pack bundle count, Incoterm, destination</td></tr>
</tbody></table></div>
<p>Corruline was founded in 2008 and manufactures custom corrugated packaging in China with an
MOQ of <strong>5,000 units per design</strong>. We quote the long carton, die-cut end caps and
internal blocking as separate lines so you can compare an adjustable programme against dedicated
SKUs on equal terms. Related products:
<a href="@@PREFIX@@products/corrugated-shipping-boxes">corrugated shipping boxes</a>,
<a href="@@PREFIX@@products/corrugated-inserts-partitions">corrugated inserts &amp; partitions</a> and
<a href="@@PREFIX@@products/heavy-duty-corrugated-boxes">heavy-duty corrugated boxes</a>.
Further reading: <a href="@@PREFIX@@resources/cost-factors">cost factors guide</a>,
<a href="@@PREFIX@@resources/measure-corrugated-box">internal vs external measurement guide</a>,
<a href="@@PREFIX@@resources">Resources hub</a> and <a href="@@PREFIX@@solutions.html">solutions overview</a>.</p>
"""

    cta3 = cta('Start a snowboard packaging quote', 'Ready to test a 5,000+ unit carton run?')

    sources = """
<h2 id="sources">Standards and references</h2>
<ul style="font-size:13px;color:var(--muted)">
  <li>ASTM D642, <em>Compressive Resistance of Shipping Containers, Components, and Unit Loads</em> — <a href="https://www.astm.org/" target="_blank" rel="noopener">astm.org</a></li>
  <li>ISO 12048 (compression) and ISO 2234 (stacking) — <a href="https://www.iso.org/" target="_blank" rel="noopener">iso.org</a></li>
  <li>ISTA 3A (individual parcel) and ISTA 3E (unitised load) — <a href="https://ista.org/" target="_blank" rel="noopener">ista.org</a></li>
  <li>Carrier tariff and packaging rules: UPS, FedEx, USPS and DHL current publications — verify applicable length, girth, dimensional-weight and additional-handling rules before shipping</li>
  <li>Destination customs and biosecurity rules for used sporting equipment (cleaning and organic-residue requirements) — verify with the destination authority or broker</li>
</ul>
<p style="font-size:13px;color:var(--muted)">All dimensions and clearances are planning starting
points, not certified values. Corruline does not publish unverified test results, prices or
compliance claims; final carton design and acceptance criteria are confirmed per order.</p>
"""

    faq_html = '<h2>FAQ</h2><div class="faq">%s</div>' % ''.join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + short_answer + problem + photo1 + cta1 + sizes + photo2 + diagram1
            + packout + cta2 + diagram2 + validation + quote + cta3 + sources + faq_html).replace("@@PREFIX@@", prefix)
