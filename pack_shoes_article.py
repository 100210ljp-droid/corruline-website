# -*- coding: utf-8 -*-
"""Content and HTML builder for 'How to Pack Shoes for Shipping Without Crushing the Box'.

Practical packing guide for footwear brands, e-commerce sellers and warehouse
teams: why shoeboxes crush, a step-by-step packing workflow, outer-carton
sizing and cushioning tables, a shipping pack calculator, and a validation
checklist. Planning figures are industry ranges; final specification is
confirmed on a physical packed sample per order.
"""

FAQ = [
    ["Can I ship shoes in just the shoebox?",
     "It is not recommended. A retail shoebox is designed for shelf display, not for parcel impact, belt sorting or warehouse stacking. Without an outer carton, corners collapse, lids pop open, tape and labels damage the printed surface, and most marketplaces require an outer shipping package. For premium or collectible pairs, a dented or labelled shoebox is treated as damage even when the shoes are undamaged."],
    ["How much bigger should the outer box be than the shoebox?",
     "Leave roughly 1.5–5 cm (0.5–2 in) of cushioning space on each side; 2–3 cm is the usual practical target for a single pair. Tighter than that and corner impacts transfer straight into the shoebox; much larger and the shoebox shifts in transit while volumetric weight rises. Fill every remaining gap so the shoebox cannot move when the carton is shaken."],
    ["What actually stops a shoebox from crushing?",
     "Four things working together: paper or toe forms inside the shoes so the toe box and heel do not collapse, tissue or dust bags around each shoe, a correctly sized outer corrugated carton with enough ECT and wall count for the stack, and void fill that holds the shoebox centred so vertical load lands on the outer carton walls rather than on a shifting corner."],
    ["Should I put the shipping label directly on the shoebox?",
     "No. Apply the carrier label only to the top face of the outer carton, clear of tape and seams, and keep the barcode flat and scannable. Put the packing slip and insert cards between the shoebox and the outer carton rather than inside the shoebox. Scan the shoebox end label before packing to avoid mixing half sizes such as 9 and 9.5."],
    ["How do I keep sneaker toe boxes from creasing in transit?",
     "Roll acid-free tissue or paper toe forms into the toe and heel until light pressure does not collapse them, without stretching the upper. Wrap each shoe separately, tuck laces inside, and place the pair heel-to-toe in the shoebox so the shoes do not press against each other. For leather or suede, use smooth tissue rather than coarse kraft paper against the upper."],
    ["What board grade should the outer shoe carton use?",
     "For a single light pair in parcel delivery, a B or C flute single wall 32 ECT carton with 2–3 cm cushioning is a common starting point. For boots, two or more pairs, long storage or humid sea freight, move to BC double wall 44–48 ECT and verify the bottom-box stack load with a safety factor of 3–4. Board grade alone cannot compensate for an oversized, underfilled carton."],
    ["Does a bigger outer box really cost more to ship?",
     "Yes, because carriers bill the greater of actual weight and volumetric weight. For express and air parcels the common divisor is L x W x H in cm / 5000 (or / 6000 for some carriers), and for road freight / 8000. A standard 13 x 8 x 5 in shoebox in a 16 x 12 x 8 in outer carton bills for roughly 5.0 kg volumetrically, while a snug 14 x 10 x 6 in carton bills for about 3.4 kg — a third less chargeable weight with the same corner protection."],
    ["How do I verify that my shoe pack survives transit?",
     "Run four checks on a packed sample: a shake test (no internal movement), a corner and edge drop test on the filled carton, a top-to-bottom compression test (ASTM D642 / ISO 12048) or static stack test (ISO 2234) at your real stack height and duration, and a route trial such as ISTA 3A for parcel shipments. Pass criteria are square shoebox corners, no creased toe boxes, an intact outer seal and an unscuffed lid."],
]


