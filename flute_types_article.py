# -*- coding: utf-8 -*-
"""Content and HTML builder for the 'types of flutes in corrugated boxes' guide.

This is a technical explainer, not a supplier ranking. Flute caliper and flute
counts below are published industry reference ranges; actual values vary by
mill, liner and process and are confirmed per order. References point to
long-standing industry bodies and reference pages, read on 16 December 2026.
"""

FAQ = [
    ["Which flute is the strongest?",
     "Strength comes from the board as a system, not the flute name alone. Taller flutes such as A and C generally give more cushioning and stacking strength, and double or triple wall board is stronger than single wall. Liner grade, board weight, box design and test values (ECT and BCT) matter just as much. For real loads, specify the target test value and validate a sample."],
    ["Do the letters A, B, C, E and F indicate a strength ranking?",
     "No. The letters are historical names for flute profiles and do not form a clean size or strength order. By thickness the common profiles run A (thickest), then C, B, E and F (thinnest). Always compare actual caliper, flutes per metre and test values rather than relying on the letter."],
    ["Which flute is best for high-quality printing?",
     "E and F flute are the usual choice because their fine, tight flutes give a smoother outer surface. For graphics on thicker B or C flute, white-top liners or litho-lamination are used. Fine flutes print better but cushion less, so balance appearance against protection."],
    ["What is micro flute?",
     "Micro flute is a general term for the thin profiles, mainly E, F and finer grades such as G or N. They are roughly 0.5–1.6 mm thick, fold cleanly and take detailed print, which is why they are used for retail boxes, mailers and displays. They offer less cushioning than B, C or A flute."],
    ["Which flute is most common for shipping cartons?",
     "C flute is the classic general-purpose shipping carton board, with B flute widely used for smaller, die-cut or retail-ready cartons. Heavier or taller loads often move to double wall BC. The final choice depends on product weight, box size, stack height and transport mode."],
    ["What does BC or EB double wall mean?",
     "Double wall board sandwiches two flute layers between three liners, and the code names the two profiles. BC combines a thick C flute with a thinner B flute for strength and a flatter surface. EB (or BE) is a thinner double wall that keeps good print quality while adding stacking strength."],
    ["Does the flute change the box's dimensions?",
     "Yes. A thicker flute makes the board thicker, which affects outside dimensions and pallet or container fit. Boxes are normally specified by inside dimensions, so the board thickness is absorbed internally. Confirm both inside and outside dimensions with your supplier when the flute changes."],
    ["How do I choose the right flute for my product?",
     "Start with what the box must do: protect against drops, survive stacking, carry weight or present a printed surface. Match thicker flutes to cushioning and stacking, finer flutes to print. Then confirm board grade, ECT or BCT targets and approve a physical sample under your real transport conditions."],
]

# name, caliper (mm), flutes/m (approx.), characteristics, typical use
FLUTES = [
    ["A flute", "4.5–5.0", "105–125",
     "Tallest and coarsest common flute. Excellent cushioning and vertical compression, but a visibly textured surface that prints poorly if used as the outer liner.",
     "Fragile goods, cushioning pads and inner packing; heavy-duty double wall constructions."],
    ["B flute", "2.5–3.0", "150–185",
     "Shorter, denser flute with good puncture and crush resistance. Relatively smooth surface and clean die-cutting; a practical strength-to-print balance.",
     "Die-cut cartons, food and beverage boxes, mailers, inner containers and retail-ready packs."],
    ["C flute", "3.5–4.0", "120–145",
     "The general-purpose shipping flute. Balanced cushioning, stacking strength and cost, with a moderately smooth surface that is often paired with white-top liner for print.",
     "Regular slotted cartons (RSC) and the majority of standard shipping boxes."],
    ["E flute", "1.1–1.6", "275–310",
     "A fine 'micro flute' with a smooth, printable surface and sharp folding. Thin and space-efficient, but with noticeably less cushioning than B or C.",
     "Mailer boxes, retail packaging, pizza and food boxes, printed displays."],
    ["F flute", "0.6–0.9", "380–420",
     "The thinnest widely used flute. Very smooth, almost card-like surface and minimal board thickness; the least cushioning of the common profiles.",
     "Premium retail boxes, small packaged goods and litho-laminated displays."],
]

COMBOS = [
    ["BC", "6.0–7.0", "Thick C flute plus denser B flute. Strong stacking and cushioning with a flatter surface than pure C.",
     "The most common double wall board for export and heavy shipping cartons."],
    ["EB / BE", "3.6–4.6", "A thin double wall that adds strength while keeping a smooth, printable face.",
     "Printed retail packaging and mailers that need extra rigidity."],
    ["AB", "7.0–8.0", "Two tall flute layers for maximum thickness, cushioning and stacking strength.",
     "Very heavy, bulky or high-stack industrial cartons."],
]


