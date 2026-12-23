# -*- coding: utf-8 -*-
"""Differentiated, linkable content modules for high-priority Corruline pages.

Every module is unique to its page: specification tables, engineering formulas,
interactive estimators and verification checklists that other sites can cite.
All URLs are emitted with .html and normalized to clean URLs by build_site.py.
"""

from box_size_chart_article import size_matcher_widget

MODULES = {}

# ---------------------------------------------------------------------------
# 1. HOME — interactive specification estimator + size matcher
# ---------------------------------------------------------------------------
MODULES['index.html'] = '''
<section class="tint"><div class="container"><div class="section-head">
  <span class="eyebrow">Specification tool</span>
  <h2>Get a starting board recommendation in 30 seconds</h2>
  <p>Enter your box dimensions, filled weight and stack plan. This screening tool suggests a board structure to discuss with our engineers — final specification is confirmed on a physical sample and compression test.</p>
</div>
<div class="answer-box" style="max-width:960px">
  <div class="form-grid" style="grid-template-columns:repeat(auto-fit,minmax(150px,1fr))">
    <label>Inside length (cm)<input id="sp-l" type="number" min="1" max="300" step="1" value="40"></label>
    <label>Inside width (cm)<input id="sp-w" type="number" min="1" max="300" step="1" value="30"></label>
    <label>Inside height (cm)<input id="sp-h" type="number" min="1" max="300" step="1" value="25"></label>
    <label>Filled weight (kg)<input id="sp-kg" type="number" min="0.1" max="500" step="0.1" value="8"></label>
    <label>Stack layers<input id="sp-st" type="number" min="1" max="12" step="1" value="4"></label>
    <label>Route<select id="sp-route"><option value="sea">Sea / palletised</option><option value="road">Road / warehouse</option><option value="parcel">Courier / parcel</option></select></label>
  </div>
  <div style="margin-top:18px;display:flex;gap:12px;flex-wrap:wrap;align-items:center">
    <button class="btn btn-primary" type="button" onclick="corrulineEstimate()">Recommend a board</button>
    <button class="btn btn-outline" type="button" onclick="corrulineCopySpec()">Copy specification brief</button>
  </div>
  <div id="sp-out" style="margin-top:20px;padding:18px;background:#f7f4ee;border-radius:8px;line-height:1.7"></div>
  <p class="disclaimer" style="margin-top:12px">Screening guidance only. Board grade, ECT or burst value, flute direction and box style must be confirmed against a physical sample and a compression or transit test for your actual distribution route. MOQ 5,000 units per design.</p>
</div>
<script>
function corrulineEstimate(){
  var L=+document.getElementById('sp-l').value||40, W=+document.getElementById('sp-w').value||30,
      H=+document.getElementById('sp-h').value||25, kg=+document.getElementById('sp-kg').value||8,
      st=+document.getElementById('sp-st').value||1, route=document.getElementById('sp-route').value;
  var load=kg*Math.max(st-1,1), grade, flute, ect, style, note;
  if(route==='parcel' && load<18){grade='Single wall';flute='E or B flute';ect='ECT 23–26 lb/in (approx. 4.0–4.5 kN/m)';style='Folding mailer or RSC';note='Parcel handling favours puncture and edge-crush resistance over vertical stack strength; drop-test the packed box.';}
  else if(load<35 && route!=='sea'){grade='Single wall';flute='C flute';ect='ECT 26–32 lb/in (approx. 4.5–5.6 kN/m)';style='Regular Slotted Carton (RSC)';note='C flute balances stacking and print surface for general road and warehouse distribution.';}
  else if(load<90){grade='Double wall';flute='BC or EB flute';ect='ECT 44–48 lb/in (approx. 7.7–8.4 kN/m)';style='RSC or heavy-duty slotted carton';note='Double wall adds a second liner and cushioning layer for multi-layer pallet stacks.';}
  else {grade='Double wall (heavy) or triple wall';flute='BC with reinforced liners, or triple wall';ect='ECT 48–61 lb/in (approx. 8.4–10.7 kN/m)';style='Heavy-duty RSC / pallet box';note='Ask for a compression test report and confirm pallet pattern and humidity exposure before freezing the board.';}
  var brief='Corruline spec brief — Inside '+L+' x '+W+' x '+H+' cm; filled weight '+kg+' kg; '+st+' stack layers; '+route+' route; suggested '+grade+' / '+flute+' / '+ect+'; '+style+'. MOQ 5,000 units per design.';
  document.getElementById('sp-out').innerHTML='<strong>Suggested starting point</strong><br>'+grade+' &middot; '+flute+' &middot; '+ect+'<br><br><strong>Box style:</strong> '+style+'<br><strong>Estimated stack load on bottom box:</strong> '+load.toFixed(1)+' kg<br><strong>Why:</strong> '+note;
  document.getElementById('sp-out').innerHTML+='<br><br><code style="display:block;white-space:pre-wrap;font-size:13px" id="sp-brief">'+brief+'</code>';
}
function corrulineCopySpec(){
  var el=document.getElementById('sp-brief'); if(!el){corrulineEstimate();el=document.getElementById('sp-brief');}
  if(navigator.clipboard){navigator.clipboard.writeText(el.textContent);}
}
corrulineEstimate();
</script>
</div></div></section>

<section><div class="container"><div class="section-head">
  <span class="eyebrow">Buyer decision hub</span>
  <h2>Start with the engineering decisions, not a catalogue</h2>
  <p>Most quotation delays come from an incomplete specification. These guides cover the four decisions that determine cost and transit performance.</p>
</div><div class="grid g4">
  <article class="card"><h3><a href="resources/types-of-flutes-in-corrugated-boxes.html">Choose the flute</a></h3><p>A, B, C, E and F flute compared with caliper, cushioning and print surface, plus a selector matrix.</p><a class="link-arrow" href="resources/types-of-flutes-in-corrugated-boxes.html">Flute guide</a></article>
  <article class="card"><h3><a href="resources/ect-vs-burst.html">Choose the strength test</a></h3><p>ECT versus Mullen burst, with the McKee stacking formula and a worked example for pallet loads.</p><a class="link-arrow" href="resources/ect-vs-burst.html">ECT vs burst</a></article>
  <article class="card"><h3><a href="resources/cost-factors.html">Understand the price</a></h3><p>How board, tooling, print and freight move when your order grows from 5,000 to 50,000 units.</p><a class="link-arrow" href="resources/cost-factors.html">Cost factors</a></article>
  <article class="card"><h3><a href="resources/source-from-china.html">Verify the factory</a></h3><p>Documents, samples, inspection points and export terms to check before paying a deposit.</p><a class="link-arrow" href="resources/source-from-china.html">Sourcing guide</a></article>
</div></div></section>
'''

