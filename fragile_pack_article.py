# -*- coding: utf-8 -*-
"""Content and HTML builder for 'How to Pack Fragile Items in Corrugated Boxes'.

B2B technical guide for brands, fulfilment teams and importers shipping glass,
ceramics, electronics, lighting, cosmetics and instruments. Covers damage
mechanisms, fragility (critical G), cushioning principles, a layered packing
workflow, material and product matrices, an interactive pack calculator,
validation protocols and a copy-ready RFQ specification.

Planning figures are industry starting ranges; final cushion thickness, board
grade and fit are confirmed on a physical packed sample per order.
"""

FAQ = [
    ["What is the single most effective way to stop breakage in transit?",
     "Eliminate internal movement and give every fragile surface a cushion that compresses before the product takes the impact. That means wrapping or sleeving each item separately, holding it in a die-cut corrugated cradle or divider cell, filling all six sides of the outer carton so a firm shake produces no shift, and sealing the outer carton with H-taping. A 'Fragile' stamp without cushioning does nothing."],
    ["How much cushioning do fragile items need?",
     "For low-fragility items in a snug carton, 2–3 cm (0.75–1.25 in) per side is often enough. For glass, ceramics, screens and precision instruments, start at 4–6 cm (1.5–2.5 in) per side; very heavy or highly fragile pieces often need 6–10 cm or a suspended corrugated cradle. The correct thickness is the one that keeps the peak deceleration in an ASTM D1596 cushion curve below the product's critical G at your actual static stress."],
    ["What does 'critical G' or fragility mean?",
     "Critical G is the maximum deceleration an item can survive without damage, expressed as a multiple of gravity. Typical starting ranges: precision optics and hard drives around 30–50 G, glass bottles and ceramics around 40–80 G, consumer electronics around 50–90 G, and rugged appliances or metal goods above 100 G. Higher cushion compression distance lowers the peak G transmitted to the product. Confirm the value with your own drop testing, because shape and orientation matter as much as material."],
    ["Should I use bubble wrap, air pillows or corrugated inserts?",
     "For single parcels and mixed SKUs, bubble wrap or honeycomb kraft is flexible and fast. For repeat B2B programmes, die-cut corrugated cradles, partitions and suspension pads are usually better: they hold the item in the same position every time, spread load over a wide bearing area, stack reliably and are fully paper-recyclable. Air pillows fill voids well but add volume without carrying vertical stack load, so never rely on them alone for palletised freight."],
    ["Can a single-wall box protect fragile goods?",
     "It can for a light, well-cushioned item in a single-parcel route, typically C flute 32 ECT with 4–5 cm cushioning. Once the carton is stacked, shipped by ocean, exposed to humidity or holds more than one heavy item, step up to BC or EB double wall 44–48 ECT. Remember the two separate checks: cushioning protects against drop impact, while board ECT and caliper protect against stack compression — one cannot replace the other."],
    ["How do I stop glass bottles from clinking and breaking?",
     "Separate every bottle with a corrugated partition or die-cut lattice so glass never touches glass, and keep a 1–2 cm clearance around each cell. Use a corrugated pad under the base and a cap or collar above the closure, then fill the outer carton so the partitions cannot shift. For wine and spirits, a divided double-wall shipper with an inner head pad is standard; for multi-packs, the partition should extend above the bottle shoulder."],
    ["Do I need a 'Fragile' label on the outside?",
     "Yes as a handling cue, but never as a substitute for cushioning. Apply the fragile icon on the top and two side panels of the outer carton, clear of the carrier barcode and tape seams, and add 'This Side Up' arrows where orientation matters. Carriers sort by machine, so assume the label will not change how the carton is handled and design the pack to survive normal drops and stacking regardless."],
    ["How should I test a fragile pack before ordering 5,000 cartons?",
     "Run a packed-sample test programme: measure the product's critical G and drop orientation; build the cushion and run ASTM D1596 cushion-curve checks at your static stress; run ISTA 3A for parcel or ISTA 3E for unitised loads (including vibration and drop); verify empty-box strength with ASTM D642 / ISO 12048 and loaded stacking with ISO 2234 at your real duration and humidity. Pass criteria are no contact damage, no internal shift, intact seals and intact dividers after the full sequence."],
]