def build_body(prefix, esc):
    e = esc

    lead = (
        "<p class=\"lead\">Corrugated board gets its strength from a wavy paper core sandwiched "
        "between flat liner sheets. That wavy layer, called the flute, comes in several profiles, "
        "and the profile you choose changes the board's thickness, cushioning, compression strength "
        "and printing surface. This guide explains the five common flute types, how they compare, "
        "and how to choose one for a shipping carton, mailer or retail box.</p>"
    )

    answer = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p><strong>A, C and B flute</strong> are the thicker profiles used for shipping and stacking:
  <strong>A</strong> gives the most cushioning, <strong>C</strong> is the general-purpose export
  standard, and <strong>B</strong> balances strength with a smoother print surface.
  <strong>E and F flute</strong> are thin "micro flutes" for printed retail boxes and mailers.
  Double wall board stacks two profiles such as <strong>BC</strong> or <strong>EB</strong> for heavy
  or tall loads. Flute is only one input to strength: liner grade, board test values (ECT and BCT)
  and box design matter just as much.</p>
</div>"""

    what = """
<h2 id="what-is-flute">What is a flute in corrugated board?</h2>
<p>A flute is the wave-shaped layer of corrugating medium glued between one or two flat liner
sheets. Think of each wave as a tiny vertical column: when the board is compressed from the edge,
those columns resist the load, which is why a flat sheet folded into waves is far stronger than the
same paper laid flat. The height and spacing of the waves define the flute profile, and that profile
sets how thick, springy and smooth the finished board feels.</p>
<p>Two numbers describe a flute: its <strong>caliper</strong> (board thickness in millimetres) and
its <strong>flute count</strong> (how many waves fit in one metre). A tall, widely spaced flute such
as A yields thick, cushioned board; a short, tightly packed flute such as F yields thin, smooth
board. Single wall board has one flute layer, double wall has two and triple wall has three.</p>
<figure style="margin:18px 0">
  <img src="@@PREFIX@@assets/img/board-flutes.webp" alt="Cross-section of corrugated board showing single wall, double wall and triple wall flute structures between kraft liner sheets" loading="lazy" style="width:100%;border-radius:8px">
  <figcaption style="font-size:12px;color:var(--muted);margin-top:7px">Cross-sections of corrugated board: single wall, double wall and triple wall constructions.</figcaption>
</figure>
<div class="note">The caliper and flute counts on this page are published industry reference ranges,
not fixed values. They vary by mill, paper grade and production process. Always confirm the actual
figures and their tolerance in writing for your order.</div>"""

    # Comparison table
    rows = "".join(
        '<tr><td><a href="#%s">%s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % (name.split()[0].lower(), e(name), e(cal), e(count), e(chars), e(use))
        for name, cal, count, chars, use in FLUTES
    )
    table = """
<h2 id="comparison">Flute types at a glance</h2>
<p>The table compares the five common single wall profiles. Thickness runs from A (thickest) to F
(thinnest); as the flute gets finer the surface gets smoother for printing, but cushioning falls.</p>
<div class="table-scroll"><table>
<thead><tr><th>Flute</th><th>Typical caliper (mm)</th><th>Flutes per metre (approx.)</th><th>Characteristics</th><th>Typical use</th></tr></thead>
<tbody>%s</tbody></table></div>
<p>Values are typical ranges compiled from published industry references. Flute count is sometimes
quoted per foot instead of per metre; divide or multiply accordingly when comparing suppliers.</p>
""" % rows

    # Individual profiles
    detail_titles = {
        "A flute": "The tall, soft flute",
        "B flute": "The dense, practical flute",
        "C flute": "The shipping standard",
        "E flute": "The fine print flute",
        "F flute": "The micro flute",
    }
    detail_parts = ['<h2 id="profiles">The five common flute types explained</h2>']
    for name, cal, count, chars, use in FLUTES:
        slug = name.split()[0].lower()
        detail_parts.append(
            '<section id="%s"><h3>%s &mdash; %s</h3>'
            '<p>With a typical caliper of <strong>%s mm</strong> and about '
            '<strong>%s flutes per metre</strong>, %s. In practice it is chosen '
            'for <strong>%s</strong>.</p></section>'
            % (slug, e(name), e(detail_titles[name]), e(cal), e(count),
               chars[0].lower() + chars[1:], use)
        )
    details = "".join(detail_parts)

    # Double wall
    combo_rows = "".join(
        '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % (e(code), e(cal), e(chars), e(use))
        for code, cal, chars, use in COMBOS
    )
    combos = """
