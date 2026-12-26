# -*- coding: utf-8 -*-
"""Content and HTML builder for 'Insulated Shipping Boxes: Specify the Corrugated Outer and Liner System'.

B2B specification guide for chilled and frozen parcel shippers. Thermal
performance is explicitly treated as a system property requiring qualification,
not a claim about corrugated board alone.
"""

FAQ = [
    ["What is an insulated shipping box?",
     "An insulated shipping box is a complete parcel system: a rigid outer shipping carton (usually corrugated fiberboard), an insulating liner or molded cooler, a defined coolant pack-out, and a moisture-control and closure method. The outer carton carries stack load, labels and conveyor handling; the liner and coolant govern temperature hold time. Buying only the outer box, or only the foam insert, does not define a qualified shipper."],
    ["Can a corrugated box be insulated without EPS foam?",
     "Yes, several paper-dominant options exist: reflective foil-laminated corrugated liners, molded paper-fiber panels, and multi-wall corrugated air-chamber constructions. They reduce plastic content and ship flat more efficiently than molded EPS, but hold time depends on liner thickness, coolant mass, ambient profile and seam design. Treat any claim such as '48 hours' as needing qualification on your own lane with a temperature logger."],
    ["How do I choose between EPS, foil-lined board and molded fiber?",
     "EPS molded coolers provide high thermal resistance at low mass and are common for 24-48 hour chilled or frozen lanes, but they are bulky and face municipal restrictions in some markets. Foil-laminated corrugated board ships flat and adds a radiant barrier, but is not a drop-in multi-day EPS replacement. Molded paper-fiber panels are separable and paper-dominant, with moisture sensitivity that must be managed. Final selection follows a thermal trial, not a material label."],
    ["What board grade should the outer corrugated carton have?",
     "Specify the outer carton for packed weight, stack height, humidity and handling — the same way you would specify any shipping carton. A chilled parcel with gel packs is denser than a dry parcel of the same volume and can sit in condensate, so single-wall B or C flute may suit light mailers while BC double wall is a common starting point for heavier protein or seafood loads. Confirm ECT or burst grade on a physical sample."],
    ["How much coolant do I need for an insulated shipping box?",
     "There is no universal ratio. Coolant mass depends on payload mass and temperature, liner thickness, box surface area, ambient temperature, transit hours and whether packs are preconditioned. Industry practice often starts by placing conditioned gel or phase-change packs on top and along the sides of the payload, then validating with a temperature logger through summer and winter profiles. Frozen lanes below 0°F / -18°C typically require dry ice or another qualified refrigerant under carrier rules."],
    ["What should I put on a purchase order for 5,000+ insulated shippers?",
     "State usable inner cavity dimensions, outer carton style and ECT, flute and liner grades, insulation type and thickness, food-contact declaration requirement, moisture barrier or absorbent specification, coolant layout and allowance, closure and tape pattern, print and markings, quantity and Incoterm. Also state the target temperature band and transit hours so the complete pack-out can be validated before production."],
]


