# -*- coding: utf-8 -*-
"""Content and HTML builder for the 'ECT Rating Chart: What 32/40/44 ECT Actually Means' guide.

Technical explainer, not a supplier ranking. ECT grades, unit conversions and
Box Maker's Certificate weight/size limits below follow long-standing North
American carrier classification rules (UFC Rule 41 / NMFC Item 222) and
TAPPI T 811 / ISO 3037 test methods. They are planning guidance, not a warranty:
board recipes, humidity, box perimeter, flute and stack duration all change
finished box performance, which is confirmed on a physical sample.
"""

FAQ = [
    ["What does 32 ECT actually mean?",
     "32 ECT means the board resists 32 pounds of compressive force per linear inch of edge (about 5.6 kN/m in metric) before the edge crushes in the Edge Crush Test, TAPPI T 811 or ISO 3037. It is a board property, not a weight limit and not the strength of the finished box. In North American carrier classification, 32 ECT single wall is the standard duty class equivalent to 200 lb burst test, with a conventional gross-weight ceiling of 65 lb and 75 inches combined outside L + W + H."],
    ["Is 40 ECT a standard grade?",
     "40 ECT (about 7.0 kN/m) is a real single wall board grade used for denser goods and longer or taller cartons, roughly in the 250 lb burst duty class. It is less universally stocked than 32 or 44 ECT in North American stock-box catalogues, so confirm availability, the test certificate and actual caliper for custom production. It sits between 32 and 44 ECT in stacking performance."],
    ["What is 44 ECT used for?",
     "44 ECT (about 7.7 kN/m) is a heavy single wall grade commonly paired with the 275 lb burst duty class, with conventional carrier guidance of 95 lb gross and 85 inches combined L + W + H. It is chosen for heavier products, long cartons and pallet stacks where 32 ECT would be overworked. It is not automatically equivalent to double wall: 48 ECT double wall is also a 275 lb class and offers much better puncture and stacking reserve."],
    ["Is 32 ECT the same as 200 lb test?",
     "They are the same duty class, not the same measurement. 32 ECT measures edge compression in lb/in; 200 lb test (Mullen) measures face burst pressure in psi. Carrier rules treat them as equivalent minimum duties for single wall boxes, but there is no lab conversion formula, and two boards certified at 32 ECT can burst at different pressures. Specify the test and value your customer actually requires."],
    ["How many kN/m is 32, 40 and 44 ECT?",
     "Multiply lb/in by 0.1751: 32 ECT is about 5.6 kN/m, 40 ECT about 7.0 kN/m, and 44 ECT about 7.7 kN/m. Conversely, divide kN/m by 0.1751 to get lb/in. Always state the unit and the test standard (TAPPI T 811 or ISO 3037) on a specification, because the two use different units and specimen conditioning."],
    ["Does a higher ECT rating mean a stronger box for every job?",
     "No. ECT is a board property; box compression (BCT) also depends on box perimeter, board thickness, flute direction, style, print and humidity. A 44 ECT board on a large, tall box can still fail a stack that a 32 ECT small box handles easily. ECT also does not directly measure puncture or drop protection, so dense or sharp contents may need a thicker flute or double wall rather than a higher single wall ECT."],
    ["What is printed on the Box Maker's Certificate?",
     "Typically the manufacturer, board type (single, double or triple wall), the strength rating (either ECT in lb/in or burst in psi, not both), the maximum gross weight and the maximum combined outside L + W + H. A box is certified under one test method. Use the certificate as a carrier-compliance baseline, then confirm stacking with BCT or a physical stack test."],
    ["When should I move from 44 ECT single wall to double wall?",
     "Move to double wall such as BC or EB when the contents are dense, sharp or heavy enough to stress the panels, when the carton is large or long, when pallets are stacked high or stored for weeks, or when sea-freight humidity is significant. Double wall adds a second liner and flute layer, improving both stacking reserve and puncture resistance in a way that stepping from 40 to 44 ECT single wall cannot."],
]

