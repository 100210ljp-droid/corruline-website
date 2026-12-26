# -*- coding: utf-8 -*-
"""Content and HTML builder for the 'Single Wall vs Double Wall: Weight Capacity by Board Grade' guide.

Technical explainer, not a supplier ranking. Gross-weight and size limits are
drawn from long-standing North American carrier classification tables
(UFC Rule 41 / NMFC Item 222, Box Maker's Certificate). Stacking estimates use
the simplified McKee relationship. Both are planning guidance only; specifications,
test values and acceptance criteria are confirmed on a physical sample per order.
"""

import json

FAQ = [
    ["How much weight can a single wall corrugated box hold?",
     "Under conventional North American carrier classification, single wall boxes range from 20 lb (23 ECT / 125 lb burst) to 120 lb (55 ECT / 350 lb burst) gross weight, including the box itself. The most common grades are 32 ECT at 65 lb (29.5 kg), 40 ECT at 80 lb (36 kg) and 44 ECT at 95 lb (43 kg). These are per-box certified gross-weight ceilings, not stacking capacities and not guarantees for every route."],
    ["How much weight can a double wall corrugated box hold?",
     "Conventional double wall grades start at 42 ECT (200 lb burst, 80 lb / 36 kg gross) and run through 48 ECT (275 lb burst, 100 lb / 45 kg), 51 ECT (350 lb burst, 120 lb / 54 kg), 61 ECT (400 lb burst, 140 lb / 64 kg), 71 ECT (160 lb / 73 kg) and 82 ECT (180 lb / 82 kg). Double wall adds a second flute layer and third liner, improving puncture, cushioning and stacking reserve as well as gross-weight allowance."],
    ["Is double wall always stronger than single wall at the same ECT?",
     "Yes, in board thickness, cushioning, puncture resistance and estimated box compression. Because double wall board is thicker (typically 6-8 mm versus 3-4 mm), the McKee relationship gives a higher BCT even at the same ECT value. Certification tables rarely list the same ECT for both walls, so do not compare a single wall and double wall grade by the ECT number alone."],
    ["Why does 44 ECT single wall have a higher gross-weight limit than 42 ECT double wall?",
     "Because the carrier tables pair gross-weight limits with the grade's burst class and minimum facing weights: 44 ECT single wall sits in the 275 lb burst class (95 lb gross), while 42 ECT double wall is the lighter 200 lb burst class (80 lb gross). That does not mean 44 ECT single wall is better for every job: double wall adds a second liner and flute layer that help with puncture, large box panels and long pallet stacks."],
    ["What is the difference between weight capacity and stacking capacity?",
     "The certified gross weight on the Box Maker's Certificate is the maximum contents plus box for one carton under carrier classification. Stacking capacity is the load the bottom box can carry from all cartons above it, governed by Box Compression Test (BCT), box perimeter, caliper, safety factor, humidity and storage duration. A box rated for 65 lb gross may fail under a 65 lb stack on top of it if the stack is tall or humid."],
    ["When should I switch from single wall to double wall?",
     "Consider double wall when packed weight approaches 30-35 kg (65-80 lb), when the carton is large or long, when pallets are stacked high or stored for weeks, for sea freight and humid warehouses, for dense or sharp contents that can puncture a single liner, and for LTL or forklift handling. Use a physical sample and stack or compression test to confirm the change."],
    ["Does double wall cost more and take more shipping space?",
     "Typically yes: double wall uses more paper (a common planning range is roughly 25-40% above equivalent single wall board) and is about 6-8 mm thick instead of 3-4 mm. Flat-packed cartons consume more container volume, so unit price plus freight per carton should be compared together. Right-sizing the box often saves more than downgrading the board."],
    ["Can I use the same ECT for E flute and C flute boxes?",
     "The ECT number can be the same, but the board caliper, cushioning and certified gross-weight limit differ. Under carrier tables, E/F flute 32 ECT is listed at 50 lb gross with a 60 in combined size limit, versus 65 lb and 75 in for standard single wall 32 ECT. Always confirm the flute, caliper and the certificate together, not the ECT number alone."],
]