# Homepage size matcher: same stock data and algorithm as the size-chart guide,
# with its own DOM prefix and function names so it never collides with the board estimator.
MODULES['index.html'] += '''
<section class="tint" id="size-matcher"><div class="container"><div class="section-head">
  <span class="eyebrow">Free sizing tool</span>
  <h2>Find the right carton size for your product</h2>
  <p>Enter your product dimensions and packing allowance to get a recommended internal size,
  the nearest matching stock carton, estimated volumetric weight and cartons per pallet layer.</p>
</div>
''' + size_matcher_widget(
    pfx='hsz',
    match_fn='corrulineHomeSizeMatch',
    copy_fn='corrulineHomeSizeCopy',
    anchor='size-matcher-tool',
    heading='Size matcher &amp; pallet-layer estimator',
    intro='<p>Use this quick checker before sending an inquiry, or share the copied size brief with our team.</p>',
    extra='<p style="margin-top:12px">Want the full imperial and metric charts? <a href="resources/corrugated-box-size-chart.html">Open the Corrugated Box Size Chart</a> or <a href="resources/measure-corrugated-box.html">learn how to measure internal vs external dimensions</a>.</p>'
) + '''
</div></section>
'''

# ---------------------------------------------------------------------------
# 2. FLUTE GUIDE — citable parameter table + SVG cross-section + selector
# ---------------------------------------------------------------------------
MODULES['resources/types-of-flutes-in-corrugated-boxes.html'] = '''
<section><div class="container article"><div class="answer-box">
  <h2>Standard flute profiles at a glance</h2>
  <p>These are commonly published industry ranges, not a substitute for the mill specification sheet that accompanies your order. Caliper and ECT are confirmed on the batch certificate.</p>
  <div class="table-scroll"><table>
    <thead><tr><th>Flute</th><th>Flutes per metre (approx.)</th><th>Board caliper (mm, approx.)</th><th>Primary strength advantage</th><th>Typical application</th></tr></thead>
    <tbody>
      <tr><td><strong>A</strong></td><td>105–125</td><td>4.5–5.5</td><td>Cushioning and vertical stack</td><td>Heavy articles, protective overpacks</td></tr>
      <tr><td><strong>B</strong></td><td>150–170</td><td>2.5–3.5</td><td>Flat crush and print fidelity</td><td>Shipping cartons, mailers, canned goods</td></tr>
      <tr><td><strong>C</strong></td><td>120–145</td><td>3.5–4.5</td><td>Balanced stacking and cushioning</td><td>General-purpose RSC export cartons</td></tr>
      <tr><td><strong>E</strong></td><td>280–310</td><td>1.5–2.0</td><td>Smooth printing surface, folding</td><td>Retail cartons, shoe and gift boxes</td></tr>
      <tr><td><strong>F</strong></td><td>380–420</td><td>0.8–1.2</td><td>Fine detail, compact board</td><td>Small micro-flute presentation packs</td></tr>
    </tbody>
  </table></div>
  <p><strong>How to read the profile:</strong> a taller flute (A, C) gives more air column and cushioning; a denser flute (B, E, F) gives more liner support per centimetre and a smoother surface for printing.</p>
  <svg viewBox="0 0 720 150" role="img" aria-label="Relative corrugated flute wave density from A to F" style="width:100%;max-width:720px;height:auto;margin:10px 0">
    <rect x="0" y="0" width="720" height="150" fill="#fbf9f5"/>
    <g stroke="#8b5e34" stroke-width="2" fill="none">
      <path d="M10 30 Q35 8 60 30 T110 30 T160 30 T210 30"/>
      <path d="M10 54 Q25 38 40 54 T70 54 T100 54 T130 54 T160 54 T190 54 T220 54"/>
      <path d="M10 78 Q20 64 30 78 T50 78 T70 78 T90 78 T110 78 T130 78 T150 78 T170 78 T190 78 T210 78"/>
      <path d="M10 102 Q15 92 20 102 T30 102 T40 102 T50 102 T60 102 T70 102 T80 102 T90 102 T100 102 T110 102 T120 102 T130 102 T140 102 T150 102 T160 102 T170 102 T180 102 T190 102 T200 102 T210 102"/>
      <path d="M10 126 Q12.5 118 15 126 T20 126 T25 126 T30 126 T35 126 T40 126 T45 126 T50 126 T55 126 T60 126 T65 126 T70 126 T75 126 T80 126 T85 126 T90 126 T95 126 T100 126 T105 126 T110 126 T115 126 T120 126 T125 126 T130 126 T135 126 T140 126 T145 126 T150 126 T155 126 T160 126 T165 126 T170 126 T175 126 T180 126 T185 126 T190 126 T195 126 T200 126 T205 126 T210 126"/>
    </g>
    <g font-family="sans-serif" font-size="13" fill="#233247" font-weight="700">
      <text x="235" y="34">A flute</text><text x="235" y="58">B flute</text>
      <text x="235" y="82">C flute</text><text x="235" y="106">E flute</text><text x="235" y="130">F flute</text>
    </g>
    <g font-family="sans-serif" font-size="12" fill="#5b6b7c">
      <text x="330" y="34">Tallest wave · most cushioning</text>
      <text x="330" y="58">Flat crush · good print</text>
      <text x="330" y="82">Balanced general shipping</text>
      <text x="330" y="106">Fine print · retail cartons</text>
      <text x="330" y="130">Densest · micro-flute</text>
    </g>
  </svg>
  <h3>Selection matrix by load and route</h3>
  <div class="table-scroll"><table>
    <thead><tr><th>Situation</th><th>Starting structure</th><th>Why</th></tr></thead>
    <tbody>
      <tr><td>Under 10 kg, courier / e-commerce</td><td>Single wall E or B flute mailer</td><td>Low tare weight, good print, resists parcel edge impact</td></tr>
      <tr><td>10–25 kg, road / warehouse pallet</td><td>Single wall C flute RSC</td><td>Best cost-to-stack ratio for moderate pallet heights</td></tr>
      <tr><td>25–60 kg or humid sea freight</td><td>Double wall BC or EB</td><td>Second liner raises ECT and protects against long transit humidity</td></tr>
      <tr><td>Fragile, high value or tall stack</td><td>Double wall BC + fitted insert</td><td>Flute cushions and the insert stops internal movement</td></tr>
      <tr><td>Retail shelf presentation</td><td>E or F flute, litho-laminated or flexo print</td><td>Smooth surface for halftone graphics and crisp folding</td></tr>
    </tbody>
  </table></div>
  <p class="disclaimer">Flute counts and caliper are indicative industry ranges. Confirm exact values, ECT or burst rating, and moisture resistance on your board specification sheet before ordering. MOQ 5,000 units per design.</p>
</div></div></section>
'''

