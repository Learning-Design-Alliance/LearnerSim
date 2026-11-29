"""
Do higher attainers' wrong answers concentrate on one error type? (Stub: README.md, committed before any answer
was read by attainment.) Sizes, from a non-Eedi source, the gradient the whole-model C4 error-generation design needs
(strand K43 GAP; c4m's failure). Calibration evidence for that design, never a counted test of it.

Data. Reads a licensed corpus: DataShop dataset 1190, "Fraction Addition and Multiplication" (Patel, Liu & Koedinger
2016; research use, no redistribution; registry id `datashop` in data/data-sources.json), the TRANSACTION export of
"All Data", path in env DS1190_TX. Raw data never enter the repository; only the aggregates are written to out/.

Attainment: proportion correct on first attempts at Pretest "T AS/AD/MS/MD" (both num3 and den3 given, value true),
thirds by that score (ties broken by a fixed-seed jitter), >= 6 scored items. Errors: Posttest and DPosttest
"T AS/AD/MS/MD", first attempts, all arms pooled, typed by the catalogue in README.md.

    DS1190_TX=/path/ds1190_tx_All_Data_....txt python3 error_concentration.py --floor-only   (first)
    DS1190_TX=/path/ds1190_tx_All_Data_....txt python3 error_concentration.py
"""
from __future__ import annotations

import json
import math
import os
import re
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

OUT = Path(__file__).with_name("out")
ITEM = re.compile(r"^T (AS|AD|MS|MD) (\d+)_(\d+)_(plus|times)_(\d+)_(\d+)$")
SETS = ("Pretest", "Posttest", "DPosttest")
RNG = np.random.default_rng(20261102)
N_BOOT = 2000


def load(path):
    f = open(path, encoding="utf-8", errors="replace")
    h = f.readline().rstrip("\n").split("\t")
    ix = {k: h.index(k) for k in ("Anon Student Id", "Level (ProblemSet)", "Problem Name", "Problem View",
                                  "Step Name", "Attempt At Step", "Input")}
    first = {}
    for line in f:
        p = line.rstrip("\n").split("\t")
        ps = p[ix["Level (ProblemSet)"]]
        if ps not in SETS or not ITEM.match(p[ix["Problem Name"]]):
            continue
        field = (p[ix["Step Name"]].split() or [""])[0]
        if field not in ("num3", "den3") or p[ix["Attempt At Step"]] != "1":
            continue
        key = (p[ix["Anon Student Id"]], ps, p[ix["Problem Name"]], p[ix["Problem View"]], field)
        first.setdefault(key, p[ix["Input"]].strip())
    items = defaultdict(dict)
    for (s, ps, prob, view, field), v in first.items():
        items[(s, ps, prob, view)][field] = v
    return items


def as_int(x):
    try:
        return int(x)
    except ValueError:
        return None


