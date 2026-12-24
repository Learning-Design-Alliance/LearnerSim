"""
Ontology checker (ontology/ONTOLOGY.md): validates claims.yaml and principles.yaml, recomputes every number claims.yaml
says it computed from printed values, and compares, READ ONLY, the sizes the simulator uses with the claims they rest
on. No simulation, no corpus, no file outside ontology/out/ is written.

WHAT IT CHECKS
  shape        every claim has id (unique slug), status (checked | not-checked), source {key, citation, doi, design},
               X {variable, index, reference, direction, effect (optional), moderator}, C {population, age, task, setting}, G {outcome, horizon},
               size {type in size_types, value}, location, primary_check, used_by. A checked claim's primary_check has
               by, at (a date) and a location; `not established`, `unreported` and `not recorded` are legal values
               elsewhere and are counted, never filled in. X.direction starts with +, - or 0, or is `not applicable`.
               X.effect is `main` (assumed when absent) or `interaction`; an interaction names its X.moderator, and
               only an interaction has one. A known answer's expectation is one _sign_ok can compare. A DOI has the 10.x/... form, or is `none` with a `doi_basis`. No TODO anywhere.
  arithmetic   every size.computed_from is recomputed (se from a 95% CI, d from means and SEs at n a group, d from
               means and SDs, d from means and an MSE, the SE of d, ratios, a mean ratio; per-stage ds from means and
               SDs, the mean of stage ds, a stage d minus the mean of others, the SE of a difference) and must match
               the stated value to the precision it is printed at. A mismatch is an error. A known-answer used_by entry
               with `size_source: claim` / `spread_source: claim` must print the claim's value (unrounded: recomputed;
               else stated) to its own precision, oriented as the contrast.
  code         for each used_by entry:
               known-answer   diag/known_answers.py PUBLISHED / PUBLISHED_SENS / PUBLISHED_A0 (size, spread, widening,
                              the first author named in the basis) and CONTRASTS (expectation, band, check); the
                              expectation is also compared with the claim's own direction. The module is imported, not
                              edited: importing it runs no job (PUBLISHED_A0 is what joint_fit.py reads, by its own rule).
               constant       a top-level literal in the named file, read by ast (known_answers.py's by attribute);
               rival          the id exists in rival_audit.yaml; that file is not in the public repository, and
                              without it these ids are listed in the notes as not compared;
               candidate-known-answer  whether SPECS has the design yet.
               Coverage: every PUBLISHED key and every CONTRASTS id is named by some claim.
               Differences with the code are REPORTED, not errors; --strict makes them fail, except entries naming
               PUBLISHED_A0 (joint_fit.py's registered record, exempt by name). Since fix-queue row 175 (17 Nov)
               known_answers.py builds PUBLISHED and PUBLISHED_SENS from this file (published_tables() below), so
               --strict guards that link: the tables it imports must equal the ones built here, entry by entry.
               Kind `context` (a checked estimate that bears on a known answer without setting it) is not compared.
  principles   rests_on, qualified_by and side-effect claims exist; table_id is in principles/principles.yaml (v0); a principle none of whose rests_on claims is checked must be
               labelled a hypothesis; no status or qualification calls a claim unchecked when every claim it names is checked; certainty is `not yet computed` until the ensemble computes it.

    python3 ontology/check.py            # report -> ontology/out/check.json; exit 1 on a shape or arithmetic error
    python3 ontology/check.py --strict   # also exit 1 on any difference with the code
"""
from __future__ import annotations

import argparse
import ast
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
WM = HERE.parent
CLAIMS = HERE / "claims.yaml"
PRINCIPLES = HERE / "principles.yaml"
OUT = HERE / "out" / "check.json"
KA_FILE = "diag/known_answers.py"
TOL_SIZE, TOL_SPREAD = 0.01, 0.02
Z = 1.959963984540054
DIRECTION = re.compile(r"[+\-0]($|[\s(])|not applicable$")  # the leading sign, then nothing or words that qualify it
EFFECTS = ("main", "interaction")
EXPECTATIONS = ("+", "-", "null", "-or0")  # the ones _sign_ok compares with a direction
STALE = re.compile(r"unchecked|not checked|not yet read")
EMPTY = ("not established", "unreported", "not recorded")


