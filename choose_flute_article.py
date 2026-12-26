# -*- coding: utf-8 -*-
"""Content and HTML builder for 'How to Choose the Right Flute for Your Product'.

Product-driven flute selection guide, distinct from the A/B/C/E/F parameter
reference page. Caliper, flute count and load figures are published industry
planning ranges; final board, ECT/BCT and print method are confirmed on a
physical sample per order.
"""

import json

FAQ = [
    ["What is the single fastest way to choose a flute?",
     "Match the flute to the dominant risk. If the product is fragile or needs cushioning, move toward taller flutes (A or C) and add an insert. If it is heavy, dense or stacked on pallets, move to C flute or double wall BC/AB. If the box is a lightweight retail or mailer pack with detailed printing, choose E or F flute. Then confirm the ECT or BCT target on a physical sample."],
    ["Is C flute always better than B flute for shipping?",
     "Not always. C flute is thicker (about 3.5–4.0 mm) and gives better cushioning and stacking, so it is the classic RSC shipping board. B flute (about 2.5–3.0 mm) has more flutes per metre and better flat-crush and puncture resistance, plus a smoother print face, which makes it a strong choice for die-cut cartons, canned food and parcel boxes. Choose by load, handling and print requirement rather than assuming thicker is always better."],
    ["Should I pick the flute or the ECT grade first?",
     "Decide the flute structure and wall count from the product's physical needs first, then specify the test value (ECT or burst) that proves the board can carry the load. Flute name alone does not define strength: 32 ECT C flute and 32 ECT B flute are both 32 ECT, while liner weights and double wall construction change the result. For stacking, verify BCT with the McKee equation and a compression test."],
    ["When do I need double wall instead of single wall?",
     "Move to double wall (BC, EB or AB) when the filled box is typically above 20–25 kg, when pallet stacks are tall or long-haul, when the carton is large and unsupported, or when a fragile heavy product needs both cushioning and stacking strength. EB is the thinner double wall that keeps a printable E-flute face; BC is the export workhorse; AB is for the heaviest loads."],
    ["Can I get high-quality colour printing on B or C flute?",
     "Yes, but not by direct flexo at photo quality. Fine flutes E and F give the smoothest surface for direct print. For detailed graphics on B or C flute, specify white-top liners or litho-lamination: a separately printed sheet is laminated onto the corrugated board, giving retail graphics with shipping strength. Check for washboarding (flute show-through) on dark solid areas with a physical sample."],
    ["Does flute choice change my shipping cost?",
     "Yes. Thicker flute and double wall increase board caliper, so outside dimensions, volumetric weight, pallet cube and container utilisation all rise. A 1 mm increase in caliper adds 2 mm to each outside dimension of a closed box. For light products, over-specifying to BC double wall can add more in freight and material than the extra protection is worth."],
    ["What is flute direction and why does it matter?",
     "Flutes act like a row of tiny vertical columns. Compression strength is highest when the flutes run vertically, so the load travels down the column walls. In a normal upright RSC the flutes are vertical. Storing boxes on their side, or building a display or insert with the flutes running horizontally, removes most of that stacking advantage regardless of the ECT grade."],
    ["How do I verify that the chosen flute actually works?",
     "Approve a physical white or printed sample before production. Check caliper with a gauge, confirm flute profile at the cut edge, and test the packed box under your real conditions: drop and vibration for parcel routes, and a stacked compression or loaded pallet test for warehouse and sea freight. Ask for the mill's ECT or burst certificate for the actual order."],
]

# Product category presets for the interactive selector
# key, label, weight kg, fragility, print, route, stack layers, cube constraint
PRODUCTS = [
    ["apparel", "Apparel, textiles & soft goods", 1.5, "low", "logo", "parcel", 2, "none"],
    ["ecommerce", "General e-commerce / DTC mailer", 2.5, "low", "full", "parcel", 2, "none"],
    ["electronics", "3C electronics & accessories", 3.0, "medium", "full", "parcel", 3, "none"],
    ["glass", "Glass bottles, ceramics & fragile goods", 8.0, "high", "logo", "parcel", 3, "none"],
    ["food", "Food, canned & beverage packs", 12.0, "medium", "logo", "warehouse", 4, "none"],
    ["books", "Books, prints & dense paper goods", 14.0, "low", "plain", "parcel", 4, "none"],
    ["cosmetics", "Cosmetics & premium retail sets", 2.0, "medium", "litho", "parcel", 2, "tight"],
    ["hardware", "Auto parts, tools & metal hardware", 20.0, "low", "plain", "warehouse", 5, "none"],
    ["industrial", "Machinery parts & industrial export", 35.0, "medium", "plain", "sea", 6, "none"],
]


