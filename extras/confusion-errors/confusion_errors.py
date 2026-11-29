"""
DI1 from data: are answers that apply the OTHER operation's procedure more common after blocked than after interleaved
practice? (Stub: PREREGISTRATION.md, "DI1 from data", committed before any
answer was read; strand a literature note, row DI1.)

Data. Reads a licensed corpus: DataShop dataset 1190, "Fraction Addition and Multiplication" (PI Rony Patel; research
use, no redistribution; registry id `datashop` in data/data-sources.json), the TRANSACTION export of "All Data", path
in env DS1190_TX. Raw data never enter the repository; only the aggregates below are written to out/.
Arms: Patel, Liu & Koedinger (2016) Exp. 2 as logged: assignments "I Day 1 ..." (interleaved), "AM Day 1 ..." (blocked,
addition then multiplication), "MA Day 1 ..." (blocked, multiplication then addition). Test problem sets "Posttest"
(primary) and "DPosttest" (secondary). Items: "T AS a_b_plus_c_d" (addition, same denominators), "T AD ..." (addition,
different), "T MS"/"T MD" (multiplication). The answer is the student's FIRST attempt at num3 and at den3.

Measure (fixed in the stub). Addition item: *confusion* when numerator = a + c and denominator = b + d (operating on
numerators and on denominators separately: multiplication's procedure with +). Multiplication item (secondary):
*confusion* when the answer keeps a common denominator and multiplies numerators (MS: (a*c)/b; MD: over b*d or the
lcm, numerators rescaled to it then multiplied). *Correct*: value equals the true value. *Other error*: any other answer,
blanks included. Per student: share of their addition items answered by confusion, and by other errors.

Verdict (fixed in the stub). Primary contrast AM vs I, addition items, Posttest; one-sided permutation of arm labels
over students. SUPPORTS DI1 if mean confusion share AM > I with p < .05 AND the AM - I difference in other-error share
is smaller than the difference in confusion share. AGAINST DI1 if I >= AM in confusion share. Else INCONCLUSIVE.
Positivity: fewer than 10 students per arm with any addition error -> UNANSWERABLE.

Detection floor (run before arms are read against answers): synthetic answers with each student's real number of
addition items, a beta-distributed per-student confusion rate (mean p0 in I, p0 + delta in AM), other errors at a fixed
rate; power of the same permutation test at the observed arm sizes, and the false-positive rate at delta = 0.

    DS1190_TX=/path/ds1190_tx_All_Data_....txt python3 confusion_errors.py --floor-only   (first)
    DS1190_TX=/path/ds1190_tx_All_Data_....txt python3 confusion_errors.py
"""
from __future__ import annotations

import json
import math
import os
import re
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

OUT = Path(__file__).with_name("out")
ARMS = {"I Day 1": "I", "AM Day 1": "AM", "MA Day 1": "MA"}
ITEM = re.compile(r"^T (AS|AD|MS|MD) (\d+)_(\d+)_(plus|times)_(\d+)_(\d+)$")
N_PERM = 20000
RNG = np.random.default_rng(20261102)


def load(path):
    f = open(path, encoding="utf-8", errors="replace")
    h = f.readline().rstrip("\n").split("\t")
    ix = {k: h.index(k) for k in ("Anon Student Id", "Level (Assignment)", "Level (ProblemSet)", "Problem Name",
                                  "Problem View", "Step Name", "Attempt At Step", "Input")}
    first = {}  # (student, arm, set, problem, view, field) -> first-attempt input
    for line in f:
        p = line.rstrip("\n").split("\t")
        arm = next((v for k, v in ARMS.items() if p[ix["Level (Assignment)"]].startswith(k)), None)
        if arm is None or p[ix["Level (ProblemSet)"]] not in ("Posttest", "DPosttest"):
            continue
        if not ITEM.match(p[ix["Problem Name"]]):
            continue
        field = (p[ix["Step Name"]].split() or [""])[0]
        if field not in ("num3", "den3") or p[ix["Attempt At Step"]] != "1":
            continue
        key = (p[ix["Anon Student Id"]], arm, p[ix["Level (ProblemSet)"]], p[ix["Problem Name"]],
               p[ix["Problem View"]], field)
        first.setdefault(key, p[ix["Input"]].strip())
    items = defaultdict(dict)
    for (s, arm, ps, prob, view, field), v in first.items():
        items[(s, arm, ps, prob, view)][field] = v
    return items


def as_int(x):
    try:
        return int(x)
    except ValueError:
        return None


