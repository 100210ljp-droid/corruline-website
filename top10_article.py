# -*- coding: utf-8 -*-
"""Data and HTML builder for the 'Top 10 carton box manufacturers in China' guide.

All company claims below were checked against the supplier's own website on
2026-12-15. Self-reported figures are labelled as such. No competitor copy is
reproduced; supplier images are credited and linked to their source pages.
"""

from supplier_cta import build_supplier_cta

SUPPLIERS = [
    {
        "name": "Xiamen Hexing Packaging Printing Co., Ltd. (Hexing Packaging)",
        "short": "Hexing Packaging",
        "location": "Xiamen, Fujian",
        "founded": "1993 (business registry); public filing confirms 2024 operations",
        "best_for": "Large domestic programs and group-level corrugated supply",
        "image": None,
        "image_alt": "",
        "image_source": "",
        "facts": [
            "Listed on the Shenzhen Stock Exchange under ticker 002228; the company's 2024 annual report was published on its official site on 25 April 2025.",
            "The annual report identifies the company as Xiamen Hexing Packaging Printing Co., Ltd. and lists medium-to-high-grade corrugated cartons, colour boxes and cushioning materials among its core products.",
            "A third-party business registry records establishment in 1993 and a Xiamen registered address; treat registry data as secondary to the company filing."
        ],
        "standout": "Scale and public-disclosure discipline. A listed company files audited accounts and risk disclosures, which gives buyers a level of financial transparency that private factories rarely offer.",
        "check": "Ask the export sales team directly about overseas MOQ, current group capacity and which certificate numbers apply to the specific plant that will make your cartons. Do not assume every group factory holds the same approvals.",
        "source": "http://www.hxpp.com.cn/",
        "source_label": "Official site and 2024 annual report",
        "note": "Image unavailable: the company site blocked direct image downloads at the time of research. The official link is provided instead."
    },
    {
        "name": "Guangdong Shiteng Wisdom Technology Co., Ltd.",
        "short": "Shiteng Packaging",
        "location": "Qingyuan and Huadu (Guangzhou), Guangdong",
        "founded": "1996 stated in company profile; a profile table on the same page says 2011",
        "best_for": "Heavy-duty, ESD, waxed and specialty corrugated cartons",
        "image": "shiteng-facility.webp",
        "image_alt": "Exterior of the Guangdong Shiteng Wisdom Technology packaging facility",
        "image_source": "http://www.shitengzx.com/",
        "facts": [
            "Its About Us page states two production bases, in Qingyuan and Huadu, about 600 employees, and ISO 9001, ISO 14001 and ISO 45001 certification.",
            "The same page lists eight production lines, 31-40 QC staff, and a factory area of 50,000-100,000 square metres.",
            "Product categories include heavy-duty cartons, Gaylord boxes, ESD cartons, waxed waterproof boxes, honeycomb cartons, dividers and fanfold corrugated board.",
            "The company states peak and off-season lead times within 15 working days."
        ],
        "standout": "Unusually broad functional range. Buyers needing waterproof, antistatic or heavy-duty board can discuss several special constructions with one supplier rather than coordinating multiple vendors.",
        "check": "The founding-year discrepancy (1996 versus 2011 on the same page) should be resolved in writing. Request current certificate copies and confirm which base will manufacture your order.",
        "source": "http://www.shitengzx.com/guangdong-shiteng-wisdom-technology-co-ltd.html",
        "source_label": "Official company profile"
    },
    {
        "name": "Shanghai DE Printed Box",
        "short": "DE Printed Box",
        "location": "Jiading District, Shanghai",
        "founded": "Not stated; the site describes more than a decade of experience",
        "best_for": "Print-heavy corrugated mailers and retail-ready cartons",
        "image": "de-printed-shipping-carton.webp",
        "image_alt": "Printed double-wall corrugated shipping carton produced by Shanghai DE Printed Box",
        "image_source": "https://www.deprintedbox.com/",
        "facts": [
            "The company states a packaging and printing facility of about 100,000 square metres and ISO 9001 / ISO 14001 certification.",
            "Its corrugated range covers E, F, EE and microflute board, mailers, display boxes, trays, die-cut boxes and double-wall shipping cartons.",
            "Printing processes listed include litho offset, flexo and silk screen, with finishing such as lamination, spot UV, embossing and hot foil.",
            "Its FAQ states a 3,000-piece corrugated MOQ, roughly 7 working days for samples and 14 working days for mass production (21 where extensive handwork is involved).",
            "The contact page gives a Jiading District facility and names Shanghai and Ningbo as the nearest ports."
        ],
        "standout": "Clear, published order parameters. Few suppliers state corrugated MOQ, sample time and production time openly, which makes early shortlisting easier.",
        "check": "Confirm whether the quoted price uses litho-laminated or direct flexo print, and ask for the dieline and colour-proof sequence before approving artwork. Sample fees of USD 100-350 are credited only on qualifying higher volumes according to the FAQ.",
        "source": "https://www.deprintedbox.com/",
        "source_label": "Official site and FAQ"
    },
    {
        "name": "PackCCP (Dongguan Caicheng Printing Factory)",
        "short": "PackCCP",
        "location": "Dongguan, Guangdong",
        "founded": "1996",
        "best_for": "High-volume repeat programs and e-commerce mailers",
        "image": "packccp-mailer-boxes.webp",
        "image_alt": "Corrugated mailer boxes displayed on the PackCCP website",
        "image_source": "https://packccp.com/production-capacity/",
        "facts": [
            "Its company profile identifies the legal entity as Dongguan Caicheng Printing Factory, established in 1996, with a 10,000+ square metre factory and 200+ production specialists.",
            "The production-capacity page states 1,000,000+ boxes per month, 50,000+ rigid boxes per day and exports to 50+ countries.",
            "Certifications displayed include ISO 9001, ISO 14001, FSC, BSCI and Sedex; the site also lists compression, bursting and humidity tests.",
            "Equipment named on the site includes Heidelberg offset presses, CTP, automatic die-cutting and lamination lines."
        ],
        "standout": "Documented process control. Publishing test equipment and named certifications helps a buyer ask precise questions about board strength rather than relying on generic claims.",
        "check": "The headline monthly capacity covers the factory's total paper-packaging output, not corrugated cartons alone. Ask for corrugated-specific line capacity and ECT / BCT reports for your board grade.",
        "source": "https://packccp.com/company-profile/",
        "source_label": "Official company profile and capacity page"
    },
    {
        "name": "Suneco Box (Qingdao)",
        "short": "Suneco Box",
        "location": "Huangdao District, Qingdao, Shandong",
        "founded": "Site claims 25 years of experience",
        "best_for": "Produce cartons, heavy-duty export shippers and display trays",
        "image": "suneco-production-line.webp",
        "image_alt": "Packaging production line inside the Suneco Box factory in Qingdao",
        "image_source": "https://www.sunecobox.com/about-us/",
        "facts": [
            "The About Us page states 25 years of experience, 26 designers and 86 national technology patents; these are self-reported figures.",
            "A published factory address is No. 8 Workshop, 1467 Dongyuan Road, Huangdao District, Qingdao.",
            "Equipment listed includes KBA 1056 6+2 with UV, KBA 105 5+1, Heidelberg five-colour offset presses and a ten-colour digital printing machine.",
            "The site states OEM samples for corrugated packaging in 5-7 days.",
            "Its product catalogue includes custom RSC cartons, heavy-duty boxes, fruit and vegetable cartons, stackable display trays and mailer shipping boxes."
        ],
        "standout": "Concrete produce and logistics carton range. Buyers shipping fruit, vegetables or chilled goods can ask for ventilation, stack strength and handle details on the same specification.",
        "check": "Patent and experience numbers are self-reported; request certificate copies. Produce cartons need confirmation of food-contact inks and moisture performance for the actual route.",
        "source": "https://www.sunecobox.com/about-us/",
        "source_label": "Official site and about page"
    },
    {
        "name": "Guangzhou Yison Printing Co., Ltd.",
        "short": "Yison Printing",
        "location": "Guangzhou, Guangdong",
        "founded": "Third-party marketplace profile says 2012; company site says more than 5 years",
        "best_for": "Coordinated retail and shipping packaging with strong graphics",
        "image": "yison-corrugated-mailer.webp",
        "image_alt": "Corrugated mailer box shown on the Guangzhou Yison Printing website",
        "image_source": "https://www.yisonprinting.com/",
        "facts": [
            "The official site lists colour corrugated boxes and cartons alongside paper bags, rigid boxes and printing products.",
            "Its process list covers printing, die-cutting, folding, handmaking, UV laminating, binding and QC.",
            "The About Us page describes ISO 9001:2008 quality control and AAA credit status, and gives a Huadu District factory address; another block on the same page refers to Baiyun District.",
            "A third-party Made-in-China profile states BSCI, FSC and ISO 9001 and cites SGS audit ID QIP-ASI2411775. This is marketplace information, not a first-party certificate."
        ],
        "standout": "One supplier for the retail box and the outer shipper. That can reduce colour and artwork drift across a product launch.",
        "check": "Resolve the Baiyun versus Huadu address and verify the SGS audit directly. Ask which printing process is quoted for corrugated board and whether ECT / BCT testing is available.",
        "source": "https://www.yisonprinting.com/About-Us.html",
        "source_label": "Official about page"
    },
    {
        "name": "Max Bright Packaging Ltd",
        "short": "Max Bright Packaging",
        "location": "Dongguan, Guangdong",
        "founded": "2004",
        "best_for": "Mixed rigid and corrugated programs",
        "image": "max-bright-production-floor.webp",
        "image_alt": "Production floor shown on the Max Bright Packaging website",
        "image_source": "https://www.maxbrightpackaging.com/about-us/",
        "facts": [
            "The About Us page states establishment in 2004 and a Dongguan location.",
            "Main products listed are rigid boxes, gift boxes, paper tube boxes, tin boxes, wooden boxes, folding cartons and corrugated paper boxes.",
            "The site displays ISO 9001 and ISO 14001 and states 48 client countries and 356 customers; these are self-reported figures.",
            "A contact address is given as 6E Meidong Dasha, Shatian Town, Dongguan."
        ],
        "standout": "Useful when a brand needs presentation packaging and transit cartons under one project manager, for example gift sets shipped in printed corrugated outers.",
        "check": "Corrugated is one product line among several. Confirm whether board is corrugated in-house or purchased, and request the current ISO certificate scope and corrugated test reports.",
        "source": "https://www.maxbrightpackaging.com/about-us/",
        "source_label": "Official about page"
    },
    {
        "name": "ForestPackage",
        "short": "ForestPackage",
        "location": "Not published on reviewed pages",
        "founded": "Not published",
        "best_for": "Online-configured packaging and structural design support",
        "image": "forestpackage-custom-boxes.webp",
        "image_alt": "Custom packaging range banner on the ForestPackage website",
        "image_source": "https://forestpackage.com/about-us/",
        "facts": [
            "The site describes an online customisation model with structural engineering, 3D models and prototypes, artwork design, printing and sampling services.",
            "Its product range includes corrugated boxes, display boxes, box inserts, folding cartons, rigid boxes and paper bags.",
            "Contact details published are support@forestpackage.com and +86 15151867137."
        ],
        "standout": "A design-first workflow. Buyers without an in-house structural engineer can get dielines and prototypes before committing to a production run.",
        "check": "The reviewed pages do not state a factory address, legal entity or production ownership. Treat this as a sourcing and service partner until a business licence and factory audit are provided.",
        "source": "https://forestpackage.com/about-us/",
        "source_label": "Official about page"
    },
    {
        "name": "ZTP Packaging (Ztboxes)",
        "short": "ZTP Packaging",
        "location": "Shenzhen, Guangdong",
        "founded": "Site states 20+ years of customisation experience",
        "best_for": "Lower-volume custom mailers and mixed rigid/corrugated sets",
        "image": "ztp-stacked-cartons.webp",
        "image_alt": "Stacked brown corrugated cartons on a pallet at ZTP Packaging",
        "image_source": "https://www.ztboxes.com/",
        "facts": [
            "The site states a Shenzhen factory of 3,600+ square metres, 50+ automatic production machines and 300,000 pieces daily capacity.",
            "Its FAQ states a 500-unit MOQ per size for folding cartons, rigid boxes and corrugated mailers; white samples in 1-3 working days, printed proofs in 3-7 days, and bulk production in 10-18 working days.",
            "Free CAD dielines and fitted EVA, paperboard or pulp inserts are offered.",
            "Certifications listed on the site include ISO 9001, ISO 14001, FSC, BSCI and Disney FAMA.",
            "Shipping terms mentioned include EXW and FOB."
        ],
        "standout": "Published low MOQ and fast sample windows make it a realistic option for test runs and seasonal SKUs.",
        "check": "Daily capacity appears to cover all paper products, not only corrugated. Compare unit price at your real volume: a 500-piece MOQ is useful for trials but may cost more per unit than a 5,000-piece program.",
        "source": "https://www.ztboxes.com/",
        "source_label": "Official site and FAQ"
    },
    {
        "name": "BonitoPack (Bonito Packaging)",
        "short": "BonitoPack",
        "location": "Not published on reviewed pages",
        "founded": "Not published; team page says the CTO joined in 2021",
        "best_for": "E-commerce mailer programs with design support",
        "image": "bonito-standard-mailer-boxes.webp",
        "image_alt": "Standard corrugated mailer boxes shown on the BonitoPack website",
        "image_source": "https://bonitopack.com/",
        "facts": [
            "The product range includes standard mailer boxes, mailers without flaps or dust flaps, adhesive mailers, rigid boxes and display boxes.",
            "Services listed include structural design, artwork and branding, samples and 3D prototypes, and OEM / ODM production.",
            "The site states 500+ customers, 500+ parts manufactured and shipments to 45+ countries; these are self-reported figures.",
            "Contact details are leo@bonitopak.com and +86 13412097680."
        ],
        "standout": "A focused mailer-box catalogue and explicit sample / prototype step, useful for e-commerce teams testing fit before a full run.",
        "check": "No factory address or certificate number was found on the reviewed pages. Request a factory audit, ISO / FSC evidence and ECT / BCT reports before placing a production order.",
        "source": "https://bonitopack.com/about/",
        "source_label": "Official about page"
    }
]

