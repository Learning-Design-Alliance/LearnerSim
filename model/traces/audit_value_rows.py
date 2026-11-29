"""Fresh-eyes audit, levels 1-4, of the value calibration rows the v8h re-fit reads (PROCESS 28; traces/audit_value_rows.md).

Rows: V8E_ach_to_value, V8E_r_value_pre (read on V8E_r_value_pre_gc4), V8E5_effort_on_value_given_sc, P2-SC,
V8E_r_P_value_within_a70. No corpus is read. No world is run. Nothing under any directory is opened.

    python3 traces/audit_value_rows.py --planted   # level 3: planted worlds through the real harness functions
    python3 traces/audit_value_rows.py --spent     # read the stored spent-seed outputs (seeds 0-4) for the rows

--planted feeds synthetic arrays with known answers to patterns.v8e_stats and patterns.v8e5_stats (the functions that
write the stored keys) and compares each key with its closed form. --spent only reads files already on disk (v8h, the
two re-fit arms of round 1, explore-selfconcept-v8h); it never opens AT4_r or P8_pre_post (held out in the re-fit).
"""
from __future__ import annotations

import glob
import json
import os
import sys
from types import SimpleNamespace

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import patterns as P  # noqa: E402
import world as W  # noqa: E402

N = 200_000
z = lambda x: (x - x.mean()) / x.std()


def noisy(x, rel, rng):
    return x + rng.normal(scale=x.std() * np.sqrt((1 - rel) / rel), size=len(x))


def v8_dict(n, rng, cls, value_y2, value_end, pre, P_y2=None, beta_y2=None, effort_y2=None):
    o = rng.standard_normal
    return dict(cls=cls, value_day0=o(n), value_y1=o(n), P_week1=o(n), P_day0=o(n), P_y1=o(n), value_y2=value_y2,
                value_end=value_end,
                beta_y2=o(n) if beta_y2 is None else beta_y2, effort_y2=o(n) if effort_y2 is None else effort_y2,
                P_y2=o(n) if P_y2 is None else P_y2)


