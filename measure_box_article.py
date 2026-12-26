# -*- coding: utf-8 -*-
"""Content and HTML builder for the 'How to Measure a Corrugated Box' guide.

Technical explainer, not a supplier ranking. Caliper figures are published
industry reference ranges; conversion tolerance and dimensional tolerance are
confirmed per order because board caliper, flute direction, folding and humidity
all shift the finished measurement.
"""

FAQ = [
    ["Should I specify internal or external dimensions for a custom box?",
     "Specify internal (inside) dimensions. They define the usable space for your product and inserts, and they stay constant when you change board grade or flute. Give external dimensions as a reference only when pallet, shelf or container fit is a hard constraint, and state clearly which set you are quoting."],
    ["How do I convert internal dimensions to external dimensions?",
     "For a closed, regular slotted carton, add twice the board caliper to each axis: External L x W x H = (Internal L + 2t) x (Internal W + 2t) x (Internal H + 2t), where t is the total board thickness. For example, a 300 x 200 x 150 mm inside box on 3.8 mm C flute measures about 307.6 x 207.6 x 157.6 mm outside."],
    ["Does board thickness add to the height as well as length and width?",
     "On a closed box with top and bottom flaps, yes: the outside height includes the top flap and the bottom flap, so it is approximately inside height + 2t. On an open-top tray or half slotted carton measured to the top rim, only the bottom board is added, so outside height is approximately inside depth + t. Always state how height is measured."],
    ["Can I measure a flattened box and double the panels?",
     "You can estimate, but do not treat it as a final specification. A flattened blank includes fold allowances, flap scores and crease take-up; folding the box changes the effective internal space. Confirm dimensions on an assembled, squared sample before tooling is cut."],
    ["What is the standard length x width x height order?",
     "Length is the longer base dimension, width is the shorter base dimension, and height is the vertical dimension when the box stands on its base. Write the unit after every number (for example 300 x 200 x 150 mm) and attach a sketch with arrows so the supplier cannot reverse length and width."],
    ["How much clearance should I leave around my product?",
     "For a rigid, hand-packed product, 3-5 mm total clearance per axis (roughly 1.5-2.5 mm per side) is a common starting point. Add the full thickness of any insert, divider or cushioning on each affected side, and allow more for automated packing lines or humid sea-freight routes. Confirm the fit on a physical sample."],
    ["What dimensional tolerance is normal for corrugated boxes?",
     "Corrugated is a paper-based material, so a tolerance of around +/-2 to +/-3 mm (about +/-1/8 inch) is commonly quoted on production drawings. Tighter tolerances may be possible but should be agreed in writing, together with the measurement method and conditioning conditions."],
    ["What if I only have a sample box and no drawing?",
     "Send the sample to your supplier. Measure the assembled, squared box on all three axes, note the board caliper and flute direction, and record both inside and outside figures. A sample plus a written confirmation of inside L x W x H is the fastest way to avoid a mismatched bulk order."],
]

# Flute, typical caliper t (mm), internal 300 x 200 x 150 mm -> external (mm)
CALIPERS = [
    ["F flute (single wall)", "0.6–0.9", "0.75", "301.5 x 201.5 x 151.5", "Retail and litho-laminated cartons"],
    ["E flute (single wall)", "1.1–1.6", "1.4", "302.8 x 202.8 x 152.8", "Mailers, printed retail boxes"],
    ["B flute (single wall)", "2.5–3.0", "2.8", "305.6 x 205.6 x 155.6", "Die-cut cartons, food and retail packs"],
    ["C flute (single wall)", "3.5–4.0", "3.8", "307.6 x 207.6 x 157.6", "General-purpose shipping cartons"],
    ["A flute (single wall)", "4.5–5.0", "4.8", "309.6 x 209.6 x 159.6", "Cushioning and heavy articles"],
    ["EB / BE (double wall)", "3.6–4.6", "4.1", "308.2 x 208.2 x 158.2", "Printed double-wall mailers"],
    ["BC (double wall)", "6.0–7.0", "6.5", "313.0 x 213.0 x 163.0", "Export and heavy stacking cartons"],
]