def build_body(prefix, esc):
    e = esc

    lead = (
        "<p class=\"lead\">Fragile items break for two reasons: the shock delivered at impact is higher "
        "than the product can absorb, or the pack allows the product to move and hit a hard surface. "
        "Protecting them in corrugated packaging means controlling both — wrap and separate every "
        "piece, suspend it in a cushion sized to its fragility, then choose an outer carton strong "
        "enough to carry the real stack load. This guide gives the workflow, material and product "
        "tables, a pack calculator and a validation checklist for B2B shipments.</p>"
    )

    short_answer = """
<div class="answer-box">
  <h2>Short answer: the six rules of fragile packing</h2>
  <ol>
    <li><strong>Classify the product by fragility first.</strong> Know its critical G (roughly 30–50 G for optics, 40–80 G for glass and ceramics, 80+ G for rugged goods), weight and weakest axis before choosing any cushion.</li>
    <li><strong>Never let two fragile surfaces touch.</strong> Wrap each item and separate units with die-cut corrugated cells or partitions so glass does not strike glass and screens do not strike cartons.</li>
    <li><strong>Suspend the item inside the carton.</strong> Leave 2–3 cm of cushion for rugged goods, 4–6 cm for glass/ceramics/electronics and 6–10 cm or a cradle for heavy precision pieces, on all six sides.</li>
    <li><strong>Check both impact and stack strength.</strong> Cushion thickness controls drop G; board ECT, flute and wall count control compression. A thick soft filler in a weak single-wall carton still fails on a pallet.</li>
    <li><strong>Silence the shake test.</strong> Fill every gap until a firm shake in three axes produces no internal movement, then H-tape the centre and both edge seams top and bottom with 48 mm tape.</li>
    <li><strong>Test a packed sample, not an empty box.</strong> Confirm cushion performance with ASTM D1596 and the full packed carton with ISTA 3A / 3E, ISO 2234 and ASTM D642 before committing production.</li>
  </ol>
</div>
"""

    why = """
<h2 id="why-break">Why fragile items break in a corrugated carton</h2>
<p>Breakage is an energy-transfer problem. A carton that survives a warehouse journey can still
destroy its contents if the cushion transmits too much deceleration or allows a hard contact. Five
distinct loads act on a real shipment:</p>
<div class="table-scroll"><table>
<thead><tr><th>Damage mechanism</th><th>What happens in transit</th><th>Design response</th></tr></thead>
<tbody>
<tr><td><strong>Drop impact</strong></td><td>Hand drops, conveyor transfers and parcel chutes deliver a short, high-acceleration pulse. Peak G rises when the stopping distance is short — a hard contact or a thin, bottomed-out cushion.</td><td>Choose a cushion thickness and material whose ASTM D1596 cushion curve stays below the product's critical G at your static stress.</td></tr>
<tr><td><strong>Internal movement</strong></td><td>The item slides, rotates or rattles until it strikes the carton wall or another item; corners, necks, screens and glass edges concentrate the force on a tiny area.</td><td>Die-cut cradles, partitions and complete void fill so the shake test shows zero movement.</td></tr>
<tr><td><strong>Vibration and resonance</strong></td><td>Long road or air legs shake unpacked parts against each other and can loosen fasteners, scuff finishes and fatigue solder joints.</td><td>Isolate the item with resilient cushioning; avoid loose hard fillers that migrate to the bottom of the carton.</td></tr>
<tr><td><strong>Stack compression and creep</strong></td><td>Palletised and containerised loads apply constant vertical force for days or weeks. Corrugated board loses compression strength under sustained load and high humidity — roughly 65% retention after 30 days, 55% after 90 days, and significantly less near 85% RH.</td><td>Use double wall board where needed and apply a stacking safety factor of 2.5–3 for parcel/road and 4 for ocean or humid storage.</td></tr>
<tr><td><strong>Puncture and edge crush</strong></td><td>Forklift corners, strap tension and neighbouring carton edges cut into the side wall, collapsing the cushion cavity onto the item.</td><td>Adequate ECT, edge support, corner boards on pallets and no straps cutting bare carton edges.</td></tr>
</tbody></table></div>
<p>Two numbers govern the design: <strong>critical G</strong> (how much shock the product tolerates)
and <strong>static stress</strong> (product weight divided by cushion bearing area). A cushion that
is too soft for a heavy item bottoms out; a cushion that is too stiff for a light, delicate item
transmits a high G pulse. That is why the same bubble wrap can work for a ceramic mug and fail for
a glass bottle of the same weight.</p>
"""

    diagram = """
<h2 id="diagram">Anatomy of a protected fragile shipment</h2>
<figure style="margin:18px 0">
<svg viewBox="0 0 680 365" width="100%" role="img" aria-label="Cross-section of a double-wall corrugated outer carton with a suspended fragile item, die-cut cradle, partitions and six-sided cushioning">
  <rect x="0" y="0" width="680" height="365" fill="#faf9f6"/>
  <text x="20" y="28" font-family="Arial,sans-serif" font-size="14" font-weight="bold" fill="#1f2937">CROSS-SECTION: SUSPENDED CUSHION + LOAD PATH</text>
  <!-- outer carton walls -->
  <rect x="60" y="48" width="560" height="238" fill="#f3e5d0" stroke="#8b5e34" stroke-width="6"/>
  <rect x="60" y="48" width="560" height="16" fill="#e6cfa9" stroke="#8b5e34" stroke-width="2"/>
  <text x="76" y="61" font-family="Arial,sans-serif" font-size="11" fill="#5c3d20">Outer corrugated carton (BC double wall, H-taped top &amp; bottom)</text>
  <!-- cushion zones six sides -->
  <rect x="72" y="70" width="536" height="30" fill="#dbeafe" stroke="#93c5fd" stroke-width="1" stroke-dasharray="4 3"/>
  <rect x="72" y="234" width="536" height="38" fill="#dbeafe" stroke="#93c5fd" stroke-width="1" stroke-dasharray="4 3"/>
  <rect x="72" y="100" width="44" height="134" fill="#dbeafe" stroke="#93c5fd" stroke-width="1" stroke-dasharray="4 3"/>
  <rect x="564" y="100" width="44" height="134" fill="#dbeafe" stroke="#93c5fd" stroke-width="1" stroke-dasharray="4 3"/>
  <!-- cradle / insert -->
  <rect x="116" y="100" width="448" height="134" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="128" y="116" font-family="Arial,sans-serif" font-size="10" fill="#92400e">Die-cut corrugated cradle &amp; dividers — load spread over a wide bearing area</text>
  <!-- fragile item 1 -->
  <path d="M150 218 L150 160 Q150 146 164 146 L184 146 L184 134 L204 134 L204 146 L222 146 Q236 146 236 160 L236 218 Z" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.5"/>
  <text x="166" y="192" font-family="Arial,sans-serif" font-size="10" fill="#075985">ITEM 1</text>
  <!-- divider -->
  <rect x="332" y="124" width="12" height="110" fill="#c2854b" stroke="#8b5e34" stroke-width="1.5"/>
  <text x="306" y="180" font-family="Arial,sans-serif" font-size="9" fill="#5c3d20">PARTITION</text>
  <!-- fragile item 2 -->
  <path d="M370 218 L370 160 Q370 146 384 146 L404 146 L404 134 L424 134 L424 146 L442 146 Q456 146 456 160 L456 218 Z" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.5"/>
  <text x="386" y="192" font-family="Arial,sans-serif" font-size="10" fill="#075985">ITEM 2</text>
  <!-- wrap layer indication -->
  <rect x="144" y="130" width="98" height="92" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 2"/>
  <rect x="364" y="130" width="98" height="92" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 2"/>
  <!-- cushion dimension -->
  <line x1="72" y1="85" x2="116" y2="85" stroke="#1d4ed8" stroke-width="1.5"/>
  <line x1="72" y1="80" x2="72" y2="90" stroke="#1d4ed8" stroke-width="1.5"/>
  <line x1="116" y1="80" x2="116" y2="90" stroke="#1d4ed8" stroke-width="1.5"/>
  <text x="74" y="76" font-family="Arial,sans-serif" font-size="10" font-weight="bold" fill="#1d4ed8">4–6 cm</text>
  <text x="210" y="290" font-family="Arial,sans-serif" font-size="11" font-weight="bold" fill="#1d4ed8">Six-sided cushion — zero movement on shake</text>
  <!-- stack load arrows -->
  <path d="M230 20 L230 44 M450 20 L450 44" stroke="#b4232c" stroke-width="3"/>
  <path d="M224 39 L230 45 L236 39 M444 39 L450 45 L456 39" fill="none" stroke="#b4232c" stroke-width="3"/>
  <text x="256" y="36" font-family="Arial,sans-serif" font-size="11" fill="#b4232c">Stack load carried by outer carton walls and flutes</text>
  <text x="20" y="335" font-family="Arial,sans-serif" font-size="11" fill="#64748b">Blue = compressible cushion &nbsp;|&nbsp; Yellow = die-cut corrugated support &nbsp;|&nbsp; Grey = individual wrap &nbsp;|&nbsp; Red = stack load path</text>
</svg>
<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">The outer carton carries stacking force; the cushion and die-cut cradle decelerate impact and keep every fragile surface separated and centred.</figcaption>
</figure>
"""

    steps = """
<h2 id="workflow">Nine-step fragile packing workflow</h2>
<ol>
  <li><strong>Characterise the product.</strong> Record weight, outside dimensions, centre of gravity and weakest axis. Estimate its critical G from supplier data or a simple drop test, and note any surfaces that must not touch tape, foam or kraft (coated glass, screens, polished metal, artwork).</li>
  <li><strong>Wrap each unit separately.</strong> Use acid-free tissue, a soft sleeve or bubble wrap matched to the finish. Close the wrap on the bottom rather than the most fragile top or exposed edge, and never tape directly onto the product.</li>
  <li><strong>Build an individual cell or cradle.</strong> For bottles, jars and cylindrical parts, add a corrugated partition that rises above the shoulder or neck. For flat panels and screens, use edge guards plus a die-cut corrugated frame so no stack load lands on the glass face. For irregular shapes, use a fitted die-cut corrugated cradle or moulded-pulp tray.</li>
  <li><strong>Set the cushion thickness.</strong> Start with 2–3 cm per side for rugged items, 4–6 cm for glass, ceramics, lit screens and electronics, and 6–10 cm or a suspended pad for heavy precision goods. Verify against a cushion curve at your static stress rather than guessing from thickness alone.</li>
  <li><strong>Size the outer carton around the cushion.</strong> Internal dimensions = item envelope + two times the cushion thickness on each axis. Avoid oversizing: excess empty volume increases freight and lets loose fill migrate. Keep fragile items in a single layer with dividers wherever possible; if two layers are unavoidable, add a full corrugated separator sheet and put the heavier units at the bottom.</li>
  <li><strong>Fill all six sides and lock the pack.</strong> Add cushion pads below and above, then fill sides and ends until a firm shake in three axes produces no movement. Do not leave a hard gap at the top, which is where drops and stack loads enter first.</li>
  <li><strong>H-tape the outer carton.</strong> Seal the centre seam plus both edge seams on top and bottom using at least 48 mm tape; water-activated kraft tape offers a stiffer, tamper-evident seam for export cartons. One centre strip splits on edge drops.</li>
  <li><strong>Mark and label only the outer carton.</strong> Place the carrier barcode flat on the top face, clear of seams and tape. Put the fragile and This-Side-Up icons on the top and two sides, away from the barcode. Keep packing slips and care cards outside the product wrap and inside the outer carton.</li>
  <li><strong>Control the pallet and route.</strong> Align cartons so the strongest top panel carries the load, use corner boards and stretch wrap to stabilise the unit load without crushing the walls, avoid overhanging edges, and specify humidity protection or desiccants for ocean routes.</li>
</ol>
"""

    matrix_rows = [
        ["Glass bottles, wine, spirits, jars", "40–80 G", "4–6 cm + full-height partition", "BC double wall, 44–48 ECT", "Base pad + neck/shoulder collar; no glass-to-glass contact"],
        ["Ceramics, tableware, tiles", "40–80 G", "4–6 cm, die-cut cradle or cell grid", "C flute 44 ECT or BC double wall", "Edge-on stacking for plates; corrugated separator between pieces"],
        ["Consumer electronics, screens", "50–90 G", "4–6 cm + edge guards + anti-static wrap", "BC double wall, 44–48 ECT", "Keep load off glass face; control ESD and moisture with barrier bag"],
        ["Cosmetics glass, perfumery", "40–80 G", "3–5 cm + fitted insert tray", "B/C flute 32–44 ECT (retail); BC for master", "Prevent cap scuff and leakage; stand upright with head pad"],
        ["Lighting, lampshades, fixtures", "50–90 G", "5–8 cm or suspended corrugated pad", "BC double wall, 48 ECT", "Support shade rim separately; protect protruding arms"],
        ["Small appliances, metal goods", "80–120 G", "2–4 cm + moulded-pulp end caps", "C flute 32–44 ECT; double wall for stack", "Foam-in-place or pulp end caps for heavy corners"],
        ["Frames, mirrors, flat glass", "40–80 G", "Edge-on cradle + 4–6 cm face cushion", "BC double wall, 48 ECT", "Never lay flat under stack; mark This Side Up on two sides"],
        ["Precision instruments, optics", "30–50 G", "6–10 cm or full suspension cradle", "BC double wall, 48–61 ECT", "Cushion-curve test mandatory; consider shockwatch indicators"],
    ]
    matrix = """
<h2 id="product-matrix">Starting specifications by product type</h2>
<p>Critical G values and cushion thicknesses below are practical starting ranges for specification
discussions, not substitutes for testing your own product. Stack grades assume a packed sample
verified at the intended stack height and route.</p>
<div class="table-scroll"><table>
<thead><tr><th>Product category</th><th>Typical critical G</th><th>Cushion starting point</th><th>Starting outer board</th><th>Critical detail</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % (e(a), e(b), e(c), e(d), e(f)) for a, b, c, d, f in matrix_rows
    )

    material_rows = [
        ["Die-cut corrugated cradles &amp; partitions", "Fitted cells, bottle grids, suspension pads", "Highest repeatability, spreads load, paper-recyclable, fast on a packing line", "Tooling cost; needs accurate product tolerances"],
        ["Honeycomb kraft paper", "Wrapping, layer pads, void fill", "Recyclable, good compression cushion, conforms to irregular shapes", "More compaction under long humid stacks than corrugated inserts"],
        ["Moulded pulp trays", "Bottle necks, electronics ends, appliance corners", "Fitted shock absorption, curbside-recyclable in many markets", "Mould tooling; moisture barrier needed in high humidity"],
        ["Bubble wrap / air pillows", "Item wrap, corner cushion, void fill", "Clean, light, consistent thickness, good for mixed SKUs", "Plastic waste and customer recycling pressure; air pillows do not carry stack load"],
        ["EPE / EVA foam and foam-in-place", "High-value optics, instruments, heavy corners", "Excellent energy absorption over a wide G range", "Poor recyclability; higher material and labour cost"],
        ["Water-activated kraft tape", "Outer carton H-seal", "Stiffer seam, tamper-evident, reinforces recycled board", "Needs a tape dispenser and controlled moisture application"],
    ]
    materials = """
