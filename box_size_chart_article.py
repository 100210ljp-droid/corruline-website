# -*- coding: utf-8 -*-
"""Content and HTML builder for the 'Corrugated Box Size Chart: Common Sizes and When to Use Them' guide.

Technical explainer, not a supplier ranking. Stock sizes below are widely used
catalogue sizes in North America (inches) and metric markets (mm), not a single
mandatory standard. Board grade suggestions are starting points for sampling;
finished dimensions, board grade and pallet pattern are confirmed per order.
"""

import json

FAQ = [
    ["Is there a single standard corrugated box size?",
     "No. FEFCO 0201 (RSC) is a standard box style, not a fixed size. Converters stock popular sizes because they match common products and carrier limits, but custom boxes are cut to your inside dimensions. In North America, stock sizes run from 4 x 4 x 4 in up to 24 x 18 x 18 in and beyond; in metric markets, common RSC sizes run from 200 x 150 x 100 mm to 600 x 400 x 400 mm."],
    ["Are box chart sizes inside or outside dimensions?",
     "Box size charts normally quote inside dimensions (length x width x height), because those define the usable space for the product. Outside dimensions add two board calipers per axis (for example +7.6 mm on C flute 3.8 mm and +13 mm on double wall BC 6.5 mm). Always confirm the basis before comparing a chart with a quotation."],
    ["What is the most common shipping box size?",
     "For e-commerce parcels, roughly 12 x 10 x 8 in (305 x 254 x 203 mm) and 8 x 8 x 8 in (203 x 203 x 203 mm) are among the most widely stocked sizes. In metric markets, 300 x 200 x 150 mm and 400 x 300 x 250 mm are common general-shipping workhorses. The best size for your order is the smallest box that fits the product, inserts and clearance."],
    ["How do I choose a box size for my product?",
     "Measure the packed product on all three axes, add clearance (typically 3-5 mm per axis for rigid hand-packed goods) plus the full thickness of any liner, divider or cushioning on each affected side, then compare the result with a stock size or specify a custom size. Check that the base footprint also works with your pallet and that the packed weight fits the board grade."],
    ["Should I use a stock size or a custom size?",
     "Stock sizes suit low volumes, mixed SKUs and fast replenishment, and avoid tooling. At volume (Corruline MOQ is 5,000 units per design), a right-sized custom carton reduces void fill, dimensional-weight charges and damage, and can improve pallet utilisation enough to offset the dedicated die. Compare landed cost, not unit price alone."],
    ["How does box size affect shipping cost?",
     "Carriers charge by actual weight or volumetric (dimensional) weight, whichever is higher. A common estimator is L x W x H (cm) divided by 5000 for express/air or 6000-8000 for road freight, though divisors vary by carrier. A 40 x 30 x 25 cm box calculates to 6.0 kg at 5000 and 3.75 kg at 8000. Oversizing increases both empty space and billable volume."],
    ["What box size fits a standard pallet best?",
     "Start from the pallet footprint: 1200 x 800 mm (EUR), 1200 x 1000 mm (ISO) or 48 x 40 in / 1219 x 1016 mm (US GMA). Choose a carton base that divides into that footprint with little overhang and test both orientations. For example, a 400 x 300 mm base fits 8 cartons per layer on a 1200 x 800 mm pallet when rotated (300 along 1200, 400 along 800), versus 6 in the unrotated layout."],
    ["Does a bigger box need a stronger board grade?",
     "Not necessarily. Board strength depends on packed weight, stack height, humidity and handling, not just size. A large but light box of soft goods can use single wall, while a small box of dense metal parts may need double wall. Size affects board area, freight and box compression (larger perimeter helps BCT, but tall panels buckle more easily), so size and grade are checked together."],
]