FAQ = [
    ["Who are the top carton box manufacturers in China?",
     "There is no single official ranking. This guide lists ten suppliers with a publicly accessible website, an explicit corrugated-carton product range and at least some checkable company or production information. The order is editorial and is not a revenue ranking."],
    ["Which Chinese supplier is best for heavy-duty export cartons?",
     "Start with suppliers that publish board and test capability. Shiteng lists heavy-duty, ESD and waxed cartons plus compression-related QC; Suneco has a Qingdao base and a heavy-duty / produce catalogue. Confirm ECT or BCT values for the exact board construction you intend to buy."],
    ["What MOQ should I expect from a carton box manufacturer in China?",
     "It varies widely. In this guide, ZTP publishes 500 units per size, DE Printed Box states 3,000 pieces for corrugated boxes, and Corruline's own MOQ is 5,000 units per design. Always compare unit price at the same volume, because a lower MOQ often means a higher unit cost."],
    ["How do I verify a Chinese carton factory is real?",
     "Check the legal entity name, factory address, business licence, certificate numbers and audit reports.Ask for a live video tour or a third-party inspection, and compare the factory address on the quotation with the address on the certificate."],
    ["Can I use these suppliers' images in my own catalogue?",
     "No. The images in this article are credited to their respective owners and are used here for supplier identification. Ask for written permission and obtain original files from the supplier before reusing an image commercially."]
]


