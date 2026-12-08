#!/usr/bin/env python3
"""E3-A12+RE, the learner and day random-effect option in E3's filter (estimator.RE_ARMS, run_filter(re=...),
re_claim): off, E3 is unchanged; on, it reproduces the reference implementation's shifts.

    python3 checks/test_e3_re.py                     # exit 1 if any test fails
    python3 checks/test_e3_re.py --write-reference   # rewrite the default-path part of the reference (see below)

A small fixed world, built here from a fixed seed with no simulator run (seconds): 30 learners, 4 components, 40
items, 40 days, answers drawn with a learner level and an AR(1) day effect; E3's model is set by hand (prior, 4PL items,
practice term, the gap term on), forgetting pow (u 10, b 0.5) as in E3-A12, decay before reading. Tests:

  DEFAULT   the default run (no option) gives the outputs stored in checks/e3-re-parity.json, which were written by the
            estimator before the option existed (the default path unchanged; to 1e-9 relative, as the fast tier;
            locally the arrays were byte-identical)
  OFF       re=None, and a model whose meta has no "re", run the same code path: outputs equal exactly
  ZERO      the option with all variance components 0 gives E3's outputs: exactly in mode "parallel", to 1e-12
            relative in mode "joint" (its site precision is 1 / (1 / J + 0), J up to rounding); claim shifts exactly 0
  EB-KEEPS  mode "parallel" (EB) leaves every E3 output exactly as without the option
  PARITY    EB and RE-J at RE_ARMS' settings reproduce the reference implementation's per-answer random-effect state,
            log predictive, and claim shifts (mean and variance added at three claim days): max |difference| <= 1e-9
            (absolute; the values are of order 1). RE-J also reproduces its filter's E3 evidence (q, s history) and
            predictive.

The reference implementation is the study code the option was ported from (not in this repository); its outputs on
this world are stored in the same file. Prints pass or fail and differences only.
"""
from __future__ import annotations

import copy
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import e3_core as GS  # noqa: E402
import e3_forgetting_laws as FL  # noqa: E402
import estimator as E  # noqa: E402

REF = ROOT / "checks" / "e3-re-parity.json"
TOL = 1e-9
CLAIM_DAYS = (10, 25, 41)
RESULTS = []
STORED = ("P", "J", "hq", "hs")                 # the default outputs the reference keeps (the rest follow from them)


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def world(seed=20261207, nl=30, K=4, n_items=40, days=40):
    """(Att, Model): the fixed world. Nothing here is read from a simulator."""
    rng = np.random.default_rng(seed)
    item_k = np.arange(n_items) % K
    a = rng.uniform(0.7, 1.6, n_items)
    b = rng.normal(0.0, 0.8, n_items)
    mc = rng.random(n_items) < 0.5
    c = np.where(mc, 0.2, 0.02)
    d = np.full(n_items, 0.97)
    mu = rng.normal(0.0, 0.3, K)
    W = rng.uniform(0.5, 1.0, (K, 1))
    D = rng.uniform(0.2, 0.5, K)
    prior = GS.Prior("dense", mu, D, W=W, name="fixed")
    m = E.Model(K=K, a=a, b=b, c=c, d=d, beta=0.15, prior=prior, a_ref=np.ones(K), b_ref=np.zeros(K), c_cr=0.02,
                d_cr=0.97)
    m.meta["gap"] = np.r_[0.10, rng.uniform(0.0, 0.08, E.GAP_NP - 1)]
    m.meta["decay_read"] = True
    g = rng.normal(0, 1, nl)
    theta = mu[None, :] + W[:, 0][None, :] * g[:, None] + rng.normal(0, 1, (nl, K)) * np.sqrt(D)[None, :]
    u = rng.normal(0, 0.6, nl)
    rows = {"l": [], "i": [], "k": [], "y": [], "t": []}
    for l in range(nl):
        w, last = 0.0, None
        sess = np.sort(rng.choice(days, size=rng.integers(4, 12), replace=False))
        for dd in sess:
            r = 0.0 if last is None else 0.7 ** (dd - last)
            w = r * w + math.sqrt(0.4 * (1 - r * r)) * rng.normal()
            last = dd
            nans = int(rng.integers(3, 15))
            t0 = dd * E.DAY + rng.uniform(0, 0.5) * E.DAY
            for j in range(nans):
                it = int(rng.integers(n_items))
                k = int(item_k[it])
                eta = theta[l, k] + u[l] + w + 0.02 * dd
                p = c[it] + (d[it] - c[it]) / (1 + math.exp(-a[it] * (eta - b[it])))
                rows["l"].append(l)
                rows["i"].append(it)
                rows["k"].append(k)
                rows["y"].append(float(rng.random() < p))
                rows["t"].append(t0 + 60.0 * j)
    n = len(rows["y"])
    i_ = np.array(rows["i"], np.int64)
    ob = E.Obs(np.array(rows["l"], np.int64), i_, np.array(rows["k"], np.int64), np.array(rows["y"]),
               np.array(rows["t"]), mc[i_], np.zeros(n, np.int8))
    return E.Att(ob), m


