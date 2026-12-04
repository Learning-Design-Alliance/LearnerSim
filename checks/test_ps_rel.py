"""PS_rel (D0055): error-run quitting at the model-relative cut, forced ends out, against an independent copy.

    python3 checks/test_ps_rel.py

REF_PREP and REF_OR below are the readout screen's copy of the statistic (the search programme's code that read PS_rel
before this pull request), statements unchanged and docstrings shortened; it reads every taught domain, so the
mathematics keys are checked by giving it the mathematics rows. Identity on constructed logs and on built worlds (N 200,
120 school days), with the quit column (QUIT_LOG 1) and without it (QUIT_LOG 0). Prints pass or fail and counts only:
no statistic of a built world is printed. That no other key moves is the fast tier's IDENTITY.
"""
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import patterns as P  # noqa: E402
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


# ---- the independent copy (statements as the readout screen ran them) ----
def REF_PREP(lg, W):
    """Sittings, error runs, item p; with the quit column, quit and forced (last of sitting and not quit)."""
    m = np.isin(lg["domain"], list(W.TAUGHT)) & (lg["day"] < W.SCHOOL_DAYS)
    who, day, dom = lg["learner"][m].astype(np.int64), lg["day"][m].astype(np.int64), lg["domain"][m].astype(np.int64)
    item, y = lg["item"][m].astype(np.int64), lg["correct"][m].astype(bool)
    o = np.lexsort((np.arange(len(who)), dom, day, who))
    who, day, dom, item, y = who[o], day[o], dom[o], item[o], y[o]
    quit = np.asarray(lg["quit"])[m].astype(bool)[o] if "quit" in lg and len(lg["quit"]) == len(lg["learner"]) \
        else None
    new = np.r_[True, (who[1:] != who[:-1]) | (day[1:] != day[:-1]) | (dom[1:] != dom[:-1])]
    last = np.r_[new[1:], True]
    pos = np.arange(len(y))
    err = ~y
    base = np.where(err, np.where(new, pos - 1, -1), pos)
    run = pos - np.maximum.accumulate(base)
    key = item * 64 + dom
    first = np.unique(np.column_stack([who, key]), axis=0, return_index=True)[1]
    ks, inv = np.unique(key[first], return_inverse=True)
    p_item = np.bincount(inv, weights=y[first]) / np.bincount(inv)
    p = p_item[np.searchsorted(ks, key)]
    forced = None if quit is None else last & ~quit
    return dict(who=who, err=err, last=last, run=run, p=p, p_item=p_item, quit=quit, forced=forced)


def REF_OR(d, easy_cut, hard_cut, last=None, forced=None):
    """Mantel-Haenszel odds ratio and pooled shares at given cuts; `forced` takes forced ends out."""
    nan = float("nan")
    err, p, who, run = d["err"], d["p"], d["who"], d["run"]
    last = d["last"] if last is None else last
    if forced is not None:
        err, last = err & ~forced, last & ~forced
    easy, hard = err & (p >= easy_cut), err & (p <= hard_cut)
    sel = easy | hard
    stratum = who[sel] * 3 + np.minimum(run[sel], 3) - 1
    stop, e = last[sel], easy[sel]
    su, si = np.unique(stratum, return_inverse=True)
    cnt = lambda mask: np.bincount(si, weights=mask.astype(float), minlength=len(su))
    a, b, c, dd = cnt(stop & e), cnt(~stop & e), cnt(stop & ~e), cnt(~stop & ~e)
    n = a + b + c + dd
    num, den = (a * dd / np.maximum(n, 1)).sum(), (b * c / np.maximum(n, 1)).sum()
    return {"or": float(num / den) if den > 0 and num > 0 else nan,
            "stop_easy": float(last[easy].mean()) if easy.any() else nan,
            "stop_hard": float(last[hard].mean()) if hard.any() else nan,
            "n_easy": int(easy.sum()), "n_hard": int(hard.sum())}


def same(a, b):
    return a == b or (isinstance(a, float) and isinstance(b, float) and np.isnan(a) and np.isnan(b))


