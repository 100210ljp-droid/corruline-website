# -*- coding: utf-8 -*-
"""Content and HTML builder for the upgraded 'RSC Box Design: Specify Dimensions, Flaps and Board Grade'.

Consolidates 'rsc box' and 'regular slotted container' on the existing
resources/rsc-box-guide URL so no competing page is created.
"""

FAQ = [
    ["What is an RSC box?",
     "An RSC box, or Regular Slotted Container (FEFCO 0201, also called an American case in North America), is a one-piece corrugated carton with four flaps on the top and four on the bottom. All flaps are the same depth, so the two outer flaps meet at the centre of the box when closed and are sealed with tape, glue or staples. It is the standard carton for warehousing, distribution and parcel shipping."],
    ["What is the difference between an RSC and a regular slotted container?",
     "There is no difference. RSC is the abbreviation for Regular Slotted Container. Both terms describe the same FEFCO 0201 construction; 'RSC' is more common in purchasing specifications, while 'regular slotted container' appears more often in definitions and training material."],
    ["Are RSC box dimensions inside or outside dimensions?",
     "Quote and manufacture RSC dimensions as inside length x width x height (L x W x H), measured at the inside faces of the closed carton. Outside dimensions are larger by roughly twice the board caliper in each direction — about 3-4 mm per wall for B or C flute and 6-7 mm for BC double wall. State clearly which basis you are using, because a few millimetres can change a pallet pattern."],
    ["How is RSC flap length calculated?",
     "In a standard RSC, the two outer (major) flaps on the long panels are each half the box width (W/2), so they meet at the centre; the two inner (minor) flaps on the short panels are each half the box length (L/2) and stop short of the centre. The flat blank girth is 2(L + W) plus the manufacturer's glue joint, and the blank height is H plus two flap depths, with board-caliper compensation applied on the production dieline."],
    ["What board grade should I choose for an RSC?",
     "Choose board from packed weight, stack height, storage dwell, humidity and transit mode, not from a generic 'standard' label. E flute suits small, light cartons needing neat folds; B flute offers good crush resistance for smaller or printed cartons; C flute is the all-round choice for general shipping; BC double wall suits heavy or export loads. Ask for ECT or burst grade and verify on a physical loaded sample."],
    ["When should I choose FOL or HSC instead of an RSC?",
     "Choose a full overlap carton (FOL, FEFCO 0203) when outer flaps must overlap completely for extra top and bottom strength under heavy or stacked loads. Choose a half slotted container (HSC, FEFCO 0200) when you need an open-top carton for top loading or a separate telescoping lid. An RSC remains the lowest-cost, most machine-friendly option when a standard sealed carton is sufficient."],
]