def build_body(prefix, esc):
    """Return the article body as HTML. prefix is '../' for resource pages."""
    e = esc
    lead = (
        "<p class=\"lead\">China has thousands of corrugated carton factories, but only a subset "
        "publishes enough verifiable detail for an overseas buyer to shortlist them safely. "
        "This guide names ten of them, explains what each one publicly claims, and flags the "
        "questions you should ask before sending an RFQ. It is written for importers, packaging "
        "distributors and brand procurement teams, not for retail shoppers.</p>"
    )

    summary = """
<div class="answer-box">
  <h2>Short answer</h2>
  <p>For large, disclosure-backed programs, look at <strong>Hexing Packaging</strong> and
  <strong>PackCCP</strong>. For print-rich mailers, compare <strong>DE Printed Box</strong>,
  <strong>Yison Printing</strong> and <strong>BonitoPack</strong>. For heavy-duty or produce
  cartons, shortlist <strong>Shiteng</strong> and <strong>Suneco Box</strong>. For lower MOQs and
  fast samples, review <strong>ZTP Packaging</strong>. None of these names is a guaranteed fit
  until you have checked board grade, ECT / BCT, artwork, quantity and destination in writing.</p>
</div>"""

    method = """
<h2>How these ten suppliers were selected</h2>
<p>We used three filters: (1) a live official website in English or Chinese at the time of
research, (2) an explicit corrugated-box or carton product range, and (3) at least one
checkable detail such as a factory address, certificate, production figure or published MOQ.
Less than ten minutes of checking each site separated useful suppliers from generic
&quot;top ten&quot; lists that recycle the same names without evidence.</p>
<p>This is <strong>not a revenue ranking</strong> and not a paid placement. Figures described as
&quot;the site states&quot; are self-reported by the supplier. Figures from a marketplace profile
or business registry are labelled as third-party. Everything should be re-checked before you
commit an order. Research date: 15 December 2026.</p>
<p class="disclaimer">Related reading: <a href="@@PREFIX@@resources/source-from-china.html">how to source corrugated boxes from China</a>,
<a href="@@PREFIX@@resources/rsc-box-guide.html">RSC box basics</a> and
<a href="@@PREFIX@@resources/flute-guide.html">choosing E, B and C flute</a>.</p>
"""

    rows = []
    for i, s in enumerate(SUPPLIERS, 1):
        rows.append(
            "<tr><td>%d</td><td><a href=\"#s%d\">%s</a></td><td>%s</td><td>%s</td><td>%s</td></tr>"
            % (i, i, e(s["short"]), e(s["location"]), e(s["best_for"]), e(s["founded"]))
        )
    table = """
<h2>Quick comparison</h2>
<div class="table-scroll"><table>
<thead><tr><th>#</th><th>Supplier</th><th>Location</th><th>Best fit</th><th>Founding / experience detail</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(rows)

    profiles = ['<h2>Supplier profiles</h2>']
    for i, s in enumerate(SUPPLIERS, 1):
        parts = ['<section class="supplier" id="s%d">' % i]
        parts.append('<h3>%d. %s</h3>' % (i, e(s["short"])))
        parts.append(
            '<p class="supplier-meta"><strong>Location:</strong> %s &nbsp;|&nbsp; '
            '<strong>Best for:</strong> %s</p>' % (e(s["location"]), e(s["best_for"]))
        )
        if s["image"]:
            src = "%sassets/img/suppliers/%s" % (prefix, s["image"])
            parts.append(
                '<figure><img src="%s" alt="%s" loading="lazy">'
                '<figcaption>Image: <a href="%s" target="_blank" rel="noopener">%s</a> '
                '(supplier website, used for identification). %s</figcaption></figure>'
                % (src, e(s["image_alt"]), e(s["image_source"]), e(s["source_label"]),
                   e(""))
            )
        elif s.get("note"):
            parts.append('<p class="disclaimer">%s</p>' % e(s["note"]))
        parts.append('<h4>What the supplier publishes</h4><ul>')
        for f in s["facts"]:
            parts.append('<li>%s</li>' % e(f))
        parts.append('</ul>')
        parts.append('<h4>Why it stands out</h4><p>%s</p>' % e(s["standout"]))
        parts.append('<h4>What to verify before an RFQ</h4><p>%s</p>' % e(s["check"]))
        parts.append(
            '<p><a class="text-link" href="%s" target="_blank" rel="noopener">'
            'Visit the official site &rarr;</a> <span class="disclaimer">(%s)</span></p>'
            % (e(s["source"]), e(s["source_label"]))
        )
        parts.append(build_supplier_cta(s['short'], prefix, e))
        parts.append('</section>')
        profiles.append("".join(parts))

    checklist = """
