"""iCIMS careers-site provider, offline: the search page's job links and the
job page's schema.org JobPosting."""
import json

from src.sources import career_sites

SEARCH = """<div class="iCIMS_JobsTable">
<a class="iCIMS_Anchor" href="https://careers-delta-americas.icims.com/jobs/1348/technical-product-manager-%e2%80%93-sst/job?in_iframe=1" title="1348 - Technical Product Manager">x</a>
<a href="/jobs/1359/director-microgrid/job?mode=job&amp;iis=Job+Board">y</a>
<a href="https://careers-delta-americas.icims.com/jobs/1348/technical-product-manager-%e2%80%93-sst/job?in_iframe=1">again</a>
<a href="/jobs/search?pr=1">next</a></div>"""

PAGE = """<html><script type="application/ld+json">""" + json.dumps({
    "@context": "http://schema.org", "@type": "JobPosting",
    "title": "Technical Product Manager – Solid-State Transformer",
    "description": "<p>Own the SST roadmap. $150,000 - $190,000</p>",
    "datePosted": "2026-12-10T00:00:00",
    "jobLocation": [{"@type": "Place", "address": {"addressLocality": "Morrisville",
                                                    "addressRegion": "NC", "addressCountry": "US"}}],
}) + "</script></html>"


class Resp:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        pass


def test_icims_search_and_job_pages(monkeypatch):
    calls = []

    def get(url, params=None, **kw):
        calls.append((url, params))
        return Resp(SEARCH if url.endswith("/jobs/search") else PAGE)
    monkeypatch.setattr(career_sites.requests, "get", get)
    monkeypatch.setattr(career_sites.time, "sleep", lambda s: None)
    entry = {"provider": "icims", "company": "Delta Electronics Americas",
             "base": "https://careers-delta-americas.icims.com"}
    jobs = career_sites.fetch_icims(entry, ["product manager"])
    urls = sorted(j.url for j in jobs)
    assert urls == ["https://careers-delta-americas.icims.com/jobs/1348/technical-product-manager-%e2%80%93-sst/job",
                    "https://careers-delta-americas.icims.com/jobs/1359/director-microgrid/job"]
    j = jobs[0]
    assert j.title.startswith("Technical Product Manager") and j.location == "Morrisville, NC, US"
    assert "SST roadmap" in j.description and j.source == "icims" and j.date_posted == "2026-12-10"
    search = [p for u, p in calls if u.endswith("/jobs/search")]
    assert search[0]["searchKeyword"] == "product manager" and len(search) == 1, "a short page ends the term"