# Imperial stock sizes: inches, mm, typical use, starting board suggestion
IMPERIAL = [
    ["4 x 4 x 4 in", "102 x 102 x 102", "Small parts, jewellery, samples", "E/B flute, 23-26 ECT"],
    ["6 x 6 x 6 in", "152 x 152 x 152", "Cosmetics, accessories, small gifts", "B flute, 26-29 ECT"],
    ["8 x 6 x 4 in", "203 x 152 x 102", "Books, apparel, flat mailers", "E/B flute, 26-32 ECT"],
    ["8 x 8 x 8 in", "203 x 203 x 203", "Small parcels, coffee, gift sets", "B/C flute, 32 ECT"],
    ["10 x 8 x 6 in", "254 x 203 x 152", "Accessories, small electronics", "C flute, 32 ECT"],
    ["12 x 10 x 8 in", "305 x 254 x 203", "Standard e-commerce parcel", "C flute, 32 ECT"],
    ["12 x 12 x 12 in", "305 x 305 x 305", "Medium retail, kitchenware", "C flute, 32 ECT"],
    ["14 x 14 x 14 in", "356 x 356 x 356", "Medium moving and home goods", "C flute, 32-44 ECT"],
    ["16 x 12 x 8 in", "406 x 305 x 203", "Clothing, multi-item orders", "C flute, 32 ECT"],
    ["18 x 12 x 8 in", "457 x 305 x 203", "Books, dense retail cases", "C flute, 32-44 ECT"],
    ["18 x 14 x 12 in", "457 x 356 x 305", "Large moving / export cartons", "C or BC, 44-48 ECT"],
    ["20 x 16 x 12 in", "508 x 406 x 305", "Large parcels, small appliances", "BC double wall, 48 ECT"],
    ["24 x 18 x 18 in", "610 x 457 x 457", "Bulk goods, large moving boxes", "BC double wall, 48-51 ECT"],
]

# Metric common sizes: mm, inches, typical use, starting board
METRIC = [
    ["200 x 150 x 100 mm", "7.9 x 5.9 x 3.9", "Accessories, samples, small parts", "E/B flute, 26 ECT"],
    ["250 x 200 x 150 mm", "9.8 x 7.9 x 5.9", "Cosmetics, supplements, small appliances", "B flute, 26-29 ECT"],
    ["300 x 200 x 150 mm", "11.8 x 7.9 x 5.9", "Light e-commerce, books, retail packs", "B/C flute, 32 ECT"],
    ["300 x 200 x 200 mm", "11.8 x 7.9 x 7.9", "Shoes, toys, medium retail goods", "C flute, 32 ECT"],
    ["350 x 250 x 200 mm", "13.8 x 9.8 x 7.9", "Apparel, home textiles, daily goods", "C flute, 32 ECT"],
    ["400 x 300 x 250 mm", "15.7 x 11.8 x 9.8", "General shipping workhorse", "C flute, 32 ECT"],
    ["450 x 350 x 300 mm", "17.7 x 13.8 x 11.8", "Small appliances, hardware", "C or BC, 40-44 ECT"],
    ["500 x 400 x 350 mm", "19.7 x 15.7 x 13.8", "Furniture parts, mechanical components", "BC double wall, 48 ECT"],
    ["600 x 400 x 400 mm", "23.6 x 15.7 x 15.7", "Bulky goods, consolidated shipments", "BC double wall, 48-51 ECT"],
]

SPECIAL = [
    ["18 x 6 x 6 in (457 x 152 x 152 mm)", "Long / narrow", "Lamps, bottles, tools, tubes", "C flute or BC for heavy density"],
    ["12 x 12 x 36 in (305 x 305 x 914 mm)", "Tall", "Posters, pipes, umbrellas, rolled goods", "C flute with reinforced seams"],
    ["30 x 30 x 30 in (762 x 762 x 762 mm)", "Cube / pallet box", "Bulk solids, industrial parts", "Double wall BC or triple wall"],
    ["Multi-depth RSC", "Adjustable height", "Mixed-height SKU ranges in fulfilment", "B/C flute with extra score lines"],
]

STYLES = [
    ["RSC (FEFCO 0201)", "Small to very large", "General shipping, storage and pallet distribution; flaps meet at centre and ship flat.", "Most economical; the default starting point."],
    ["Die-cut mailer / book wrap", "Small to medium", "Apparel, books, cosmetics and direct-to-consumer parcels.", "Fast closure, retail presentation; usually E or B flute."],
    ["Full overlap (FOL, 0204)", "Small to large", "Heavy or narrow contents that need a double layer on top and bottom.", "Better top strength and puncture protection than RSC."],
    ["Multi-depth box", "Small to medium", "Fulfilment with varying product heights; one carton folds to 2-4 depths.", "Cuts box SKUs, void fill and dimensional weight."],
    ["Half slotted carton / tray (0200)", "Medium to large", "Open-top display, produce or palletised trays.", "Easy access; pair with a separate lid or stretch wrap."],
    ["Pallet box / Gaylord", "Large", "Bulk industrial components and export consolidation.", "Match footprint to pallet; usually double or triple wall."],
]