# Grade comparison: construction, ECT, burst, min facings (lb/1000 sq ft), max gross (lb), max gross (kg), max L+W+H (in), typical use
SINGLE = [
    ["23 ECT", "125 lb", "52", "20 lb", "9 kg", "40 in", "Light inner cartons and inserts"],
    ["26 ECT", "150 lb", "66", "35 lb", "16 kg", "50 in", "Light retail, food and micro-flute boxes"],
    ["29 ECT", "175 lb", "75", "50 lb", "23 kg", "60 in", "Apparel and medium consumer goods"],
    ["32 ECT", "200 lb", "84", "65 lb", "29.5 kg", "75 in", "Standard e-commerce and retail shipping"],
    ["40 ECT", "250 lb", "111", "80 lb", "36 kg", "85 in", "Denser products and longer cartons"],
    ["44 ECT", "275 lb", "138", "95 lb", "43 kg", "95 in*", "Heavy single-wall goods and pallet stacks"],
    ["55 ECT", "350 lb", "180", "120 lb", "54 kg", "105 in", "Maximum common single wall grade"],
]

DOUBLE = [
    ["42 ECT", "200 lb", "92", "80 lb", "36 kg", "85 in", "Light double wall for stacking over strength"],
    ["48 ECT", "275 lb", "110", "100 lb", "45 kg", "95 in", "Heavy, fragile or LTL shipments"],
    ["51 ECT", "350 lb", "126", "120 lb", "54 kg", "105 in", "Industrial parts and dense bulk cases"],
    ["61 ECT", "400 lb", "180", "140 lb", "64 kg", "110 in", "Export and heavy palletised freight"],
    ["71 ECT", "500 lb", "222", "160 lb", "73 kg", "115 in", "Very heavy or high-value dense freight"],
    ["82 ECT", "600 lb", "270", "180 lb", "82 kg", "120 in", "Heavy industrial and bulk containers"],
]

# Candidate boards for the interactive checker: label, wall, ECT lb/in, caliper cm, gross lb, relative cost
CANDIDATES = [
    ["Single wall C flute, 32 ECT", "Single", 32, 0.38, 65, 1.00],
    ["Single wall C flute, 44 ECT", "Single", 44, 0.40, 95, 1.22],
    ["Double wall BC, 48 ECT", "Double", 48, 0.65, 100, 1.40],
    ["Double wall BC, 61 ECT", "Double", 61, 0.70, 140, 1.70],
]


def build_body(prefix, esc):
    e = esc

    lead = (
        "<p class=\"lead\">Single wall and double wall boxes are not separated by a single weight "
        "number. Each board grade carries a <strong>certified gross weight limit</strong> (contents "
        "plus box), while the load a bottom box survives in a pallet stack is a separate "
        "<strong>compression</strong> question. This guide puts both side by side by board grade so "
        "you can choose the lightest construction that survives your real handling, stacking and "
        "humidity conditions.</p>"
    )

    answer = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p><strong>Single wall</strong> covers roughly <strong>20-120 lb (9-54 kg)</strong> certified
  gross weight across 23-55 ECT; the workhorse is <strong>32 ECT at 65 lb (29.5 kg)</strong>, with
  44 ECT at 95 lb (43 kg) for heavy single-wall loads. <strong>Double wall</strong> starts at
  <strong>42 ECT / 80 lb (36 kg)</strong> and reaches <strong>82 ECT / 180 lb (82 kg)</strong>,
  with 48 ECT / 100 lb and 51 ECT / 120 lb as common export grades. Those figures are per-box
  gross-weight ceilings from carrier classification tables, <em>not</em> stacking limits. For
  tall pallet stacks, humid sea freight or dense, sharp contents, step up to double wall before
  pushing single wall to its maximum grade.</p>
</div>"""

    # Cross-section SVG: single wall vs double wall
    svg = """
