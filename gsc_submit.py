# -*- coding: utf-8 -*-
"""Google Search Console submission helper for Corruline articles.

Standing rule: after every article is published, submit the new page URL to
Google Search Console and request indexing.

What this script does
---------------------
1. Always prints a ready-to-click URL Inspection deep link for the given URL.
   Open it while signed in to the Google account that owns the corruline.com
   Search Console property, then click "Test live URL" -> "Request indexing".
   This manual click is unavoidable: Google exposes NO API to request indexing
   for ordinary web pages (the Indexing API is only for JobPosting and
   BroadcastEvent pages).
2. If a GSC service account and network access to Google are available, it also
   submits/refreshes the sitemap via the Search Console API and reports the
   current index status of the URL (URL Inspection API). These are the only
   API-supported actions.

Usage
-----
    python gsc_submit.py https://corruline.com/resources/top-corrugated-file-box-manufacturers

Optional environment variables for the API parts:
    GSC_SA_JSON   path to a service-account JSON that has access to the
                  corruline.com Search Console property
"""
import os
import sys
from urllib.parse import quote

SITE_URL = "https://corruline.com"
# Domain property. If the property is URL-prefix instead, use:
# SITE_PROPERTY = "https://corruline.com/"
SITE_PROPERTY = "sc-domain:corruline.com"
SITEMAP_URL = SITE_URL + "/sitemap.xml"


def inspection_link(url):
    """Deep link that opens GSC URL Inspection with the URL pre-filled."""
    return (
        "https://search.google.com/search-console/inspect"
        "?resource_id=" + quote(SITE_PROPERTY, safe="") +
        "&url=" + quote(url, safe="")
    )


def property_link():
    return "https://search.google.com/search-console?resource_id=" + quote(SITE_PROPERTY, safe="")


def api_submit(url):
    """Submit sitemap and check index status. Returns None if not configured."""
    sa = os.environ.get("GSC_SA_JSON")
    if not sa or not os.path.exists(sa):
        return None
    try:
        from google.oauth2 import service_account
        from googleapiclient.discovery import build
    except ImportError:
        return "google-auth / google-api-python-client not installed"

    scopes = ["https://www.googleapis.com/auth/webmasters"]
    creds = service_account.Credentials.from_service_account_file(sa, scopes=scopes)
    svc = build("searchconsole", "v1", credentials=creds, cache_discovery=False)
    out = []
    try:
        svc.sitemaps().submit(siteUrl=SITE_PROPERTY, feedpath=SITEMAP_URL).execute()
        out.append("Sitemap submitted/refresh-requested: " + SITEMAP_URL)
    except Exception as e:
        out.append("Sitemap submit failed: %s" % e)
    try:
        r = svc.urlInspection().index().inspect(body={
            "inspectionUrl": url, "siteUrl": SITE_PROPERTY, "languageCode": "en-US"
        }).execute()
        res = r.get("inspectionResult", {}).get("indexStatusResult", {})
        out.append("Index verdict: %s | coverage: %s | last crawl: %s" % (
            res.get("verdict"), res.get("coverageState"), res.get("lastCrawlTime", "never")))
        out.append("Inspect in GSC: " + r.get("inspectionResultLink", inspection_link(url)))
    except Exception as e:
        out.append("URL inspection failed: %s" % e)
    return "\n".join(out)


def main():
    if len(sys.argv) < 2:
        print("Usage: python gsc_submit.py <article-url>")
        sys.exit(1)
    url = sys.argv[1].strip()
    print("URL to submit:", url)
    print("GSC property:", SITE_PROPERTY)
    print()
    print("1) Open this link while signed in to the GSC account:")
    print("   " + inspection_link(url))
    print("2) Click 'Test live URL', then 'Request indexing'.")
    print("   (Google has no API for 'Request indexing' on ordinary pages.)")
    print()
    print("Property overview:", property_link())
    print("Sitemap:", SITEMAP_URL)
    print()
    api_result = api_submit(url)
    if api_result is None:
        print("API parts skipped: set GSC_SA_JSON to a service-account JSON with")
        print("access to corruline.com and run this from a network that can reach Google.")
    else:
        print("API parts:")
        print(api_result)


if __name__ == "__main__":
    main()