# ---------------------------------------------------------------------------
# 3. ECT VS BURST — McKee formula + interactive stacking calculator
# ---------------------------------------------------------------------------
MODULES['resources/ect-vs-burst.html'] = '''
<section><div class="container article"><div class="answer-box">
  <h2>Estimate box compression with the McKee equation</h2>
  <p>The commonly used screening form of the McKee relationship is:</p>
  <p style="background:#f7f4ee;padding:14px 18px;border-radius:8px;font-family:monospace;font-size:15px">BCT &asymp; 5.19 &times; ECT &times; &radic;(Z &times; t)</p>
  <ul>
    <li><strong>BCT</strong> = estimated box compression strength, in lbf</li>
    <li><strong>ECT</strong> = edge crush test, in lb/in (TAPPI T 811 / ISO 3037)</li>
    <li><strong>Z</strong> = box perimeter = 2 &times; (length + width), in inches</li>
    <li><strong>t</strong> = board caliper, in inches</li>
  </ul>
  <p>Multiply the result by a <strong>safety factor of 3–5</strong> for warehouse stacking or long sea transit, because board loses strength under humidity and sustained load. Always verify with an actual top-to-bottom compression test (ASTM D642) and a packed stack trial before shipping.</p>
  <div class="form-grid" style="grid-template-columns:repeat(auto-fit,minmax(150px,1fr))">
    <label>Length (in)<input id="mk-l" type="number" min="1" step="0.5" value="18"></label>
    <label>Width (in)<input id="mk-w" type="number" min="1" step="0.5" value="12"></label>
    <label>ECT (lb/in)<input id="mk-ect" type="number" min="10" step="1" value="32"></label>
    <label>Caliper (in)<input id="mk-t" type="number" min="0.02" step="0.01" value="0.18"></label>
    <label>Safety factor<input id="mk-sf" type="number" min="1" max="10" step="0.5" value="4"></label>
  </div>
  <div style="margin-top:14px"><button class="btn btn-primary" type="button" onclick="mckeeCalc()">Calculate</button></div>
  <div id="mk-out" style="margin-top:16px;padding:16px;background:#f7f4ee;border-radius:8px;line-height:1.7"></div>
  <p class="disclaimer">Screening estimate only. It assumes uniform load distribution, dry conditions and a regular slotted carton; it does not replace laboratory compression testing or a packed stack test.</p>
</div>
<script>
function mckeeCalc(){
  var L=+document.getElementById('mk-l').value||18, W=+document.getElementById('mk-w').value||12,
      ect=+document.getElementById('mk-ect').value||32, t=+document.getElementById('mk-t').value||0.18,
      sf=+document.getElementById('mk-sf').value||4;
  var Z=2*(L+W), bct=5.19*ect*Math.sqrt(Z*t), safe=bct/sf;
  document.getElementById('mk-out').innerHTML='<strong>Perimeter Z:</strong> '+Z.toFixed(1)+' in<br><strong>Estimated BCT:</strong> '+Math.round(bct)+' lbf ('+Math.round(bct*4.448)+' N)<br><strong>Allowable static stack load (safety factor '+sf+'):</strong> '+Math.round(safe)+' lbf ('+Math.round(safe*4.448/9.81)+' kg) on the bottom box';
}
mckeeCalc();
</script>
<h2>Which test belongs on your purchase order</h2>
<div class="table-scroll"><table>
  <thead><tr><th>Specification detail</th><th>ECT / Edge Crush</th><th>Burst / Mullen</th></tr></thead>
  <tbody>
    <tr><td>Test standard</td><td>TAPPI T 811, ISO 3037</td><td>TAPPI T 403, ISO 2759</td></tr>
    <tr><td>What it measures</td><td>Edgewise compressive strength per unit width</td><td>Pressure required to rupture the board</td></tr>
    <tr><td>Best indicator for</td><td>Stacking strength in warehouse and pallet</td><td>Resistance to puncture and sudden impact</td></tr>
    <tr><td>Common unit</td><td>lb/in or kN/m</td><td>psi or kPa</td></tr>
    <tr><td>Typical buying rule</td><td>Specify when stacking governs</td><td>Specify when rough handling or sharp contents govern</td></tr>
  </tbody>
</table></div>
<p>Export purchase orders often state both, or pair ECT with a minimum board basis weight and a compression test on the finished box. Stating the test method and the required value together prevents a supplier from quoting an unpublished in-house figure.</p>
</div></div></section>
'''