<figure style="margin:20px 0;background:#fff;border:1px solid var(--line);border-radius:10px;padding:18px">
<svg viewBox="0 0 680 210" role="img" aria-label="Cross-section comparing single wall board with one flute and two liners against double wall board with two flutes and three liners" style="width:100%;height:auto;display:block">
  <title>Single wall vs double wall corrugated board construction</title>
  <rect x="0" y="0" width="680" height="210" fill="#ffffff"/>
  <text x="24" y="26" font-family="Arial,sans-serif" font-size="14" font-weight="700" fill="#16324f">SINGLE WALL</text>
  <text x="368" y="26" font-family="Arial,sans-serif" font-size="14" font-weight="700" fill="#16324f">DOUBLE WALL</text>
  <!-- Single wall: two liners + A wave -->
  <rect x="24" y="42" width="288" height="9" fill="#16324f"/>
  <rect x="24" y="92" width="288" height="9" fill="#16324f"/>
  <path d="M24 91 Q36 51 48 91 T72 91 T96 91 T120 91 T144 91 T168 91 T192 91 T216 91 T240 91 T264 91 T288 91 T312 91" fill="none" stroke="#d9a05b" stroke-width="3"/>
  <text x="24" y="126" font-family="Arial,sans-serif" font-size="12" fill="#33465a">2 liners + 1 flute layer &middot; typical caliper 2.5-4.0 mm (B / C flute)</text>
  <text x="24" y="146" font-family="Arial,sans-serif" font-size="12" fill="#64748b">Light to medium loads, parcel and general distribution</text>
  <!-- Double wall: three liners + two waves -->
  <rect x="368" y="42" width="288" height="8" fill="#16324f"/>
  <rect x="368" y="77" width="288" height="8" fill="#16324f"/>
  <rect x="368" y="112" width="288" height="8" fill="#16324f"/>
  <path d="M368 77 Q380 43 392 77 T416 77 T440 77 T464 77 T488 77 T512 77 T536 77 T560 77 T584 77 T608 77 T632 77 T656 77" fill="none" stroke="#d9a05b" stroke-width="3"/>
  <path d="M368 112 Q374 85 380 112 T392 112 T404 112 T416 112 T428 112 T440 112 T452 112 T464 112 T476 112 T488 112 T500 112 T512 112 T524 112 T536 112 T548 112 T560 112 T572 112 T584 112 T596 112 T608 112 T620 112 T632 112 T644 112 T656 112" fill="none" stroke="#d9a05b" stroke-width="3"/>
  <text x="368" y="146" font-family="Arial,sans-serif" font-size="12" fill="#33465a">3 liners + 2 flute layers &middot; typical caliper 6.0-8.0 mm (BC / AB)</text>
  <text x="368" y="166" font-family="Arial,sans-serif" font-size="12" fill="#64748b">Heavier loads, high stacks, sea freight and puncture resistance</text>
  <line x1="330" y1="40" x2="330" y2="170" stroke="#e5e1d9" stroke-width="2"/>
  <text x="24" y="194" font-family="Arial,sans-serif" font-size="11" fill="#64748b">Board thickness and liner count change both certified gross weight and finished box compression (BCT).</text>
</svg>
<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">Double wall adds a third liner and a second flute layer, increasing thickness, puncture resistance and stacking strength.</figcaption>
</figure>"""

    meaning = """
<h2 id="two-capacities">Two different "weight capacities" buyers mix up</h2>
<div class="table-scroll"><table>
<thead><tr><th>What buyers ask</th><th>Actual measure</th><th>Where it comes from</th><th>What it does <em>not</em> tell you</th></tr></thead>
<tbody>
<tr><td><strong>How heavy can one box be?</strong></td><td>Certified <strong>gross weight</strong> of box + contents (lb or kg)</td><td>Box Maker's Certificate / carrier classification (UFC Rule 41, NMFC Item 222) for the board grade and size</td><td>How much weight can be stacked <em>on top</em> of it, or whether sharp contents will puncture it</td></tr>
<tr><td><strong>How much can a stack of boxes carry?</strong></td><td><strong>Box Compression Test (BCT)</strong> and allowable bottom-box load after a safety factor</td><td>Compression test (TAPPI T 804 / ISO 12048) or estimate via McKee: BCT &asymp; 5.19 &times; ECT &times; &radic;(Z &times; t)</td><td>Carrier acceptance, puncture or drop protection</td></tr>
</tbody></table></div>
<p>A 32 ECT single wall box certified to 65 lb gross does not automatically support 65 lb resting on
its top for a month in a humid warehouse. Conversely, a board that passes a high compression
test can still fail carrier rules if its gross-weight certificate does not cover the packed
weight. Specify and verify <strong>both</strong> for commercial shipments.</p>"""

    single_rows = "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % tuple(e(x) for x in row) for row in SINGLE
    )
    double_rows = "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % tuple(e(x) for x in row) for row in DOUBLE
    )
    tables = """