<h2>How to compare quotations on the same basis</h2>
<p>A lower unit price is not automatically cheaper. Give every factory the same brief, then
compare landed cost and risk.</p>
<ol>
  <li><strong>Inside dimensions and box style.</strong> State length x width x height in
  millimetres, plus the style (RSC, mailer, die-cut) and whether boxes ship flat.</li>
  <li><strong>Board construction.</strong> Specify flute, wall count, liner grade and the
  target ECT or burst value. Ask for the test method and the lab that performed it.</li>
  <li><strong>Load and stack.</strong> Give product weight, stack height, storage humidity and
  mode of transport. A number without these conditions is not meaningful.</li>
  <li><strong>Print and finish.</strong> State print process, number of colours, coverage,
  Pantone references and whether the inside is printed. Lamination can affect recyclability.</li>
  <li><strong>Quantity and tooling.</strong> List quantities per SKU separately. Ask exactly
  which costs cover plates, dies, samples and freight.</li>
  <li><strong>Destination and terms.</strong> Confirm Incoterms, port of loading, documents and
  inspection rights before paying a deposit.</li>
</ol>
<p>For a deeper spec template, see our
<a href="@@PREFIX@@quote.html">quote request page</a>. Corruline's own minimum is 5,000 units per
design; other suppliers in this guide publish different minimums, so compare at your real
volume rather than at the minimum.</p>