def classify(prob, ans):
    kind, a, b, op, c, d = ITEM.match(prob).groups()
    a, b, c, d = map(int, (a, b, c, d))
    n, m = as_int(ans.get("num3", "")), as_int(ans.get("den3", ""))
    true = Fraction(a, b) + Fraction(c, d) if op == "plus" else Fraction(a, b) * Fraction(c, d)
    if n is None or m is None or m <= 0 or n < 0:
        return kind, "other"
    if Fraction(n, m) == true:
        return kind, "correct"
    if op == "plus" and n == a + c and m == b + d:
        return kind, "confusion"
    if op == "times":
        for D in {b * d, b * d // math.gcd(b, d)}:
            if D % b == 0 and D % d == 0 and m == D and n == (a * D // b) * (c * D // d):
                return kind, "confusion"
    return kind, "other"


def shares(items, ps, kinds):
    """{arm: {student: (n_items, confusion share, other share)}} over the given test set and item kinds."""
    acc = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))
    for (s, arm, pset, prob, _view), ans in items.items():
        if pset != ps:
            continue
        kind, cls = classify(prob, ans)
        if kind not in kinds:
            continue
        r = acc[arm][s]
        r[0] += 1
        r[1] += cls == "confusion"
        r[2] += cls == "other"
    return {arm: {s: (n, c / n, o / n) for s, (n, c, o) in d.items()} for arm, d in acc.items()}


def perm_test(x, y):
    """One-sided: mean(x) - mean(y) > 0, arm labels permuted over students."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    obs = x.mean() - y.mean()
    pool = np.concatenate([x, y])
    n = len(x)
    hits = 0
    for _ in range(N_PERM):
        RNG.shuffle(pool)
        hits += pool[:n].mean() - pool[n:].mean() >= obs - 1e-12
    return float(obs), (hits + 1) / (N_PERM + 1)


def contrast(sh, a, b):
    xa, xb = list(sh.get(a, {}).values()), list(sh.get(b, {}).values())
    if not xa or not xb:
        return None
    dc, p = perm_test([v[1] for v in xa], [v[1] for v in xb])
    do = float(np.mean([v[2] for v in xa]) - np.mean([v[2] for v in xb]))
    pos = {a: sum(1 for v in xa if v[1] + v[2] > 0), b: sum(1 for v in xb if v[1] + v[2] > 0)}
    return {"n": {a: len(xa), b: len(xb)}, "students_with_any_error": pos,
            "confusion_share": {a: float(np.mean([v[1] for v in xa])), b: float(np.mean([v[1] for v in xb]))},
            "other_share": {a: float(np.mean([v[2] for v in xa])), b: float(np.mean([v[2] for v in xb]))},
            "diff_confusion": dc, "diff_other": do, "p_one_sided": p}


def verdict(c):
    if c is None or min(c["students_with_any_error"].values()) < 10:
        return "UNANSWERABLE"
    if c["diff_confusion"] <= 0:
        return "AGAINST DI1"
    if c["p_one_sided"] < 0.05 and c["diff_other"] < c["diff_confusion"]:
        return "SUPPORTS DI1"
    return "INCONCLUSIVE"


def floor(n_items_a, n_items_b, p0=0.10, deltas=(0.0, 0.05, 0.10, 0.15), other=0.15, reps=400):
    """Power of the permutation test on synthetic answers with the real per-student item counts (no answers used)."""
    global N_PERM
    keep, N_PERM = N_PERM, 2000
    res = {}
    for dl in deltas:
        hit = 0
        for _ in range(reps):
            def arm(ns, p):
                k = 4.0  # beta concentration: students differ in their rate
                out = []
                for n in ns:
                    q = RNG.beta(p * k, (1 - p) * k) if p > 0 else 0.0
                    out.append(RNG.binomial(n, q) / n)
                return out
            _, p = perm_test(arm(n_items_a, p0 + dl), arm(n_items_b, p0))
            hit += p < 0.05
        res[f"delta={dl:.2f}"] = hit / reps
    N_PERM = keep
    return {"p0": p0, "other_rate": other, "reps": reps, "rejection_rate": res}


def main():
    path = os.environ["DS1190_TX"]
    items = load(path)
    add = {"AS", "AD"}
    post = shares(items, "Posttest", add)
    # detection floor first: item counts only (no answers, no arm-by-answer reading)
    fl = floor([v[0] for v in post.get("AM", {}).values()], [v[0] for v in post.get("I", {}).values()])
    if "--floor-only" in __import__("sys").argv:
        OUT.mkdir(exist_ok=True)
        (OUT / "detection-floor.json").write_text(json.dumps(fl, indent=1) + "\n")
        print(json.dumps({"n_students": {a: len(v) for a, v in post.items()}, "floor": fl}, indent=1))
        return
    prim = contrast(post, "AM", "I")
    out = {"stub": "PREREGISTRATION.md 'DI1 from data'", "source": "DataShop ds1190 transactions, All Data",
           "detection_floor": fl, "primary": {"contrast": "AM vs I, addition items, Posttest", **(prim or {}),
                                               "verdict": verdict(prim)},
           "secondary": {
               "MA_vs_I_addition_posttest": contrast(post, "MA", "I"),
               "AM_vs_I_addition_dposttest": contrast(shares(items, "DPosttest", add), "AM", "I"),
               "AM_vs_I_multiplication_posttest": contrast(shares(items, "Posttest", {"MS", "MD"}), "AM", "I"),
               "MA_vs_I_multiplication_posttest": contrast(shares(items, "Posttest", {"MS", "MD"}), "MA", "I"),
           }}
    OUT.mkdir(exist_ok=True)
    (OUT / "confusion-errors.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