def build_body(prefix, esc):
    e = esc

    lead = (
        "<p class=\"lead\">Choosing a flute is not about memorising letter grades. It is about "
        "matching the board's thickness, cushioning, puncture resistance and print surface to "
        "your product, its packaging style and the way it travels. This guide turns that decision "
        "into five concrete questions, a product-by-product starting matrix and an interactive "
        "selector you can use before requesting a quote.</p>"
    )

    answer = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p><strong>Fragile or shock-sensitive products</strong> need taller flutes (A or C) plus an insert.
  <strong>Heavy, dense or pallet-stacked goods</strong> need C flute or double wall BC / AB with a
  verified ECT or BCT value. <strong>Lightweight retail and mailer boxes</strong> do best on E or F
  flute for a smooth print face and low shipping volume. <strong>B flute</strong> sits in the middle:
  dense, puncture-resistant, die-cut friendly and a good choice for parcel boxes and food packs.
  Always confirm flute direction, liner weights and a physical packed sample before production.</p>
</div>"""

    flow = """
<h2 id="decision-flow">The five-question flute decision flow</h2>
<p>Work top to bottom. The first question that forces a structural change (fragility, load or
stacking) overrides a preference for finer printing or smaller cube.</p>
<figure style="margin:18px 0;overflow-x:auto">
<svg viewBox="0 0 680 430" width="100%" style="max-width:680px;display:block;margin:0 auto;font-family:Arial,sans-serif" role="img" aria-label="Decision flow for choosing a corrugated flute by fragility, weight, printing, route and cube limits">
  <rect x="0" y="0" width="680" height="430" rx="10" fill="#faf8f4"/>
  <rect x="220" y="14" width="240" height="42" rx="8" fill="#2c3e50"/>
  <text x="340" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#ffffff">YOUR PRODUCT &amp; PACKAGING BRIEF</text>
  <path d="M340 56 L340 78" stroke="#8a6a43" stroke-width="2" marker-end="url(#fa)"/>
  <rect x="30" y="82" width="620" height="56" rx="8" fill="#ffffff" stroke="#d8ccb8"/>
  <text x="46" y="105" font-size="13" font-weight="700" fill="#2c3e50">1. Is it fragile or shock-sensitive?</text>
  <text x="46" y="125" font-size="12" fill="#5b6673">Glass, ceramic, electronics, high-value items → cushion first, add an insert or divider</text>
  <rect x="482" y="92" width="152" height="36" rx="6" fill="#f3e5d0"/>
  <text x="558" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#8a5a20">YES → A / C flute</text>
  <path d="M340 138 L340 156" stroke="#8a6a43" stroke-width="2"/>
  <rect x="30" y="160" width="620" height="56" rx="8" fill="#ffffff" stroke="#d8ccb8"/>
  <text x="46" y="183" font-size="13" font-weight="700" fill="#2c3e50">2. Is the packed box heavy, large or pallet-stacked?</text>
  <text x="46" y="203" font-size="12" fill="#5b6673">&gt;20–25 kg, tall stacks, sea freight or dense contents → compression strength first</text>
  <rect x="466" y="170" width="168" height="36" rx="6" fill="#f3e5d0"/>
  <text x="550" y="192" text-anchor="middle" font-size="12" font-weight="700" fill="#8a5a20">YES → C / BC / AB</text>
  <path d="M340 216 L340 234" stroke="#8a6a43" stroke-width="2"/>
  <rect x="30" y="238" width="620" height="56" rx="8" fill="#ffffff" stroke="#d8ccb8"/>
  <text x="46" y="261" font-size="13" font-weight="700" fill="#2c3e50">3. How important is the printed surface?</text>
  <text x="46" y="281" font-size="12" fill="#5b6673">Full-colour retail graphics or fine detail → E / F flute, or litho-lamination on B / C</text>
  <rect x="470" y="248" width="164" height="36" rx="6" fill="#f3e5d0"/>
  <text x="552" y="270" text-anchor="middle" font-size="12" font-weight="700" fill="#8a5a20">HIGH → E / F / EB</text>
  <path d="M340 294 L340 312" stroke="#8a6a43" stroke-width="2"/>
  <rect x="30" y="316" width="620" height="56" rx="8" fill="#ffffff" stroke="#d8ccb8"/>
  <text x="46" y="339" font-size="13" font-weight="700" fill="#2c3e50">4. Parcel handling or tight cube limits?</text>
  <text x="46" y="359" font-size="12" fill="#5b6673">Parcel sorting favours B/C puncture resistance; tight cube favours E/B over A or double wall</text>
  <rect x="30" y="386" width="620" height="32" rx="6" fill="#e8f0e6"/>
  <text x="340" y="407" text-anchor="middle" font-size="12" font-weight="700" fill="#2f5d34">5. CONFIRM: ECT / BCT target + vertical flutes + physical packed sample test</text>
  <defs><marker id="fa" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#8a6a43"/></marker></defs>