# ---------------------------------------------------------------------------
# 4. COST FACTORS — quantity tier breakdown
# ---------------------------------------------------------------------------
MODULES['resources/cost-factors.html'] = '''
<section><div class="container article"><div class="answer-box">
  <h2>How a quotation changes with order quantity</h2>
  <p>The unit price rarely falls linearly. Fixed tooling and setup costs spread across more units, while board and freight scale with volume. This table shows the <em>direction</em> of each cost component at three common B2B tiers — request a line-item breakdown from your supplier for actual figures.</p>
  <div class="table-scroll"><table>
    <thead><tr><th>Cost component</th><th>5,000 units (MOQ)</th><th>20,000 units</th><th>50,000+ units</th><th>What drives it</th></tr></thead>
    <tbody>
      <tr><td>Board / liner &amp; medium</td><td>Proportional to area</td><td>Proportional to area</td><td>Potential mill-lot saving</td><td>Flute, basis weight, recycled content</td></tr>
      <tr><td>Printing plates or flexo sleeves</td><td>Full fixed charge per design</td><td>Same fixed charge, 4&times; lower per unit</td><td>Lowest per-unit impact</td><td>Colours, artwork changes, plate material</td></tr>
      <tr><td>Die-cut tool / dieline</td><td>Full fixed charge if custom</td><td>Same fixed charge amortised</td><td>Negligible per unit</td><td>New structure vs standard RSC</td></tr>
      <tr><td>Machine setup &amp; make-ready</td><td>Higher share of unit price</td><td>Lower share</td><td>Lowest share</td><td>Colour changes, runs per SKU</td></tr>
      <tr><td>Inserts, partitions, lids</td><td>Added per component</td><td>Added per component</td><td>Added per component</td><td>Part count and assembly labour</td></tr>
      <tr><td>Export packing &amp; freight</td><td>LCL or shared container</td><td>Better container utilisation</td><td>Full container planning</td><td>Volume, destination, Incoterms</td></tr>
    </tbody>
  </table></div>
  <p><strong>Practical takeaway:</strong> if your range has eight SKUs, ask whether the MOQ applies <em>per design</em> or <em>per order</em>, and whether printing plates and dies are charged once per shared artwork or once per size. Those two answers usually move the landed price more than the headline board rate.</p>
  <p class="disclaimer">Illustrative cost structure only; no unit prices are implied. Corruline's standard MOQ is 5,000 units per design.</p>
</div></div></section>
'''