STYLES = [
    ["RSC / FOL (0201 / 0204)",
     "Inside L x W x H of the assembled, closed carton. Height runs from the inner face of the bottom flap to the inner face of the top flap.",
     "Major flaps meet or overlap at the centre; outside height includes both top and bottom board thickness."],
    ["HSC / tray (0200)",
     "Inside L x W of the base, plus inside depth from the inner bottom face to the top edge of the walls.",
     "No top flaps, so outside height is approximately inside depth + t, not + 2t."],
    ["Die-cut mailer / book wrap",
     "Inside L x W of the base and inside depth when the lid is closed; check the roll-over tuck flap clearance.",
     "Measure the closed box with the product in place; dust flaps and locks can reduce usable width."],
    ["Two-piece lid and base",
     "Base inside L x W x H and lid inside L x W x depth, measured separately.",
     "Allow for the lid wall thickness and the intended overlap or gap around the base."],
    ["FSDU / counter display",
     "Overall assembled width x depth x height, plus internal shelf height and shelf depth.",
     "State whether height includes the header card and whether the display ships flat or pre-assembled."],
    ["Pallet box / Gaylord",
     "Inside L x W x H on the pallet, plus pallet footprint and maximum overhang.",
     "Confirm whether the pallet is included in the quoted height and whether the box is single or double wall."],
]


def build_body(prefix, esc):
    e = esc

    lead = (
        "<p class=\"lead\">A few millimetres decide whether your product fits, whether a pallet "
        "pattern works, and whether a bulk order has to be remade. Corrugated boxes are normally "
        "specified by <strong>internal (inside) dimensions</strong>, while pallet, shelf and "
        "container planning uses <strong>external (outside) dimensions</strong>. This guide shows "
        "how to measure both, how to convert between them using board caliper, and how to write a "
        "dimension specification a factory cannot misread.</p>"
    )

    answer = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p><strong>Measure the assembled, squared box, not a flat blank.</strong> Internal length x width x
  height (L x W x H) is the clear space inside the closed box and is the standard way to order a
  custom carton. External dimensions add the board thickness on every side: for a closed regular
  slotted carton, <strong>External = Internal + 2t on each axis</strong>, where <em>t</em> is the
  total board caliper. Example: 300 x 200 x 150 mm inside on 3.8 mm C flute is about
  <strong>307.6 x 207.6 x 157.6 mm</strong> outside. Always state the unit, the L x W x H order
  and the tolerance in writing.</p>
</div>"""

    svg = """