# Interactive matcher stock options (mm): label, L, W, H
STOCK_MM = [
    ["200 x 150 x 100 mm", 200, 150, 100],
    ["250 x 200 x 150 mm", 250, 200, 150],
    ["300 x 200 x 150 mm", 300, 200, 150],
    ["300 x 200 x 200 mm", 300, 200, 200],
    ["350 x 250 x 200 mm", 350, 250, 200],
    ["400 x 300 x 250 mm", 400, 300, 250],
    ["450 x 350 x 300 mm", 450, 350, 300],
    ["500 x 400 x 350 mm", 500, 400, 350],
    ["600 x 400 x 400 mm", 600, 400, 400],
]



DEFAULT_MATCHER_HEADING = 'Size matcher &amp; pallet-layer estimator'
DEFAULT_MATCHER_INTRO = """<p>Enter your product dimensions and packing allowance. The tool calculates the recommended
internal carton size, finds the nearest stock size that fits, estimates volumetric weight and
shows how many cartons fit per layer on a chosen pallet in each orientation.</p>"""


def size_matcher_widget(pfx='sz', match_fn='corrulineSizeMatch', copy_fn='corrulineSizeCopy',
                        anchor='matcher', heading=None, intro=None, extra=''):
    """Interactive size matcher reused on the size-chart guide and the homepage."""
    tpl = """<h2 id="@@ANCHOR@@">@@HEADING@@</h2>
@@INTRO@@
<div class="answer-box">
  <div class="form-grid" style="grid-template-columns:repeat(auto-fit,minmax(140px,1fr))">
    <label>Product length (mm)<input id="@@PFX@@-l" type="number" min="20" max="2000" step="5" value="290"></label>
    <label>Product width (mm)<input id="@@PFX@@-w" type="number" min="20" max="2000" step="5" value="190"></label>
    <label>Product height (mm)<input id="@@PFX@@-h" type="number" min="20" max="2000" step="5" value="140"></label>
    <label>Clearance per side (mm)<input id="@@PFX@@-cl" type="number" min="0" max="50" step="1" value="3"></label>
    <label>Insert / padding per side (mm)<input id="@@PFX@@-in" type="number" min="0" max="50" step="1" value="0"></label>
    <label>Board caliper t (mm)<select id="@@PFX@@-t">
      <option value="1.4">E flute (~1.4 mm)</option>
      <option value="2.8">B flute (~2.8 mm)</option>
      <option value="3.8" selected>C flute (~3.8 mm)</option>
      <option value="6.5">BC double wall (~6.5 mm)</option>
    </select></label>
    <label>Pallet footprint<select id="@@PFX@@-pal">
      <option value="1200x800" selected>EUR 1200 x 800 mm</option>
      <option value="1200x1000">ISO 1200 x 1000 mm</option>
      <option value="1219x1016">US GMA 1219 x 1016 mm</option>
      <option value="none">No pallet check</option>
    </select></label>
  </div>
  <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
    <button class="btn btn-primary" type="button" onclick="@@MATCH@@()">Match size</button>
    <button class="btn btn-outline" type="button" onclick="@@COPY@@()">Copy size brief</button>
  </div>
  <div id="@@PFX@@-out" style="margin-top:16px;line-height:1.7"></div>
  <p class="disclaimer" style="margin-top:10px">Pallet-layer estimate uses simple grid packing of outside base dimensions with no mixed orientations, overhang or container height constraint. Confirm pallet pattern, board grade, tolerances and physical fit on a sample before production.</p>@@EXTRA@@
</div>
<script>
var CORRULINE_STOCK_MM = @@STOCK@@;
function @@MATCH@@(){
  var pL=parseFloat(document.getElementById('@@PFX@@-l').value)||290,
      pW=parseFloat(document.getElementById('@@PFX@@-w').value)||190,
      pH=parseFloat(document.getElementById('@@PFX@@-h').value)||140,
      cl=parseFloat(document.getElementById('@@PFX@@-cl').value)||0,
      ins=parseFloat(document.getElementById('@@PFX@@-in').value)||0,
      t=parseFloat(document.getElementById('@@PFX@@-t').value)||3.8,
      pal=document.getElementById('@@PFX@@-pal').value;
  var allow=2*(cl+ins);
  var iL=pL+allow, iW=pW+allow, iH=pH+allow;
  if(iL<iW){var tmp=iL;iL=iW;iW=tmp;}
  var oL=iL+2*t, oW=iW+2*t, oH=iH+2*t;
  var volAir=(oL/10)*(oW/10)*(oH/10)/5000, volRoad=(oL/10)*(oW/10)*(oH/10)/8000;
  var fit=null;
  CORRULINE_STOCK_MM.forEach(function(s){
    var dims=[s[1],s[2],s[3]].sort(function(a,b){return b-a;});
    if(dims[0]>=iL && dims[1]>=iW && dims[2]>=iH && (!fit || (s[1]*s[2]*s[3])<(fit[1]*fit[2]*fit[3]))) fit=s;
  });
  var palText='';
  if(pal!=='none'){
    var pp=pal.split('x'), pA=parseFloat(pp[0]), pB=parseFloat(pp[1]);
    var nA=Math.floor(pA/oL)*Math.floor(pB/oW);
    var nB=Math.floor(pA/oW)*Math.floor(pB/oL);
    var best=Math.max(nA,nB);
    palText='<br><strong>Pallet layers:</strong> '+nA+' per layer (standard) / '+nB+' per layer (rotated) &rarr; best <strong>'+best+'</strong> cartons per layer on '+pA+' x '+pB+' mm';
  }
  var stockText=fit ? 'Nearest fitting stock size: <strong>'+fit[0]+'</strong>' : 'No listed stock size fits &mdash; specify a <strong>custom internal size</strong>';
  var brief='Product '+pL+' x '+pW+' x '+pH+' mm; clearance '+cl+' mm/side; insert '+ins+' mm/side; board t='+t+
    ' mm. Recommended internal '+iL.toFixed(0)+' x '+iW.toFixed(0)+' x '+iH.toFixed(0)+' mm; external approx. '+
    oL.toFixed(1)+' x '+oW.toFixed(1)+' x '+oH.toFixed(1)+' mm. '+stockText.replace(/<[^>]+>/g,'')+
    '. Volumetric weight ~'+volAir.toFixed(2)+' kg @5000. MOQ 5,000 units per design.';
  document.getElementById('@@PFX@@-out').innerHTML=
    '<div class="answer-box" style="background:#f7f4ee;margin:0"><strong>Recommended internal size:</strong> '+
    '<span style="font-size:21px;font-weight:700;color:var(--navy)">'+iL.toFixed(0)+' &times; '+iW.toFixed(0)+' &times; '+iH.toFixed(0)+' mm</span><br>'+
    '<strong>Estimated external size:</strong> '+oL.toFixed(1)+' &times; '+oW.toFixed(1)+' &times; '+oH.toFixed(1)+' mm<br>'+
    stockText+'<br>'+
    '<strong>Volumetric weight:</strong> ~'+volAir.toFixed(2)+' kg (@5000) / ~'+volRoad.toFixed(2)+' kg (@8000)'+palText+
    '<br><code style="display:block;white-space:pre-wrap;font-size:12px;margin-top:10px" id="@@PFX@@-brief">'+brief+'</code></div>';
}
function @@COPY@@(){
  var el=document.getElementById('@@PFX@@-brief'); if(!el){@@MATCH@@();el=document.getElementById('@@PFX@@-brief');}
  if(navigator.clipboard){navigator.clipboard.writeText(el.textContent);}
}
@@MATCH@@();
</script>"""
    return (tpl
            .replace('@@PFX@@', pfx)
            .replace('@@MATCH@@', match_fn)
            .replace('@@COPY@@', copy_fn)
            .replace('@@ANCHOR@@', anchor)
            .replace('@@HEADING@@', heading or DEFAULT_MATCHER_HEADING)
            .replace('@@INTRO@@', intro if intro is not None else DEFAULT_MATCHER_INTRO)
            .replace('@@EXTRA@@', ('\n' + extra) if extra else '')
            .replace('@@STOCK@@', json.dumps(STOCK_MM)))


