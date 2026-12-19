#!/usr/bin/env python3
"""Write the worklist for pointing sourced figures at learning-wiki observation records (D0028).

One line per entry whose `wiki:` is `{pending: ingest}`: the file and entry id, its figure (the number the checker
would compare, with its unit where the entry gives one), the DOIs and citation it names, the learning-wiki claim
slugs whose page cites each DOI, and whether an observation record for that DOI already exists. Lines are ranked by
how many pending entries share a study (most first), since one observation record can serve several entries; an
entry naming no DOI is ranked last and grouped by its citation.

A claim page citing a DOI is not evidence that the page carries the figure: it says only where a record could be
written. Records are written in learning-wiki from the article itself (observations/SCHEMA.md), never from the
claim page.

    python3 tools/wiki_ref_worklist.py --wiki ../learning-wiki     # writes model/out/audit/wiki-ref-worklist.ndjson
    python3 tools/wiki_ref_worklist.py --wiki ../learning-wiki --summary

Standard library and PyYAML.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_wiki_refs as cw  # noqa: E402

OUT = cw.ROOT / "model" / "out" / "audit" / "wiki-ref-worklist.ndjson"


def refs_pending_ingest(e: dict) -> bool:
    return any(r.get("pending") == "ingest" for r in cw.refs(e.get("wiki")))


def citation(e: dict) -> str | None:
    src = e.get("source")
    if isinstance(src, dict):
        c = src.get("citation") or src.get("reference")
        return str(c) if c else None
    if isinstance(src, str):
        return src
    for k in ("citation", "reference"):
        if e.get(k):
            return str(e[k])
    return None


def unit(e: dict):
    for k in ("unit", "units", "scale"):
        if isinstance(e.get(k), str):
            return e[k]
    return None


def doi_claims(wiki: Path) -> dict[str, list[str]]:
    by = defaultdict(set)
    for p in (wiki / "claims").glob("*.md"):
        for d in cw.DOI.findall(p.read_text(encoding="utf-8", errors="replace")):
            by[d.rstrip(".:").lower()].add(p.stem)
    return {d: sorted(s) for d, s in by.items()}


def doi_records(wiki: Path) -> dict[str, list[str]]:
    import yaml
    by = defaultdict(list)
    for p in (wiki / "observations").glob("*.yaml"):
        st = ((yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("study") or {})
        for d in cw.dois(st.get("doi")) or cw.dois(st.get("citation")):
            by[d].append(p.stem)
    return by


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--wiki", default=os.environ.get("LEARNING_WIKI"), required=not os.environ.get("LEARNING_WIKI"))
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--summary", action="store_true", help="print counts only; write nothing")
    a = ap.parse_args()
    wiki = Path(a.wiki).resolve()
    claims_by_doi, records_by_doi = doi_claims(wiki), doi_records(wiki)

    rows = []
    for f, eid, e in cw.sourced_entries():
        if not refs_pending_ingest(e):
            continue
        ds = sorted(cw.dois({k: v for k, v in e.items() if k != "wiki"}))
        rows.append({
            "file": f, "entry": eid,
            "figure": cw.entry_number(f, e, None), "unit": unit(e),
            "dois": ds, "citation": citation(e),
            "wiki_claims": {d: claims_by_doi.get(d, []) for d in ds},
            "observation_records": {d: records_by_doi.get(d, []) for d in ds},
        })

    share = Counter(d for r in rows for d in r["dois"])
    cite_share = Counter(r["citation"] for r in rows if not r["dois"])
    for r in rows:
        r["study_key"] = r["dois"][0] if r["dois"] else f"citation:{r['citation']}"
        r["entries_sharing_study"] = max((share[d] for d in r["dois"]), default=cite_share[r["citation"]])
        r["status"] = ("no-doi" if not r["dois"] else
                       "record-exists" if any(r["observation_records"].values()) else
                       "doi-on-claim-page" if any(r["wiki_claims"].values()) else "doi-not-in-wiki")
    rows.sort(key=lambda r: (not r["dois"], -r["entries_sharing_study"], r["study_key"], r["file"], str(r["entry"])))

    counts = Counter(r["status"] for r in rows)
    studies = {r["study_key"] for r in rows if r["dois"]}
    print(f"{len(rows)} pending-ingest entries; {len(studies)} distinct DOI studies; "
          + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    if a.summary:
        return 0
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, default=str, ensure_ascii=False) + "\n")
    print(f"wrote {out.relative_to(cw.ROOT) if out.is_relative_to(cw.ROOT) else out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
