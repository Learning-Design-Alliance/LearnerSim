"""PRE-REGISTERED: PISA maths value and expectancy against out-of-school maths study time, given maths achievement.

Written 2026-11-01, before any PISA record was read (variable and value labels of the 2022 file were read first, as
metadata). Purpose: fill K37's gaps VP3 ("value -> practice given pre: not found") and "PISA out-of-school study
time by intrinsic motivation" (K37 Unverified), and give EV1-EV3 (r(self-concept, value)) an independent,
multi-country sample, in the forms the whole-learner simulation computes. Blind: no v8e result, trace or
calibration file was opened; nothing from any `` folder was read.

Reads, through shared.paths.data_path, the OECD PISA public-use student files (OECD terms: free reuse with
attribution, "OECD (2023), PISA 2022 Database"; "OECD (2014), PISA 2012 Database"):
  2022  PISA_DIR/STU_QQQ_SPSS.zip (CY08MSP_STU_QQQ.SAV), the `pisa2022` registry entry.
  2012  PISA2012_DIR/INT_STU12_DEC03.txt with the OECD SPSS control file "SPSS syntax to read in student
        questionnaire data file.txt" (`pisa2012`). Not reachable from the session (www.oecd.org returns a
        Cloudflare challenge); the 2012 branch runs when the files are placed there.
Only per-country and pooled aggregates are written.

VARIABLES.
  2022 (labels quoted in data/data-sources.json, `pisa2022` codebook):
    time   ST296Q01JA "How much time spent on homework in: Mathematics homework", 1 "Up to 30 minutes a day" ...
           6 "More than 4 hours a day" (ordinal codes, higher = more time).
    value  ST268Q01JA "Agree/disagree: Mathematics is one of my favourite subjects." 1 "Strongly disagree" ...
           4 "Strongly agree" (higher = more; no recode needed).
    expect MATHEFF "Mathematics self-efficacy: formal and applied mathematics - response options reversed in 2022
           (WLE)" (primary); ST268Q04JA "Agree/disagree: Mathematics is easy for me." (self-concept item, coded as
           ST268Q01JA; secondary).
    PISA 2022 has no maths interest or instrumental-motivation index, so value is one item.
    achievement PV1MATH-PV10MATH.
  2012 (labels from the OECD codebook; unverified until the file is read):
    time   OUTHOURS (out-of-school study time, all subjects, hours/week; maths-specific time is not asked);
           ST55Q02 (out-of-school lessons in maths, ordinal) reported.
    value  INTMAT (interest in maths, intrinsic) and INSTMOT (instrumental motivation, utility).
    expect MATHEFF (self-efficacy) and SCMAT (self-concept).
    achievement PV1MATH-PV5MATH.
  Missing: SPSS user-missing and the PISA codes (95-99 for 2022 items; 9997-9999 for indices; 7-9 for 2012 items).
DESIGN. Within each country (CNT): final student weight W_FSTUWT and 80 Fay replicates W_FSTURWT1-80 (2022) or
  W_FSTR1-80 (2012), k = .5, so var = (1/20) sum (theta_r - theta)^2; every statistic is computed per plausible
  value and pooled by Rubin's rules (survey_est.py). Sample per country: students with time, every belief named
  for that year and the PVs valid. Countries with < 500 such students are dropped and listed.
STATISTICS per country, all standardised within country by the weighted correlation matrix:
  P1 beta(value -> time | PV)           one belief per model (K35 PE design; K37 VP3)        PRIMARY
  P2 beta(expectancy -> time | PV)      one belief per model                                PRIMARY
  P3 joint beta_value, beta_expectancy  both beliefs + PV                                    reported
  P4 r(value, time) zero-order          K37 VP1's design                                     reported
  P5 r(self-concept, interest)          2022: ST268Q04JA x ST268Q01JA; 2012: SCMAT x INTMAT   PRIMARY (K37 EV1)
     and partial r given PV (K37 EV2); r(MATHEFF, value); 2012 also r(SCMAT, INSTMOT) (K37 EV3)
POOLED across countries: median, Q1 and Q3 of the country estimates; a 95% interval for the median from 2,000
  bootstrap resamples of countries; the number of countries whose own 95% interval excludes zero in each direction.
  OECD members (OECD = 1 in 2022) are reported as a subset. Countries are equally weighted.
BANDS (K35/K37 rule by arithmetic): rule (a) on the median's 95% interval; the IQR is reported beside it as the
  between-country spread. A row is counted-eligible when the median's interval excludes zero and the same sign holds
  in an independent sample (another PISA cycle, HSLS for P5, or K37's sources). A sign that splits countries
  (fewer than two-thirds of the significant countries agree) is "sign differs by country": report-only.
VERDICT STRINGS: per row, "SIZED: median m [lo, hi], IQR [q1, q3]; band [a, b]; counted-eligible|report-only".

SYNTHETIC FLOOR (before the data are read, by the same estimators): 5 seeds, 20 countries x 4,000 students in 80
  Fay zones, a joint-normal population per country with planted standardised betas (value -> time | theta from
  .05 to .25 across countries; expectancy -> time | theta from -.05 to .15) and r(self-concept, interest) .45-.65;
  achievement observed through a score of reliability .85 and represented by 10 plausible values drawn from the
  posterior of theta given the score and all questionnaire variables (the PISA conditioning model). PASS if, on 5 of
  5 seeds, the median across countries of P1, P2 and P5 is within .02 of the planted median, and the country 95%
  intervals cover the planted value in >= 85% of country-statistics. A second check, run alongside: the same
  statistics computed on the EAP (posterior mean) instead of the PVs must miss P1 or P2 by more than the PV
  version does in at least one seed, showing the floor can see PV mishandling. Otherwise every number is reported
  UNCALIBRATED.
RESULT OF THE FLOOR (2026-11-01, before the data were read): PASSES on 5 of 5 seeds (medians within .016; coverage
  .87-1.00). The EAP check sees PV mishandling only weakly: using the EAP shifts the expectancy beta by -.004 to -.010
  and the value beta by about -.002, so the floor shows a direction, not a gap that matters here.

AMENDMENT 1 (2026-11-04, before any 2012 record was read; the files are still not on this machine). The 2012 student
  questionnaire is ROTATED (Technical Report Figure 3.9; QUESTID 1/2/3 = Form A/B/C): Form A carries ST29 (INTMAT,
  INSTMOT), ST37 (MATHEFF) and ST57 (OUTHOURS); Form B ST42 (SCMAT), ST29 and ST37; Form C ST57 and ST42. As written,
  the 2012 branch kept a student only if all five of OUTHOURS, INTMAT, INSTMOT, MATHEFF and SCMAT were valid, and no
  form carries all five, so it would have kept no student in any country (inferred from the design, not counted). It
  never ran, so no number came from it: no out/pisa2012-targets.json exists and no row of targets.py, targets.yaml or
  target_registry reads one. CHANGE: for 2012 each statistic uses its own sample, the students whose form carries
  every variable the statistic names (`FORMS_2012`) and who have those variables, the PVs and a positive weight.
  So the value/expectancy -> OUTHOURS rows (INT, UTI, EFF; joint INT + EFF) are Form A; SCMAT -> OUTHOURS is Form C;
  r(SCMAT, INTMAT), r(SCMAT, INSTMOT) are Form B; r(MATHEFF, INTMAT), r(INTMAT, INSTMOT) are Forms A + B. Weights, the
  80 Fay replicates (1/20), Rubin over the 5 PVs and the pooling across countries are unchanged; MIN_N (500) now
  applies per country per statistic, and a country short of it is dropped for that statistic only, listed in
  `dropped_lt_500`. The form subsample is a random third of each school's students, so the full student weight
  stays the right weight up to a constant, which standardised statistics ignore (the OECD analyses rotated
  constructs the same way). 2022 has no rotation in these variables and its path is unchanged.
  Checks added before the data are read: (i) `rotated_stats` on complete data reproduces `country_stats` exactly
  (the refactor changes nothing but the sample); (ii) a rotated floor, `synthetic rotated`: the floor above with each
  synthetic student assigned a form at random and every variable off its form blanked, scored by the same PASS rule;
  (iii) `rotation 2012` reads only CNT, QUESTID, the five indices and ST57Q01-Q06 and writes counts: students per
  country x form, per country x statistic sample, any valid value off its form (should be 0; if not, the rotation
  map or the coding is wrong and nothing runs), and the OUTHOURS double-count test below. Run it first.
  UNVERIFIED, flagged: whether OUTHOURS double counts ST57Q02 (its stem reads "Out of the time spent in (a)", so it
  is a subset of ST57Q01, while the TR says OUTHOURS sums "the time spent studying for school subjects" over
  ST57Q01-Q06). `rotation 2012` tests it: among students with all six items valid, the share whose OUTHOURS equals
  the sum of all six, and the share equal to the sum without ST57Q02. Until that reads, OUTHOURS is used as OECD
  computed it and the double count, if any, stays inside the time variable.
RESULT OF THE CHECKS (2026-11-04, synthetic only; no 2012 record read). (i) PASSES: max gap 3.5e-18 over the 10
  statistics. (ii) The rotated floor FAILS its pre-stated rule: coverage .90-.98 on 5 of 5 seeds, but the median
  misses the planted median by more than .02 on 3 of 5 seeds (beta_EFF by .023 and .025, beta_INT by .021; samples
  of about 1,260-1,280 per country per statistic). Diagnosed on 40 further seeds (scratch script, not a rule change):
  the rotated estimates are identical to an unrotated random third of the same students for both betas (mean miss
  +.004 and -.002, SD .012-.013, |miss| > .02 in 5-10% of seeds per statistic), so the miss is the smaller sample
  against a tolerance set for 4,000, not a bias from the rotation. By the rule above, every 2012 number is reported
  UNCALIBRATED (analyse 2012 reads both floor files); the tolerance is not loosened after the fact.

    python3 pisa_targets.py synthetic | synthetic rotated | rotation 2012 | analyse 2022 | analyse 2012
"""
from __future__ import annotations