def _blank(v) -> bool:
    return v is None or (isinstance(v, str) and not v.strip())


def _todo(obj, path="") -> list:
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            out += _todo(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out += _todo(v, f"{path}[{i}]")
    elif isinstance(obj, str) and "TODO" in obj:
        out.append(path)
    return out


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _close(a, b, tol):
    if _num(a) and _num(b):
        return abs(a - b) <= tol
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a) == set(b) and all(_close(a[k], b[k], tol) for k in a)
    return a == b


def _tol_for(stated) -> float:
    """Half a unit in the last printed place of the stated value (.064 -> .0005), at least 1e-9."""
    if not _num(stated):
        return 1e-9
    s = repr(float(stated))
    dec = len(s.split(".")[1]) if "." in s and "e" not in s else 6
    return 0.5 * 10 ** (-dec) + 1e-9


# ------------------------------------------------------------------------------------------------ arithmetic
def _d_means_se(m1, se1, m2, se2, n):
    sd = math.sqrt(((se1 ** 2) * n + (se2 ** 2) * n) / 2)
    d = (m1 - m2) / sd
    return d, math.sqrt(2 / n + d ** 2 / (4 * n))


def recompute(c) -> list:
    """(field, stated, computed) for every computed_from entry of a claim."""
    s, cf, out = c["size"], c["size"].get("computed_from") or {}, []
    for rule, a in cf.items():
        if rule == "se_from_ci":
            out.append(("size.se", s.get("se"), (a[1] - a[0]) / (2 * Z)))
        elif rule == "d_from_means_se":
            d, se = _d_means_se(a["m1"], a["se1"], a["m2"], a["se2"], a["n"])
            out += [("size.value", s.get("value"), d), ("size.se", s.get("se"), se)]
        elif rule == "d_from_means_sd":
            d = (a["m1"] - a["m2"]) / math.sqrt((a["sd1"] ** 2 + a["sd2"] ** 2) / 2)
            out.append(("size.between_groups_d", s.get("between_groups_d"), d))
        elif rule == "d_from_means_mse":
            out.append(("size.value", s.get("value"), (a["m1"] - a["m2"]) / math.sqrt(a["mse"])))
        elif rule == "se_of_d":
            out.append(("size.se", s.get("se"), math.sqrt(2 / a["n"] + a["d"] ** 2 / (4 * a["n"]))))
        elif rule == "ratio":
            out.append(("size.value", s.get("value"), a[0] / a[1]))
        elif rule == "ratios":
            out.append(("size.value", s.get("value"), [x / y for x, y in a]))
        elif rule == "mean_ratio":
            r = [x / y for x, y in a]
            out += [("size.value", s.get("value"), sum(r) / len(r)), ("size.per_experiment", s.get("per_experiment"), r)]
        elif rule == "ds_from_means_sd":  # {stage: {m1, sd1, m2, sd2}} -> size.by_stage
            for k, v in _stage_ds(a).items():
                out.append((f"size.by_stage.{k}", (s.get("by_stage") or {}).get(k), v))
        elif rule == "mean_of_stages":  # [stage, ...] of ds_from_means_sd -> size.value
            ds = _stage_ds(cf["ds_from_means_sd"])
            out.append(("size.value", s.get("value"), sum(ds[k] for k in a) / len(a)))
        elif rule == "stage_minus_mean":  # {stage, minus_mean_of: [stage, ...]} -> size.value
            ds = _stage_ds(cf["ds_from_means_sd"])
            out.append(("size.value", s.get("value"), ds[a["stage"]] - sum(ds[k] for k in a["minus_mean_of"]) / len(a["minus_mean_of"])))
        elif rule == "se_of_difference":  # [se1, se2] -> size.se (the two treated as independent)
            out.append(("size.se", s.get("se"), math.sqrt(a[0] ** 2 + a[1] ** 2)))
        else:
            out.append((f"computed_from.{rule}", "unknown rule", None))
    return out


def _stage_ds(a) -> dict:
    return {k: (v["m1"] - v["m2"]) / math.sqrt((v["sd1"] ** 2 + v["sd2"] ** 2) / 2) for k, v in a.items()}