<h2 id="grade-tables">Weight capacity by board grade</h2>
<p>The tables below follow the conventional North American classification pairing of burst test,
minimum ECT, minimum combined facing weight, maximum gross weight of box plus contents, and
maximum combined outside dimensions (L + W + H). Use them as a specification starting point, then
confirm the certificate printed for your actual order.</p>
<h3 id="single-wall-table">Single wall (1 flute layer + 2 liners)</h3>
<div class="table-scroll"><table>
<thead><tr><th>ECT grade</th><th>Burst class</th><th>Min. combined facings (lb/MSF)</th><th>Max gross weight</th><th>In kg</th><th>Max L + W + H</th><th>Typical application</th></tr></thead>
<tbody>@@SINGLE@@</tbody></table></div>
<h3 id="double-wall-table">Double wall (2 flute layers + 3 liners)</h3>
<div class="table-scroll"><table>
<thead><tr><th>ECT grade</th><th>Burst class</th><th>Min. combined facings (lb/MSF)</th><th>Max gross weight</th><th>In kg</th><th>Max L + W + H</th><th>Typical application</th></tr></thead>
<tbody>@@DOUBLE@@</tbody></table></div>
<p class="disclaimer">*Published size limits for 44 ECT single wall vary by rule revision and source (commonly quoted 85-95 in); the certificate on the produced carton governs. Note also that E/F micro-flute boxes carry lower certified gross weights than standard B/C flute at the same ECT (for example 32 ECT E/F flute is commonly listed at 50 lb and 60 in combined size). Gross weights include the box and are not stacking limits or warranties.</p>
""".replace("@@SINGLE@@", single_rows).replace("@@DOUBLE@@", double_rows)

    compare = """
<h2 id="head-to-head">Single wall vs double wall: the comparisons that matter</h2>
<div class="table-scroll"><table>
<thead><tr><th>Comparison</th><th>Single wall</th><th>Double wall</th><th>What changes in practice</th></tr></thead>
<tbody>
<tr><td><strong>Construction</strong></td><td>2 liners + 1 flute, ~2.5-4.0 mm (B/C)</td><td>3 liners + 2 flutes, ~6.0-8.0 mm (BC/EB)</td><td>Extra liner and flute layer resist puncture, corner crush and panel bulging.</td></tr>
<tr><td><strong>Certified gross weight</strong></td><td>20-120 lb (9-54 kg), typical 32-44 ECT = 65-95 lb</td><td>80-180 lb (36-82 kg), typical 48-51 ECT = 100-120 lb</td><td>Double wall raises the practical ceiling for dense or heavy contents.</td></tr>
<tr><td><strong>Same burst class, 275#</strong></td><td>44 ECT, 95 lb gross</td><td>48 ECT, 100 lb gross</td><td>Double wall gains +5 lb gross plus much better puncture and stack reserve for only a modest ECT step.</td></tr>
<tr><td><strong>Lower ECT but two walls</strong></td><td>44 ECT single wall, 95 lb</td><td>42 ECT double wall, 80 lb</td><td>A higher single-wall ECT can carry more certified gross weight, but double wall still adds thickness and puncture protection; do not rank by ECT alone.</td></tr>
<tr><td><strong>Stacking estimate (McKee)</strong></td><td>BCT scales with ECT &times; &radic;(Z &times; t)</td><td>Larger t and usually higher ECT</td><td>At the same ECT and box size, moving from C (3.8 mm) to BC (6.5 mm) raises &radic;t by about 31% before the ECT increase.</td></tr>
<tr><td><strong>Material cost &amp; freight</strong></td><td>Lower board cost, thinner flat pack</td><td>Commonly ~25-40% more board, thicker flat pack</td><td>More paper and more container volume per carton; compare landed cost, not unit price only.</td></tr>
<tr><td><strong>Print &amp; handling</strong></td><td>Folds sharply; finer flutes print well</td><td>Stiffer, heavier, rougher fold lines</td><td>Double wall favours protection over print surface; fine single wall favours retail presentation.</td></tr>
</tbody></table></div>
<div class="note">Cost and caliper ranges are planning indications, not fixed quotes. Board recipe, liner basis
weights, flute combination and order quantity all change the comparison for a specific project.</div>"""

    calculator = """