import json
import re
import sys
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
ROOT = layout.repo(HERE)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from shared.paths import data_path  # noqa: E402
from survey_est import band_a, partial_r, pooled, std_beta, wcorr_reps  # noqa: E402

OUT = HERE / "out"
SEED = 20261101
C_FAY = 1 / 20
MIN_N = 500

# column roles per year: names, which columns are value (V), expectancy (E), self-concept (SC), interest (I)
YEARS = {
    2022: {"time": "ST296Q01JA", "V": {"INT": "ST268Q01JA"}, "E": {"EFF": "MATHEFF", "SC": "ST268Q04JA"},
           "r_pairs": [("SC", "INT"), ("EFF", "INT")], "npv": 10, "rep": "W_FSTURWT", "w": "W_FSTUWT",
           "missing_ge": 95},
    2012: {"time": "OUTHOURS", "V": {"INT": "INTMAT", "UTI": "INSTMOT"}, "E": {"EFF": "MATHEFF", "SC": "SCMAT"},
           "r_pairs": [("SC", "INT"), ("EFF", "INT"), ("SC", "UTI"), ("INT", "UTI")], "npv": 5, "rep": "W_FSTR",
           "w": "W_FSTUWT", "missing_ge": 9997},
}
# PISA 2012 rotation (TR Figure 3.9): which QUESTID forms (1 A, 2 B, 3 C) carry each role. Amendment 1.
FORMS_2012 = {"time": {1, 3}, "INT": {1, 2}, "UTI": {1, 2}, "EFF": {1, 2}, "SC": {2, 3}}
YEARS[2012]["forms"] = FORMS_2012
ST57 = [f"ST57Q0{i}" for i in range(1, 7)]