<figure style="margin:20px 0;background:#fff;border:1px solid var(--line);border-radius:10px;padding:18px">
<svg viewBox="0 0 680 250" role="img" aria-label="Diagram comparing internal and external box length and the board caliper on both side walls" style="width:100%;height:auto;display:block">
  <title>Internal vs external dimensions of a corrugated box</title>
  <rect x="0" y="0" width="680" height="250" fill="#ffffff"/>
  <!-- Outer box cross-section -->
  <rect x="90" y="42" width="500" height="152" fill="#e9eef3" stroke="#16324f" stroke-width="3"/>
  <!-- Inner usable cavity -->
  <rect x="114" y="66" width="452" height="104" fill="#fbf7f0" stroke="#d9a05b" stroke-width="2"/>
  <!-- Caliper callout on left wall -->
  <line x1="90" y1="190" x2="114" y2="190" stroke="#d9a05b" stroke-width="2"/>
  <line x1="90" y1="185" x2="90" y2="195" stroke="#d9a05b" stroke-width="2"/>
  <line x1="114" y1="185" x2="114" y2="195" stroke="#d9a05b" stroke-width="2"/>
  <text x="102" y="214" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#9a6a2f">t</text>
  <!-- Inner length arrow -->
  <line x1="122" y1="118" x2="558" y2="118" stroke="#d9a05b" stroke-width="2" marker-start="url(#arr-a)" marker-end="url(#arr-a)"/>
  <rect x="226" y="101" width="228" height="26" rx="5" fill="#fbf7f0"/>
  <text x="340" y="119" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" font-weight="700" fill="#9a6a2f">Internal length (L)</text>
  <!-- Outer length arrow -->
  <line x1="90" y1="24" x2="590" y2="24" stroke="#16324f" stroke-width="2" marker-start="url(#arr-n)" marker-end="url(#arr-n)"/>
  <line x1="90" y1="18" x2="90" y2="36" stroke="#16324f" stroke-width="1.5"/>
  <line x1="590" y1="18" x2="590" y2="36" stroke="#16324f" stroke-width="1.5"/>
  <rect x="212" y="6" width="256" height="22" rx="4" fill="#ffffff"/>
  <text x="340" y="22" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#16324f">External length = L + 2t</text>
  <!-- Height arrows -->
  <line x1="624" y1="66" x2="624" y2="170" stroke="#d9a05b" stroke-width="2" marker-start="url(#arr-a)" marker-end="url(#arr-a)"/>
  <text x="638" y="124" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#9a6a2f">H</text>
  <line x1="54" y1="42" x2="54" y2="194" stroke="#16324f" stroke-width="2" marker-start="url(#arr-n)" marker-end="url(#arr-n)"/>
  <text x="34" y="124" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#16324f">H+2t</text>
  <text x="340" y="240" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#64748b">Cross-section of a closed single-wall carton: t is the total board caliper (liners + flute medium)</text>
  <defs>
    <marker id="arr-a" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto-start-reverse"><path d="M0,0 L8,4 L0,8 z" fill="#d9a05b"/></marker>
    <marker id="arr-n" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto-start-reverse"><path d="M0,0 L8,4 L0,8 z" fill="#16324f"/></marker>
  </defs>
</svg>
<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">Internal dimensions measure the usable cavity; external dimensions include the board thickness on both sides of each axis. Height shown here is for a closed box with top and bottom flaps.</figcaption>
</figure>"""

    definitions = """
<h2 id="definitions">Internal vs external dimensions: what each one means</h2>
<div class="table-scroll"><table>
<thead><tr><th>Term</th><th>What it measures</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td><strong>Internal (inside) L x W x H</strong></td><td>The clear space inside an assembled, closed box, from inner face to inner face on each axis.</td><td>Determines whether your product, inner cartons, dividers and cushioning fit. This is the default basis for ordering custom boxes.</td></tr>
<tr><td><strong>External (outside) L x W x H</strong></td><td>The overall outside envelope of the assembled, closed box, including the board on both sides.</td><td>Determines pallet patterns, container loading, warehouse shelving, retail shelf fit and courier dimensional weight.</td></tr>
<tr><td><strong>Board caliper (t)</strong></td><td>Total thickness of one corrugated sheet, including both liners and the flute medium, in mm or inches.</td><td>The bridge between internal and external size. Caliper changes with flute profile, liner weights and converting pressure.</td></tr>
<tr><td><strong>Dimensional tolerance</strong></td><td>The agreed permissible variation on a finished dimension, commonly +/-2 to +/-3 mm.</td><td>Protects both buyer and converter when paperboard responds to humidity and machine tolerances.</td></tr>
</tbody></table></div>
<p>Both sets of numbers are useful, but they are not interchangeable. If a buyer sends "300 x 200 x 150 mm" without saying inside or outside, the difference is small on E flute (about 2.8 mm per axis) and substantial on double wall BC (about 13 mm per axis) &mdash; enough to ruin a tight pallet pattern or jam an automated packing line. For how inside dimensions and flap geometry are written into a production carton, see our <a href="@@PREFIX@@resources/rsc-box-guide">RSC box design guide</a>.</p>"""

    measure = """