</svg>
<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">Structural needs (protection and load) come before cosmetic needs (print and cube). The final check is always a test value on a physical sample.</figcaption>
</figure>"""

    matrix_rows = "".join(
        '<tr><td>%s</td><td><strong>%s</strong></td><td>%s</td><td>%s</td></tr>' % (e(prod), e(flute), e(board), e(why))
        for prod, flute, board, why in [
            ("Apparel, scarves, soft goods", "E flute", "Single wall mailer (FEFCO 0427)", "Light, compression-tolerant; folds crisply and keeps volumetric weight low."),
            ("E-commerce general merchandise", "E or B flute", "Single wall mailer or die-cut carton", "E for print and cube; B when the parcel sees rougher sorting or heavier contents."),
            ("3C electronics & accessories", "B flute", "Single wall + die-cut pulp/paper insert", "Puncture and flat-crush resistance plus an inner structure that holds the device."),
            ("Glass bottles & ceramics", "C or A flute", "C RSC / A inner pads with dividers", "Taller flutes absorb shock; never rely on board alone — partitions prevent glass-to-glass contact."),
            ("Food, canned & beverage packs", "B or C flute", "Single wall tray or RSC, food-grade liner", "B resists point loads from cans; C handles multi-pack cases and pallet stacking."),
            ("Books & printed matter", "B or C flute", "Single wall RSC or mailer", "Dense contents concentrate weight in a small footprint; avoid thin E flute."),
            ("Cosmetics & gift sets", "E or F flute (or EB)", "Litho-laminated mailer / rigid-look carton", "Smooth high-graphics face; EB adds rigidity if the set is heavy or tall."),
            ("Auto parts & metal hardware", "C flute or BC", "RSC with ECT 44–48+", "High density and edge loading; double wall for anything above ~20–25 kg."),
            ("Industrial & export cartons", "BC or AB double wall", "Heavy-duty RSC / pallet box", "Long storage and multi-layer ocean pallet stacks need double wall compression margin."),
            ("Pizza & fresh food delivery", "E or B flute", "Single wall, grease-resistant liner", "E holds shape and print for small sizes; B adds stiffness for larger hot-food boxes."),
            ("Retail displays & shelf-ready packs", "E or B flute", "Die-cut display or FEFCO 0427", "Clean folds and a printable face; upgrade to EB when shelves carry heavy products."),
            ("Inner cushioning pads & wraps", "A flute", "Single wall die-cut pad", "Maximum cushioning per millimetre of board; used inside an outer shipping carton."),
        ]
    )

    matrix = """
<h2 id="product-matrix">Product &times; flute starting matrix</h2>
<p>Use this table to pick a <strong>starting point</strong>, then refine with the load, print and
dimensional checks below. These are common industry configurations, not universal rules.</p>
<div class="table-scroll"><table>
<thead><tr><th>Product</th><th>Start with</th><th>Typical construction</th><th>Why this flute</th></tr></thead>
<tbody>%s</tbody></table></div>""" % matrix_rows

    factors = """
<h2 id="five-factors">The five factors that actually decide the flute</h2>

<h3 id="factor-weight">1. Weight, density and point load</h3>
<p>Two boxes weighing 10 kg behave very differently: 10 kg of clothing distributes its load across
the whole base, while 10 kg of metal bolts concentrates it on a small area and can punch through a
thin liner. Start from <strong>filled box weight</strong> (product + inserts), then consider density.
Light and evenly distributed loads work on E or B flute; dense goods generally call for C flute or
double wall, plus a higher liner weight and ECT target. As a rough planning band: under 3–5 kg → E/B;
5–15 kg → B/C; 15–25 kg → C or EB; above 25 kg → BC/AB double wall. Confirm with a stack calculation
on our <a href="resources/single-vs-double-wall-weight-capacity.html">single vs double wall capacity guide</a>.</p>

