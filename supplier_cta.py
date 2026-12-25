# -*- coding: utf-8 -*-
"""Shared inquiry CTA shown under each supplier profile in the Top 10 guides.

Each supplier gets a short, individual marketing line keyed to what that
supplier is best at, so the CTAs do not read like the same boilerplate repeated
ten times. The button links to the quote form and passes the supplier name as a
URL parameter so the form can prefill the context line.
"""
from urllib.parse import quote as _urlquote


# Short, supplier-specific one-liners. Key = supplier "short" name.
# Each line nods to that supplier's real strength and invites an inquiry.
PITCHES = {
    # --- Top 10 carton box manufacturers in China ---
    "Hexing Packaging": "Planning a large carton program? Send Corruline your volumes and specs for a competitive quote.",
    "Shiteng Packaging": "Need heavy-duty, ESD or waxed cartons? Corruline quotes specialty board to your test requirements.",
    "DE Printed Box": "Want print-heavy mailers or retail-ready boxes? Corruline matches your artwork and board grade.",
    "PackCCP": "Running high-volume repeat orders? Corruline prices e-commerce mailers to your exact size and print.",
    "Suneco Box": "Need produce cartons or export shippers? Corruline builds to your dimensions — send a spec for a quote.",
    "Yison Printing": "Want strong graphics on retail and shipping boxes? Corruline can price the full set to your artwork.",
    "Max Bright Packaging": "Mixing rigid and corrugated packaging? Corruline quotes the corrugated side to match your program.",
    "ForestPackage": "After online-configured boxes with design support? Send Corruline your structure brief for a fast quote.",
    "ZTP Packaging": "Need low-volume custom mailers or mixed sets? Corruline starts at 5,000 per design — send your spec.",
    "BonitoPack": "Launching an e-commerce mailer program? Corruline offers design support and quotes to your exact size.",

    # --- Singapore ---
    "Pakoro": "Want flexible MOQ for a trial run? Corruline starts at 5,000 per design — send your size and artwork.",
    "VantaPack": "Need audited export cartons with published ECT? Corruline provides board specs and quotes to your brief.",
    "Corruline": "Have a written spec ready? Send Corruline your sizes, board and print for a direct factory quote.",
    "Corruva": "Need bulk RSC, mailers or food cartons? Corruline quotes to your spec with in-house corrugation.",
    "Tat Seng Packaging": "Placing a large regional corrugated order? Corruline quotes export-grade cartons to your spec.",
    "AMB Packaging": "Need print-rich or retail-ready cartons? Corruline matches your artwork and finish — send the brief.",
    "Federal Packaging Industries": "Shipping heavy or bulky goods? Corruline builds heavy-duty cartons to your load and size.",
    "Singapore Cartons": "Need moving, document or storage cartons? Corruline makes them to size — send dimensions for a quote.",
    "Trio Packaging": "Looking for high-capacity cartons or die-cut boxes? Corruline quotes to your layout and volume.",
    "Union Containers": "Need sheets, die-cut cartons or board testing? Corruline quotes to your ECT and tolerance needs.",

    # --- Dubai carton ---
    "Arabian Packaging": "Running a high-volume corrugated program? Corruline quotes comparable specs — send yours.",
    "Jebel Pack": "Need printed cartons in 2, 3 or 5 ply? Corruline builds to your ply, size and print.",
    "Jebel Ali Carton Factory": "Want made-to-order printed cartons? Corruline quotes from your box design — send a drawing.",
    "Modern Carto": "Need small runs or print-heavy retail cartons? Corruline approves a sample before production.",
    "Pinnacle Packaging": "Sourcing cartons and protective packing together? Corruline can quote the corrugated part.",
    "Al Wafaa": "Need standard RSC, partitions or 2-ply rolls? Corruline quotes bulk cartons to your size.",

    # --- Heavy duty ---
    "Ox Box": "Moving heavy loads or need bulk bins? Corruline engineers cartons to your load and transit needs.",
    "Tri-Wall": "Shipping high-value or dangerous goods? Corruline can quote cartons to your transit test protocol.",
    "Smurfit Westrock": "Want a documented strength calculation? Corruline provides board specs and quotes to your brief.",
    "Georgia-Pacific": "Need food-certified bulk bins? Corruline quotes food-contact cartons to your specification.",
    "Rox Packaging": "Want locally made cartons with ISTA testing? Corruline quotes export-grade cartons to your test needs.",
    "Boxes and Packaging": "Need multi-site capacity and export design support? Corruline quotes to your design and volume.",

    # --- Best box companies ---
    "International Paper": "Want a broad box range? Corruline quotes custom cartons to your own size and print.",
    "Packaging Corporation of America": "Running large-volume programs? Corruline can quote comparable volumes — send your spec.",
    "Pratt Industries": "Need 100% recycled fibre? Corruline can discuss recycled board options for your cartons.",
    "DS Smith": "Want circular, recyclable design? Corruline quotes recyclable cartons built to your spec.",
    "Mondi": "Need heavy-duty or hazard packaging? Corruline can quote to your test and board requirements.",
    "Klabin": "Importing fibre-based packaging at scale? Corruline ships export cartons to your specification.",

    # --- Food packaging Dubai ---
    "Hotpack": "Need a wide foodservice range? Corruline quotes corrugated food cartons to your own spec.",
    "ENPI Group": "Sourcing multi-material food packaging? Corruline can quote the paper and corrugated part.",
    "Integrated Plastics": "Need custom printed food packaging? Corruline can quote matching cartons and outers.",
    "Arabian Flexible": "After printed wrappers or laminates? Corruline quotes the shipping cartons that go with them.",
    "Gulf East": "Need disposable food containers? Corruline quotes corrugated outers made to your size.",
    "Foremost Plastic": "Sourcing rigid food containers? Corruline can quote the cartons to ship and display them.",

    # --- Cardboard box manufacturers China ---
    "Yongtai Packaging": "Need insulated or cold-chain cartons? Corruline builds laminated insulated board to your spec.",
    "Forest Packing": "Running large-volume board and carton orders? Corruline quotes paper-to-box to your grade and size.",
    "Fushan Paper": "Need heavy-duty triple-wall or wood-replacement packing? Corruline builds board to your load spec.",
    "HuaJie Packaging": "Want structure-designed boxes or retail displays? Corruline quotes from your design brief.",
    "Jiashun Packaging": "Need shipping cartons for e-commerce or produce? Corruline builds to your size and board.",
    "Hengyu Packaging": "Need waterproof cartons or paper pallets? Corruline quotes industrial cartons to your spec.",

    # --- Cosmetic gift box manufacturers ---
    "Pozzoli": "Want a prestige beauty box with a signature opening? Corruline quotes the corrugated outer to your spec.",
    "Teal Packaging": "Testing a beauty box in small quantities? Corruline quotes shipping cartons to your own board and print.",
    "Fullbright": "Need a second origin for your beauty packaging? Corruline quotes corrugated shippers to your spec.",
    "Yongjian": "Shipping glass jars or droppers in a gift set? Corruline builds protective cartons to your load and size.",
    "Topvisio": "Packing beauty gift sets for EU retail? Corruline quotes compliant corrugated outers to your spec.",
    "Caiye Packaging": "Running a magnetic gift set program? Corruline can quote the outer cartons that ship and protect it.",

    # --- Toy car packaging manufacturers ---
    "PM Packaging": "Building a diecast series with trays and dividers? Corruline quotes the corrugated shipper to your spec.",
    "Duke Packaging": "Testing a toy car carton in small runs? Corruline quotes the export shipper to your board and print.",
    "BoxesGen": "Selling toy cars in the UK? Corruline quotes export cartons made to your size and print.",
    "Custom Boxes Lab": "Running a hot-wheel style program? Corruline can quote the outer cartons that protect each retail box.",
    "Packaging Hype": "Packing multi-car sets or collector editions? Corruline builds protective outer cartons to your brief.",
    "Qingdao Vista": "Sourcing a clear-window toy car carton? Corruline quotes comparable boxes to your size and flute.",

    # --- Blind box packaging manufacturers ---
    "The Box Zilla": "Launching a sealed blind series? Corruline quotes the outer shipper and display cartons to your spec.",
    "Oakstone Packaging": "Packing blind boxes in 12 or 24 box trays? Corruline builds the display carton to your set size.",
    "Ecofold Packaging": "Trialling a low-minimum blind box series? Corruline quotes the export shipper to your board and print.",
    "Silver Edge Packaging": "Running a collectible or Japanese-style series? Corruline quotes the cartons that carry each display box.",
    "Vital Custom Boxes": "Packing premium blind gift boxes? Corruline can quote the outer cartons that protect each one.",
    "Hanyang Toy": "Planning a multi-design blind series with chase variants? Corruline quotes the master carton to your pack-out.",
    "AK Packaging": "Sourcing floor or counter POP displays? Corruline quotes the cartons that ship and protect them.",
    "PM Packaging": "Running a retail-ready display programme? Corruline can quote the master cartons and trays.",
    "Creative Displays Now": "Planning an in-store display launch? Corruline quotes the corrugated shipper to your format.",
    "WOW Display": "Need FSDUs, PDQs or pallet displays made? Corruline quotes the outer cartons for your rollout.",
    "Kunshan Deco POP Display": "Developing a load-tested retail display? Corruline can quote the protective shipping cartons.",
    "PopDisplay.me": "Specifying eco display stands by shelf load? Corruline quotes the matching export cartons.",

    # --- Tea set packaging manufacturers (China) ---
    "Tianhui Packaging": "Building a full tea programme? Corruline quotes the cartons and mailers that ship your caddies.",
    "Beilin Packaging": "Launching a premium tea gift box? Corruline quotes the outer cartons and protective inserts.",
    "Bestys Packaging": "Running a high-volume tea box program? Corruline prices export cartons to your size and print.",
    "Meijian Tin Box": "Filling a custom tea caddy order? Corruline quotes the shipper cartons that protect each tin.",
    "GHL Can": "Packing tea tins by the million? Corruline quotes bulk cartons and dividers to your pack-out.",
    "Yongshengtong": "Sending tea ware in a rigid gift set? Corruline builds the export carton and inserts to your spec.",

    # --- Ceramic packaging manufacturers ---
    "Pelican Packaging": "Presenting fine ceramics or glassware? Corruline quotes the corrugated shipper that protects each box.",
    "Cartonajes Europa": "Shipping tile or sanitary ware by the pallet? Corruline builds high-compression cartons to your pack.",
    "Qingdao Vista": "Printing a box for a ceramic range? Corruline quotes the export shipper to your size and flute.",
    "Liling Huacai": "Launching a daily-use ceramic gift box? Corruline quotes the outer cartons and inserts to your spec.",
    "Foshan Dongda": "Packing heavy ceramic or tile orders? Corruline builds corrugated shippers to your load and stack height.",
    "Guangdong Xinhong": "Running a large ceramic carton program? Corruline prices export cartons to your board and volume.",

    # --- Moving box companies ---
    "U-Haul": "Packing up a move? Corruline quotes corrugated moving cartons and kits to your sizes and volume.",
    "Uline": "Buying moving boxes by the bundle? Corruline prices stock and custom cartons to your size and grade.",
    "The Boxery": "Stocking a moving-supply range? Corruline quotes cartons and mailers to your size mix.",
    "UsedCardboardBoxes": "Running a reuse or refill program? Corruline quotes new cartons to match your recovered sizes.",
    "New Haven": "Sourcing moving cartons and specialty boxes? Corruline builds to your dimensions and load.",
    "Half Price Boxes": "Need moving kits or TV and wardrobe cartons? Corruline quotes the set to your pack list.",

    # --- Corrugated file box manufacturers ---
    "Fellowes": "Need archive cartons with a published stacking grade? Corruline builds file boxes to your size and board.",
    "Smead": "Storing active files in volume? Corruline quotes corrugated file boxes and dividers to your pack-out.",
    "Staples": "Buying file boxes by the case? Corruline prices archive cartons to your grade, size and print.",
    "Office Depot": "Need lift-lid storage boxes in bulk? Corruline quotes file cartons to your dimensions and volume.",
    "Grainger": "Standardising a file box across sites? Corruline builds to your spec with a grade named in writing.",
    "Menasha": "Running a custom file-box program? Corruline quotes corrugated cartons and displays to your brief.",

    # --- Surprise box manufacturers ---
    "Huaisheng Packaging": "Need advent or blind boxes at 500 pcs? Corruline quotes surprise cartons to your size and print.",
    "Hannpack": "Testing a mystery box from 100 pcs? Corruline builds reveal boxes and mailers to your brief.",
    "ARK Packaging": "Planning a 25-door countdown box? Corruline quotes corrugated surprise boxes to your spec.",
    "Pomall Packaging": "Need magnetic or drawer surprise boxes? Corruline builds rigid-style cartons to your structure.",
    "Yansheng Printing": "Designing a reveal unboxing moment? Corruline quotes corrugated structures with fitted inserts.",
    "Belpac": "Need recyclable trays for your surprise box? Corruline sources fitted paperboard inserts to your pack-out.",

    # --- Fruit packaging companies ---
    "Smurfit Westrock": "Need vented fruit cartons or fibre punnets? Corruline quotes produce boxes to your size and board.",
    "Sonoco": "Packing berries by the pallet? Corruline builds vented fruit cartons to your footprint and load.",
    "Huhtamaki": "Need moulded-fibre fruit trays? Corruline quotes vented produce cartons to your calibre and pack.",
    "TekniPlex": "Shipping apples or pears in volume? Corruline builds corrugated fruit shippers to your spec.",
    "Waddington Europe": "Want recyclable produce packs? Corruline quotes fibre-based fruit cartons and fitted inserts.",
    "Maxco Supply": "Packing grapes or citrus for export? Corruline builds vented fruit boxes to your pack-out line.",
    "Packhelp": "Need a full footwear size run? Corruline quotes corrugated shoe boxes to your dimension list.",
    "Fantastapack": "Testing a sneaker launch? Corruline quotes printed shoe mailers at your real volume.",
    "Accurate Box Company": "Want high-graphic shoe cartons? Corruline builds corrugated boxes to your print brief.",
    "Arka": "Shipping sneakers DTC? Corruline makes one-piece shoe mailers built for parcel routes.",
    "NEWSTEP": "Sourcing rigid and corrugated shoe boxes? Corruline quotes both from one written spec.",
    "Alya Packaging": "Need export shoe boxes with matching master cartons? Corruline quotes the full set.",

    # --- Top 10 mailer box manufacturers ---
    "Packlane": "Testing a custom mailer before scaling? Corruline quotes production runs from 5,000 per design.",
    "Packola": "Need two-sided digital print on mailers? Corruline matches your artwork and board grade.",
    "noissue": "Want sustainable mailers with documented specs? Corruline quotes ECT, flute and inserts to your brief.",
    "PackMojo": "Scaling from a small mailer trial? Corruline prices bulk die-cut mailers to your exact size.",
    "Refine Packaging": "Need structural input on a subscription mailer? Corruline builds to your written spec.",
    "The BoxMaker": "Running graphic-heavy REFT mailers? Corruline quotes board, print and inserts to your volume.",
}

_FALLBACK = "Need a comparable box? Send Corruline your size, board and print for a fast quote."


def build_supplier_cta(name, prefix, esc, pitches=None):
    """Return HTML for a short, personalized marketing line + inquiry button.

    name    - supplier short name
    prefix  - '' for root pages, '../' for resources/ pages
    esc     - html escape function
    pitches - optional article-specific pitch mapping; defaults to PITCHES
    """
    href = "%squote.html?source=%s" % (prefix, _urlquote(name))
    table = PITCHES if pitches is None else pitches
    pitch = esc(table.get(name, _FALLBACK))
    return (
        '<div class="supplier-cta">'
        '<p>%s</p>'
        '<a class="btn btn-primary btn-sm" href="%s">Request a Quote &rarr;</a>'
        '</div>'
    ) % (pitch, esc(href))
