#!/usr/bin/env python3
"""Harvest PubMed metadata into a resumable JSONL index.

Builds the pointer file: one line per record, every line carrying enough to
find the paper again. Does not fetch full text.

    python3 scripts/harvest.py --preset antibacterial-to-1980
    python3 scripts/harvest.py --query 'albomycin' --out data/index/albomycin.jsonl

Set NCBI_API_KEY in the environment to go from 3 to 10 requests a second.
Safe to interrupt: rerun the same command and it picks up where it stopped.
"""

import argparse
import gzip
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
ROOT = Path(__file__).resolve().parent.parent
TOOL = "skrbls-shelved-antibiotics"

PRESETS = {
    # The main corpus. 187,815 records as of 2026-12-21.
    "antibacterial-to-1980": {
        "term": '"anti-bacterial agents"[Pharmacological Action]',
        "maxdate": "1980",
        "out": "data/index/antibacterial_to_1980.jsonl.gz",
    },
    "antibacterial-russian-to-1980": {
        "term": '"anti-bacterial agents"[Pharmacological Action] AND russian[Language]',
        "maxdate": "1980",
        "out": "data/index/antibacterial_russian_to_1980.jsonl.gz",
    },
    "antibacterial-japanese-to-1980": {
        "term": '"anti-bacterial agents"[Pharmacological Action] AND japanese[Language]',
        "maxdate": "1980",
        "out": "data/index/antibacterial_japanese_to_1980.jsonl.gz",
    },
}


# ---------------------------------------------------------------- networking

class Throttle:
    """NCBI permits 3 requests a second, or 10 with an API key."""

    def __init__(self, per_second):
        self.interval = 1.0 / per_second
        self.last = 0.0

    def wait(self):
        gap = time.monotonic() - self.last
        if gap < self.interval:
            time.sleep(self.interval - gap)
        self.last = time.monotonic()


def fetch(path, params, throttle, attempts=5):
    key = os.environ.get("NCBI_API_KEY")
    params = {**params, "tool": TOOL}
    if key:
        params["api_key"] = key
    url = f"{EUTILS}/{path}?" + urllib.parse.urlencode(params)

    for attempt in range(attempts):
        throttle.wait()
        try:
            with urllib.request.urlopen(url, timeout=120) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            # 429 is the rate limiter; 5xx is NCBI having a moment. Both retry.
            if exc.code in (429, 500, 502, 503, 504) and attempt < attempts - 1:
                backoff = 2 ** attempt
                print(f"  HTTP {exc.code}, retrying in {backoff}s", file=sys.stderr)
                time.sleep(backoff)
                continue
            raise
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt < attempts - 1:
                backoff = 2 ** attempt
                print(f"  {exc}, retrying in {backoff}s", file=sys.stderr)
                time.sleep(backoff)
                continue
            raise
    raise RuntimeError("unreachable")


# ------------------------------------------------------------------- parsing

def text_of(node):
    """Flatten an element's text, including any markup inside it."""
    if node is None:
        return None
    return "".join(node.itertext()).strip() or None


def parse_article(art):
    """One PubmedArticle element -> one index record."""
    cit = art.find("MedlineCitation")
    if cit is None:
        return None
    article = cit.find("Article")

    pmid = text_of(cit.find("PMID"))

    ids = {}
    for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
        t = aid.get("IdType")
        if t and aid.text:
            ids[t] = aid.text.strip()

    # Year: prefer the article's own date, fall back to the MedlineDate string.
    year = None
    pubdate = article.find("./Journal/JournalIssue/PubDate") if article is not None else None
    if pubdate is not None:
        year = text_of(pubdate.find("Year"))
        if not year:
            medline = text_of(pubdate.find("MedlineDate"))
            if medline:
                head = medline.split()[0][:4]
                year = head if head.isdigit() else None

    abstract_parts = []
    if article is not None:
        for seg in article.findall("./Abstract/AbstractText"):
            label = seg.get("Label")
            body = text_of(seg)
            if body:
                abstract_parts.append(f"{label}: {body}" if label else body)
    abstract = "\n".join(abstract_parts) or None

    authors = []
    if article is not None:
        for a in article.findall("./AuthorList/Author"):
            last = text_of(a.find("LastName"))
            initials = text_of(a.find("Initials"))
            collective = text_of(a.find("CollectiveName"))
            if last:
                authors.append(f"{last} {initials}".strip())
            elif collective:
                authors.append(collective)

    languages = [text_of(l) for l in (article.findall("Language") if article is not None else [])]

    return {
        "pmid": pmid,
        "doi": ids.get("doi"),
        "pmc": ids.get("pmc"),
        "title": text_of(article.find("ArticleTitle")) if article is not None else None,
        "journal": text_of(article.find("./Journal/Title")) if article is not None else None,
        "year": int(year) if year and year.isdigit() else None,
        "languages": [l for l in languages if l],
        "has_abstract": abstract is not None,
        "abstract": abstract,
        "authors": authors[:12],
        "mesh": [text_of(d) for d in cit.findall("./MeshHeadingList/MeshHeading/DescriptorName")],
        "article_types": [text_of(t) for t in (article.findall("./PublicationTypeList/PublicationType") if article is not None else [])],
        "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else None,
    }