def build_body(prefix, esc):
    e = esc

    lead = (
        "<p class=\"lead\">A shoebox is built for the shelf, not for the parcel network. The reliable way "
        "to ship shoes without a crushed box is to support the shoe cavity, put the shoebox in a "
        "correctly sized outer corrugated carton, fill the gaps so nothing shifts, and seal and label "
        "only the outer carton. This guide gives the exact workflow, sizing tables and a calculator "
        "that turns your shoebox dimensions into a ready-to-order outer carton spec.</p>"
    )

    short_answer = """
<div class="answer-box">
  <h2>Short answer: the five rules that prevent crushing</h2>
  <ol>
    <li><strong>Support the shoes first.</strong> Stuff the toe and heel with acid-free tissue or paper toe forms and wrap each shoe separately so the shoes hold the shoebox shape from inside.</li>
    <li><strong>Never ship the retail shoebox bare.</strong> Put it inside an outer corrugated carton with roughly 1.5–5 cm (2–3 cm typical) of cushioning space on each side.</li>
    <li><strong>Fill every void.</strong> Use kraft paper, honeycomb paper, air pillows or a fitted corrugated insert until a firm shake produces no movement.</li>
    <li><strong>Seal the outer carton with H-taping</strong> — centre seam plus both edge seams, top and bottom — and keep all tape and labels off the shoebox.</li>
    <li><strong>Match board grade to the real load.</strong> Start with B/C flute 32 ECT for one light pair; step up to BC double wall 44–48 ECT for boots, multi-pair packs or long humid stacks.</li>
  </ol>
</div>
"""

    why = """
<h2 id="why-crush">Why shoeboxes get crushed in transit</h2>
<p>Crush damage is rarely caused by one dramatic event. It is the combination of four loads that a
retail folding carton was never engineered to carry:</p>
<div class="table-scroll"><table>
<thead><tr><th>Damage mechanism</th><th>What happens</th><th>How to stop it</th></tr></thead>
<tbody>
<tr><td><strong>Point loads</strong></td><td>A corner or a stacked carton edge concentrates force on a small area of the lid, denting the top panel and creasing the shoe toe underneath.</td><td>Outer corrugated carton with adequate ECT, plus an even layer of void fill above and below the shoebox.</td></tr>
<tr><td><strong>Internal shifting</strong></td><td>An oversized, loosely filled carton lets the shoebox slide and hit the wall repeatedly on conveyors and during braking; corners take the impact.</td><td>Keep cushioning to 1.5–5 cm per side and fill all voids until the shake test passes.</td></tr>
<tr><td><strong>Stack creep and humidity</strong></td><td>Corrugated board loses compression strength under constant load and high relative humidity — published figures suggest around 65% retention after 30 days, 55% after 90 days, and 35–50% lower compression near 85% RH.</td><td>Use a stacking safety factor of 2–3 for road distribution and 3–4 for humid sea storage; add moisture-resistant liners or desiccants where needed.</td></tr>
<tr><td><strong>Tape and label damage</strong></td><td>Carrier tape tears printed board when removed; a barcode stuck on the shoebox makes the retail box unsaleable even if it is not dented.</td><td>Label and tape only the outer carton; place the packing slip between the two boxes.</td></tr>
</tbody></table></div>
<p>The key principle is <strong>load path</strong>: vertical stack force should travel through the outer
carton's side walls and flutes, not through the thin folding carton inside. The shoebox should be
centred and suspended in a small, well-filled cavity.</p>
"""

    diagram = """
<h2 id="diagram">Anatomy of a crush-proof shoe shipment</h2>
<figure style="margin:18px 0">
<svg viewBox="0 0 680 330" width="100%" role="img" aria-label="Cross-section of an outer corrugated carton containing a shoebox, tissue-filled shoes and cushioning gaps">
  <rect x="0" y="0" width="680" height="330" fill="#faf9f6"/>
  <text x="20" y="28" font-family="Arial,sans-serif" font-size="14" font-weight="bold" fill="#1f2937">CROSS-SECTION: LOAD PATH THROUGH THE OUTER CARTON</text>
  <!-- outer carton -->
  <rect x="70" y="52" width="540" height="212" fill="#f3e5d0" stroke="#8b5e34" stroke-width="5"/>
  <rect x="70" y="52" width="540" height="18" fill="#e6cfa9" stroke="#8b5e34" stroke-width="2"/>
  <text x="86" y="66" font-family="Arial,sans-serif" font-size="11" fill="#5c3d20">Outer corrugated carton (H-taped, label on top only)</text>
  <!-- void fill zones -->
  <rect x="84" y="76" width="512" height="18" fill="#dbeafe" stroke="#93c5fd" stroke-width="1" stroke-dasharray="4 3"/>
  <rect x="84" y="222" width="512" height="18" fill="#dbeafe" stroke="#93c5fd" stroke-width="1" stroke-dasharray="4 3"/>
  <rect x="84" y="94" width="36" height="128" fill="#dbeafe" stroke="#93c5fd" stroke-width="1" stroke-dasharray="4 3"/>
  <rect x="560" y="94" width="36" height="128" fill="#dbeafe" stroke="#93c5fd" stroke-width="1" stroke-dasharray="4 3"/>
  <!-- shoebox -->
  <rect x="120" y="94" width="440" height="128" fill="#ffffff" stroke="#b45309" stroke-width="3"/>
  <rect x="120" y="94" width="440" height="16" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="134" y="106" font-family="Arial,sans-serif" font-size="10" fill="#92400e">Retail shoebox — unlabelled, tape-free, lid seated</text>
  <!-- shoes inside -->
  <path d="M150 196 Q155 150 205 148 L248 148 Q262 148 265 164 L315 176 Q330 180 330 196 Z" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>
  <path d="M530 196 Q525 150 475 148 L432 148 Q418 148 415 164 L365 176 Q350 180 350 196 Z" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>
  <circle cx="180" cy="172" r="12" fill="#fef9c3" stroke="#ca8a04" stroke-width="1.5"/>
  <circle cx="500" cy="172" r="12" fill="#fef9c3" stroke="#ca8a04" stroke-width="1.5"/>
  <text x="160" y="176" font-family="Arial,sans-serif" font-size="9" fill="#713f12">TOE</text>
  <text x="490" y="176" font-family="Arial,sans-serif" font-size="9" fill="#713f12">TOE</text>
  <text x="255" y="136" font-family="Arial,sans-serif" font-size="11" fill="#334155">Tissue / paper toe forms + individual wrap</text>
  <!-- dimension callouts -->
  <line x1="84" y1="85" x2="120" y2="85" stroke="#1d4ed8" stroke-width="1.5"/>
  <line x1="84" y1="80" x2="84" y2="90" stroke="#1d4ed8" stroke-width="1.5"/>
  <line x1="120" y1="80" x2="120" y2="90" stroke="#1d4ed8" stroke-width="1.5"/>
  <text x="84" y="75" font-family="Arial,sans-serif" font-size="10" font-weight="bold" fill="#1d4ed8">2–3 cm</text>
  <line x1="84" y1="246" x2="596" y2="246" stroke="#1d4ed8" stroke-width="1.5"/>
  <text x="290" y="262" font-family="Arial,sans-serif" font-size="11" font-weight="bold" fill="#1d4ed8">Void fill on all 6 sides — no movement on shake</text>
  <!-- load arrows -->
  <path d="M250 30 L250 48 M430 30 L430 48" stroke="#b4232c" stroke-width="3"/>
  <path d="M244 43 L250 49 L256 43 M424 43 L430 49 L436 43" fill="none" stroke="#b4232c" stroke-width="3"/>
  <text x="278" y="42" font-family="Arial,sans-serif" font-size="11" fill="#b4232c">Stack load carried by outer carton walls</text>
  <text x="20" y="305" font-family="Arial,sans-serif" font-size="11" fill="#64748b">Blue = cushioning gap &nbsp;|&nbsp; Yellow = internal shoe support &nbsp;|&nbsp; Red = vertical load path</text>
</svg>
<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">The outer carton carries the vertical load; cushioning suspends the retail shoebox, and internal paper forms stop the shoe toe and heel from collapsing.</figcaption>
</figure>
"""

    steps = """
<h2 id="steps">Eight-step packing workflow</h2>
<ol>
  <li><strong>Check and photograph the pair.</strong> Confirm size, colour and left/right match, clean off loose grit, and take a photo before packing for return or claim records. If the retail shoebox is already damp or collapsed, replace it with a rigid or reinforced corrugated shoe box.</li>
  <li><strong>Stuff the shoes to hold their shape.</strong> Roll acid-free tissue or paper toe forms into the toe and heel until light pressure does not collapse them, without stretching the upper. Leave shoe trees in place if supplied; separate metal buckles with tissue.</li>
  <li><strong>Wrap each shoe separately.</strong> Use smooth tissue or a dust bag on leather, suede, knit and white uppers; tuck laces inside so they do not press against the lid or scuff the upper.</li>
  <li><strong>Seat the pair in the shoebox.</strong> Place shoes heel-to-toe so they do not press into each other, keep any original divider or tissue layer, and close the lid squarely. If the lid bulges, remove some stuffing rather than forcing it shut. Fix spare laces or accessories in a corner bag; do not tape the shoebox or put a shipping label on it.</li>
  <li><strong>Choose the outer carton from the shoebox, not from habit.</strong> Measure the closed shoebox and pick an outer carton about 2–3 cm larger per side (1.5–5 cm acceptable). Use the sizing table below or the calculator to check board grade and volumetric weight before ordering cartons in bulk.</li>
  <li><strong>Centre and fill the void.</strong> Add a base layer of kraft or honeycomb paper, place the shoebox flat with the end label facing up, and fill all side, end and top gaps. For two pairs, put a corrugated sheet between shoeboxes and stack lids the same way; put heavier boots at the bottom.</li>
  <li><strong>Seal with H-taping.</strong> Tape the centre seam plus both edge seams on top and bottom with at least 48 mm tape. One strip down the middle is not enough for a parcel that will be dropped on its edges.</li>
  <li><strong>Label the outer carton only.</strong> Apply the carrier label flat on the top face, clear of tape and seams. Place the packing slip and care card between the shoebox and the outer carton, never inside the shoebox.</li>
</ol>
"""

    size_rows = [
        ["Kids / small", "23 × 15 × 9", "28 × 20 × 14", "2.5", "B flute, 32 ECT", "0.63", "Single light pair, parcel"],
        ["Women's flats / sneakers", "32 × 20 × 12", "37 × 25 × 17", "2.5", "B/C flute, 32 ECT", "1.57", "Most DTC e-commerce pairs"],
        ["Men's sneakers / low-top", "35 × 24 × 13", "40 × 29 × 18", "2.5", "C flute, 32 ECT", "2.09", "Standard adult overbox"],
        ["High-top / boots", "38 × 27 × 16", "43 × 32 × 21", "2.5", "C flute, 44 ECT", "2.89", "Taller cavity needs stack margin"],
        ["Two pairs (same size)", "35 × 24 × 13 each", "40 × 29 × 31", "2.5", "BC double wall, 44–48 ECT", "3.59", "Stack lids same way + divider sheet"],
        ["Heavy work boots / export", "40 × 30 × 18", "46 × 36 × 23", "3", "BC double wall, 48 ECT", "3.81", "Long or humid storage route"],
    ]
    size_table = """
<h2 id="outer-size">Outer carton sizing and board grade quick table</h2>
<p>Dimensions are internal centimetres (L × W × H). Volumetric weight uses the common express/air
divisor of 5,000; road freight often uses 8,000. The buffer column is the cushioning space added
on <em>each side</em> of the shoebox. These are starting points — confirm on a packed sample.</p>
<div class="table-scroll"><table>
<thead><tr><th>Shoe category</th><th>Typical shoebox (cm)</th><th>Outer carton internal (cm)</th><th>Buffer / side</th><th>Starting board</th><th>Vol. weight @5000</th><th>Notes</th></tr></thead>
<tbody>%s</tbody></table></div>
<p class="disclaimer">Volumetric weight example: a 13 × 8 × 5 in (33 × 20.3 × 12.7 cm) shoebox in a 16 × 12 × 8 in (40.6 × 30.5 × 20.3 cm) outer carton bills at about 5.0 kg @5000; dropping to a snug 14 × 10 × 6 in (35.6 × 25.4 × 15.2 cm) outer carton reduces it to about 3.4 kg with 0.5–1 in cushioning per side.</p>
""" % "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s cm</td><td>%s</td><td>%s kg</td><td>%s</td></tr>'
        % (e(a), e(b), e(c), e(d), e(f), e(g), e(h))
        for a, b, c, d, f, g, h in size_rows
    )

    type_rows = [
        ["Athletic / mesh sneakers", "Smooth acid-free tissue in toe and heel; tuck laces", "Coarse kraft paper can abrade knit; avoid overstuffing the mesh upper"],
        ["Leather dress shoes", "Acid-free tissue around upper; paper forms in toe; separate buckles", "Direct bubble wrap can crease leather; keep away from moisture"],
        ["Suede / nubuck", "Dust bag first, then tissue; minimal handling", "No adhesive tape against the nap; include a care card outside the shoebox"],
        ["Boots / high shafts", "Stuff both toe and shaft; rigid side support for tall shafts", "Heavy, point-loaded — use BC double wall and put boots at the bottom of multi-pair packs"],
        ["Flats / sandals", "Add a corrugated base pad inside the outer carton", "Thin soles crease under stack load if the lid flexes"],
        ["No original shoebox", "Wrap each shoe in tissue, then bubble or kraft, then a small rigid inner carton", "A poly mailer alone lets toe boxes flatten; use a corrugated outer carton"],
        ["Collectible / limited releases", "Keep the shoebox unlabelled and tape-free; overbox with 2–3 cm fill", "A dented or labelled box can cut resale value even if the shoes are pristine"],
    ]
    type_table = """
<h2 id="shoe-types">Handling differences by shoe type</h2>
<div class="table-scroll"><table>
<thead><tr><th>Shoe type</th><th>Inner protection</th><th>Watch out for</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td></tr>' % (e(a), e(b), e(c))
        for a, b, c in type_rows
    )

    material_rows = [
        ["Acid-free tissue / paper toe forms", "Inside the shoes", "Holds toe and heel shape, prevents dye transfer", "Negligible; does not fill the outer carton"],
        ["Kraft paper / honeycomb paper", "Outer carton void fill", "Recyclable, conforms to irregular gaps, moderate cushioning", "Light; compacts slightly under long stacks"],
        ["Air pillows / bubble wrap", "Void fill and shoe wrap", "Clean, consistent thickness, good corner cushioning", "Adds volume without support; do not rely on it for stack strength"],
        ["Die-cut corrugated inserts / dividers", "Between shoeboxes or around corners", "Best stack support and fastest repeat packing line", "Tooling cost; needs accurate dieline tolerances"],
        ["Paper tape / water-activated tape", "Outer carton H-seal only", "Stronger seam than one strip of BOPP; tamper-evident options", "Never apply to the retail shoebox"],
    ]
    material_table = """