# ---------------------------------------------------------------------------
# 5. SHOE BOX — category-specific decision matrix
# ---------------------------------------------------------------------------
MODULES['resources/top-shoe-box-manufacturers.html'] = '''
<section><div class="container article"><div class="answer-box">
  <h2>Shoe box structure decision matrix</h2>
  <p>Retail presentation, direct-to-consumer parcel delivery and wholesale export ask for different box structures. Use this matrix before you compare supplier prices, because a quotation for the wrong structure is not comparable.</p>
  <div class="table-scroll"><table>
    <thead><tr><th>Structure</th><th>Typical channel</th><th>Board / flute starting point</th><th>What to verify on the sample</th></tr></thead>
    <tbody>
      <tr><td>Two-piece lid and base</td><td>Retail shelf, wholesale</td><td>350–450 gsm folding board or E-flute corrugated</td><td>Lid-to-base fit tolerance, scuff resistance, stacking of filled boxes</td></tr>
      <tr><td>One-piece folding mailer</td><td>DTC e-commerce, subscription</td><td>E or B flute, self-locking tabs</td><td>Closure security without tape, edge crush, drop test with the shoe inside</td></tr>
      <tr><td>Corrugated shipping carton</td><td>Export, distributor replenishment</td><td>B or C flute single or double wall</td><td>ECT rating, master-carton count, barcode and label placement</td></tr>
      <tr><td>Drawer / slide-out box</td><td>Premium gifting, limited editions</td><td>Rigid board or wrapped E-flute</td><td>Drawer pull force, insert fit, rub on wrapped edges</td></tr>
      <tr><td>Window or open-front box</td><td>Retail visibility</td><td>E/B flute with PET window</td><td>Window adhesion, recycling statement, tamper evidence</td></tr>
    </tbody>
  </table></div>
  <h3>Size rules buyers often miss</h3>
  <ul>
    <li>Quote <strong>internal</strong> length, width and height of the shoe or boot, plus the thickness of any tissue, insert or hangtag — not the outer box size from a catalogue.</li>
    <li>A high-top boot, a running shoe and a dress shoe can share a footprint but need different heights; confirm whether one dieline serves the whole size run.</li>
    <li>For parcel channels, test the packed box at the heaviest size in the range and at the intended drop height, not with an empty sample.</li>
    <li>Ask whether the minimum applies per design, per size or per colourway before approving a multi-SKU programme.</li>
  </ul>
  <p class="disclaimer">Structures and board suggestions are starting points for sampling, not universal specifications. Confirm dimensions, ECT or burst and print details on an approved physical sample. MOQ 5,000 units per design.</p>
</div></div></section>
'''