# ---------------------------------------------------------------- per-country estimation

def country_stats(X: np.ndarray, pvs: np.ndarray, W: np.ndarray, names: list[str], cfg: dict) -> dict:
    """X (n, k) questionnaire columns named `names` (time first); pvs (n, M); W (n, 81). Rubin over PVs."""
    k = X.shape[1]
    Rs = np.stack([wcorr_reps(np.column_stack([X, pvs[:, m]]), W) for m in range(pvs.shape[1])])  # (M, 81, k+1, k+1)
    pv, t = k, 0
    ix = {n: i for i, n in enumerate(names)}
    out = {}
    for role in ("V", "E"):
        for b in cfg[role]:
            out[f"beta_{b}_time_given_pv"] = pooled(std_beta(Rs, t, [ix[b], pv])[..., 0], C_FAY)
            out[f"r_{b}_time"] = pooled(Rs[..., ix[b], t], C_FAY)
    vs, es = list(cfg["V"]), list(cfg["E"])
    joint = std_beta(Rs, t, [ix[vs[0]], ix[es[0]], pv])
    out[f"joint_beta_{vs[0]}"] = pooled(joint[..., 0], C_FAY)
    out[f"joint_beta_{es[0]}"] = pooled(joint[..., 1], C_FAY)
    for a, b in cfg["r_pairs"]:
        out[f"r_{a}_{b}"] = pooled(Rs[..., ix[a], ix[b]], C_FAY)
        out[f"partial_r_{a}_{b}_given_pv"] = pooled(partial_r(Rs, ix[a], ix[b], [pv]), C_FAY)
    return out