<h2 id="materials">Choosing cushioning and sealing materials</h2>
<div class="table-scroll"><table>
<thead><tr><th>Material</th><th>Best use</th><th>Strength</th><th>Trade-off</th></tr></thead>
<tbody>%s</tbody></table></div>
<p>For a repeat B2B programme, paper-based engineered cushioning (die-cut corrugated cradles,
partitions and honeycomb pads) usually lowers both damage rate and packing labour while meeting
retailer recyclability requirements. Reserve foam for products whose fragility cannot be met with
paper solutions, and use bubble or air pillows where SKU variety makes fixed tooling impractical.
For palletised tiers and base sheets, see our
<a href="%sresources/corrugated-pads-layer-pads">corrugated pads and layer pad guide</a>.</p>
""" % ("".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (a, b, c, d)
        for a, b, c, d in material_rows
    ), prefix)

    calculator = """
<h2 id="fragile-calculator">Fragile pack calculator</h2>
<p>Enter one item's dimensions, weight and fragility class. The tool estimates a starting cushion
thickness by material, sizes the outer carton for a single-layer divided pack, computes volumetric
and chargeable weight, and screens candidate boards against the bottom-box stack load using the
McKee relationship with a route safety factor. It also produces a copy-ready packing brief.</p>
<div class="calc">
  <div class="form-grid">
    <label>Item length (cm)<input id="fpk-l" type="number" min="3" max="150" step="0.5" value="24"></label>
    <label>Item width (cm)<input id="fpk-w" type="number" min="3" max="120" step="0.5" value="12"></label>
    <label>Item height (cm)<input id="fpk-h" type="number" min="3" max="120" step="0.5" value="30"></label>
    <label>Weight per item (kg)<input id="fpk-kg" type="number" min="0.05" max="80" step="0.1" value="1.4"></label>
    <label>Items per outer carton<select id="fpk-qty"><option value="1">1</option><option value="2">2</option><option value="3">3</option><option value="4" selected>4</option><option value="6">6</option></select></label>
    <label>Fragility class<select id="fpk-frag"><option value="high">High — 30–50 G (optics, precision)</option><option value="med" selected>Medium — 40–80 G (glass, ceramics, screens)</option><option value="low">Low — 80–120 G (rugged goods)</option></select></label>
    <label>Cushion material<select id="fpk-mat"><option value="corrugated">Die-cut corrugated cradle / partitions</option><option value="honeycomb">Honeycomb kraft paper</option><option value="bubble" selected>Bubble wrap / air cushion</option><option value="pulp">Moulded pulp tray</option><option value="foam">EPE / EVA foam</option></select></label>
    <label>Shipping route<select id="fpk-route"><option value="parcel" selected>Parcel / courier</option><option value="road">Road / warehouse</option><option value="sea">Ocean / humid storage</option></select></label>
    <label>Planned stack height (boxes)<input id="fpk-stack" type="number" min="1" max="15" step="1" value="5"></label>
  </div>
  <div class="calc-actions">
    <button class="btn btn-primary" type="button" onclick="corrulineFragilePackCalc()">Calculate fragile pack</button>
    <button class="btn btn-ghost" type="button" onclick="corrulineFragilePackCopy()">Copy packing brief</button>
  </div>
  <div id="fpk-out" class="calc-out"></div>
  <p class="disclaimer" style="margin-top:10px">Cushion thickness is a starting estimate: base 2.5 cm (low), 4.0 cm (medium), 6.0 cm (high) multiplied by a material factor, rounded up to 0.5 cm. Confirm with an ASTM D1596 cushion curve at your static stress (item weight / bearing area) so peak G stays below the product's critical G. Board screening uses BCT &asymp; 5.19 &times; ECT &times; &radic;(Z &times; t) with ECT in lb/in, Z and t in inches, converted to kgf, plus a route safety factor (parcel 2.5, road 3.0, ocean 4.0). Volumetric weight uses L &times; W &times; H(cm) / 5000 for parcel and / 8000 for road. Validate on a physical packed sample before production.</p>