def build_body(prefix, esc):
    e = esc
    slug = 'insulated-shipping-boxes-spec'
    cta_href = '%squote.html?source=%s' % (prefix, slug)

    def cta(text, heading='Specify an insulated shipper programme'):
        return ('<div class="answer-box" style="margin:24px 0">'
                '<h3>%s</h3><p>Send your payload size and weight, target temperature band, transit '
                'hours, destination market and monthly volume. Corruline manufactures custom '
                'corrugated outer cartons and protective inserts in China with an MOQ of 5,000 '
                'units per design; liner and coolant specifications are confirmed per order.</p>'
                '<p><a class="btn btn-primary" href="%s">%s</a></p></div>' % (e(heading), cta_href, e(text)))

    def fig(img, alt, caption):
        return ('<figure style="margin:22px 0"><img src="%sassets/img/%s" alt="%s" '
                'loading="lazy" style="width:100%%;height:auto;border-radius:8px;border:1px solid var(--line)">'
                '<figcaption style="font-size:12px;color:var(--muted);margin-top:8px">%s</figcaption></figure>'
                % (prefix, img, e(alt), e(caption)))

    lead = (
        "<p class=\"lead\">Most searches for insulated shipping boxes land on stock EPS cooler kits "
        "with a price per unit. That works for an overnight sample, but it breaks down when a brand "
        "or distributor needs a repeatable chilled or frozen parcel programme at container volumes. "
        "The decision is really two specifications joined together: a corrugated outer carton that "
        "survives handling and stacking, and an insulation-plus-coolant system that holds temperature "
        "on the actual lane. This guide separates the two, shows how to size the cavity, and gives "
        "a qualification workflow before a 5,000+ unit order.</p>"
    )

    short_answer = """
<div class="answer-box">
  <h2>Short answer: how to specify insulated shipping boxes</h2>
  <ol>
    <li><strong>Define the thermal job first.</strong> Fix the product temperature band, payload mass, ambient profile, transit hours and weekend dwell before choosing a box.</li>
    <li><strong>Size the usable cavity, not the product.</strong> Allow room for the product, insulation wall thickness, coolant packs, dividers and void control.</li>
    <li><strong>Specify the outer corrugated carton separately.</strong> Choose flute, wall count and ECT for packed weight, stacked height and moisture exposure — not for the word "insulated".</li>
    <li><strong>Control condensation.</strong> Seal the primary product pack, add a liner or absorbent layer where meltwater is possible, and specify a tape pattern that resists moisture.</li>
    <li><strong>Qualify with a logger.</strong> Run instrumented samples on summer and winter lanes before freezing the die-line, liner thickness and coolant layout.</li>
  </ol>
</div>
"""

    anatomy = """
<h2 id="anatomy">The four layers of an insulated shipping system</h2>
<p>Treating an insulated shipper as a single SKU hides the variables that actually cause failures.
Every qualified programme specifies four layers:</p>
<div class="table-scroll"><table>
<thead><tr><th>Layer</th><th>Function</th><th>Key specifications</th><th>Common failure if ignored</th></tr></thead>
<tbody>
<tr><td><strong>1. Outer corrugated carton</strong></td><td>Carries stack load, barcode label and conveyor handling; protects the liner</td><td>Style (RSC, mailer, wraparound), inside size, flute, ECT or burst, liner grade</td><td>Carton crush or label loss from condensate; wet board loses strength</td></tr>
<tr><td><strong>2. Insulating liner or cooler</strong></td><td>Slows conductive and radiant heat transfer</td><td>Material (EPS, foil-laminated board, molded fiber), wall thickness, joint design</td><td>Open corners and lid gaps dominate heat gain regardless of wall thickness</td></tr>
<tr><td><strong>3. Coolant and payload layout</strong></td><td>Absorbs heat load over the transit window</td><td>Conditioned gel / PCM / dry ice, mass, placement, separation from product</td><td>Freeze burn on produce or chocolate; insufficient mass on hot lanes</td></tr>
<tr><td><strong>4. Moisture and closure control</strong></td><td>Keeps meltwater away from fiberboard and holds the thermal envelope closed</td><td>Sealed product bags, liner bag, absorbent pad, tape pattern, handling marks</td><td>Weakened carton seams, soggy base, rejected load at receiving</td></tr>
</tbody></table></div>
<p>Corrugated board is a structural and handling component, not an insulator on its own. The
flutes trap some still air and a reflective liner reduces radiant heat, but hold time is governed
by the complete assembly. Any supplier claiming a fixed number of hours for a carton without a
lane, payload and coolant definition is selling a guess, not a qualification.</p>
"""

    photo1 = fig('insulated-shipper-liner-cutaway.webp',
                 'Open kraft corrugated insulated shipping box with reflective liner and gel packs',
                 'Illustrative assembly: corrugated outer carton, reflective insulation liner, molded fiber panel and sealed gel packs.')

    cta1 = cta('Request an insulated shipper quote', 'Planning a chilled or frozen parcel programme?')

    options = """
<h2 id="options">Compare insulation and outer-board options</h2>
<div class="table-scroll"><table>
<thead><tr><th>Configuration</th><th>How it ships</th><th>Strengths</th><th>Constraints</th></tr></thead>
<tbody>
<tr><td><strong>Corrugated outer + molded EPS cooler and lid</strong></td><td>Liner nested in outer carton; often shipped separately</td><td>High thermal resistance per unit mass; mature supply chain; strong for 24-48 hour chilled or frozen lanes</td><td>Bulky inbound storage; plastic waste and local EPS restrictions; needs coolant validation</td></tr>
<tr><td><strong>Foil-laminated corrugated liner inside corrugated outer</strong></td><td>Flat-packed cartons and folded liners</td><td>Compact inbound freight; good radiant barrier; paper-dominant outer structure</td><td>Not a multi-day EPS substitute; scores and joints need sealing; food-contact grade must be specified</td></tr>
<tr><td><strong>Molded paper-fiber panels inside corrugated outer</strong></td><td>Flat or nested panels, separable after use</td><td>Paper-dominant, removable components, good cushioning around payload</td><td>Moisture-sensitive; requires liner or absorbent for wet or iced loads</td></tr>
<tr><td><strong>Multi-wall corrugated thermal insert</strong></td><td>Flat-packed die-cut insert</td><td>Simple converting, no foam tooling, printable outer</td><td>Limited hold time; best for short ambient swings rather than deep cold</td></tr>
</tbody></table></div>
<h3>Sizing the usable cavity</h3>
<p>Start with the usable cavity — the space left for product and coolant after the insulation walls
are installed — rather than the outer carton dimension. A catalogue kit named for its foam inside
size is sized this way for a reason: if you fill the cavity with product, you have no room left
for gel packs or air circulation. Build the cavity from the inside out:</p>
<ol>
  <li>Measure the sealed product, including trays or retail cartons.</li>
  <li>Add allowance for coolant packs on top and along the sides, plus dividers that keep the product off direct contact with frozen packs.</li>
  <li>Add insulation wall thickness on all six sides, including base and lid.</li>
  <li>Add outer carton board thickness to reach the external shipping dimensions used for dimensional weight.</li>
</ol>
<p>The external size matters commercially: parcel carriers bill on dimensional weight, so a
cavity that is generous "just in case" can double the freight cost on a long programme. See our
<a href="@@PREFIX@@resources/measure-corrugated-box">internal vs external measurement guide</a>
and <a href="@@PREFIX@@resources/corrugated-box-size-chart">corrugated box size chart</a> for
measurement discipline.</p>
"""

    photo2 = fig('insulated-shipper-outer-stack.webp',
                 'Stacked kraft corrugated outer cartons for insulated cold-chain shipments',
                 'Illustrative outer cartons: board grade is chosen for packed weight, stacking and humidity, separate from liner selection.')

    diagram1 = fig('insulated-shipper-layers.webp',
                   'Cross-section schematic of an insulated shipping box showing outer carton, liner, coolant and payload',
                   'Original schematic, not to scale: structural layers of a qualified insulated shipper.')

    moisture = """
<h2 id="moisture">Moisture, food contact and carrier rules</h2>
<h3>Water is the enemy of the outer carton</h3>
<p>Chilled shippers generate condensation even when nothing leaks. Once meltwater reaches a
corrugated wall, edge crush and stacking strength fall sharply. Practical controls:</p>
<ul>
  <li>Seal the primary product in a food-suitable bag or tray before it enters the cavity.</li>
  <li>Use a continuous inner liner bag or moisture barrier where thaw water or wet ice is possible; tape the liner closed rather than relying on a loose fold.</li>
  <li>Separate frozen gel packs from freeze-sensitive products with a corrugated divider or kraft layer.</li>
  <li>Place an absorbent pad beneath the payload when condensate is expected.</li>
  <li>Specify water-activated kraft tape or a moisture-resistant closure for the outer carton on long or humid lanes.</li>
</ul>
<h3>Declarations and dangerous goods</h3>
<p>Food-contact suitability is not automatic. If the liner or inner film touches food, request the
declaration that matches the destination market — for example FDA food-contact requirements in
the United States or EU framework Regulation (EC) No 1935/2004 and, where applicable, Commission
Regulation (EU) No 10/2011 for plastics — and confirm who supplies each component. Corruline does
not issue food-contact or thermal-performance certificates that have not been verified for the
specific order.</p>
<p>Dry ice is regulated as a hazardous material in air transport (UN 1845 in the US system, with
packaging, marking, documentation and quantity limits set by the carrier and authority). A dry-ice
shipper must be vented so sublimation gas cannot pressurise a sealed carton. Gel packs and phase-change
materials have their own carrier and disposal rules; check the current USPS Publication 52, IATA
and carrier tariff for your lane before shipping.</p>
"""

    cta2 = cta('Send your payload and lane for a structure review', 'Need a outer carton matched to a liner system?')

    diagram2 = fig('insulated-shipper-qualification.webp',
                   'Six-step thermal qualification workflow for insulated shipping boxes',
                   'Original schematic, not to scale: qualification sequence before a 5,000+ unit custom order.')

    qualification = """
<h2 id="qualification">Qualify the shipper before ordering 5,000 units</h2>
<p>A paper specification cannot prove temperature hold time. Instrument three physical samples
with a calibrated temperature logger placed where the product is most vulnerable, and run this
sequence:</p>
<ol>
  <li><strong>Freeze the lane definition.</strong> Target temperature band, origin and destination climate, transit hours, weekend dwell and service level.</li>
  <li><strong>Condition the payload and coolant.</strong> Pre-cool product where required and condition gel or PCM packs to the planned state; log the starting condition.</li>
  <li><strong>Pack to a written work instruction.</strong> Fix coolant mass, positions, divider placement, liner folds and tape pattern so every sample is assembled the same way.</li>
  <li><strong>Test representative profiles.</strong> Summer and winter ambient profiles; for formal qualification use <strong>ISTA 7D</strong> (temperature-controlled distribution) or <strong>ISTA 7E</strong> (temperature-controlled parcel) as references.</li>
  <li><strong>Inspect on arrival.</strong> Download logger data, check product temperature, carton condition, seal integrity and moisture, and note any deviation.</li>
  <li><strong>Freeze the bill of materials.</strong> Fix outer carton die-line, board grade, liner, coolant specification and assembly steps as the controlled pack-out.</li>
</ol>
<p>Also validate structural performance with <strong>ASTM D642 / ISO 12048</strong> for carton
compression and <strong>ISO 2234</strong> for loaded stacking, because wet or dense chilled
parcels behave differently from dry ones. For wider board-strength background, see our
<a href="@@PREFIX@@resources/how-much-weight-can-a-corrugated-box-hold">box weight capacity guide</a>
and <a href="@@PREFIX@@resources/how-to-choose-the-right-flute">flute selection guide</a>.</p>
"""

    quote = """
<h2 id="quote">What drives a bulk insulated shipper quotation</h2>
<div class="table-scroll"><table>
<thead><tr><th>Variable</th><th>Why it changes the quote</th><th>What to send us</th></tr></thead>
<tbody>
<tr><td>Outer carton size and style</td><td>Sets board area, die tooling and cube efficiency</td><td>Usable cavity required, outer limits, preferred style</td></tr>
<tr><td>Outer board grade</td><td>Dense, wet loads and stacks need stronger board</td><td>Packed weight, stack layers, humidity and route</td></tr>
<tr><td>Liner type and thickness</td><td>Material cost, inbound freight and thermal behaviour</td><td>EPS / foil-lined / molded fiber preference, wall thickness</td></tr>
<tr><td>Moisture-control components</td><td>Liners, absorbents and tape add converting steps</td><td>Wet or dry payload, condensation risk</td></tr>
<tr><td>Print, assembly and volume</td><td>Plates, kitting labour and setup amortisation</td><td>1-2 colour flexo, flat vs assembled supply, annual volume, Incoterm</td></tr>
</tbody></table></div>
<p>Corruline was founded in 2008 and manufactures custom corrugated packaging in China with an
MOQ of <strong>5,000 units per design</strong>. We quote the corrugated outer carton, printed
sleeve and structural inserts as separate lines; insulation liners and coolants are specified
with the buyer and confirmed for availability and compliance per order. Related ranges:
<a href="@@PREFIX@@products/corrugated-shipping-boxes">corrugated shipping boxes</a>,
<a href="@@PREFIX@@products/corrugated-inserts-partitions">corrugated inserts &amp; partitions</a> and
<a href="@@PREFIX@@products/heavy-duty-corrugated-boxes">heavy-duty corrugated boxes</a>.
Further reading: <a href="@@PREFIX@@resources/cost-factors">cost factors guide</a>,
<a href="@@PREFIX@@resources">Resources hub</a> and <a href="@@PREFIX@@solutions.html">solutions overview</a>.</p>
"""

    cta3 = cta('Start an insulated shipper quotation', 'Ready to develop a 5,000+ unit programme?')

    sources = """
<h2 id="sources">Standards and references</h2>
<ul style="font-size:13px;color:var(--muted)">
  <li>ISTA 7D / 7E, <em>Testing of Packaged-Products for Temperature-Controlled Distribution and Transport</em> — <a href="https://ista.org/" target="_blank" rel="noopener">ista.org</a></li>
  <li>ASTM D642, <em>Compressive Resistance of Shipping Containers</em> — <a href="https://www.astm.org/" target="_blank" rel="noopener">astm.org</a>; ISO 12048 (compression) and ISO 2234 (stacking) — <a href="https://www.iso.org/" target="_blank" rel="noopener">iso.org</a></li>
  <li>USPS Publication 52 (dry ice and restricted mail) — <a href="https://pe.usps.com/" target="_blank" rel="noopener">pe.usps.com</a>; IATA Dangerous Goods Regulations for air transport — <a href="https://www.iata.org/" target="_blank" rel="noopener">iata.org</a></li>
  <li>US FDA food-contact requirements — <a href="https://www.fda.gov/" target="_blank" rel="noopener">fda.gov</a>; EU Regulation (EC) No 1935/2004 and Commission Regulation (EU) No 10/2011 — <a href="https://eur-lex.europa.eu/" target="_blank" rel="noopener">eur-lex.europa.eu</a></li>
</ul>
<p style="font-size:13px;color:var(--muted)">No hold time, temperature performance or food-contact
compliance is claimed for a generic construction. Corruline does not publish unverified test
results, prices or certifications; system design and acceptance criteria are confirmed per order.</p>
"""

    faq_html = '<h2>FAQ</h2><div class="faq">%s</div>' % ''.join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    )

    return (lead + short_answer + anatomy + photo1 + cta1 + options + photo2 + diagram1
            + moisture + cta2 + diagram2 + qualification + quote + cta3 + sources + faq_html).replace("@@PREFIX@@", prefix)