def computed(c) -> dict:
    """The claim's size fields at full precision: recomputed from computed_from where a rule gives them, else as stated."""
    out = {"size.value": c["size"].get("value"), "size.se": c["size"].get("se")}
    for field, _, got in recompute(c):
        if got is not None and field in out:
            out[field] = got
    return out


def _oriented(v, like):
    return -v if _num(v) and _num(like) and (v < 0) != (like < 0) and v != 0 else v


def ka_entry(c, u) -> tuple:
    """(size, spread, widening, basis) of a known-answer used_by entry, at full precision where it says *_source: claim."""
    cv = computed(c)
    size = _oriented(cv["size.value"], u["size"]) if u.get("size_source") == "claim" else u["size"]
    spread = cv["size.se"] if u.get("spread_source") == "claim" else u["spread"]
    if u.get("tau2") is not None:  # a between-study variance, added in quadrature (B5's maths tau^2, row 230 (c))
        spread = (float(spread) ** 2 + float(u["tau2"])) ** 0.5
    return float(size), float(spread), float(u["widening"]), u["basis"]


def published_tables(Y=None) -> dict:
    """{table: {contrast: (size, spread, widening, basis)}} for PUBLISHED and PUBLISHED_SENS, from claims.yaml: what
    diag/known_answers.py imports (fix-queue row 175). A contrast named twice in one table is an error."""
    Y = Y if Y is not None else yaml.safe_load(CLAIMS.read_text())
    out = {"PUBLISHED": {}, "PUBLISHED_SENS": {}}
    for c in Y["claims"]:
        for u in c.get("used_by") or []:
            if u.get("kind") == "known-answer" and u.get("table") in out:
                assert u["ref"] not in out[u["table"]], f"{u['table']} {u['ref']} named by two claims"
                out[u["table"]][u["ref"]] = ka_entry(c, u)
    return out


def check_used_printed(c) -> list:
    """A *_source: claim entry must print the claim's full-precision value to its own precision."""
    errs = []
    for u in c.get("used_by") or []:
        if u.get("kind") != "known-answer" or u.get("table") not in ("PUBLISHED", "PUBLISHED_SENS"):
            continue
        for k in ("size", "spread", "widening", "basis"):
            if k not in u:
                errs.append(f"{c['id']}: used_by {u['table']} {u['ref']} has no {k}")
        if errs:
            continue
        size, spread, _, _ = ka_entry(c, u)
        if u.get("size_source") == "claim" and not abs(u["size"] - size) <= _tol_for(u["size"]):
            errs.append(f"{c['id']}: used_by {u['ref']} prints size {u['size']}, the claim gives {size}")
        if u.get("spread_source") == "claim" and not abs(u["spread"] - spread) <= _tol_for(u["spread"]):
            errs.append(f"{c['id']}: used_by {u['ref']} prints spread {u['spread']}, the claim gives {spread}")
    return errs


def check_arithmetic(c) -> list:
    errs = []
    for field, stated, got in recompute(c):
        if got is None:
            errs.append(f"{c['id']}: unknown computed_from rule ({field})")
            continue
        if isinstance(got, list):
            ok = isinstance(stated, list) and len(stated) == len(got) and all(
                abs(x - y) <= _tol_for(x) for x, y in zip(stated, got))
        else:
            ok = _num(stated) and abs(stated - got) <= _tol_for(stated)
        if not ok:
            errs.append(f"{c['id']}: {field} states {stated}, the printed inputs give {got}")
    return errs