<h2 id="materials">Choosing support and void-fill materials</h2>
<div class="table-scroll"><table>
<thead><tr><th>Material</th><th>Where it goes</th><th>What it does well</th><th>Trade-off</th></tr></thead>
<tbody>%s</tbody></table></div>
<p>For a repeatable footwear programme, a die-cut corrugated insert or a set of right-sized outer
cartons usually beats loose fill: pack time drops, the shoebox lands in the same position every
time, and stack performance is far more predictable. For mixed SKUs and low volume, kraft or
honeycomb fill in two or three stock outer sizes is the flexible option.</p>
""" % "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (e(a), e(b), e(c), e(d))
        for a, b, c, d in material_rows
    )

    calculator = """
<h2 id="pack-calculator">Shoe shipping pack calculator</h2>
<p>Enter your closed shoebox dimensions and shipment plan. The tool sizes the outer carton,
estimates volumetric and chargeable weight, checks the bottom-box stacking load using the McKee
relationship with a route-appropriate safety factor, and produces a copy-ready packing spec.</p>
<div class="calc">
  <div class="form-grid">
    <label>Shoebox length (cm)<input id="spk-bl" type="number" min="10" max="80" step="0.5" value="35"></label>
    <label>Shoebox width (cm)<input id="spk-bw" type="number" min="8" max="60" step="0.5" value="24"></label>
    <label>Shoebox height (cm)<input id="spk-bh" type="number" min="5" max="45" step="0.5" value="13"></label>
    <label>Cushion per side (cm)<input id="spk-gap" type="number" min="1" max="6" step="0.5" value="2.5"></label>
    <label>Number of shoeboxes<select id="spk-qty"><option value="1">1 pair</option><option value="2">2 pairs</option><option value="3">3 pairs</option><option value="4">4 pairs</option></select></label>
    <label>Arrangement<select id="spk-arr"><option value="stack">Stack shoeboxes</option><option value="side">Side by side</option></select></label>
    <label>Weight per pair incl. box (kg)<input id="spk-kg" type="number" min="0.2" max="15" step="0.1" value="1.3"></label>
    <label>Shipping route<select id="spk-route"><option value="parcel">Parcel / courier</option><option value="road">Road / warehouse</option><option value="sea">Ocean / humid storage</option></select></label>
    <label>Planned stack height (boxes)<input id="spk-stack" type="number" min="1" max="15" step="1" value="5"></label>
  </div>
  <div class="calc-actions">
    <button class="btn btn-primary" type="button" onclick="corrulineShoePackCalc()">Calculate packing spec</button>
    <button class="btn btn-ghost" type="button" onclick="corrulineShoePackCopy()">Copy packing brief</button>
  </div>
  <div id="spk-out" class="calc-out"></div>
  <p class="disclaimer" style="margin-top:10px">Board screening starts at C flute 32 ECT for adult-size single pairs, and requires double wall 44+ ECT for two or more pairs or ocean/humid storage. Estimates use BCT &asymp; 5.19 &times; ECT &times; &radic;(Z &times; t) with ECT in lb/in, Z and t in inches, converted to kgf, plus a route safety factor (parcel 2.5, road 3.0, ocean 4.0). Volumetric weight uses L &times; W &times; H(cm) / 5000 for parcel and / 8000 for road. Confirm ECT, board caliper, fit and stack performance on a physical packed sample before production.</p>