# Grade, wall, lb/in, kN/m, burst class (psi), gross weight guidance (lb), max L+W+H (in), typical use, highlight
GRADES = [
    ["23 ECT", "Single", 23, "4.0", "125 lb", "20 lb / 9 kg", "40 in", "Light inner cartons and inserts", False],
    ["26 ECT", "Single", 26, "4.6", "150 lb", "35 lb / 16 kg", "50 in", "Light retail and food boxes", False],
    ["29 ECT", "Single", 29, "5.1", "175 lb", "50 lb / 23 kg", "60 in", "Apparel and general retail goods", False],
    ["32 ECT", "Single", 32, "5.6", "200 lb", "65 lb / 29.5 kg", "75 in", "Standard e-commerce and shipping cartons", True],
    ["40 ECT", "Single", 40, "7.0", "250 lb (approx.)", "80 lb / 36 kg (planning)", "Confirm certificate", "Denser goods and longer cartons", True],
    ["44 ECT", "Single", 44, "7.7", "275 lb", "95 lb / 43 kg", "85 in", "Heavy goods and higher pallet stacks", True],
    ["48 ECT", "Double", 48, "8.4", "275 lb", "100 lb / 45 kg", "95 in", "Heavy, fragile or LTL shipments", False],
    ["51 ECT", "Double", 51, "8.9", "350 lb", "120 lb / 54 kg", "105 in", "Industrial parts and dense bulk cases", False],
    ["61 ECT", "Double", 61, "10.7", "400 lb", "140 lb / 64 kg", "110 in", "Export and heavy palletised freight", False],
]


def build_body(prefix, esc):
    e = esc

    lead = (
        "<p class=\"lead\">32, 40 and 44 ECT are among the most quoted numbers on corrugated "
        "purchase orders, but they are often misunderstood. ECT is a <strong>board test</strong> "
        "&mdash; pounds of edge compression per inch of width &mdash; not a box weight limit and "
        "not a safety certification. This chart explains what each grade measures, how it maps to "
        "metric units and burst classes, and how to decide whether 32, 40 or 44 ECT (or double "
        "wall) is right for your shipment.</p>"
    )

    answer = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p><strong>32 ECT</strong> = 32 lb/in (&asymp; 5.6 kN/m): the standard single wall shipping grade,
  roughly the 200 lb burst duty class, typically certified to 65 lb gross and 75 in combined
  L + W + H. <strong>40 ECT</strong> = 40 lb/in (&asymp; 7.0 kN/m): a heavier single wall grade for
  denser or longer cartons, around the 250 lb burst class. <strong>44 ECT</strong> = 44 lb/in
  (&asymp; 7.7 kN/m): heavy single wall, roughly the 275 lb burst class, typically certified to
  95 lb gross and 85 in combined size. None of these numbers is a stacking capacity: finished box
  compression also depends on box size, board thickness, flute, humidity and stack duration.</p>
</div>"""

    # Visual ECT rating chart (SVG bar chart, site palette)
    bar_rows = []
    y = 42
    for name, wall, val, kn, burst, gross, size, use, hi in GRADES:
        bw = round(val / 61 * 400)
        color = "#d9a05b" if hi else "#a8b8c8"
        txt = "#16324f" if hi else "#64748b"
        bar_rows.append(
            '<text x="16" y="%d" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="%s">%s</text>'
            '<text x="76" y="%d" font-family="Arial,sans-serif" font-size="10" fill="#64748b">%s</text>'
            '<rect x="116" y="%d" width="%d" height="15" rx="3" fill="%s"/>'
            '<text x="%d" y="%d" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="%s">%s kN/m</text>'
            % (y, txt, name, y, "SW" if wall == "Single" else "DW",
               y - 12, bw, color, 124 + bw, y, txt, kn)
        )
        y += 27
    svg = """