def stat_specs(cfg: dict) -> list[tuple[str, tuple, str, int]]:
    """(key, roles in column order, kind, index) for every statistic country_stats computes; time is 'time'."""
    specs = []
    for role in ("V", "E"):
        for b in cfg[role]:
            specs += [(f"beta_{b}_time_given_pv", ("time", b), "beta", 0), (f"r_{b}_time", ("time", b), "r", 0)]
    v0, e0 = list(cfg["V"])[0], list(cfg["E"])[0]
    specs += [(f"joint_beta_{v0}", ("time", v0, e0), "joint", 0), (f"joint_beta_{e0}", ("time", v0, e0), "joint", 1)]
    for a, b in cfg["r_pairs"]:
        specs += [(f"r_{a}_{b}", (a, b), "r", 0), (f"partial_r_{a}_{b}_given_pv", (a, b), "partial", 0)]
    return specs


def stat_sample(roles: tuple, cols: dict, form: np.ndarray, forms: dict) -> np.ndarray:
    """Students whose form carries every role and who have a value on each (amendment 1)."""
    ok = np.isin(form, sorted(set.intersection(*(forms[r] for r in roles))))
    for r in roles:
        ok &= np.isfinite(cols[r])
    return ok


def rotated_stats(cols: dict, form: np.ndarray, pvs: np.ndarray, W: np.ndarray, cfg: dict,
                  min_n: int = MIN_N) -> tuple[dict, dict]:
    """As country_stats, but each statistic on its own form sample. cols {role: (n,)} with NaN for missing; pvs and
    W already valid. Returns (stats, n per statistic); a statistic with fewer than min_n students is left out."""
    out, ns, cache = {}, {}, {}
    for key, roles, kind, j in stat_specs(cfg):
        ok = stat_sample(roles, cols, form, cfg["forms"])
        ns[key] = int(ok.sum())
        if ns[key] < min_n:
            continue
        if roles not in cache:
            X = np.column_stack([cols[r][ok] for r in roles])
            cache[roles] = np.stack([wcorr_reps(np.column_stack([X, pvs[ok, m]]), W[ok]) for m in range(pvs.shape[1])])
        Rs, pv = cache[roles], len(roles)
        if kind == "beta":
            out[key] = pooled(std_beta(Rs, 0, [1, pv])[..., 0], C_FAY)
        elif kind == "joint":
            out[key] = pooled(std_beta(Rs, 0, [1, 2, pv])[..., j], C_FAY)
        elif kind == "r":
            out[key] = pooled(Rs[..., 0, 1], C_FAY)
        else:
            out[key] = pooled(partial_r(Rs, 0, 1, [pv]), C_FAY)
    return out, ns


def summarise(per: dict, rng, keys: list[str] | None = None) -> dict:
    """Median, IQR, bootstrap CI of the median over countries, and per-country significance counts."""
    stats = sorted({s for c in per.values() for s in c})
    res = {}
    cn0 = list(per) if keys is None else [c for c in per if c in keys]
    for s in stats:
        cn = [c for c in cn0 if s in per[c]]
        if not cn:
            continue
        v = np.array([per[c][s]["est"] for c in cn])
        lo = np.array([per[c][s]["ci"][0] for c in cn])
        hi = np.array([per[c][s]["ci"][1] for c in cn])
        boots = np.median(v[rng.integers(0, len(v), (2000, len(v)))], axis=1)
        med = float(np.median(v))
        ci = [float(x) for x in np.percentile(boots, [2.5, 97.5])]
        res[s] = {"countries": len(v), "median": med, "q1": float(np.percentile(v, 25)),
                  "q3": float(np.percentile(v, 75)), "median_ci": ci, "band_rule_a": band_a(med, *ci),
                  "n_sig_pos": int((lo > 0).sum()), "n_sig_neg": int((hi < 0).sum()),
                  "min": float(v.min()), "max": float(v.max())}
    return res


# ---------------------------------------------------------------- synthetic floor

