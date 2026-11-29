"""Flight 2 Amendment 7: the DECOMPOSITION readout of the drop at a return. SECONDARY and report-only: it never
enters the verdict or any suffix. Design, prediction and floor rule were fixed in
out/ledger/prior-flight2-decomposition-1107.json before this file existed.

VERSION 2 (one bounded try; prior): the gap-time term is CONTINUOUS, GAP = log(1 + gap days), on
every row with a previous answer (the 1-6 h rows included), with no reference group; c_GAP = b_GAP x (mean log(1 + gap)
on return rows - on same rows). The separation of the boost from forgetting rests on their form: forgetting smooth
in log(1 + gap), a boost a step at the 1 h boundary. Positivity adds a third cell, rows last practised 1 h to 1 day
ago. v1's description follows; where v2 differs, these lines govern.

AMENDMENT 9 (M5): the labels are corrected. The boost term is "step at 1 h (a short-term boost, or forgetting
complete within a day: not separable)"; the gap term is "the log-dose part of the drop", not a bound on forgetting.
The prediction is WITHDRAWN (world.py forgets by hyperbolic decay to a floor; its split under this model was not
derived). The contribution sum is printed beside the readout's own plain T, and the floor record carries two
report-only forgetting-shape worlds (an exponential with a 1 d half-life, a power curve with exponent .5; 10 worlds
each), which do not decide the floor. Where these lines differ from the text below, they govern.

AMENDMENT 10 (condition 1): the boost label said "forgetting complete within a day", which the shape worlds
contradict: with no boost planted, an exponential forgetting with a 1-day half-life (half done at 1 day) read .644 as
the step and a power curve (29% lost at 1 day, 82% at 30 days) .385. The label now says the step takes the early part of
any forgetting curve steeper than the log dose, multi-day exponential and power forgetting included. Text only.

THE MODEL (v1). One OLS of Best-LR's residual (y - P) on three indicators, with fixed effects for the judged statistic's
cells (learner x row kind x first try x opportunity bin), on the rows with a previous answer on their pair, except
returns of 1-6 h (R5's construction keeps 6-24 h as the reference):
  START   one of a session's first 15 rows (a session breaks at 1 h), whatever the gap   -> settling in
  BOOST   the pair last practised under 1 h ago (within-session recent practice)          -> short-term boost
  RETURN  the pair last practised 1 day or more ago                                      -> gap time
Reference: the pair last practised 6-24 h ago, not at a session start.
Contributions to the drop T (return rows minus same rows, the judged statistic's two sides):
  c_START = b_START x (START share among return rows - START share among same rows),
  c_BOOST = -b_BOOST, c_RETURN = b_RETURN;   share_k = c_k / (c_START + c_BOOST + c_RETURN).
Learner bootstrap of the shares (2,000 draws, seed 0; per-learner cross-products and counts resampled).
LABELS. Gap time is "upper bound on forgetting; includes R1 (curriculum position, its floor failed), R2-R4 and R8-R11".
Time is not separated from intervening practice (R8: collinear). Curriculum position has no term (R1 v3 failed its
floor), so it sits in the leftover and is named there.

PREDICTION (the model's expectation; world.py has no session-start cost and no short-term boost): the settling-in and
boost shares' CIs cover 0 and the gap-time share's CI covers 1.

POSITIVITY (from structure): session-start rows that are not returns, and returns that are not session starts, each
>= 200 learners and >= 10,000 rows; else NOT READ (positivity).

THE FLOOR (spent half A only): three mixtures of planted shares (settling / boost / forgetting) 40/20/40, 0/0/100,
50/50/0. Components on flight 1's plain truth: settling -a_S on START rows; boost +a_B on BOOST rows; forgetting the
phi worlds' dose -phi log(1 + gap days) on every row with a previous answer. A component's planted share is its
contribution to the judged contrast of the truth, T(p_all - p_without_k), over the sum. Amplitudes are set from the
truth to the mixture, then scaled together so plain Best-LR T on the sizing world (seed 9001) reaches -.075 (up to 3
fits). 20 worlds per mixture (seeds 9001-9020), Best-LR out of fold. PASS if in at least 18 of 20 worlds per mixture
every planted share lies inside its CI, and on the 20 Best-LR null worlds each contribution c_k has a pooled t-CI
inside +-.005. Otherwise the readout reads NOT READ (floor).

DATA: spent algebra0607 half A (the re-flight cache and its null worlds; the rehearsal structure's fields) in --floor
and --positivity A; half B's structure-only cache in --positivity B (after G2). The scorer calls `read`.

    python3 flight2_decomp.py --floor [--workers 3]     # out/flight2-decomposition-floor.json
    python3 flight2_decomp.py --positivity A|B          # out/flight2-decomposition-positivity-<half>.json
    python3 flight2_decomp.py --selftest
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import flight2_rivals as FR  # noqa: E402  (pinned: inputs, cell_stat, the half-A frame, plant's truth)
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

TERMS = ("settling in", "boost", "gap time")
MIXTURES = {"40/20/40": (0.4, 0.2, 0.4), "0/0/100": (0.0, 0.0, 1.0), "50/50/0": (0.5, 0.5, 0.0)}
SEEDS = list(range(9001, 9021))
PASS_WORLDS = 18
TARGET = FR.REF_DEFICIT
EDGE = 0.005
FLOOR_REC = HERE / "out" / "flight2-decomposition-floor.json"
LEFTOVER_LABEL_V1 = ("upper bound on forgetting; includes R1 (curriculum position, its floor failed), R2-R4 and "
                  "R8-R11; time is not separated from intervening practice (R8, collinear)")
# Amendment 9 (M5): v2's labels corrected and its prediction withdrawn
LEFTOVER_LABEL = ("the log-dose part of the drop (not a bound on forgetting: forgetting of another shape loads on the "
                  "step and settling terms); it includes R1 (curriculum position, its floor failed), R2-R4, R6 and "
                  "R8-R11, and time is not separated from intervening practice (R8, collinear)")
BOOST_LABEL = ("step at 1 h (a short-term boost, or the early part of any forgetting curve steeper than the log dose, "
               "multi-day exponential and power forgetting included: not separable; with no boost planted, exponential "
               "forgetting with a 1-day half-life read .644 here and power forgetting .385)")   # Amendment 10 (c1)
PREDICTION = ("WITHDRAWN (Amendment 9, M5): world.py forgets by hyperbolic decay to a floor, not by a log dose, and "
              "its split under this model was not derived; the v1 prediction (boost and settling CIs cover 0, gap time "
              "covers 1) is not registered")
SHAPES = {"exponential, 1 d half-life": "exp1d", "power, exponent .5": "pow05"}       # report-only shape worlds (M5)
SHAPE_SEEDS = {"exp1d": list(range(9101, 9111)), "pow05": list(range(9201, 9211))}


def design(A):
    """VERSION 2: every row with a previous answer on its pair; START, BOOST (pair last practised under 1 h
    ago) and GAP = log(1 + gap days), continuous, with no reference group (v1's 6-24 h reference carried forgetting)."""
    g = A["g"]
    rows = A["prev"] >= 0
    X = np.stack([A["start"].astype(float), ((g >= 0) & (g < 1 / 24)).astype(float),
                  np.log1p(np.maximum(g, 0))], 1)
    return rows, X


def _sums(A, r):
    """Per-learner cross-products after demeaning within cells, and the START counts on the two sides."""
    rows, X = design(A)
    idx = np.flatnonzero(rows)
    code = A["u"][idx] * (int(A["key"].max()) + 1) + A["key"][idx]
    _, c = np.unique(code, return_inverse=True)
    c = c.ravel()
    nc = np.bincount(c)
    Xr, yr = X[idx], np.asarray(r, float)[idx]
    Xd = Xr - np.stack([np.bincount(c, Xr[:, j]) / nc for j in range(3)], 1)[c]
    yd = yr - (np.bincount(c, yr) / nc)[c]
    lu, li = np.unique(A["u"][idx], return_inverse=True)
    li = li.ravel()
    L = len(lu)
    XX = np.zeros((L, 3, 3))
    Xy = np.zeros((L, 3))
    for a in range(3):
        Xy[:, a] = np.bincount(li, Xd[:, a] * yd, L)
        for b in range(3):
            XX[:, a, b] = np.bincount(li, Xd[:, a] * Xd[:, b], L)
    # START shares on the judged statistic's two sides (per learner, for the bootstrap)
    pos = {u_: j for j, u_ in enumerate(lu)}
    lu_all = np.array([pos.get(u_, -1) for u_ in range(A["nl"])])
    cnt = {}
    lgap = np.log1p(np.maximum(A["g"], 0))
    for nm, m in (("ng", A["gap"]), ("ns", A["same"])):
        lj = lu_all[A["u"][m]]
        ok = lj >= 0
        cnt[nm] = np.bincount(lj[ok], minlength=L).astype(float)
        cnt[nm + "s"] = np.bincount(lj[ok], A["start"][m][ok].astype(float), L)
        cnt[nm + "l"] = np.bincount(lj[ok], lgap[m][ok], L)          # v2: log(1 + gap) summed on each side
    return {"XX": XX, "Xy": Xy, "L": L, "rows": int(rows.sum()), **cnt}


def _estimate(S, w):
    b = np.linalg.solve(np.tensordot(w, S["XX"], 1), w @ S["Xy"])
    ds = (w @ S["ngs"]) / (w @ S["ng"]) - (w @ S["nss"]) / (w @ S["ns"])
    dl = (w @ S["ngl"]) / (w @ S["ng"]) - (w @ S["nsl"]) / (w @ S["ns"])        # v2: c_GAP = b_GAP x dl
    c = np.array([b[0] * ds, -b[1], b[2] * dl])
    return c, c / c.sum()


def decompose(A, r):
    """{contributions, shares} with learner-bootstrap CIs (2,000, seed 0)."""
    S = _sums(A, r)
    c0, s0 = _estimate(S, np.ones(S["L"]))
    rng = np.random.default_rng(FR.SEED)
    cs, ss = [], []
    for _ in range(FR.N_BOOT):
        w = np.bincount(rng.integers(0, S["L"], S["L"]), minlength=S["L"]).astype(float)
        try:
            c, s_ = _estimate(S, w)
        except np.linalg.LinAlgError:
            c, s_ = np.full(3, np.nan), np.full(3, np.nan)
        cs.append(c)
        ss.append(s_)
    cs, ss = np.array(cs), np.array(ss)
    ci = lambda a, j: [float(np.nanpercentile(a[:, j], 2.5)), float(np.nanpercentile(a[:, j], 97.5))]  # noqa: E731
    own = FR.plain_T(A, r)                       # M5: the contribution sum against the readout's own T
    return {"contributions": {t: {"T": float(c0[j]), "ci": ci(cs, j)} for j, t in enumerate(TERMS)},
            "shares": {t: {"T": float(s0[j]), "ci": ci(ss, j)} for j, t in enumerate(TERMS)},
            "drop_model": float(c0.sum()), "contribution_sum": float(c0.sum()), "own_plain_T": own["T"],
            "own_plain_T_ci": own["ci"], "learners": int(S["L"]), "rows": S["rows"]}


def positivity_cells(A):
    start, ret = A["start"], A["g"] >= 1.0
    out = {}
    mid = (A["g"] >= 1 / 24) & (A["g"] < 1.0)               # v2: the rows that separate a step at 1 h from the curve
    for nm, m in (("session starts that are not returns", start & ~ret), ("returns that are not session starts",
                                                                          ret & ~start),
                  ("rows last practised 1 h to 1 day ago (v2)", mid)):
        out[nm] = {"learners": int(len(np.unique(A["u"][m]))), "rows": int(m.sum())}
    out["positive"] = all(v["learners"] >= FR.MIN_LEARNERS and v["rows"] >= FR.MIN_ROWS for v in out.values()
                          if isinstance(v, dict))
    return out


def _f3(v):
    return f"{v:+.3f}"


def string_of(res):
    if "not_read" in res:
        return f"DECOMPOSITION: NOT READ ({res['not_read']})"
    s = res["shares"]
    return ("DECOMPOSITION: " + ", ".join(
        f"{lab} {_f3(s[t]['T'])} [{_f3(s[t]['ci'][0])}, {_f3(s[t]['ci'][1])}]"
        for t, lab in zip(TERMS, ("settling in", "step at 1 h", "log-dose part"))))


_N3 = r"[+-]\d\.\d{3}"
GRAMMAR = (rf"^DECOMPOSITION: (settling in {_N3} \[{_N3}, {_N3}\], step at 1 h {_N3} \[{_N3}, {_N3}\], log-dose part "
           rf"{_N3} \[{_N3}, {_N3}\]|NOT READ \((floor|positivity|{FR._ERR})\))$")      # A9 (M5): labels
# G2 m6 (the never-emitted NOT READ (fields) dropped) and m2 (NOT READ (error: <type>))


def floor_status(committed=None, at_code=None):
    if not FLOOR_REC.exists():
        return False, "decomposition floor record missing"
    if committed is not None and not committed(FLOOR_REC):
        return False, "decomposition floor record not committed unchanged"
    if at_code is not None:
        ok, why = at_code(FLOOR_REC, ((layout.MODEL_REL + '/flight2_decomp.py'),
                                      (layout.MODEL_REL + '/flight2_rivals.py')))
        if not ok:
            return False, why
    rec = json.loads(FLOOR_REC.read_text())
    return rec.get("verdict") == "DECOMPOSITION FLOOR: PASS", f"{FLOOR_REC.name}: {rec.get('verdict')}"


def read(A, r_blr, floor_pass):
    """The secondary readout with its gates (positivity, then floor); report only."""
    try:                                         # (G2 m2): an exception here never ends the reading
        pc = positivity_cells(A)
        res = decompose(A, r_blr)
    except Exception as e:
        why = f"error: {type(e).__name__}"
        return {"not_read": why, "error": repr(e)[:300], "prediction": PREDICTION, "leftover_label": LEFTOVER_LABEL,
                "role": "SECONDARY, report only: never in the verdict or a suffix",
                "string": f"DECOMPOSITION: NOT READ ({why})"}
    if not pc["positive"]:
        out = {"not_read": "positivity", **res}
    elif not floor_pass:
        out = {"not_read": "floor", **res}
    else:
        out = dict(res)
    out.update(positivity=pc, prediction=PREDICTION, leftover_label=LEFTOVER_LABEL, boost_label=BOOST_LABEL,
               role="SECONDARY, report only: never in the verdict or a suffix")
    out["string"] = string_of(out)
    return out


# ---------------------------------------------------------------- the floor (spent half A)
def forgetting_curve(g, shape="log"):
    """The planted forgetting's shape in gap days: the floor's log dose; the M5 report-only shapes (an exponential
    with a 1 d half-life, a power curve with exponent .5), each 0 at no gap and rising with the gap."""
    g = np.maximum(g, 0)
    if shape == "log":
        return np.log1p(g)
    if shape == "exp1d":
        return 1 - 2.0 ** (-g / 1.0)
    if shape == "pow05":
        return 1 - (1 + g) ** -0.5
    raise ValueError(shape)


def components(A, aS, aB, phi, shape="log"):
    hp = A["prev"] >= 0
    S = -aS * A["start"]
    B = aB * ((A["g"] >= 0) & (A["g"] < 1 / 24))
    G = -phi * np.where(hp, forgetting_curve(A["g"], shape), 0.0)
    return S, B, G


def truth_shares(A, lg, amps, shape="log"):
    """Each component's contribution to the judged contrast of the truth, T(p_all - p_without_k), and the shares."""
    comps = components(A, *amps, shape=shape)
    sig = lambda x: 1 / (1 + np.exp(-x))  # noqa: E731
    p_all = sig(lg + sum(comps))
    T = []
    for k in range(3):
        p_wo = sig(lg + sum(c for j, c in enumerate(comps) if j != k))
        D = FR.cell_stat(A["u"], A["key"], A["gap"], A["same"], p_all - p_wo, None, A["nl"])["D"]
        T.append(float(np.nanmean(D)))
    T = np.array(T)
    return T, (T / T.sum() if abs(T.sum()) > 0 else np.full(3, np.nan)), p_all


def amplitudes(A, lg, mix, shape="log"):
    """Amplitudes with truth shares equal to `mix` (fixed point on the truth; no fit)."""
    unit = []
    for k in range(3):
        a = [0.0, 0.0, 0.0]
        a[k] = 0.3
        unit.append(abs(truth_shares(A, lg, a, shape)[0][k]) / 0.3)    # |contribution| per unit amplitude
    amps = np.array([m / u if m > 0 else 0.0 for m, u in zip(mix, unit)]) * 0.05
    for _ in range(4):
        T, sh, _ = truth_shares(A, lg, amps, shape)
        amps = np.array([a * (m / s) if (m > 0 and s > 0) else 0.0 for a, m, s in zip(amps, mix, sh)])
    return amps


def _world(mix_name, scale, seed, shape="log"):
    os.nice(19)
    import flight2_floor as FL
    df, Q, ctx, struct = FR.halfA_inputs()
    A = FR.inputs(df, ctx, struct)
    _, R, _, _ = FL.libs()
    y0, pt = R.truth(df, "plain", seed)
    lg = np.log(pt / (1 - pt))
    mix = MIXTURES[mix_name] if shape == "log" else (0.0, 0.0, 1.0)
    amps = amplitudes(A, lg, mix, shape) * scale
    T, sh, p_all = truth_shares(A, lg, amps, shape)
    y = (np.random.default_rng(seed + 70000).random(A["n"]) < p_all).astype(np.int32)
    pred, iters = FL.fit_world(df, Q, y)
    fp = FR.SCR2 / "decomp-floor" / f"{mix_name.replace('/', '-').replace(' ', '_').replace(',', '')}-{shape}-s{seed}-x{scale:.4f}.npz"
    fp.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(fp, y=y, pred=pred, iters=np.array(iters), shares=sh, T=T, amps=amps)
    return mix_name, scale, seed, str(fp)


def floor(workers=3):
    from concurrent.futures import ProcessPoolExecutor
    import flight2
    import flight2_floor as FL
    _, R, _, _ = FL.libs(FR.HALF_A_CACHE)
    df, Q, ctx, struct = FR.halfA_inputs()
    A = FR.inputs(df, ctx, struct)
    rec = {"rule": "flight 2 Amendments 8 and 9 (M5): the decomposition v2 floor on spent half A ("
                   "the rule as v1's, A7.2), with the two report-only forgetting-shape worlds (prior; "
                   "they do not decide the floor); v1's record kept as out/flight2-decomposition-floor-v1.json",
           "target": TARGET, "mixtures": {}, "positivity_halfA": positivity_cells(A)}
    scale = {m: [1.0] for m in MIXTURES}
    with ProcessPoolExecutor(max_workers=min(3, workers)) as ex:
        for step in range(3):                                    # sizing on seed 9001
            jobs = [m for m in MIXTURES if "sized" not in rec["mixtures"].get(m, {})]
            if not jobs:
                break
            for m, sc, sd, fp in ex.map(_world, jobs, [scale[m][-1] for m in jobs], [SEEDS[0]] * len(jobs)):
                z = np.load(fp)
                T = FR.plain_T(FR.inputs(df, ctx, struct), z["y"] - z["pred"])["T"]
                mr = rec["mixtures"].setdefault(m, {"sizing": []})
                mr["sizing"].append({"scale": sc, "plain_T": T})
                if T <= TARGET or step == 2:
                    mr["sized"] = bool(T <= TARGET)
                    mr["scale"] = sc
                else:
                    scale[m].append(float(sc * (TARGET / T if T < 0 else 3.0) * 1.1))
        jobs = [(m, rec["mixtures"][m]["scale"], sd) for m in MIXTURES for sd in SEEDS]
        files = list(ex.map(_world, *zip(*jobs)))
    for m in MIXTURES:
        W = []
        for mm, sc, sd, fp in files:
            if mm != m:
                continue
            z = np.load(fp)
            d = decompose(A, z["y"] - z["pred"])
            inside = [bool(d["shares"][t]["ci"][0] <= z["shares"][j] <= d["shares"][t]["ci"][1])
                      for j, t in enumerate(TERMS)]
            W.append({"seed": sd, "planted_shares": [float(x) for x in z["shares"]],
                      "estimated": {t: d["shares"][t] for t in TERMS}, "inside": inside, "all_inside": all(inside),
                      "converged": bool((z["iters"] < 1000).all()), "contribution_sum": d["contribution_sum"],
                      "own_plain_T": d["own_plain_T"]})
        k = sum(w["all_inside"] for w in W)
        rec["mixtures"][m].update(worlds=W, worlds_all_inside=k, pass_=bool(k >= PASS_WORLDS))
    # M5: the report-only forgetting-shape worlds (pure forgetting of another shape), sized as the mixtures
    rec["shapes"] = {}
    with ProcessPoolExecutor(max_workers=min(3, workers)) as ex:
        for name, sh_ in SHAPES.items():
            seeds = SHAPE_SEEDS[sh_]
            sc, sizing = 1.0, []
            for step in range(3):
                _, _, _, fp = ex.submit(_world, "0/0/100", sc, seeds[0], sh_).result()
                z = np.load(fp)
                T = FR.plain_T(A, z["y"] - z["pred"])["T"]
                sizing.append({"scale": sc, "plain_T": T})
                if T <= TARGET or step == 2:
                    break
                sc = float(sc * (TARGET / T if T < 0 else 3.0) * 1.1)
            files_s = list(ex.map(_world, ["0/0/100"] * len(seeds), [sc] * len(seeds), seeds, [sh_] * len(seeds)))
            W = []
            for _, _, sd, fp in files_s:
                z = np.load(fp)
                d = decompose(A, z["y"] - z["pred"])
                W.append({"seed": sd, "planted_shares": [float(x) for x in z["shares"]],
                          "estimated": {t: d["shares"][t] for t in TERMS}, "contribution_sum": d["contribution_sum"],
                          "own_plain_T": d["own_plain_T"]})
            est = np.array([[w["estimated"][t]["T"] for t in TERMS] for w in W])
            rec["shapes"][name] = {"report_only": True, "sizing": sizing, "scale": sc, "worlds": W,
                                   "mean_estimated_shares": dict(zip(TERMS, est.mean(0).tolist())),
                                   "mean_contribution_sum": float(np.mean([w["contribution_sum"] for w in W])),
                                   "mean_own_plain_T": float(np.mean([w["own_plain_T"] for w in W]))}
    nul = [decompose(A, np.load(p)["y"] - np.load(p)["pred"]) for _, _, p in FL.halfA_worlds()]
    pooled = {t: R.pooled([n["contributions"][t]["T"] for n in nul]) for t in TERMS}
    cent = all(-EDGE <= pooled[t]["ci"][0] and pooled[t]["ci"][1] <= EDGE for t in TERMS)
    rec["nulls_pooled_contributions"] = pooled
    rec["nulls_centred"] = bool(cent)
    ok = cent and all(v.get("pass_") for v in rec["mixtures"].values())
    rec.update(code_sha256=flight2.code_hashes(), run_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               verdict="DECOMPOSITION FLOOR: PASS" if ok else "DECOMPOSITION FLOOR: FAIL")
    FLOOR_REC.write_text(json.dumps(rec, indent=1, default=float) + "\n")
    print(rec["verdict"], {m: v["worlds_all_inside"] for m, v in rec["mixtures"].items()}, "nulls", cent)
    return rec


def positivity(half):
    FR.refuse_tracked(HERE / "out" / f"flight2-decomposition-v2-positivity-{half}.json")   # m5; v2 file
    df, Q, ctx, struct = FR.structure_inputs(half)
    A = FR.inputs(df, ctx, struct)
    out = {"half": half, "cells": positivity_cells(A)}
    (HERE / "out" / f"flight2-decomposition-v2-positivity-{half}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    return out


def selftest():
    import re
    chk = {}
    df, Q, ctx, struct = FR.halfA_inputs()
    A = FR.inputs(df, ctx, struct)
    rng = np.random.default_rng(5)
    rows, X = design(A)
    # a synthetic residual with known coefficients is recovered (the cell fixed effects absorb a cell offset)
    b = np.array([-0.05, 0.03, -0.04])            # v2: the third column is log(1 + gap days)
    r = X @ b + 0.01 * A["key"] + rng.normal(0, 0.3, A["n"])
    S = _sums(A, r)
    bh = np.linalg.solve(S["XX"].sum(0), S["Xy"].sum(0))
    chk["OLS within cells recovers planted coefficients (+-.005)"] = bool(np.all(np.abs(bh - b) < 0.005))
    d = decompose(A, r)
    chk["shares sum to 1"] = abs(sum(d["shares"][t]["T"] for t in TERMS) - 1) < 1e-9
    lg_ = np.log1p(np.maximum(A["g"], 0))
    dl = lg_[A["gap"]].mean() - lg_[A["same"]].mean()
    chk["v2: c_BOOST = -b_BOOST and c_GAP = b_GAP x (mean log gap on return rows - on same rows)"] = (
        abs(d["contributions"]["boost"]["T"] + bh[1]) < 1e-12 and abs(d["contributions"]["gap time"]["T"] - bh[2] * dl) <
        1e-3 * abs(bh[2] * dl))
    rows_, X_ = design(A)
    chk["v2: every row with a previous answer, the gap term continuous"] = bool(
        rows_.sum() == (A["prev"] >= 0).sum() and len(np.unique(X_[rows_, 2])) > 100)
    chk["the string is in the grammar"] = bool(re.match(GRAMMAR, string_of(d)))
    chk["NOT READ strings in the grammar; an unknown reason refused"] = bool(
        re.match(GRAMMAR, "DECOMPOSITION: NOT READ (floor)")) and not re.match(GRAMMAR, "DECOMPOSITION: NOT READ (x)")
    pc = positivity_cells(A)
    chk["positivity cells counted"] = all(pc[k]["rows"] > 0 for k in pc if isinstance(pc[k], dict))
    y0, pt = FR._libs()[2].truth(df, "plain", 9001)
    lg = np.log(pt / (1 - pt))
    for m, mix in MIXTURES.items():
        amps = amplitudes(A, lg, mix)
        _, sh, _ = truth_shares(A, lg, amps)
        T, _, _ = truth_shares(A, lg, amps)
        chk[f"amplitudes reach mixture {m} on the truth (+-.02)"] = bool(np.all(np.abs(sh - np.array(mix)) < 0.02))
        chk[f"mixture {m}: amplitudes >= 0 and every planted component a drop (T_k <= 0, total < 0)"] = bool(
            np.all(amps >= 0) and np.all(T <= 1e-12) and T.sum() < 0)
    chk["m6: NOT READ (fields) refused; m2: NOT READ (error: <type>) accepted"] = (
        not re.match(GRAMMAR, "DECOMPOSITION: NOT READ (fields)")
        and bool(re.match(GRAMMAR, "DECOMPOSITION: NOT READ (error: LinAlgError)")))
    real = globals()["decompose"]
    try:
        globals()["decompose"] = lambda *a_, **k_: (_ for _ in ()).throw(np.linalg.LinAlgError("singular"))
        re_ = read(A, r, True)
    finally:
        globals()["decompose"] = real
    chk["m2: an exception in the estimate reads NOT READ (error: LinAlgError)"] = (
        re_["string"] == "DECOMPOSITION: NOT READ (error: LinAlgError)")
    g_ = np.array([0.0, 0.01, 0.5, 1.0, 7.0, 60.0])
    chk["A9 M5: the three forgetting curves are 0 at no gap and rise with it"] = all(
        abs(forgetting_curve(g_, sh)[0]) < 1e-12 and bool(np.all(np.diff(forgetting_curve(g_, sh)) > 0))
        for sh in ("log", "exp1d", "pow05"))
    chk["A9 M5, A10 c1: prediction withdrawn; labels corrected (the step label as the shape worlds show); strings use them"] = (
        PREDICTION.startswith("WITHDRAWN") and "not a bound on forgetting" in LEFTOVER_LABEL
        and BOOST_LABEL.startswith("step at 1 h") and "within a day" not in BOOST_LABEL
        and all(x in BOOST_LABEL for x in ("steeper than the log dose", "multi-day", ".644", ".385"))
        and "step at 1 h" in string_of(d) and "log-dose part" in string_of(d)
        and "upper bound" not in string_of(d))
    rd = read(A, r, False)
    chk["a failed floor reads NOT READ (floor); the record keeps the numbers"] = (
        rd["string"] == "DECOMPOSITION: NOT READ (floor)" and "shares" in rd)
    chk = {k: bool(v) for k, v in chk.items()}
    ok = all(chk.values())
    print(json.dumps({"selftest": "PASS" if ok else "FAIL", "checks": chk, "positivity_halfA": pc}, indent=1,
                     default=lambda o: o.item()))
    return 0 if ok else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["--floor"]:
        floor(int(a[a.index("--workers") + 1]) if "--workers" in a else 3)
        sys.exit(0)
    if a[:1] == ["--positivity"]:
        positivity(a[1])
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