<figure style="margin:20px 0;background:#fff;border:1px solid var(--line);border-radius:10px;padding:18px">
<svg viewBox="0 0 680 320" role="img" aria-label="ECT rating chart from 23 to 61 ECT with 32, 40 and 44 ECT highlighted and metric kN/m values" style="width:100%;height:auto;display:block">
  <title>ECT rating chart: 32, 40 and 44 ECT in lb/in and kN/m</title>
  <rect x="0" y="0" width="680" height="320" fill="#ffffff"/>
  <text x="16" y="22" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#16324f">Common ECT grades (lb/in) and metric equivalents (kN/m)</text>
  <text x="520" y="22" font-family="Arial,sans-serif" font-size="11" fill="#9a6a2f">Highlighted: 32 / 40 / 44 ECT</text>
  @@BARS@@
  <text x="16" y="306" font-family="Arial,sans-serif" font-size="11" fill="#64748b">SW = single wall; DW = double wall. 1 lb/in = 0.1751 kN/m. Grades are board test values, not weight limits.</text>
</svg>
<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">ECT rating chart for common single and double wall boards. 32 / 40 / 44 ECT are highlighted in amber.</figcaption>
</figure>""".replace("@@BARS@@", "".join(bar_rows))

    meaning = """
<h2 id="what-ect-means">What an ECT number actually measures</h2>
<p>ECT stands for <strong>Edge Crush Test</strong> (TAPPI T 811 in US customary units, ISO 3037 in
metric). A conditioned specimen of corrugated board is stood on its edge and compressed between
two platens until it buckles. The result is reported as <strong>pounds of force per linear inch of
board width (lb/in)</strong>, or <strong>kilonewtons per metre (kN/m)</strong>:</p>
<div class="answer-box" style="margin:14px 0">
<p style="margin:0;font-size:16px"><strong>1 lb/in = 0.1751 kN/m</strong> &nbsp;|&nbsp;
<strong>1 kN/m = 5.71 lb/in</strong></p>
<p style="margin:9px 0 0;font-size:14px;color:var(--muted)">32 ECT &asymp; 5.6 kN/m &nbsp;&middot;&nbsp;
40 ECT &asymp; 7.0 kN/m &nbsp;&middot;&nbsp; 44 ECT &asymp; 7.7 kN/m</p>
</div>
<p>Think of the flutes as a row of tiny vertical columns. ECT measures how much load those columns
carry per inch of width before they fold. A higher ECT means a stiffer board edge, which generally
helps a box resist top-to-bottom compression in a stack. It does <strong>not</strong> mean the box
can hold 32, 40 or 44 pounds, and it does not directly measure puncture, drop or tear resistance.</p>
<p>ECT is a <em>board</em> property measured on a small sample. The strength of the <em>finished
box</em> is <strong>Box Compression Test (BCT)</strong>, which also includes perimeter, board
caliper, box style, flute direction and manufacturing quality. For the test-method comparison and
the single-grade McKee calculator, see our <a href="@@PREFIX@@resources/ect-vs-burst.html">ECT vs
Burst guide</a>.</p>"""

    chart_rows = "".join(
        '<tr style="%s"><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % ('background:#fbf6ed' if hi else '', e(name), e(wall), e(val), e(kn), e(burst), e(gross), e(size), e(use))
        for name, wall, val, kn, burst, gross, size, use, hi in GRADES
    )
    chart = """
<h2 id="chart">ECT rating chart: 32 / 40 / 44 and neighbouring grades</h2>
<p>The chart below lists the commonly quoted ECT grades alongside metric values, traditional burst
duty classes and North American carrier gross-weight guidance. Highlighted rows are the three
grades covered in detail here.</p>
<div class="table-scroll"><table>
<thead><tr><th>ECT grade</th><th>Wall</th><th>lb/in</th><th>kN/m (&asymp;)</th><th>Burst duty class (&asymp;)</th><th>Gross weight guidance</th><th>Max L + W + H</th><th>Typical application</th></tr></thead>
<tbody>%s</tbody></table></div>
<p class="disclaimer">Gross weight and size limits reflect conventional North American box-maker certificate / carrier classification guidance (UFC Rule 41, NMFC Item 222) for single boxes in good condition. They are <strong>not</strong> stacking capacities, not a warranty, and not universal outside North America. 40 ECT is a real board grade but is less standardised in carrier tables, so confirm the certificate. Verify requirements with the carrier and test a physical sample.</p>
""" % chart_rows

    three = """
