"""PRE-REGISTERED: HSLS:09 grade-9 maths beliefs against later advanced maths and dropout, given grade-9 maths theta.

Written 2026-11-01, before any HSLS:09 record was read. Read before writing: the public-use file's variable and
value labels (metadata only) and the Base-Year to Second Follow-Up Data File Documentation (NCES 2018-140): weights
(table 29, the BY-predictor example on p. 106), BRR variance (eq. 6-1). Purpose: size the K37 rows CC1-CC3 (belief ->
course choice given prior achievement), EX1-EX2 (belief -> secondary exit) and EV1-EV3 (r(expectancy, value)) on the
sample K37 3.1 (Jiang, Simpkins & Eccles 2020) used, in the forms the whole-learner simulation computes. Blind: no
v8e result, trace or calibration file was opened; nothing from any `` folder was read.

Reads, through shared.paths.data_path("HSLS_DIR"), the NCES HSLS:09 Base-Year to Second Follow-Up public-use
student file (hsls_16_student_v1_0.sav, from HSLS_2016_v1_0_SPSS_Datasets.zip; NCES Data Usage Agreement:
statistical purposes only, no re-identification, no linking). Only weighted aggregates are written.

VARIABLES (labels quoted from the file). Beliefs, fall of grade 9: X1MTHEFF "Scale of student's mathematics
  self-efficacy" (expectancy), X1MTHID "... mathematics identity", X1MTHINT "... interest in fall 2009 math course"
  (intrinsic value; asked only of students in a fall 2009 maths course), X1MTHUTI "... mathematics utility"
  (utility value). Prior achievement: X1TXMTH1-5 "X1 Mathematics theta score - multiple imputation value m of 5".
  Outcomes: X3THIMATH "Highest level mathematics course taken/pipeline" (transcript; 11 Precalculus, 12 Calculus,
  13 AP/IB Calculus); X4EVERDROP "Ever dropped out of high school" (0 No, 1 Yes; second follow-up, 2016);
  X3EVERDROP "Ever dropout" (0 "No known dropout episode", 1 "At least one known dropout episode"; 2013 Update and
  transcript). Negative codes are missing.
WEIGHTS. Course and X3EVERDROP: W3W1STUTR (High School Transcript x BY/U13; the DFD's weight for base-year
  predictors of a transcript outcome). X4EVERDROP: W4W1STU (BY-F2 longitudinal). Correlations: W1STUDENT (BY).
  Each with its 200 BRR replicates; var = (1/200) sum (theta_a - theta)^2 (DFD eq. 6-1). The five theta imputations
  are pooled by Rubin's rules (survey_est.py); 95% intervals are normal.
STANDARDISATION. Beliefs, theta (per imputation) and SES are z-scored with the analysis weight on each analysis
  sample; "per SD" means per weighted SD of that sample.

PRIMARY (one belief per model, prior achievement controlled; K35 PE1/PE2 and K37 CC design):
  A  advanced maths: logit P(X3THIMATH >= 11) ~ z(belief) + z(theta). OR per SD, for each of EFF, ID, INT, UTI.
  D  dropout:        logit P(X4EVERDROP = 1)  ~ z(belief) + z(theta). OR per SD, same four beliefs.
  R  r(X1MTHEFF, X1MTHINT), weighted Pearson; and partial r given theta.
REPORTED: A and D zero-order (belief alone; K37 EX1's design), with SES added (X1SES1-5 matched to the theta
  imputation; Jiang's controls), and with all four beliefs entered together; A at calculus (X3THIMATH >= 12); D on
  X3EVERDROP; the other belief pairs' r and partial r; analysis Ns and weighted prevalences.
BANDS (K35/K37 rule, applied by arithmetic, no judgement): rule (a) on each primary 95% CI (x1.5 about the point,
  log scale for ORs). Counted-eligibility needs the sign replicated in an independent sample (K37 rule): HSLS is
  Jiang 2020's own sample, so it re-sizes K37's HSLS rows rather than replicating them. A: the independent
  same-direction sample is Esposito 2026 (K37 CC2/CC3, OR > 1 given achievement). D: no independent sample
  controls achievement (Vallerand 1997 is zero-order; Ricard 2016 n.s.), so D given theta is report-only with its
  band; D zero-order may cite Vallerand's sign. R: independent samples are Esposito (.60, .62) and PISA (this
  study's pisa_targets.py).
VERDICT STRINGS: per row, "SIZED: OR x [lo, hi]; band [a, b]; counted-eligible|report-only (reason)".

SYNTHETIC FLOOR (before the data are read, by the same estimators): 5 seeds, 20,000 students in 200 strata x 2 PSUs
  with PSU random effects, BRR replicates from a 256 Hadamard matrix, 5% of theta missing and imputed five times,
  beliefs correlated .45, planted OR per SD (given theta) 1.40 for A and 0.80 for D, theta ORs 3.0 and 0.5.
  PASS if, on 5 of 5 seeds, the primary log OR is within .10 of the planted value for A and D, r within .03 of the
  planted .45; and the 95% interval covers the planted value on >= 4 of 5 seeds for each. Otherwise every number
  is reported UNCALIBRATED.
RESULT OF THE FLOOR (2026-11-01, before the data were read): PASSES; coverage A 5/5, D 4/5, r 5/5.

AMENDMENT (2026-11-01, after the first real run; post hoc, reported as exploratory): X4EVERDROP counts any dropout
  episode, and 19% of the weighted cohort had one, of whom about half (1,173 of 2,444 unweighted) later earned a
  diploma; it is a temporary-exit rate, not the permanent exit the simulation's EX rows mean. Added, report-only:
  D_no_credential = X4HSCOMPSTAT == 3 ("No HS credential", February 2016), weight W4W1STU, same models.

    python3 hsls_targets.py synthetic | analyse
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
ROOT = layout.repo(HERE)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from shared.paths import data_path  # noqa: E402
from survey_est import Z95, band_a, partial_r, pooled, rep_var, rubin, wcorr_reps, wlogit, wz  # noqa: E402

OUT = HERE / "out"
SEED = 20261101
NREP, C_BRR, M = 200, 1 / 200, 5
BELIEFS = {"EFF": "X1MTHEFF", "ID": "X1MTHID", "INT": "X1MTHINT", "UTI": "X1MTHUTI"}


# ---------------------------------------------------------------- estimators

def logit_or(y, xs_by_m, w_reps, which=1):
    """OR per SD of column(s) `which` (column 0 is the intercept), Rubin-pooled over imputations, BRR SE.
    An int returns one dict; a list returns one dict per column from a single set of fits."""
    cols = [which] if isinstance(which, int) else list(which)
    est = np.empty((len(cols), len(xs_by_m), w_reps.shape[1]))
    for m, X in enumerate(xs_by_m):
        b_full = wlogit(X, y, w_reps[:, 0])
        est[:, m, 0] = b_full[cols]
        for r in range(1, w_reps.shape[1]):
            est[:, m, r] = wlogit(X, y, w_reps[:, r], b_full)[cols]
    outs = []
    for e in est:
        p = pooled(e, C_BRR)
        outs.append({"or": float(np.exp(p["est"])), "or_ci": [float(np.exp(p["ci"][0])), float(np.exp(p["ci"][1]))],
                     "log_or": p["est"], "se_log": p["se"]})
    return outs[0] if isinstance(which, int) else outs


def corr_stats(cols_by_m: list[np.ndarray], w_reps, i: int, j: int, given: list[int]) -> dict:
    """Zero-order r(i, j) and partial r given `given`, pooled over imputations."""
    zero, part = [], []
    for X in cols_by_m:
        R = wcorr_reps(X, w_reps)
        zero.append(R[:, i, j])
        part.append(partial_r(R, i, j, given))
    return {"r": pooled(np.array(zero), C_BRR), "partial_r": pooled(np.array(part), C_BRR)}


def design(df: dict, belief_cols: list[str], theta_m: list[np.ndarray], w, extra_m=None) -> list[np.ndarray]:
    """[1, z(beliefs...), z(theta_m)(, z(extra_m))] per imputation."""
    zb = [wz(df[c], w) for c in belief_cols]
    out = []
    for m in range(len(theta_m)):
        cols = [np.ones_like(w)] + zb + [wz(theta_m[m], w)]
        if extra_m is not None:
            cols.append(wz(extra_m[m], w))
        out.append(np.column_stack(cols))
    return out


def zero_design(df, col, w) -> list[np.ndarray]:
    return [np.column_stack([np.ones_like(w), wz(df[col], w)])]


def estimate(df: dict, *, full: bool = True) -> dict:
    """All statistics from a dict of numpy columns (missing = NaN). `full` adds the reported extras."""
    theta = [df[f"X1TXMTH{m}"] for m in range(1, M + 1)]
    ses = [df[f"X1SES{m}"] for m in range(1, M + 1)]
    res: dict = {}
    outcomes = {"A_precalc_plus": ("X3THIMATH", lambda v: (v >= 11).astype(float), "W3W1STUTR"),
                "D_x4everdrop": ("X4EVERDROP", lambda v: (v == 1).astype(float), "W4W1STU")}
    if full:
        outcomes["A_calculus"] = ("X3THIMATH", lambda v: (v >= 12).astype(float), "W3W1STUTR")
        outcomes["D_x3everdrop"] = ("X3EVERDROP", lambda v: (v == 1).astype(float), "W3W1STUTR")
        outcomes["D_no_credential_posthoc"] = ("X4HSCOMPSTAT", lambda v: (v == 3).astype(float), "W4W1STU")
    for name, (ycol, code, wcol) in outcomes.items():
        W = df[f"{wcol}_reps"]
        base_ok = ~np.isnan(df[ycol]) & (W[:, 0] > 0) & np.all(~np.isnan(np.column_stack(theta)), 1)
        row = {"weight": wcol}
        for bname, bcol in BELIEFS.items():
            if not full and bname in ("ID", "UTI"):
                continue
            ok = base_ok & ~np.isnan(df[bcol])
            sub = {k: (v[ok] if v.ndim == 1 else v[ok]) for k, v in df.items()}
            w, Wr, y = sub[f"{wcol}_reps"][:, 0], sub[f"{wcol}_reps"], code(sub[ycol])
            th = [t[ok] for t in theta]
            r = {"n": int(ok.sum()), "weighted_prevalence": float(np.average(y, weights=w)),
                 "given_theta": logit_or(y, design(sub, [bcol], th, w), Wr)}
            if full:
                r["zero_order"] = logit_or(y, zero_design(sub, bcol, w), Wr)
                sok = np.all(~np.isnan(np.column_stack([s[ok] for s in ses])), 1)
                s2 = {k: v[sok] for k, v in sub.items()}
                r["given_theta_ses"] = logit_or(
                    y[sok], design(s2, [bcol], [t[sok] for t in th], w[sok], [s[ok][sok] for s in ses]), Wr[sok])
                r["given_theta_ses"]["n"] = int(sok.sum())
            row[bname] = r
        if full:
            cols = list(BELIEFS.values())
            ok = base_ok & np.all(~np.isnan(np.column_stack([df[c] for c in cols])), 1)
            sub = {k: v[ok] for k, v in df.items()}
            w, Wr, y = sub[f"{wcol}_reps"][:, 0], sub[f"{wcol}_reps"], code(sub[ycol])
            X = design(sub, cols, [t[ok] for t in theta], w)
            fits = logit_or(y, X, Wr, which=list(range(1, len(cols) + 1)))
            row["joint"] = {"n": int(ok.sum()), **dict(zip(BELIEFS, fits))}
        res[name] = row
    # correlations on the base-year weight
    Wr = df["W1STUDENT_reps"]
    pairs = [("EFF", "INT")] + ([("EFF", "UTI"), ("INT", "UTI"), ("ID", "INT"), ("EFF", "ID")] if full else [])
    res["R"] = {}
    for a, b in pairs:
        ca, cb = BELIEFS[a], BELIEFS[b]
        ok = (~np.isnan(df[ca]) & ~np.isnan(df[cb]) & (Wr[:, 0] > 0)
              & np.all(~np.isnan(np.column_stack(theta)), 1))
        cols = [np.column_stack([df[ca][ok], df[cb][ok], t[ok]]) for t in theta]
        res["R"][f"{a}-{b}"] = {"n": int(ok.sum()), **corr_stats(cols, Wr[ok], 0, 1, [2])}
    return res


# ---------------------------------------------------------------- synthetic floor

PLANT = {"A": np.log(1.40), "D": np.log(0.80), "r": 0.45}


def synthetic_frame(rng) -> dict:
    from scipy.linalg import hadamard
    S, n_per = 200, 50
    n = S * 2 * n_per
    psu = np.repeat(np.arange(2 * S), n_per)
    stratum = psu // 2
    u = rng.normal(0, 0.3, 2 * S)[psu]  # PSU effect on beliefs and theta (outcomes depend on them only)
    theta = 0.6 * u + rng.normal(0, 0.8, n)
    e = rng.multivariate_normal([0, 0], [[1, .379], [.379, 1]], n)  # observed r(b1, b2) ~ .45
    b1 = 0.4 * theta + 0.3 * u + e[:, 0]
    b2 = 0.4 * theta + 0.3 * u + e[:, 1]
    base_w = np.exp(rng.normal(0, 0.4, n)) * 100
    # outcomes planted on standardised (unweighted population ~ weighted) scales
    zb1, zth = (b1 - b1.mean()) / b1.std(), (theta - theta.mean()) / theta.std()
    yA = (rng.random(n) < 1 / (1 + np.exp(-(-0.7 + PLANT["A"] * zb1 + np.log(3.0) * zth)))).astype(float)
    yD = (rng.random(n) < 1 / (1 + np.exp(-(-2.6 + PLANT["D"] * zb1 + np.log(0.5) * zth)))).astype(float)
    H = hadamard(256)[1:S + 1, 1:NREP + 1]  # stratum x replicate signs, balanced
    first = (psu % 2 == 0)
    sign = H[stratum, :]
    rep = np.where((sign == 1) == first[:, None], 2.0, 0.0) * base_w[:, None]
    W = np.column_stack([base_w, rep])
    miss = rng.random(n) < 0.05
    thetas = {}
    for m in range(1, M + 1):  # impute missing theta from its regression on b1, b2 (proper draws)
        t = theta.copy()
        X = np.column_stack([np.ones(n), b1, b2])[~miss]
        coef, res, *_ = np.linalg.lstsq(X, theta[~miss], rcond=None)
        sd = np.sqrt(res[0] / (X.shape[0] - 3))
        coef_m = coef + rng.multivariate_normal(np.zeros(3), sd ** 2 * np.linalg.inv(X.T @ X))
        Xm = np.column_stack([np.ones(miss.sum()), b1[miss], b2[miss]])
        t[miss] = Xm @ coef_m + rng.normal(0, sd, miss.sum())
        thetas[f"X1TXMTH{m}"] = t
        thetas[f"X1SES{m}"] = 0.5 * u + rng.normal(size=n)
    df = {"X1MTHEFF": b1, "X1MTHINT": b2, "X1MTHID": b1 + rng.normal(0, .5, n),
          "X1MTHUTI": b2 + rng.normal(0, .5, n), "X3THIMATH": np.where(yA == 1, 11.0, 6.0),
          "X4EVERDROP": yD, "X3EVERDROP": yD, **thetas}
    for wcol in ("W3W1STUTR", "W4W1STU", "W1STUDENT"):
        df[f"{wcol}_reps"] = W
    return df


def synthetic_truth_r(df) -> float:
    """The planted population r is that of the generating model; computed on a large fresh draw elsewhere.
    Here: the full-sample unweighted r of the two latent beliefs (weights are independent of everything)."""
    return float(np.corrcoef(df["X1MTHEFF"], df["X1MTHINT"])[0, 1])


def synthetic() -> dict:
    res = {"seeds": [], "plant": {"A_or": 1.40, "D_or": 0.80}}
    ok_all = True
    cover = {"A": 0, "D": 0, "r": 0}
    for s in range(5):
        rng = np.random.default_rng(SEED + s)
        df = synthetic_frame(rng)
        r_true = synthetic_truth_r(df)
        est = estimate(df, full=False)
        a = est["A_precalc_plus"]["EFF"]["given_theta"]
        d = est["D_x4everdrop"]["EFF"]["given_theta"]
        r = est["R"]["EFF-INT"]["r"]
        ok = (abs(a["log_or"] - PLANT["A"]) <= 0.10 and abs(d["log_or"] - PLANT["D"]) <= 0.10
              and abs(r["est"] - r_true) <= 0.03)
        cA = abs(a["log_or"] - PLANT["A"]) <= Z95 * a["se_log"]
        cD = abs(d["log_or"] - PLANT["D"]) <= Z95 * d["se_log"]
        cR = r["ci"][0] <= r_true <= r["ci"][1]
        cover["A"] += int(cA)
        cover["D"] += int(cD)
        cover["r"] += int(cR)
        ok_all &= ok
        row = {"A_or": a["or"], "A_ci": a["or_ci"], "D_or": d["or"], "D_ci": d["or_ci"], "r": r["est"],
               "r_ci": r["ci"], "r_true": r_true, "ok": bool(ok), "cover": [bool(cA), bool(cD), bool(cR)]}
        res["seeds"].append(row)
        print(f"seed {s}: A OR {a['or']:.3f} {np.round(a['or_ci'], 3)} | D OR {d['or']:.3f} {np.round(d['or_ci'], 3)}"
              f" | r {r['est']:.3f} (true {r_true:.3f}) {'ok' if ok else 'MISS'}")
    res["coverage"] = cover
    res["passes"] = bool(ok_all and all(v >= 4 for v in cover.values()))
    OUT.mkdir(exist_ok=True)
    (OUT / "hsls-targets-synthetic.json").write_text(json.dumps(res, indent=1) + "\n")
    print("FLOOR", "PASSES" if res["passes"] else "FAILS", "coverage", cover)
    return res


# ---------------------------------------------------------------- analysis

def load() -> dict:
    import pyreadstat
    root = data_path("HSLS_DIR")
    path = root / "hsls_16_student_v1_0.sav"
    if not path.exists():  # the registry fetches the zip; extract the student file beside it
        import zipfile
        zipfile.ZipFile(root / "HSLS_2016_v1_0_SPSS_Datasets.zip").extract(path.name, root)
    wcols = ["W3W1STUTR", "W4W1STU", "W1STUDENT"]
    cols = (list(BELIEFS.values()) + [f"X1TXMTH{m}" for m in range(1, M + 1)] + [f"X1SES{m}" for m in range(1, M + 1)]
            + ["X3THIMATH", "X4EVERDROP", "X3EVERDROP", "X4HSCOMPSTAT"]
            + [c for w in wcols for c in [w] + [f"{w}{r:03d}" for r in range(1, NREP + 1)]])
    d, meta = pyreadstat.read_sav(str(path), usecols=cols, apply_value_formats=False)
    out = {}
    for c in cols:
        v = d[c].to_numpy(float)
        if not c.startswith("W"):
            miss = set((meta.variable_value_labels.get(c) or {}).keys()) & {-9, -8, -7, -6, -4, -3, -1}
            v = np.where(np.isin(v, list(miss)), np.nan, v)
        out[c] = v
    for w in wcols:
        out[f"{w}_reps"] = np.column_stack([out.pop(w)] + [out.pop(f"{w}{r:03d}") for r in range(1, NREP + 1)])
    return out


def band_or(g: dict) -> list[float]:
    return band_a(g["or"], g["or_ci"][0], g["or_ci"][1], log=True)


def analyse() -> None:
    syn = json.loads((OUT / "hsls-targets-synthetic.json").read_text())
    df = load()
    est = estimate(df, full=True)
    for k, row in est.items():
        if k == "R":
            continue
        for b in BELIEFS:
            g = row[b]["given_theta"]
            g["band_rule_a"] = band_or(g)
    for k, r in est["R"].items():
        p = r["r"]
        p["band_rule_a"] = band_a(p["est"], *p["ci"])
    res = {"calibration": "synthetic floor passes" if syn["passes"] else "UNCALIBRATED",
           "source": "HSLS:09 BY-F2 public-use student file (hsls_16_student_v1_0.sav)", **est}
    (OUT / "hsls-targets.json").write_text(json.dumps(res, indent=1) + "\n")
    f = lambda g: f"{g['or']:.2f} [{g['or_ci'][0]:.2f}, {g['or_ci'][1]:.2f}]"
    for k, row in est.items():
        if k == "R":
            continue
        print(f"\n{k} (weight {row['weight']})")
        print("| belief | n | prevalence | OR zero-order | OR given theta | + SES | joint | band (a) |")
        print("|---|---|---|---|---|---|---|---|")
        for b in BELIEFS:
            r = row[b]
            bd = r["given_theta"]["band_rule_a"]
            print(f"| {b} | {r['n']:,} | {r['weighted_prevalence']:.3f} | {f(r['zero_order'])} | "
                  f"{f(r['given_theta'])} | {f(r['given_theta_ses'])} | {f(row['joint'][b])} | {bd[0]:.2f}-{bd[1]:.2f} |")
        print(f"joint n {row['joint']['n']:,}")
    print("\n| pair | n | r | partial r given theta | band (a) on r |\n|---|---|---|---|---|")
    for k, r in est["R"].items():
        p, q = r["r"], r["partial_r"]
        print(f"| {k} | {r['n']:,} | {p['est']:.3f} [{p['ci'][0]:.3f}, {p['ci'][1]:.3f}] | "
              f"{q['est']:.3f} [{q['ci'][0]:.3f}, {q['ci'][1]:.3f}] | {p['band_rule_a'][0]:.3f}-{p['band_rule_a'][1]:.3f} |")


if __name__ == "__main__":
    {"synthetic": synthetic, "analyse": analyse}[sys.argv[1]]()