# ---------------------------------------------------------------------------
# 6. FRUIT PACKAGING — produce-specific matrix
# ---------------------------------------------------------------------------
MODULES['resources/top-fruit-packaging-companies.html'] = '''
<section><div class="container article"><div class="answer-box">
  <h2>Fruit-to-pack matching matrix</h2>
  <p>Fresh produce packaging is judged by bruising, condensation and cooling speed as much as by board strength. Match the pack format to the fruit before comparing supplier unit prices.</p>
  <div class="table-scroll"><table>
    <thead><tr><th>Fruit group</th><th>Common pack format</th><th>Ventilation &amp; protection focus</th><th>Key failure mode to test</th></tr></thead>
    <tbody>
      <tr><td>Strawberries, raspberries</td><td>rPET punnet or moulded-fibre tray with vented lid</td><td>Vent pattern, absorbent pad, stack-lock rim</td><td>Crushing and condensation mould in cold chain</td></tr>
      <tr><td>Blueberries</td><td>Vented clamshell or shallow fibre tray</td><td>High vent ratio, rigid rim for pallet stacking</td><td>Compression at 0–4&deg;C and long transit</td></tr>
      <tr><td>Apples, pears</td><td>Moulded-fibre tray in corrugated carton, or foam net in box</td><td>Cell fit by calibre, side and top vents</td><td>Bruising from internal movement and over-stacking</td></tr>
      <tr><td>Citrus</td><td>Vented corrugated carton or display-ready box</td><td>Side ventilation, reinforced corners, moisture-resistant liner</td><td>Stack collapse and rind injury from sharp edges</td></tr>
      <tr><td>Grapes</td><td>Vented corrugated carton with perforated liner or padded insert</td><td>Drainage, cushioning, stem clearance</td><td>Stem damage, berry drop and juice leak</td></tr>
      <tr><td>Cherries</td><td>Vented carton or pouch-in-box</td><td>Rapid cooling, condensation control</td><td>Leakage and short shelf life</td></tr>
    </tbody>
  </table></div>
  <h3>Three specifications that belong on every produce RFQ</h3>
  <ul>
    <li><strong>Fruit calibre and pack weight:</strong> the same carton fits a different count of 70 mm versus 85 mm apples, which changes the filled weight and stack load.</li>
    <li><strong>Vent geometry:</strong> state the required hole count, size and position, not just "breathable" — ventilation and board strength trade off against each other.</li>
    <li><strong>Food-contact and recycling declarations:</strong> ask for the declaration or certificate number for any rPET, pulp or coating, and confirm whether the pack is accepted in the destination country's recycling stream.</li>
  </ul>
  <p class="disclaimer">Pack formats are industry starting points; vent counts and stack limits must be validated against your fruit calibre, cooling method and route. MOQ 5,000 units per design for custom corrugated programmes.</p>
</div></div></section>
'''

