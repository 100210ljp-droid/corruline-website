# -*- coding: utf-8 -*-
"""Content and HTML builder for 'How Much Weight Can a Corrugated Box Hold?'.

Scenario-first answer to the most common buyer question: certified gross weight
per box vs allowable bottom-box stack load, time/humidity creep, four failure
modes, and a reverse calculator for maximum safe stack height and filled weight.
Planning figures are industry ranges; final specification is confirmed on a
physical packed sample per order.
"""

import json

FAQ = [
    ["How much weight can a standard corrugated box hold?",
     "There are two different answers. Under conventional North American carrier classification, a standard single wall 32 ECT RSC is certified for 65 lb (29.5 kg) gross weight including the box. Its bottom-box stacking load is a separate number: for a 40 x 30 x 25 cm box at a safety factor of 3, the McKee estimate gives roughly 72 kg on the bottom box. The usable weight per box in a stack is the lower of those two limits after applying the stacking calculation."],
    ["Why can't you give one weight limit for all corrugated boxes?",
     "Because box strength depends on board grade (ECT or burst), flute and wall count, box perimeter and height, flute direction, contents support, stack height, storage duration and humidity. A 32 ECT box can be rated for 29.5 kg on its own yet fail under a 5-high pallet stack in a humid warehouse, while a bigger, taller carton of the same grade behaves differently again."],
    ["Is the gross weight on the Box Maker's Certificate a stacking limit?",
     "No. The certified gross weight is the maximum weight of the box plus its contents for carrier acceptance under rules such as UFC Rule 41 / NMFC Item 222. It does not say how many boxes can be stacked on top. Stacking capacity comes from box compression strength (BCT) divided by a safety factor that accounts for humidity, duration and handling."],
    ["What is a realistic safe stacking safety factor?",
     "Industry planning ranges are roughly 1.6–2.0 for short, dry warehouse storage, 2.0–2.5 for road distribution and 2.5–4.0 for long or humid ocean storage. Corrugated board creeps under constant load (published engineering figures suggest about 65% compression retention after 30 days and 55% after 90 days) and loses strength as moisture rises. Use a higher factor for long or humid routes and confirm with a static stack test."],
    ["How much does humidity reduce box strength?",
     "Water weakens the hydrogen bonds between paper fibres. Published engineering ranges put the loss at roughly 5–8% compression strength per 1 percentage point rise in board moisture content, and 35–50% lower compression at around 85% relative humidity compared with dry conditions. For sea freight, specify moisture-resistant liners, desiccants and a higher safety factor."],
    ["Can I just double the board thickness to double the weight capacity?",
     "No. Compression strength follows the McKee relationship BCT ≈ 5.19 × ECT × √(Z × t), so it scales with the square root of board caliper and perimeter, not linearly. Doubling ECT roughly doubles BCT; doubling caliper alone increases it by about 41%. Liner grade, box design, flute direction and ventilation also matter."],
    ["How do I find out the real weight limit of my box?",
     "Use a three-step check: read the Box Maker's Certificate for certified gross weight, estimate bottom-box compression with the McKee equation and a route-appropriate safety factor, then validate a physical packed sample with a top-to-bottom compression test (ASTM D642 / ISO 12048) or a static loaded stack test (ISO 2234) under your real duration and humidity."],
    ["What if my contents are glass bottles or metal cans?",
     "Rigid contents can carry a share of the vertical load, but they also create hard point loads and can rupture the liner or push through the flaps when the box is dropped. For glass and cans, use fitted partitions or pads, verify both stacked compression and drop performance, and do not assume the empty-box BCT alone describes the packed carton."],
]

# label, wall, ECT lb/in, caliper cm, certified gross lb, certified gross kg
BOARDS = [
    ["E flute single wall, 26 ECT (micro-flute)", "Single", 26, 0.14, 35],
    ["B flute single wall, 32 ECT", "Single", 32, 0.28, 65],
    ["C flute single wall, 32 ECT", "Single", 32, 0.38, 65],
    ["C flute single wall, 44 ECT", "Single", 44, 0.40, 95],
    ["EB double wall, 42 ECT", "Double", 42, 0.42, 80],
    ["BC double wall, 48 ECT", "Double", 48, 0.65, 100],
    ["BC double wall, 61 ECT", "Double", 61, 0.70, 140],
    ["AB double wall, 71 ECT", "Double", 71, 0.78, 160],
]