</div>
<script>
var CORRULINE_SHOE_BOARDS = [
  {name:'B flute single wall, 32 ECT', ect:32, t:0.28, wall:1, cost:1.0},
  {name:'C flute single wall, 32 ECT', ect:32, t:0.38, wall:1, cost:1.08},
  {name:'C flute single wall, 44 ECT', ect:44, t:0.40, wall:1, cost:1.28},
  {name:'EB double wall, 42 ECT', ect:42, t:0.42, wall:2, cost:1.35},
  {name:'BC double wall, 48 ECT', ect:48, t:0.65, wall:2, cost:1.65},
  {name:'BC double wall, 61 ECT', ect:61, t:0.70, wall:2, cost:1.85}
];
var CORRULINE_SHOE_BRIEF = '';
function corrulineShoePackCalc(){
  var bl=parseFloat(document.getElementById('spk-bl').value)||35,
      bw=parseFloat(document.getElementById('spk-bw').value)||24,
      bh=parseFloat(document.getElementById('spk-bh').value)||13,
      gap=parseFloat(document.getElementById('spk-gap').value)||2.5,
      qty=parseInt(document.getElementById('spk-qty').value,10)||1,
      arr=document.getElementById('spk-arr').value,
      kg=parseFloat(document.getElementById('spk-kg').value)||1.3,
      route=document.getElementById('spk-route').value,
      st=parseInt(document.getElementById('spk-stack').value,10)||5;
  var g=2*gap, L, W, H;
  if(arr==='stack'){
    L=bl+g; W=bw+g; H=qty*bh+(qty+1)*gap;
  } else {
    var cols=Math.ceil(Math.sqrt(qty)), rows=Math.ceil(qty/cols);
    L=cols*bl+(cols+1)*gap; W=bw+g; H=rows*bh+(rows+1)*gap;
  }
  L=Math.ceil(L); W=Math.ceil(W); H=Math.ceil(H);
  var totalKg=kg*qty+0.15*qty;
  var sf=route==='parcel'?2.5:(route==='road'?3.0:4.0);
  var need=totalKg*Math.max(st-1,1);
  var div=route==='road'?8000:5000;
  var vol=(L*W*H)/div, bill=Math.max(totalKg,vol);
  var Z=2*(L+W)/2.54, tIn;
  var rowsHtml='', pick=null;
  var needDouble=(qty>=2 || route==='sea'), needC=(bl>=33 && !needDouble);
  CORRULINE_SHOE_BOARDS.forEach(function(b){
    if(needDouble && (b.wall<2 || b.ect<44))return;
    if(needC && b.t<0.38)return;
    tIn=b.t/2.54;
    var bct=5.19*b.ect*Math.sqrt(Z*tIn)*0.453592;
    var allow=bct/sf, ratio=allow/need;
    var verdict=ratio>=1.2?'PASS':(ratio>=0.95?'MARGINAL':'UNDERSIZED');
    var col=ratio>=1.2?'#1f7a4c':(ratio>=0.95?'#b57a1e':'#b4232c');
    if(!pick && ratio>=1.2) pick=b;
    rowsHtml+='<tr><td>'+b.name+'</td><td>'+bct.toFixed(0)+' kgf</td><td>'+allow.toFixed(0)+' kg</td>'+
      '<td style="color:'+col+';font-weight:700">'+verdict+'</td><td>'+(b.cost).toFixed(2)+'x</td></tr>';
  });
  if(!pick) pick=CORRULINE_SHOE_BOARDS[CORRULINE_SHOE_BOARDS.length-1];
  var bestBct=5.19*pick.ect*(pick.t/2.54)*Math.sqrt(Z)*0.453592;
  var outL=L+2*pick.t, outW=W+2*pick.t, outH=H+2*pick.t;
  var brief='Outer carton internal '+L+' x '+W+' x '+H+' cm; '+(arr==='stack'?'stacked':'side-by-side')+' '+qty+' shoebox(es) '+
    bl+' x '+bw+' x '+bh+' cm with '+gap+' cm cushion per side; '+pick.name+'; '+
    'filled weight '+totalKg.toFixed(2)+' kg; volumetric weight '+vol.toFixed(2)+' kg @'+div+
    '; '+st+'-high stack, SF '+sf+'; H-tape + void fill on all 6 sides; tissue toe forms; label outer carton only.';
  CORRULINE_SHOE_BRIEF=brief;
  var html='<h3>Recommended outer carton: '+L+' x '+W+' x '+H+' cm internal</h3>'+
    '<p><strong>Board:</strong> '+pick.name+' &nbsp;|&nbsp; <strong>Estimated external:</strong> '+
    outL.toFixed(1)+' x '+outW.toFixed(1)+' x '+outH.toFixed(1)+' cm<br>'+
    '<strong>Filled weight:</strong> '+totalKg.toFixed(2)+' kg &nbsp;|&nbsp; '+
    '<strong>Volumetric weight:</strong> '+vol.toFixed(2)+' kg @'+div+' &nbsp;|&nbsp; '+
    '<strong>Chargeable weight:</strong> '+bill.toFixed(2)+' kg<br>'+
    '<strong>Stack check:</strong> '+st+' boxes high, needed bottom load '+need.toFixed(1)+' kg, '+
    pick.name+' BCT '+bestBct.toFixed(0)+' kgf / allowable '+(bestBct/sf).toFixed(0)+' kg at SF '+sf+'</p>'+
    '<div class="table-scroll"><table><thead><tr><th>Candidate board</th><th>BCT (kgf)</th><th>Allowable bottom load</th><th>Stack check</th><th>Relative board cost</th></tr></thead><tbody>'+
    rowsHtml+'</tbody></table></div>'+
    '<p style="margin:12px 0 0"><strong>Packing checklist:</strong> tissue or paper toe forms in toe and heel; '+
    'wrap each shoe separately; '+gap+' cm kraft/honeycomb fill on all 6 sides; kraft sheet between stacked shoeboxes; '+
    '48 mm H-taping top and bottom; carrier label on outer top face only.</p>';
  document.getElementById('spk-out').innerHTML=html;
}
function corrulineShoePackCopy(){
  if(!navigator.clipboard||!CORRULINE_SHOE_BRIEF)return;
  navigator.clipboard.writeText(CORRULINE_SHOE_BRIEF);
}
corrulineShoePackCalc();
</script>
"""

    mistakes = """