<h2 id="three-grades">32 ECT vs 40 ECT vs 44 ECT in plain English</h2>
<div class="grid g3">
  <article class="card"><h3>32 ECT &mdash; the workhorse</h3>
  <p><strong>32 lb/in (&asymp; 5.6 kN/m)</strong> is the default single wall grade for e-commerce and
  general shipping cartons. In carrier classification it corresponds to the 200 lb burst class,
  typically 65 lb (29.5 kg) gross and 75 in combined outside dimensions. Often made on B or C flute.
  Choose it for light to medium goods that are palletised or shipped by parcel in normal handling.</p></article>
  <article class="card"><h3>40 ECT &mdash; the middle step</h3>
  <p><strong>40 lb/in (&asymp; 7.0 kN/m)</strong> adds roughly 25% edge compression over 32 ECT
  without moving to a heavy single wall board. It suits denser contents, longer cartons and moderate
  stack heights where 32 ECT is marginal but double wall would be over-specification. Ask for the
  actual mill certificate: 40 ECT is less universally stocked than 32 or 44 ECT.</p></article>
  <article class="card"><h3>44 ECT &mdash; heavy single wall</h3>
  <p><strong>44 lb/in (&asymp; 7.7 kN/m)</strong> is roughly 37% above 32 ECT and is commonly
  paired with the 275 lb burst class (95 lb / 43 kg gross guidance, 85 in combined size). Choose it
  for heavy products, long or tall cartons and bottom-layer pallet positions. If the load is dense,
  sharp or humidity-exposed, consider 48 ECT double wall instead.</p></article>
</div>
<div class="note">The percentages above compare ECT values only. Finished box compression also scales with
box perimeter and board thickness, so the real difference between two grades for your box may be
larger or smaller than the ECT ratio suggests.</div>"""

    mckee = """