def synthetic_country(rng, n: int, plant: dict) -> tuple[dict, dict]:
    """Columns time, INT, EFF, SC; theta latent; 10 PVs and the EAP. Returns data and planted truths."""
    from survey_est import std_beta as sb
    # correlation matrix order: theta, INT, EFF, SC, time
    C = np.eye(5)
    r = {(0, 1): .20, (0, 2): .45, (0, 3): .40, (1, 2): .40, (1, 3): plant["r_sc_int"], (2, 3): .60}
    for (i, j), v in r.items():
        C[i, j] = C[j, i] = v
    # time: choose r(time, .) so the planted standardised betas given theta hold
    # beta(INT -> time | theta) = (r_it - r_i0 r_t0) / (1 - r_i0^2); fix r_t0 = .10 and solve for r_it, r_et
    rt0 = .10
    C[4, 0] = C[0, 4] = rt0
    C[4, 1] = C[1, 4] = plant["bV"] * (1 - C[1, 0] ** 2) + C[1, 0] * rt0
    C[4, 2] = C[2, 4] = plant["bE"] * (1 - C[2, 0] ** 2) + C[2, 0] * rt0
    C[4, 3] = C[3, 4] = .15
    assert np.all(np.linalg.eigvalsh(C) > 0)
    Z = rng.multivariate_normal(np.zeros(5), C, n)
    rel = .85
    err_sd = np.sqrt(1 / rel - 1)
    score = Z[:, 0] + rng.normal(0, err_sd, n)
    # posterior of theta given (score, INT, EFF, SC, time): Gaussian conditional in the joint with the score
    S = np.zeros((6, 6))
    S[:5, :5] = C
    S[5, :5] = S[:5, 5] = C[0]
    S[5, 5] = 1 + err_sd ** 2
    o = [1, 2, 3, 4, 5]
    K = S[0, o] @ np.linalg.inv(S[np.ix_(o, o)])
    obs = np.column_stack([Z[:, 1:5], score])
    mean = obs @ K
    var = S[0, 0] - K @ S[o, 0]
    pvs = mean[:, None] + rng.normal(0, np.sqrt(var), (n, 10))
    truth = {"beta_INT_time_given_pv": float(sb(C, 4, [1, 0])[0]), "beta_EFF_time_given_pv": float(sb(C, 4, [2, 0])[0]),
             "r_SC_INT": float(C[3, 1])}
    data = {"X": Z[:, [4, 1, 2, 3]], "pvs": pvs, "eap": mean[:, None]}
    return data, truth


def fay_weights(rng, n: int) -> np.ndarray:
    from scipy.linalg import hadamard
    base = np.exp(rng.normal(0, 0.3, n)) * 50
    zone = rng.integers(0, 80, n)
    unit = rng.integers(0, 2, n)
    H = hadamard(128)[1:81, 1:81]  # zone x replicate
    f = np.where((H[zone] == 1) == (unit[:, None] == 0), 1.5, 0.5)
    return np.column_stack([base, base[:, None] * f])


SYN_CFG = {"V": {"INT": None}, "E": {"EFF": None, "SC": None}, "r_pairs": [("SC", "INT")]}
SYN_NAMES = ["time", "INT", "EFF", "SC"]
SYN_KEYS = ["beta_INT_time_given_pv", "beta_EFF_time_given_pv", "r_SC_INT"]


def synthetic() -> dict:
    res = {"seeds": []}
    passes, sees_pv = True, False
    for s in range(5):
        rng = np.random.default_rng(SEED + s)
        per, per_eap, truths = {}, {}, {}
        for c in range(20):
            plant = {"bV": .05 + .20 * c / 19, "bE": -.05 + .20 * ((c * 7) % 20) / 19,
                     "r_sc_int": .45 + .20 * ((c * 3) % 20) / 19}
            d, tr = synthetic_country(rng, 4000, plant)
            W = fay_weights(rng, 4000)
            per[c] = country_stats(d["X"], d["pvs"], W, SYN_NAMES, SYN_CFG)
            per_eap[c] = country_stats(d["X"], d["eap"], W, SYN_NAMES, SYN_CFG)
            truths[c] = tr
        row, cover, total = {}, 0, 0
        for k in SYN_KEYS:
            med_hat = float(np.median([per[c][k]["est"] for c in per]))
            med_eap = float(np.median([per_eap[c][k]["est"] for c in per]))
            med_true = float(np.median([truths[c][k] for c in per]))
            cov = sum(per[c][k]["ci"][0] <= truths[c][k] <= per[c][k]["ci"][1] for c in per)
            cover += cov
            total += len(per)
            row[k] = {"median": med_hat, "median_eap": med_eap, "planted_median": med_true, "covered": int(cov),
                      "ok": abs(med_hat - med_true) <= .02}
            passes &= row[k]["ok"]
            if k != "r_SC_INT" and abs(med_eap - med_true) > abs(med_hat - med_true):
                sees_pv = True
        row["coverage"] = cover / total
        passes &= row["coverage"] >= .85
        res["seeds"].append(row)
        print(f"seed {s}: " + " | ".join(f"{k} {row[k]['median']:.3f} (EAP {row[k]['median_eap']:.3f}, planted "
                                          f"{row[k]['planted_median']:.3f})" for k in SYN_KEYS)
              + f" | coverage {row['coverage']:.2f}")
    res["passes"] = bool(passes)
    res["floor_sees_pv_mishandling"] = bool(sees_pv)
    OUT.mkdir(exist_ok=True)
    (OUT / "pisa-targets-synthetic.json").write_text(json.dumps(res, indent=1) + "\n")
    print("FLOOR", "PASSES" if passes else "FAILS", "| EAP check", "SEES IT" if sees_pv else "BLIND")
    return res