def common_multiples(b, d, top=200):
    l = b * d // math.gcd(b, d)
    return {l * k for k in range(1, top // l + 1)} | {b * d}


def classify(prob, ans):
    """(operation, class) with class 'correct', 'blank', 'untyped' or an error type."""
    kind, a, b, op, c, d = ITEM.match(prob).groups()
    a, b, c, d = map(int, (a, b, c, d))
    oper = "add" if op == "plus" else "mul"
    n, m = as_int(ans.get("num3", "")), as_int(ans.get("den3", ""))
    if n is None or m is None:
        return oper, "blank" if not ans.get("num3", "") and not ans.get("den3", "") else "untyped"
    if m <= 0 or n < 0:
        return oper, "untyped"
    true = Fraction(a, b) + Fraction(c, d) if oper == "add" else Fraction(a, b) * Fraction(c, d)
    if Fraction(n, m) == true:
        return oper, "correct"
    D = common_multiples(b, d)
    if oper == "add":
        if n == a + c and m == b + d:
            return oper, "add-across"
        if n == a + c and (m in D or (b != d and m in (b, d))):
            return oper, "denominator-only"
        if Fraction(n, m) == Fraction(a * c, b * d) or (n == a * c and m == b * d):
            return oper, "wrong-operation"
        return oper, "untyped"
    if any(m == E and n == (a * E // b) * (c * E // d) for E in D) or (b == d and m == b and n == a * c):
        return oper, "common-denominator"
    if Fraction(n, m) == Fraction(a, b) + Fraction(c, d):
        return oper, "wrong-operation"
    if n == a * d and m == b * c:
        return oper, "cross"
    if n == a * c and m == b + d:
        return oper, "add-denominators"
    return oper, "untyped"


def attainment(items):
    acc = defaultdict(lambda: [0, 0])
    for (s, ps, prob, _v), ans in items.items():
        if ps != "Pretest":
            continue
        _, cls = classify(prob, ans)
        acc[s][0] += 1
        acc[s][1] += cls == "correct"
    sc = {s: k / n for s, (n, k) in acc.items() if n >= 6}
    ids = sorted(sc)
    jit = RNG.random(len(ids)) * 1e-6
    v = np.array([sc[s] for s in ids]) + jit
    lo, hi = np.quantile(v, [1 / 3, 2 / 3])
    return {s: (0 if x <= lo else 2 if x > hi else 1) for s, x in zip(ids, v)}, sc


def errors(items, third):
    """[(student, third, operation, type)] for every typed or untyped error on post items (blanks apart)."""
    out, blanks = [], Counter()
    for (s, ps, prob, _v), ans in items.items():
        if ps == "Pretest" or s not in third:
            continue
        oper, cls = classify(prob, ans)
        if cls == "blank":
            blanks[third[s]] += 1
        elif cls != "correct":
            out.append((s, third[s], oper, cls))
    return out, blanks


def stats(errs, dominant):
    """Per third: n errors, typed share, dominant share, effective number of types (pooled over operations)."""
    res = {}
    for t in range(3):
        e = [x for x in errs if x[1] == t]
        n = len(e)
        typed = [x for x in e if x[3] != "untyped"]
        dom = sum(1 for x in e if x[3] == dominant[x[2]])
        cnt = Counter((x[2], x[3]) for x in typed)
        p = np.array(list(cnt.values()), float) / max(len(typed), 1)
        res[t] = {"n_errors": n, "typed_share": len(typed) / n if n else float("nan"),
                  "dominant_share": dom / n if n else float("nan"),
                  "effective_types": float(1 / (p ** 2).sum()) if len(typed) else float("nan")}
    return res


def gap_ci(errs, dominant):
    """top - bottom dominant share and a bootstrap 95% interval resampling students within thirds."""
    by = defaultdict(list)
    for x in errs:
        by[x[0]].append(x)
    studs = {t: [s for s in by if by[s][0][1] == t] for t in range(3)}

    def gap(sample):
        sh = []
        for t in (0, 2):
            e = [x for s in sample[t] for x in by[s]]
            sh.append(sum(1 for x in e if x[3] == dominant[x[2]]) / max(len(e), 1))
        return sh[1] - sh[0]

    obs = gap(studs)
    boots = [gap({t: list(RNG.choice(studs[t], len(studs[t]))) for t in (0, 2)}) for _ in range(N_BOOT)]
    return obs, [float(np.quantile(boots, .025)), float(np.quantile(boots, .975))]


def verdict(n_by_third, g, ci):
    if min(n_by_third) < 40:
        return "UNANSWERABLE"
    if g >= .10 and ci[0] > 0:
        return "CONCENTRATES"
    if g <= -.10 and ci[1] < 0:
        return "DISPERSES"
    return "FLAT"


def floor(errs, reps=300):
    """Power of the verdict on synthetic types: each student's real errors and third, dominant with p0 + delta * t/2."""
    global N_BOOT
    keep, N_BOOT = N_BOOT, 400
    res = {}
    for dl in (0.0, 0.10, 0.20):
        hits = Counter()
        for _ in range(reps):
            syn = [(s, t, "add", "dom" if RNG.random() < .4 + dl * t / 2 else "other") for s, t, _o, _c in errs]
            g, ci = gap_ci(syn, {"add": "dom"})
            hits[verdict([sum(1 for x in syn if x[1] == t) for t in range(3)], g, ci)] += 1
        res[f"delta={dl:.2f}"] = {k: v / reps for k, v in hits.items()}
    N_BOOT = keep
    return res


def main():
    items = load(os.environ["DS1190_TX"])
    third, sc = attainment(items)
    errs, blanks = errors(items, third)
    fl = {"note": "synthetic types only: real per-student error counts and thirds, no answer read by third",
          "p0": .4, "reps": 300, "verdict_rates": floor(errs)}
    OUT.mkdir(exist_ok=True)
    if "--floor-only" in sys.argv:
        (OUT / "detection-floor.json").write_text(json.dumps(fl, indent=1) + "\n")
        print(json.dumps({"students_scored": len(sc), "errors_by_third": [sum(1 for x in errs if x[1] == t)
                                                                          for t in range(3)], "floor": fl}, indent=1))
        return
    tot = Counter((x[2], x[3]) for x in errs if x[3] != "untyped")
    dominant = {op: max((k for k in tot if k[0] == op), key=lambda k: tot[k])[1] for op in ("add", "mul")}
    g, ci = gap_ci(errs, dominant)
    pooled = stats(errs, dominant)
    out = {"stub": "README.md", "source": "DataShop ds1190 transactions, All Data",
           "students_scored": len(sc), "pretest_mean_by_third": [float(np.mean([sc[s] for s in third if third[s] == t]))
                                                                for t in range(3)],
           "detection_floor": fl, "dominant_type": dominant,
           "type_counts": {f"{o}/{c}": n for (o, c), n in sorted(tot.items())},
           "untyped": Counter(x[2] for x in errs if x[3] == "untyped"), "blanks_by_third": dict(blanks),
           "pooled": pooled,
           "by_operation": {op: stats([x for x in errs if x[2] == op], dominant) for op in ("add", "mul")},
           "dominant_gap_top_minus_bottom": g, "ci95": ci,
           "verdict": verdict([pooled[t]["n_errors"] for t in range(3)], g, ci)}
    (OUT / "error-concentration.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
