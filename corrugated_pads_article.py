# -*- coding: utf-8 -*-
"""Content and HTML builder for 'Corrugated Pads: How to Choose a Layer Pad for Pallet Loads'.

B2B specification guide for buyers of fiber corrugated layer pads, tier sheets
and pallet separator pads. All dimensions and board figures are planning
starting points, not certified product data.
"""

FAQ = [
    ["What is a corrugated pad used for on a pallet?",
     "A corrugated pad is a flat sheet of corrugated fiberboard placed between carton tiers, on the pallet deck, or as a top cap sheet. It distributes compression across the layer below, separates products that would scuff against each other, bridges gaps in uneven carton patterns, and helps keep a stacked load square. In a box it can also act as a base pad, head pad, or interleaving sheet."],
    ["What thickness of corrugated layer pad should I order?",
     "For one-way dry pallets of regular cartons, single-wall B flute at roughly 2.5-3.0 mm (about 0.10-0.12 in) is a common starting point. Heavier tiers, uneven carton footprints, or longer warehouse dwell often justify C flute at about 3.5-4.0 mm or double-wall BC at roughly 6-7 mm. Confirm caliper and ECT on the quotation; thickness alone does not predict stack performance."],
    ["Are corrugated pads better than PP plastic layer pads?",
     "Neither is universally better. Kraft corrugated pads are typically chosen for one-way, dry, paper-recyclable shipments and cost-sensitive distribution. Polypropylene (PP) corrugated sheets resist water, wipe clean, and can survive multiple return trips, so they are common for beverage bottles, wet environments, and closed-loop pools. Compare total cost per trip, not price per sheet, and check food-contact and local recycling rules for both."],
    ["How do I size a layer pad for a 48 x 40 in pallet?",
     "Start with the actual pallet deck and the carton pattern, not the nominal pallet name. A 48 x 40 in (1219 x 1016 mm) GMA pallet commonly takes a 48 x 40 in pad cut flush with the deck, slightly undersized to avoid snagging, or a pattern-specific sheet. Keep pads inside the deck footprint; an overhanging pad tears on forklift handling and can snag strapping or stretch wrap."],
    ["Do layer pads increase the load's dimensional weight?",
     "Flat pads add very little height compared with void fill, but they do add a few millimetres per tier and real tare weight. On a four-tier pallet, a 3 mm pad under each tier adds about 12 mm of stacked height plus sheet weight. If an ocean container or parcel carrier charges on cube, model pad thickness into the pallet-height calculation before approving the specification."],
    ["What should I specify on a purchase order for 5,000+ corrugated pads?",
     "State sheet length x width in mm or inches, flute and wall count, target caliper and ECT or burst grade, liner weight or grade, any anti-slip or moisture treatment, food-contact requirement if applicable, print or marking, flat-pack bundle quantity, and delivery Incoterm. Ask for a physical sample that matches the proposed production board before freezing the order."],
]