SYN_FORMS = {"time": FORMS_2012["time"], "INT": FORMS_2012["INT"], "EFF": FORMS_2012["EFF"], "SC": FORMS_2012["SC"]}


def synthetic_rotated() -> dict:
    """Amendment 1, check (ii): the floor's worlds, each student given a form at random, off-form values blanked.
    Check (i) first: on complete data rotated_stats must reproduce country_stats exactly."""
    cfg = {**SYN_CFG, "forms": SYN_FORMS}
    rng = np.random.default_rng(SEED + 99)
    d, _ = synthetic_country(rng, 4000, {"bV": .15, "bE": .05, "r_sc_int": .55})
    W = fay_weights(rng, 4000)
    full = country_stats(d["X"], d["pvs"], W, SYN_NAMES, cfg)
    allf = {**cfg, "forms": {r: {1, 2, 3} for r in SYN_FORMS}}
    cols = {n: d["X"][:, i] for i, n in enumerate(SYN_NAMES)}
    rot, _ = rotated_stats(cols, np.ones(4000, int), d["pvs"], W, allf)
    gap = max(abs(full[k][f] - rot[k][f]) for k in full for f in ("est", "se"))
    assert set(full) == set(rot) and gap < 1e-12, f"rotated_stats differs from country_stats on complete data: {gap}"
    print(f"check (i): rotated_stats == country_stats on complete data ({len(full)} statistics, max gap {gap:.1e})")
    res = {"equivalence_max_gap": gap, "seeds": []}
    passes = True
    for s in range(5):
        rng = np.random.default_rng(SEED + s)
        per, truths, nmin = {}, {}, 10 ** 9
        for c in range(20):
            plant = {"bV": .05 + .20 * c / 19, "bE": -.05 + .20 * ((c * 7) % 20) / 19,
                     "r_sc_int": .45 + .20 * ((c * 3) % 20) / 19}
            d, tr = synthetic_country(rng, 4000, plant)
            W = fay_weights(rng, 4000)
            form = rng.integers(1, 4, 4000)
            cols = {n: np.where(np.isin(form, sorted(SYN_FORMS[n])), d["X"][:, i], np.nan)
                    for i, n in enumerate(SYN_NAMES)}
            per[c], ns = rotated_stats(cols, form, d["pvs"], W, cfg)
            nmin = min(nmin, *(ns[k] for k in SYN_KEYS))
            truths[c] = tr
        row, cover, total = {"min_n_per_statistic": nmin}, 0, 0
        for k in SYN_KEYS:
            med_hat = float(np.median([per[c][k]["est"] for c in per]))
            med_true = float(np.median([truths[c][k] for c in per]))
            cov = sum(per[c][k]["ci"][0] <= truths[c][k] <= per[c][k]["ci"][1] for c in per)
            cover += cov
            total += len(per)
            row[k] = {"median": med_hat, "planted_median": med_true, "covered": int(cov),
                      "ok": abs(med_hat - med_true) <= .02}
            passes &= row[k]["ok"]
        row["coverage"] = cover / total
        passes &= row["coverage"] >= .85
        res["seeds"].append(row)
        print(f"seed {s} (rotated, min n {nmin}): " + " | ".join(
            f"{k} {row[k]['median']:.3f} (planted {row[k]['planted_median']:.3f})" for k in SYN_KEYS)
              + f" | coverage {row['coverage']:.2f}")
    res["passes"] = bool(passes)
    OUT.mkdir(exist_ok=True)
    (OUT / "pisa-targets-synthetic-rotated.json").write_text(json.dumps(res, indent=1) + "\n")
    print("ROTATED FLOOR", "PASSES" if passes else "FAILS")
    return res


# ---------------------------------------------------------------- loading

def load_2022(cols: list[str]):
    import pyreadstat
    z = zipfile.ZipFile(data_path("PISA_DIR") / "STU_QQQ_SPSS.zip")
    name = [n for n in z.namelist() if n.upper().endswith(".SAV")][0]
    tmp = data_path("PISA_DIR") / name.split("/")[-1]
    if not tmp.exists():
        z.extract(name, data_path("PISA_DIR"))
        (data_path("PISA_DIR") / name).rename(tmp)
    d, meta = pyreadstat.read_sav(str(tmp), usecols=cols, user_missing=False)
    return d, meta