def expected(lg):
    """The keys from the copy: mathematics rows for the mathematics keys, every taught domain for _all."""
    nan = float("nan")
    out = {}
    maths = {k: np.asarray(v)[np.asarray(lg["domain"]) == W.MATHS] for k, v in lg.items()}
    for suffix, log in (("", maths), ("_all", lg)):
        d = REF_PREP(log, W)
        lo, hi = np.quantile(d["p_item"], [0.2, 0.8])
        out[f"PS_rel_cut_easy{suffix}"], out[f"PS_rel_cut_hard{suffix}"] = float(hi), float(lo)
        if d["forced"] is not None:
            r = REF_OR(d, hi, lo, forced=d["forced"])
            out[f"PS_rel_n_forced_err{suffix}"] = int((d["err"] & d["forced"]).sum())
        else:
            r = {"or": nan, "stop_easy": nan, "stop_hard": nan, "n_easy": 0, "n_hard": 0}
        for k in ("or", "stop_easy", "stop_hard"):
            out[f"PS_rel_{k}{suffix}"] = r[k]
        out[f"PS_rel_n_easy_err{suffix}"], out[f"PS_rel_n_hard_err{suffix}"] = r["n_easy"], r["n_hard"]
        if suffix == "":
            lit = REF_OR(d, hi, lo)
            for k in ("or", "stop_easy", "stop_hard"):
                out[f"PS_rel_{k}_literal"] = lit[k]
            out["PS_rel_n_easy_err_literal"], out["PS_rel_n_hard_err_literal"] = lit["n_easy"], lit["n_hard"]
            out["PS_rel_quit_log"] = int(d["forced"] is not None)
    return out


def compare(label, lg):
    got, want = P.ps_rel(lg), expected(lg)
    bad = [k for k in set(got) | set(want) if k not in got or k not in want or not same(got[k], want[k])]
    check(f"{label}: every PS_rel key equals the copy's ({len(want)} keys)", not bad, f"differ: {sorted(bad)}")
    return got


def constructed(seed, quit_col):
    rng = np.random.default_rng(seed)
    n = 40_000
    lg = {"learner": rng.integers(0, 60, n), "day": np.sort(rng.integers(0, W.SCHOOL_DAYS + 20, n)),
          "domain": rng.choice([W.MATHS, W.SCIENCE, W.VERBAL, W.HISTORY, W.CHESS], n), "item": rng.integers(0, 40, n)}
    diff = rng.uniform(0.05, 0.95, 64 * 40)
    lg["correct"] = rng.random(n) < diff[lg["item"] * 64 % len(diff) + lg["domain"]]
    if quit_col:
        lg["quit"] = ~lg["correct"] & (rng.random(n) < 0.3)
    return lg


def test_constructed():
    for seed in (1, 2):
        compare(f"constructed log {seed}, quit column", constructed(seed, True))
        g = compare(f"constructed log {seed}, no quit column", constructed(seed, False))
        check(f"constructed log {seed}, no quit column: the forced-out keys are NaN, the literal ones are not",
              np.isnan(g["PS_rel_or"]) and g["PS_rel_quit_log"] == 0 and np.isfinite(g["PS_rel_stop_easy_literal"]))


def built(quit_log, days=120):
    W.QUIT_LOG = quit_log
    try:
        w = W.build(0)
        for _ in range(days):
            W.school_day(w)
    finally:
        W.QUIT_LOG = 0
    return W.logs(w)


def test_built():
    on, off = built(1), built(0)
    g = compare("built world, QUIT_LOG 1", on)
    compare("built world, QUIT_LOG 0", off)
    check("QUIT_LOG 1: the column is read and some forced ends leave the risk set",
          g["PS_rel_quit_log"] == 1 and g["PS_rel_n_forced_err"] > 0 and g["PS_rel_n_forced_err_all"] >= g["PS_rel_n_forced_err"])
    lit_on = {k: v for k, v in P.ps_rel(on).items() if k.endswith("_literal")}
    lit_off = {k: v for k, v in P.ps_rel(off).items() if k.endswith("_literal")}
    check("the literal keys do not depend on the column (same world with and without it)",
          all(same(lit_on[k], lit_off[k]) for k in lit_on))
    check("forced ends out: fewer errors in the risk set than the literal reading",
          g["PS_rel_n_easy_err"] + g["PS_rel_n_hard_err"] <= g["PS_rel_n_easy_err_literal"] + g["PS_rel_n_hard_err_literal"])


test_constructed()
test_built()
bad = [n for n, ok in RESULTS if not ok]
print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
sys.exit(1 if bad else 0)
