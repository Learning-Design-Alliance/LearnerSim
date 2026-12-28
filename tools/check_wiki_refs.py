#!/usr/bin/env python3
"""Report whether the figures the parameter files cite are reflected in learning-wiki. REPORT-ONLY for now.

The simulator points every sourced figure at a public learning-wiki record holding it, so anyone can read and
correct the source of a number (D0028). The reference field's form was adopted on 15 Dec 2026 (D0028's note) and
the first entries carry it; most are still `pending`, so this check reports and never fails, and CI runs it so the
count is visible on every push. Switching `--strict` on in CI is a later decision (a one-line change to the workflow,
recorded in a D-record).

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
    DOI, its full citation), and a DOI must be the record's `study` DOI. A record of a source with no DOI (a
    dissertation, a proceedings paper or report; its `study.doi` absent or null) is checked by citation instead: the
    entry's source must name the record's first author's surname and year.
A source model's fitted parameters (FSRS, ACT-R, BKT, iAFM, IRT) are documented in this repository, not in
learning-wiki (David, 25 Nov): such an entry carries `wiki: {simulator_doc: <path>[#<text>]}`, which must name an
existing file here (and, after `#`, text that file contains).

Derivations (the entry's number is computed from the record's unrounded value v, interval [lo, hi], SE se):
    none            v (or the named field)          ci95         [lo, hi]
    se_from_ci      (hi - lo) / (2 * 1.96)          half_width   (hi - lo) / 2
    range           [estimate_range.lower, .upper]  widen(w)     [lo - w, hi + w] if an interval, else [v - w, v + w]
    sign(+) / sign(-)  a one-sided band at 0 whose sign agrees with v (the entry's band must be [0, inf] / [-inf, 0])
    share(a, b)     the record's observations a and b: estimate(a) / estimate(b) (or the named `field` of each)
    ratio(a, b)     the same, for two estimates in one record
    difference(a, b)  estimate(a) - estimate(b), e.g. the change in an effect between two delays
  standardised differences of two arm means a and b in the record (a - b, so the sign is a's side), each named for the
  formula of the same name in model/ontology/check.py, which recomputes a claim's size from its computed_from:
    d_from_means_sd(a, b)      (m_a - m_b) / sqrt((sd_a^2 + sd_b^2) / 2), the two SDs weighted equally
    d_from_means_se(a, b, n)   the same with sd = se * sqrt(n), n a group (an argument: the entry states it)
    d_from_means_mse(a, b, c)  (m_a - m_b) / sqrt(MSE), the MSE read from observation c's printed statistic
  transforms, applied after the first step when `derivation` is a list (a list opening with one reads v first):
    negate          -x; the reference must say in `sign:` what the entry's sign means in LearnerSim's terms (the
                    record may print an effect unsigned, its direction in the arms or the interpretation)
    scale(k)        k * x, e.g. scale(0.01) for a record in percent and an entry as a proportion
    lower_bound     [x, inf]          upper_bound   [-inf, x]      (x rounded once, like any figure)
  e.g. `derivation: negate`, `derivation: [half_width, negate]`, `derivation: [ratio(a, b), scale(0.9), lower_bound]`.

Two reference kinds compare no single figure (each still resolves, and its DOI must be one the entry cites):
    {observation: ..., claim: ..., derived_in: <path>[#<text>]}   the figure is derived from the record's figures by a
        committed LearnerSim derivation, named by a file here (and, after `#`, text it contains), as `simulator_doc`;
        with a `derivation` as well, the figure is compared too
    [{observation: ..., pooled: true}, ...]   a pooled or judgement band, or a mechanism, drawing on several records:
        one reference per source the entry's own source note (or its latest band review) names; never a guess at which
        studies a band pools. A pooled reference may name the record alone (`<study-key>`) when the entry draws on a
        table or the study as a whole; a source with no record yet stays in the list as {pending: ingest, note: ...}
An entry with several figures names each by `entry`, a list element by its index (band.0, size.per_experiment.2).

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
    import constants_registry as CR
    out += [(f"model/{f}", c["name"], c) for f, entries in CR.by_file() for c in entries if c.get("role") == "sourced"]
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

    def cited_without_doi(self, ref: str, e: dict) -> bool:
        """A record of a source with no DOI (a dissertation, a proceedings paper, a report) is checked by its citation
        instead: True when the record states no study DOI (absent, or null: established that none exists) and the
        entry's source text names the record's first author's surname and its year."""
        st = (self.record(str(ref).partition("/")[0]) or {}).get("study") or {}
        cite = str(st.get("citation") or "")
        if dois(st.get("doi")) or not cite:
            return False
        m = re.match(r"\s*([^,(]+?),", cite)
        y = re.search(r"\((\d{4})[a-z]?\)", cite)
        if not m or not y:
            return False
        text = json.dumps({x: e.get(x) for x in e if x != "wiki"}, default=str, ensure_ascii=False)
        return m.group(1).strip() in text and y.group(1) in text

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
    precision matters writes the number as a string or names `precision:` on the reference. A YAML integer (5) has
    none."""
    if isinstance(x, int) and not isinstance(x, bool):
        return 0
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
        path = {"model/constants.yaml": "value", "model/constants-new.yaml": "value", "model/targets.yaml": "band",
                "model/ontology/claims.yaml": "size.value"}.get(f)
    x = e
    for part in (path or "").split("."):
        if not part:
            return None
        if isinstance(x, list) and part.isdigit():   # band.0, size.per_experiment.2: one figure of a list
            x = x[int(part)] if int(part) < len(x) else None
        else:
            x = x.get(part) if isinstance(x, dict) else None
    return x


def field(res: dict, name: str):
    if "." in name:
        a, b = name.split(".", 1)
        return (res.get(a) or {}).get(b)
    return res.get(name)


def steps(d) -> list[str]:
    """A derivation as its list of steps: a string is one step, a YAML list is several, applied in order."""
    if d is None:
        return ["none"]
    return [str(x).replace(" ", "") for x in (d if isinstance(d, list) else [d])] or ["none"]


TRANSFORM = re.compile(r"negate|scale\(([-+0-9.eE]+)\)|lower_bound|upper_bound")
MSE = re.compile(r"\bMS[Ee]\s*=\s*([0-9][0-9,]*\.?[0-9]*)")


def obs(wiki: "Wiki", ref: dict, oid: str) -> dict:
    key = str(ref["observation"]).partition("/")[0]
    res = wiki.result(f"{key}/{oid.strip()}")
    if res is None:
        raise ValueError(f"observations/{key}.yaml has no observation {oid.strip()}")
    return res


def source_step(wiki: "Wiki", ref: dict, res: dict, d: str):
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
    m = re.fullmatch(r"(share|ratio|difference)\(([^,]+),([^)]+)\)", d)
    if m:
        name = ref.get("field") or "estimate"
        a, b = field(obs(wiki, ref, m.group(2)), name), field(obs(wiki, ref, m.group(3)), name)
        if a is None or b is None or (b == 0 and m.group(1) != "difference"):
            raise ValueError(f"{d}: a {name} is missing or zero")
        return a - b if m.group(1) == "difference" else a / b
    # Standardised differences of two arm means in one record, each named for the formula model/ontology/check.py
    # recomputes a claim's size with (its computed_from rules of the same names): a minus b, so the sign is a's side.
    m = re.fullmatch(r"d_from_means_sd\(([^,]+),([^)]+)\)", d)
    if m:
        a, b = obs(wiki, ref, m.group(1)), obs(wiki, ref, m.group(2))
        if None in (a.get("estimate"), a.get("sd"), b.get("estimate"), b.get("sd")):
            raise ValueError(f"{d}: a mean or SD is missing")
        return (a["estimate"] - b["estimate"]) / ((a["sd"] ** 2 + b["sd"] ** 2) / 2) ** 0.5
    m = re.fullmatch(r"d_from_means_se\(([^,]+),([^,]+),([0-9]+)\)", d)
    if m:
        a, b, n = obs(wiki, ref, m.group(1)), obs(wiki, ref, m.group(2)), int(m.group(3))
        if None in (a.get("estimate"), a.get("standard_error"), b.get("estimate"), b.get("standard_error")):
            raise ValueError(f"{d}: a mean or SE is missing")
        sd = ((a["standard_error"] ** 2 * n + b["standard_error"] ** 2 * n) / 2) ** 0.5
        return (a["estimate"] - b["estimate"]) / sd
    m = re.fullmatch(r"d_from_means_mse\(([^,]+),([^,]+),([^)]+)\)", d)
    if m:
        a, b = obs(wiki, ref, m.group(1)), obs(wiki, ref, m.group(2))
        found = MSE.findall(str(obs(wiki, ref, m.group(3)).get("statistic") or ""))
        if len(found) != 1:
            raise ValueError(f"{d}: observation {m.group(3)} does not print exactly one MSE")
        if None in (a.get("estimate"), b.get("estimate")):
            raise ValueError(f"{d}: a mean is missing")
        return (a["estimate"] - b["estimate"]) / float(found[0].replace(",", "")) ** 0.5
    raise ValueError(f"unknown derivation {d}")


def transform(x, d: str):
    def each(f):
        return [None if v is None else f(v) for v in x] if isinstance(x, list) else (None if x is None else f(x))
    if d == "negate":
        return each(lambda v: -v)
    m = re.fullmatch(r"scale\(([-+0-9.eE]+)\)", d)
    if m:
        return each(lambda v: v * float(m.group(1)))
    if d in ("lower_bound", "upper_bound"):
        if isinstance(x, list) or x is None:
            raise ValueError(f"{d} takes one value, not {x}")
        return [x, float("inf")] if d == "lower_bound" else [float("-inf"), x]
    raise ValueError(f"unknown derivation {d}")


def expected(wiki: "Wiki", ref: dict, res: dict):
    """The entry's number(s) as the reference says they follow from the record; raises ValueError when they cannot.
    A derivation is one step or a list of steps: a first step that reads the record (none when the list opens with a
    transform), then transforms applied in order (negate, scale(k), lower_bound, upper_bound)."""
    st = steps(ref.get("derivation"))
    if TRANSFORM.fullmatch(st[0]):
        st = ["none"] + st
    x = source_step(wiki, ref, res, st[0])
    for d in st[1:]:
        if not TRANSFORM.fullmatch(d):
            raise ValueError(f"{d} reads the record and can only be the first step of a derivation")
        x = transform(x, d)
    return x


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


def doc_missing(spec) -> str | None:
    """None when `<path>[#<text>]` names a file in this repository that contains the text, else why not."""
    path, _, text = str(spec).partition("#")
    p = (ROOT / path).resolve()
    if ROOT.resolve() not in p.parents:
        return f"{path} is outside the repository"
    if not p.is_file():
        return f"{path} does not exist"
    if text and text not in p.read_text(encoding="utf-8", errors="replace"):
        return f"{path} does not contain '{text}'"
    return None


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
            if "simulator_doc" in r and f not in ("model/constants.yaml", "model/constants-new.yaml", "model/kt_mechanisms.yaml"):
                broken.append(f"{f} {k}: simulator_doc is for source-model parameters (constants, kt_mechanisms) only")
                continue
            if "simulator_doc" in r:
                state["simulator document"] += 1
                why = doc_missing(r["simulator_doc"])
                if why:
                    broken.append(f"{f} {k}: simulator_doc {why}")
                continue
            state["reference"] += 1
            if not r.get("observation"):
                broken.append(f"{f} {k}: a reference names no observation (and is not pending or a simulator_doc)")
                continue
            if "/" not in str(r["observation"]) and not r.get("pooled"):
                broken.append(f"{f} {k}: {r['observation']} names a record and no observation (only a pooled reference may)")
                continue
            kind = "pooled" if r.get("pooled") else "derived in" if r.get("derived_in") else None
            if r.get("pooled") and (r.get("derived_in") or r.get("derivation")):
                broken.append(f"{f} {k}: a pooled reference names no derivation or derived_in (it is not compared)")
                continue
            if r.get("derived_in"):
                why = doc_missing(r["derived_in"])
                if why:
                    broken.append(f"{f} {k}: derived_in {why}")
            if "negate" in steps(r.get("derivation")) and not str(r.get("sign") or "").strip():
                broken.append(f"{f} {k}: a negated reference states its sign convention in `sign:`")
            if kind:
                state[f"{kind} reference"] += 1
            compare = not r.get("pooled") and not (r.get("derived_in") and not r.get("derivation"))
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
                        if not wiki.cited_without_doi(r["observation"], e):
                            broken.append(f"{f} {k}: the record states no study DOI to check the entry's against, and "
                                          f"the entry's source does not name the record's first author and year")
                    elif own and not (own & sd):
                        broken.append(f"{f} {k}: DOI {sorted(own)} is not the record's study DOI {sorted(sd)}")
                    res = wiki.result(r["observation"]) if compare else None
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
    print("check_wiki_refs: REPORT-ONLY (D0028): --strict is not yet on in CI")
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
