#!/usr/bin/env python3
"""The mastery-claim readers (model/claim_reader.py): the switch at its default leaves every claim as E3 issues it, and
LAPSE-RLC reproduces the implementation it was ported from.

    python3 checks/test_claim_reader.py                     # exit 1 if any test fails
    python3 checks/test_claim_reader.py --write-reference   # rewrite the stored E3 digest (see DEFAULT)

A small constructed cohort, built here from a fixed seed with no simulator run (seconds): 30 learners, two domains of
eight components in a chain, each component taught for 45 days in order, claim days 30 to 180 (the shape LAPSE-RLC was
fitted on); E3's posterior, answer counts and 4PL item pools drawn at random. Tests:

  SELF      the reader's self-test (crossings against an independent bisection, asymptotes, ties, no answers)
  DEFAULT   the switch's default reader is "lapse-rlc" (D0075), and read_claims with no reader named gives exactly
            its output; reader "e3" (the default before D0075) still gives exactly E3's claim (decide per component):
            mass, issue and unresolved byte-identical, their digest equal to the one stored in
            checks/claim-reader-parity.json, written from decide before the switch existed
  CONDITION each reader names its condition: "e3" announced, "lapse-rlc" unannounced; an unknown reader is refused
  NB0       under "lapse-rlc", every cell with no taught neighbour keeps E3's decision, byte for byte
  FEATURES  LAPSE-RLC's design columns equal the reference implementation's on every cell (to 1e-12)
  MASS      LAPSE-RLC's mass equals the reference implementation's exact-crossing mass (to 1e-9) and its tabulated mass
            (to 1e-6); the decisions differ from the tabulated read's only where its mass is within 1e-6 of tau
  CROSS     the vectorised crossings equal brentq's on every node cut (to 1e-10)
  INTERVAL  the credible interval's lower edge clears the cut exactly where the claim is issued (both readers, outside
            the review band), and for LAPSE-RLC P(D >= lower edge) = tau (to 1e-6)

The reference implementation is the research programme study claim-lapse-recency's code (not in this repository); its
outputs on this cohort are stored in checks/claim-reader-parity.json. Prints pass or fail and differences only.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import claim_reader as CR  # noqa: E402

REF = ROOT / "checks" / "claim-reader-parity.json"
DAYS = (30, 60, 91, 120, 150, 180)
RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def world(seed=20261210, nl=30, ndom=2):
    """(cells, curves, neighbours): the constructed cohort. Nothing here is read from a simulator."""
    rng = np.random.default_rng(seed)
    K = 8 * ndom
    curves = {}
    for k in range(K):
        m = 6
        curves[k] = CR.Domain4PL(rng.uniform(0.6, 2.0, m), rng.normal(0.0, 1.0, m), rng.uniform(0.0, 0.25, m),
                                 rng.uniform(0.85, 1.0, m))
    neighbours = {k: tuple(j for j in (k - 1, k + 1) if 0 <= j < K and j // 8 == k // 8) for k in range(K)}
    rows = []
    for d in DAYS:
        q = d // 45
        for l in range(nl):
            for k in range(K):
                pos = k % 8
                if pos > q:
                    continue
                rows.append((l, d, k, pos, q))
    a = np.array(rows, np.int64)
    n = len(a)
    l, day, k, pos, q = a.T
    s = rng.normal(2.0, 1.5, n)
    v = rng.uniform(0.02, 0.4, n)
    nn = rng.poisson(15, n).astype(float)
    nn[rng.random(n) < 0.03] = 0
    n_u = np.where(pos < q, rng.binomial(nn.astype(np.int64), 0.4), 0).astype(float)
    x_u = rng.binomial(n_u.astype(np.int64), 0.75).astype(float)
    nb = (pos > 0).astype(np.int64) + (pos < q).astype(np.int64)
    rec = np.where(pos < q, day - 45 * (pos + 1), -1)
    cells = {"l": l, "day": day, "k": k, "s": s, "v": v, "n": nn, "n_u": n_u, "x_u": x_u, "nb": nb, "rec": rec}
    return cells, curves, neighbours


def e3_plain(cells, curves):
    k = cells["k"]
    mass, issue, unres = np.zeros(len(k)), np.zeros(len(k), bool), np.zeros(len(k), bool)
    for kk in np.unique(k):
        ix = np.flatnonzero(k == kk)
        r = CR.decide(curves[int(kk)], cells["s"][ix], cells["v"][ix], cells["n"][ix], cut=CR.CUT, tau=CR.TAU)
        mass[ix], issue[ix], unres[ix] = r["mass"], r["issue"], r["unresolved"]
    return mass, issue, unres


def digest(*arrays):
    h = hashlib.sha256()
    for x in arrays:
        h.update(np.ascontiguousarray(x).tobytes())
    return h.hexdigest()


def main():
    cells, curves, nbr = world()
    ref = json.loads(REF.read_text())
    check("SELF", not CR.self_test())

    base = e3_plain(cells, curves)
    if "--write-reference" in sys.argv:
        ref["e3_digest"] = digest(*base)
        REF.write_text(json.dumps(ref) + "\n")
        print("wrote e3_digest")
    out = CR.read_claims(cells, curves, nbr, reader="e3")
    same = all(np.array_equal(x, y) and x.dtype == y.dtype for x, y in zip(base, (out["mass"], out["issue"],
                                                                                 out["unresolved"])))
    lap = CR.read_claims(cells, curves, nbr, reader="lapse-rlc")
    dflt = CR.read_claims(cells, curves, nbr)
    as_lap = dflt["reader"] == "lapse-rlc" and all(np.array_equal(dflt[x], lap[x], equal_nan=x in ("lo", "hi"))
                                                   for x in ("mass", "issue", "unresolved", "lo", "hi"))
    check("DEFAULT", CR.CLAIM_READER == "lapse-rlc" and as_lap and out["reader"] == "e3" and same
          and digest(out["mass"], out["issue"], out["unresolved"]) == ref["e3_digest"],
          f"reader {CR.CLAIM_READER}; e3 issues {int(base[1].sum())} of {len(base[1])} cells, the default "
          f"{int(dflt['issue'].sum())}")
    try:
        CR.read_claims(cells, curves, nbr, reader="grid")
        refused = False
    except ValueError:
        refused = True
    check("CONDITION", out["condition"] == "announced" and lap["condition"] == "unannounced" and refused)

    m0 = cells["nb"] == 0
    check("NB0", all(np.array_equal(x[m0], y[m0]) for x, y in zip(base, (lap["mass"], lap["issue"],
                                                                          lap["unresolved"]))),
          f"{int(m0.sum())} cells with no taught neighbour")

    F = lap["features"]
    dF = max(float(np.max(np.abs(F[c] - np.asarray(ref["features"][c])))) for c in CR.FEATURES)
    check("FEATURES", dF <= 1e-12, f"max |diff| {dF:.2e}")

    m = cells["nb"] >= 1
    mm = lap["mass"][m]
    exact, tab = np.asarray(ref["mass_exact"]), np.asarray(ref["mass_table"])
    d_ex, d_tab = float(np.max(np.abs(mm - exact))), float(np.max(np.abs(mm - tab)))
    tab_issue = (tab >= CR.TAU) & (cells["n"][m] >= 1)
    moved = lap["issue"][m] != tab_issue
    near = np.abs(tab - CR.TAU) <= 1e-6
    check("MASS", d_ex <= 1e-9 and d_tab <= 1e-6 and not (moved & ~near).any(),
          f"exact {d_ex:.2e}, tabulated {d_tab:.2e}; {int(lap['issue'][m].sum())} of {int(m.sum())} nb >= 1 cells "
          f"issued; {int(moved.sum())} moved from the tabulated read")

    rng = np.random.default_rng(7)
    worst = 0.0
    for kk in (0, 5, 11):
        cuts = rng.uniform(curves[kk].low - 0.05, curves[kk].high + 0.05, 200)
        new = curves[kk].crossings(cuts)
        old = np.array([curves[kk].crossing(c) for c in cuts])
        fin = np.isfinite(old)
        if not np.array_equal(np.isfinite(new), fin) or not np.array_equal(new[~fin], old[~fin]):
            worst = np.inf
        else:
            worst = max(worst, float(np.max(np.abs(new[fin] - old[fin]))))
    check("CROSS", worst <= 1e-10, f"max |diff| {worst:.2e}")

    ok = True
    for o in (out, lap):
        el = (cells["n"] >= 1) & ~o["unresolved"]
        clears = o["lo"][el] >= CR.CUT
        ok &= bool(np.array_equal(clears, o["issue"][el]))
    j = np.flatnonzero(m & (cells["n"] >= 1))[:40]
    sd = np.sqrt(cells["v"][j])
    worst = 0.0
    for i, c in enumerate(j):
        kk = int(cells["k"][c])
        X = lap["features"]["X"][[c]]
        p = CR.expit((X @ np.asarray(CR.LAPSE_RLC["theta"]))[:, None]
                     + CR.LAPSE_RLC["sigma"] * CR._nodes(CR.LAPSE_RLC["nodes"])[None, :])
        t = CR._lapse_tail(curves[kk], cells["s"][[c]], sd[[i]], p, lap["lo"][[c]])
        worst = max(worst, abs(float(t[0]) - CR.TAU))
    check("INTERVAL", ok and worst <= 1e-6, f"P(D >= lower edge) - tau: max {worst:.2e}")

    bad = [n for n, k in RESULTS if not k]
    print("claim reader tests:", "PASS" if not bad else f"FAIL ({', '.join(bad)})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