</div>
<script>
var CORRULINE_FPK_BOARDS = [
  {name:'B flute single wall, 32 ECT', ect:32, t:0.28, wall:1, cost:1.00},
  {name:'C flute single wall, 32 ECT', ect:32, t:0.38, wall:1, cost:1.08},
  {name:'C flute single wall, 44 ECT', ect:44, t:0.40, wall:1, cost:1.28},
  {name:'EB double wall, 42 ECT', ect:42, t:0.42, wall:2, cost:1.35},
  {name:'BC double wall, 48 ECT', ect:48, t:0.65, wall:2, cost:1.65},
  {name:'BC double wall, 61 ECT', ect:61, t:0.70, wall:2, cost:1.85}
];
var CORRULINE_FPK_MAT = {
  corrugated:{label:'Die-cut corrugated cradle / partitions', factor:1.00, barrier:'corrugated cell grid + base and top pads'},
  honeycomb:{label:'Honeycomb kraft paper', factor:1.10, barrier:'honeycomb wrap + layer pads + partitions'},
  bubble:{label:'Bubble wrap / air cushion', factor:1.15, barrier:'individual bubble sleeve + air or kraft void fill'},
  pulp:{label:'Moulded pulp tray', factor:1.00, barrier:'moulded pulp end/body tray + top pad'},
  foam:{label:'EPE / EVA foam', factor:0.85, barrier:'individual foam sleeve + corner pads'}
};
var CORRULINE_FPK_BRIEF = '';
function corrulineFragilePackCalc(){
  var il=parseFloat(document.getElementById('fpk-l').value)||24,
      iw=parseFloat(document.getElementById('fpk-w').value)||12,
      ih=parseFloat(document.getElementById('fpk-h').value)||30,
      kg=parseFloat(document.getElementById('fpk-kg').value)||1.4,
      qty=parseInt(document.getElementById('fpk-qty').value,10)||1,
      frag=document.getElementById('fpk-frag').value,
      mat=document.getElementById('fpk-mat').value,
      route=document.getElementById('fpk-route').value,
      st=parseInt(document.getElementById('fpk-stack').value,10)||5;
  var base=frag==='high'?6.0:(frag==='med'?4.0:2.5);
  var pad=Math.ceil(base*CORRULINE_FPK_MAT[mat].factor*2)/2;
  var gap=0.5; /* clearance inside each cell */
  var cols=Math.ceil(Math.sqrt(qty)), rows=Math.ceil(qty/cols);
  var L=Math.ceil(cols*(il+2*gap)+2*pad);
  var W=Math.ceil(rows*(iw+2*gap)+2*pad);
  var H=Math.ceil(ih+2*pad);
  var totalKg=qty*(kg+0.12*pad);
  var sf=route==='parcel'?2.5:(route==='road'?3.0:4.0);
  var div=route==='road'?8000:5000;
  var vol=(L*W*H)/div, bill=Math.max(totalKg,vol);
  var need=totalKg*Math.max(st-1,1);
  var Z=2*(L+W)/2.54;
  var rowsHtml='', pick=null, minWall=(frag==='high'||qty>=4||route==='sea')?2:1;
  CORRULINE_FPK_BOARDS.forEach(function(b){
    if(b.wall<minWall)return;
    var tIn=b.t/2.54;
    var bct=5.19*b.ect*Math.sqrt(Z*tIn)*0.453592;
    var allow=bct/sf, ratio=allow/need;
    var verdict=ratio>=1.2?'PASS':(ratio>=0.95?'MARGINAL':'UNDERSIZED');
    var col=ratio>=1.2?'#1f7a4c':(ratio>=0.95?'#b57a1e':'#b4232c');
    if(!pick && ratio>=1.2)pick=b;
    rowsHtml+='<tr><td>'+b.name+'</td><td>'+bct.toFixed(0)+' kgf</td><td>'+allow.toFixed(0)+' kg</td>'+
      '<td style="color:'+col+';font-weight:700">'+verdict+'</td><td>'+b.cost.toFixed(2)+'x</td></tr>';
  });
  if(!pick)pick=CORRULINE_FPK_BOARDS[CORRULINE_FPK_BOARDS.length-1];
  var pickT=pick.t/2.54;
  var pickBct=5.19*pick.ect*Math.sqrt(Z*pickT)*0.453592;
  var outL=L+2*pick.t, outW=W+2*pick.t, outH=H+2*pick.t;
  var staticKpa=(kg*9.81)/((il*iw)/10000)/1000;
  var brief='Fragile item '+il+' x '+iw+' x '+ih+' cm, '+kg.toFixed(2)+' kg, '+qty+' units per carton; '+
    'fragility '+(frag==='high'?'30-50 G':(frag==='med'?'40-80 G':'80-120 G'))+'; '+
    'outer carton internal '+L+' x '+W+' x '+H+' cm, external approx. '+outL.toFixed(1)+' x '+
    outW.toFixed(1)+' x '+outH.toFixed(1)+' cm; '+CORRULINE_FPK_MAT[mat].label+' with '+
    pad.toFixed(1)+' cm cushion on all 6 sides; '+(cols*rows)+' divided cells in a single layer; '+
    pick.name+'; filled weight '+totalKg.toFixed(2)+' kg; volumetric '+vol.toFixed(2)+' kg @'+div+
    '; '+st+'-high stack, SF '+sf+'; 48 mm H-taping top and bottom; Fragile + This Side Up on top and two sides; '+
    'validate via ASTM D1596 cushion curve + ISTA 3A/3E packed-sample test.';
  CORRULINE_FPK_BRIEF=brief;
  var html='<h3>Recommended outer carton: '+L+' x '+W+' x '+H+' cm internal</h3>'+
    '<p><strong>Board:</strong> '+pick.name+' &nbsp;|&nbsp; <strong>Estimated external:</strong> '+
    outL.toFixed(1)+' x '+outW.toFixed(1)+' x '+outH.toFixed(1)+' cm<br>'+
    '<strong>Cushion:</strong> '+pad.toFixed(1)+' cm per side ('+CORRULINE_FPK_MAT[mat].label+
    ') &nbsp;|&nbsp; <strong>Layout:</strong> '+cols+' x '+rows+' = '+(cols*rows)+' divided cells, single layer<br>'+
    '<strong>Approx. static stress per item:</strong> '+staticKpa.toFixed(1)+' kPa (use on the ASTM D1596 cushion curve)<br>'+
    '<strong>Filled weight:</strong> '+totalKg.toFixed(2)+' kg &nbsp;|&nbsp; '+
    '<strong>Volumetric weight:</strong> '+vol.toFixed(2)+' kg @'+div+' &nbsp;|&nbsp; '+
    '<strong>Chargeable weight:</strong> '+bill.toFixed(2)+' kg<br>'+
    '<strong>Stack check:</strong> '+st+' boxes high, needed bottom load '+need.toFixed(1)+' kg, '+
    pick.name+' BCT '+pickBct.toFixed(0)+' kgf / allowable '+(pickBct/sf).toFixed(0)+' kg at SF '+sf+'</p>'+
    '<div class="table-scroll"><table><thead><tr><th>Candidate board</th><th>BCT (kgf)</th><th>Allowable bottom load</th><th>Stack check</th><th>Relative board cost</th></tr></thead><tbody>'+
    rowsHtml+'</tbody></table></div>'+
    '<p style="margin:12px 0 0"><strong>Packing checklist:</strong> '+CORRULINE_FPK_MAT[mat].barrier+
    '; '+pad.toFixed(1)+' cm cushion on all six sides; rigid dividers between every unit; '+
    'shake test with zero movement; 48 mm H-taping top and bottom; carrier label flat on top face; '+
    'Fragile and This Side Up icons on top and two sides.</p>';
  document.getElementById('fpk-out').innerHTML=html;
}
function corrulineFragilePackCopy(){
  if(!navigator.clipboard||!CORRULINE_FPK_BRIEF)return;
  navigator.clipboard.writeText(CORRULINE_FPK_BRIEF);
}
corrulineFragilePackCalc();
</script>
"""

    mistakes = """