<h2 id="checker">Single vs double wall: weight and stack checker</h2>
<p>Enter your carton dimensions, packed weight and stack plan. The tool screens four common board
options against <strong>both</strong> the certified gross-weight ceiling and an estimated
bottom-box stack load, then shortlists the lowest-cost option that passes both checks.</p>
<div class="answer-box">
  <div class="form-grid" style="grid-template-columns:repeat(auto-fit,minmax(140px,1fr))">
    <label>Inside length (cm)<input id="wl-l" type="number" min="5" max="300" step="1" value="45"></label>
    <label>Inside width (cm)<input id="wl-w" type="number" min="5" max="300" step="1" value="35"></label>
    <label>Inside height (cm)<input id="wl-h" type="number" min="5" max="300" step="1" value="30"></label>
    <label>Filled weight per box (kg)<input id="wl-kg" type="number" min="0.1" max="500" step="0.5" value="28"></label>
    <label>Stack layers<input id="wl-st" type="number" min="1" max="12" step="1" value="5"></label>
    <label>Safety factor<select id="wl-sf">
      <option value="2.5">2.5 &mdash; short transit / dry</option>
      <option value="3" selected>3.0 &mdash; typical warehouse</option>
      <option value="4">4.0 &mdash; long storage / humidity</option>
      <option value="5">5.0 &mdash; export sea freight</option>
    </select></label>
    <label>Route<select id="wl-route">
      <option value="parcel">Parcel / courier</option>
      <option value="pallet" selected>Palletised / warehouse</option>
      <option value="ltl">LTL / forklift / sea</option>
    </select></label>
  </div>
  <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
    <button class="btn btn-primary" type="button" onclick="corrulineWallCheck()">Check board options</button>
    <button class="btn btn-outline" type="button" onclick="corrulineWallCopy()">Copy screening brief</button>
  </div>
  <div id="wl-out" style="margin-top:16px;overflow-x:auto"></div>
  <p class="disclaimer" style="margin-top:10px">Screening only. Gross-weight limits are conventional carrier classification ceilings; stack estimates use BCT &asymp; 5.19 &times; ECT &times; &radic;(Z &times; t) with caliper assumptions shown. Route flags highlight puncture or humidity hazards that a BCT estimate does not capture. Confirm on an approved physical sample with ECT / BCT testing.</p>