def build_body(prefix, esc):
    e = esc
    slug = 'corrugated-pads-layer-pads'
    cta_href = '%squote.html?source=%s' % (prefix, slug)

    def cta(text, heading='Specify a layer pad for your pallet'):
        return ('<div class="answer-box" style="margin:24px 0">'
                '<h3>%s</h3><p>Send your pallet deck size, carton footprint, tier count, gross pallet '
                'weight and storage conditions. Corruline manufactures custom corrugated pads, layer '
                'sheets and protective inserts in China with an MOQ of 5,000 units per design.</p>'
                '<p><a class="btn btn-primary" href="%s">%s</a></p></div>' % (e(heading), cta_href, e(text)))

    def fig(img, alt, caption):
        return ('<figure style="margin:22px 0"><img src="%sassets/img/%s" alt="%s" '
                'loading="lazy" style="width:100%%;height:auto;border-radius:8px;border:1px solid var(--line)">'
                '<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">%s</figcaption></figure>'
                % (prefix, img, e(alt), e(caption)))

    lead = (
        "<p class=\"lead\">A corrugated pad is one of the cheapest components on a pallet, yet it "
        "decides whether a tiered load stays square or slowly telegraphs carton seams, dents products "
        "and crushes at the bottom of a stack. This guide explains where a fiber corrugated layer pad "
        "earns its place, how to choose flute, caliper and friction, when a PP sheet makes more sense, "
        "and what to verify on a physical sample before ordering 5,000 pads or more.</p>"
    )

    short_answer = """
<div class="answer-box">
  <h2>Short answer: how to choose a corrugated pad</h2>
  <ol>
    <li><strong>Match the footprint to the pallet deck.</strong> Cut the pad to the actual deck and carton pattern (for example 48 x 40 in / 1219 x 1016 mm for a GMA pallet) and keep it inside the deck edges.</li>
    <li><strong>Pick flute by load and surface.</strong> B flute single wall (~2.5-3.0 mm) suits regular cartons; C flute (~3.5-4.0 mm) or double-wall BC (~6-7 mm) suits heavier, uneven or long-dwell tiers.</li>
    <li><strong>Verify compression, not just thickness.</strong> Ask for ECT or burst grade and confirm performance on a loaded stack at your real humidity and dwell time.</li>
    <li><strong>Stop sliding separately.</strong> If layers shift, specify an anti-slip treatment, better pallet pattern or strapping — do not assume a thicker pad fixes friction.</li>
    <li><strong>Choose fiber or PP by trip count.</strong> Kraft corrugated is typical for one-way dry loads; PP corrugated wins where washdown, moisture or multiple return trips are involved.</li>
  </ol>
</div>
"""

    what = """
<h2 id="what">What a corrugated pad does — and what it cannot do</h2>
<p>In B2B distribution, the same flat corrugated sheet is called a layer pad, tier sheet, pallet
separator, interleaving sheet, or cap sheet depending on where it sits. Its job is structural
distribution: it spreads the weight of the tier above across many carton tops instead of letting
one carton edge concentrate load onto the carton below. It also gives forklift and wrap operators
a clean, level surface to build on.</p>
<p>Four distinct failure modes are worth separating before you write a specification:</p>
<div class="table-scroll"><table>
<thead><tr><th>Symptom on the pallet</th><th>Likely cause</th><th>What actually fixes it</th></tr></thead>
<tbody>
<tr><td>Carton tops dent or seams print through</td><td>Load concentrated at carton edges; pad too thin or wrong flute direction</td><td>Thicker pad (C or BC flute), aligned carton columns, correct ECT</td></tr>
<tr><td>Layers slide sideways in transit</td><td>Low surface friction, interlocked pattern, or aggressive braking</td><td>Anti-slip coating or friction pad, column stack, stretch wrap / strapping</td></tr>
<tr><td>Bottom cartons bulge or crush</td><td>Stack height, dwell time or humidity exceeds board capacity</td><td>Higher ECT board, lower stack, humidity control; verify with ISO 2234</td></tr>
<tr><td>Pad curls, tears or wicks moisture</td><td>Uneven storage, wet floor, condensation or washdown</td><td>Dry storage, moisture barrier, or switch to PP / coated sheet</td></tr>
</tbody></table></div>
<p>A layer pad does not turn a weak carton into a strong one, and it does not replace a pallet
corner board or a properly specified outer carton. Treat it as one part of the load-building
system: carton ECT, pallet pattern, pad, wrap and storage humidity all interact.</p>
"""

    photo1 = fig('cp-pads-pallet-layer-stacks.webp',
                 'Kraft corrugated layer pads placed between carton tiers on a wooden GMA pallet',
                 'Illustrative pallet build: flat corrugated layer pads separate carton tiers and help distribute vertical load.')

    cta1 = cta('Request a corrugated pad quote', 'Building palletised shipments?')

    types = """
<h2 id="types">Compare fiber corrugated pads with other layer sheets</h2>
<p>Buyers often compare a kraft corrugated pad with a polypropylene (PP) corrugated sheet because
both are called "corrugated layer pads" in quotations. They are different materials with different
economics.</p>
<div class="table-scroll"><table>
<thead><tr><th>Option</th><th>Typical construction</th><th>Strengths</th><th>Limits</th><th>Best fit</th></tr></thead>
<tbody>
<tr><td><strong>Single-wall kraft corrugated pad</strong></td><td>B or C flute between kraft liners, ~2.5-4.0 mm</td><td>Low cost, paper-based, printable, good cushion and load spread</td><td>Softens in sustained high humidity; one-way use</td><td>Dry one-way palletised cartons, FMCG, industrial parts</td></tr>
<tr><td><strong>Double-wall kraft corrugated pad</strong></td><td>BC or similar, ~6-7 mm</td><td>Stiffer, bridges uneven carton tops, better puncture resistance</td><td>More tare and height; higher unit cost</td><td>Heavy tiers, long dwell, mixed carton sizes</td></tr>
<tr><td><strong>Solid fibreboard sheet</strong></td><td>Dense laminated board, ~1-2 mm</td><td>Very flat, thin, good scuff barrier</td><td>Less cushioning; can creep under point loads</td><td>Printed surfaces, fine finishes, thin cap sheets</td></tr>
<tr><td><strong>PP corrugated layer pad</strong></td><td>Extruded polypropylene fluted sheet, commonly 2-5 mm</td><td>Water-resistant, wipe-clean, reusable over many trips</td><td>Higher upfront cost; plastic waste stream</td><td>Beverage bottles, cans, washdown, closed-loop pools</td></tr>
<tr><td><strong>Anti-slip / friction sheet</strong></td><td>Kraft or PP with friction coating or embossing</td><td>Reduces tier shift without over-wrapping</td><td>Performance depends on carton surface and humidity</td><td>Long road hauls, intermodal transfers</td></tr>
</tbody></table></div>
<p class="disclaimer">Thickness ranges are planning references, not Corruline product certifications.
Confirm the exact grade, caliper and any food-contact declaration on the purchase order.</p>
"""

    photo2 = fig('cp-pads-flute-edge-stack.webp',
                 'Close-up of stacked corrugated layer pad sheets showing kraft liners and B flute',
                 'Illustrative material detail: flute profile and liner weight are specified on the PO, not inferred from visual thickness.')

    sizing = """
<h2 id="sizing">Size, flute and board grade: a buyer's starting framework</h2>
<h3>Start from the pallet deck and the carton pattern</h3>
<p>Record the real deck dimensions — a North American GMA pallet is 48 x 40 in (1219 x 1016 mm),
while a Euro pallet is 1200 x 800 mm — and then check how your cartons sit on it. A pad cut to
the full deck footprint protects the deck and gives wrap a clean edge; a pad cut to the carton
group saves material where cartons leave a margin. Either way, keep the pad within the deck edges
so it cannot snag during forklift handling.</p>
<div class="table-scroll"><table>
<thead><tr><th>Load scenario</th><th>Starting pad construction</th><th>Indicative caliper</th><th>Extra control</th></tr></thead>
<tbody>
<tr><td>Uniform cartons, light-to-medium weight, short dry storage</td><td>Single-wall B flute kraft</td><td>~2.5-3.0 mm (0.10-0.12 in)</td><td>Column stack; standard stretch wrap</td></tr>
<tr><td>Mixed case sizes or uneven carton tops</td><td>Single-wall C flute kraft</td><td>~3.5-4.0 mm (0.14-0.16 in)</td><td>Bridges gaps; check top-tier flattening</td></tr>
<tr><td>Heavy industrial parts, tall stacks, long warehouse dwell</td><td>Double-wall BC kraft</td><td>~6-7 mm (0.24-0.28 in)</td><td>Confirm ECT and humidity allowance with loaded stack test</td></tr>
<tr><td>Smooth cartons on long road hauls</td><td>B or C flute with anti-slip treatment</td><td>Per base board</td><td>Verify slip resistance on actual carton surface</td></tr>
<tr><td>Wet, chilled or washdown environment</td><td>PP corrugated sheet or moisture-barrier liner</td><td>Commonly 3-5 mm</td><td>Check food-contact and recyclability requirements</td></tr>
</tbody></table></div>
<h3>Flute direction and compression</h3>
<p>On a flat sheet, flute direction changes stiffness across the pad. For a top cap sheet or a
base pad that bridges deck boards, ask your supplier how the flutes run relative to the deck
boards and the load direction. More importantly, specify board strength in measurable terms —
ECT (edge crush test) or Mullen burst — rather than saying "heavy duty". For the background on
how board grade is measured, see our
<a href="@@PREFIX@@resources/ect-vs-burst">ECT vs burst guide</a> and
<a href="@@PREFIX@@resources/ect-rating-chart">ECT rating chart</a>.</p>
<p>Corrugated board loses compression strength under sustained load and elevated humidity. A pad
that performs in a short fork-truck move may creep over weeks in a humid warehouse. State the
stacking duration, maximum warehouse relative humidity and season in your inquiry so the board
grade can be screened for the real condition, not just the day-one load.</p>
"""

    cta2 = cta('Send your pallet pattern for a pad recommendation', 'Need a pad matched to your load?')

    diagram1 = fig('cp-pads-tier-placement.webp',
                   'Schematic of corrugated layer pads placed between carton tiers on a 48 x 40 pallet',
                   'Original schematic, not to scale: pad placement between tiers and above the pallet deck.')

    applications = """
<h2 id="applications">Where layer pads earn their keep</h2>
<ul>
  <li><strong>FMCG and food distribution.</strong> Between tiers of cartons on one-way pallets, a kraft pad evens out carton seams and protects printed panels from strap and wrap abrasion. Where product is exposed to condensation, pair the pad with a moisture barrier or specify a PP sheet.</li>
  <li><strong>Beverage and glass containers.</strong> Bottles and cans concentrate load on small contact points; layer pads spread that load between tiers and reduce rim-to-rim contact. Because spills and washdown are common, PP corrugated sheets are often preferred here.</li>
  <li><strong>Automotive and metal components.</strong> Heavy parts in individual cartons benefit from a stiffer C or BC flute pad that bridges deck-board gaps and resists local puncturing.</li>
  <li><strong>E-commerce master cartons.</strong> Mixed-SKU pallets use pads to create a level top tier and reduce carton-to-carton scuffing before stretch wrapping.</li>
  <li><strong>Inside the shipping carton.</strong> The same corrugated sheet can serve as a base pad, head pad or interleaving sheet for glass, ceramics and finished furniture panels — see our <a href="@@PREFIX@@resources/how-to-pack-fragile-items-in-corrugated-boxes">fragile items packing guide</a> for cushioning design.</li>
</ul>
"""

    diagram2 = fig('cp-pads-selection-flow.webp',
                   'Decision flow for choosing fiber corrugated versus PP layer pads',
                   'Original schematic, not to scale: selection sequence from load profile to fiber specification.')

    validation = """
<h2 id="validation">Validate a pad before committing to a bulk order</h2>
<p>A pad specification is only as good as the loaded pallet it sits in. Run this sequence with
production-intent cartons and the proposed pad:</p>
<ol>
  <li><strong>Record the load envelope.</strong> Pallet deck size, carton footprint and weight, layers per pallet, total gross weight, stack height in storage, dwell days, and temperature/humidity range.</li>
  <li><strong>Build two comparison pallets.</strong> One with the proposed pad and one without, using the same carton pattern and stretch wrap.</li>
  <li><strong>Check tier stability.</strong> Push gently along both axes and inspect whether carton columns stay aligned; note any pad curl or tearing at the edges.</li>
  <li><strong>Run a loaded stack hold.</strong> Stack to your real warehouse height and inspect at 24 hours, 72 hours and your actual dwell period. Measure wall bulge, pad indentation and permanent deflection.</li>
  <li><strong>Test the transport leg.</strong> Ship a wrapped sample through the real road or intermodal lane and inspect carton corners, strap marks and pad position on arrival.</li>
  <li><strong>Freeze the specification.</strong> Fix sheet dimensions, flute, caliper, ECT or burst, surface treatment, bundle quantity and marking as the golden sample.</li>
</ol>
<p>Where formal acceptance testing is required, reference <strong>ASTM D642 / ISO 12048</strong> for
container compression, <strong>ISO 2234</strong> for stacked loads, and <strong>ISTA 3E</strong>
for unitised load simulation. Pass criteria — no carton collapse, no tier shift, no pad fracture —
should be agreed before testing. For pallet pattern and cube planning, see our
<a href="@@PREFIX@@resources/corrugated-box-size-chart">corrugated box size chart</a> and
<a href="@@PREFIX@@resources/how-much-weight-can-a-corrugated-box-hold">box weight capacity guide</a>.</p>
"""

    quote = """
<h2 id="quote">What drives a bulk corrugated pad quotation</h2>
<p>Flat sheets look simple, but the quote moves with board area, flute and liner weights, surface
treatment, die-cutting and bundle handling. These are the inputs that matter most:</p>
<div class="table-scroll"><table>
<thead><tr><th>Variable</th><th>Why it changes the quote</th><th>What to send us</th></tr></thead>
<tbody>
<tr><td>Sheet dimensions and tolerance</td><td>Drives board area and cutting yield</td><td>Required L x W in mm or inches, plus acceptable cut tolerance</td></tr>
<tr><td>Flute, wall count and paper grade</td><td>Determines stiffness, ECT and material cost</td><td>Target caliper, ECT or burst, liner weight if specified</td></tr>
<tr><td>Surface treatment</td><td>Anti-slip, moisture barrier or print adds converting steps</td><td>Whether friction or moisture resistance is required</td></tr>
<tr><td>Volume and pack format</td><td>Setup and bundling cost amortise over the run</td><td>Annual and per-order volume, sheets per bundle, palletised or loose</td></tr>
<tr><td>Destination and Incoterm</td><td>Affects export packing and freight per sheet</td><td>Delivery port or address, Incoterm, target delivery window</td></tr>
</tbody></table></div>
<p>Corruline was founded in 2008 and manufactures custom corrugated packaging in China with an
MOQ of <strong>5,000 units per design</strong>. We can quote pads alongside the cartons that sit
on them so you can compare the full pallet-build cost on one sheet. Related ranges:
<a href="@@PREFIX@@products/corrugated-inserts-partitions">corrugated inserts &amp; partitions</a>,
<a href="@@PREFIX@@products/heavy-duty-corrugated-boxes">heavy-duty corrugated boxes</a> and
<a href="@@PREFIX@@products/corrugated-shipping-boxes">corrugated shipping boxes</a>. For
broader sourcing context, see our <a href="@@PREFIX@@resources/cost-factors">cost factors guide</a>,
<a href="@@PREFIX@@resources">Resources hub</a> and <a href="@@PREFIX@@solutions.html">solutions overview</a>.</p>
"""

    cta3 = cta('Start a 5,000+ unit pad quote', 'Ready to quote pads and cartons together?')

    sources = """
<h2 id="sources">Standards and references</h2>
<ul style="font-size:13px;color:var(--muted)">
  <li>ASTM D642, <em>Standard Test Method for Determining Compressive Resistance of Shipping Containers, Components, and Unit Loads</em> — <a href="https://www.astm.org/" target="_blank" rel="noopener">astm.org</a></li>
  <li>ASTM D4727 / D4727M, <em>Standard Specification for Corrugated and Solid Fiberboard Sheet Stock</em> — <a href="https://www.astm.org/" target="_blank" rel="noopener">astm.org</a></li>
  <li>ISO 12048 (packaging compression) and ISO 2234 (stacking tests) — <a href="https://www.iso.org/" target="_blank" rel="noopener">iso.org</a></li>
  <li>ISTA 3E, <em>General Simulation Performance Test for Unitized Loads</em> — <a href="https://ista.org/" target="_blank" rel="noopener">ista.org</a></li>
  <li>Fibre Box Association, <em>Fibre Box Handbook</em> — <a href="https://www.fibrebox.org/" target="_blank" rel="noopener">fibrebox.org</a> (verify current edition for ECT and stacking guidance)</li>
</ul>
<p style="font-size:13px;color:var(--muted)">All caliper and thickness values above are planning
starting points. Corruline does not publish unverified test results, prices or compliance claims;
board grade, tolerances and acceptance criteria are confirmed per order.</p>
"""

    faq_html = '<h2>FAQ</h2><div class="faq">%s</div>' % ''.join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + short_answer + what + photo1 + cta1 + types + photo2 + sizing + cta2
            + diagram1 + applications + diagram2 + validation + quote + cta3 + sources + faq_html).replace("@@PREFIX@@", prefix)