<h2 id="how-to-measure">How to measure a corrugated box step by step</h2>
<ol>
  <li><strong>Assemble and square the box.</strong> Fold the bottom and top flaps as they will be in use, and press the corners square without crushing the walls. A warped or half-folded sample gives false readings.</li>
  <li><strong>Use a rigid steel rule or metal tape.</strong> Cloth tapes stretch and can introduce 1-2 mm of error. Read to the nearest 1 mm (or 1/16 inch) and record the unit next to every number.</li>
  <li><strong>Measure inside length (L).</strong> Across the inside opening, parallel to the longer base side, from the inner face of one wall to the inner face of the opposite wall.</li>
  <li><strong>Measure inside width (W).</strong> Perpendicular to length, across the shorter base dimension between the inner wall faces.</li>
  <li><strong>Measure inside height (H).</strong> For a closed RSC, from the inner face of the bottom flap to the inner face of the top flap. For an open-top tray or HSC, measure from the inner bottom face to the top rim and label it "inside depth" instead.</li>
  <li><strong>Measure the outside envelope on the same three axes.</strong> Take the readings across outer faces when the box is closed, then cross-check: outside minus inside should be close to 2t per axis.</li>
  <li><strong>Verify the caliper.</strong> Measure the thickness of a single flat wall away from a crease or flap joint, or ask the supplier for the mill caliper of the specified board. Do not infer it from the flute letter alone.</li>
  <li><strong>Record the style and a sketch.</strong> Note the box style (RSC, FOL, HSC, mailer), the L x W x H order with arrows, and whether height is measured closed or to the rim.</li>
</ol>
<div class="note">Measure a flattened blank only as an estimate. Scores, fold allowances and flap take-up mean the folded internal space differs from simple panel arithmetic. Final tooling should always be confirmed on an assembled sample.</div>"""

    formula = """
