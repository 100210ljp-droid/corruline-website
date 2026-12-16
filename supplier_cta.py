# -*- coding: utf-8 -*-
"""Shared inquiry CTA shown under each supplier profile in the Top 10 guides.

The message encourages the reader to send their own specification to Corruline
for a competitive quote. The button links to the quote form and passes the
supplier name as a URL parameter so the form can prefill the context line.
"""
from urllib.parse import quote as _urlquote


def build_supplier_cta(name, prefix, esc):
    """Return HTML for a short marketing line + inquiry button.

    name   - supplier short name
    prefix - '' for root pages, '../' for resources/ pages
    esc    - html escape function
    """
    who = esc(name)
    href = "%squote.html?source=%s" % (prefix, _urlquote(name))
    return (
        '<div class="supplier-cta">'
        '<p>Interested in a box like the <strong>%s</strong> above? '
        'Corruline builds corrugated packaging to your own size, board and print '
        'specification with a 5,000-unit MOQ and a sample approved before production. '
        'Send us your specification for a competitive, no-obligation quote.</p>'
        '<a class="btn btn-primary btn-sm" href="%s">Request a Quote &rarr;</a>'
        '</div>'
    ) % (who, esc(href))