<h2 id="mckee">Why the same ECT gives different box strength</h2>
<p>The widely used screening form of the McKee relationship connects board ECT to finished box
compression:</p>
<div class="answer-box" style="margin:14px 0">
<p style="font-family:monospace;font-size:16px;margin:0">BCT &asymp; 5.19 &times; ECT &times; &radic;(Z &times; t)</p>
<p style="margin:9px 0 0;font-size:14px;color:var(--muted)">ECT in lb/in &middot; Z = 2 &times; (length + width) in inches &middot; t = board caliper in inches &middot; BCT in lbf</p>
</div>
<p>Perimeter <em>Z</em> and caliper <em>t</em> sit inside the square root, so a larger box and a
thicker flute both change how much a given ECT grade delivers. Two cartons both ordered at
"32 ECT" can have very different stacking strength if one is 25 x 20 x 15 cm on B flute and the
other is 60 x 40 x 40 cm on C flute. This is why an ECT number alone cannot answer "how much can
this box hold" without the dimensions and board construction.</p>"""

    calc = """
<h2 id="grade-compare">Compare 32 / 40 / 44 ECT for your box</h2>
<p>Enter your box dimensions, filled weight and stack plan to see the estimated box compression
(BCT) and allowable bottom-box load for each grade side by side. This is a screening comparison to
shortlist a grade; approve the final choice with a physical compression or stack test.</p>
<div class="answer-box">
  <div class="form-grid" style="grid-template-columns:repeat(auto-fit,minmax(140px,1fr))">
    <label>Inside length (cm)<input id="ec-l" type="number" min="5" max="300" step="1" value="40"></label>
    <label>Inside width (cm)<input id="ec-w" type="number" min="5" max="300" step="1" value="30"></label>
    <label>Inside height (cm)<input id="ec-h" type="number" min="5" max="300" step="1" value="25"></label>
    <label>Board caliper t (cm)<input id="ec-t" type="number" min="0.06" max="2" step="0.01" value="0.38"></label>
    <label>Filled weight per box (kg)<input id="ec-kg" type="number" min="0.1" max="500" step="0.5" value="12"></label>
    <label>Stack layers<input id="ec-st" type="number" min="1" max="12" step="1" value="5"></label>
    <label>Safety factor<select id="ec-sf">
      <option value="2.5">2.5 &mdash; short transit / good conditions</option>
      <option value="3" selected>3.0 &mdash; typical warehouse</option>
      <option value="4">4.0 &mdash; long storage / humidity</option>
      <option value="5">5.0 &mdash; severe / export sea freight</option>
    </select></label>
  </div>
  <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
    <button class="btn btn-primary" type="button" onclick="corrulineEctCompare()">Compare grades</button>
    <button class="btn btn-outline" type="button" onclick="corrulineEctCopy()">Copy comparison</button>
  </div>
  <div id="ec-out" style="margin-top:16px;overflow-x:auto"></div>
  <p class="disclaimer" style="margin-top:10px">Screening estimate using BCT &asymp; 5.19 &times; ECT &times; &radic;(Z &times; t) with a safety factor for humidity, creep and misalignment. It assumes a centred, dry, uniform stack of identical cartons. Confirm by BCT (TAPPI T 804 / ISO 12048) or a loaded stack test on an approved sample.</p>
</div>
<script>
function corrulineEctCompare(){
  var L=parseFloat(document.getElementById('ec-l').value)||40,
      W=parseFloat(document.getElementById('ec-w').value)||30,
      t=parseFloat(document.getElementById('ec-t').value)||0.38,
      kg=parseFloat(document.getElementById('ec-kg').value)||12,
      st=parseInt(document.getElementById('ec-st').value)||5,
      sf=parseFloat(document.getElementById('ec-sf').value)||3;
  var Z=2*(L+W)/2.54, tIn=t/2.54, root=Math.sqrt(Z*tIn);
  var need=kg*Math.max(st-1,1);
  var grades=[32,40,44], notes=['Standard duty','Heavy single wall','Heavy single wall / 275# class'];
  var rows=grades.map(function(ect,i){
    var bctLbf=5.19*ect*root, bctKg=bctLbf*0.453592;
    var allow=bctKg/sf, ratio=allow/need;
    var verdict = ratio>=1.2 ? 'PASS' : (ratio>=0.95 ? 'MARGINAL' : 'UNDERSIZED');
    var col = ratio>=1.2 ? '#1f7a4c' : (ratio>=0.95 ? '#b57a1e' : '#b4232c');
    return '<tr><td><strong>'+ect+' ECT</strong><br><span style="font-size:12px;color:var(--muted)">'+notes[i]+'</span></td>'+
      '<td>'+Math.round(bctLbf)+' lbf / '+Math.round(bctKg)+' kgf</td>'+
      '<td><strong>'+allow.toFixed(0)+' kg</strong></td>'+
      '<td style="color:'+col+';font-weight:700">'+verdict+' ('+ratio.toFixed(2)+'&times;)</td></tr>';
  }).join('');
  var brief='Box '+L+' x '+W+' x '+(parseFloat(document.getElementById('ec-h').value)||25)+' cm; caliper '+t+
    ' cm; filled weight '+kg+' kg; '+st+' stack layers; safety factor '+sf+
    '. Estimated bottom-box load '+need.toFixed(1)+' kg. ECT screening: 32 ECT, 40 ECT, 44 ECT (BCT via McKee). Confirm on physical sample.';
  document.getElementById('ec-out').innerHTML=
    '<p style="margin:0 0 10px"><strong>Perimeter Z:</strong> '+Z.toFixed(1)+' in &nbsp;|&nbsp; '+
    '<strong>Estimated load on bottom box:</strong> '+need.toFixed(1)+' kg ('+st+' layers, safety factor '+sf+')</p>'+
    '<table style="background:#fff"><thead><tr><th>Grade</th><th>Estimated BCT</th><th>Allowable stack load</th><th>vs required load</th></tr></thead><tbody>'+rows+'</tbody></table>'+
    '<code style="display:block;white-space:pre-wrap;font-size:12px;margin-top:10px" id="ec-brief">'+brief+'</code>';
}
function corrulineEctCopy(){
  var el=document.getElementById('ec-brief'); if(!el){corrulineEctCompare();el=document.getElementById('ec-brief');}
  if(navigator.clipboard){navigator.clipboard.writeText(el.textContent);}
}
corrulineEctCompare();
</script>"""

    certificate = """
<h2 id="certificate">How to read the Box Maker's Certificate</h2>
<p>Most shipping cartons carry a round or rectangular <strong>Box Maker's Certificate</strong> on
the bottom flap. It is the carrier's compliance label, not a full engineering specification. Read
these fields:</p>
<ol>
  <li><strong>Manufacturer and plant</strong> &mdash; who produced the board and box.</li>
  <li><strong>Board type</strong> &mdash; single wall, double wall or triple wall. The same "275 lb"
  class can be 44 ECT single wall or 48 ECT double wall, so this line changes everything.</li>
  <li><strong>Strength test and value</strong> &mdash; either <em>Edge Crush Test</em> in lb/in or
  <em>Bursting Test</em> in psi. A box is certified under one method, not both.</li>
  <li><strong>Maximum gross weight</strong> &mdash; the conventional carrier ceiling for box plus
  contents (for example 65 lb for 32 ECT single wall, 95 lb for 44 ECT single wall).</li>
  <li><strong>Maximum size</strong> &mdash; combined outside L + W + H (for example 75 in for 32 ECT,
  85 in for 44 ECT). A large 30 x 24 x 24 in box totals 78 in and normally steps up from 32 ECT.</li>
</ol>
<div class="note">For custom export cartons, add the details the certificate does not show: test
standard (TAPPI T 811 / ISO 3037), target BCT, board caliper, flute profile, liner basis weights,
conditioning and acceptance criteria.</div>"""

    choose = """
<h2 id="choose">How to choose between 32, 40 and 44 ECT</h2>
<ol>
  <li><strong>Start with packed weight and dimensions.</strong> Use the gross weight and combined
  size guidance as a first filter. If you are near the top of a class, step up one grade rather than
  designing at the limit.</li>
  <li><strong>Add the stack requirement.</strong> Multiply filled weight by the number of cartons
  above the bottom box, then apply a safety factor of 3-5 for storage duration, humidity and
  misalignment. Compare that load with estimated BCT, not with the ECT number itself.</li>
  <li><strong>Check the transport mode.</strong> Conveyor and parcel networks favour ECT; loose,
  dense or sharp items handled roughly may need higher burst or a thicker flute. LTL and ocean
  freight usually need double wall and a humidity margin.</li>
  <li><strong>Match the flute and caliper.</strong> ECT does not fix board thickness. Choose B, C or
  BC flute for the cushioning, print and caliper your product needs, then confirm the ECT grade on
  that construction.</li>
  <li><strong>Know when to stop stepping up single wall.</strong> If 44 ECT single wall still looks
  marginal, or the carton is large and dense, move to double wall (48 ECT DW or higher) rather than
  pushing single wall liners to their limit.</li>
  <li><strong>Validate on a sample.</strong> Approve a physical box and, for critical loads, request
  an ECT and BCT test report under the agreed standard and conditioning.</li>
</ol>
<h2 id="mistakes">Common mistakes with ECT ratings</h2>
<ul>
  <li><strong>Reading "32 ECT" as a 32 lb weight limit.</strong> It is lb per inch of board edge,
  not the maximum contents weight.</li>
  <li><strong>Treating the certificate's gross weight as a stacking figure.</strong> Stack load
  depends on BCT, perimeter and safety factor; the bottom box carries every layer above it.</li>
  <li><strong>Mixing up lb/in and kN/m.</strong> A metric certificate quoting 5.6 kN/m is 32 ECT,
  not 5.6 ECT.</li>
  <li><strong>Assuming 40 ECT is stocked everywhere.</strong> Confirm mill availability and the
  actual test certificate before committing to production.</li>
  <li><strong>Assuming higher ECT fixes puncture and drops.</strong> Board caliper, flute and liner
  toughness matter; dense or sharp goods may need double wall.</li>
  <li><strong>Ignoring humidity and storage time.</strong> Corrugated loses compression strength in
  humid conditions and under long-term static load, which is why safety factors exist.</li>
  <li><strong>Specifying "44 ECT" without wall type or standard.</strong> State single or double
  wall, lb/in or kN/m, and TAPPI T 811 or ISO 3037.</li>
</ul>"""

    spec = """
<h2 id="spec">How to write ECT on a purchase order</h2>
<div class="answer-box" style="margin:14px 0">
<pre style="white-space:pre-wrap;font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:13px;line-height:1.7;margin:0">Board: Single wall C flute, nominal caliper 3.8 mm
Edge Crush Test: 32 lb/in (approx. 5.6 kN/m), TAPPI T 811
Target BCT: [value] N / [value] lbf on finished box (TAPPI T 804)
Box: RSC, inside 400 x 300 x 250 mm, dimensional tolerance +/-2 mm
Conditioning &amp; acceptance: [agreed standard and sampling plan]
Packed weight: [x] kg; stack: [n] layers; route: [sea / road / parcel]
Quantity: 5,000 units per design</pre>
</div>
<p><a class="btn btn-primary" href="@@PREFIX@@quote.html?source=ect-rating-chart">Request a grade recommendation and quote</a></p>"""

    faq_html = '<h2 id="faq">Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2 id="references">References and related guides</h2>
