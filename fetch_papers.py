#!/usr/bin/env python3
"""Fetch the latest PubMed papers of Dr. Ehsan Pashay Ahi into papers.json.

Run weekly by .github/workflows/papers.yml, then build.py renders the list.
Visitors never contact PubMed: the page stays fully static.

Standard library only. Uses NCBI E-utilities (esearch + efetch).
"""
import json
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "papers.json"

TERM = '"Ahi EP"[Author] OR "Pashay Ahi E"[Author]'
KEEP = 5            # papers shown on the page
LOOK = 20           # candidates checked, newest first
# Places Ehsan has worked. A paper counts only if his author entry lists one of
# them (or lists none), so a different "Ahi EP" cannot slip onto the page.
PLACES = ("helsinki", "turku", "graz", "uppsala", "iceland", "hólar", "holar")
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
TOOL = "&tool=iran-lift-site"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "iran-lift-site"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def text(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def main():
    q = urllib.parse.urlencode({"db": "pubmed", "term": TERM, "sort": "pub_date",
                                "retmax": LOOK, "retmode": "json"})
    ids = json.loads(get(EUTILS + "esearch.fcgi?" + q + TOOL))["esearchresult"]["idlist"]
    if not ids:
        raise SystemExit("PubMed returned no papers; keeping the old list")
    time.sleep(0.5)
    xml = get(EUTILS + "efetch.fcgi?db=pubmed&retmode=xml&id=" + ",".join(ids) + TOOL)
    papers = []
    for art in ET.fromstring(xml).findall("PubmedArticle"):
        cit = art.find("MedlineCitation")
        a = cit.find("Article")
        authors, his_aff = [], None
        for au in a.findall("AuthorList/Author"):
            last, ini = text(au.find("LastName")), text(au.find("Initials"))
            if not last:
                continue
            authors.append(f"{last} {ini}".strip())
            if last.lower() == "ahi" and ini.upper() in ("EP", "E"):
                his_aff = " ".join(text(x) for x in au.findall("AffiliationInfo/Affiliation"))
        if his_aff is None:
            continue
        if his_aff and not any(p in his_aff.lower() for p in PLACES):
            continue
        doi = ""
        for aid in art.findall("PubmedData/ArticleIdList/ArticleId"):
            if aid.get("IdType") == "doi":
                doi = text(aid)
        year = (text(a.find("Journal/JournalIssue/PubDate/Year"))
                or text(a.find("Journal/JournalIssue/PubDate/MedlineDate"))[:4]
                or text(a.find("ArticleDate/Year")))
        papers.append(dict(pmid=text(cit.find("PMID")), title=text(a.find("ArticleTitle")),
                           authors=authors, journal=text(a.find("Journal/Title")),
                           year=year, doi=doi))
        if len(papers) == KEEP:
            break
    if not papers:
        raise SystemExit("no papers passed the checks; keeping the old list")
    OUT.write_text(json.dumps(dict(updated=date.today().isoformat(), papers=papers),
                              ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(papers)} papers)")


if __name__ == "__main__":
    main()