<h2>Red flags during supplier verification</h2>
<ul>
  <li>The factory address on the quotation does not match the address on the certificate.</li>
  <li>Certificate numbers are given but no document can be produced, or the scope covers only
  trading rather than manufacturing.</li>
  <li>Strength claims are given as a single number with no board grade, test standard or
  stacking conditions.</li>
  <li>Product photos from unrelated companies are reused as the supplier's own work.</li>
  <li>A &quot;factory&quot; cannot provide a live video tour, inspection records or loading
  photos.</li>
</ul>
"""

    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ
    ) + '</div>'

    sources = """
<h2>Sources and image credits</h2>
<p>All company facts were read from the linked pages on 15 December 2026. Supplier images remain
the property of their respective owners and are shown here only to identify the companies
discussed. Request permission before reusing them.</p>
<ul>
%s
</ul>
<p>Corruline is a corrugated packaging manufacturer based in Shenzhen. This guide is general
B2B information; specifications, test values and compliance requirements are confirmed per
order.</p>
""" % "".join(
    '<li><a href="%s" target="_blank" rel="noopener">%s</a> - %s</li>'
    % (e(s["source"]), e(s["short"]), e(s["source_label"])) for s in SUPPLIERS
)

    return (lead + summary + method + table + "".join(profiles) + checklist + faq_html + sources).replace("@@PREFIX@@", prefix)


def itemlist_schema(site_url):
    return {
        "@type": "ItemList",
        "name": "Ten carton box manufacturers in China with verifiable public information",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(SUPPLIERS),
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i,
                "name": s["name"],
                "url": s["source"]
            }
            for i, s in enumerate(SUPPLIERS, 1)
        ]
    }