def build_body(prefix, esc):
    e = esc

    lead = (
        "<p class=\"lead\">There is no single mandatory \"standard\" corrugated box size. Instead, "
        "the industry clusters around a set of widely stocked internal dimensions that suit common "
        "products, carrier limits and pallet footprints. This size chart brings the common "
        "imperial and metric sizes together with what each one is used for, the board grade to "
        "start from, and a calculator to match your product to a size.</p>"
    )

    answer = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>Most size charts quote <strong>inside L x W x H</strong>. Common North American stock sizes run
  from <strong>4 x 4 x 4 in</strong> (small parts) through <strong>8 x 8 x 8 in</strong> and
  <strong>12 x 10 x 8 in</strong> (e-commerce workhorses) to <strong>18 x 14 x 12 in</strong> and
  <strong>24 x 18 x 18 in</strong> (large moving and export cartons). Common metric sizes run from
  <strong>200 x 150 x 100 mm</strong> to <strong>600 x 400 x 400 mm</strong>, with
  <strong>300 x 200 x 150 mm</strong> and <strong>400 x 300 x 250 mm</strong> as everyday
  shipping sizes. Add twice the board caliper to get outside dimensions, and choose the board
  grade from packed weight and stacking &mdash; not from size alone.</p>
</div>"""

    conventions = """