<h2 id="mistakes">Seven mistakes that crush shoe shipments</h2>
<ul>
  <li><strong>Shipping in the retail shoebox alone.</strong> The cheapest postage becomes the most expensive claim when the lid collapses or the box arrives labelled and scuffed.</li>
  <li><strong>One strip of tape down the centre.</strong> Edge drops split an untaped side seam; use H-taping on top and bottom.</li>
  <li><strong>Overboxing with token fill.</strong> A large carton with a little paper in the middle lets the shoebox accelerate into the walls and corners.</li>
  <li><strong>Removing the toe forms.</strong> Cartons stacked on a parcel can crease the toe box even when the shoebox itself looks fine.</li>
  <li><strong>Mixing half sizes or orders.</strong> Size 9 and 9.5 boxes look identical; scan the end label before closing the shoebox.</li>
  <li><strong>Putting the packing slip inside the shoebox.</strong> For resale and collectible pairs this looks like tampering; place it between the two boxes.</li>
  <li><strong>Ignoring volumetric weight.</strong> Shoes are light but bulky, so an oversized outer carton often costs more than the shoes' actual freight share.</li>
</ul>
"""

    validate = """
<h2 id="validate">Pre-shipment validation and RFQ template</h2>
<p>Before committing a footwear programme to a carton specification, test a packed sample rather
than trusting an empty-box number:</p>
<ol>
  <li><strong>Shake test.</strong> Seal a packed sample and shake it firmly in three axes. Any internal movement means more fill or a smaller outer carton.</li>
  <li><strong>Drop and corner impact.</strong> Drop the filled carton flat, on an edge and on a corner from the height your carrier uses, then open it and check shoebox corners, lid seating and toe shape.</li>
  <li><strong>Static stack or compression test.</strong> Run ISO 2234 loaded stacking at your real duration and humidity, or ASTM D642 / ISO 12048 top-to-bottom compression, and compare with the calculated bottom-box load.</li>
  <li><strong>Route trial.</strong> For parcel programmes, ISTA 3A is the common general-shipment protocol; run a small live batch before scaling.</li>