<h3 id="factor-fragility">2. Fragility and the job of cushioning</h3>
<p>Flute height decides how much the board can compress before bottoming out, which is why tall A and
C flutes absorb shock better than E or F. But <strong>flute is not a substitute for an insert</strong>:
glass, ceramics and electronics need partitions, corner pads or moulded pulp to stop parts touching
each other and to control movement inside the carton. Choose the flute for the outer shell, then design
the inner restraint separately.</p>

<h3 id="factor-print">3. Print surface and finishing</h3>
<p>Flutes per metre determine how flat the outside liner sits. E (275–310/m) and F (380–420/m) create
a smooth face for fine linework, small text and process colour; C (120–145/m) and A (105–125/m) show
more flute texture, known as washboarding, under large dark solids. If you need photo-quality graphics
on a C or BC shipping box, use <strong>litho-lamination</strong> (print a separate sheet, then laminate)
or white-top liners rather than forcing fine graphics onto coarse board.</p>

<h3 id="factor-route">4. Route, handling and stacking</h3>
<p>A parcel box that passes through automated sortation takes corner impacts, abrasion and drops, so
B and C flute's flat-crush and puncture resistance matter more than pure vertical compression. A
palletised sea shipment spends weeks in a stacked warehouse and container, so vertical column
strength (ECT/BCT), board caliper and moisture resistance dominate. Use the
<a href="resources/ect-rating-chart.html">32 / 40 / 44 ECT chart</a> to translate a stacking plan into a
test value, and apply a safety factor of at least 3 for long or humid storage.</p>

<h3 id="factor-cube">5. Outside dimensions, cube and freight</h3>
<p>Boxes are specified by inside dimensions, but freight is billed on the <strong>outside</strong>
volume. Because outside = inside + 2 &times; board caliper per axis, moving from E flute (~1.4 mm) to
BC double wall (~6.5 mm) adds about 10.2 mm to each outside dimension of a closed box. On a
300 &times; 200 &times; 150 mm carton that is roughly 13% more outside volume before counting extra
board weight. If a product fits a fixed shelf, mailer slot or parcel size tier, write the maximum
<em>outside</em> dimension into the brief before selecting the flute; see the
<a href="resources/measure-corrugated-box.html">measurement guide and converter</a>.</p>

<div class="answer-box" style="margin-top:20px">
  <h3>Flute direction: the hidden strength variable</h3>
  <p>The waves in corrugated board behave like parallel columns. Compression travels down those
  columns when the <strong>flutes run vertically</strong> (the normal orientation in an upright RSC).
  Lay the same box on its side in storage and the load crushes the waves sideways, cutting effective
  stacking strength dramatically. When designing die-cut inserts, shelf-ready displays or horizontal
  partitions, mark flute direction on the dieline and test the packed orientation.</p>
</div>"""

    tradeoff = """
<h2 id="flute-vs-grade">Flute vs board grade vs box style: three separate levers</h2>
<p>Buyers often try to solve every problem by changing the flute letter. In practice you have three
independent levers, and the cheapest reliable answer usually combines them:</p>
<div class="table-scroll"><table>
<thead><tr><th>Lever</th><th>What it controls</th><th>How to change it</th></tr></thead>
<tbody>
<tr><td><strong>Flute profile</strong></td><td>Board caliper, cushioning, print smoothness, die-cut crispness</td><td>E/F for print and thin cube; B for puncture; C for general shipping; A for cushioning pads</td></tr>
<tr><td><strong>Board grade</strong></td><td>Tested strength: ECT (edge crush) or Mullen burst, liner basis weight</td><td>Specify ECT 32 / 40 / 44 / 48+ or burst 200# / 275# / 350#; raise liner gsm for dense loads</td></tr>
<tr><td><strong>Wall count &amp; box style</strong></td><td>Structural rigidity, stacking margin, closure and opening behaviour</td><td>Single wall RSC or mailer; double wall BC/EB; add dividers, pads, reinforced flaps or a full-overlap design</td></tr>
</tbody></table></div>
<p><strong>Worked example:</strong> 12 kg of glass jars in a 35 &times; 25 &times; 25 cm carton. Switching
from E flute to C flute improves cushioning but does not stop jar-to-jar breakage. The robust solution
is <strong>C flute RSC with ECT 40–44 + die-cut partitions</strong>; if the carton will be stacked six
high on an ocean pallet, step up to <strong>BC double wall</strong> and verify the bottom-box BCT.
Changing only the flute letter would have been the most expensive mistake to fix after a damaged
container arrived. For a long, high-aspect-ratio carton specified in double wall with adjustable
scores, see our <a href="@@PREFIX@@resources/how-to-ship-a-snowboard-adjustable-carton">snowboard shipping carton guide</a>.</p>"""

    # Interactive product flute selector
    presets = json.dumps([{"key": p[0], "kg": p[2], "frag": p[3], "print": p[4],
                           "route": p[5], "stack": p[6], "cube": p[7]} for p in PRODUCTS])
    prod_options = "".join('<option value="%s">%s</option>' % (e(k), e(label)) for k, label, *_ in PRODUCTS)

    selector = """
