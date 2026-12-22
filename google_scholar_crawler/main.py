"""Read the public Google Scholar profile once and publish its citation counts."""
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import requests
from bs4 import BeautifulSoup


def get_profile():
    scholar_id = os.environ["GOOGLE_SCHOLAR_ID"].strip()
    if not re.fullmatch(r"[A-Za-z0-9_-]{12}", scholar_id):
        raise ValueError("GOOGLE_SCHOLAR_ID must contain only the 12-character author ID")
    response = requests.get(
        "https://scholar.google.com/citations",
        params={"user": scholar_id, "hl": "en", "pagesize": 100},
        timeout=25,
    )
    if response.status_code != 200:
        raise RuntimeError(f"Google Scholar returned HTTP {response.status_code}")
    page = BeautifulSoup(response.content, "html.parser")
    cells = page.select("#gsc_rsb_st td.gsc_rsb_std")
    if not page.select_one("#gsc_prf_in") or len(cells) < 6:
        raise ValueError("Google Scholar did not return a public profile with citation metrics")

    def metric(index):
        text = cells[index].get_text(strip=True).replace(",", "")
        if not text.isdecimal():
            raise ValueError("Invalid Google Scholar metric")
        return int(text)

    publications = {}
    for row in page.select("tr.gsc_a_tr"):
        link = row.select_one("a.gsc_a_at[href]")
        count = row.select_one("td.gsc_a_c")
        if not link or not count:
            continue
        query = parse_qs(urlparse(link["href"]).query)
        paper_id = query.get("citation_for_view", [""])[0]
        value = count.get_text(strip=True).replace(",", "") or "0"
        if paper_id.startswith(scholar_id + ":") and value.isdecimal():
            publications[paper_id] = {"num_citations": int(value)}

    return {
        "name": page.select_one("#gsc_prf_in").get_text(strip=True),
        "citedby": metric(0),
        "hindex": metric(2),
        "i10index": metric(4),
        "publications": publications,
        "updated": datetime.now(timezone.utc).isoformat(),
    }


if __name__ == "__main__":
    # A dated, owner-verified baseline is used only to initialize an empty branch.
    if os.getenv("INITIALIZE_STATS") == "true":
        author = {
            "citedby": 437, "hindex": 9, "i10index": 9, "publications": {},
            "updated": "2026-12-22", "source": "Google Scholar (manually verified)",
        }
        print("Initializing the badge from the verified 2026-12-22 snapshot.")
    else:
        author = get_profile()
        author["source"] = "Google Scholar (automatic)"
    updated = datetime.fromisoformat(author["updated"])
    badge = {
        "schemaVersion": 1,
        "label": "citations",
        "message": f"{author['citedby']} · {updated:%b} {updated.day}, {updated:%Y}",
    }
    results = Path("results")
    results.mkdir(exist_ok=True)
    for filename, data in (("gs_data.json", author), ("gs_data_shieldsio.json", badge)):
        (results / filename).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    print(f"Total Google Scholar citations: {author['citedby']}")