# ---------------------------------------------------------------------------
# 7. FILE BOX — archive specification matrix
# ---------------------------------------------------------------------------
MODULES['resources/top-corrugated-file-box-manufacturers.html'] = '''
<section><div class="container article"><div class="answer-box">
  <h2>Archive file box specification matrix</h2>
  <p>Office file boxes fail in two predictable ways: the bottom box collapses under the weight of a full stack, or the hand holes tear when the box is carried fully loaded. Specify for the filled weight, never the empty box.</p>
  <div class="table-scroll"><table>
    <thead><tr><th>Format</th><th>Typical spine / depth</th><th>Correspondence fit</th><th>Filled weight guide</th><th>Board starting point</th></tr></thead>
    <tbody>
      <tr><td>Standard letter / A4 file box</td><td>30–40 mm spine</td><td>A4 or US Letter folders</td><td>3–5 kg</td><td>Single wall B or C flute</td></tr>
      <tr><td>Deep archive / transfer box</td><td>60–80 mm spine</td><td>A4 or Letter, bulky files</td><td>6–9 kg</td><td>Reinforced C flute or double wall</td></tr>
      <tr><td>Foolscap / legal file box</td><td>40–75 mm spine</td><td>Foolscap or legal folders</td><td>5–10 kg</td><td>C flute or double wall</td></tr>
      <tr><td>Drawer / storage carton</td><td>100–150 mm depth</td><td>Box files, binders</td><td>8–12 kg</td><td>Double wall BC with reinforced hand holes</td></tr>
    </tbody>
  </table></div>
  <h3>Verification checklist for records rooms</h3>
  <ul>
    <li>Confirm <strong>internal</strong> dimensions against your folder and suspension-file system before approving a dieline.</li>
    <li>Ask for the ECT or burst rating and a stated maximum stack height; a "heavy duty" label without a test value is not a specification.</li>
    <li>Check hand-hole reinforcement and lid fit on a sample loaded with paper, not an empty sample.</li>
    <li>If records must remain archival for decades, ask specifically about acid-free or buffered liner options and obtain the material declaration — standard kraft is not automatically archival.</li>
  </ul>
  <p class="disclaimer">Weights and board grades are planning guides. Confirm filled weight, ECT, stack height and any archival requirement on an approved sample. MOQ 5,000 units per design.</p>
</div></div></section>
'''