</ol>
<div class="note">
<p style="margin:0 0 8px"><strong>Copy-paste RFQ specification for outer shoe cartons</strong></p>
<p style="margin:0;font-family:monospace;font-size:13px;white-space:pre-wrap">Product: corrugated outer carton for packaged footwear
Shoebox internal size: ___ x ___ x ___ cm; ___ pair(s) per outer carton
Outer carton internal size: ___ x ___ x ___ cm (cushion ___ cm per side)
Board: ___ flute, ___ wall, target ECT ___ lb/in (___ kN/m)
Filled weight: ___ kg; stack height: ___ boxes; route: parcel / road / ocean
Inner support: tissue or paper toe forms; kraft/honeycomb void fill all 6 sides
Sealing: 48 mm H-taping top and bottom; carrier label on outer top face only
Required validation: packed-sample shake + edge/corner drop + stack/compression test
MOQ: 5,000 units per design; target landed cost per shipped order: ___</p>
</div>
<p>For related specifications, see our <a href="%sresources/top-shoe-box-manufacturers">shoe box
manufacturer guide</a>, <a href="%sresources/measure-corrugated-box">measurement guide</a>,
<a href="%sresources/how-much-weight-can-a-corrugated-box-hold">weight capacity guide</a> and
<a href="%sresources/how-to-choose-the-right-flute">flute selection guide</a>. Ready to order
outer cartons matched to your shoebox? Send the filled specification on our
<a href="%squote.html">quote request page</a>.</p>
""" % (prefix, prefix, prefix, prefix, prefix)

    faq_html = '<h2>FAQ</h2><div class="faq">%s</div>' % "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + short_answer + why + diagram + steps + size_table + type_table
            + material_table + calculator + mistakes + validate + faq_html)