def parse_batch(xml_bytes):
    root = ET.fromstring(xml_bytes)
    out = []
    for art in root.findall("PubmedArticle"):
        rec = parse_article(art)
        if rec and rec["pmid"]:
            out.append(rec)
    return out


# ----------------------------------------------------------------- harvesting

def open_out(path, mode):
    return gzip.open(path, mode + "t", encoding="utf-8") if str(path).endswith(".gz") \
        else open(path, mode, encoding="utf-8")


def harvest(term, out_path, mindate=None, maxdate=None, batch=200, limit=None, dry_run=False):
    throttle = Throttle(10 if os.environ.get("NCBI_API_KEY") else 3)

    search = {"db": "pubmed", "term": term, "usehistory": "y", "retmax": 0}
    if mindate or maxdate:
        search.update({"datetype": "pdat", "mindate": mindate or "1780", "maxdate": maxdate or "3000"})

    root = ET.fromstring(fetch("esearch.fcgi", search, throttle))
    total = int(root.findtext("Count") or 0)
    webenv = root.findtext("WebEnv")
    query_key = root.findtext("QueryKey")
    print(f"{total:,} records match")

    if dry_run:
        print("dry run: counted only, nothing fetched")
        return total, 0

    target = min(total, limit) if limit else total
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    state_path = out_path.with_suffix(out_path.suffix + ".state.json")

    done = 0
    if state_path.exists() and out_path.exists():
        state = json.loads(state_path.read_text())
        if state.get("term") == term and state.get("maxdate") == maxdate:
            done = state.get("done", 0)
            print(f"resuming at record {done:,}")
        else:
            print("state file is for a different query; starting over")

    seen = set()
    if done:
        with open_out(out_path, "r") as fh:
            for line in fh:
                try:
                    seen.add(json.loads(line)["pmid"])
                except (json.JSONDecodeError, KeyError):
                    pass

    written = len(seen)
    with open_out(out_path, "a" if done else "w") as fh:
        while done < target:
            size = min(batch, target - done)
            xml_bytes = fetch("efetch.fcgi", {
                "db": "pubmed", "WebEnv": webenv, "query_key": query_key,
                "retstart": done, "retmax": size, "retmode": "xml",
            }, throttle)

            for rec in parse_batch(xml_bytes):
                if rec["pmid"] in seen:
                    continue
                seen.add(rec["pmid"])
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                written += 1

            done += size
            fh.flush()
            state_path.write_text(json.dumps(
                {"term": term, "maxdate": maxdate, "done": done, "total": total}))
            pct = 100 * done / target if target else 100
            print(f"  {done:,}/{target:,} ({pct:.1f}%) · {written:,} written", flush=True)

    print(f"done: {written:,} records in {out_path}")
    return total, written


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", choices=sorted(PRESETS))
    ap.add_argument("--query", help="PubMed query, if not using a preset")
    ap.add_argument("--out", help="output path; .gz is compressed")
    ap.add_argument("--from", dest="mindate", help="earliest publication year")
    ap.add_argument("--to", dest="maxdate", help="latest publication year")
    ap.add_argument("--batch", type=int, default=200, help="records per request (max 200)")
    ap.add_argument("--limit", type=int, help="stop after this many, for testing")
    ap.add_argument("--dry-run", action="store_true", help="report the count and stop")
    args = ap.parse_args()

    if args.preset:
        p = PRESETS[args.preset]
        term, maxdate = p["term"], p["maxdate"]
        out = args.out or str(ROOT / p["out"])
        mindate = args.mindate
    elif args.query:
        term, mindate, maxdate = args.query, args.mindate, args.maxdate
        out = args.out or str(ROOT / "data/index/custom.jsonl.gz")
    else:
        ap.error("give --preset or --query")

    harvest(term, out, mindate=mindate, maxdate=maxdate,
            batch=min(args.batch, 200), limit=args.limit, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