# ---------------------------------------------------------------------------
# 8. CHINA TOP10 — verifiable factory onboarding checklist
# ---------------------------------------------------------------------------
MODULES['resources/top-carton-box-manufacturers-china.html'] = '''
<section><div class="container article"><div class="answer-box">
  <h2>China supplier onboarding checklist before deposit</h2>
  <p>Use the same document set for every Chinese carton factory you shortlist — including us. A supplier who can answer all eight items quickly is easier to manage than one with a lower headline price and vague documentation.</p>
  <div class="table-scroll"><table>
    <thead><tr><th>#</th><th>Item to request</th><th>What a complete answer includes</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>Business registration and export eligibility</td><td>Legal entity name matching the contract and invoice; customs / foreign-trade registration</td></tr>
      <tr><td>2</td><td>Board specification sheet</td><td>Liner and medium basis weight, flute, caliper, ECT or burst, recycled content</td></tr>
      <tr><td>3</td><td>Test reports with traceable numbers</td><td>Issuing laboratory, report number, date, tested box size and board grade</td></tr>
      <tr><td>4</td><td>Approved physical sample and dieline</td><td>Signed sample record, internal dimensions, print proof and fold/glue details</td></tr>
      <tr><td>5</td><td>Quality control and inspection plan</td><td>AQL level, dimensional tolerance, moisture limits and pre-shipment inspection option</td></tr>
      <tr><td>6</td><td>Tooling and plate ownership</td><td>Whether dies and plates are charged once, who holds them, and release terms</td></tr>
      <tr><td>7</td><td>Export documents and Incoterms</td><td>Commercial invoice, packing list, B/L, certificate of origin where applicable, named port</td></tr>
      <tr><td>8</td><td>Claim and re-order terms</td><td>Transit-damage claim window, lead time for repeat orders, MOQ per design</td></tr>
    </tbody>
  </table></div>
  <p><strong>Red flag:</strong> a quotation that states only "custom size, best price" with no board grade, no test method and no MOQ definition cannot be compared against any other offer.</p>
  <p class="disclaimer">This is a buyer verification checklist, not a claim of specific certificates held by Corruline. Request current documents for your order and verify report numbers with the issuing body.</p>
</div></div></section>
'''


CITATIONS = {
    'resources/types-of-flutes-in-corrugated-boxes.html': 'Corruline, "Standard flute profiles and selection matrix"',
    'resources/ect-vs-burst.html': 'Corruline, "ECT vs Burst Test and McKee box compression calculator"',
    'resources/cost-factors.html': 'Corruline, "How a corrugated box quotation changes with order quantity"',
    'resources/top-carton-box-manufacturers-china.html': 'Corruline, "China carton supplier onboarding checklist"',
    'resources/top-shoe-box-manufacturers.html': 'Corruline, "Shoe box structure decision matrix"',
    'resources/top-fruit-packaging-companies.html': 'Corruline, "Fruit-to-pack matching matrix"',
    'resources/top-corrugated-file-box-manufacturers.html': 'Corruline, "Archive file box specification matrix"',
}


def citation_block(path):
    """Copyable attribution block that makes it easy for others to link the asset."""
    label = CITATIONS.get(path)
    if not label:
        return ''
    url = 'https://corruline.com/' + path[:-5] if path != 'index.html' else 'https://corruline.com/'
    cite = '%s — %s' % (label, url)
    return '''
<div class="answer-box" style="margin-top:24px">
  <h3>Reference this resource</h3>
  <p>Feel free to link to this page in a buyer guide, technical article or course material. Suggested attribution:</p>
  <code id="cite-text" style="display:block;padding:12px;background:#f7f4ee;border-radius:6px;font-size:13px;white-space:pre-wrap">%s</code>
  <button class="btn btn-outline btn-sm" type="button" style="margin-top:12px" onclick="navigator.clipboard&&navigator.clipboard.writeText(document.getElementById('cite-text').textContent)">Copy citation</button>
</div>
''' % cite


def apply_deepen(path, body):
    """Insert the page-specific module and citation block before the closing quote CTA band."""
    module = MODULES.get(path, '') + citation_block(path)
    if not module:
        return body
    marker = '<section class="tint"><div class="container"><div class="cta-band">'
    idx = body.rfind(marker)
    if idx != -1:
        return body[:idx] + module + '\n' + body[idx:]
    return body + '\n' + module
