"""Reproduce the I-0001 primary comparison and screened-hit counts, including repeats."""

import argparse
import csv
from io import StringIO
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
HITS = "query,utc,rank,title,url,disposition,source_id".split(",")
MATRIX = "source_id,precedent,mechanism,boundary,metrics,evidence,difference,unanswered_question".split(",")
LOG = "lane,database,query_id,exact_query,date,filters,count,reviewed_ids,ranked_hits".split(",")


def rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as src:
        reader = csv.DictReader(src)
        if reader.fieldnames != fields:
            raise ValueError(f"{path}: wrong header {reader.fieldnames}")
        for row in reader:
            if None in row or not all(row[k] and row[k].strip() for k in fields
                                      if fields != HITS or k != "source_id"):
                raise ValueError(f"{path}:{reader.line_num}: broken row")
            yield row


def build():
    protocol = (ROOT / "FROZEN.md").read_text(encoding="utf-8")
    queries = dict(re.findall(r"^\| ([ABC][123]) \| (.+) \|$", protocol, re.M))
    if len(queries) != 9:
        raise ValueError("Check frozen query table")
    log, comparison = [], []
    for lane in ["A", "B", "C", "repeat"]:
        directory = ROOT / lane
        expected = [q for q in queries if q[0] in ("AB" if lane == "repeat" else lane)]
        hits = list(rows(directory / "hits.csv", HITS))
        if {h["query"] for h in hits} != set(expected):
            raise ValueError(f"{lane}: queries differ from protocol")
        for q in expected:
            group = [h for h in hits if h["query"] == q]
            if [h["rank"] for h in group] != list("12345"):
                raise ValueError(f"{lane}/{q}: expected the observed five ranks")
            for h in group:
                url = urlsplit(h["url"])
                if not url.hostname or url.scheme not in ("http", "https"):
                    raise ValueError(f"{lane}/{q}: malformed URL")
                if not h["utc"].startswith("2026-12-12"):
                    raise ValueError(f"{lane}/{q}: check retrieval date")
            ids = " ".join(dict.fromkeys(h["source_id"] for h in group if h["source_id"]))
            log.append([lane, "web.run", q, queries[q], "2026-12-12",
                        "medium, no recency filter, first five URL hits", len(group),
                        ids, f"{lane}/hits.csv"])
        if lane == "repeat":
            continue
        records = list(rows(directory / "comparison.csv", MATRIX))
        ids = {x["source_id"] for x in records}
        cited = {h["source_id"] for h in hits if h["source_id"]}
        documented = set(re.findall(r"^## (S-\d{4})\b",
                                    (directory / "sources.md").read_text(encoding="utf-8"), re.M))
        if cited - ids or documented - ids or len(ids) != len(records):
            raise ValueError(f"{lane}: check comparison coverage {cited - ids}, {documented - ids}")
        for key in ids - documented:
            if not re.fullmatch(r"S-\d{4}", key) or not (ROOT.parents[2] / "sources" / f"{key}.md").is_file():
                raise ValueError(f"{lane}: undocumented {key}")
        comparison.extend([[r[field] for field in MATRIX] for r in records])
    if len({r[0] for r in comparison}) != len(comparison):
        raise ValueError("Resolve repeated source IDs before merging")
    return {"search_log.csv": [LOG, *log], "comparison.csv": [MATRIX, *comparison]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for name, table in build().items():
        out = StringIO()
        csv.writer(out, lineterminator="\n").writerows(table)
        dest = ROOT / name
        if args.write:
            dest.write_text(out.getvalue(), encoding="utf-8", newline="\n")
        elif not dest.exists() or dest.read_text(encoding="utf-8") != out.getvalue():
            raise SystemExit(f"Regenerate {name} with --write")
        print(name, len(table) - 1, "rows")
