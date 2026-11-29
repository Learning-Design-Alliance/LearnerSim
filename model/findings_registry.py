"""
Findings register checker (findings.yaml; OVERVIEW.md §10 candidate 13, maintainer 10 Nov 2026).

A verdict reached outside this folder that bears on the holistic learning model is recorded in findings.yaml with a
disposition and the item that carries the work. This checks that every entry is complete and that what it names
exists: the source path, the mechanisms (mechanisms.yaml), the targets (targets.yaml) and the item
(out/ledger/items.ndjson).

    python3 findings_registry.py            print each finding with its item's current state
    python3 findings_registry.py --check    exit 1 on a problem; WARN lines (exit status unchanged) for re-issued sources

Re-issued sources (process fixes, 11 Nov 2026; QUEUE 8 i): F-two-channel was written on 10 Nov quoting figures its
source study had superseded on 24 Sep. An entry may carry `source_checked: YYYY-MM-DD`, the date its figures
were last verified against the source. --check warns for every entry whose source README (or the source file, when it
is a .md) carries a blockquote banner of a re-issue, correction, regeneration or supersession dated after
source_checked, or any such banner when the entry has no source_checked. A banner with no date in its line is dated by
the last commit that touched the file. Set source_checked only after reading the current figures.

Reads no corpus and nothing unpublished. Standard library and PyYAML.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
ROOT = layout.repo(HERE)
FOUND = {"applied", "applied-e3-only", "contradicted", "partly", "not-applied"}
DISPOSITIONS = {"apply", "rival", "target", "scope", "decide", "applied"}
FIELDS = ("id", "source", "verdict", "bears_on", "found", "disposition", "next", "item", "flight2")


def load():
    findings = yaml.safe_load((HERE / "findings.yaml").read_text())["findings"]
    mechs = {m["id"] for m in yaml.safe_load((HERE / "mechanisms.yaml").read_text())["mechanisms"]}
    t = __import__("targets_files").load(HERE)["entries"]
    targets = set(t) if isinstance(t, dict) else {e["key"] for e in t}
    items = {}
    for line in (HERE / "out" / "ledger" / "items.ndjson").read_text().splitlines():
        if line.strip():
            e = json.loads(line)
            items[e["item"]] = e.get("state")
    return findings, mechs, targets, items


BANNER_RX = re.compile(r"^>\s*\*\*(?P<text>[^*]*?(?:re-?issue|correct|supersed|regenerat)[^*]*)\*\*(?P<rest>.*)$",
                       re.I | re.M)
DATE_RX = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")


def source_docs(source, root=ROOT):
    """The Markdown a finding's source states its verdict in: the file itself when it is .md; for a study folder its
    README.md, else its upper-case <NAME>.md files."""
    p = root / source
    if p.is_file():
        return [p] if p.suffix == ".md" else []
    if p.is_dir():
        if (p / "README.md").is_file():
            return [p / "README.md"]
        return sorted(f for f in p.glob("*.md") if f.stem.isupper())
    return []


def last_commit_date(path):
    try:
        r = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)], cwd=path.parent, capture_output=True,
                           text=True, timeout=60)
        return r.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def banners(path, git_date=last_commit_date):
    """[(date, banner text)] for each re-issue / correction / supersession banner in path; an undated banner gets the
    date of the last commit that touched the file (None when git does not know it)."""
    out = []
    for m in BANNER_RX.finditer(path.read_text(errors="replace")):
        d = DATE_RX.search(m.group("text") + m.group("rest"))
        out.append((d.group(1) if d else git_date(path), m.group("text").strip()[:80]))
    return out


def reissue_warnings(findings, root=ROOT, git_date=last_commit_date):
    """One WARN per finding whose source carries a banner later than its source_checked (or has one and no
    source_checked)."""
    out = []
    for f in findings:
        checked = str(f["source_checked"]) if f.get("source_checked") else None
        late = []
        for doc in source_docs(f.get("source") or "", root):
            for d, text in banners(doc, git_date):
                if checked is None or d is None or d > checked:
                    late.append((d or "undated", text, doc))
        if late:
            late.sort(key=lambda x: x[0])
            d, text, doc = late[-1]
            rel = doc.relative_to(root) if doc.is_relative_to(root) else doc
            out.append(f"{f.get('id', '?')}: WARN {rel} carries {len(late)} re-issue/correction banner(s) "
                       + (f"after source_checked {checked}" if checked else "and the entry has no source_checked")
                       + f" (latest {d}: \"{text}\"); re-read the current figures, then set source_checked")
    return out


def problems(findings, mechs, targets, items):
    out, seen = [], set()
    for f in findings:
        fid = f.get("id", "?")
        for k in FIELDS:
            if f.get(k) in (None, ""):
                out.append(f"{fid}: missing {k}")
        if fid in seen:
            out.append(f"{fid}: duplicate id")
        seen.add(fid)
        if f.get("found") not in FOUND:
            out.append(f"{fid}: found {f.get('found')!r} not in {sorted(FOUND)}")
        if f.get("disposition") not in DISPOSITIONS:
            out.append(f"{fid}: disposition {f.get('disposition')!r} not in {sorted(DISPOSITIONS)}")
        if "source_checked" in f:
            sc = f["source_checked"]
            if not isinstance(sc, dt.date) or isinstance(sc, dt.datetime):
                out.append(f"{fid}: source_checked {sc!r} is not a date (YYYY-MM-DD, unquoted)")
            elif sc > dt.date.today() + dt.timedelta(days=1):
                out.append(f"{fid}: source_checked {sc} is in the future")
        if f.get("source") and not (ROOT / f["source"]).exists():
            out.append(f"{fid}: source {f['source']} does not exist")
        b = f.get("bears_on") or {}
        for m in b.get("mechanisms") or []:
            if m not in mechs:
                out.append(f"{fid}: mechanism {m} not in mechanisms.yaml")
        for k in b.get("targets") or []:
            if k not in targets:
                out.append(f"{fid}: target {k} not in targets.yaml")
        if f.get("item") and f["item"] not in items:
            out.append(f"{fid}: item {f['item']} not in out/ledger/items.ndjson")
    return out


def main(argv):
    findings, mechs, targets, items = load()
    if "--check" in argv:
        p = problems(findings, mechs, targets, items)
        w = reissue_warnings(findings)
        for x in p + w:
            print(x)
        print(f"findings register: {len(findings)} entries, {len(p)} problem(s), {len(w)} re-issue warning(s)")
        return 1 if p else 0
    for f in findings:
        print(f"{f['id']:24} {f['found']:16} {f['disposition']:8} {f['item']} ({items.get(f['item'], 'no item')})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