<h2 id="mistakes">Eight mistakes that cause fragile-item claims</h2>
<ul>
  <li><strong>Using a 'Fragile' label instead of cushioning.</strong> Automated sortation does not read handling icons as a design requirement; the pack itself must survive normal drops.</li>
  <li><strong>Letting items touch each other.</strong> Glass against glass, or a screen against a hard divider, turns one impact into a chain reaction. Separate every unit.</li>
  <li><strong>Overboxing with token loose fill.</strong> A large carton with a handful of paper lets the item accelerate and bottom out the thin cushion at the far wall, while inflating volumetric weight.</li>
  <li><strong>Choosing cushion thickness by feel only.</strong> A cushion that is too stiff transmits high G to a light item; one that is too soft bottoms out under a heavy item. Use the cushion curve at your static stress.</li>
  <li><strong>Confusing void fill with structural support.</strong> Air pillows and loose paper occupy space but do not carry pallet stack load. Vertical load must be borne by the outer carton walls and fitted corrugated supports.</li>
  <li><strong>Single centre strip of tape.</strong> Edge and corner drops split an untaped side seam; H-tape centre plus both edges top and bottom.</li>
  <li><strong>Stacking flat panels or bottles on their weakest axis.</strong> Plates, mirrors and screens belong edge-on in a cradle; bottles need full-height dividers and head pads.</li>
  <li><strong>Specifying an empty-box number for a pallet programme.</strong> Humidity, creep and dynamic handling reduce real stack capacity; apply the safety factor and test a packed sample at real duration.</li>