</div>
<script>
var CORRULINE_WALL_BOARDS = @@BOARDS@@;
function corrulineWallCheck(){
  var L=parseFloat(document.getElementById('wl-l').value)||45,
      W=parseFloat(document.getElementById('wl-w').value)||35,
      kg=parseFloat(document.getElementById('wl-kg').value)||18,
      st=parseInt(document.getElementById('wl-st').value)||5,
      sf=parseFloat(document.getElementById('wl-sf').value)||3,
      route=document.getElementById('wl-route').value;
  var Z=2*(L+W)/2.54, need=kg*Math.max(st-1,1), grossLb=kg*2.20462;
  var sizeIn=(L+W+(parseFloat(document.getElementById('wl-h').value)||30))/2.54;
  var rows='', pick='';
  CORRULINE_WALL_BOARDS.forEach(function(b){
    var tIn=b[3]/2.54, bctLbf=5.19*b[2]*Math.sqrt(Z*tIn), bctKg=bctLbf*0.453592;
    var allow=bctKg/sf, grossPass=grossLb<=b[4], stackPass=allow>=need;
    var routeFlag = (route==='ltl' && b[1]==='Single') ? 'Consider double wall' :
                    (route==='parcel' && b[1]==='Double' ? 'Extra board for parcel' : 'OK');
    var status = (grossPass&&stackPass) ? 'PASS' : 'NO';
    var col = (grossPass&&stackPass) ? '#1f7a4c' : '#b4232c';
    if((grossPass&&stackPass)&&!pick) pick=b[0]+' ('+b[5].toFixed(2)+'x board cost)';
    rows+='<tr><td><strong>'+b[0]+'</strong></td>'+
      '<td>'+Math.round(b[4]*0.453592)+' kg ('+b[4]+' lb)</td>'+
      '<td>'+(grossPass?'PASS':'OVER')+'</td>'+
      '<td>'+Math.round(bctKg)+' kgf / '+allow.toFixed(0)+' kg</td>'+
      '<td>'+(stackPass?'PASS':'LOW')+'</td>'+
      '<td>'+b[5].toFixed(2)+'x</td>'+
      '<td style="color:'+col+';font-weight:700">'+status+'</td><td>'+routeFlag+'</td></tr>';
  });
  var brief='Box '+L+' x '+W+' x '+(parseFloat(document.getElementById('wl-h').value)||30)+' cm; filled weight '+kg+
    ' kg ('+grossLb.toFixed(1)+' lb); '+st+' stack layers; safety factor '+sf+'; '+route+
    ' route; combined outside size ~'+sizeIn.toFixed(1)+' in. Bottom-box stack load '+need.toFixed(1)+
    ' kg. Shortlisted starting board: '+(pick||'none of the four options passes - increase wall or board grade')+
    '. Confirm ECT/BCT and certificate on physical sample.';
  document.getElementById('wl-out').innerHTML=
    '<p style="margin:0 0 10px"><strong>Combined outside size:</strong> ~'+sizeIn.toFixed(1)+' in &nbsp;|&nbsp; '+
    '<strong>Estimated load on bottom box:</strong> '+need.toFixed(1)+' kg &nbsp;|&nbsp; '+
    '<strong>Lowest passing board:</strong> '+(pick||'none - step up specification')+'</p>'+
    '<table style="background:#fff"><thead><tr><th>Board option</th><th>Gross limit</th><th>Gross</th><th>BCT / allowable stack</th><th>Stack</th><th>Rel. cost</th><th>Both</th><th>Route note</th></tr></thead><tbody>'+rows+'</tbody></table>'+
    '<code style="display:block;white-space:pre-wrap;font-size:12px;margin-top:10px" id="wl-brief">'+brief+'</code>';
}
function corrulineWallCopy(){
  var el=document.getElementById('wl-brief'); if(!el){corrulineWallCheck();el=document.getElementById('wl-brief');}
  if(navigator.clipboard){navigator.clipboard.writeText(el.textContent);}
}
corrulineWallCheck();
</script>""".replace("@@BOARDS@@", json.dumps(CANDIDATES))

    choose = """
<h2 id="choose">When single wall is enough &mdash; and when to step up</h2>
<div class="grid g2">
  <article class="card"><h3>Stay with single wall</h3>
  <ul>
    <li>Packed weight comfortably below <strong>25-30 kg (55-65 lb)</strong> and combined outside size within the grade's certificate limit.</li>
    <li>Short to moderate warehouse stacks, parcels or palletised road distribution in dry conditions.</li>
    <li>Regular, non-sharp contents that distribute load evenly across the base.</li>
    <li>Print presentation and material efficiency matter more than puncture reserve (B, C or E flute).</li>
    <li>Confirm with 32 ECT for standard duty or 40/44 ECT for heavier single-wall loads.</li>
  </ul></article>
  <article class="card"><h3>Step up to double wall</h3>
  <ul>
    <li>Packed weight above <strong>30-35 kg (65-80 lb)</strong>, or a large/long carton where panels flex.</li>
    <li>Pallet stacks of 5+ layers, long storage, or high humidity and sea freight.</li>
    <li>Dense, sharp or metal contents that can puncture a single liner, or high-value goods.</li>
    <li>LTL freight, forklift handling or repeated re-handling where corner crush is a risk.</li>
    <li>Use BC (or EB where print matters) at 48 ECT and above, verified by BCT or stack test.</li>
  </ul></article>