<h2 id="formula">The conversion formula: adding board caliper</h2>
<p>For a closed, regular slotted carton made from a single sheet of board with total caliper <em>t</em>, the relationship is:</p>
<div class="answer-box" style="margin:14px 0">
<p style="font-size:17px;margin:0"><strong>External L = Internal L + 2t</strong> &nbsp;&middot;&nbsp;
<strong>External W = Internal W + 2t</strong> &nbsp;&middot;&nbsp;
<strong>External H = Internal H + 2t</strong></p>
<p style="margin:10px 0 0;font-size:14px;color:var(--muted)">Inverse: Internal = External &minus; 2t. For an open-top tray or HSC, outside height is approximately <strong>inside depth + t</strong> because only the bottom board is below the measurement.</p>
</div>
<p>Worked example: an internal size of <strong>300 x 200 x 150 mm</strong> on C flute with a nominal caliper of <strong>3.8 mm</strong> gives 300 + 7.6 = 307.6 mm, 200 + 7.6 = 207.6 mm and 150 + 7.6 = 157.6 mm. The same internal box on double wall BC (6.5 mm) grows to about 313 x 213 x 163 mm &mdash; 13 mm larger on every axis, which can change how many cartons fit on a pallet layer.</p>
<p>The table below uses midpoint calipers from published industry ranges for illustration only. Your order's actual caliper must come from the confirmed board specification. See our <a href="@@PREFIX@@resources/types-of-flutes-in-corrugated-boxes.html">flute types guide</a> for the full profile comparison.</p>"""

    rows = "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % (e(flute), e(rng), e(mid), e(ext), e(use))
        for flute, rng, mid, ext, use in CALIPERS
    )
    table = """
<div class="table-scroll"><table>
<thead><tr><th>Board construction</th><th>Typical caliper (mm)</th><th>Example t (mm)</th><th>External size for 300 x 200 x 150 mm inside</th><th>Typical use</th></tr></thead>
<tbody>%s</tbody></table></div>
<p class="disclaimer">Illustrative conversions using midpoint calipers. Actual finished dimensions depend on liner weights, flute profile, converting pressure, moisture content and the agreed production tolerance.</p>
""" % rows

    calculator = """
<h2 id="calculator">Internal / external dimension converter</h2>
<p>Use this quick converter to check a specification before you send an RFQ. Select a nominal board caliper or enter your own, then switch between inside-to-outside and outside-to-inside.</p>
<div class="answer-box">
  <div class="form-grid" style="grid-template-columns:repeat(auto-fit,minmax(140px,1fr))">
    <label>Conversion<select id="dm-dir"><option value="out">Inside &rarr; Outside</option><option value="in">Outside &rarr; Inside</option></select></label>
    <label>Unit<select id="dm-unit"><option value="mm">Millimetres (mm)</option><option value="in">Inches (in)</option></select></label>
    <label>Board caliper (t)<select id="dm-board">
      <option value="0.75">F flute (~0.75 mm)</option>
      <option value="1.4">E flute (~1.4 mm)</option>
      <option value="2.8">B flute (~2.8 mm)</option>
      <option value="3.8" selected>C flute (~3.8 mm)</option>
      <option value="4.8">A flute (~4.8 mm)</option>
      <option value="4.1">EB double wall (~4.1 mm)</option>
      <option value="6.5">BC double wall (~6.5 mm)</option>
      <option value="custom">Custom caliper...</option>
    </select></label>
    <label id="dm-custom-wrap" style="display:none">Custom caliper (mm)<input id="dm-custom" type="number" min="0.4" max="20" step="0.1" value="3.8"></label>
    <label>Length (L)<input id="dm-l" type="number" min="10" max="3000" step="1" value="300"></label>
    <label>Width (W)<input id="dm-w" type="number" min="10" max="3000" step="1" value="200"></label>
    <label>Height (H)<input id="dm-h" type="number" min="10" max="3000" step="1" value="150"></label>
  </div>
  <p style="margin:12px 0 0;font-size:13px;color:var(--muted)"><label style="display:inline-flex;align-items:center;gap:8px;font-weight:600"><input type="checkbox" id="dm-open" style="width:auto"> Open-top tray / HSC (height adds t, not 2t)</label></p>
  <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
    <button class="btn btn-primary" type="button" onclick="corrulineDimCalc()">Convert dimensions</button>
    <button class="btn btn-outline" type="button" onclick="corrulineDimCopy()">Copy RFQ spec line</button>
  </div>
  <div id="dm-out" style="margin-top:16px;padding:16px;background:#f7f4ee;border-radius:8px;line-height:1.7"></div>
  <p class="disclaimer" style="margin-top:10px">Estimating tool only. Confirm the actual caliper, tolerance and measurement basis in the written specification and on a physical sample. 1 inch = 25.4 mm.</p>
</div>
<script>
function corrulineDimT(){
  var sel=document.getElementById('dm-board').value;
  return sel==='custom' ? (parseFloat(document.getElementById('dm-custom').value)||3.8) : parseFloat(sel);
}
function corrulineDimCalc(){
  var dir=document.getElementById('dm-dir').value, unit=document.getElementById('dm-unit').value,
      t=corrulineDimT(), open=document.getElementById('dm-open').checked,
      L=parseFloat(document.getElementById('dm-l').value)||0,
      W=parseFloat(document.getElementById('dm-w').value)||0,
      H=parseFloat(document.getElementById('dm-h').value)||0;
  var tU = unit==='mm' ? t : t/25.4;
  var factor=dir==='out' ? 1 : -1, tH=open ? tU/2 : tU;
  var oL=Math.max(1,L+factor*2*tU), oW=Math.max(1,W+factor*2*tU), oH=Math.max(1,H+factor*2*tH);
  var inL=dir==='out'?L:oL, inW=dir==='out'?W:oW, inH=dir==='out'?H:oH;
  var vol=(inL*inW*inH)/(unit==='mm'?1000000:1);
  var label=dir==='out' ? 'Estimated EXTERNAL dimensions' : 'Estimated INTERNAL dimensions';
  var brief='Box style: '+(open?'Open-top tray / HSC':'Closed RSC')+'; '+(dir==='out'?'Internal':'External')+' '+
            L+' x '+W+' x '+H+' '+unit+'; nominal caliper t = '+t.toFixed(2)+' mm; '+
            label.toLowerCase().replace('estimated ','')+': '+oL.toFixed(1)+' x '+oW.toFixed(1)+' x '+oH.toFixed(1)+' '+unit+
            '; tolerance: +/-2 to +/-3 mm (to be confirmed).';
  document.getElementById('dm-out').innerHTML='<strong>'+label+'</strong><br>'+
    '<span style="font-size:22px;font-weight:700;color:var(--navy)">'+oL.toFixed(1)+' &times; '+oW.toFixed(1)+' &times; '+oH.toFixed(1)+' '+unit+'</span><br>'+
    '<strong>Usable internal volume:</strong> '+vol.toFixed(unit==='mm'?2:0)+' '+(unit==='mm'?'litres':'cubic inches')+' &nbsp;|&nbsp; <strong>Nominal caliper:</strong> '+t.toFixed(2)+' mm'+
    '<br><code style="display:block;white-space:pre-wrap;font-size:13px;margin-top:10px" id="dm-brief">'+brief+'</code>';
}
function corrulineDimCopy(){
  var el=document.getElementById('dm-brief'); if(!el){corrulineDimCalc();el=document.getElementById('dm-brief');}
  if(navigator.clipboard){navigator.clipboard.writeText(el.textContent);}
}
function corrulineDimToggle(){
  document.getElementById('dm-custom-wrap').style.display=document.getElementById('dm-board').value==='custom'?'block':'none';
  corrulineDimCalc();
}
document.getElementById('dm-board').addEventListener('change',corrulineDimToggle);
['dm-dir','dm-unit','dm-l','dm-w','dm-h','dm-custom','dm-open'].forEach(function(id){
  document.getElementById(id).addEventListener('input',corrulineDimCalc);
  document.getElementById(id).addEventListener('change',corrulineDimCalc);
});
corrulineDimCalc();
</script>"""

    clearance = """
<h2 id="clearance">Allowance for products, inserts and packing lines</h2>
<p>Inside dimensions describe the box, not the product. Work backwards from the packed contents before you lock the size:</p>
<ul>
  <li><strong>Rigid, hand-packed goods:</strong> add roughly <strong>3-5 mm total clearance per axis</strong> (about 1.5-2.5 mm on each side) so the item slides in without rubbing or bursting a wall.</li>
  <li><strong>Cushioning and inserts:</strong> add the full thickness of every insert, foam sheet, bubble wrap layer or divider on each affected side. A 5 mm top and bottom pad consumes 10 mm of inside height, plus clearance.</li>
  <li><strong>Multiple units per carton:</strong> calculate the packed array (units x pitch) first, then add liner, divider and clearance around the array.</li>
  <li><strong>Automated packing:</strong> case erectors and robotic packers often need tighter, explicitly agreed tolerances and a defined flute direction. Give the line integrator the dimensional drawing before cutting dies.</li>
  <li><strong>Humidity and sea freight:</strong> paperboard absorbs moisture, which can change caliper and box dimensions slightly. For long ocean transit or humid storage, discuss protection and a safety margin rather than designing to a zero-gap fit.</li>
</ul>
<div class="note">These are practical starting points, not universal standards. The only reliable confirmation is a physical sample packed with the real product and insert, checked under your actual handling conditions.</div>"""

    styles = """
<h2 id="styles">How measurement works for different box styles</h2>
<p>"Length x width x height" means different things on an RSC, a mailer and a display. Use the matching convention below and state the style in your RFQ.</p>
<div class="table-scroll"><table>
<thead><tr><th>Box style</th><th>What to measure</th><th>Watch-out</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(
    '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td></tr>' % (e(a), e(b), e(c))
    for a, b, c in STYLES
)

    mistakes = """