def ach_to_value_case(g4, phi, b, rel, seed):
    """Latent CLPM: V2 = g4 A + u; V_end = phi V2 + b A + e (unit variances); pre = A at reliability rel.
    Harness key V8E_ach_to_value = std coef of pre in V_end ~ V2 + pre. Closed form sqrt(rel) b (1 - g4^2) / (1 - g4^2 rel)."""
    rng = np.random.default_rng(seed)
    A = rng.standard_normal(N)
    V2 = g4 * A + np.sqrt(1 - g4 ** 2) * rng.standard_normal(N)
    var_e = 1 - (phi ** 2 + b ** 2 + 2 * phi * b * g4)
    Ve = phi * V2 + b * A + np.sqrt(var_e) * rng.standard_normal(N)
    pre = A if rel >= 1 else noisy(A, rel, rng)
    cls = np.repeat(np.arange(N // 25), 25)
    r = P.v8e_stats(v8_dict(N, rng, cls, V2, Ve, pre), pre, pre, pre)
    return r["V8E_ach_to_value"], np.sqrt(rel) * b * (1 - g4 ** 2) / (1 - g4 ** 2 * rel)


def share_form_case(ca, rho, Q0, rel, seed):
    """v8f's share form, reduced: value_t = ca z(A_t) + sqrt(Q0) T + rest S_t, with T carried over the year (Q0 = the
    non-achievement share that carries over), S renewed (the state: phi .82 a week, .82^36 ~ 0), and the state's share
    absorbing c_A^2 (rest^2 = 1 - Q0 - ca^2), as world.v8f_value does with its fixed h, c_S, c_P shares.
    A_end = rho A_y2 + innovation. Closed form of the harness key: sqrt(rel) ca (rho (1 - ca^2) - Q0) / (1 - ca^2 rel)."""
    rng = np.random.default_rng(seed)
    A2 = rng.standard_normal(N)
    Ae = rho * A2 + np.sqrt(1 - rho ** 2) * rng.standard_normal(N)
    T = rng.standard_normal(N)
    rest = np.sqrt(1 - Q0 - ca ** 2)
    V2 = ca * A2 + np.sqrt(Q0) * T + rest * rng.standard_normal(N)
    Ve = ca * Ae + np.sqrt(Q0) * T + rest * rng.standard_normal(N)
    pre = noisy(A2, rel, rng)
    cls = np.repeat(np.arange(N // 25), 25)
    r = P.v8e_stats(v8_dict(N, rng, cls, V2, Ve, pre), pre, pre, pre)
    cf = np.sqrt(rel) * ca * (rho * (1 - ca ** 2) - Q0) / (1 - ca ** 2 * rel)
    return r["V8E_ach_to_value"], cf, r["V8E_r_value_pre_gc4"], ca * np.sqrt(0.78 * 0.81)


def gc4_case(r_lat, rel, seed):
    """Planted latent r(value, true pre-test score) = r_lat; pre at reliability rel. _gc4 projects to value alpha .78 and
    test alpha .81 only if rel equals the .855 the key hard-codes: expected r_lat sqrt(.78 .81) sqrt(rel / .855)."""
    rng = np.random.default_rng(seed)
    A = rng.standard_normal(N)
    V = r_lat * A + np.sqrt(1 - r_lat ** 2) * rng.standard_normal(N)
    pre = noisy(A, rel, rng)
    cls = np.repeat(np.arange(N // 25), 25)
    r = P.v8e_stats(v8_dict(N, rng, cls, V, V, pre), pre, pre, pre)
    return r["V8E_r_value_pre_gc4"], r_lat * np.sqrt(0.78 * 0.81) * np.sqrt(rel / 0.855)


def effort_case(r_vs, b_v, b_s, seed):
    """Latent effort e = b_v v + b_s s + noise (standardised), r(v, s) = r_vs. The harness key regresses the effort readout
    (.80) on the value (.80) and self-concept (.85) readouts. Returns (harness, latent b_v by the same regression on latent
    variables)."""
    rng = np.random.default_rng(seed)
    v = rng.standard_normal(N)
    s = r_vs * v + np.sqrt(1 - r_vs ** 2) * rng.standard_normal(N)
    var_n = 1 - (b_v ** 2 + b_s ** 2 + 2 * b_v * b_s * r_vs)
    e = b_v * v + b_s * s + np.sqrt(var_n) * rng.standard_normal(N)
    n_wk = 36
    w = SimpleNamespace(opt_wk=(rng.random((N, n_wk)) < 0.5).astype(float), opt_n=rng.poisson(5, (N, W.N_DOMAINS)).astype(float),
                        pi=rng.standard_normal(N))
    v8 = dict(value_y2=v, beta_y2=s, effort_y2=e)
    pre = rng.standard_normal(N)
    r = P.v8e5_stats(w, v8, pre, pre, seed)
    X = np.column_stack([np.ones(N), z(v), z(s)])
    lat = float(np.linalg.lstsq(X, z(e), rcond=None)[0][1])
    return r["V8E5_effort_on_value_given_sc"], lat


def within_case(r_w, icc, seed, size=25):
    """Classes of `size`; P and value share a within-class latent correlation r_w; P has class ICC icc. The key reads
    within-class r of P at .90 and value at .70 (class means of the readouts removed). Expected r_w sqrt(.90 .70) times
    the within-class reliability: readout() scales its error to the total SD, so a class part lowers it (as in a source
    whose alpha is computed on the whole sample)."""
    rng = np.random.default_rng(seed)
    k = N // size
    cls = np.repeat(np.arange(k), size)
    Pw = rng.standard_normal(N)
    Vw = r_w * Pw + np.sqrt(1 - r_w ** 2) * rng.standard_normal(N)
    Pc = rng.standard_normal(k)[cls] * np.sqrt(icc / (1 - icc))
    Vc = rng.standard_normal(k)[cls] * 0.3
    Pv, Vv = Pw + Pc, Vw + Vc
    r = P.v8e_stats(v8_dict(N, rng, cls, Vv, Vv, rng.standard_normal(N), P_y2=Pv), rng.standard_normal(N),
                    rng.standard_normal(N), rng.standard_normal(N))
    def within_rel(a, var_tot, var_w):
        err = var_tot * (1 - a) / a
        return var_w / (var_w + err)
    vP, vV = 1 + icc / (1 - icc), 1 + 0.09
    exp = r_w * np.sqrt(within_rel(0.90, vP, 1.0) * within_rel(0.70, vV, 1.0))
    return r["V8E_r_P_value_within_a70"], exp, r_w * np.sqrt(0.90 * 0.70)


def planted():
    print("Level 3, planted worlds through patterns.v8e_stats / v8e5_stats (n 200,000)\n")
    print("A. V8E_ach_to_value on a latent CLPM (harness vs closed form; rel 1 = the latent pre-test)")
    for g4, phi, b in ((0.15, 0.55, 0.065), (0.36, 0.75, 0.09)):
        for rel in (1.0, 0.855):
            h, cf = ach_to_value_case(g4, phi, b, rel, 11)
            print(f"   g4 {g4:.2f} phi {phi:.2f} b {b:.3f} rel {rel:.3f}: harness {h:.4f}  closed form {cf:.4f}  ratio to b {h / b:.3f}")
    print("\nB. V8E_r_value_pre_gc4 projection (expected r_lat sqrt(.78 x .81) sqrt(rel/.855))")
    for rel in (0.855, 0.846, 0.91):
        h, ex = gc4_case(0.30, rel, 12)
        print(f"   r_lat .30, pre rel {rel:.3f}: gc4 {h:.4f}  expected {ex:.4f}  (at rel .855: {0.30 * np.sqrt(0.78 * 0.81):.4f})")
    print("\nC. The share form: does the harness key move with c_A when c_A's share is the only achievement channel?")
    for rho, Q0 in ((0.95, 0.55), (0.95, 0.65), (0.95, 0.75)):
        row = []
        for ca in (0.20, 0.25, 0.30):
            h, cf, g, gx = share_form_case(ca, rho, Q0, 0.855, 13)
            row.append(f"c_A {ca:.2f}: a2v {h:.4f} (cf {cf:.4f}), gc4 {g:.3f}")
        peak = np.sqrt(max(rho - Q0, 0) / (3 * rho))
        print(f"   rho {rho:.2f} Q0 {Q0:.2f} (peak c_A {peak:.2f}): " + "; ".join(row))
    print("\nD. V8E5_effort_on_value_given_sc: readouts (.80/.85/.80) against the latent regression (Guo 2016 is latent)")
    for r_vs, bv, bs in ((0.64, 0.35, -0.02), (0.64, 0.30, 0.05), (0.50, 0.35, -0.02)):
        h, lat = effort_case(r_vs, bv, bs, 14)
        print(f"   r(v,s) {r_vs:.2f} latent b_v {bv:.2f} b_s {bs:+.2f}: harness {h:.4f}  latent {lat:.4f}  ratio {h / lat:.3f}")
    print("\nE. V8E_r_P_value_within_a70 (within-class r of readouts at .90 / .70)")
    for r_w, icc in ((0.30, 0.21), (0.30, 0.0)):
        h, ex, nominal = within_case(r_w, icc, 15)
        print(f"   within r {r_w:.2f} ICC(P) {icc:.2f}: harness {h:.4f}  expected {ex:.4f}  nominal r sqrt(.9 .7) {nominal:.4f}")


def spent():
    tags = ["v8h", "v8hrf-ca0.25-av0.35-cp0.30-gs0.30", "v8hrf-ca0.20-av0.35-cp0.30-gs0.30"]
    keys = ["V8E_ach_to_value", "V8E_r_value_pre_gc4", "V8E_r_value_pre_exp", "V8E5_effort_on_value_given_sc",
            "V8E_r_effort_pre", "V8E_r_P_value_within_a70", "V8E_r_beta_pre", "V8E_r_value_beta", "V8E_stab_value"]
    D = {}
    for t in tags:
        fs = [os.path.join(HERE, "out", f"patterns-v7k-ee-{t}-seed{s}.json") for s in range(5)]
        if all(os.path.exists(f) for f in fs):
            D[t] = [json.load(open(f))["stats"] for f in fs]
    print("Stored spent-seed rows (5-seed mean, between-seed SD; paired difference from v8h with its SE)")
    for k in keys:
        base = np.array([x[k] for x in D["v8h"]])
        line = f"  {k:32s} v8h {base.mean():.4f} ({base.std(ddof=1):.4f})"
        for t in tags[1:]:
            if t in D:
                a = np.array([x[k] for x in D[t]])
                d = a - base
                line += f" | {t[6:12]} {a.mean():.4f} d {d.mean():+.4f} ({d.std(ddof=1) / np.sqrt(5):.4f})"
        print(line)
    sc = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(HERE, "out", "explore-selfconcept-v8h-seed[0-4].json")))]
    for y in ("year1", "year2"):
        for lv in ("latent", "observed"):
            v = np.array([x[y][lv]["DV1_r_maths_verbal"] for x in sc])
            print(f"  DV1_r_maths_verbal {y} {lv:8s} {v.mean():.4f} ({v.std(ddof=1):.4f})")
    lat = np.array([x["year2"]["latent"]["DV1_r_maths_verbal"] for x in sc])
    obs = np.array([x["year2"]["observed"]["DV1_r_maths_verbal"] for x in sc])
    print(f"  P2-SC as scored (year2 latent) {lat.mean():.4f}; margin to .25: {(0.25 - lat.mean()) / lat.std(ddof=1):.2f} SD")
    print(f"  year2 observed {obs.mean():.4f}; margin to .25: {(0.25 - obs.mean()) / obs.std(ddof=1):.2f} SD; "
          f"to DV1's .15: {(obs.mean() - 0.15) / obs.std(ddof=1):.2f} SD")


if __name__ == "__main__":
    if "--planted" in sys.argv:
        planted()
    if "--spent" in sys.argv:
        spent()