<h2 id="conventions">How to read any box size chart</h2>
<ul>
  <li><strong>Inside vs outside:</strong> Charts normally list internal dimensions. Outside dimensions add 2 &times; board caliper per axis; see our <a href="@@PREFIX@@resources/measure-corrugated-box.html">measurement guide</a> and <a href="@@PREFIX@@resources/measure-corrugated-box.html#calculator">converter</a>.</li>
  <li><strong>L x W x H order:</strong> Length is the longer base side, width is the shorter base side, height is vertical when the box stands on its base. Mark the axes on a sketch to avoid reversed artwork.</li>
  <li><strong>Style matters:</strong> A 400 x 300 x 250 mm RSC is not the same usable shape as a die-cut mailer of the same numbers; check flap and lid construction.</li>
  <li><strong>Tolerance:</strong> Production dimensional tolerance is commonly +/-2 to +/-3 mm, confirmed per order.</li>
  <li><strong>Stock is not a standard:</strong> The sizes below are widely used catalogue sizes, not legal or ISO mandates. Any inside dimension can be made to order at commercial volume.</li>
</ul>"""

    imp_rows = "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % tuple(e(x) for x in row) for row in IMPERIAL
    )
    imp = """
<h2 id="imperial-chart">Common North American stock sizes (inches, inside)</h2>
<p>These are widely stocked RSC / shipping carton sizes in inches, with approximate metric
equivalents. Board grades are screening starting points for typical contents; confirm against
packed weight, stack height and route using our <a href="@@PREFIX@@resources/single-vs-double-wall-weight-capacity.html">capacity-by-grade guide</a>.</p>
<div class="table-scroll"><table>
<thead><tr><th>Inside L x W x H</th><th>Approx. mm</th><th>When to use it</th><th>Starting board suggestion</th></tr></thead>
<tbody>@@ROWS@@</tbody></table></div>
<p class="disclaimer">Long and tall catalogue formats also exist for specific goods: 18 x 6 x 6 in (457 x 152 x 152 mm) for lamps and bottles, 12 x 12 x 36 in (305 x 305 x 914 mm) for posters and pipes, and 12 x 12 x 48 in (305 x 305 x 1219 mm) for rolled goods.</p>
""".replace("@@ROWS@@", imp_rows)

    met_rows = "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % tuple(e(x) for x in row) for row in METRIC
    )
    met = """