<p>Test methods and duty-class guidance above come from long-standing industry and carrier
references. Grade availability, metric values and certificate limits should be checked against the
current rules of the carrier and the mill certificate for your order.</p>
<ul>
  <li><a href="https://www.tappi.org/" target="_blank" rel="noopener">TAPPI</a> &mdash; T 811
  (Edge Crush Test), T 804 (Compression Test of Fiberboard Shipping Containers), T 810 (Bursting
  Strength).</li>
  <li><a href="https://www.fibrebox.org/" target="_blank" rel="noopener">Fibre Box Association</a>
  &mdash; Box Maker's Certificate and corrugated classification guidance.</li>
  <li><a href="https://www.iso.org/standard/54922.html" target="_blank" rel="noopener">ISO 3037</a>
  &mdash; Corrugated fibreboard: determination of edgewise crush resistance.</li>
</ul>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/ect-vs-burst.html">ECT vs Burst Test and McKee calculator</a>,
<a href="@@PREFIX@@resources/types-of-flutes-in-corrugated-boxes.html">Types of flutes in corrugated boxes</a>,
<a href="@@PREFIX@@resources/measure-corrugated-box.html">How to measure a corrugated box</a> and
<a href="@@PREFIX@@resources/source-from-china.html">sourcing corrugated boxes from China</a>.</p>
<p class="disclaimer">Corruline is a corrugated packaging manufacturer based in Shenzhen, China.
MOQ is 5,000 units per design. This guide is general B2B information, not a specification or a test report.</p>"""

    return (lead + answer + svg + meaning + chart + three + mckee + calc
            + certificate + choose + spec + faq_html + sources).replace("@@PREFIX@@", prefix)