<h2 id="double-wall">Double wall flute combinations</h2>
<p>When a single wall board is not strong enough, two flute layers are bonded between three liners
to make double wall board. The code names the two profiles used. Combining a tall flute with a fine
one is a common way to gain stacking strength without losing too much print quality.</p>
<div class="table-scroll"><table>
<thead><tr><th>Combination</th><th>Typical caliper (mm)</th><th>Characteristics</th><th>Typical use</th></tr></thead>
<tbody>%s</tbody></table></div>
<p>Triple wall board adds a third flute layer (for example AAA) and is reserved for very heavy or
large industrial loads. More layers mean more strength, but also more thickness, weight and cost, so
start from the load and work up.</p>
""" % combo_rows

    choose = """
<h2 id="choose">How to choose the right flute</h2>
<ol>
  <li><strong>Define the job.</strong> Decide whether the box mainly needs cushioning against drops,
  stacking strength in a warehouse, puncture resistance in transit, or a clean surface for print.</li>
  <li><strong>Match flute to thickness and protection.</strong> For fragile or heavy goods and high
  stacks, start with C or A, or move to double wall BC. For smaller, printed cartons, start with B or E.</li>
  <li><strong>Consider the print surface.</strong> If brand graphics matter, a fine flute (E or F), a
  white-top liner or litho-lamination will give a smoother result than printing directly on a coarse flute.</li>
  <li><strong>Specify strength by test, not by letter.</strong> State the target ECT (board edge
  crush) or BCT (finished box compression) value and the test method. A flute name alone does not
  define performance.</li>
  <li><strong>Check size and logistics.</strong> A thicker flute changes board caliper and therefore
  pallet and container fit. Confirm inside and outside dimensions together.</li>
  <li><strong>Approve a sample.</strong> Test a physical box under your real weight, stack height and
  humidity before placing a bulk order.</li>
</ol>
<h2 id="mistakes">Common mistakes to avoid</h2>
<ul>
  <li><strong>Reading the letters as a ranking.</strong> A, B, C, E and F are profile names, not a
  strength order; the thickness order is A &gt; C &gt; B &gt; E &gt; F.</li>
  <li><strong>Confusing flute height with board caliper.</strong> Ask a supplier whether a quoted
  number is the flute height alone or the total board thickness, and state which one you need.</li>
  <li><strong>Comparing flute counts quoted in different units.</strong> Per foot and per metre
  numbers look very different for the same board.</li>
  <li><strong>Ignoring humidity.</strong> High humidity reduces corrugated strength, so build in a
  safety margin for stored or sea-freighted boxes.</li>
  <li><strong>Choosing on flute alone.</strong> Liner grade and basis weight can change strength
  more than a one-step change in flute.</li>
</ul>"""

    faq_html = '<h2 id="faq">Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2 id="references">References and further reading</h2>
<p>Flute classification and test methods referenced here come from long-standing industry bodies
and general references. Figures are typical ranges for buyer guidance; specifications, test values
and compliance requirements are confirmed in writing per order.</p>
<ul>
  <li><a href="https://www.fefco.org/" target="_blank" rel="noopener">FEFCO</a> &mdash; European
  Federation of Corrugated Board Manufacturers; flute and box code classifications.</li>
  <li><a href="https://www.tappi.org/" target="_blank" rel="noopener">TAPPI</a> &mdash; test methods
  including edge crush and burst strength for corrugated board.</li>
  <li><a href="https://www.fibrebox.org/" target="_blank" rel="noopener">Fibre Box Association</a>
  &mdash; corrugated board construction and industry terminology.</li>
  <li><a href="https://en.wikipedia.org/wiki/Corrugated_fiberboard" target="_blank" rel="noopener">Corrugated
  fiberboard reference</a> &mdash; general overview of flute profiles.</li>
</ul>
<p class="disclaimer">Related reading:
<a href="@@PREFIX@@resources/flute-guide.html">E flute vs B flute vs C flute</a>,
<a href="@@PREFIX@@resources/rsc-box-guide.html">RSC box basics</a> and
<a href="@@PREFIX@@resources/source-from-china.html">sourcing corrugated boxes from China</a>.</p>
<p class="disclaimer">Corruline is a corrugated packaging manufacturer based in Shenzhen, China.
This guide is general B2B information, not a specification or a test report.</p>"""

    return (lead + answer + what + table + details + combos + choose + faq_html + sources).replace(
        "@@PREFIX@@", prefix)