<h2 id="selector">Interactive product flute selector</h2>
<p>Choose a product category (which loads example inputs), adjust the real filled weight, fragility,
printing, route and stacking plan, then get a starting flute, wall structure, test-value target and
copyable RFQ line. This is a screening tool, not a substitute for a packed sample test.</p>
<div class="answer-box">
  <div class="form-grid" style="grid-template-columns:repeat(auto-fit,minmax(160px,1fr))">
    <label>Product category<select id="fl-type" onchange="corrulineFlutePreset()">%s</select></label>
    <label>Filled weight per box (kg)<input id="fl-kg" type="number" min="0.2" max="200" step="0.5" value="2.5"></label>
    <label>Fragility<select id="fl-frag">
      <option value="low">Low — rigid or soft goods</option>
      <option value="medium" selected>Medium — semi-fragile</option>
      <option value="high">High — glass, ceramic, sensitive</option>
    </select></label>
    <label>Print requirement<select id="fl-print">
      <option value="plain">Plain / shipping marks only</option>
      <option value="logo" selected>1–2 colour logo</option>
      <option value="full">Full-colour direct print</option>
      <option value="litho">Photo-quality litho-lamination</option>
    </select></label>
    <label>Distribution route<select id="fl-route">
      <option value="parcel" selected>Parcel / courier</option>
      <option value="warehouse">Warehouse / road pallet</option>
      <option value="sea">Sea freight / long storage</option>
    </select></label>
    <label>Stack layers<input id="fl-stack" type="number" min="1" max="12" step="1" value="3"></label>
    <label>Outside size limit<select id="fl-cube">
      <option value="none" selected>Flexible</option>
      <option value="tight">Tight (fixed shelf / mailer / size tier)</option>
    </select></label>
  </div>
  <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
    <button class="btn btn-primary" type="button" onclick="corrulineFlutePick()">Recommend flute</button>
    <button class="btn btn-outline" type="button" onclick="corrulineFluteCopy()">Copy RFQ line</button>
  </div>
  <div id="fl-out" style="margin-top:16px;line-height:1.7"></div>
  <p class="disclaimer" style="margin-top:10px">Screening guidance only. Final flute, liner weights, ECT/BCT target, print process and inserts are confirmed on a physical packed sample under your real distribution conditions. MOQ 5,000 units per design.</p>