def build_body(prefix, esc):
    e = esc

    lead = (
        "<p class=\"lead\">The honest answer is: <strong>it depends on two different limits</strong> — how much "
        "one box may weigh, and how much weight the bottom box can carry in a stack. This guide gives "
        "direct numbers by board grade and route, explains why the same box can pass one test and fail "
        "another, and lets you reverse-calculate your maximum safe stack height and filled weight.</p>"
    )

    answer = """
<div class="answer-box">
  <h2>Short answer: typical weight limits</h2>
  <div class="table-scroll"><table>
  <thead><tr><th>Box / board</th><th>Certified gross weight (box + contents)</th><th>Typical use</th></tr></thead>
  <tbody>
    <tr><td>Light E/B mailer (26–32 ECT, single wall)</td><td><strong>16–29.5 kg</strong> (35–65 lb); small mailers often limited to 2–5 kg by drop performance</td><td>Apparel, 3C accessories, DTC parcels</td></tr>
    <tr><td>Standard C flute RSC, <strong>32 ECT</strong> single wall</td><td><strong>29.5 kg</strong> (65 lb) &plusmn; size limit L+W+H &le; 75 in</td><td>General e-commerce and retail shipping</td></tr>
    <tr><td>Heavy C flute RSC, <strong>44 ECT</strong> single wall</td><td><strong>43 kg</strong> (95 lb)</td><td>Dense goods, heavier parcels</td></tr>
    <tr><td><strong>BC double wall, 48 ECT</strong></td><td><strong>45 kg</strong> (100 lb)</td><td>Export cartons, fragile or palletised goods</td></tr>
    <tr><td><strong>BC double wall, 61 ECT</strong></td><td><strong>64 kg</strong> (140 lb)</td><td>Industrial parts, long or tall stacks</td></tr>
    <tr><td><strong>Heavy double wall, 82 ECT</strong></td><td><strong>82 kg</strong> (180 lb)</td><td>Bulk and heavy industrial freight</td></tr>
  </tbody></table></div>
  <p><strong>These are per-box certified gross weights, not stacking capacities.</strong> In a stack, each
  bottom box also carries every box above it. For a 40 &times; 30 &times; 25 cm C flute 32 ECT carton,
  the McKee estimate is about <strong>216 kgf</strong> short-term compression; after a safety factor of 3
  the allowable load on the bottom box is roughly <strong>72 kg</strong>. If each box weighs 20 kg, that
  means at most 4 boxes high (3 above the bottom box) — even though 20 kg is well under the 29.5 kg
  certified gross weight.</p>
</div>"""

    diagram = """
<h2 id="stack-load">What the bottom box actually carries</h2>
<p>Stack load grows linearly with the number of boxes above, while the box's resistance grows only with
the square root of its perimeter and board caliper. That mismatch is why tall stacks fail long before
each individual box reaches its certified gross weight.</p>
<figure style="margin:18px 0;overflow-x:auto">
<svg viewBox="0 0 680 390" width="100%" style="max-width:680px;display:block;margin:0 auto;font-family:Arial,sans-serif" role="img" aria-label="Diagram of a five-box stack showing 12 kg per box and 48 kg cumulative load on the bottom box, with column buckling and time-humidity reduction noted">
  <rect x="0" y="0" width="680" height="390" rx="10" fill="#faf8f4"/>
  <text x="24" y="30" font-size="14" font-weight="700" fill="#2c3e50">STACK LOAD ON THE BOTTOM BOX</text>
  <text x="24" y="50" font-size="12" fill="#5b6673">Example: 12 kg filled weight per box, 5 layers high</text>
  <!-- stacked boxes -->
  <g stroke="#8a6a43" stroke-width="2" fill="#f3e5d0">
    <rect x="70" y="70" width="180" height="42" rx="3"/>
    <rect x="70" y="116" width="180" height="42" rx="3"/>
    <rect x="70" y="162" width="180" height="42" rx="3"/>
    <rect x="70" y="208" width="180" height="42" rx="3"/>
    <rect x="70" y="254" width="180" height="46" rx="3" fill="#e2c89f"/>
  </g>
  <g font-size="12" fill="#2c3e50" text-anchor="middle">
    <text x="160" y="96">Layer 5 · 12 kg</text>
    <text x="160" y="142">Layer 4 · 12 kg</text>
    <text x="160" y="188">Layer 3 · 12 kg</text>
    <text x="160" y="234">Layer 2 · 12 kg</text>
    <text x="160" y="282" font-weight="700">Layer 1 · 12 kg + 48 kg above</text>
  </g>
  <path d="M270 277 L330 277" stroke="#b04a35" stroke-width="2"/>
  <path d="M325 271 L334 277 L325 283 Z" fill="#b04a35"/>
  <rect x="340" y="240" width="310" height="74" rx="8" fill="#ffffff" stroke="#d8ccb8"/>
  <text x="356" y="264" font-size="13" font-weight="700" fill="#b04a35">48 kg static load, before safety factor</text>
  <text x="356" y="285" font-size="12" fill="#5b6673">With SF 3.0 → bottom box needs</text>
  <text x="356" y="304" font-size="13" font-weight="700" fill="#2c3e50">BCT ≥ 144 kgf (short-term lab value)</text>
  <!-- right explanation boxes -->
  <rect x="340" y="70" width="310" height="72" rx="8" fill="#ffffff" stroke="#d8ccb8"/>
  <text x="356" y="94" font-size="13" font-weight="700" fill="#2c3e50">1. Vertical flute columns</text>
  <text x="356" y="114" font-size="12" fill="#5b6673">Flutes act as tiny columns; stacking along</text>
  <text x="356" y="130" font-size="12" fill="#5b6673">the flute direction resists buckling.</text>
  <rect x="340" y="152" width="310" height="72" rx="8" fill="#ffffff" stroke="#d8ccb8"/>
  <text x="356" y="176" font-size="13" font-weight="700" fill="#2c3e50">2. Time: board creeps</text>
  <text x="356" y="196" font-size="12" fill="#5b6673">Loaded stacks retain roughly 65% strength</text>
  <text x="356" y="212" font-size="12" fill="#5b6673">after 30 days and 55% after 90 days.</text>
  <rect x="340" y="326" width="310" height="48" rx="8" fill="#e8f0e6"/>
  <text x="356" y="347" font-size="12" font-weight="700" fill="#2f5d34">3. Humidity multiplies the loss</text>
  <text x="356" y="365" font-size="12" fill="#2f5d34">85% RH can cut compression 35–50% more.</text>
  <text x="24" y="372" font-size="11" fill="#64748b">One box = 12 kg is not the question; how many boxes sit on it, for how long and in what climate is.</text>
</svg>
<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">The bottom box carries (layers &minus; 1) &times; filled weight. Safety factors convert short-term laboratory BCT into a dependable long-term stacking load.</figcaption>
</figure>"""

    quick = """
<h2 id="two-limits">Two limits, one answer: gross weight vs stacking load</h2>
<div class="table-scroll"><table>
<thead><tr><th>Question</th><th>Metric</th><th>How it is obtained</th><th>What it does <em>not</em> tell you</th></tr></thead>
<tbody>
<tr><td>How heavy may one packed box be?</td><td><strong>Certified gross weight</strong> (box + contents)</td><td>Box Maker's Certificate / carrier rules such as UFC Rule 41 &amp; NMFC Item 222</td><td>How many boxes can be stacked; drop and puncture resistance</td></tr>
<tr><td>How much can the bottom box carry in a stack?</td><td><strong>Allowable bottom-box load</strong> = BCT &divide; safety factor</td><td>Compression test (ASTM D642 / ISO 12048) or McKee estimate, then derate for time and humidity</td><td>Carrier acceptance of a single heavy carton</td></tr>
<tr><td>Will it survive handling and transit?</td><td><strong>Burst / puncture / drop performance</strong></td><td>Mullen burst (TAPPI T 403) and ISTA parcel tests</td><td>Static stacking capacity</td></tr>
</tbody></table></div>
<p><strong>Worked table:</strong> indicative compression values for a <strong>40 &times; 30 &times; 25 cm</strong>
regular slotted carton using the McKee screening equation and a safety factor of 3 (dry, short-term
warehouse planning). The binding weight limit is always the lower applicable figure.</p>
<div class="table-scroll"><table>
<thead><tr><th>Board (example)</th><th>Certified gross weight</th><th>Est. BCT (kgf)</th><th>Allowable bottom-box load (SF 3)</th><th>What governs a 5-layer stack at 12 kg/box?</th></tr></thead>
<tbody>
<tr><td>E flute 26 ECT single wall</td><td>16 kg (35 lb)</td><td>~107</td><td>~36 kg</td><td><strong>Gross weight</strong> (16 kg &lt; 36 kg stack allowance, but micro-flute certificate is lower)</td></tr>
<tr><td>C flute 32 ECT single wall</td><td>29.5 kg (65 lb)</td><td>~216</td><td>~72 kg</td><td><strong>Stack</strong> — 48 kg static load passes at SF 3</td></tr>
<tr><td>C flute 44 ECT single wall</td><td>43 kg (95 lb)</td><td>~305</td><td>~102 kg</td><td><strong>Stack</strong> — comfortable reserve for 5 layers</td></tr>
<tr><td>BC double wall 48 ECT</td><td>45 kg (100 lb)</td><td>~424</td><td>~141 kg</td><td><strong>Stack</strong> — reserve for humid sea freight</td></tr>
<tr><td>BC double wall 61 ECT</td><td>64 kg (140 lb)</td><td>~560</td><td>~187 kg</td><td><strong>Stack</strong> — heavy industrial pallet loads</td></tr>
</tbody></table></div>
<p class="disclaimer">Estimates use BCT &asymp; 5.19 &times; ECT(lb/in) &times; &radic;(Z(in) &times; t(in)), with Z = 2(L+W),
converted at 1 lbf = 0.4536 kgf. They assume a dry, squarely stacked, undamaged RSC with vertical
flutes. Actual results vary with liner weights, box height, hand holes, print, moisture and stacking
alignment — confirm on a physical sample.</p>"""

    why = """
<h2 id="why-it-varies">Why the same grade behaves differently in real life</h2>
<ol>
  <li><strong>Box perimeter and caliper (the McKee effect).</strong> BCT &asymp; 5.19 &times; ECT &times;
  &radic;(Z &times; t), where Z is the base perimeter and t is board caliper. A larger base gives more
  column wall, but compression only rises with the <em>square root</em> of perimeter and thickness;
  doubling ECT roughly doubles BCT, while doubling caliper alone adds only about 41%.</li>
  <li><strong>Box height and aspect ratio.</strong> Tall, narrow cartons buckle more easily under top
  load than squat ones; very tall boxes also lose effective compression. Check tall or unusual formats
  with a physical compression test rather than relying on a table.</li>
  <li><strong>Flute direction and stack alignment.</strong> Flutes must run vertically in an upright
  box. Side-stacking, pallet overhang or offset stacks introduce bending and cut the usable load
  sharply — a 15% alignment derating is a common planning allowance.</li>
  <li><strong>Time (creep).</strong> Corrugated board is viscoelastic: under constant load it deforms
  slowly. Published engineering figures suggest a loaded stack retains roughly 65% of its short-term
  compression after 30 days and 55% after 90 days. Lab BCT is an ultimate short-term value, not a
  permanent warehouse rating.</li>
  <li><strong>Moisture and temperature.</strong> Board moisture content rising by 1 percentage point
  can reduce compression by roughly 5–8%; at around 85% relative humidity, compression can be 35–50%
  below dry-condition values. Sea containers with condensation and cold-chain environments are the
  highest-risk cases; our <a href="@@PREFIX@@resources/insulated-shipping-boxes-spec">insulated shipping boxes guide</a>
  covers the corrugated outer carton and moisture-control specification for chilled parcels.</li>
  <li><strong>Contents and closure.</strong> Rigid contents (bottles, cans) can share vertical load
  but create point loads; soft contents do not reinforce the walls. Weak tape, poorly aligned flaps,
  hand holes and heavy printing or deep creasing all reduce effective BCT.</li>
</ol>

<h2 id="failure-modes">Four ways a box fails — and the fix for each</h2>
<div class="table-scroll"><table>
<thead><tr><th>Failure mode</th><th>What you see</th><th>Typical cause</th><th>Fix</th></tr></thead>
<tbody>
<tr><td><strong>Wall buckling / stack collapse</strong></td><td>Side walls bow inward, bottom layer crushes</td><td>BCT below cumulative stack load &times; safety factor, or horizontal flutes</td><td>Raise ECT, step up to double wall, reduce stack height, keep flutes vertical</td></tr>
<tr><td><strong>Burst / puncture</strong></td><td>Liner tears at a corner or edge after handling</td><td>Low burst grade, dense point loads, rough parcel sorting</td><td>Specify burst class or higher liner gsm; add edge pads or an inner carton</td></tr>
<tr><td><strong>Drop / corner impact</strong></td><td>Crushed corner, split seam, damaged contents</td><td>Insufficient cushioning for product fragility</td><td>Add die-cut inserts, pads or partitions; upgrade flute/cushioning</td></tr>
<tr><td><strong>Humidity creep</strong></td><td>Stack slowly settles, pallet leans or collapses after weeks</td><td>High moisture, long storage, low safety factor</td><td>Moisture-resistant liner, desiccant, higher safety factor, lower stack</td></tr>
</tbody></table></div>"""

    # Interactive reverse calculator
    board_options = "".join('<option value="%d">%s</option>' % (i, e(b[0])) for i, b in enumerate(BOARDS))
    board_data = json.dumps([[b[1], b[2], b[3], b[4]] for b in BOARDS])

    calc = """
<h2 id="reverse-calculator">Reverse calculator: max stack layers &amp; max filled weight</h2>
<p>Unlike a simple "is this box strong enough?" check, this tool reverse-calculates the two numbers
buyers actually need: <strong>how many layers you can safely stack</strong> and <strong>how much you can
put in each box</strong> for your chosen board, box size, route and storage condition.</p>
<div class="answer-box">
  <div class="form-grid" style="grid-template-columns:repeat(auto-fit,minmax(155px,1fr))">
    <label>Board / grade<select id="wc-board">%s</select></label>
    <label>Inside length (cm)<input id="wc-l" type="number" min="5" max="200" step="1" value="40"></label>
    <label>Inside width (cm)<input id="wc-w" type="number" min="5" max="200" step="1" value="30"></label>
    <label>Filled weight per box (kg)<input id="wc-kg" type="number" min="0.2" max="200" step="0.5" value="12"></label>
    <label>Planned stack layers<input id="wc-st" type="number" min="1" max="20" step="1" value="5"></label>
    <label>Route &amp; storage<select id="wc-cond">
      <option value="2.0">Dry, short storage (&lt;30 days) · SF 2.0</option>
      <option value="3.0" selected>Normal warehouse (30–90 days) · SF 3.0</option>
      <option value="4.0">Long warehouse or humid road · SF 4.0</option>
      <option value="5.0">Humid sea freight / cold chain · SF 5.0</option>
    </select></label>
    <label>Stack alignment<select id="wc-align">
      <option value="1.0" selected>Square, aligned on pallet</option>
      <option value="0.85">Offset / mixed footprint or overhang</option>
    </select></label>
  </div>
  <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
    <button class="btn btn-primary" type="button" onclick="corrulineWeightCheck()">Check capacity &amp; limits</button>
    <button class="btn btn-outline" type="button" onclick="corrulineWeightCopy()">Copy RFQ line</button>
  </div>
  <div id="wc-out" style="margin-top:16px;line-height:1.7"></div>
  <p class="disclaimer" style="margin-top:10px">McKee screening estimate for a regular slotted carton with vertical flutes and uniformly distributed load. It does not replace ASTM D642 / ISO 12048 compression testing or a packed static stack test under your actual duration and humidity. MOQ 5,000 units per design.</p>
</div>
<script>
var CORRULINE_WC_BOARDS = @@BOARDS@@;
function corrulineWeightCheck(){
  var bi=parseInt(document.getElementById('wc-board').value,10);
  if(isNaN(bi))bi=3;
  var L=parseFloat(document.getElementById('wc-l').value)||40,
      W=parseFloat(document.getElementById('wc-w').value)||30,
      kg=parseFloat(document.getElementById('wc-kg').value)||12,
      st=parseFloat(document.getElementById('wc-st').value)||5,
      sf=parseFloat(document.getElementById('wc-cond').value)||3,
      align=parseFloat(document.getElementById('wc-align').value)||1;
  var b=CORRULINE_WC_BOARDS[bi]||CORRULINE_WC_BOARDS[3], ect=b[1], tcm=b[2], grossKg=b[3]*0.453592;
  var Zcm=2*(L+W), Zin=Zcm/2.54, tin=tcm/2.54;
  var bctLbf=5.19*ect*Math.sqrt(Zin*tin), bctKg=bctLbf*0.453592;
  var effBct=bctKg*align, allow=effBct/sf;
  var stackLoad=kg*Math.max(st-1,0);
  var maxLayers=kg>0 ? Math.floor(allow/kg)+1 : 99;
  var maxKg=st>1 ? allow/(st-1) : Math.min(grossKg,allow);
  var grossPass=kg<=grossKg;
  var stackPass=stackLoad<=allow;
  var verdict=(grossPass&&stackPass)?'PASS':'FAIL';
  var badge=verdict==='PASS'?'#2f5d34':'#b04a35';
  var diag='';
  if(!grossPass && !stackPass)diag='Both limits fail: the filled box exceeds the certified gross weight AND the stack exceeds the allowable bottom-box load. Move to a higher-grade or double wall board, or reduce contents weight and stack height.';
  else if(!grossPass)diag='Single-box gross weight fails: the carrier certificate allows '+grossKg.toFixed(1)+' kg including the box. Stacking strength is not the bottleneck here — reduce contents weight or specify a higher certified grade.';
  else if(!stackPass)diag='Stacking fails while single-box weight passes: '+stackLoad.toFixed(1)+' kg on the bottom box exceeds the '+allow.toFixed(1)+' kg allowable load after safety factor '+sf.toFixed(1)+'. Reduce stack layers, raise ECT, move to double wall, or shorten storage / control humidity.';
  else diag='Both checks pass, but confirm the binding margin: gross weight '+grossKg.toFixed(1)+' kg vs allowable bottom-box load '+allow.toFixed(1)+' kg. Validate on a packed sample.';
  var brief='Corruline capacity check — Box '+L+' x '+W+' cm, '+document.getElementById('wc-board').selectedOptions[0].text+
    '; filled '+kg+' kg/box; '+st+' layers; SF '+sf.toFixed(1)+'; alignment '+align.toFixed(2)+
    '. Certified gross '+grossKg.toFixed(1)+' kg ('+(grossPass?'PASS':'FAIL')+
    '); est. BCT '+bctKg.toFixed(0)+' kgf; allowable bottom load '+allow.toFixed(1)+' kg; bottom load '+stackLoad.toFixed(1)+' kg ('+
    (stackPass?'PASS':'FAIL')+'); max safe layers '+maxLayers+'; max filled weight at '+st+' layers '+maxKg.toFixed(1)+' kg. MOQ 5,000 units per design.';
  document.getElementById('wc-out').innerHTML=
    '<div class="answer-box" style="background:#f7f4ee;margin:0">'+
    '<strong>Overall screening verdict:</strong> <span style="font-size:20px;font-weight:700;color:'+badge+'">'+verdict+'</span><br><br>'+
    '<strong>Certified gross weight:</strong> '+grossKg.toFixed(1)+' kg ('+(grossPass?'PASS':'OVER')+')<br>'+
    '<strong>Estimated BCT (short-term):</strong> '+bctKg.toFixed(0)+' kgf &nbsp;|&nbsp; <strong>Effective after alignment:</strong> '+effBct.toFixed(0)+' kgf<br>'+
    '<strong>Allowable bottom-box load (SF '+sf.toFixed(1)+'):</strong> '+allow.toFixed(1)+' kg &nbsp;|&nbsp; <strong>Actual stack load:</strong> '+stackLoad.toFixed(1)+' kg ('+(stackPass?'PASS':'OVER')+')<br>'+
    '<strong>Maximum safe stack layers:</strong> <span style="font-size:18px;font-weight:700;color:var(--navy)">'+maxLayers+'</span> at '+kg+' kg/box<br>'+
    '<strong>Maximum filled weight per box:</strong> <span style="font-size:18px;font-weight:700;color:var(--navy)">'+maxKg.toFixed(1)+' kg</span> at '+st+' layers (capped by certified gross weight)<br>'+
    '<p style="margin:10px 0 0"><strong>Diagnosis:</strong> '+diag+'</p>'+
    '<code style="display:block;white-space:pre-wrap;font-size:12px;margin-top:10px" id="wc-brief">'+brief+'</code></div>';
}
function corrulineWeightCopy(){
  var el=document.getElementById('wc-brief'); if(!el){corrulineWeightCheck();el=document.getElementById('wc-brief');}
  if(navigator.clipboard){navigator.clipboard.writeText(el.textContent);}
}
corrulineWeightCheck();
</script>""".replace("@@BOARDS@@", board_data) % board_options

    verify = """
<h2 id="verify">How to verify the real weight limit in 3 steps</h2>
<ol>
  <li><strong>Read the certificate.</strong> Ask for the Box Maker's Certificate or board spec sheet showing ECT (lb/in or kN/m), burst (lb/in&sup2; or kPa), minimum liner weights and certified maximum gross weight plus maximum L+W+H.</li>
  <li><strong>Check the stack calculation.</strong> Estimate BCT with the McKee equation, apply a safety factor matched to your duration and humidity (see the calculator above), and compare with (layers &minus; 1) &times; filled weight. For a written requirement, state the target BCT in kgf or lbf on the PO.</li>
  <li><strong>Test a real packed sample.</strong> Top-to-bottom compression per <strong>ASTM D642 / ISO 12048</strong> verifies short-term BCT; a static loaded stack test per <strong>ISO 2234</strong> checks long-term creep under your actual climate. For parcel routes, add drop and vibration testing (for example ISTA 3A) because compression alone does not predict handling damage.</li>
</ol>

<div class="answer-box">
  <h3>Rules of thumb worth remembering — and their limits</h3>
  <ul>
    <li><strong>"32 ECT means 65 lb"</strong> — true as a carrier gross-weight ceiling for standard single wall B/C flute, not as a stacking limit, and lower for E/F micro-flute.</li>
    <li><strong>"Double the ECT, double the strength"</strong> — a reasonable first approximation for BCT; doubling board thickness alone gives only about +41%.</li>
    <li><strong>"Safety factor 3"</strong> — a sensible dry-warehouse starting point; raise it to 4–5 for long or humid ocean routes.</li>
    <li><strong>"A higher grade fixes everything"</strong> — not if flutes lie horizontally, pallets overhang, contents are unrestrained or moisture is uncontrolled.</li>
  </ul>
</div>

<h2 id="rfq">Copy-paste RFQ specification line</h2>
<div class="answer-box">
<code style="display:block;white-space:pre-wrap;font-size:13px" id="weight-rfq">Inside dimensions: [L] x [W] x [H] mm
Filled weight per carton: [kg] including product and inserts
Stack requirement: [layers] layers on pallet; storage [days/weeks/months]
Route &amp; climate: [parcel / road warehouse / sea container; dry / humid / cold]
Certified gross weight required: [kg]
Target BCT / compression test: [kgf or lbf, test standard ASTM D642 or ISO 12048]
Board proposal: [e.g. C flute 32 ECT / BC double wall 48 ECT; flutes vertical]
Quantity: [MOQ 5,000 units per design] | Destination: [country / port]</code>
<div style="margin-top:12px;display:flex;gap:10px;flex-wrap:wrap">
  <button class="btn btn-outline btn-sm" type="button" onclick="navigator.clipboard&&navigator.clipboard.writeText(document.getElementById('weight-rfq').textContent)">Copy RFQ line</button>
  <a class="btn btn-primary btn-sm" href="quote.html">Send this specification</a>
</div>
</div>

<h2 id="related">Related capacity guides</h2>
<ul>
  <li><a href="resources/single-vs-double-wall-weight-capacity.html">Single Wall vs Double Wall: Weight Capacity by Board Grade</a> — full carrier grade tables and a dual gross-weight / stacking checker.</li>
  <li><a href="resources/ect-rating-chart.html">ECT Rating Chart: 32 / 40 / 44 ECT</a> — what ECT numbers mean and a side-by-side McKee comparison.</li>
  <li><a href="resources/ect-vs-burst.html">ECT vs Burst Strength</a> — the McKee equation and a single-grade compression calculator.</li>
  <li><a href="resources/how-to-choose-the-right-flute.html">How to Choose the Right Flute for Your Product</a> — match thickness, cushioning and print surface to your product.</li>
  <li><a href="resources/cost-factors.html">Custom Box Cost Factors</a> — how board grade and quantity drive price.</li>
  <li><a href="@@PREFIX@@resources/double-wall-corrugated-boxes-upgrade.html">Double Wall Corrugated Boxes: When Does the Upgrade Pay Off?</a> — a worked stack-load screening example and hidden freight costs.</li>
  <li><a href="@@PREFIX@@resources/gaylord-box-bulk-buyers-guide.html">What Is a Gaylord Box? A Guide for Bulk Material Buyers</a> — load verification for pallet-sized bulk bins.</li>
</ul>"""

    faq_html = '<h2>FAQ</h2>' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + answer + diagram + quick + why + calc + verify + faq_html).replace("@@PREFIX@@", prefix).replace(
        'href="resources/', 'href="' + prefix + 'resources/').replace(
        'href="quote', 'href="' + prefix + 'quote')
