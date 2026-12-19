"""Run the literature search behind the related work: fixed queries on OpenAlex and arXiv.

Writes one line per record. Both databases change over time, so a new run will not return
exactly the records of article/literature_hits.csv (19 December 2026).

    python scripts/literature_search.py new_hits.csv
"""

import csv
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ElementTree
from pathlib import Path

QUERIES = [
    "large language models iterated prisoner's dilemma",
    "LLM generated strategies iterated prisoner's dilemma code",
    "large language models evolutionary game theory cooperation",
    "LLM agents cooperation network structure",
    "LLM write programs strategies game tournament",
    "large language models repeated games behaviour",
    "program equilibrium language models",
    "LLM agents Moran process evolutionary dynamics",
    "large language models noise prisoner's dilemma forgiveness",
    "LLM strategy synthesis game code evolution",
    "memorization contamination game theory language models disguised prisoner's dilemma",
    "iterated prisoner's dilemma noise tournament generous tit for tat robustness",
    "evolutionary games on graphs repeated prisoner's dilemma strategies noise network",
    "direct reciprocity structured populations iterated strategies",
]
PER_QUERY = 25
ATOM = {"a": "http://www.w3.org/2005/Atom"}


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "literature-search/1.0"})
    for attempt in range(4):
        try:
            return urllib.request.urlopen(request, timeout=60).read()
        except OSError:
            if attempt == 3:
                raise
            time.sleep(6 * (attempt + 1))
    raise AssertionError("unreachable")


def openalex(query: str) -> list[dict]:
    fields = "id,doi,title,publication_year,primary_location"
    params = urllib.parse.urlencode({"per-page": PER_QUERY, "search": query, "select": fields})
    records = []
    for work in json.loads(fetch(f"https://api.openalex.org/works?{params}"))["results"]:
        source = (work.get("primary_location") or {}).get("source") or {}
        records.append(
            {
                "year": work["publication_year"],
                "title": work["title"] or "",
                "venue": source.get("display_name", ""),
                "identifier": work["doi"] or work["id"],
                "source": "openalex",
            }
        )
    return records


def arxiv(query: str) -> list[dict]:
    words = re.findall(r"[A-Za-z]+", query.replace("'s", ""))
    terms = " AND ".join(f"all:{w}" for w in words if w.lower() not in ("for", "on", "the"))
    params = urllib.parse.urlencode(
        {"max_results": PER_QUERY, "sortBy": "relevance", "search_query": terms}
    )
    feed = ElementTree.fromstring(fetch(f"http://export.arxiv.org/api/query?{params}"))
    return [
        {
            "year": int(entry.findtext("a:published", "", ATOM)[:4]),
            "title": " ".join(entry.findtext("a:title", "", ATOM).split()),
            "venue": "arXiv",
            "identifier": entry.findtext("a:id", "", ATOM),
            "source": "arxiv",
        }
        for entry in feed.findall("a:entry", ATOM)
    ]


def main(output: Path) -> None:
    found: dict[str, dict] = {}
    for number, query in enumerate(QUERIES, start=1):
        for record in openalex(query) + arxiv(query):
            entry = found.setdefault(record["title"].lower()[:90], {**record, "queries": set()})
            entry["queries"].add(number)
        time.sleep(3)
    rows = sorted(found.values(), key=lambda r: (-len(r["queries"]), -(r["year"] or 0), r["title"]))
    with output.open("w", encoding="utf-8", newline="") as file:
        columns = ["year", "title", "venue", "identifier", "queries", "source"]
        writer = csv.DictWriter(file, columns, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({**row, "queries": " ".join(map(str, sorted(row["queries"])))})
    print(f"{len(rows)} records written to {output}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