def build_body(prefix, esc):
    e = esc
    slug = 'rsc-box-guide'
    cta_href = '%squote.html?source=%s' % (prefix, slug)

    def cta(text, heading='Specify your RSC cartons'):
        return ('<div class="answer-box" style="margin:24px 0">'
                '<h3>%s</h3><p>Send your inside dimensions, packed weight, stack height, flute or '
                'ECT target, print requirements and order quantity. Corruline manufactures custom '
                'regular slotted containers in China with an MOQ of 5,000 units per design.</p>'
                '<p><a class="btn btn-primary" href="%s">%s</a></p></div>' % (e(heading), cta_href, e(text)))

    def fig(img, alt, caption):
        return ('<figure style="margin:22px 0"><img src="%sassets/img/%s" alt="%s" '
                'loading="lazy" style="width:100%%;height:auto;border-radius:8px;border:1px solid var(--line)">'
                '<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">%s</figcaption></figure>'
                % (prefix, img, e(alt), e(caption)))

    lead = (
        "<p class=\"lead\">An RSC box — short for Regular Slotted Container — is the standard "
        "corrugated shipping carton used across warehousing, e-commerce fulfilment, manufacturing "
        "and export. Its economy comes from simple geometry, but a bulk order still fails when "
        "dimensions, flap geometry or board grade are guessed. This guide shows how to specify "
        "an RSC from the inside out, compare it with adjacent box styles, and confirm the "
        "construction on a physical sample before production.</p>"
    )

    short_answer = """
<div class="answer-box">
  <h2>Short answer: how to specify an RSC box</h2>
  <ol>
    <li><strong>Give inside dimensions</strong> as length x width x height (L x W x H) measured between the inside faces of the closed carton.</li>
    <li><strong>Confirm the flap geometry.</strong> In an RSC (FEFCO 0201) all flaps are equal in depth; outer flaps are W/2 each and meet at the centre, inner flaps are L/2 each.</li>
    <li><strong>Name the board, not just "corrugated".</strong> Specify flute (E, B, C, BC), wall count and a measurable ECT or burst target.</li>
    <li><strong>State the load and lane.</strong> Give packed weight, stack layers, storage dwell, humidity and transit mode so board strength can be screened.</li>
    <li><strong>Verify on a physical sample.</strong> Check compression, loaded stacking, seal adhesion and pallet pattern before approving 5,000+ units.</li>
  </ol>
</div>
"""

    construction = """
<h2 id="construction">RSC construction, flap geometry and blank layout</h2>
<p>A single corrugated sheet is cut, slotted and scored into four body panels alternating L, W,
L, W, with a glue tab (manufacturer's joint) on one long panel. Four flaps fold in from the top
and four from the bottom. When closed, the two outer (major) flaps on the long panels meet at
the centre line; the two inner (minor) flaps on the short panels stop short of the centre. The
centre seam and both edge seams are taped — typically H-taped — or sealed with hot-melt glue on
an automatic case erector.</p>
<p>Flutes run vertically, parallel to the carton height, which is what gives an RSC its column
stacking strength. The blank girth is <strong>2(L + W) plus the glue lap</strong>; the blank
height is <strong>H plus two flap depths</strong>, with board-caliper compensation built into the
production dieline. Because the geometry wastes very little board, an RSC is usually the lowest
cost per unit of usable volume among regular shipping cartons.</p>
"""

    diagram1 = fig('rsc-design-flap-anatomy.webp',
                   'Schematic of an RSC (FEFCO 0201) blank showing major and minor flaps, scores and glue joint',
                   'Original schematic, not to scale: RSC blank layout, flap relationships and flute direction.')

    cta1 = cta('Request an RSC carton quote', 'Ordering standard shipping cartons?')

    styles = """
<h2 id="styles">RSC vs FOL, HSC and overlap styles</h2>
<p>"RSC" and "regular slotted container" are the same carton; the terms differ only in usage.
The real design choice is between RSC and the adjacent slotted styles:</p>
<div class="table-scroll"><table>
<thead><tr><th>Style</th><th>FEFCO</th><th>Flap arrangement</th><th>When it wins</th><th>Trade-off</th></tr></thead>
<tbody>
<tr><td><strong>RSC (Regular Slotted Container)</strong></td><td>0201</td><td>Outer flaps meet at centre; inner flaps shorter</td><td>General shipping, 3PL and 5,000+ unit runs; lowest board waste; case-erector friendly</td><td>Centre seam has no overlap, so top strength depends on board grade and tape</td></tr>
<tr><td><strong>Partially overlap slotted</strong></td><td>0202</td><td>Outer flaps overlap by a defined strip</td><td>Long, narrow cartons where inner flaps leave a wide centre gap</td><td>Slightly more board area</td></tr>
<tr><td><strong>Full Overlap (FOL)</strong></td><td>0203</td><td>Outer flaps overlap fully across top and bottom</td><td>Heavy or high-stacking loads needing double wall thickness on top and bottom</td><td>More board; heavier flat pack</td></tr>
<tr><td><strong>Half Slotted Container (HSC)</strong></td><td>0200</td><td>Bottom flaps only; open top</td><td>Top-loaded bins, tall parts, or paired with a separate telescoping lid</td><td>Requires a second lid SKU when closed</td></tr>
</tbody></table></div>
"""

    photo2 = fig('rsc-design-assembled-rsc-cartons.webp',
                 'Stacked plain kraft regular slotted container cartons with H-taped top seams on a pallet',
                 'Illustrative finished RSCs: outer flaps meet at the centre seam, sealed with H-tape across the centre and edge seams.')

    specs = """
<h2 id="specs">Dimensions, board grade and closure specification</h2>
<h3>1. Inside dimensions and tolerance</h3>
<p>State inside L x W x H in millimetres or inches, with the measurement basis explicitly marked
"inside". Measure the packed product or packed case at its widest points and add cushioning
allowance before fixing the size. Remember that outside dimensions exceed inside dimensions by
twice the board caliper in each direction: roughly 3-4 mm per wall for B or C flute and 6-7 mm
for BC double wall. That difference matters for pallet patterns, container loading and carrier
dimensional weight. See our
<a href="@@PREFIX@@resources/measure-corrugated-box">internal vs external measurement guide</a>.</p>
<h3>2. Flute, wall count and board strength</h3>
<div class="table-scroll"><table>
<thead><tr><th>Starting construction</th><th>Indicative caliper</th><th>Typical use</th><th>Verification point</th></tr></thead>
<tbody>
<tr><td>E flute single wall</td><td>~1.5 mm</td><td>Small, light cartons; crisp print surface</td><td>Not for heavy stacked loads</td></tr>
<tr><td>B flute single wall</td><td>~3.0 mm</td><td>Smaller cases, good crush resistance and printability</td><td>ECT target for transit stack</td></tr>
<tr><td>C flute single wall</td><td>~4.0 mm</td><td>General shipping and distribution; balanced cushioning</td><td>Stack height and warehouse dwell</td></tr>
<tr><td>BC double wall</td><td>~6-7 mm</td><td>Heavy, dense or export loads; long storage</td><td>Board compression and humidity creep</td></tr>
</tbody></table></div>
<p>Always attach a measurable strength requirement — <strong>ECT or Mullen burst</strong> — rather
than a vague grade description. ECT is the relevant stacking metric for palletised loads; burst
resistance is more associated with rough handling and puncture. For the background, see our
<a href="@@PREFIX@@resources/ect-vs-burst">ECT vs burst guide</a>,
<a href="@@PREFIX@@resources/ect-rating-chart">ECT rating chart</a> and
<a href="@@PREFIX@@resources/how-to-choose-the-right-flute">flute selection guide</a>.</p>
<h3>3. Closure, print and handling marks</h3>
<p>H-tape top and bottom seams with 48 mm pressure-sensitive tape, or water-activated kraft tape
for export and heavy cases. Keep barcodes flat on a panel clear of scores, tape and the glue
joint; keep print at least 10 mm away from scores where artwork tolerances allow. For palletised
shipments, specify handling icons and a physical pallet pattern rather than assuming cartons will
stack square by themselves.</p>
"""

    diagram2 = fig('rsc-design-spec-workflow.webp',
                   'Five-step specification workflow for an RSC bulk order',
                   'Original schematic, not to scale: from inside dimensions to sample validation.')

    cta2 = cta('Send your RSC specification for review', 'Have dimensions and a stack height ready?')

    validate = """
<h2 id="validate">Verify the RSC on a physical sample</h2>
<p>Before freezing a 5,000+ unit order, build physical samples with the proposed board, glue joint
and tape and check:</p>
<ol>
  <li><strong>Dimensional check:</strong> confirm inside L x W x H and squareness on three samples.</li>
  <li><strong>Seam and joint check:</strong> inspect the manufacturer's joint and H-tape adhesion after a three-axis shake test.</li>
  <li><strong>Compression:</strong> reference <strong>ASTM D642 / ISO 12048</strong> for empty or packed carton compression.</li>
  <li><strong>Loaded stack:</strong> reference <strong>ISO 2234</strong> at your real stack height, dwell time and humidity; record wall bulge and permanent deflection.</li>
  <li><strong>Distribution trial:</strong> reference <strong>ISTA 3A</strong> for parcel or <strong>ISTA 3E</strong> for unitised loads where formal validation is required.</li>
  <li><strong>Pallet pattern:</strong> confirm the carton footprint tiles the target pallet with no overhang and a stable height.</li>
</ol>
<p>Related reading: <a href="@@PREFIX@@resources/how-much-weight-can-a-corrugated-box-hold">box weight capacity guide</a>,
<a href="@@PREFIX@@resources/corrugated-box-size-chart">corrugated box size chart</a> and
<a href="@@PREFIX@@resources/how-to-pack-fragile-items-in-corrugated-boxes">fragile items packing guide</a>.</p>
"""

    quote = """
<h2 id="quote">What drives a bulk RSC quotation</h2>
<div class="table-scroll"><table>
<thead><tr><th>Variable</th><th>Why it matters</th><th>What to send us</th></tr></thead>
<tbody>
<tr><td>Inside size and tolerance</td><td>Determines sheet area and cutting yield</td><td>L x W x H, inside basis, tolerance if critical</td></tr>
<tr><td>Flute, wall count and liner grade</td><td>Sets raw material cost and stacking strength</td><td>Flute, target ECT or burst, kraft or white liner</td></tr>
<tr><td>Print and finish</td><td>Plates, ink coverage and print face</td><td>1-2 colour flexo, white-top liner, barcode panel</td></tr>
<tr><td>Add-ons</td><td>Hand holes, die-cuts, partitions, layer pads</td><td>List of structural components required</td></tr>
<tr><td>Volume and Incoterm</td><td>Setup amortisation and freight per carton</td><td>Order quantity, annual volume, destination port, Incoterm</td></tr>
</tbody></table></div>
<p>Corruline was founded in 2008 and manufactures custom corrugated packaging in China with an
MOQ of <strong>5,000 units per design</strong>. Related product ranges:
<a href="@@PREFIX@@products/corrugated-shipping-boxes">corrugated shipping boxes</a>,
<a href="@@PREFIX@@products/heavy-duty-corrugated-boxes">heavy-duty corrugated boxes</a> and
<a href="@@PREFIX@@products/multi-depth-boxes">multi-depth boxes</a>. For cost drivers and
sourcing workflow, see <a href="@@PREFIX@@resources/cost-factors">cost factors guide</a> and
<a href="@@PREFIX@@resources/source-from-china">sourcing from China guide</a>; browse the
<a href="@@PREFIX@@resources">Resources hub</a> or <a href="@@PREFIX@@solutions.html">solutions overview</a>.</p>
"""

    cta3 = cta('Start an RSC carton quote', 'Ready to quote 5,000+ units?')

    sources = """
<h2 id="sources">Standards and references</h2>
<ul style="font-size:13px;color:var(--muted)">
  <li>FEFCO 0201 / 0202 / 0203 / 0200 style codes — <a href="https://www.fefco.org/" target="_blank" rel="noopener">fefco.org</a></li>
  <li>ASTM D4727 / D4727M, <em>Standard Specification for Corrugated and Solid Fiberboard Sheet Stock</em>; ASTM D642, <em>Compressive Resistance of Shipping Containers</em> — <a href="https://www.astm.org/" target="_blank" rel="noopener">astm.org</a></li>
  <li>ISO 12048 (compression) and ISO 2234 (stacking) — <a href="https://www.iso.org/" target="_blank" rel="noopener">iso.org</a></li>
  <li>ISTA 3A (parcel) and ISTA 3E (unitised loads) — <a href="https://ista.org/" target="_blank" rel="noopener">ista.org</a></li>
  <li>Fibre Box Association, <em>Fibre Box Handbook</em> — <a href="https://www.fibrebox.org/" target="_blank" rel="noopener">fibrebox.org</a> (verify current edition)</li>
</ul>
<p style="font-size:13px;color:var(--muted)">All caliper figures are indicative planning ranges,
not certified values. Corruline does not publish unverified test results, prices or compliance
claims; dimensions, board grade and acceptance criteria are confirmed per order.</p>
"""

    faq_html = '<h2>FAQ</h2><div class="faq">%s</div>' % ''.join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + short_answer + construction + diagram1 + cta1 + styles + photo2 + specs
            + diagram2 + cta2 + validate + quote + cta3 + sources + faq_html).replace("@@PREFIX@@", prefix)