<h2 id="metric-chart">Common metric sizes (mm, inside)</h2>
<p>Metric RSC sizes are the everyday reference for Asian, European and many export supply chains.
The 400 x 300 x 250 mm and 450 x 350 x 300 mm footprints are also popular because they divide
efficiently onto 1200 x 800 mm and 1200 x 1000 mm pallets.</p>
<div class="table-scroll"><table>
<thead><tr><th>Inside L x W x H</th><th>Approx. inches</th><th>When to use it</th><th>Starting board suggestion</th></tr></thead>
<tbody>@@ROWS@@</tbody></table></div>
""".replace("@@ROWS@@", met_rows)

    special_rows = "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % tuple(e(x) for x in row) for row in SPECIAL
    )
    special = """
<h2 id="special-formats">Special formats beyond the standard chart</h2>
<div class="table-scroll"><table>
<thead><tr><th>Format</th><th>Shape</th><th>Typical contents</th><th>Construction note</th></tr></thead>
<tbody>@@ROWS@@</tbody></table></div>
<p>See our <a href="@@PREFIX@@products/multi-depth-boxes.html">multi-depth box page</a> for how one
carton can replace several fixed heights in a fulfilment range.</p>
""".replace("@@ROWS@@", special_rows)

    style_rows = "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % tuple(e(x) for x in row) for row in STYLES
    )
    styles = """
<h2 id="styles">Match the box style to the size and job</h2>
<div class="table-scroll"><table>
<thead><tr><th>Box style</th><th>Size range</th><th>When to use it</th><th>Why</th></tr></thead>
<tbody>@@ROWS@@</tbody></table></div>
""".replace("@@ROWS@@", style_rows)

    pallet = """
<h2 id="pallet-fit">Pallet and freight fit: why the base matters most</h2>
<p>Once a carton leaves your packing line, its <strong>base footprint</strong> decides how many
boxes fit on a pallet and how much container space you pay for. The three most common pallet
footprints are <strong>1200 x 800 mm (EUR)</strong>, <strong>1200 x 1000 mm (ISO)</strong> and
<strong>48 x 40 in / 1219 x 1016 mm (US GMA)</strong>. A small change in carton length or width
can add a whole row per layer.</p>
<div class="answer-box" style="margin:14px 0">
<p style="margin:0"><strong>Worked example:</strong> a 400 x 300 mm base on a 1200 x 800 mm EUR pallet.</p>
<ul style="margin:8px 0 0">
  <li><strong>Layout A</strong> (400 mm along 1200, 300 mm along 800): 3 &times; 2 = <strong>6 cartons per layer</strong>.</li>
  <li><strong>Layout B</strong> (rotate: 300 mm along 1200, 400 mm along 800): 4 &times; 2 = <strong>8 cartons per layer</strong>.</li>
</ul>
<p style="margin:8px 0 0;font-size:14px;color:var(--muted)">Same carton, same pallet, 33% more per layer simply by choosing the base orientation before the die is cut. The example uses nominal dimensions for clarity; in real pallet planning, use <strong>outside</strong> dimensions (add 2t per axis) and allow for overhang, which can reduce the exact grid count &mdash; the estimator below applies outside dimensions automatically.</p>
</div>
<h3 id="dim-weight">Volumetric (dimensional) weight</h3>
<p>Carriers bill the greater of actual weight and volumetric weight. A common screening formula
is <strong>L x W x H (cm) &divide; divisor</strong>, where the divisor is typically around
<strong>5000 for express / air</strong> and <strong>6000-8000 for road freight</strong>, depending
on the carrier and service. For a 40 x 30 x 25 cm box: 30,000 &divide; 5000 = <strong>6.0 kg</strong>
and 30,000 &divide; 8000 = <strong>3.75 kg</strong>. Trimming 2-3 cm from each axis reduces both
void fill and billable volume across every shipment.</p>"""

    calculator = size_matcher_widget()

    choose = """