# ------------------------------------------------------------------------------------------------ shape
def check_shape(Y) -> tuple[list, dict]:
    errs, counts = [], {"not_established_fields": 0, "vague_locations": []}
    types = set(Y.get("size_types") or {})
    seen = set()
    for c in Y["claims"]:
        cid = c.get("id", "?")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(cid)):
            errs.append(f"{cid}: id is not a slug")
        if cid in seen:
            errs.append(f"{cid}: duplicate id")
        seen.add(cid)
        for k in ("status", "source", "X", "C", "G", "size", "location", "primary_check", "used_by"):
            if k not in c:
                errs.append(f"{cid}: missing {k}")
        if errs and errs[-1].startswith(f"{cid}: missing"):
            continue
        if c["status"] not in ("checked", "not-checked"):
            errs.append(f"{cid}: status {c['status']!r}")
        for blk, keys in (("source", ("key", "citation", "doi", "design")), ("X", ("variable", "index", "reference", "direction")),
                          ("C", ("population", "age", "task", "setting")), ("G", ("outcome", "horizon"))):
            for k in keys:
                if _blank((c[blk] or {}).get(k)):
                    errs.append(f"{cid}: {blk}.{k} empty (write `not established` or `unreported`)")
        x = c["X"] or {}
        if not _blank(x.get("direction")) and not DIRECTION.match(str(x["direction"])):
            errs.append(f"{cid}: X.direction {x['direction']!r} does not start with +, - or 0 (or say `not applicable`)")
        effect = x.get("effect", "main")
        if effect not in EFFECTS:
            errs.append(f"{cid}: X.effect {effect!r} is not one of {', '.join(EFFECTS)}")
        if effect == "interaction" and _blank(x.get("moderator")):
            errs.append(f"{cid}: X.effect is interaction, but no X.moderator is named")
        if effect != "interaction" and "moderator" in x:
            errs.append(f"{cid}: X.moderator is named, but X.effect is not interaction")
        for u in c["used_by"] if isinstance(c["used_by"], list) else []:
            if "expectation" in u and u["expectation"] not in EXPECTATIONS:
                errs.append(f"{cid}: used_by {u.get('ref')} expectation {u['expectation']!r} is not one of {', '.join(EXPECTATIONS)}")
        doi = str(c["source"].get("doi", ""))
        if doi == "none" and not _blank(c["source"].get("doi_basis")):
            pass  # a source with no DOI says why (doi_basis), e.g. a journal that assigns none
        elif not re.fullmatch(r"10\.\d{4,9}/\S+", doi):
            errs.append(f"{cid}: DOI {doi!r} malformed")
        if c["size"].get("type") not in types:
            errs.append(f"{cid}: size.type {c['size'].get('type')!r} not in size_types")
        if "value" not in c["size"]:
            errs.append(f"{cid}: size.value missing (write `not established`)")
        pc = c["primary_check"] or {}
        if c["status"] == "checked":
            for k in ("by", "at", "location"):
                if _blank(pc.get(k)):
                    errs.append(f"{cid}: checked, but primary_check.{k} is empty")
            if not isinstance(pc.get("at"), dt.date):
                errs.append(f"{cid}: primary_check.at is not a date")
            if str(pc.get("by", "")).startswith("human:"):
                errs.append(f"{cid}: primary_check.by is a human id: an agent's check is machine-confirmed; only David writes verified")
            loc = str(pc.get("location", ""))
            if any(e in loc for e in EMPTY) or any(e in str(c["location"]) for e in EMPTY):
                counts["vague_locations"].append(cid)
        elif pc.get("status") != "not-checked":
            errs.append(f"{cid}: not-checked claim must say primary_check.status: not-checked")
        if not isinstance(c["used_by"], list):
            errs.append(f"{cid}: used_by is not a list")
        for p in _todo(c):
            errs.append(f"{cid}: TODO at {p}")
        counts["not_established_fields"] += json.dumps(c, default=str).count("not established")
    return errs, counts


# ------------------------------------------------------------------------------------------------ the code (read only)
def load_ka():
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(WM / "diag"))
    try:
        import known_answers as K  # noqa: E402  (import only: no job runs at import)
    finally:
        sys.path.remove(str(WM / "diag"))
    return K


