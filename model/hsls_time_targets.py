"""PRE-REGISTERED: HSLS:09 maths homework/study time: person-level stability, and its links to achievement, beliefs,
SES and a conscientiousness-like proxy, for v8e6's per-learner time availability.

Written 2026-11-01, before any HSLS:09 record was read for this analysis. Read before writing: the public-use
student file's variable and value labels (metadata only), NCES 2018-140 (weights, BRR eq. 6-1, as recorded for
`hsls09` in data/data-sources.json), out/PISA-HSLS-TARGETS.md, hsls_targets.py, survey_est.py, and K38 / K23
(a literature note/). Purpose: the model's yearly optional practice volume is nearly a deterministic
function of each learner's rate, so whatever enters the rate dominates volume. v8e6 adds per-learner time
availability; calibrating it needs the PERSON-LEVEL share of homework-time variance (stability across waves) and
its links. K38 section 5 lists a K-12 person-level split of homework time as not found. Blind: no simulation result,
trace or calibration file was opened; nothing from any `` folder or a separate study
was read.

Reads, through shared.paths.data_path("HSLS_DIR"), hsls_16_student_v1_0.sav (registry `hsls09`; NCES Data Usage
Agreement: statistical purposes only, no re-identification, no linking). Only weighted aggregates are written.

VARIABLES (labels quoted from the file).
  Time, grade 9 (fall 2009): S1HRMHOMEWK "Hours spent on math homework/studying on typical schoolday": 1 "Less
    than 1 hour", 2 "1 to 2 hours", ... 5 "4 to 5 hours", 6 "5 or more hours". Coded to weekly hours as 5 x the
    category midpoint (0.5, 1.5, ... 5.5 per day): linear in the code, so r on it equals r on the code.
  Time, grade 11 (spring 2012): S2MHOMEWRK "Hours spent on math homework/studying in typical schoolweek": 0 "No
    time", 1 "Less than 1/2 hour", 2 "1/2 to 1 hour", 3 "1 to 2 hours", 4 "2 to 3 hours", 5 "4 to 6 hours", 6 "7 to
    9 hours", 7 "More than 9 hours". Weekly hours at midpoints 0, .25, .75, 1.5, 2.5, 5, 8, 10.5.
  The file has maths-specific time at both waves, so maths time is primary. The two items differ in reference
    period (school day vs school week) and categories; that lowers the cross-wave r and is reported, not corrected.
  Both scales: "raw" = weekly hours at the midpoints; "log" = log(1 + weekly hours).
  Total homework (reported): the sum of maths, science (S1HRSHOMEWK / S2SHOMEWRK) and other (S1HROTHHOMWK /
    S2OHOMEWRK) on the same codings.
  Achievement: X1TXMTH1-5 (grade-9 theta, five imputations); X2TXMTH1-5 (grade 11, reported rows).
  Beliefs: X1MTHEFF (self-efficacy), X1MTHINT (interest in fall 2009 maths course); X1MTHID, X1MTHUTI reported.
    Grade 11 X2MTHEFF, X2MTHINT reported.
  SES: X1SESQ5 "Quintile coding of X1SES composite" (one variable, no imputation pooling); X1SES1-5 for r.
  Conscientiousness-like proxy (behavioural preparedness, not a trait measure): PREP = mean of the reversed (5 - x)
    S1NOPAPER "goes to class without pencil or paper", S1NOBOOKS "... without books", S1LATE "... late" (1 Never ..
    4 Often), with >= 2 of 3 answered. S1NOHWDN "... without their homework done" is left out of PREP because it
    shares variance with homework time by construction. Reported: X1SCHOOLENG "Scale of student's school
    engagement" (its items are not verified; the base-year DFD was not read), S1NOHWDN reversed, and at grade 11
    X2MEFFORT "Scale of math class effort" against grade-11 time.
  School: SCH_ID "School ID" carries the value label -5 "Data suppressed". If, on reading, fewer than half the
    analysis cases have a non-negative SCH_ID or there are fewer than 100 schools, within-school estimates are
    NOT computed and only the zero-order r is reported (the partial r given SES is reported as a non-substitute).
  Negative codes are missing; every statistic is complete-case on its own variables.
WEIGHTS. W1STUDENT for grade-9 cross-sections; W2W1STU (BY-F1 longitudinal) for the cross-wave r and grade-11
  rows using grade-9 variables; W2STUDENT for grade-11 cross-sections. Each with its 200 BRR replicates, var = (1/200)
  sum (theta_a - theta)^2. Statistics involving theta are pooled over the five imputations by Rubin's rules
  (survey_est.py). 95% intervals are normal.

PRIMARY
  S   stability: weighted r(grade-9 maths time, grade-11 maths time), raw and log. W2W1STU.
  A   r(grade-9 maths time, grade-9 theta), zero-order, raw and log; within school (school-mean-centred with each
      replicate's weights) if SCH_ID is usable. W1STUDENT.
  B   r(time, X1MTHEFF), r(time, X1MTHINT); standardised beta of each belief on time given theta, one belief at a
      time (PISA VP3/VP3b design): z(time) ~ z(belief) + z(theta). Raw and log. W1STUDENT.
  G   SES gradient: weighted mean weekly maths hours in X1SESQ5 = 5 over = 1 (ratio; SE on the log ratio).
      Grade 9 (W1STUDENT) primary; grade 11 (W2W1STU) reported.
  C   r(time, PREP) and beta of PREP given theta. W1STUDENT.
REPORTED: ordinal-code stability; total-homework stability (raw, log); grade-9 and grade-11 weighted category
  shares and mean hours; partial r(time, theta | SES); r(time, X1SES); beliefs ID and UTI; grade-11 cross-section
  r(time, X2 theta), beta of X2MTHEFF / X2MTHINT given X2 theta (W2STUDENT); X1SCHOOLENG, S1NOHWDN and X2MEFFORT
  rows; mean hours by quintile; Ns.
BANDS (K35/K37 rule (a), by arithmetic): each primary 95% CI widened by half its half-width (log scale for the
  ratio). Status, decided now:
  S: calibration (it sets the person-level share; no independent K-12 sample sizes it, K38 section 5), so
     report-only as a test.
  A: counted-eligible if the CI excludes zero with the sign of K23 1.1's secondary-school r (about +.2, Cooper);
     else report-only (rule c). Within school, the comparison is K23 OC2 (about 0).
  B: beta given theta counted-eligible if the CI excludes zero with the sign of the PISA 2022 median (value .063,
     self-efficacy .064, both > 0; an independent sample); else report-only. Zero-order r report-only.
  G: counted-eligible if the ratio CI excludes 1 above 1 (K23 OC5: advantaged about 30-40% more, PISA).
  C: report-only (a proxy, not a conscientiousness measure); its sign is compared with K38 PI4 (r .13).
VERDICT STRINGS: per row, "SIZED: est [lo, hi]; band [a, b]; calibration|counted-eligible|report-only (reason)".

SYNTHETIC FLOOR (before the data are read, by the same estimators): 5 seeds, 20,000 students in 200 strata x 2 PSUs
  of 50 (each PSU one school, school effect on time and theta), BRR replicates from a 256 Hadamard matrix, 5% of
  theta missing and imputed five times, ~10% of each time item missing. Latent time = person trait + occasion noise
  (latent cross-wave r .50), theta, interest and SES entering; coarsened to the two HSLS item formats. Truth = the
  same statistic on the full, unweighted, complete sample with true theta. PASS if on 5 of 5 seeds each primary
  r and beta is within .03 of truth and the log SES ratio within .05, and each 95% interval covers truth on >= 4 of
  5 seeds. Otherwise every number is reported UNCALIBRATED.
RESULT OF THE FLOOR (2026-11-01, before the data were read): PASSES; every statistic within tolerance on 5/5
  seeds, coverage 5/5 for all ten (out/hsls-time-targets-synthetic.json).

AMENDMENT (2026-11-01, after the first real run; no estimator or rule changed): SCH_ID is a string column whose
  only value is "-5" (Data suppressed); the loader now reads string value-label keys so it becomes missing, and the
  output records the count of distinct school IDs (0). The pre-registered branch applies: no within-school estimate.
  The floor was re-run after the fix and still passes.

    python3 hsls_time_targets.py synthetic | analyse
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
from survey_est import Z95, band_a, partial_r, pooled, std_beta, wcorr_reps  # noqa: E402

OUT = HERE / "out"
SEED = 20261102
NREP, C_BRR, M = 200, 1 / 200, 5
MID9 = {c: 5 * (c - 0.5) for c in range(1, 7)}  # weekly hours from daily categories
MID11 = {0: 0.0, 1: 0.25, 2: 0.75, 3: 1.5, 4: 2.5, 5: 5.0, 6: 8.0, 7: 10.5}
TIME9 = {"maths": "S1HRMHOMEWK", "science": "S1HRSHOMEWK", "other": "S1HROTHHOMWK"}
TIME11 = {"maths": "S2MHOMEWRK", "science": "S2SHOMEWRK", "other": "S2OHOMEWRK"}


# ---------------------------------------------------------------- codings

def hours(code: np.ndarray, mid: dict) -> np.ndarray:
    out = np.full(code.shape, np.nan)
    for c, h in mid.items():
        out[code == c] = h
    return out


def derive(df: dict) -> dict:
    """Adds weekly-hours, log, total and PREP columns."""
    d = dict(df)
    for wave, items, mid in (("9", TIME9, MID9), ("11", TIME11, MID11)):
        hs = {k: hours(df[v], mid) for k, v in items.items() if v in df}
        d[f"h{wave}"] = hs["maths"]
        if len(hs) == 3:
            d[f"tot{wave}"] = hs["maths"] + hs["science"] + hs["other"]
            d[f"ltot{wave}"] = np.log1p(d[f"tot{wave}"])
        d[f"l{wave}"] = np.log1p(hs["maths"])
    prep = np.column_stack([5 - df[c] for c in ("S1NOPAPER", "S1NOBOOKS", "S1LATE")])
    nans = np.isnan(prep).sum(1)
    with np.errstate(all="ignore"):
        d["PREP"] = np.where(nans <= 1, np.nanmean(np.where(nans[:, None] <= 1, prep, 0), 1), np.nan)
    if "S1NOHWDN" in df:
        d["HWDONE"] = 5 - df["S1NOHWDN"]
    return d


# ---------------------------------------------------------------- estimators

def _ok(*cols) -> np.ndarray:
    return np.all(~np.isnan(np.column_stack(cols)), 1)


def school_centre(x: np.ndarray, school: np.ndarray, W: np.ndarray) -> np.ndarray:
    """x minus its weighted school mean, separately for every weight column: (n,) -> (n, R+1)."""
    _, idx = np.unique(school, return_inverse=True)
    k = idx.max() + 1
    out = np.empty(W.shape)
    for r in range(W.shape[1]):
        s = np.bincount(idx, W[:, r], k)
        sx = np.bincount(idx, W[:, r] * x, k)
        mu = np.divide(sx, s, out=np.zeros(k), where=s > 0)
        out[:, r] = x - mu[idx]
    return out


def wr_centred(xc: np.ndarray, yc: np.ndarray, W: np.ndarray) -> np.ndarray:
    """Weighted r per weight column, each column with its own centred values: (R+1,)."""
    s = W.sum(0)
    mx, my = (W * xc).sum(0) / s, (W * yc).sum(0) / s
    dx, dy = xc - mx, yc - my
    return (W * dx * dy).sum(0) / np.sqrt((W * dx * dx).sum(0) * (W * dy * dy).sum(0))


def stats_by_m(cols_by_m: list[np.ndarray], W: np.ndarray, fn) -> dict:
    """fn(R) -> (R+1,) from correlation matrices per replicate; pooled over imputations."""
    return pooled(np.array([fn(wcorr_reps(X, W)) for X in cols_by_m]), C_BRR)


def r_pair(df, a, b, wcol, ms=None) -> dict:
    """r(a, b); `ms` (a list of M column names) adds a third column per imputation so the sample matches."""
    W = df[f"{wcol}_reps"]
    extra = [df[c] for c in ms] if ms else []
    ok = _ok(df[a], df[b], *extra) & (W[:, 0] > 0)
    X = [np.column_stack([df[a][ok], df[b][ok]])]
    return {"n": int(ok.sum()), **stats_by_m(X, W[ok], lambda R: R[:, 0, 1])}


def theta_rows(df, t, beliefs, wcol, thetas, ses=None) -> dict:
    """r(t, theta), and for each belief: r(t, belief) and beta(belief | theta), each on its own sample."""
    W = df[f"{wcol}_reps"]
    th = [df[c] for c in thetas]
    ok = _ok(df[t], *th) & (W[:, 0] > 0)
    X = [np.column_stack([df[t][ok], x[ok]]) for x in th]
    res = {"theta": {"n": int(ok.sum()), "r": stats_by_m(X, W[ok], lambda R: R[:, 0, 1])}}
    if ses:
        sv = [df[c] for c in ses]
        ok2 = ok & _ok(*sv)
        X2 = [np.column_stack([df[t][ok2], x[ok2], s[ok2]]) for x, s in zip(th, sv)]
        res["theta"]["partial_r_given_ses"] = stats_by_m(X2, W[ok2], lambda R: partial_r(R, 0, 1, [2]))
        res["theta"]["partial_r_given_ses"]["n"] = int(ok2.sum())
        Xs = [np.column_stack([df[t][ok2], s[ok2]]) for s in sv]
        res["ses_r"] = {"n": int(ok2.sum()), **stats_by_m(Xs, W[ok2], lambda R: R[:, 0, 1])}
    for b in beliefs:
        okb = ok & ~np.isnan(df[b])
        Xb = [np.column_stack([df[t][okb], df[b][okb], x[okb]]) for x in th]
        res[b] = {"n": int(okb.sum()),
                  "r": stats_by_m(Xb, W[okb], lambda R: R[:, 0, 1]),
                  "beta_given_theta": stats_by_m(Xb, W[okb], lambda R: std_beta(R, 0, [1, 2])[:, 0]),
                  "beta_theta": stats_by_m(Xb, W[okb], lambda R: std_beta(R, 0, [1, 2])[:, 1])}
    return res


def within_school(df, t, thetas, wcol) -> dict:
    W = df[f"{wcol}_reps"]
    th = [df[c] for c in thetas]
    ok = _ok(df[t], df["SCH_ID"], *th) & (W[:, 0] > 0)
    sch, Wk = df["SCH_ID"][ok], W[ok]
    tc = school_centre(df[t][ok], sch, Wk)
    est = np.array([wr_centred(tc, school_centre(x[ok], sch, Wk), Wk) for x in th])
    return {"n": int(ok.sum()), "schools": int(len(np.unique(sch))), **pooled(est, C_BRR)}


def ses_ratio(df, t, wcol) -> dict:
    W = df[f"{wcol}_reps"]
    q = df["X1SESQ5"]
    ok = _ok(df[t], q) & (W[:, 0] > 0)
    h, q, Wk = df[t][ok], q[ok], W[ok]
    means = {int(k): (Wk * (h * (q == k))[:, None]).sum(0) / (Wk * (q == k)[:, None]).sum(0) for k in range(1, 6)}
    lr = np.log(means[5] / means[1])
    p = pooled(lr[None, :], C_BRR)
    return {"n": int(ok.sum()), "ratio": float(np.exp(p["est"])), "ratio_ci": [float(np.exp(c)) for c in p["ci"]],
            "log_ratio": p["est"], "se_log": p["se"],
            "mean_hours_by_quintile": {k: float(v[0]) for k, v in means.items()}}


def distribution(df, code_col, wcol, cats) -> dict:
    w = df[f"{wcol}_reps"][:, 0]
    ok = ~np.isnan(df[code_col]) & (w > 0)
    tot = w[ok].sum()
    return {"n": int(ok.sum()), "shares": {int(c): float(w[ok & (df[code_col] == c)].sum() / tot) for c in cats}}


def estimate(df: dict, *, full: bool = True) -> dict:
    d = derive(df)
    th1 = [f"X1TXMTH{m}" for m in range(1, M + 1)]
    th2 = [f"X2TXMTH{m}" for m in range(1, M + 1)]
    ses = [f"X1SES{m}" for m in range(1, M + 1)]
    res: dict = {"S": {}, "A": {}, "B": {}, "G": {}, "C": {}}
    for sc, (a, b) in {"raw": ("h9", "h11"), "log": ("l9", "l11")}.items():
        res["S"][sc] = r_pair(d, a, b, "W2W1STU")
    sid = d.get("SCH_ID")
    usable = sid is not None and np.mean(~np.isnan(sid)) >= 0.5 and len(np.unique(sid[~np.isnan(sid)])) >= 100
    res["A"]["school_id_usable"] = bool(usable)
    if sid is not None:
        res["A"]["school_id_distinct_nonmissing"] = int(len(np.unique(sid[~np.isnan(sid)])))
    for sc, t in {"raw": "h9", "log": "l9"}.items():
        rows = theta_rows(d, t, ["X1MTHEFF", "X1MTHINT", "PREP"], "W1STUDENT", th1, ses if full else None)
        res["A"][sc] = rows.pop("theta")
        if usable:
            res["A"][sc]["within_school"] = within_school(d, t, th1, "W1STUDENT")
        res["C"][sc] = rows.pop("PREP")
        if "ses_r" in rows:
            res["G"][f"r_ses_{sc}"] = rows.pop("ses_r")
        res["B"][sc] = rows
    res["G"]["grade9"] = ses_ratio(d, "h9", "W1STUDENT")
    if not full:
        return res
    res["S"]["ordinal_codes"] = r_pair(d, "S1HRMHOMEWK", "S2MHOMEWRK", "W2W1STU")
    res["S"]["total_raw"] = r_pair(d, "tot9", "tot11", "W2W1STU")
    res["S"]["total_log"] = r_pair(d, "ltot9", "ltot11", "W2W1STU")
    res["S"]["maths_vs_total_grade9"] = r_pair(d, "h9", "tot9", "W1STUDENT")
    res["G"]["grade11_by_X1SESQ5"] = ses_ratio(d, "h11", "W2W1STU")
    rep = {}
    for sc, t in {"raw": "h9", "log": "l9"}.items():
        rep[sc] = theta_rows(d, t, ["X1MTHID", "X1MTHUTI", "X1SCHOOLENG", "HWDONE"], "W1STUDENT", th1)
        del rep[sc]["theta"]
    res["B_reported_grade9"] = rep
    g11 = {}
    for sc, t in {"raw": "h11", "log": "l11"}.items():
        g11[sc] = theta_rows(d, t, ["X2MTHEFF", "X2MTHINT", "X2MEFFORT"], "W2STUDENT", th2)
    res["grade11_cross_section"] = g11
    res["distributions"] = {
        "grade9_S1HRMHOMEWK": distribution(d, "S1HRMHOMEWK", "W1STUDENT", range(1, 7)),
        "grade11_S2MHOMEWRK": distribution(d, "S2MHOMEWRK", "W2STUDENT", range(0, 8)),
        "grade9_mean_weekly_hours": float(np.average(d["h9"][~np.isnan(d["h9"]) & (d["W1STUDENT_reps"][:, 0] > 0)],
                                                     weights=d["W1STUDENT_reps"][:, 0][~np.isnan(d["h9"]) & (d["W1STUDENT_reps"][:, 0] > 0)])),
    }
    w11 = d["W2STUDENT_reps"][:, 0]
    ok11 = ~np.isnan(d["h11"]) & (w11 > 0)
    res["distributions"]["grade11_mean_weekly_hours"] = float(np.average(d["h11"][ok11], weights=w11[ok11]))
    return res


# ---------------------------------------------------------------- synthetic floor

def code9(lat: np.ndarray) -> np.ndarray:
    """Latent daily hours -> 1..6."""
    return np.clip(np.floor(lat) + 1, 1, 6)


def code11(lat: np.ndarray) -> np.ndarray:
    """Latent weekly hours -> 0..7 at the S2MHOMEWRK cut points."""
    return np.digitize(lat, [0.05, 0.5, 1.0, 2.0, 3.0, 6.5, 9.0]).astype(float)


def synthetic_frame(rng) -> tuple[dict, dict]:
    from scipy.linalg import hadamard
    S, n_per = 200, 50
    n = S * 2 * n_per
    psu = np.repeat(np.arange(2 * S), n_per)
    stratum = psu // 2
    u = rng.normal(0, 1, 2 * S)[psu]
    ses = 0.5 * u + rng.normal(0, 0.87, n)
    theta = 0.4 * u + 0.3 * ses + rng.normal(0, 0.8, n)
    interest = 0.3 * theta + rng.normal(0, 1, n)
    eff = 0.4 * theta + 0.4 * interest + rng.normal(0, 0.9, n)
    prep = 0.2 * theta + rng.normal(0, 1, n)
    person = 0.25 * u + 0.15 * ses - 0.10 * theta + 0.12 * interest + 0.10 * prep + rng.normal(0, 0.55, n)
    lat9 = np.exp(-0.2 + 0.9 * (person + rng.normal(0, 0.55, n)))  # daily hours
    lat11 = np.exp(0.9 + 0.9 * (person + rng.normal(0, 0.55, n)))  # weekly hours
    c9, c11 = code9(lat9), code11(lat11)
    base_w = np.exp(rng.normal(0, 0.4, n)) * 100
    H = hadamard(256)[1:S + 1, 1:NREP + 1]
    first = psu % 2 == 0
    rep = np.where((H[stratum, :] == 1) == first[:, None], 2.0, 0.0) * base_w[:, None]
    W = np.column_stack([base_w, rep])
    miss = rng.random(n) < 0.05
    df = {"SCH_ID": psu.astype(float), "X1MTHEFF": eff, "X1MTHINT": interest,
          "S1HRMHOMEWK": np.where(rng.random(n) < 0.1, np.nan, c9),
          "S2MHOMEWRK": np.where(rng.random(n) < 0.1, np.nan, c11)}
    # PREP items: three noisy 1-4 reports of -prep (higher code = less prepared)
    for c in ("S1NOPAPER", "S1NOBOOKS", "S1LATE"):
        df[c] = np.clip(np.round(2.2 - 0.8 * prep + rng.normal(0, 0.6, n)), 1, 4)
    q = np.searchsorted(np.quantile(ses, [.2, .4, .6, .8]), ses) + 1.0
    df["X1SESQ5"] = q
    X = np.column_stack([np.ones(n), eff, interest, ses])
    for m in range(1, M + 1):  # impute missing theta from its regression (proper draws)
        t = theta.copy()
        coef, rs, *_ = np.linalg.lstsq(X[~miss], theta[~miss], rcond=None)
        sd = np.sqrt(rs[0] / ((~miss).sum() - X.shape[1]))
        cm = coef + rng.multivariate_normal(np.zeros(X.shape[1]), sd ** 2 * np.linalg.inv(X[~miss].T @ X[~miss]))
        t[miss] = X[miss] @ cm + rng.normal(0, sd, miss.sum())
        df[f"X1TXMTH{m}"] = t
        df[f"X1SES{m}"] = ses
    for w in ("W1STUDENT", "W2W1STU", "W2STUDENT"):
        df[f"{w}_reps"] = W
    # truth: full sample, unweighted, true theta, no item missingness
    full = derive({**df, "S1HRMHOMEWK": c9, "S2MHOMEWRK": c11})
    h9, l9, h11, l11 = full["h9"], full["l9"], full["h11"], full["l11"]
    pr = full["PREP"]
    cr = lambda a, b: float(np.corrcoef(a, b)[0, 1])

    def beta(t, b):
        R = np.corrcoef(np.column_stack([t, b, theta]).T)[None]
        return float(std_beta(R, 0, [1, 2])[0, 0])

    def within(a, b):
        ca = a - (np.bincount(psu, a) / np.bincount(psu))[psu]
        cb = b - (np.bincount(psu, b) / np.bincount(psu))[psu]
        return cr(ca, cb)
    ok = ~np.isnan(pr)
    truth = {"S_raw": cr(h9, h11), "S_log": cr(l9, l11), "A_raw": cr(h9, theta), "A_log": cr(l9, theta),
             "A_within_raw": within(h9, theta), "B_EFF_beta": beta(h9, eff), "B_INT_beta": beta(h9, interest),
             "B_INT_r": cr(h9, interest), "C_r": cr(h9[ok], pr[ok]),
             "G_log_ratio": float(np.log(h9[q == 5].mean() / h9[q == 1].mean()))}
    return df, truth


def picks(est: dict) -> dict:
    """(point, se) of each floor statistic."""
    g = est["G"]["grade9"]
    take = lambda p: (p["est"], p["se"])
    return {"S_raw": take(est["S"]["raw"]), "S_log": take(est["S"]["log"]), "A_raw": take(est["A"]["raw"]["r"]),
            "A_log": take(est["A"]["log"]["r"]), "A_within_raw": take(est["A"]["raw"]["within_school"]),
            "B_EFF_beta": take(est["B"]["raw"]["X1MTHEFF"]["beta_given_theta"]),
            "B_INT_beta": take(est["B"]["raw"]["X1MTHINT"]["beta_given_theta"]),
            "B_INT_r": take(est["B"]["raw"]["X1MTHINT"]["r"]), "C_r": take(est["C"]["raw"]["r"]),
            "G_log_ratio": (g["log_ratio"], g["se_log"])}


def synthetic() -> dict:
    res = {"seeds": []}
    cover: dict = {}
    ok_all = True
    for s in range(5):
        df, truth = synthetic_frame(np.random.default_rng(SEED + s))
        got = picks(estimate(df, full=False))
        row = {}
        for k, (p, se) in got.items():
            tol = 0.05 if k == "G_log_ratio" else 0.03
            near, cov = abs(p - truth[k]) <= tol, abs(p - truth[k]) <= Z95 * se
            ok_all &= bool(near)
            cover[k] = cover.get(k, 0) + int(cov)
            row[k] = {"est": p, "se": se, "truth": truth[k], "near": bool(near), "covers": bool(cov)}
        res["seeds"].append(row)
        print(f"seed {s}: " + "; ".join(f"{k} {v['est']:.3f}/{v['truth']:.3f}{'' if v['near'] else ' MISS'}"
                                         for k, v in row.items()))
    res["coverage"] = cover
    res["passes"] = bool(ok_all and all(v >= 4 for v in cover.values()))
    OUT.mkdir(exist_ok=True)
    (OUT / "hsls-time-targets-synthetic.json").write_text(json.dumps(res, indent=1) + "\n")
    print("FLOOR", "PASSES" if res["passes"] else "FAILS", "coverage", cover)
    return res


# ---------------------------------------------------------------- analysis

WCOLS = ["W1STUDENT", "W2W1STU", "W2STUDENT"]


def load() -> dict:
    import pyreadstat
    root = data_path("HSLS_DIR")
    path = root / "hsls_16_student_v1_0.sav"
    if not path.exists():
        import zipfile
        zipfile.ZipFile(root / "HSLS_2016_v1_0_SPSS_Datasets.zip").extract(path.name, root)
    cols = (["SCH_ID", "X1SESQ5", "X1MTHEFF", "X1MTHINT", "X1MTHID", "X1MTHUTI", "X1SCHOOLENG", "X2MTHEFF",
             "X2MTHINT", "X2MEFFORT", "S1NOPAPER", "S1NOBOOKS", "S1LATE", "S1NOHWDN"]
            + list(TIME9.values()) + list(TIME11.values())
            + [f"{p}{m}" for p in ("X1TXMTH", "X2TXMTH", "X1SES") for m in range(1, M + 1)]
            + [c for w in WCOLS for c in [w] + [f"{w}{r:03d}" for r in range(1, NREP + 1)]])
    d, meta = pyreadstat.read_sav(str(path), usecols=cols, apply_value_formats=False)
    out = {}
    for c in cols:
        v = d[c].to_numpy(float)
        if not c.startswith("W"):
            keys = {float(k) for k in (meta.variable_value_labels.get(c) or {})}  # SCH_ID's keys are strings
            miss = keys & {-9, -8, -7, -6, -5, -4, -3, -1}
            v = np.where(np.isin(v, list(miss)), np.nan, v)
        out[c] = v
    for w in WCOLS:
        out[f"{w}_reps"] = np.column_stack([out.pop(w)] + [out.pop(f"{w}{r:03d}") for r in range(1, NREP + 1)])
    return out


def add_bands(est: dict) -> None:
    def ab(p):
        p["band_rule_a"] = band_a(p["est"], *p["ci"])
    for sc in ("raw", "log"):
        ab(est["S"][sc])
        ab(est["A"][sc]["r"])
        if "within_school" in est["A"][sc]:
            ab(est["A"][sc]["within_school"])
        for b in ("X1MTHEFF", "X1MTHINT"):
            ab(est["B"][sc][b]["r"])
            ab(est["B"][sc][b]["beta_given_theta"])
        ab(est["C"][sc]["r"])
        ab(est["C"][sc]["beta_given_theta"])
    g = est["G"]["grade9"]
    g["band_rule_a"] = band_a(g["ratio"], *g["ratio_ci"], log=True)


def analyse() -> None:
    syn = json.loads((OUT / "hsls-time-targets-synthetic.json").read_text())
    df = load()
    sid = df["SCH_ID"]
    print(f"SCH_ID non-missing share {np.mean(~np.isnan(sid)):.3f}")
    est = estimate(df, full=True)
    add_bands(est)
    res = {"calibration": "synthetic floor passes" if syn["passes"] else "UNCALIBRATED",
           "source": "HSLS:09 BY-F2 public-use student file (hsls_16_student_v1_0.sav)", **est}
    (OUT / "hsls-time-targets.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    {"synthetic": synthetic, "analyse": analyse}[sys.argv[1]]()