</div>
<script>
var CORRULINE_FLUTE_PRESETS = @@PRESETS@@;
var CORRULINE_FLUTE_OPTIONS = [
  {id:'F', label:'F flute, single wall', cal:0.8, cushion:1.0, stack:1.0, print:5.0, puncture:1.0, cube:5.0, wall:1},
  {id:'E', label:'E flute, single wall', cal:1.4, cushion:1.5, stack:1.6, print:4.7, puncture:2.0, cube:4.5, wall:1},
  {id:'B', label:'B flute, single wall', cal:2.8, cushion:2.8, stack:2.7, print:3.5, puncture:4.0, cube:3.7, wall:1},
  {id:'C', label:'C flute, single wall', cal:3.8, cushion:4.0, stack:3.7, print:2.6, puncture:3.5, cube:3.0, wall:1},
  {id:'A', label:'A flute, single wall', cal:4.8, cushion:5.0, stack:4.0, print:1.7, puncture:2.5, cube:2.3, wall:1},
  {id:'EB', label:'EB double wall', cal:4.2, cushion:3.3, stack:4.3, print:4.2, puncture:3.8, cube:2.8, wall:2},
  {id:'BC', label:'BC double wall', cal:6.5, cushion:4.6, stack:5.0, print:2.5, puncture:4.8, cube:1.5, wall:2},
  {id:'AB', label:'AB double wall', cal:7.5, cushion:5.0, stack:5.2, print:1.8, puncture:4.3, cube:1.0, wall:2}
];
function corrulineFlutePreset(){
  var k=document.getElementById('fl-type').value, p=null;
  CORRULINE_FLUTE_PRESETS.forEach(function(x){if(x.key===k)p=x;});
  if(!p)return;
  document.getElementById('fl-kg').value=p.kg;
  document.getElementById('fl-frag').value=p.frag;
  document.getElementById('fl-print').value=p.print;
  document.getElementById('fl-route').value=p.route;
  document.getElementById('fl-stack').value=p.stack;
  document.getElementById('fl-cube').value=p.cube;
  corrulineFlutePick();
}
function corrulineFlutePick(){
  var kg=parseFloat(document.getElementById('fl-kg').value)||2.5,
      frag=document.getElementById('fl-frag').value,
      pr=document.getElementById('fl-print').value,
      route=document.getElementById('fl-route').value,
      st=parseFloat(document.getElementById('fl-stack').value)||1,
      cube=document.getElementById('fl-cube').value;
  var load=kg*Math.max(st-1,1);
  var needDouble=(kg>25)||(load>120)||(route==='sea'&&kg>15)||(frag==='high'&&kg>12)||(route==='parcel'&&st>6&&kg>10);
  var wStack=0.45+Math.min(load/120,1.0)*1.3+(route==='sea'?0.8:(route==='warehouse'?0.4:0.1));
  var wCush=(frag==='high'?1.7:(frag==='medium'?0.75:0.15))+(kg>10?0.3:0);
  var wPrint=(pr==='litho'?2.0:(pr==='full'?1.8:(pr==='logo'?0.45:0.05)));
  var wPunct=(route==='parcel'?(kg<=5?0.35:0.75):0.35)+(frag==='high'?0.25:0);
  var wCube=(cube==='tight'?1.4:0.3);
  var fineFaceOnly=(!needDouble && kg<=5 && frag!=='high' &&
    (pr==='litho' || (pr==='full' && cube==='tight') || (pr==='logo' && (cube==='tight' || (frag==='low' && kg<=3 && route==='parcel')))));
  var scored=[];
  CORRULINE_FLUTE_OPTIONS.forEach(function(o){
    if(needDouble && o.wall<2)return;
    if(!needDouble && o.wall===2 && load<45 && kg<=15 && !fineFaceOnly)return;
    if(cube==='tight' && !needDouble && o.id==='A')return;
    if(fineFaceOnly && ['E','F','EB'].indexOf(o.id)<0)return;
    var sc=o.stack*wStack+o.cushion*wCush+o.print*wPrint+o.puncture*wPunct+o.cube*wCube;
    if(o.wall===2 && !needDouble)sc-=2.5;
    if(o.id==='A' && frag!=='high')sc-=2.0;
    if(pr==='litho' && o.wall===2 && o.id==='BC')sc-=0.9;
    if(o.id==='F' && route==='parcel' && frag!=='low')sc-=1.0;
    if(frag==='high' && kg>5 && o.id==='A')sc-=1.2;
    if(o.id==='AB' && kg<40 && frag!=='high')sc-=0.8;
    scored.push({o:o,sc:sc});
  });
  scored.sort(function(a,b){return b.sc-a.sc;});
  var best=scored[0].o;
  var alt=null;
  for(var i=1;i<scored.length;i++){if(scored[i].o.wall!==best.wall || scored[i].o.id!==best.id){alt=scored[i].o;break;}}
  var ect;
  if(best.wall===2){
    ect=(best.id==='EB' && load<30)?'ECT 32–40 lb/in (5.6–7.0 kN/m)':
        (load<100?'ECT 44–48 lb/in (7.7–8.4 kN/m)':(load<180?'ECT 48–51 lb/in (8.4–8.9 kN/m)':'ECT 61 lb/in (10.7 kN/m) or triple wall'));
  } else {
    ect=load<10?'ECT 26–32 lb/in (4.5–5.6 kN/m)':(load<25?'ECT 32–40 lb/in (5.6–7.0 kN/m)':(load<45?'ECT 40–44 lb/in (7.0–7.7 kN/m)':'ECT 44 lb/in (7.7 kN/m), or step up to double wall'));
  }
  var reasons=[];
  if(frag==='high')reasons.push('<strong>Fragility is high:</strong> allow cushioning space and add die-cut dividers or pads; board alone will not stop impact breakage.');
  else if(frag==='medium')reasons.push('<strong>Medium fragility:</strong> add a die-cut insert, pad or divider where the product has edges or delicate parts; flute alone does not restrain movement.');
  if(needDouble)reasons.push('<strong>Load / stacking drives double wall:</strong> bottom-box compression needs a second flute layer and a verified BCT.');
  if(pr==='full'||pr==='litho')reasons.push('<strong>Graphics drive the face:</strong> use a fine flute surface for direct print, or litho-laminate a printed sheet onto heavier board.');
  if(route==='parcel')reasons.push('<strong>Parcel handling:</strong> flat-crush and puncture resistance matter at corners and along tape seams.');
  if(route==='sea')reasons.push('<strong>Sea / long storage:</strong> specify a humidity safety factor of 3+ and confirm vertical flute direction on the packed pallet.');
  if(cube==='tight')reasons.push('<strong>Tight cube:</strong> each extra 1 mm of caliper adds 2 mm per outside dimension — confirm the maximum outside size in mm.');
  if(!reasons.length)reasons.push('<strong>Balanced requirement:</strong> this profile is the practical starting point for your weight and route.');
  var outAdd=(best.cal-1.4)*2;
  var brief='Product category '+document.getElementById('fl-type').selectedOptions[0].text+
    '; filled weight '+kg+' kg/box; '+st+' stack layers (bottom-box load ~'+load.toFixed(1)+' kg); fragility '+frag+
    '; print '+pr+'; route '+route+'; cube '+cube+'. Recommended starting board: '+best.label+
    ', target '+ect+'. MOQ 5,000 units per design.';
  document.getElementById('fl-out').innerHTML=
    '<div class="answer-box" style="background:#f7f4ee;margin:0">'+
    '<strong>Recommended starting flute:</strong> <span style="font-size:21px;font-weight:700;color:var(--navy)">'+best.label+'</span><br>'+
    '<strong>Suggested test target:</strong> '+ect+'<br>'+
    '<strong>Alternative to sample:</strong> '+(alt?alt.label+' (compare cost, caliper and print on a physical sample)':'none needed at this loading')+'<br>'+
    '<strong>Board caliper:</strong> approx. '+best.cal.toFixed(1)+' mm &rarr; outside +'+(best.cal*2).toFixed(1)+' mm per axis vs inside ('+outAdd.toFixed(1)+' mm more per axis than E flute)<br>'+
    '<ul style="margin:10px 0 0;padding-left:20px">'+reasons.map(function(r){return '<li>'+r+'</li>';}).join('')+'</ul>'+
    '<code style="display:block;white-space:pre-wrap;font-size:12px;margin-top:10px" id="fl-brief">'+brief+'</code></div>';
}
function corrulineFluteCopy(){
  var el=document.getElementById('fl-brief'); if(!el){corrulineFlutePick();el=document.getElementById('fl-brief');}
  if(navigator.clipboard){navigator.clipboard.writeText(el.textContent);}
}
corrulineFlutePick();
</script>""".replace("@@PRESETS@@", presets) % prod_options

    checklist = """