def install_law():
    E.set_forgetting(FL.make("pow", u=10.0, b=0.5))


def claim_rows(at):
    """(l_idx, T): every learner at each claim day's start."""
    li = np.tile(np.arange(at.nl), len(CLAIM_DAYS))
    T = np.repeat([float(cd) * E.DAY for cd in CLAIM_DAYS], at.nl)
    return li, T


def default_outputs(o):
    h = o["hist"]
    return {"P": o["P"], "m": o["m"], "v": o["v"], "J": o["J"], "hq": h["q"], "hs": h["s"], "h": o["h"]}


def maxdiff(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.shape != b.shape:
        return math.inf
    return float(np.max(np.abs(a - b))) if a.size else 0.0


def reldiff(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.shape != b.shape:
        return math.inf
    return float(np.max(np.abs(a - b) / np.maximum(1.0, np.abs(b)))) if a.size else 0.0


def identical(o1, o2):
    d1, d2 = default_outputs(o1), default_outputs(o2)
    return all(np.array_equal(d1[k], d2[k]) for k in d1)


def main():
    install_law()
    at, m = world()
    ref = json.loads(REF.read_text(encoding="utf-8"))
    li, T = claim_rows(at)
    o0 = E.run_filter(at, m, adf=True)

    if "--write-reference" in sys.argv:
        ref["default"] = {k: v.tolist() for k, v in default_outputs(o0).items() if k in STORED}
        REF.write_text(json.dumps(ref) + "\n", encoding="utf-8")
        print(f"wrote the default outputs to {REF.relative_to(ROOT)}")
        return 0

    d0 = default_outputs(o0)
    worst = max(reldiff(d0[k], ref["default"][k]) for k in ref["default"])
    check("DEFAULT", worst <= TOL, f"{at.n} answers; max relative difference from the stored default {worst:.1e}")

    o_none = E.run_filter(at, m, adf=True, re=None)
    check("OFF", identical(o0, o_none) and "re" not in o0 and "re" not in o_none,
          "re=None and no meta['re']: the same outputs, no random-effect output")

    ok = True
    for mode in ("parallel", "joint"):
        oz = E.run_filter(at, m, adf=True, re={"mode": mode, "su2": 0.0, "sw2": 0.0, "rho": 0.0})
        am, av = E.re_claim(oz, at, li, T)
        if mode == "parallel":
            ok &= identical(o0, oz)
        else:   # the joint site's precision 1 / (1 / J + 0) differs from J in the last bits
            d0, dz = default_outputs(o0), default_outputs(oz)
            ok &= max(reldiff(dz[k], d0[k]) for k in d0) <= 1e-12
        ok &= not am.any() and not av.any()
    check("ZERO", ok, "zero variance components: EB gives E3's outputs exactly, RE-J to 1e-12 relative; claim shifts 0")

    oe = E.run_filter(at, m, adf=True, re="EB")
    check("EB-KEEPS", identical(o0, oe), "EB (parallel): every E3 output unchanged")
    m2 = copy.copy(m)
    m2.meta = dict(m.meta)
    E.set_re(m2, "EB")
    om = E.run_filter(at, m2, adf=True)
    check("META", "re" in om and maxdiff(om["re"]["hu"], oe["re"]["hu"]) == 0.0 and "re" not in m.meta,
          "set_re / meta['re'] runs the option as re= does")

    for arm in ("EB", "RE-J"):
        r = ref["arms"][arm]
        o = oe if arm == "EB" else E.run_filter(at, m, adf=True, re=arm)
        am, av = E.re_claim(o, at, li, T)
        diffs = {"hu": maxdiff(o["re"]["hu"], r["hu"]), "lp": maxdiff(o["re"]["lp"], r["lp"]),
                 "day": maxdiff(o["re"]["day"], r["day"]),
                 "shift_m": maxdiff(am, r["shift_m"]), "shift_v": maxdiff(av, r["shift_v"])}
        if arm == "RE-J":
            diffs.update(hq=maxdiff(o["hist"]["q"], r["hq"]), hs=maxdiff(o["hist"]["s"], r["hs"]),
                         P=maxdiff(o["P"], r["P"]))
        w = max(diffs.values())
        check(f"PARITY {arm}", w <= TOL and E.RE_ARMS[arm] == {**r["par"], "mode": E.RE_ARMS[arm]["mode"]},
              f"{len(am)} claim rows; max |diff| {w:.1e} ({', '.join(f'{k} {v:.0e}' for k, v in diffs.items())})")

    E.set_forgetting(None)
    failed = [n for n, ok in RESULTS if not ok]
    print(f"E3-RE TEST {'PASSED' if not failed else 'FAILED: ' + ', '.join(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