def literal(file: str, name: str):
    tree = ast.parse((WM / file).read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            try:
                return ast.literal_eval(node.value), True
            except ValueError:
                return ast.unparse(node.value), False
    return None, False


def _norm(v):
    if isinstance(v, tuple):
        return [_norm(x) for x in v]
    if isinstance(v, list):
        return [_norm(x) for x in v]
    if isinstance(v, dict):
        return {k: _norm(x) for k, x in v.items()}
    return v


def _sign_ok(expectation, direction) -> bool:
    d = str(direction).strip()
    return {"+": d.startswith("+"), "-": d.startswith("-"), "null": d == "0", "-or0": d in ("-", "0") or d.startswith("-")}.get(
        expectation, True)


def check_code(Y) -> tuple[list, list, dict]:
    K = load_ka()
    contrasts = {c[0]: c for c in K.CONTRASTS}
    tables = {"PUBLISHED": K.PUBLISHED, "PUBLISHED_SENS": K.PUBLISHED_SENS, "PUBLISHED_A0": K.PUBLISHED_A0}
    audit = WM / "rival_audit.yaml"  # kept privately: None here means the ids cannot be compared, which the notes say
    rivals = {r["id"] for r in yaml.safe_load(audit.read_text())["rivals"]} if audit.exists() else None
    ka_src = (WM / KA_FILE).read_text()
    diffs, notes, named = [], [], {"PUBLISHED": set(), "CONTRASTS": set()}

    def diff(c, u, what, code, claim, kind):
        diffs.append({"claim": c["id"], "used_by": f"{u.get('table') or u.get('file')} {u.get('ref') or u.get('name')}",
                      "field": what, "code": code, "claims_yaml": claim, "kind": kind})

    for c in Y["claims"]:
        first_author = re.split(r"[ ,&]", c["source"]["citation"])[0]
        for u in c["used_by"]:
            k = u.get("kind")
            if k == "known-answer":
                ref, tab = u["ref"], u.get("table")
                if tab in tables:
                    if tab == "PUBLISHED":
                        named["PUBLISHED"].add(ref)
                    if ref not in tables[tab]:
                        diff(c, u, "entry", "absent", "present", "missing in code")
                        continue
                    g0, sp, wd, basis = tables[tab][ref]
                    reg = " (PUBLISHED_A0 is joint_fit.py's registered value: expected to differ)" if tab == "PUBLISHED_A0" else ""
                    if _num(u.get("size")) and not _close(g0, u["size"], TOL_SIZE):
                        diff(c, u, "size", round(g0, 4), u["size"], "size" + reg)
                    if _num(u.get("size")) and _num(c["size"].get("value")) and tab == "PUBLISHED" and \
                            not _close(abs(u["size"]), abs(c["size"]["value"]), TOL_SIZE):
                        diff(c, u, "size (used vs claim)", u["size"], c["size"]["value"], "internal")
                    want_sp = ((u["spread"] ** 2 + float(u["tau2"])) ** 0.5 if _num(u.get("spread")) and u.get("tau2") is not None
                               else u.get("spread"))  # a tau2 entry's spread is sqrt(spread^2 + tau2) in the code
                    if _num(u.get("spread")) and not _close(sp, want_sp, TOL_SPREAD):
                        diff(c, u, "spread", round(sp, 4), u["spread"], "spread" + reg)
                    se = c["size"].get("se")
                    if tab != "PUBLISHED_A0" and _num(se) and not _close(sp, se, TOL_SPREAD) and \
                            not (_num(u.get("spread")) and _close(u["spread"], se, TOL_SPREAD)):
                        diff(c, u, "spread vs the primary's SE", round(sp, 4), round(se, 4),
                             f"spread is a judgement ({u.get('spread_basis', 'basis not given')})")
                    if _num(u.get("widening")) and not _close(wd, u["widening"], 1e-9):
                        diff(c, u, "widening", wd, u["widening"], "widening" + reg)
                    names = [first_author] + ([c["source"]["short"]] if c["source"].get("short") else [])
                    if not any(nm.lower() in basis.lower() for nm in names):
                        diff(c, u, "basis names the source", basis[:80], first_author, "source")
                    if c["source"]["doi"] not in ka_src:
                        notes.append(f"{c['id']}: DOI {c['source']['doi']} not named in {KA_FILE}")
                if ref in contrasts or tab == "CONTRASTS":
                    if ref not in contrasts:
                        diff(c, u, "contrast", "absent", ref, "missing in code")
                        continue
                    named["CONTRASTS"].add(ref)
                    _, _, _, _, chk, _, exp, band = contrasts[ref]
                    if "expectation" in u and u["expectation"] != exp:
                        diff(c, u, "expectation", exp, u["expectation"], "sign")
                    if "check" in u and u["check"] != chk:
                        diff(c, u, "check", chk, u["check"], "check")
                    if "band" in u and (band is None or not _close(list(band), u["band"], 1e-9)):
                        diff(c, u, "band", band, u["band"], "band")
                    if c["status"] == "checked" and not _sign_ok(exp, c["X"]["direction"]):
                        diff(c, u, "expectation vs the checked claim's direction", exp, c["X"]["direction"],
                             "sign (the expectation rests on another source)")
            elif k == "constant":
                if u["file"] == KA_FILE:
                    got, ok = getattr(K, u["name"], None), True
                else:
                    got, ok = literal(u["file"], u["name"])
                if got is None:
                    diff(c, u, "constant", "absent", u["value"], "missing in code")
                elif not ok:
                    notes.append(f"{c['id']}: {u['file']} {u['name']} is not a literal ({got}); not compared")
                else:
                    got = _norm(got)
                    want = u["value"]
                    if isinstance(got, dict) and isinstance(want, dict) and set(want) < set(got):
                        extra = sorted(set(got) - set(want))
                        notes.append(f"{c['id']}: {u['file']} {u['name']} also holds {extra}: not from the paper (see note)")
                        got = {k2: got[k2] for k2 in want}
                    if not _close(got, want, 1e-9):
                        diff(c, u, "constant", got, want, "constant")
                if c["status"] != "checked":
                    diffs.append({"claim": c["id"], "used_by": f"{u['file']} {u['name']}", "field": "source",
                                  "code": "in use", "claims_yaml": "primary not checked", "kind": "unchecked source"})
            elif k == "rival":
                if rivals is None:
                    notes.append(f"{c['id']}: rival {u['ref']} NOT COMPARED (rival_audit.yaml is not in this repository)")
                elif u["ref"] not in rivals:
                    diff(c, u, "rival id", "absent from rival_audit.yaml", u["ref"], "missing in code")
            elif k == "candidate-known-answer":
                base = u["ref"].split("-")[0]
                notes.append(f"{c['id']}: candidate known answer {u['ref']} (row {u.get('row')}): "
                             + ("in SPECS" if base in K.SPECS else "not in SPECS yet"))
            if k == "known-answer" and c["status"] != "checked" and u.get("table") != "PUBLISHED_A0":
                diffs.append({"claim": c["id"], "used_by": f"{u.get('table')} {u['ref']}", "field": "source",
                              "code": "in use", "claims_yaml": "primary not checked", "kind": "unchecked source"})
    built = published_tables(Y)
    for tab in ("PUBLISHED", "PUBLISHED_SENS"):
        code = getattr(K, tab)
        for key in sorted(set(code) | set(built[tab])):
            a, b = code.get(key), built[tab].get(key)
            if a is None or b is None or tuple(a) != tuple(b):
                diffs.append({"claim": None, "used_by": f"{tab} {key}", "field": "link (known_answers.py vs claims.yaml)",
                              "code": a and list(a[:3]), "claims_yaml": b and list(b[:3]), "kind": "link"})
    for key, v in K.PUBLISHED_A0.items():
        if not _close(v[0], K.PUBLISHED[key][0], TOL_SIZE) and not any(
                u.get("table") == "PUBLISHED_A0" and u.get("ref") == key for c in Y["claims"] for u in c["used_by"]):
            notes.append(f"PUBLISHED_A0 {key} = {v[0]} (spread {v[1]}): registered by joint_fit.py's Amendment 2; "
                         "no checked claim supports it (PUBLISHED carries the primary's value)")
    for key in K.PUBLISHED:
        if key not in named["PUBLISHED"]:
            diffs.append({"claim": None, "used_by": f"PUBLISHED {key}", "field": "coverage", "code": "present",
                          "claims_yaml": "no claim names it", "kind": "coverage"})
    for cid in contrasts:
        if cid not in named["CONTRASTS"] and cid not in named["PUBLISHED"]:
            diffs.append({"claim": None, "used_by": f"CONTRASTS {cid}", "field": "coverage", "code": "present",
                          "claims_yaml": "no claim names it", "kind": "coverage"})
    return diffs, notes, {"published": sorted(K.PUBLISHED), "contrasts": sorted(contrasts)}


# ------------------------------------------------------------------------------------------------ principles
def check_principles(Y) -> list:
    if not PRINCIPLES.exists():
        return []
    P = yaml.safe_load(PRINCIPLES.read_text())
    status = {c["id"]: c["status"] for c in Y["claims"]}
    v0 = {p["id"] for p in yaml.safe_load((WM / "principles" / "principles.yaml").read_text())["principles"]}
    errs = []
    for p in P["principles"]:
        pid = p.get("id", "?")
        for k in ("X", "C", "G", "rests_on", "side_effects", "certainty", "standing"):
            if k not in p:
                errs.append(f"principle {pid}: missing {k}")
        if p.get("table_id") is not None and p["table_id"] not in v0:
            errs.append(f"principle {pid}: table_id {p['table_id']} is not in principles/principles.yaml")
        for cid in p.get("rests_on", []) + p.get("qualified_by", []):
            if cid not in status:
                errs.append(f"principle {pid}: rests_on {cid} is not a claim")
        for s in p.get("side_effects", []):
            for cid in s.get("claims", []):
                if cid not in status:
                    errs.append(f"principle {pid}: side effect claim {cid} is not a claim")
            if s.get("claims") and all(status.get(c) == "checked" for c in s["claims"]) and STALE.search(str(s.get("status"))):
                errs.append(f"principle {pid}: side effect status {s['status']!r}, but every claim it names is checked")
        cited = p.get("rests_on", []) + p.get("qualified_by", [])
        if all(status.get(c) == "checked" for c in cited) and STALE.search(str(p.get("qualification"))):
            errs.append(f"principle {pid}: the qualification calls a source unchecked, but every claim it names is checked")
        checked = [c for c in p.get("rests_on", []) if status.get(c) == "checked"]
        if not checked and p.get("standing") != "hypothesis":
            errs.append(f"principle {pid}: no checked claim for its G, so standing must be `hypothesis`")
        if checked and p.get("standing") == "hypothesis":
            errs.append(f"principle {pid}: rests on checked claims {checked} but is labelled a hypothesis")
        if str(p.get("certainty", {}).get("sign_holds")) != "not yet computed":
            errs.append(f"principle {pid}: certainty.sign_holds must be `not yet computed` until the ensemble computes it")
        for t in _todo(p):
            errs.append(f"principle {pid}: TODO at {t}")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    Y = yaml.safe_load(CLAIMS.read_text())
    shape, counts = check_shape(Y)
    arith = [e for c in Y["claims"] for e in check_arithmetic(c) + check_used_printed(c)] if not shape else []
    princ = check_principles(Y)
    diffs, notes, cov = check_code(Y) if not shape else ([], [], {})
    n = len(Y["claims"])
    nchk = sum(c["status"] == "checked" for c in Y["claims"])
    out = {"claims": n, "checked": nchk, "not_checked": n - nchk, "sources": len({c["source"]["key"] for c in Y["claims"]}),
           "shape_errors": shape, "arithmetic_errors": arith, "principle_errors": princ,
           "differences_with_code": diffs, "notes": notes, "counts": counts, "code_keys": cov,
           "exempt_by_name": [d for d in diffs if d["used_by"].startswith("PUBLISHED_A0")],
           "label": "read-only comparison; known_answers.py builds PUBLISHED from claims.yaml (fix-queue row 175)"}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(f"claims {n} ({nchk} checked against a primary, {n - nchk} not), {out['sources']} sources")
    for title, xs in (("SHAPE", shape), ("ARITHMETIC", arith), ("PRINCIPLES", princ)):
        print(f"{title}: {'OK' if not xs else ''}")
        for x in xs:
            print("  " + x)
    print(f"DIFFERENCES WITH THE CODE: {len(diffs)}")
    for d in diffs:
        print(f"  [{d['kind']}] {d['used_by']} {d['field']}: code {d['code']}, claims.yaml {d['claims_yaml']}"
              + (f" ({d['claim']})" if d["claim"] else ""))
    print(f"NOTES: {len(notes)}")
    for x in notes:
        print("  " + x)
    if counts["vague_locations"]:
        print("location not fully recorded (page missing): " + ", ".join(counts["vague_locations"]))
    bad = bool(shape or arith or princ or (a.strict and [d for d in diffs if not d["used_by"].startswith("PUBLISHED_A0")]))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
