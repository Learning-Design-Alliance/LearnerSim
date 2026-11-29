#!/usr/bin/env python3
"""Component certainty board and decomposition ledger: checker, renderer and sample check.

What it is. Two linked, machine-readable views of what the programme knows about the learner model,
asked for by the maintainer on 11 Nov 2026 (sections 0 and 10):

- board.yaml: one row per learner-model component a product decision rests on (grader, evidence model,
  item model, estimator, decay, knowledge structure, general level, moderators, the 29 simulator
  mechanisms of ../mechanisms.yaml, synthetic-user outputs). Each row names the decision, the
  candidates, the criterion, the current estimate with its sources, an evidence level 0-4, the kind
  of evidence, the single next comparison that would raise the level, and an owner.
- ledger.yaml: one tree per predicted outcome. Each node carries its share (with interval, in the
  unit stated), level, source and the next study that would split it; every node with children has
  an explicit remainder child.

Evidence levels (roadmap): 0 conjecture; 1 supported in the literature; 2 fits our tuned targets or
spent data; 3 passed a held-out test; 4 a rival was tested and excluded.
Evidence kinds (component-milestones-evidence-2026-11-11.md): DATA, MODEL-CODED, LIT, SIM.

Every printed number is a "number" record: {label, v, file, key | quote, transform?}.
- file is repo-relative and must exist; nothing unpublished may be cited.
- A .json file needs `key` (dotted path; keys that themselves contain dots resolve greedily); the
  value must resolve, and when it is numeric the printed `v` must equal the unrounded value rounded
  once to the decimals `v` shows (x100 when `v` ends in %; `transform: one_minus` uses 1 - value).
  A string value must equal `v` exactly.
- Any other file needs `quote`: a verbatim substring of the file that contains `v`.
- Free text that is checked for numbers (board `estimate.summary`, ledger `share.text`) may contain
  only numbers that appear as a `v` of the same record, so no number reaches the page uncited
  (calendar years and identifiers such as ATTR-1 excepted).
- A ledger node marked `by_construction: true` is a remainder that is zero because its siblings
  partition the parent inside the model; it needs no number.

Data: reads no corpus. It reads only committed aggregate files in this repository. Nothing under
is read.

No board is published yet: board.yaml and ledger.yaml are added with the studies their numbers come from. Until then
every mode prints that and exits 0.

Usage:
  python3 certainty.py --check        # validate both YAMLs and that CERTAINTY.md is current
  python3 certainty.py --markdown     # regenerate CERTAINTY.md (never hand-edit it)
  python3 certainty.py --sample 15 --seed 20261111 --out out/sample-check-2026-11-11.json
                                      # draw a sample of numbers, re-read each from its source
                                      # independently, write the record
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import yaml
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)

HERE = Path(__file__).resolve().parent
ROOT = layout.repo(HERE.parent)
BOARD = HERE / "board.yaml"
LEDGER = HERE / "ledger.yaml"
MD = HERE / "CERTAINTY.md"
MECHANISMS = HERE.parent / "mechanisms.yaml"

LEVELS = {0: "conjecture", 1: "literature", 2: "fits tuned/spent data", 3: "passed held-out test",
          4: "rival excluded"}
KINDS = {"DATA", "MODEL-CODED", "LIT", "SIM"}
OWNERS = {"here", "main session", "external grader team", "David", "maintainer", "field study"}
NODE_STATUS = {"measured", "unmeasured", "literature"}
NUM_RE = re.compile(r"(?<![\w.])[−+-]?(?:\d+(?:\.\d+)?|\.\d+)%?(?![\w])")


def norm(s: str) -> str:
    return str(s).replace("−", "-").replace("−", "-").strip()


def parse_printed(v: str):
    """Return (float value, decimals, scale) of a printed number, or None if not numeric."""
    s = norm(v)
    scale = 1
    if s.endswith("%"):
        scale, s = 100, s[:-1]
    s = s.lstrip("+")
    if not re.fullmatch(r"-?(?:\d+(?:\.\d+)?|\.\d+)", s):
        return None
    dp = len(s.split(".")[1]) if "." in s else 0
    return float(s), dp, scale


def resolve(obj, key: str):
    parts = key.split(".")
    i = 0
    cur = obj
    while i < len(parts):
        if isinstance(cur, dict):
            for j in range(len(parts), i, -1):
                cand = ".".join(parts[i:j])
                if cand in cur:
                    cur, i = cur[cand], j
                    break
            else:
                raise KeyError(f"no key {'.'.join(parts[i:])!r}")
        elif isinstance(cur, list):
            cur, i = cur[int(parts[i])], i + 1
        else:
            raise KeyError(f"cannot descend into scalar at {'.'.join(parts[i:])!r}")
    return cur


_cache: dict[Path, object] = {}


def load_source(path: Path):
    if path not in _cache:
        if path.suffix == ".json":
            _cache[path] = json.loads(path.read_text())
        else:
            _cache[path] = path.read_text()
    return _cache[path]


def round_once(x: float, dp: int) -> float:
    q = Decimal(1).scaleb(-dp)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


def check_number(n: dict, where: str) -> tuple[list[str], dict]:
    """Validate one number record. Returns (errors, detail)."""
    errs: list[str] = []
    detail: dict = {}
    for f in ("label", "v", "file"):
        if f not in n:
            return [f"{where}: number missing {f!r}"], detail
    rel = str(n["file"])
    path = ROOT / rel
    if not path.is_file():
        return [f"{where}: file not found {rel}"], detail
    src = load_source(path)
    v = str(n["v"])
    if path.suffix == ".json":
        if "key" not in n:
            return [f"{where}: JSON source needs 'key'"], detail
        try:
            raw = resolve(src, str(n["key"]))
        except (KeyError, IndexError, ValueError) as e:
            return [f"{where}: {rel} key {n['key']!r} does not resolve ({e})"], detail
        detail["raw"] = raw
        if isinstance(raw, bool) or not isinstance(raw, (int, float)):
            if norm(str(raw)) != norm(v):
                errs.append(f"{where}: {rel}:{n['key']} is {raw!r}, printed {v!r}")
            return errs, detail
        x = float(raw)
        if n.get("transform") == "one_minus":
            x = 1.0 - x
        elif n.get("transform"):
            return [f"{where}: unknown transform {n['transform']!r}"], detail
        p = parse_printed(v)
        if p is None:
            return [f"{where}: printed {v!r} is not a number"], detail
        val, dp, scale = p
        expect = round_once(x * scale, dp)
        detail["recomputed"] = expect
        if abs(expect - val) > 1e-12:
            errs.append(f"{where}: {rel}:{n['key']} rounds to {expect} at {dp} dp, printed {v!r}")
    else:
        q = n.get("quote")
        if not q:
            return [f"{where}: non-JSON source needs 'quote'"], detail
        if str(q) not in src:
            errs.append(f"{where}: quote not found verbatim in {rel}: {str(q)[:80]!r}")
        if norm(v) not in norm(q):
            errs.append(f"{where}: printed {v!r} not inside its quote")
        line = next((ln for ln in src.splitlines() if str(q) in ln), None)
        detail["context"] = line.strip()[:300] if line else None
    return errs, detail


def numbers_in_text(text: str, numbers: list[dict], where: str) -> list[str]:
    allowed = set()
    for n in numbers:
        p = parse_printed(str(n.get("v", "")))
        if p:
            allowed.add((p[0], p[2]))
    errs = []
    text = text or ""
    for m in NUM_RE.finditer(text):
        tok = m.group(0)
        pre = text[max(0, m.start() - 2):m.start()]
        if len(pre) == 2 and pre[1] == "-" and pre[0].isalpha():
            continue  # identifier such as ATTR-1 or R-1, not a quantity
        if re.fullmatch(r"(19|20)\d\d", tok):
            continue  # a calendar year
        p = parse_printed(tok)
        if p and (p[0], p[2]) not in allowed and (p[0], 1 if p[2] == 100 else 100) not in allowed:
            errs.append(f"{where}: number {tok!r} in text has no cited number record")
    return errs


def iter_nodes(nodes, depth=0, parent=None):
    for nd in nodes or []:
        yield nd, depth, parent
        yield from iter_nodes(nd.get("children"), depth + 1, nd)


def load():
    return yaml.safe_load(BOARD.read_text()), yaml.safe_load(LEDGER.read_text())


def validate(board, ledger) -> tuple[list[str], list[tuple[str, dict]]]:
    errs: list[str] = []
    all_numbers: list[tuple[str, dict]] = []

    # ledger first (board links into it)
    node_ids: set[str] = set()
    for tree in ledger["trees"]:
        tid = tree.get("id")
        for f in ("id", "outcome", "unit", "nodes"):
            if not tree.get(f):
                errs.append(f"ledger tree {tid}: missing {f}")
        top_remainders = [n for n in tree.get("nodes", []) if n.get("remainder")]
        if len(top_remainders) != 1:
            errs.append(f"ledger tree {tid}: top level needs exactly one remainder node")
        for nd, depth, parent in iter_nodes(tree.get("nodes")):
            nid = nd.get("id")
            w = f"ledger {tid}/{nid}"
            if not nid or nid in node_ids:
                errs.append(f"{w}: missing or duplicate id")
            node_ids.add(nid)
            for f in ("name", "status", "next_study", "source"):
                if not nd.get(f):
                    errs.append(f"{w}: missing {f}")
            if nd.get("status") not in NODE_STATUS:
                errs.append(f"{w}: status {nd.get('status')!r} not in {sorted(NODE_STATUS)}")
            lvl = nd.get("level")
            if not isinstance(lvl, int) or lvl not in LEVELS:
                errs.append(f"{w}: level {lvl!r} not in 0-4")
            share = nd.get("share") or {}
            nums = share.get("numbers") or []
            if nd.get("status") == "measured" and not nums and not nd.get("by_construction"):
                errs.append(f"{w}: measured node has no cited number")
            if nd.get("status") == "unmeasured" and lvl not in (0, None) and not nums:
                errs.append(f"{w}: unmeasured node with level > 0 and no number")
            errs += numbers_in_text(share.get("text", ""), nums, w)
            for k, n in enumerate(nums):
                e, _ = check_number(n, f"{w}#{k}")
                errs += e
                all_numbers.append((f"{w}#{k}", n))
            kids = nd.get("children") or []
            if kids and sum(1 for c in kids if c.get("remainder")) != 1:
                errs.append(f"{w}: has children but not exactly one remainder child")

    # board
    seen: set[str] = set()
    mech_rows: dict[str, dict] = {}
    for row in board["rows"]:
        rid = row.get("id")
        w = f"board {rid}"
        if not rid or rid in seen:
            errs.append(f"{w}: missing or duplicate id")
        seen.add(rid)
        for f in ("component", "group", "decision", "candidates", "criterion", "estimate", "level",
                  "evidence", "next_comparison", "owner"):
            if row.get(f) in (None, "", []):
                errs.append(f"{w}: missing {f}")
        if row.get("level") not in LEVELS:
            errs.append(f"{w}: level {row.get('level')!r} not in 0-4")
        bad = set(row.get("evidence") or []) - KINDS
        if bad:
            errs.append(f"{w}: evidence kinds {sorted(bad)} not in {sorted(KINDS)}")
        if row.get("owner") not in OWNERS:
            errs.append(f"{w}: owner {row.get('owner')!r} not in {sorted(OWNERS)}")
        est = row.get("estimate") or {}
        nums = est.get("numbers") or []
        if row.get("level", 0) >= 2 and not nums and "DATA" in (row.get("evidence") or []):
            errs.append(f"{w}: DATA row at level >= 2 with no cited number")
        errs += numbers_in_text(est.get("summary", ""), nums, w)
        for k, n in enumerate(nums):
            e, _ = check_number(n, f"{w}#{k}")
            errs += e
            all_numbers.append((f"{w}#{k}", n))
        for lid in row.get("ledger") or []:
            if lid not in node_ids:
                errs.append(f"{w}: ledger link {lid!r} is not a ledger node")
        if row.get("group") == "mechanism":
            mech_rows[row.get("mechanism")] = row

    # mechanism rows mirror mechanisms.yaml
    mechs = yaml.safe_load(MECHANISMS.read_text())["mechanisms"]
    ids = {m["id"]: m["status"] for m in mechs}
    for mid, st in ids.items():
        if mid not in mech_rows:
            errs.append(f"board: mechanism {mid} has no row")
        elif mech_rows[mid].get("status") != st:
            errs.append(f"board: mechanism {mid} status {mech_rows[mid].get('status')!r}, "
                        f"mechanisms.yaml says {st!r}")
    for mid in mech_rows:
        if mid not in ids:
            errs.append(f"board: mechanism row {mid} not in mechanisms.yaml")
    return errs, all_numbers


# ---------------------------------------------------------------- rendering

def fmt_numbers(nums: list[dict]) -> str:
    return "; ".join(f"{n['label']} **{n['v']}**" for n in nums)


def cite(nums: list[dict]) -> str:
    out = []
    for n in nums:
        ref = f"`{n['file']}`" + (f" `{n['key']}`" if n.get("key") else "")
        if ref not in out:
            out.append(ref)
    return "<br>".join(out)


def cell(s) -> str:
    return " ".join(str(s).split()).replace("|", "\\|")


def render(board, ledger) -> str:
    L: list[str] = []
    L.append("# Component certainty board and decomposition ledger (v0)")
    L.append("")
    L.append("Generated by `certainty.py --markdown` from `board.yaml` and `ledger.yaml`. **Do not edit by "
             "hand**; edit the YAML and regenerate. `certainty.py --check` fails if this file is stale, if "
             "any number does not resolve to its cited file and key (or verbatim quote), or if any row lacks "
             "a next comparison.")
    L.append("")
    L.append("Levels: " + "; ".join(f"{k} {v}" for k, v in LEVELS.items()) + ". Kinds: [DATA] measured "
             "with a floor or control; [MODEL-CODED] coded by a model or rule with no human reference "
             "(descriptive only); [LIT] literature only; [SIM] synthetic only.")
    L.append("")
    meta = board.get("meta", {})
    for line in meta.get("read_first", []):
        L.append(f"- {line}")
    L.append("")

    rows = board["rows"]
    groups = []
    for r in rows:
        if r["group"] not in groups:
            groups.append(r["group"])
    L.append("## Summary")
    L.append("")
    L.append("| group | rows | " + " | ".join(f"L{k}" for k in LEVELS) + " |")
    L.append("|---|---:|" + "---:|" * len(LEVELS))
    for g in groups + ["all"]:
        rs = rows if g == "all" else [r for r in rows if r["group"] == g]
        cnt = [sum(1 for r in rs if r["level"] == k) for k in LEVELS]
        L.append(f"| {g} | {len(rs)} | " + " | ".join(str(c) for c in cnt) + " |")
    L.append("")
    pri = [r for r in rows if r.get("priority")]
    if pri:
        L.append("### Most decision-relevant and least certain")
        L.append("")
        for r in sorted(pri, key=lambda r: r["priority"]):
            L.append(f"{r['priority']}. **{r['component']}** (level {r['level']}): "
                     f"{cell(r.get('priority_reason', ''))} Next: {cell(r['next_comparison'])} "
                     f"Owner: {r['owner']}.")
        L.append("")

    L.append("## 1. Component certainty board")
    L.append("")
    for g in groups:
        L.append(f"### {g}")
        L.append("")
        L.append("| component | decision it informs | candidates | criterion | current best estimate | level | "
                 "kind | next comparison | owner | source |")
        L.append("|---|---|---|---|---|:-:|---|---|---|---|")
        for r in [r for r in rows if r["group"] == g]:
            est = r["estimate"]
            e = cell(est.get("summary", ""))
            if est.get("numbers"):
                e += "<br>" + cell(fmt_numbers(est["numbers"]))
            cands = "; ".join(r["candidates"]) if isinstance(r["candidates"], list) else r["candidates"]
            src = cite(est.get("numbers") or []) or cell(r.get("source", ""))
            L.append(f"| **{cell(r['component'])}** | {cell(r['decision'])} | {cell(cands)} | "
                     f"{cell(r['criterion'])} | {e} | {r['level']} | "
                     f"{', '.join('[' + k + ']' for k in r['evidence'])} | {cell(r['next_comparison'])} | "
                     f"{r['owner']} | {src} |")
        L.append("")

    L.append("## 2. Decomposition ledger")
    L.append("")
    for line in ledger.get("meta", {}).get("read_first", []):
        L.append(f"- {line}")
    L.append("")
    for t in ledger["trees"]:
        L.append(f"### {t['outcome']}")
        L.append("")
        L.append(f"Unit: {cell(t['unit'])}")
        L.append("")
        for nd, depth, _ in iter_nodes(t["nodes"]):
            share = nd.get("share") or {}
            txt = cell(share.get("text", "")) or "unmeasured"
            nums = share.get("numbers") or []
            tag = "**remainder** " if nd.get("remainder") else ""
            line = (f"{'  ' * depth}- {tag}**{cell(nd['name'])}**: {txt}"
                    + (f" ({cell(fmt_numbers(nums))})" if nums else "")
                    + f". Level {nd['level']}, {nd['status']}"
                    + (f" [{', '.join(nd['evidence'])}]" if nd.get("evidence") else "")
                    + f". Source: {cell(nd['source'])}. Next: {cell(nd['next_study'])}")
            L.append(line)
        L.append("")
    return "\n".join(L).rstrip() + "\n"


def sample(all_numbers, n, seed, out: Path):
    rng = random.Random(seed)
    picks = rng.sample(all_numbers, min(n, len(all_numbers)))
    recs = []
    for where, num in picks:
        path = ROOT / num["file"]
        rec = {"where": where, "label": num["label"], "printed": num["v"], "file": num["file"]}
        # independent re-read: plain json / plain text, no shared cache, no greedy resolver
        if path.suffix == ".json":
            obj = json.loads(path.read_text())
            raw = obj
            key = num["key"]
            # independent path walk: split on '.', join segments until a key matches
            segs, i = key.split("."), 0
            while i < len(segs):
                if isinstance(raw, list):
                    raw, i = raw[int(segs[i])], i + 1
                    continue
                for j in range(i + 1, len(segs) + 1):
                    if ".".join(segs[i:j]) in raw:
                        raw, i = raw[".".join(segs[i:j])], j
                        break
                else:
                    raw = None
                    break
            rec.update({"key": key, "raw": raw, "transform": num.get("transform")})
            p = parse_printed(num["v"])
            if isinstance(raw, (int, float)) and not isinstance(raw, bool) and p:
                x = (1 - raw) if num.get("transform") == "one_minus" else raw
                rec["recomputed"] = round_once(x * p[2], p[1])
                rec["match"] = abs(rec["recomputed"] - p[0]) < 1e-12
            else:
                rec["match"] = raw is not None and norm(str(raw)) == norm(num["v"])
        else:
            text = path.read_text()
            line = next((ln for ln in text.splitlines() if num["quote"] in ln), None)
            rec.update({"quote": num["quote"], "source_line": line.strip()[:400] if line else None})
            rec["match"] = line is not None and norm(num["v"]) in norm(num["quote"])
        recs.append(rec)
    out.parent.mkdir(parents=True, exist_ok=True)
    doc = {"what": "Sample check of printed numbers against their cited source files (independent re-read).",
           "seed": seed, "n": len(recs), "drawn_from": len(all_numbers),
           "matched": sum(1 for r in recs if r["match"]), "records": recs}
    out.write_text(json.dumps(doc, indent=1, ensure_ascii=False, default=str) + "\n")
    return doc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--sample", type=int)
    ap.add_argument("--seed", type=int, default=20261111)
    ap.add_argument("--out", default=str(HERE / "out" / "sample-check.json"))
    a = ap.parse_args()
    if not (a.check or a.markdown or a.sample):
        ap.error("give --check, --markdown or --sample N (running bare does nothing)")
    if not (BOARD.exists() and LEDGER.exists()):
        print("No certainty board is published yet (board.yaml and ledger.yaml are not in this repository); "
              "nothing to check or render.")
        return
    board, ledger = load()
    errs, nums = validate(board, ledger)
    if a.markdown:
        if errs:
            print("\n".join(errs))
            sys.exit(f"{len(errs)} error(s); CERTAINTY.md not written")
        MD.write_text(render(board, ledger))
        print(f"wrote {MD.relative_to(ROOT)} ({len(board['rows'])} rows, {len(nums)} numbers)")
    if a.sample:
        doc = sample(nums, a.sample, a.seed, Path(a.out))
        print(f"sample: {doc['matched']}/{doc['n']} matched; wrote {a.out}")
    if a.check:
        if MD.exists() and MD.read_text() != render(board, ledger):
            errs.append("CERTAINTY.md is stale: run certainty.py --markdown")
        elif not MD.exists():
            errs.append("CERTAINTY.md missing: run certainty.py --markdown")
        if errs:
            print("\n".join(errs))
            sys.exit(f"FAIL: {len(errs)} error(s)")
        lv = {k: sum(1 for r in board["rows"] if r["level"] == k) for k in LEVELS}
        print(f"OK: {len(board['rows'])} board rows, "
              f"{sum(1 for t in ledger['trees'] for _ in iter_nodes(t['nodes']))} ledger nodes, "
              f"{len(nums)} numbers resolved; rows by level {lv}")


if __name__ == "__main__":
    main()