def parse_spss_syntax(text: str) -> tuple[dict, dict]:
    """Column positions {var: (start, end)} from DATA LIST, and missing values {var: [codes]}."""
    body = text[text.upper().index("DATA LIST"):]
    body = body[:body.index(".\n") if ".\n" in body else len(body)]
    pos = {m.group(1).upper(): (int(m.group(2)), int(m.group(3)))
           for m in re.finditer(r"([A-Za-z][A-Za-z0-9_]*)\s+(\d+)\s*-\s*(\d+)", body)}
    miss = {}
    for m in re.finditer(r"MISSING\s+VALUES\s+([^.]*)\.", text, re.I):
        for g in re.finditer(r"([A-Za-z0-9_ ]+?)\s*\(([^)]*)\)", m.group(1)):
            codes = [float(x) for x in re.findall(r"-?\d+\.?\d*", g.group(2))]
            for v in g.group(1).split():
                miss[v.upper()] = codes
    return pos, miss


def load_2012(cols: list[str]):
    import pandas as pd
    root = data_path("PISA2012_DIR")
    syn = next(root.glob("*student questionnaire*.txt"))
    pos, miss = parse_spss_syntax(syn.read_text(errors="replace"))
    cs = [(pos[c][0] - 1, pos[c][1]) for c in cols]
    d = pd.read_fwf(root / "INT_STU12_DEC03.txt", colspecs=cs, names=cols, dtype=str)
    for c in cols:
        if c == "CNT":
            continue
        v = pd.to_numeric(d[c], errors="coerce")
        if c in miss:
            v = v.where(~v.isin(miss[c]))
        d[c] = v
    return d, None


def rotation_2012() -> dict:
    """Amendment 1, check (iii): counts only. Per country x form, per country x statistic sample, valid values off
    their form, and the OUTHOURS / ST57Q02 double-count test."""
    cfg = YEARS[2012]
    roles = {"time": cfg["time"], **cfg["V"], **cfg["E"]}
    d, _ = load_2012(["CNT", "QUESTID", *roles.values(), *ST57])
    for c in roles.values():
        d[c] = d[c].where(d[c] < cfg["missing_ge"])
    form = d["QUESTID"].to_numpy()
    res = {"questid_values": {str(k): int(v) for k, v in d["QUESTID"].value_counts(dropna=False).items()},
           "off_form_valid": {}, "on_form_missing": {}, "by_country_form": {}, "by_country_statistic": {}}
    for r, c in roles.items():
        on = np.isin(form, sorted(FORMS_2012[r]))
        res["off_form_valid"][c] = int((~on & d[c].notna()).sum())
        res["on_form_missing"][c] = int((on & d[c].isna()).sum())
    specs = {k: rs for k, rs, _, _ in stat_specs(cfg)}
    for cnt, g in d.groupby("CNT"):
        res["by_country_form"][str(cnt)] = {str(k): int(v) for k, v in g["QUESTID"].value_counts().items()}
        cols = {r: g[c].to_numpy(float) for r, c in roles.items()}
        res["by_country_statistic"][str(cnt)] = {k: int(stat_sample(rs, cols, g["QUESTID"].to_numpy(), FORMS_2012).sum())
                                                 for k, rs in specs.items()}
    items = d[ST57].copy()
    for c in ST57:  # two-digit hour items: 97 N/A, 98 invalid, 99 missing, if the syntax does not declare them
        items[c] = items[c].where(items[c] < 97)
    full = items.notna().all(axis=1) & d["OUTHOURS"].notna()
    oh = d.loc[full, "OUTHOURS"]
    s_all = items[full].sum(axis=1)
    s_no2 = items[full].drop(columns="ST57Q02").sum(axis=1)
    res["outhours_double_count"] = {"n_all_six_valid": int(full.sum()),
                                    "share_eq_sum_all_six": float(((oh - s_all).abs() < .01).mean()),
                                    "share_eq_sum_without_q02": float(((oh - s_no2).abs() < .01).mean())}
    (OUT / "pisa2012-rotation-counts.json").write_text(json.dumps(res, indent=1) + "\n")
    print("QUESTID", res["questid_values"], "| off-form valid", res["off_form_valid"])
    print("OUTHOURS double count:", res["outhours_double_count"])
    return res