<h2 id="validation">Validation checklist before you release the order</h2>
<ol>
  <li><strong>Write the brief in measured terms.</strong> Inside dimensions L &times; W &times; H, filled weight per box, product category and fragility, stack layers, storage duration, route and maximum outside dimensions.</li>
  <li><strong>Name both the flute and the test value.</strong> For example "C flute single wall, ECT 40 lb/in minimum, 200#/250# burst where required by the carrier" — a flute letter alone is not a strength specification.</li>
  <li><strong>Specify liner weights and special liners.</strong> White-top, food-grade, moisture-resistant or reinforced liners change cost and performance as much as the flute profile.</li>
  <li><strong>Approve a physical packed sample.</strong> Load it with the real product and inserts, seal it the way your team seals it, and check caliper, print surface and fold quality.</li>
  <li><strong>Test the real distribution hazards.</strong> Drop and vibration for parcel; stacked compression or a loaded pallet hold for warehouse and sea freight (ISTA or your carrier's protocol).</li>
  <li><strong>Confirm flute direction on dielines.</strong> Especially for displays, partitions and horizontal inserts, ensure the load path runs along the flute columns.</li>
</ol>

<h2 id="mistakes">Seven flute-selection mistakes that cost money</h2>
<ul>
  <li><strong>Choosing by letter order.</strong> A, B, C, E and F are historical names, not a size or strength ladder; by thickness the order is A &gt; C &gt; B &gt; E &gt; F.</li>
  <li><strong>Assuming thicker always means stronger.</strong> B flute has more flutes per metre and better puncture resistance than C; liner grade and ECT decide real strength.</li>
  <li><strong>Using E flute for dense or fragile goods to save freight.</strong> The cube saving disappears quickly once damage and returns are counted.</li>
  <li><strong>Using double wall for a light retail mailer "to be safe".</strong> It adds caliper, weight, cost and freight without improving the customer experience.</li>
  <li><strong>Specifying only "C flute" on the PO.</strong> Without ECT or burst and liner weights, two suppliers can quote very different boards under the same flute name.</li>
  <li><strong>Ignoring print method.</strong> Fine graphics need E/F flute, white-top liners or litho-lamination; direct flexo on C flute will show washboarding.</li>
  <li><strong>Storing finished cartons on their side.</strong> Horizontal flutes lose most of their vertical stacking resistance.</li>
</ul>

<h2 id="rfq">Copy-paste RFQ template</h2>
<div class="answer-box">
<code style="display:block;white-space:pre-wrap;font-size:13px" id="flute-rfq">Product: [description, units per carton]
Inside dimensions: [L] x [W] x [H] mm (max outside [L] x [W] x [H] mm if constrained)
Filled weight per carton: [kg]
Fragility / protection needed: [low / medium / high; insert or divider required?]
Proposed flute &amp; wall: [e.g. C flute single wall, or BC double wall]
Test target: [ECT __ lb/in or burst __ lb/in; BCT / stack layers __]
Print: [plain / 1-2 colour / full colour / litho-laminated; artwork supplied]
Route &amp; storage: [parcel / road pallet / sea freight; stack height &amp; duration]
Quantity: [MOQ 5,000 units per design] | Destination: [country / port]</code>
<div style="margin-top:12px;display:flex;gap:10px;flex-wrap:wrap">
  <button class="btn btn-outline btn-sm" type="button" onclick="navigator.clipboard&&navigator.clipboard.writeText(document.getElementById('flute-rfq').textContent)">Copy RFQ template</button>
  <a class="btn btn-primary btn-sm" href="quote.html">Send specification to Corruline</a>
</div>
</div>

<h2 id="related">Related engineering guides</h2>
<ul>
  <li><a href="resources/types-of-flutes-in-corrugated-boxes.html">Types of Flutes in Corrugated Boxes</a> — A, B, C, E and F caliper, flute count, double wall combinations and print surface.</li>
  <li><a href="resources/ect-rating-chart.html">ECT Rating Chart: 32 / 40 / 44 ECT</a> — what board test grades mean and how to compare stacking options.</li>
  <li><a href="resources/single-vs-double-wall-weight-capacity.html">Single Wall vs Double Wall Weight Capacity</a> — certified gross weight and bottom-box stacking by board grade.</li>
  <li><a href="resources/corrugated-box-size-chart.html">Corrugated Box Size Chart</a> — common stock sizes and how outside dimensions affect pallet fit.</li>
  <li><a href="resources/measure-corrugated-box.html">How to Measure a Corrugated Box</a> — internal vs external dimensions and the board-caliper converter.</li>
  <li><a href="@@PREFIX@@resources/double-wall-corrugated-boxes-upgrade.html">Double Wall Corrugated Boxes: When Does the Upgrade Pay Off?</a> — stack screening, cube trade-offs and sample approval.</li>
</ul>"""

    faq_html = '<h2>FAQ</h2>' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + answer + flow + matrix + factors + tradeoff + selector
            + checklist + faq_html).replace("@@PREFIX@@", prefix).replace(
                'href="resources/', 'href="' + prefix + 'resources/').replace(
                'href="quote', 'href="' + prefix + 'quote')
