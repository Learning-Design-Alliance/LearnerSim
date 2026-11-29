"""
Checker and table generator for the rival audit (rival_audit.yaml; RIVAL-AUDIT.md). No simulation, no corpus.

The audit writes every rival form of a world.py component as a world configuration: the state it reads, the edges it
needs, its parameters, and the observable its literature tests it by. Each piece of model it needs is one entry in
`pieces`, coded PRESENT, PARTIAL or ABSENT against the code. The codes are single-reader codes (see the YAML header):
this file checks that they are consistent and that every citation into the code still holds at HEAD, not that they are
right.

What --check verifies:
  1. Anchors. Every PRESENT or PARTIAL piece names a file, a function (or none: the whole file) and a snippet, and the
     line the snippet starts on. At HEAD (git show, not the working tree) the function must exist (qualified names such
     as World.limit are resolved through classes; a name defined twice, such as world.lessons, matches any definition),
     the snippet must occur inside it, and its first line there must be the recorded line.
  2. Absence. An ABSENT piece may carry `absent_grep`, regexes that must NOT match the file at HEAD (code and comments
     alike), so an ABSENT code that a later commit makes wrong fails loudly.
  3. Classes. A rival's class must equal the class its pieces imply: D if it needs an ABSENT entity or process; C if it
     needs any other ABSENT piece; B if it needs a PARTIAL piece or declares form_change; A otherwise. A rival needing an
     unknown piece fails.
  4. Targets. Every target key a rival names exists in targets.yaml at HEAD.
  5. Sources. Every source carries a check value from the allowed set; a crossref-verified source carries a DOI.
  6. Duplicates. Every same_gap_as / conflicts_with id names a rival in the file.
  7. The generated section of RIVAL-AUDIT.md (between the BEGIN/END GENERATED markers) equals what --write-md would
     write.

    python3 rival_audit.py --check       # all of the above; exit 1 on any failure
    python3 rival_audit.py --tables      # print the generated tables
    python3 rival_audit.py --write-md    # rewrite the generated section of RIVAL-AUDIT.md
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
YAML_PATH = HERE / "rival_audit.yaml"
MD_PATH = HERE / "RIVAL-AUDIT.md"
BEGIN, END = "<!-- BEGIN GENERATED (rival_audit.py --write-md) -->", "<!-- END GENERATED -->"
CLASSES = "ABCD"
STATUSES = ("PRESENT", "PARTIAL", "ABSENT")
KINDS = ("state", "edge", "input", "parameter", "switch", "process", "entity", "statistic")
DOI_CHECKS = ("crossref-verified", "crossref-verified-by-search", "no-doi", "not-resolved", "via-register-citation")


def repo_rel(p: str) -> str:
    return str((HERE / p).resolve().relative_to(_root()))


def _root() -> Path:
    return Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, capture_output=True, text=True,
                               check=True).stdout.strip())


_HEAD_CACHE: dict = {}


def head_text(p: str) -> str:
    if p not in _HEAD_CACHE:
        r = subprocess.run(["git", "show", f"HEAD:{repo_rel(p)}"], cwd=_root(), capture_output=True, text=True)
        if r.returncode:
            raise FileNotFoundError(f"{p} is not in HEAD")
        _HEAD_CACHE[p] = r.stdout
    return _HEAD_CACHE[p]


def function_ranges(src: str, qual: str) -> list:
    """(first, last) 1-based line ranges of every definition matching qual ('f' or 'Class.method')."""
    tree = ast.parse(src)
    parts = qual.split(".")
    out = []

    def walk(body, prefix):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                name = prefix + [node.name]
                if name == parts and not isinstance(node, ast.ClassDef):
                    first = min([node.lineno] + [d.lineno for d in node.decorator_list])
                    out.append((first, node.end_lineno))
                if isinstance(node, ast.ClassDef):
                    walk(node.body, name)
    walk(tree.body, [])
    return out


def check_anchor(pid: str, a: dict) -> list:
    probs = []
    for k in ("file", "snippet", "line"):
        if k not in a:
            return [f"piece {pid}: anchor lacks {k}"]
    try:
        src = head_text(a["file"])
    except FileNotFoundError as e:
        return [f"piece {pid}: {e}"]
    lines = src.splitlines()
    fn = a.get("function")
    if fn:
        try:
            ranges = function_ranges(src, fn) if a["file"].endswith(".py") else []
        except SyntaxError:
            ranges = []
        if not ranges:
            return [f"piece {pid}: function {fn} not found in {a['file']} at HEAD"]
    else:
        ranges = [(1, len(lines))]
    hits = [i + 1 for lo, hi in ranges for i in range(lo - 1, hi) if a["snippet"] in lines[i]]
    if not hits:
        return [f"piece {pid}: snippet not found in {a['file']}:{fn or '(file)'} at HEAD: {a['snippet']!r}"]
    if a["line"] != hits[0]:
        probs.append(f"piece {pid}: snippet is at line {hits[0]} at HEAD, recorded {a['line']}")
    return probs


def implied_class(r: dict, pieces: dict) -> str:
    st = [(pieces[n["piece"]]["status"], pieces[n["piece"]]["kind"]) for n in r["needs"]]
    if any(s == "ABSENT" and k in ("entity", "process") for s, k in st):
        return "D"
    if any(s == "ABSENT" for s, _ in st):
        return "C"
    if any(s == "PARTIAL" for s, _ in st) or r.get("form_change"):
        return "B"
    return "A"


def load():
    return yaml.safe_load(YAML_PATH.read_text())


def check(Y: dict) -> list:
    probs = []
    for k in ("coder", "coding_status"):
        if not Y.get(k):
            probs.append(f"header lacks {k}")
    pieces = Y["pieces"]
    gaps = Y.get("gaps", {})
    for pid, p in pieces.items():
        if p.get("status") not in STATUSES:
            probs.append(f"piece {pid}: status {p.get('status')!r}")
        if p.get("kind") not in KINDS:
            probs.append(f"piece {pid}: kind {p.get('kind')!r}")
        if p.get("status") in ("PRESENT", "PARTIAL"):
            if not p.get("anchor"):
                probs.append(f"piece {pid}: {p['status']} without an anchor")
            else:
                for a in (p["anchor"] if isinstance(p["anchor"], list) else [p["anchor"]]):
                    probs += check_anchor(pid, a)
        if p.get("status") == "ABSENT":
            if not p.get("gap"):
                probs.append(f"piece {pid}: ABSENT without a gap")
            elif p["gap"] not in gaps:
                probs.append(f"piece {pid}: gap {p['gap']} not defined")
            for g in p.get("absent_grep", []):
                f = p.get("absent_in", "world.py")
                if re.search(g, head_text(f)):
                    probs.append(f"piece {pid}: ABSENT but {g!r} matches {f} at HEAD")
    keys = {e["key"] for part in __import__("targets_files").parts(HERE)  # every part at HEAD (targets_files.py)
            for e in yaml.safe_load(head_text(part.name))["entries"]}
    ids = [r["id"] for r in Y["rivals"]]
    for i, c in Counter(ids).items():
        if c > 1:
            probs.append(f"rival {i}: listed {c} times")
    idset = set(ids)
    for r in Y["rivals"]:
        rid = r["id"]
        for k in ("claim", "mechanism", "needs", "class", "prediction", "registers"):
            if k not in r:
                probs.append(f"rival {rid}: lacks {k}")
        unknown = [n["piece"] for n in r.get("needs", []) if n["piece"] not in pieces]
        if unknown:
            probs.append(f"rival {rid}: unknown pieces {unknown}")
            continue
        imp = implied_class(r, pieces)
        if r.get("class") != imp:
            probs.append(f"rival {rid}: class {r.get('class')} but its pieces imply {imp}")
        for t in r.get("prediction", {}).get("targets", []):
            if t not in keys:
                probs.append(f"rival {rid}: target {t} not in targets.yaml at HEAD")
        for s in r.get("sources", []):
            if s.get("check") not in DOI_CHECKS:
                probs.append(f"rival {rid}: source check {s.get('check')!r}")
            if s.get("check", "").startswith("crossref-verified") and not s.get("doi"):
                probs.append(f"rival {rid}: crossref-verified source without a DOI")
        for k in ("same_gap_as", "conflicts_with"):
            for o in r.get(k, []):
                if o not in idset:
                    probs.append(f"rival {rid}: {k} names unknown rival {o}")
    md = MD_PATH.read_text() if MD_PATH.exists() else ""
    if BEGIN not in md or END not in md:
        probs.append("RIVAL-AUDIT.md lacks the generated markers")
    elif md.split(BEGIN)[1].split(END)[0].strip() != tables(Y).strip():
        probs.append("RIVAL-AUDIT.md generated section is stale: run --write-md")
    return probs


def _cell(s: str) -> str:
    return str(s).replace("|", "/").replace("\n", " ").strip()


def tables(Y: dict) -> str:
    pieces, gaps, R = Y["pieces"], Y["gaps"], Y["rivals"]
    out = []
    cc = Counter(r["class"] for r in R)
    out.append(f"**{len(R)} rivals** (after merging duplicates across registers; {len(Y.get('excluded', []))} register "
               f"entries excluded, listed in the YAML). Classes: " +
               ", ".join(f"{c} {cc.get(c, 0)}" for c in CLASSES) + ".")
    np_ = Counter(p["status"] for p in pieces.values())
    out.append(f"\n**{len(pieces)} pieces of model** coded: " + ", ".join(f"{s} {np_.get(s, 0)}" for s in STATUSES) + ".")
    ts = Counter(r["prediction"].get("target_sees_it") for r in R)
    ct = [r["prediction"]["candidate_target"] for r in R if r["prediction"].get("candidate_target")]
    nodata = sum(1 for c in ct if str(c["open_data"]).lower().startswith("none"))
    out.append(f"\n**Targets.** A registered target sees the rival's distinguishing observable for {ts.get('yes', 0)} "
               f"rivals, partly for {ts.get('partial', 0)}, not at all for {ts.get('no', 0)}. {len(ct)} candidate "
               f"targets are named: {len(ct) - nodata} with an open or registered corpus that may hold them, {nodata} "
               f"with none; {sum(1 for c in ct if c.get('development_only'))} marked development only (data spent, "
               f"reserved or the statistic already published).")
    # gaps ranked
    need_gap = defaultdict(set)
    for r in R:
        for n in r["needs"]:
            p = pieces[n["piece"]]
            if p["status"] == "ABSENT":
                need_gap[p["gap"]].add(r["id"])
    rank = sorted(gaps, key=lambda g: (-len(need_gap[g]), {"yes": 0, "plausible": 1, "unlikely": 2}.get(
        gaps[g]["changes_advice"], 3), g))
    out.append("\n### Structural gaps, ranked by the number of rivals that need them\n")
    out.append("| gap | missing pieces | rivals needing it | changes design advice? | rivals |")
    out.append("|---|---|---|---|---|")
    for g in rank:
        absent = sorted(pid for pid, p in pieces.items() if p["status"] == "ABSENT" and p.get("gap") == g)
        out.append(f"| **{g}** {_cell(gaps[g]['title'])} | {', '.join(f'`{a}`' for a in absent)} | {len(need_gap[g])} | "
                   f"{gaps[g]['changes_advice']}: {_cell(gaps[g]['advice_reason'])} | "
                   f"{', '.join(sorted(need_gap[g]))} |")
    out.append("\n### Every rival: class, missing pieces, missing targets\n")
    out.append("| rival | class | missing (ABSENT) / partial pieces | registered target that sees it | candidate target "
               "(open data) |")
    out.append("|---|---|---|---|---|")
    for r in R:
        ab = [n["piece"] for n in r["needs"] if pieces[n["piece"]]["status"] == "ABSENT"]
        pa = [n["piece"] for n in r["needs"] if pieces[n["piece"]]["status"] == "PARTIAL"]
        miss = ", ".join([f"`{a}`" for a in ab] + [f"(`{a}`)" for a in pa]) or "none"
        pr = r["prediction"]
        seen = ", ".join(pr.get("targets", [])) or "none"
        if pr.get("targets") and pr.get("target_sees_it") != "yes":
            seen += f" ({pr.get('target_sees_it')})"
        ct = pr.get("candidate_target")
        cand = "none needed" if not ct else (f"{_cell(ct['statistic'])}; {_cell(ct['ages'])}; data: "
                                             f"{_cell(ct['open_data'])}"
                                             + ("; DEVELOPMENT ONLY" if ct.get("development_only") else ""))
        out.append(f"| `{r['id']}` | {r['class']} | {miss} | {_cell(seen)} | {cand} |")
    return "\n".join(out) + "\n"


def write_md(Y: dict):
    md = MD_PATH.read_text()
    head, rest = md.split(BEGIN)
    _, tail = rest.split(END)
    MD_PATH.write_text(head + BEGIN + "\n\n" + tables(Y) + "\n" + END + tail)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    Y = load()
    if argv == ["--tables"]:
        print(tables(Y))
        return 0
    if argv == ["--write-md"]:
        write_md(Y)
        return 0
    if argv == ["--check"]:
        probs = check(Y)
        for p in probs:
            print("FAIL " + p)
        if not probs:
            print(f"OK: {len(Y['pieces'])} pieces, {len(Y['rivals'])} rivals; every anchor holds at HEAD, every class "
                  f"follows from its pieces")
        return 1 if probs else 0
    print(__doc__.strip().splitlines()[-3:][0])
    return 2


if __name__ == "__main__":
    sys.exit(main())