<h2 id="choose">How to pick the right size in 6 steps</h2>
<ol>
  <li><strong>Measure the packed contents.</strong> Use the largest real product or packed array, not a single sample that happens to be smaller.</li>
  <li><strong>Add clearance and protection.</strong> Add 3-5 mm total clearance per axis for rigid hand-packed goods, plus the full thickness of every insert, pad or divider on each affected side.</li>
  <li><strong>Compare with the chart.</strong> If a stock size fits without excessive empty space, start there. If the gap is more than roughly 10-15% of a dimension, a custom size will save material and freight at volume.</li>
  <li><strong>Check the base against your pallet.</strong> Test both rotations on your pallet footprint before locking length and width; see the worked example above.</li>
  <li><strong>Match the grade to weight and stacking.</strong> Size does not determine board strength. Verify the certified gross weight and BCT for your packed weight, stack layers and route.</li>
  <li><strong>Approve a physical sample.</strong> Pack the real contents, seal the box and run a drop, vibration or stack check before placing a bulk order.</li>
</ol>
<h2 id="mistakes">Common size-selection mistakes</h2>
<ul>
  <li><strong>Oversizing to avoid damage.</strong> Empty space lets products shift; right-size the box and spend the saving on proper inserts instead.</li>
  <li><strong>Ignoring dimensional weight.</strong> A few extra centimetres on every order add up to a significant freight surcharge.</li>
  <li><strong>Mixing inside and outside dimensions.</strong> Ordering outside numbers as inside numbers makes the product too tight or causes a pallet mismatch.</li>
  <li><strong>Forgetting inserts and cushioning.</strong> Foam, pulp trays and dividers consume internal space on both sides.</li>
  <li><strong>Designing only for the product, not the pallet.</strong> A size that packs poorly onto a pallet raises landed cost on every container.</li>
  <li><strong>Using stock sizes past the point where custom pays.</strong> At 5,000 units per design, a right-sized die and print often cost less overall than oversized stock cartons.</li>
  <li><strong>Assuming size implies strength.</strong> A small box of dense metal parts may need double wall while a large box of soft goods does not.</li>
</ul>"""

    spec = """
<h2 id="spec">Copy-paste size specification for your RFQ</h2>
<div class="answer-box" style="margin:14px 0">
<pre style="white-space:pre-wrap;font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:13px;line-height:1.7;margin:0">Box style: Regular Slotted Carton (RSC), FEFCO 0201
Inside L x W x H: 300 x 200 x 150 mm (assembled, closed)
Target external L x W x H: [calculated from board caliper]
Dimensional tolerance: +/-2 mm (confirm per order)
Board: [flute / wall / ECT grade]; nominal caliper [x] mm
Product: [description], [n] units per carton, filled weight [x] kg
Insert / clearance: [type, thickness], [x] mm per side
Pallet / container: [footprint], target [n] cartons per layer
Quantity: 5,000 units per design</pre>
</div>
<p><a class="btn btn-primary" href="@@PREFIX@@quote.html?source=corrugated-box-size-chart">Request a size and board recommendation</a></p>"""

    faq_html = '<h2 id="faq">Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2 id="references">Notes and related guides</h2>
<p>The imperial and metric sizes listed are commonly stocked catalogue sizes compiled from
published packaging distributor charts and industry references; they are not a single mandatory
standard. Confirm inside/outside basis, tolerance, board grade and pallet fit in writing for your
order.</p>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/measure-corrugated-box.html">How to measure a corrugated box</a>,
<a href="@@PREFIX@@resources/single-vs-double-wall-weight-capacity.html">Single Wall vs Double Wall weight capacity</a>,
<a href="@@PREFIX@@resources/ect-rating-chart.html">ECT Rating Chart: 32 / 40 / 44 ECT</a>,
<a href="@@PREFIX@@resources/rsc-box-guide.html">RSC box basics</a>,
<a href="@@PREFIX@@resources/flute-guide.html">E flute vs B flute vs C flute</a> and
<a href="@@PREFIX@@products/multi-depth-boxes.html">Custom multi-depth boxes</a> and
<a href="@@PREFIX@@resources/gaylord-box-bulk-buyers-guide.html">What Is a Gaylord Box? A Guide for Bulk Material Buyers</a>.</p>
<p class="disclaimer">Corruline is a corrugated packaging manufacturer based in Shenzhen, China.
MOQ is 5,000 units per design. This guide is general B2B information, not a specification or a test report.</p>"""

    return (lead + answer + conventions + imp + met + special + styles + pallet
            + calculator + choose + spec + faq_html + sources).replace("@@PREFIX@@", prefix)