def analyse(year: str) -> None:
    year = int(year)
    cfg = YEARS[year]
    syn = json.loads((OUT / "pisa-targets-synthetic.json").read_text())
    if year == 2012:  # amendment 1: the rotated floor must pass too
        rot = OUT / "pisa-targets-synthetic-rotated.json"
        syn["passes"] = syn["passes"] and rot.exists() and json.loads(rot.read_text())["passes"]
    beliefs = {**cfg["V"], **cfg["E"]}
    names = ["time"] + list(beliefs)
    pv_cols = [f"PV{m}MATH" for m in range(1, cfg["npv"] + 1)]
    rep_cols = [f"{cfg['rep']}{r}" for r in range(1, 81)]
    extra = ["OECD"] if year == 2022 else ["QUESTID"]
    cols = ["CNT", cfg["time"], *beliefs.values(), *pv_cols, cfg["w"], *rep_cols, *extra]
    d, _ = (load_2022 if year == 2022 else load_2012)(cols)
    for c in [cfg["time"], *beliefs.values()]:  # PISA missing codes, in case the file does not declare them
        d[c] = d[c].where(d[c] < cfg["missing_ge"])
    rng = np.random.default_rng(SEED)
    per, dropped, ns, oecd = {}, {}, {}, []
    for cnt, g in d.groupby("CNT"):
        if year == 2012:  # amendment 1: each statistic on the students whose form carries its variables
            g = g.dropna(subset=[*pv_cols, cfg["w"]])
            g = g[g[cfg["w"]] > 0]
            cols = {"time": g[cfg["time"]].to_numpy(float), **{b: g[c].to_numpy(float) for b, c in beliefs.items()}}
            st, nst = rotated_stats(cols, g["QUESTID"].to_numpy(), g[pv_cols].to_numpy(float),
                                    g[[cfg["w"], *rep_cols]].to_numpy(float), cfg)
            short = {k: n for k, n in nst.items() if n < MIN_N}
            if short:
                dropped[str(cnt)] = short
            if st:
                per[str(cnt)], ns[str(cnt)] = st, nst
            continue
        sub = g.dropna(subset=[cfg["time"], *beliefs.values(), *pv_cols, cfg["w"]])
        sub = sub[sub[cfg["w"]] > 0]
        if len(sub) < MIN_N:
            dropped[str(cnt)] = int(len(sub))
            continue
        X = sub[[cfg["time"], *beliefs.values()]].to_numpy(float)
        W = sub[[cfg["w"], *rep_cols]].to_numpy(float)
        per[str(cnt)] = country_stats(X, sub[pv_cols].to_numpy(float), W, names, cfg)
        ns[str(cnt)] = int(len(sub))
        if year == 2022 and (sub["OECD"] == 1).all():
            oecd.append(str(cnt))
    res = {"calibration": "synthetic floor passes" if syn["passes"] else "UNCALIBRATED", "year": year,
           "variables": {"time": cfg["time"], **beliefs}, "countries": len(per), "dropped_lt_500": dropped,
           "n_by_country": ns, "pooled": summarise(per, rng),
           "pooled_oecd": summarise(per, rng, oecd) if oecd else None, "per_country": per}
    (OUT / f"pisa{year}-targets.json").write_text(json.dumps(res, indent=1) + "\n")
    nstud = sum(ns.values()) if year == 2022 else "per-statistic"
    print(f"PISA {year}: {len(per)} countries, {nstud} students; dropped {dropped}")
    print("| statistic | countries | median [95% CI] | IQR | min-max | sig + / - | band (a) |\n|---|---|---|---|---|---|---|")
    for k, s in res["pooled"].items():
        print(f"| {k} | {s['countries']} | {s['median']:.3f} [{s['median_ci'][0]:.3f}, {s['median_ci'][1]:.3f}] | "
              f"{s['q1']:.3f}-{s['q3']:.3f} | {s['min']:.3f}-{s['max']:.3f} | {s['n_sig_pos']}/{s['n_sig_neg']} | "
              f"{s['band_rule_a'][0]:.3f}-{s['band_rule_a'][1]:.3f} |")
    for c in ("USA", "GBR", "QUR", "QUK"):
        if c in per:
            print(c, {k: f"{v['est']:.3f} [{v['ci'][0]:.3f}, {v['ci'][1]:.3f}]" for k, v in per[c].items()})


if __name__ == "__main__":
    if sys.argv[1] == "synthetic":
        synthetic_rotated() if sys.argv[2:] == ["rotated"] else synthetic()
    elif sys.argv[1] == "rotation":
        rotation_2012()
    else:
        analyse(sys.argv[2])