<h2 id="mistakes">Eight measurement mistakes that cause rework</h2>
<ol>
  <li><strong>Sending outside numbers as inside numbers.</strong> On double wall board the gap is 12-14 mm per axis; the product then will not fit.</li>
  <li><strong>Measuring a flattened box.</strong> Crease take-up and flap folds make flat-panel arithmetic unreliable.</li>
  <li><strong>Reversing length and width.</strong> Always mark L, W and H on a sketch, especially for printed cartons where artwork orientation depends on it.</li>
  <li><strong>Mixing millimetres and inches.</strong> Write the unit on every number; a "12 x 10 x 8" order without a unit is a guaranteed delay.</li>
  <li><strong>Forgetting the insert thickness.</strong> Foam, pulp trays and dividers consume internal space twice (once per side).</li>
  <li><strong>Ignoring flute direction.</strong> Flute run affects folding, panel stiffness and how a box squares up, which can influence effective internal space.</li>
  <li><strong>Assuming the flute letter fixes caliper.</strong> C flute from one mill can differ from another; confirm the nominal caliper and tolerance for your order.</li>
  <li><strong>Omitting the tolerance and measurement method.</strong> "Inside 300 x 200 x 150 mm" means little without an agreed +/- tolerance and whether height is measured closed or to the rim.</li>