</div>
<h2 id="mistakes">Common mistakes when comparing walls</h2>
<ul>
  <li><strong>Choosing by ECT number alone.</strong> 44 ECT single wall has a higher certified gross limit than 42 ECT double wall, but the two boards solve different problems; compare thickness, puncture risk and BCT as well.</li>
  <li><strong>Using the certified gross weight as a stacking limit.</strong> Bottom-box load is a BCT question with a safety factor, not the same number.</li>
  <li><strong>Forgetting the combined size limit.</strong> A large carton can exceed the size ceiling of its grade even when its weight is low.</li>
  <li><strong>Ignoring flute and caliper.</strong> ECT 32 on E flute and ECT 32 on C flute are not interchangeable; check the certificate for both.</li>
  <li><strong>Assuming thicker board always lowers total cost.</strong> A right-sized double wall carton can reduce damage, claims and overpack better than an oversized single wall box.</li>
  <li><strong>Over-specifying "just in case".</strong> Unnecessary double wall adds paper cost, weight and container volume without improving an already safe package.</li>
  <li><strong>Skipping physical validation.</strong> Published board data is a planning baseline; humidity, stacking time and handling must be tested on a packed sample.</li>
</ul>"""

    spec = """
<h2 id="spec">How to specify wall construction on an RFQ</h2>
<div class="answer-box" style="margin:14px 0">
<pre style="white-space:pre-wrap;font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:13px;line-height:1.7;margin:0">Box style: Regular Slotted Carton (RSC)
Inside L x W x H: 450 x 350 x 300 mm; tolerance +/-2 mm
Board: [Single wall C flute / Double wall BC], nominal caliper [x] mm
Strength: ECT [value] lb/in (TAPPI T 811 / ISO 3037); burst class if required
Finished box: target BCT [value] N (TAPPI T 804 / ISO 12048)
Filled weight: [x] kg; stack: [n] layers; storage/transit: [humidity, days, mode]
Quantity: 5,000 units per design</pre>
</div>
<p><a class="btn btn-primary" href="@@PREFIX@@quote.html?source=single-vs-double-wall">Send your load data for a board recommendation</a></p>"""

    faq_html = '<h2 id="faq">Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2 id="references">References and related guides</h2>
<p>Certified gross-weight and size pairings above follow published North American corrugated
classification tables (UFC Rule 41 / NMFC Item 222) and Box Maker's Certificate practice. Test
methods are TAPPI T 811 / ISO 3037 for ECT and TAPPI T 804 / ISO 12048 for box compression.
Always verify current carrier rules, mill certificates and physical performance for your order.</p>
<ul>
  <li><a href="https://www.fibrebox.org/" target="_blank" rel="noopener">Fibre Box Association</a>
  &mdash; box classification, certificate and corrugated construction guidance.</li>
  <li><a href="https://www.tappi.org/" target="_blank" rel="noopener">TAPPI</a> &mdash; T 811
  (Edge Crush Test), T 810 (Bursting Strength) and T 804 (Container Compression).</li>
  <li><a href="https://www.propac.com/packaging-materials/corrugated-shipping-cases/corrugated-comparison-chart" target="_blank" rel="noopener">Published
  corrugated comparison chart</a> &mdash; burst, ECT, facing weight, gross weight and size limits.</li>
</ul>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/ect-rating-chart.html">ECT Rating Chart: 32 / 40 / 44 ECT</a>,
<a href="@@PREFIX@@resources/ect-vs-burst.html">ECT vs Burst Test and McKee calculator</a>,
<a href="@@PREFIX@@resources/types-of-flutes-in-corrugated-boxes.html">Types of flutes in corrugated boxes</a>,
<a href="@@PREFIX@@resources/measure-corrugated-box.html">How to measure a corrugated box</a> and
<a href="@@PREFIX@@resources/single-vs-double-wall-weight-capacity">Single Wall vs Double Wall weight capacity guide</a>,
<a href="@@PREFIX@@resources/double-wall-corrugated-boxes-upgrade.html">Double Wall Corrugated Boxes: When Does the Upgrade Pay Off?</a> and
<a href="@@PREFIX@@resources/gaylord-box-bulk-buyers-guide.html">What Is a Gaylord Box? A Guide for Bulk Material Buyers</a>.</p>
<p class="disclaimer">Corruline is a corrugated packaging manufacturer based in Shenzhen, China.
MOQ is 5,000 units per design. This guide is general B2B information, not a specification or a test report.</p>"""

    return (lead + answer + svg + meaning + tables + compare + calculator
            + choose + spec + faq_html + sources).replace("@@PREFIX@@", prefix)
