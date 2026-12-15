#!/usr/bin/env python3
"""Report whether the figures the parameter files cite are reflected in learning-wiki. REPORT-ONLY for now.

The simulator points every sourced figure at a public learning-wiki record holding it, so anyone can read and
correct the source of a number (D0028). The reference field, `wiki:`, is not yet in the parameter files: its form is
still to be decided, and the wiki records it points at are still to be written. Until then this check reports and
never fails, and CI runs it so the count is visible on every push. When the field lands, `--strict` is switched on in
CI (a one-line change to the workflow, recorded in a D-record).

What it reads, per parameter file:

  model/constants.yaml              entries with role `sourced`
  model/targets.yaml and parts      entries whose source names a citation
  model/mechanisms.yaml             mechanisms whose text names a DOI
  model/kt_mechanisms.yaml          each knowledge-tracing model with a source (its fitted parameters are documented
                                    here, not in learning-wiki: such entries take `simulator_doc`)
  model/ontology/claims.yaml        every claim (the sizes the known-answer plants are built from)

For each such entry it reports whether the entry carries `wiki:`, and of what kind:

    wiki: {observation: <study-key>/<observation-id>, claim: <claim-slug>}   a reference
    wiki: {pending: ingest}         published, not yet in learning-wiki
    wiki: {pending: unpublished}    the source is a separate programme study (D0004)

Given a learning-wiki checkout (--wiki PATH, or the LEARNING_WIKI environment variable) it also:
  - resolves each reference: observations/<study-key>.yaml exists and holds the observation id, and the claim slug
    resolves through wiki-index.json (ids, aliases and moved ids);
  - counts, for entries with no reference yet, how many of the DOIs they name appear on a wiki claim page or as an
    observation record's study DOI (a DOI on a claim page is not evidence that the page carries the figure; it says
    only where a record could be written).
  - compares the figure: a reference may name the record's `field` (estimate, ci_lower, ci_upper, standard_error,
    estimate_range.lower / .upper; default estimate), a `derivation` (below) and the entry's own number by `entry`
    (default: constants `value`, targets `band`, claims `size.value`). The record's value is rounded once, to the
    entry's printed precision, and must equal the entry's number; signs are compared signed;
  - checks the citation beside the reference (redundancy, David 25 Nov): the entry keeps its own DOI (or, with no
    DOI, its full citation), and a DOI must be the record's `study` DOI.
A source model's fitted parameters (FSRS, ACT-R, BKT, iAFM, IRT) are documented in this repository, not in
learning-wiki (David, 25 Nov): such an entry carries `wiki: {simulator_doc: <path>[#<text>]}`, which must name an
existing file here (and, after `#`, text that file contains).

Derivations (the entry's number is computed from the record's unrounded value v, interval [lo, hi], SE se):
    none            v (or the named field)          ci95         [lo, hi]
    se_from_ci      (hi - lo) / (2 * 1.96)          half_width   (hi - lo) / 2
    range           [estimate_range.lower, .upper]  widen(w)     [lo - w, hi + w] if an interval, else [v - w, v + w]
    sign(+) / sign(-)  a one-sided band at 0 whose sign agrees with v (the entry's band must be [0, inf] / [-inf, 0])
    share(a, b)     the record's observations a and b: estimate(a) / estimate(b)
    ratio(a, b)     the same, for two estimates in one record

    python3 tools/check_wiki_refs.py                         # report; exit 0
    python3 tools/check_wiki_refs.py --wiki ../learning-wiki # also resolve against a checkout
    python3 tools/check_wiki_refs.py --strict                # exit 1 on a broken reference (off in CI until the field lands)

Standard library and PyYAML.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "model"
DOI = re.compile(r"10\.\d{4,9}/(?:\([^\s()]*\)|[^\s\"'<>()\]\[,;])+", re.I)
sys.path.insert(0, str(MODEL))


def dois(x) -> set[str]:
    return {d.rstrip(".:").lower() for d in DOI.findall(json.dumps(x, default=str))}


def sourced_entries() -> list[tuple[str, str, dict]]:
    out = []
    C = yaml.safe_load((MODEL / "constants.yaml").read_text(encoding="utf-8"))["entries"]
    out += [("model/constants.yaml", c["name"], c) for c in C if c.get("role") == "sourced"]
    import targets_files
    for e in targets_files.load(MODEL)["entries"]:
        cite = (e.get("source") or {}).get("citation")
        if cite and str(cite).strip().upper() not in ("NONE", "UNSPECIFIED"):
            out.append(("model/targets.yaml", e["key"], e))
    M = yaml.safe_load((MODEL / "mechanisms.yaml").read_text(encoding="utf-8"))["mechanisms"]
    out += [("model/mechanisms.yaml", m["id"], m) for m in M if dois(m)]
    K = (yaml.safe_load((MODEL / "kt_mechanisms.yaml").read_text(encoding="utf-8")) or {}).get("models") or {}
    out += [("model/kt_mechanisms.yaml", k, m) for k, m in K.items() if isinstance(m, dict) and m.get("source")]
    claims = yaml.safe_load((MODEL / "ontology" / "claims.yaml").read_text(encoding="utf-8"))["claims"]
    out += [("model/ontology/claims.yaml", c["id"], c) for c in claims]
    return out


class Wiki:
    def __init__(self, path: Path):
        self.path = path
        idx = json.loads((path / "wiki-index.json").read_text(encoding="utf-8"))
        self.claims = set((idx.get("resolve") or {}).get("claim", {}))
        self.moved = (idx.get("moved") or {}).get("claim", {})
        self._obs: dict[str, set | None] = {}
        self._claim_dois: set | None = None
        self._obs_dois: set | None = None

    def observation(self, ref: str) -> str | None:
        """None when the reference resolves, else why not."""
        key, _, oid = str(ref).partition("/")
        if key not in self._obs:
            p = self.path / "observations" / f"{key}.yaml"
            self._obs[key] = ({o.get("id") for o in (yaml.safe_load(p.read_text(encoding="utf-8")) or {})
                               .get("observations") or []} if p.exists() else None)
        ids = self._obs[key]
        if ids is None:
            return f"no observations/{key}.yaml"
        return None if (not oid or oid in ids) else f"observations/{key}.yaml has no observation {oid}"

    def record(self, key: str) -> dict | None:
        p = self.path / "observations" / f"{key}.yaml"
        return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}) if p.exists() else None

    def result(self, ref: str) -> dict | None:
        key, _, oid = str(ref).partition("/")
        rec = self.record(key) or {}
        for o in rec.get("observations") or []:
            if o.get("id") == oid:
                return o.get("result") or {}
        return None

    def study_dois(self, ref: str) -> set[str]:
        """The study's own DOI field, or failing that its citation; not every DOI the block mentions."""
        st = (self.record(str(ref).partition("/")[0]) or {}).get("study") or {}
        return dois(st.get("doi")) or dois(st.get("citation"))

    def claim(self, slug: str) -> str | None:
        return None if (slug in self.claims or slug in self.moved) else f"claim {slug} does not resolve"

    def doi_homes(self) -> tuple[set, set]:
        if self._claim_dois is None:
            self._claim_dois = set()
            for p in (self.path / "claims").glob("*.md"):
                self._claim_dois |= {d.rstrip(".:").lower() for d in DOI.findall(p.read_text(encoding="utf-8",
                                                                                            errors="replace"))}
            self._obs_dois = set()
            for p in (self.path / "observations").glob("*.yaml"):
                self._obs_dois |= dois(((yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("study") or {})
                                       .get("doi"))
        return self._claim_dois, self._obs_dois


def decimals(x) -> int:
    """Decimal places as printed. A string keeps its trailing zeros ("0.50" -> 2); a float cannot, so an entry whose
    precision matters writes the number as a string or names `precision:` on the reference."""
    t = repr(float(x)) if not isinstance(x, str) else x
    if "e" in t.lower():
        return 12
    return len(t.split(".")[1]) if "." in t else 0


def flat(x) -> list:
    if isinstance(x, dict) and "value" in x:
        x = x["value"]
    return [v for v in (x if isinstance(x, (list, tuple)) else [x])]


def entry_number(f: str, e: dict, path: str | None):
    if not path:
        path = {"model/constants.yaml": "value", "model/targets.yaml": "band",
                "model/ontology/claims.yaml": "size.value"}.get(f)
    x = e
    for part in (path or "").split("."):
        if not part:
            return None
        x = x.get(part) if isinstance(x, dict) else None
    return x


def field(res: dict, name: str):
    if "." in name:
        a, b = name.split(".", 1)
        return (res.get(a) or {}).get(b)
    return res.get(name)


def expected(wiki: "Wiki", ref: dict, res: dict):
    """The entry's number(s) as the reference says they follow from the record; raises ValueError when they cannot."""
    d = str(ref.get("derivation") or "none").replace(" ", "")
    v = field(res, ref.get("field") or "estimate")
    lo, hi = res.get("ci_lower"), res.get("ci_upper")
    if d == "none":
        return v
    if d == "ci95":
        return [lo, hi]
    if d == "se_from_ci":
        return (hi - lo) / (2 * 1.96)
    if d == "half_width":
        return (hi - lo) / 2
    if d == "range":
        r = res.get("estimate_range") or {}
        return [r.get("lower"), r.get("upper")]
    m = re.fullmatch(r"widen\(([-+0-9.eE]+)\)", d)
    if m:
        w = float(m.group(1))
        return [lo - w, hi + w] if lo is not None and hi is not None else [v - w, v + w]
    m = re.fullmatch(r"sign\(([+-])\)", d)
    if m:
        if v is None or v == 0 or (v > 0) != (m.group(1) == "+"):
            raise ValueError(f"the record's estimate {v} does not have sign {m.group(1)}")
        return [0.0, float("inf")] if m.group(1) == "+" else [float("-inf"), 0.0]
    m = re.fullmatch(r"(share|ratio)\(([^,]+),([^)]+)\)", d)
    if m:
        key = str(ref["observation"]).partition("/")[0]
        b = (wiki.result(f"{key}/{m.group(3)}") or {}).get("estimate")
        a = (wiki.result(f"{key}/{m.group(2)}") or {}).get("estimate")
        if a is None or b in (None, 0):
            raise ValueError(f"{d}: an estimate is missing or zero")
        return a / b
    raise ValueError(f"unknown derivation {d}")


def round_half_up(v: float, n: int) -> float:
    from decimal import Decimal, ROUND_HALF_UP
    return float(Decimal(repr(v)).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def same(entry, want, precision: int | None = None) -> bool:
    """Rounded once, to the entry's printed precision; signed; infinities compared as they are."""
    E, W = flat(entry), flat(want)
    if len(E) != len(W):
        return False
    for e, w in zip(E, W):
        if e is None or w is None:
            return False
        e_raw = e
        try:
            e, w2 = float(e), float(w)
        except (TypeError, ValueError):
            try:   # an expression the entry prints, such as "19 / 81"
                e, w2 = float(eval(str(e), {"__builtins__": {}})), float(w)
            except Exception:
                return False
        if e in (float("inf"), float("-inf")) or w2 in (float("inf"), float("-inf")):
            if e != w2:
                return False
            continue
        n = precision if precision is not None else decimals(e_raw)
        if round_half_up(w2, n) != round_half_up(e, n):
            return False
    return True


def refs(w) -> list[dict]:
    if w is None:
        return []
    return [r for r in (w if isinstance(w, list) else [w]) if isinstance(r, dict)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--wiki", default=os.environ.get("LEARNING_WIKI"))
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    wiki = Wiki(Path(a.wiki)) if a.wiki else None
    ents = sourced_entries()
    state, broken, mismatched, per_file = Counter(), [], [], Counter()
    unref_dois = set()
    for f, k, e in ents:
        per_file[f] += 1
        rs = refs(e.get("wiki"))
        if not rs:
            state["no reference"] += 1
            unref_dois |= dois(e)
            continue
        for r in rs:
            if "pending" in r and r["pending"] not in ("ingest", "unpublished"):
                broken.append(f"{f} {k}: pending must be ingest or unpublished, not {r['pending']!r}")
                continue
            if "pending" in r:
                state[f"pending: {r['pending']}"] += 1
                continue
            if "simulator_doc" in r and f not in ("model/constants.yaml", "model/kt_mechanisms.yaml"):
                broken.append(f"{f} {k}: simulator_doc is for source-model parameters (constants, kt_mechanisms) only")
                continue
            if "simulator_doc" in r:
                state["simulator document"] += 1
                path, _, text = str(r["simulator_doc"]).partition("#")
                p = (ROOT / path).resolve()
                if ROOT.resolve() not in p.parents:
                    broken.append(f"{f} {k}: simulator_doc {path} is outside the repository")
                elif not p.is_file():
                    broken.append(f"{f} {k}: simulator_doc {path} does not exist")
                elif text and text not in p.read_text(encoding="utf-8", errors="replace"):
                    broken.append(f"{f} {k}: {path} does not contain '{text}'")
                continue
            state["reference"] += 1
            if not r.get("observation"):
                broken.append(f"{f} {k}: a reference names no observation (and is not pending or a simulator_doc)")
                continue
            own = dois({x: e.get(x) for x in e if x != "wiki"})
            cite = json.dumps(e.get("source") or e.get("sources") or {}, default=str)
            if not own and not re.search(r"\(\d{4}[a-z]?\)", cite):
                broken.append(f"{f} {k}: no DOI or full citation beside the reference (citations are kept for redundancy)")
            if wiki:
                whys = [wiki.observation(r["observation"]) if r.get("observation") else None,
                        wiki.claim(r["claim"]) if r.get("claim") else None]
                for why in filter(None, whys):
                    broken.append(f"{f} {k}: {why}")
                if r.get("observation") and not whys[0]:
                    sd = wiki.study_dois(r["observation"])
                    if own and not sd:
                        broken.append(f"{f} {k}: the record states no study DOI to check the entry's against")
                    elif own and not (own & sd):
                        broken.append(f"{f} {k}: DOI {sorted(own)} is not the record's study DOI {sorted(sd)}")
                    res = wiki.result(r["observation"])
                    num = entry_number(f, e, r.get("entry"))
                    if res is not None and num is None:
                        mismatched.append(f"{f} {k}: the entry has no number at {r.get('entry') or 'its default field'}")
                    if res is not None and num is not None:
                        try:
                            want = expected(wiki, r, res)
                            if same(num, want, r.get("precision")):
                                state["figure matches"] += 1
                            else:
                                mismatched.append(f"{f} {k}: entry {num} against the record's {want}")
                        except (ValueError, TypeError) as x:
                            mismatched.append(f"{f} {k}: {x}")
    print("check_wiki_refs: REPORT-ONLY (D0028): the `wiki:` reference field is not yet in the parameter files")
    print(f"  sourced entries: {len(ents)} ({', '.join(f'{f} {n}' for f, n in per_file.items())})")
    print("  " + ", ".join(f"{s} {n}" for s, n in sorted(state.items())))
    if wiki:
        cd, od = wiki.doi_homes()
        print(f"  DOIs named by entries with no reference: {len(unref_dois)}; on a wiki claim page "
              f"{len(unref_dois & cd)}, as an observation record's study DOI {len(unref_dois & od)}, "
              f"on neither {len(unref_dois - cd - od)}")
        print(f"  figures that do not match their record: {len(mismatched)}")
        for b in mismatched:
            print(f"    {b}")
    else:
        print("  (no learning-wiki checkout given: --wiki PATH or LEARNING_WIKI; references not resolved)")
    print(f"  broken references (unresolved, missing citation, wrong DOI, missing simulator document): {len(broken)}")
    for b in broken:
        print(f"    {b}")
    return 1 if (a.strict and (broken or mismatched)) else 0


if __name__ == "__main__":
    sys.exit(main())