</ul>
"""

    validate = """
<h2 id="validate">Pre-shipment validation and RFQ template</h2>
<p>Fragile packaging cannot be signed off on a drawing alone. Run this sequence on a physical packed
sample before releasing a production order:</p>
<ol>
  <li><strong>Product fragility baseline.</strong> Determine critical G and the weakest orientation by progressive drop testing of the bare product, or request the supplier's shock specification.</li>
  <li><strong>Cushion curve check (ASTM D1596).</strong> Test candidate cushion materials and thicknesses at your actual static stress, and select the combination whose peak G stays below critical G across the expected drop-height range.</li>
  <li><strong>Packed distribution simulation.</strong> Run ISTA 3A for parcel shipments or ISTA 3E for unitised loads; these sequences include vibration, shock and drops on the packed carton.</li>
  <li><strong>Carton strength and stacking.</strong> Verify top-to-bottom compression with ASTM D642 / ISO 12048 and loaded stacking with ISO 2234 at your real stack height, duration and humidity. Check that dividers and cushions do not deform permanently.</li>
  <li><strong>Line and route trial.</strong> Pack a pilot batch on the real line, then ship a tracked live batch through the actual carrier and route before scaling to container volume.</li>
</ol>
<div class="note">
<p style="margin:0 0 8px"><strong>Copy-paste RFQ specification for fragile goods</strong></p>
<p style="margin:0;font-family:monospace;font-size:13px;white-space:pre-wrap">Product: fragile corrugated shipping pack for ___
Item size: ___ x ___ x ___ cm; weight ___ kg; critical G ___ (or test target)
Units per outer carton: ___; layout: single layer with dividers / cradle
Outer carton internal size: ___ x ___ x ___ cm (cushion ___ cm per side)
Board: ___ flute, ___ wall, target ECT ___ lb/in (___ kN/m)
Cushioning: ___ (die-cut corrugated / honeycomb / pulp / bubble / foam)
Inner support: individual wrap + full-height partitions + top and base pads
Filled weight: ___ kg; stack height: ___ boxes; route: parcel / road / ocean
Sealing: 48 mm water-activated or BOPP H-taping top and bottom
Marking: carrier label on top face; Fragile + This Side Up on top and 2 sides
Required validation: ASTM D1596 cushion curve + ISTA 3A/3E + ISO 2234 / ASTM D642
MOQ: 5,000 units per design; target landed cost per shipped unit: ___</p>
</div>
<p>For related specifications, see our <a href="%sresources/how-to-choose-the-right-flute">flute
selection guide</a>, <a href="%sresources/single-vs-double-wall-weight-capacity">single vs double
wall capacity guide</a>, <a href="%sresources/how-much-weight-can-a-corrugated-box-hold">weight
capacity guide</a>, <a href="%sresources/measure-corrugated-box">measurement guide</a> and
<a href="%sresources/how-to-ship-candles-case-pack">How to Ship Candles: Test a Case Pack for Glass Jars</a>. Ready
to specify a protective pack for your product? Send the filled brief on our
<a href="%squote.html?source=how-to-pack-fragile-items-in-corrugated-boxes">quote request page</a>.</p>
""" % (prefix, prefix, prefix, prefix, prefix, prefix)

    faq_html = '<h2>FAQ</h2><div class="faq">%s</div>' % "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + short_answer + why + diagram + steps + matrix + materials
            + calculator + mistakes + validate + faq_html)