</ol>"""

    spec = """
<h2 id="rfq-template">Copy-paste specification template for your RFQ</h2>
<p>Send this block with your inquiry (and attach a sketch or sample when available). It removes the ambiguity that causes most quotation revisions:</p>
<div class="answer-box" style="margin:14px 0">
<pre style="white-space:pre-wrap;font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:13px;line-height:1.7;margin:0" id="dm-template">Box style: Regular Slotted Carton (RSC), FEFCO 0201
Internal L x W x H (assembled, closed): 300 x 200 x 150 mm
Nominal board: C flute single wall, caliper 3.8 mm (confirm actual)
Target external L x W x H: 307.6 x 207.6 x 157.6 mm
Dimensional tolerance: +/-2 mm (confirm per order)
Product: [description], [n] units per carton, filled weight [x] kg
Insert / cushioning: [type and thickness]; clearance [x] mm per axis
Print &amp; finish: [colours, logo placement, coating]
Order quantity: 5,000 units per design
Destination &amp; stacking: [country], [n] pallet layers, [storage conditions]</pre>
</div>
<p><a class="btn btn-primary" href="@@PREFIX@@quote.html?source=measure-corrugated-box">Send this specification for a quote</a></p>"""

    faq_html = '<h2 id="faq">Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2 id="references">References and related guides</h2>
<p>Box style codes, board construction terminology and test methods referenced here follow long-standing industry bodies. Nominal calipers are typical published ranges; specifications and tolerances are confirmed in writing per order.</p>
<ul>
  <li><a href="https://www.fefco.org/" target="_blank" rel="noopener">FEFCO</a> &mdash; European Federation of Corrugated Board Manufacturers; box style codes and measurement conventions.</li>
  <li><a href="https://www.tappi.org/" target="_blank" rel="noopener">TAPPI</a> &mdash; corrugated board and container test methods and terminology.</li>
  <li><a href="https://www.fibrebox.org/" target="_blank" rel="noopener">Fibre Box Association</a> &mdash; corrugated industry standards and dimensional tolerance guidance.</li>
</ul>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/types-of-flutes-in-corrugated-boxes.html">Types of flutes in corrugated boxes</a>,
<a href="@@PREFIX@@resources/rsc-box-guide.html">RSC box basics</a>,
<a href="@@PREFIX@@resources/flute-guide.html">E flute vs B flute vs C flute</a> and
<a href="@@PREFIX@@resources/source-from-china.html">sourcing corrugated boxes from China</a>.</p>
<p class="disclaimer">Corruline is a corrugated packaging manufacturer based in Shenzhen, China. MOQ is 5,000 units per design. This guide is general B2B information, not a specification or a test report.</p>"""

    return (lead + answer + svg + definitions + measure + formula + table + calculator
            + clearance + styles + mistakes + spec + faq_html + sources).replace("@@PREFIX@@", prefix)
