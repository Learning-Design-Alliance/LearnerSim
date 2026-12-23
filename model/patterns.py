"""
Run the whole-model simulator once and score it against the twelve pre-registered patterns
(PREREGISTRATION.md, committed before any run). Experiments branch from the main world at the day
stated, so every pattern comes from the same learners. No corpus is read.

    python3 patterns.py            # v0, seed 0
    python3 patterns.py --seed 1   # a replicate

Writes out/patterns-<version>-seed<seed>.json.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from types import MappingProxyType

import numpy as np

import gap_carry as GC
import open_tasks as O
import response as RSP
import world as W

VERSION = "v7k-ee" + ("-" + __import__("os").environ["TAG"] if __import__("os").environ.get("TAG") else "")
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
BANDS = _SB.restore("model/patterns.py:BANDS", {  # copied from PREREGISTRATION.md
"P1_gain": (0.02, 0.10),
    "P2_achievement": (0.55, 0.80), "P2_self_concept": (-0.05, 0.25),

"P5_item_repeat": (0.02, 0.12),
    "P6_support": (0.20, 1.20),
    "P7_item_ratio": (-np.inf, 0.20), 

    "P9_testing": (0.20, 0.90),

    "P13_summer_loss": (0.05, 0.35),  # corrected after review K15 (PREREGISTRATION.md)
    "T1_dip_share": (0.60, 0.90), 
    "C4_bottom": (0.20, 0.40), "C4_top": (0.50, 0.75), "C4_gap": (0.15, np.inf),

"Z1_hint_test": (-0.03, 0.03),
"G1_pap": (0.02, 0.18), "G1_pav": (-0.22, -0.06),
    "G2_share": (0.01, 0.06), "G2_heavy": (0.05, 0.20), 
"G3_value": (-0.35, -0.12),

    "H1_bottom": (0.05, 0.20), "H1_top": (0.18, 0.40),
    "S1_harvesters": (0.01, 0.06),
    "M1_switch_rw": (0.02, 0.12), "M1_asymmetry": (5, np.inf), 
    "M2_ratio": (0.6, 1.6),
    "M3_pairs": (-0.30, -0.03), "M3_right_hub": (-np.inf, -1e-9),
"M4_isolates": (0.02, 0.10), "M4_reciprocity": (0.30, 0.60), 
    "PH_intrusive": (-np.inf, -1e-9), "PH_supportive": (1e-9, np.inf),
    "N1_low": (-np.inf, 0.20), "N1_high": (0.60, np.inf),

"LB_ratio": (2.0, np.inf), 
    "LD_low": (-0.10, 0.10), "LD_high": (1e-9, np.inf), 
"AT2_r": (-np.inf, 0.35), 
"PS1_spin": (0.005, 0.12), "PS2_quit": (0.04, 0.20),
    "PS2_share": (0.30, 0.60),

"NWc_gap_sd": (2, 4), "NWi_wicked": (2, 4),
    "KPa_diff": (0.20, 0.45), "KPb_before": (0.60, 0.80), "KPb_strong": (0.55, 0.75),
    "KPb_weak_e": (0.40, 0.60), "KPc_l1": (0.70, 0.85), "KPc_ratio": (3, 5), 
"TG_ratio": (1.8, np.inf), 
"IL1_d1": (0.20, 0.70),
})
BUILT_IN = {"P6", "P9"}

# Instrument per harness (QUEUE 2c; PREREGISTRATION, "Instrument per harness (2c)"): the format, options, keyed and
# lure options of each harness's source. Read only through instrument(), which returns None (the item's drawn
# format, step 3) unless W.INSTR_2C. Read-only: OVERRIDE cannot change it.
INSTRUMENT = MappingProxyType({
    "KP-b": RSP.FCI_FM, "KP-c": RSP.FCI_FM,  # one read of the same five items serves both
    "KPa-school": RSP.CR, "KPa-everyday": RSP.Instrument(True, 5, 1, 1),
    "KP-g": RSP.CR, "TK": RSP.MC5, "RF1": (RSP.CR, RSP.MC4),  # RF1: by position in the trap list, even CR
    "EE": RSP.MC4, "HC1": RSP.CR, "M1": RSP.MC4, "M2": RSP.Instrument(True, 3), "M3": RSP.CR,
    "PS4": RSP.Instrument(True, 2), "P4": RSP.CR, "LDf": RSP.MC4,  # LDf: its multiple-choice arm
})


# Blind target and harness review (PREREGISTRATION, "C4, LA and EE1", 2026-11-01). 1: C4S's thirds are 30/40/30 by
# observed leave-one-out accuracy; LA gives the registered 20 items; EE1 follows Eedi M2 (deciles by leave-one-out
# accuracy, popular option picked on a holdout half of learners). 0 reproduces the harnesses before the review.
# Settable as OVERRIDE=patterns.HARNESS_1101=1. Default 1 since D0038 (the review's "from the next registration");
# 0 reproduces the harnesses wave 1 and earlier runs read.
HARNESS_1101 = 1
H1101_HOLDOUT = 1101  # EE1's holdout halves draw from their own stream, so nothing else moves
EEDI_MIN_ANSWERS = 20  # Eedi M2/M4: learners with at least 20 answers

# Blind target and harness review (PREREGISTRATION, "P1, SL1 and H1", 2026-11-01). 1 adds *_1101b keys beside the
# registered ones, which keep the pre-review harness: P1's full model nests the general one (as the source's C2 nests
# C2g); H1 is Wood & Wood 1999's chance that an error is followed by a help request, by median split of the pre-test.
# 0 reproduces the harnesses before the review. Settable as OVERRIDE=patterns.HARNESS_1101B=1.
HARNESS_1101B = 0
# HARNESS_1104 (default 1 since D0038; 0 reproduces wave 1 and earlier runs): LC on midrank rho within constructed response,
# Z1 on the unit's own test (reviews/2026-11-04-lc-z1-harness-review.md: LC APPROVE WITH CHANGES (midrank), Z1 APPROVE
# THE SWAP)
HARNESS_1104 = 1
# HARNESS_P8REL (default 1 since D0030: P8_pre_post is scored as P8_pre_post_dis; 0 skips it): P8_pre_post's own instrument
# reliability. Two fresh random 40-item forms in the same sitting, on a branch with its own stream (so the run's draws
# are unchanged), at the pre and the post time point; P8_pre_post_dis = P8_pre_post / sqrt(rel_pre * rel_post), to be
# read against the source's latent band (MAP fall-spring .85-.89 over marginal reliability .95-.98: [.867, .937]).
HARNESS_P8REL = 1
# HARNESS_OCCRT (default 0; reviews/2026-11-05-occ-sd-source.md s1): OCC_SD's harness check. At P8's pre time point,
# on a branch with its own streams (nothing the run draws moves): two fresh random 40-item maths forms in one sitting,
# then five school days (one calendar week) and a third form. OCC_rt_same = r(form 1, form 2); OCC_rt_week = mean of
# r(form 1, form 3) and r(form 2, form 3); OCC_retest_drop = (same - week) / same. The source's criterion: .06, .03-.08.
HARNESS_OCCRT = 0
SU_R = 10  # sittings per expected score (K15's true scores)
Z1_SHIFTS = (1.0, 2.0, 3.0)  # Z1 difficulty grid (logits added to the practised items), read on spent seeds
# ST3a (K48 review, 2 Nov; stub PREREGISTRATION "ST3a multi-lag stability harness"): maths stability by lag, same season,
# alternate forms. Waves at the start of years 1, 2 and 3; year 3's start is the end of year 2 plus a second summer
# (decay_to on a branch: the base model's summer is closed-form forgetting, so no third year is simulated). Branches
# only: the main stream's draws are untouched. 0 adds nothing (reproduces every earlier run).
HARNESS_ST3 = 0
# S2 (K50 SM1/SM2): accuracy by position in a 40-item maths test sitting (fresh random items per learner, so
# position is not confounded with item), on a branch at the end of year 2. 0 adds nothing.
HARNESS_STAMINA = 1  # on since S2's adoption (2026-11-02)
# C1 and C2 (Koedinger et al. 2023): iAFM fitted to each taught domain's first attempts per learner and component
# (iafm.py; its detection floor out/audit/iafm-floor.json). 0 (default) adds nothing; the next registration turns it on,
# so no model value for these held-out targets exists before they are scored. Settable as OVERRIDE=patterns.HARNESS_IAFM=1.
HARNESS_IAFM = 0
# HARNESS_IAFM_EXACT (default 0; STAGED, not applied; traces/iafm_determinism.md): 1 fits the iAFM with the exact
# gradient and a Newton polish (iafm.fit_iafm exact=True), which reaches the maximum and does not depend on the maths
# library's rounding; 0 is the fit every stored run used. Settable as OVERRIDE=patterns.HARNESS_IAFM_EXACT=1.
HARNESS_IAFM_EXACT = 0
# HARNESS_IL3Q (default 0; STAGED, not applied; traces/il3_harness_fix.md, README "IL3: the staged
# within-position split"): 1 adds IL3q_high, IL3q_low and IL3q_D beside IL3_high/IL3_low. At each position q the more
# similar of the two domains' components goes to the high group, so each group holds one component per position (the
# median split's groups mixed one-neighbour ends with two-neighbour middles, which moved its null by about .1 either
# way). A tie at any q gives NaN. Computed after every draw of il_interleaving from values it already holds: no stream
# moves. credit rule (5-seed mean of IL3q_D above +.04) is a registration's, scored by il3_credit.py.
HARNESS_IL3Q = 0
# HARNESS_HINTS_ONLY (default 0; fix-queue row 186, diag/_flags.py): the five statistics that turn help off
# (ld_practice, le_transfer, tf_tg, il_interleaving, sp1_spacing) mean 'no hints' only (David, 19 Nov). 1: they call
# attempt(hints=False), so rapid guessing, gaming and attribution run as usual (world.HELP_OK_SPLIT 1 restricted to these
# five calls). 0: attempt(help_ok=False) as before, bit-identical. Settable as OVERRIDE=patterns.HARNESS_HINTS_ONLY=1.
HARNESS_HINTS_ONLY = 0


def _no_help():
    """The help keyword of the five help-off statistics (row 186): hints off only under HARNESS_HINTS_ONLY."""
    return {"hints": False} if HARNESS_HINTS_ONLY else {"help_ok": False}
ST3_FORMS = (8301, 8302, 8303)
P1_RIDGE_GRID = (1e-2, 1e-1, 1.0, 10.0, 1e2, 1e3, 1e4)  # HARNESS_1101B: ridge on P1's deviations, by inner CV


def loo_deciles(s, n, i, y, min_n=EEDI_MIN_ANSWERS):
    """Eedi's ability deciles (as defined by a study not yet published, D0004): an answer y of learner i is placed by the
    learner's accuracy on their other answers, against decile edges of learners' accuracy (s right of n answers,
    learners with >= min_n). Deciles 1-10; 0 for learners with too few answers."""
    ok = n >= min_n
    edges = np.quantile(s[ok] / n[ok], np.arange(1, 10) / 10)
    loo = (s[i] - y) / np.maximum(n[i] - 1, 1)
    return np.where(ok[i], np.searchsorted(edges, loo, side="right") + 1, 0)


def instrument(harness):
    """The instrument a harness answers on: its source's with INSTR_2C, else None. Every 2c change reads this."""
    return INSTRUMENT[harness] if W.INSTR_2C else None


def logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def fit_logistic(X, y, offset, ridge=1e-2, iters=50, pen=None):
    """pen: a ridge per column of X in place of ridge. The intercept is not penalised, so where every fitted probability
    saturates at 0 or 1 (separation, or an offset that already decides each answer) its weights underflow and H is
    singular: the Newton step is then the least-squares one (issue #430), and every other fit is unchanged bit for bit."""
    X = np.column_stack([np.ones(len(y)), X])
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(X @ b + offset)))
        if pen is None:
            g = X.T @ (y - p) - ridge * np.r_[0, b[1:]]
            H = (X * (p * (1 - p))[:, None]).T @ X + ridge * np.diag(np.r_[0, np.ones(len(b) - 1)])
        else:
            g = X.T @ (y - p) - np.r_[0, pen] * b
            H = (X * (p * (1 - p))[:, None]).T @ X + np.diag(np.r_[0, pen])
        try:
            step = np.linalg.solve(H, g)
        except np.linalg.LinAlgError:
            step = np.linalg.lstsq(H, g, rcond=None)[0]
        b += step
        if np.abs(step).max() < 1e-8:
            break
    return b


def cv_logloss(X, y, offset, folds):
    """Two-fold log-loss (nats per observation) of y ~ offset + X, folds by learner."""
    ll = np.empty(len(y))
    for f in (0, 1):
        tr, te = folds != f, folds == f
        b = fit_logistic(X[tr], y[tr], offset[tr])
        eta = np.column_stack([np.ones(te.sum()), X[te]]) @ b + offset[te]
        p = np.clip(1 / (1 + np.exp(-eta)), 1e-6, 1 - 1e-6)
        ll[te] = -(y[te] * np.log(p) + (1 - y[te]) * np.log(1 - p))
    return ll.mean()


def item_offset(item, y, folds):
    """Out-of-fold item difficulty on the logit scale."""
    off = np.zeros(len(y))
    for f in (0, 1):
        tr, te = folds != f, folds == f
        n = np.bincount(item[tr], minlength=item.max() + 1)
        c = np.bincount(item[tr], weights=y[tr], minlength=item.max() + 1)
        off[te] = logit((c[item[te]] + 1) / (n[item[te]] + 2))
    return off


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


# HARNESS_SUFIX (default 0; a corrected statistic definition, from a code review of 2 Dec 2026):
# SU_year_gain_sd_ratio_theta divides raw theta averaged over all eight maths components, four of them untaught by day
# 180, while its source (Atteberry & McEachin's latent gain SD over NWEA's spring SD) is on RIT, a Rasch logit scale
# over the content the test covers. A ratio of SDs is not invariant to theta = 0.6 exp(ability / 1.6). 1 adds, from
# values already held (no draw):
#   SU_year_gain_sd_ratio_logit  year 1, day 0 to the last school day before the summer, components 0-3 (the taught
#                                ones), on world.ability;
#   SU_y2_gain_sd_ratio_logit    year 2, fall (after the summer) to spring (end of day 359), all eight components (all
#                                taught by then), on world.ability: the source's fall-to-spring gain over the spring SD,
#                                with year 1's attainment in the spring level as the source's prior attainment is.
# The theta keys are unchanged.
HARNESS_SUFIX = 0
SU_TAUGHT = tuple(range(W.SUMMER_AT // W.DAYS_PER_COMP))  # maths components taught before the summer (0-3)


def su_level(th, comps=None):
    """Each learner's level on the model's logit scale (world.ability), averaged over maths components comps (positions
    within the domain; None: every column of th)."""
    th = np.asarray(th) if comps is None else np.asarray(th)[:, list(comps)]
    return W.ability(th).mean(1)


def su_ratio(l0, l1):
    """SD(l1 - l0) / SD(l1): the spread of the gain over the spread of the later level."""
    return float(np.std(l1 - l0, ddof=1) / np.std(l1, ddof=1))


def parallel_rel(w, seed: int, at: int) -> float:
    """HARNESS_P8REL: r between two fresh random-form maths tests (test_score's defaults, form=None) given in one sitting
    on a branch; own stream [seed, 9960, at], so nothing the run draws moves. The parallel-forms reliability of the
    instrument P8_pre_post uses (no occasion error, as the source's marginal reliability)."""
    b = W.branch(w)
    b.rng = np.random.default_rng([int(seed), 9960, int(at)])
    if getattr(b, "obs_rng", None) is not None:
        b.obs_rng = np.random.default_rng([int(seed), 9961, int(at)])
    return corr(W.test_score(b, W.MATHS), W.test_score(b, W.MATHS))


# HARNESS_SU4R (default 0; a corrected statistic definition, from a blind derivation of the source's estimand):
# SU4_home_r2_theta is r^2 of the summer change in raw theta over all eight maths components (four untaught) on the home
# factor h. The source (von Hippel, Workman & Downey 2018, Table 5) is a signed, weak relation (higher SES, slightly
# better summers) on an IRT scale, and r^2 hides the sign, which in the model is the contest between decay (falls with
# level, which h raises) and summer use (rises with h). 1 adds, from values already held (no draw):
#   SU4_home_r_logit   corr(summer change in world.ability averaged over the taught components 0-3, h), signed;
#   SU4_home_r_escore  corr(summer change in the expected score on form 1301, h), signed (SU4_home_r2's measure).
HARNESS_SU4R = 0


def occ_retest(w, seed: int) -> dict:
    """HARNESS_OCCRT: same-day against one-week parallel-form retest of the maths test (harness check)."""
    b = W.branch(w)
    b.rng = np.random.default_rng([int(seed), 9962])
    if getattr(b, "obs_rng", None) is not None:
        b.obs_rng = np.random.default_rng([int(seed), 9963])
    f1, f2 = W.test_score(b, W.MATHS), W.test_score(b, W.MATHS)
    for _ in range(5):
        W.school_day(b)
    f3 = W.test_score(b, W.MATHS)
    same, week = corr(f1, f2), (corr(f1, f3) + corr(f2, f3)) / 2
    return {"OCC_rt_same": same, "OCC_rt_week": week, "OCC_retest_drop": (same - week) / same}


# HARNESS_A3 (default 0; a corrected statistic definition, from a code review of 2 Dec 2026): test_score's default pool
# runs to comp(d, day // DAYS_PER_COMP) inclusive, so a sitting before the day's events on the first day of a block
# includes the component whose first lesson is that day (at day 180, component 4). P13_summer_loss, the SU expected
# scores (su_upto), pre_maths and the self-concept year-1 wave all sit there. 1 adds P13_summer_loss_taught: the same
# form before and after the break on the taught pool only (upto = taught_upto(day)), on branches with their own streams
# [seed, 9990, 0 / 1], so nothing the run draws moves. Moving su_upto, pre_maths and explore_selfconcept to taught_upto
# changes every statistic that reads them: that is a base change, not a key.
HARNESS_A3 = 0


def taught_upto(day: int) -> int:
    """The last maths position taught before day's events (a sitting before school_day(day)). Day 0 keeps component 0, as
    test_score's default does, so a pool is never empty."""
    return int(min(W.PER_DOMAIN - 1, max(0, (day - 1) // W.DAYS_PER_COMP)))


def _own_stream(w, seed, tag):
    b = W.branch(w)
    b.rng = np.random.default_rng([int(seed), 9990, int(tag)])
    if getattr(b, "obs_rng", None) is not None:
        b.obs_rng = np.random.default_rng([int(seed), 9991, int(tag)])
    return b


def stamina_stats(w):
    """S2/K50: per learner, correct answers by position in one 40-item maths sitting; quarters of 10 items. SM_slope =
    mean over learners of the OLS slope of correctness on position (per 10 items, in proportion points); SM_t = its
    one-sided t over learners (SM1 asks for a significant decline); SM_q1..q4 the quarter accuracies.
    What it can test (from a code review, 2 Dec 2026): items are fresh and random per learner, so position carries no
    item difficulty, and the only position term in test_score is STAMINA's centred effort decline, entering the logit as
    ZETA x STAMINA x (position - mean) / 10. SM_slope is therefore 0 in expectation at STAMINA 0 and negative for every
    STAMINA > 0: a band's upper edge below 0 cannot fail in a search whose STAMINA range starts above 0, and its lower
    edge constrains the product STAMINA x ZETA (through the response curve). It is a readout of two constants, not a
    test of a mechanism."""
    y, _ = W.test_score(W.branch(w), W.MATHS, n_items=40, raw=True)
    y = y.astype(float)
    x = (np.arange(40) - 19.5) / 10.0
    slopes = (y - y.mean(1, keepdims=True)) @ x / (x @ x)
    out = {f"SM_q{i + 1}": float(y[:, 10 * i:10 * (i + 1)].mean()) for i in range(4)}
    out["SM_slope"] = float(slopes.mean())
    out["SM_t"] = float(slopes.mean() / (slopes.std(ddof=1) / np.sqrt(len(slopes))))
    return out


def st3_stability(w, st3):
    """ST3a: r(start Y1, start Y2) against r(start Y1, start Y3), observed on alternate 7-section forms; Y3's start is
    a branch of the end of year 2 after a second summer. True-θ (mean maths level) versions are reported beside."""
    b = W.branch(w)
    W.decay_to(b, W.calendar(W.SCHOOL_DAYS) + W.SUMMER_DAYS)
    x3 = W.test_score(b, W.MATHS, form=ST3_FORMS[2], upto=7)
    t3 = b.theta[:, W.comp(W.MATHS, 0):W.comp(W.MATHS, 0) + W.PER_DOMAIN].mean(1)
    out = {"ST3_r1": corr(st3["X1"], st3["X2"]), "ST3_r2": corr(st3["X1"], x3), "ST3_r1b": corr(st3["X2"], x3),
           "ST3_true_r1": corr(st3["T1"], st3["T2"]), "ST3_true_r2": corr(st3["T1"], t3),
           "ST3_true_r1b": corr(st3["T2"], t3)}
    out["ST3a_drop"] = out["ST3_r1"] - out["ST3_r2"]  # ST3a passes when > 0 (sign-only, K48 review)
    return out


def d_between(a, b):
    return float((a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))


# ---- patterns from the main run's records ----

def p1_nested(general, each):
    """P1's full model with the general level as a column and each earlier component as its deviation from it: the
    general model is the full one with the deviations at zero (HARNESS_1101B)."""
    return np.column_stack([general, each - general])


def p1_pen(n_cols, lam):
    """The general column keeps the general model's ridge; the deviations take lam."""
    return np.r_[1e-2, np.full(n_cols - 1, lam)]


def logloss(X, b, y, offset):
    eta = np.column_stack([np.ones(len(y)), X]) @ b + offset
    p = np.clip(1 / (1 + np.exp(-eta)), 1e-6, 1 - 1e-6)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def p1_cv_nested(parts):
    """Two-fold log-loss (summed) of the nested full model for each component's first attempts, parts = [(general,
    each, y, offset, learner)], folds by learner as cv_logloss. The source's full model shrinks its specific factors
    through a prior fitted on training learners; here the deviations' ridge is one value for all components, chosen
    on each training fold by an inner two-fold split of its learners pooled over components (ties to the larger
    ridge), so a large ridge returns the general model and the share stays near or below 1 out of sample."""
    parts = [(p1_nested(g, e), y, off, i % 2, (i // 2) % 2) for g, e, y, off, i in parts]

    def loss(X, y, off, fit, use, lam):
        b = fit_logistic(X[fit], y[fit], off[fit], pen=p1_pen(X.shape[1], lam))
        return logloss(X[use], b, y[use], off[use]).sum()
    lls, chosen = np.zeros(len(parts)), []
    for f in (0, 1):
        score = [sum(loss(X, y, off, (fo != f) & (inn != h), (fo != f) & (inn == h), lam)
                     for X, y, off, fo, inn in parts for h in (0, 1)) for lam in P1_RIDGE_GRID]
        lam = P1_RIDGE_GRID[len(score) - 1 - int(np.argmin(score[::-1]))]
        chosen.append(lam)
        lls += [loss(X, y, off, fo != f, fo == f, lam) for X, y, off, fo, inn in parts]
    return lls, chosen


def p1_cold_nodes(lg):
    """First attempts at a newly introduced maths component, predicted from item difficulty, then a
    general level, then every earlier component separately."""
    gains_g, gains_c, n_total, nested = 0.0, 0.0, 0, []
    short = (lg["domain"] == W.MATHS) & (lg["comp"] >= 0)
    for q in range(2, W.PER_DOMAIN):
        start = q * W.DAYS_PER_COMP
        rows = np.flatnonzero(short & (lg["comp"] == q))
        learners = lg["learner"][rows]
        _, first = np.unique(learners, return_index=True)
        rows = rows[first]
        i, y = lg["learner"][rows].astype(int), lg["correct"][rows].astype(float)
        before = short & (lg["day"] < start) & (lg["comp"] < q)
        n = np.zeros((W.N_LEARNERS, q))
        c = np.zeros((W.N_LEARNERS, q))
        np.add.at(n, (lg["learner"][before].astype(int), lg["comp"][before].astype(int)), 1)
        np.add.at(c, (lg["learner"][before].astype(int), lg["comp"][before].astype(int)), lg["correct"][before])
        each = logit((c + 1) / (n + 2))[i]
        general = logit((c.sum(1) + 1) / (n.sum(1) + 2))[i][:, None]
        folds = i % 2
        off = item_offset(lg["item"][rows].astype(int), y, folds)
        base = cv_logloss(np.zeros((len(y), 0)), y, off, folds)
        gains_g += (base - cv_logloss(general, y, off, folds)) * len(y)
        gains_c += (base - cv_logloss(each, y, off, folds)) * len(y)
        nested.append((general, each, y, off, i, base))
        n_total += len(y)
    out = {"P1_share": gains_g / gains_c, "P1_gain": gains_c / n_total, "P1_first_attempts": n_total}
    if HARNESS_1101B:
        lls, ridges = p1_cv_nested([q[:5] for q in nested])
        gains_n = sum(base * len(y) for *_, y, _, _, base in nested) - lls.sum()
        out.update({"P1_share_1101b": gains_g / gains_n, "P1_gain_1101b": gains_n / n_total, "P1_ridge_1101b": ridges})
    return out


def iafm_stats(lg):
    """C1, C2: the iAFM population intercept theta and learning rate delta per opportunity (log odds), mean over the
    taught domains of per-domain fits to the attempt log (iafm.stats_from_log: success = correct without a hint; T =
    earlier attempts at the component, first 9 kept; composites excluded); keys IAFM_theta(_below_mastery),
    IAFM_delta(_positive), the between-learner SDs, per-domain values and the 20-opportunity sensitivity."""
    import iafm
    return iafm.stats_from_log(lg, domains=(W.MATHS, W.SCIENCE, W.VERBAL, W.HISTORY), exact=bool(HARNESS_IAFM_EXACT))


def p5_item_repeat(lg):
    m = lg["comp"] >= 0
    i, it, day, y = lg["learner"][m].astype(np.int64), lg["item"][m].astype(np.int64), lg["day"][m].astype(np.int64), lg["correct"][m].astype(float)
    cal = day + 2 * (day // 5)
    month = day // 20
    # residual from learner-by-month and item means
    key = i * 100 + month
    _, kinv = np.unique(key, return_inverse=True)
    lm = np.bincount(kinv, weights=y) / np.bincount(kinv)
    im = np.bincount(it, weights=y) / np.maximum(np.bincount(it), 1)
    r = y - lm[kinv] - im[it] + y.mean()
    order = np.lexsort((cal, it, i))
    i, it, cal, r = i[order], it[order], cal[order], r[order]
    same = (i[1:] == i[:-1]) & (it[1:] == it[:-1]) & (cal[1:] - cal[:-1] >= 7)
    return {"P5_item_repeat": corr(r[:-1][same], r[1:][same]), "P5_item_pairs": int(same.sum())}


def p7_memory(lg):
    m = (lg["comp"] >= 0)
    i, it, day, y, k = (lg["learner"][m].astype(np.int64), lg["item"][m].astype(np.int64), lg["day"][m].astype(np.int64),
                        lg["correct"][m].astype(float), lg["comp"][m].astype(np.int64))
    # calendar days, as world.calendar counts them: weekends and the summer break (1 Dec 2026: this harness had its own
    # clock with no summer term, so an item repeated across the break, Friday of day 179 to Monday of day 180, counted
    # as a 3-day lag instead of 87 and entered the short-lag bins)
    cal = day + 2 * (day // 5) + np.where(day >= W.SUMMER_AT, W.SUMMER_DAYS, 0)
    order = np.lexsort((np.arange(len(y)), cal, it, i))
    i, it, cal, y, k, day = i[order], it[order], cal[order], y[order], k[order], day[order]
    prev_same = np.r_[False, (i[1:] == i[:-1]) & (it[1:] == it[:-1])]
    lag = np.full(len(y), -1)
    lag[prev_same] = (cal[1:] - cal[:-1])[prev_same[1:]]
    first = ~prev_same
    key = (i * 64 + k) * 400 + day // 5
    _, kinv = np.unique(key, return_inverse=True)
    nf = np.bincount(kinv, weights=first)
    cf = np.bincount(kinv, weights=y * first)
    ok = nf[kinv] > 0
    base = np.where(ok, cf[kinv] / np.maximum(nf[kinv], 1), np.nan)
    adv = lambda lo, hi: np.nanmean((y - base)[(lag >= lo) & (lag <= hi) & ok])
    a01, a3 = adv(0, 1), adv(3, 3)
    out = {"P7_item_adv_0_1": float(a01), "P7_item_adv_3": float(a3), "P7_item_ratio": float(a3 / a01),
           # D0041: the band a3 <= .20 a01 as the linear contrast it is; the ratio divides by drift when a01 is near 0
           "P7_item_excess": float(a3 - BANDS["P7_item_ratio"][1] * a01)}
    # (b) domain level estimated L school days before, on first exposures to maths items in year 2
    # The level is item-adjusted (mean of correct minus the item's mean), as the real study's level was
    # model-based; raw accuracy is confounded with curriculum position (v0 harness fix, see README).
    mm = (lg["domain"] == W.MATHS)
    di, dd, dy, dit = lg["learner"][mm].astype(int), lg["day"][mm].astype(int), lg["correct"][mm].astype(float), lg["item"][mm].astype(int)
    imean = np.bincount(dit, weights=dy) / np.maximum(np.bincount(dit), 1)
    nd = np.zeros((W.N_LEARNERS, W.SCHOOL_DAYS + 1))
    cd = np.zeros_like(nd)
    np.add.at(nd, (di, dd + 1), 1)
    np.add.at(cd, (di, dd + 1), dy - imean[dit])
    Nc, Cc = nd.cumsum(1), cd.cumsum(1)
    sel = first & (lg["domain"][m][order] == W.MATHS) & (day >= 200)
    si, sd, sy, sit = i[sel], day[sel], y[sel], it[sel]
    folds = si % 2
    off = item_offset(sit, sy, folds)
    base_ll = cv_logloss(np.zeros((len(sy), 0)), sy, off, folds)
    gains = {}
    for L in (1, 21):
        hi, lo = sd - L + 1, sd - L - 19
        n = Nc[si, hi] - Nc[si, lo]
        c = Cc[si, hi] - Cc[si, lo]
        gains[L] = base_ll - cv_logloss((c / np.maximum(n, 1))[:, None], sy, off, folds)
    out.update({"P7_level_gain_1": gains[1], "P7_level_gain_21": gains[21], "P7_level_ratio": gains[21] / gains[1]})
    return out


# HARNESS_P10FIX (default 0; a corrected statistic definition, from a blind derivation of the source's estimand): van
# der Maas & Molenaar (1992) mean a sudden jump, and warn (p. 401) that smooth growth also gives an after-minus-before
# difference; P10_spurt > 0 holds for any learner still improving. And P10_var_ratio's between-day variance of daily
# accuracy includes the binomial noise of each day's mean, which grows when a day has fewer attempts. 1 adds:
#   P10_jump               (after - before) - (before - prior), windows (cd, cd+10], [cd-10, cd), [cd-21, cd-11) in
#                          school days: equally spaced, so steady (linear) growth scores 0 and a step at cd scores its size;
#   P10_excess_var_ratio   mean over events of the between-day variance net of its binomial part (mean over days of
#                          p(1 - p) / (n - 1), days with n >= 2), 10 days before over days 30-20 before; 1 when only the
#                          attempt counts change.
# Both are aligned on the latent formation day, as the registered keys are. No draw.
HARNESS_P10FIX = 0


def _excess_var(dd, yy, lo, hi):
    sel = (dd >= lo) & (dd < hi)
    days = [x for x in np.unique(dd[sel]) if (dd[sel] == x).sum() >= 2]
    if len(days) < 3:
        return None
    m = np.array([yy[sel][dd[sel] == x].mean() for x in days])
    n = np.array([(dd[sel] == x).sum() for x in days])
    return float(np.var(m, ddof=1) - np.mean(m * (1 - m) / (n - 1)))


def p10_chunks(lg, w):
    m = lg["hyper"] >= 0
    i, e, day, y = lg["learner"][m].astype(int), lg["hyper"][m].astype(int), lg["day"][m].astype(int), lg["correct"][m].astype(float)
    spurt, var_before, var_base, n_ev, n_var = [], [], [], 0, 0
    jump, xv_before, xv_base = [], [], []
    order = np.lexsort((day, e, i))
    i, e, day, y = i[order], e[order], day[order], y[order]
    key = i * 64 + e
    starts = np.searchsorted(key, np.arange(W.N_LEARNERS * 64))
    for li, ei in zip(*np.nonzero(w.chunk_day >= 30)):
        cd = w.chunk_day[li, ei]
        k = li * 64 + ei
        s, t = starts[k], starts[k + 1] if k + 1 < len(starts) else len(key)
        dd, yy = day[s:t], y[s:t]
        before, after = yy[(dd >= cd - 10) & (dd < cd)], yy[(dd > cd) & (dd <= cd + 10)]
        if len(before) and len(after):
            spurt.append(after.mean() - before.mean())
            n_ev += 1
        if HARNESS_P10FIX:
            prior = yy[(dd >= cd - 21) & (dd < cd - 11)]
            if len(before) and len(after) and len(prior):
                jump.append((after.mean() - before.mean()) - (before.mean() - prior.mean()))
            xb, x0 = _excess_var(dd, yy, cd - 10, cd), _excess_var(dd, yy, cd - 30, cd - 20)
            if xb is not None and x0 is not None:
                xv_before.append(xb)
                xv_base.append(x0)
        def daily_var(lo, hi):
            sel = (dd >= lo) & (dd < hi)
            days = np.unique(dd[sel])
            if len(days) < 3:
                return None
            return np.var([yy[sel][dd[sel] == x].mean() for x in days])
        vb, v0 = daily_var(cd - 10, cd), daily_var(cd - 30, cd - 20)
        if vb is not None and v0 is not None:
            var_before.append(vb)
            var_base.append(v0)
            n_var += 1
    out = {"P10_spurt": float(np.mean(spurt)) if spurt else float("nan"), "P10_events": n_ev,
           "P10_var_ratio": float(np.mean(var_before) / np.mean(var_base)) if n_var else float("nan"), "P10_var_events": n_var}
    if HARNESS_P10FIX:
        out.update({"P10_jump": float(np.mean(jump)) if jump else float("nan"), "P10_jump_events": len(jump),
                    "P10_excess_var_ratio": float(np.mean(xv_before) / np.mean(xv_base)) if xv_base else float("nan"),
                    "P10_excess_var_events": len(xv_base)})
    return out


def p11_between_within(lg):
    t = np.isin(lg["domain"], W.TAUGHT)
    i, day, y = lg["learner"][t].astype(int), lg["day"][t].astype(int), lg["correct"][t].astype(float)
    n = np.zeros((W.N_LEARNERS, W.SCHOOL_DAYS))
    c = np.zeros_like(n)
    np.add.at(n, (i, day), 1)
    np.add.at(c, (i, day), y)
    acc = c / np.maximum(n, 1)
    vm, am = n.mean(1), acc.mean(1)
    between = np.polyfit(vm, am, 1)[0]
    vd, ad = (n - vm[:, None]).ravel(), (acc - am[:, None]).ravel()
    within = float(vd @ ad / (vd @ vd))
    return {"P11_between": float(between), "P11_within": within, "P11_ratio": float(between / within)}


# ---- v5a patterns ----

def t1_transitions(lg, w):
    m = lg["hyper"] >= 0
    i, e, y = lg["learner"][m].astype(int), lg["hyper"][m].astype(int), lg["correct"][m].astype(float)
    order = np.lexsort((np.arange(len(y)), e, i))  # stable: keeps the order attempts were made
    i, e, y = i[order], e[order], y[order]
    key = i * 64 + e
    bounds = np.flatnonzero(np.r_[True, key[1:] != key[:-1], True])
    dips, passes = [], []
    for s0, s1 in zip(bounds[:-1], bounds[1:]):
        li, ei = i[s0], e[s0]
        dn = w.disc_n[li, ei]
        yy = y[s0:s1]
        if dn < 10 or len(yy) < dn + 50:
            continue
        before5, after5 = yy[dn - 5:dn].mean(), yy[dn:dn + 5].mean()
        before10, later = yy[dn - 10:dn].mean(), yy[dn + 20:dn + 50].mean()
        dips.append(after5 < before5)
        passes.append(later > before10)
    return {"T1_dip_share": float(np.mean(dips)) if dips else float("nan"),
            "T1_pass_share": float(np.mean(passes)) if passes else float("nan"), "T1_events": len(dips)}


def c4_misconceptions(lg, w):
    m = np.isin(lg["comp"], w.mis_comps) & (lg["day"] >= W.SUMMER_AT) & ~lg["correct"]
    # (row 251): misconception errors only, i.e. the fragment's readout; option elimination's lure landings
    # (miserr_elim, row 226) are not misconception errors
    i, mis = lg["learner"][m].astype(int), (lg["miserr"] & ~lg["miserr_elim"])[m]
    level = w.theta[:, :W.PER_DOMAIN * len(W.TAUGHT)].mean(1)
    lo, hi = np.quantile(level, [1 / 3, 2 / 3])
    bottom, top = level[i] <= lo, level[i] >= hi
    b, t = float(mis[bottom].mean()), float(mis[top].mean())
    return {"C4_bottom": b, "C4_top": t, "C4_gap": t - b}


def d1_item_difficulty(lg, w):
    i, it, y = lg["learner"].astype(np.int64), lg["item"].astype(np.int64), lg["correct"].astype(float)
    key = i * 10_000 + it
    _, first = np.unique(key, return_index=True)
    it, y = it[first], y[first]
    n = np.bincount(it, minlength=len(w.delta_item))
    c = np.bincount(it, weights=y, minlength=len(w.delta_item))
    ok = n >= 30
    diff = -np.log((c[ok] + 0.5) / (n[ok] - c[ok] + 0.5))
    n_short = W.K * W.ITEMS_PER_COMP
    size = np.r_[np.ones(n_short), [len(w.hyper[e][1]) for e in range(len(w.hyper)) for _ in range(W.COMPOSITE_ITEMS)]]
    X = np.column_stack([w.item_trap, size + w.item_ext, w.item_mc]).astype(float)[ok]
    X = (X - X.mean(0)) / X.std(0)
    b = np.linalg.lstsq(np.column_stack([np.ones(len(diff)), X]), diff, rcond=None)[0]
    return {"D1_trap": float(b[1]), "D1_interactivity": float(b[2]), "D1_mc": float(b[3]), "D1_items": int(ok.sum())}


def z1_gptbase(w):
    """Z1 with the source's answer tool (GPT Base right 51% of the time; K36 3.2): the same harness with ANSWER_AI_P .51,
    keys suffixed _gptbase. Report-only under HARNESS_1104; restores the constant."""
    keep = W.ANSWER_AI_P
    W.ANSWER_AI_P = 0.51
    try:
        return {k + "_gptbase": v for k, v in z1_ai_arms(w).items()}
    finally:
        W.ANSWER_AI_P = keep


def z1_src(w, shift):
    """Z1 at the source's task difficulty and tool (PREREGISTRATION "Z1 at the source's difficulty"): the practised
    components' items made harder by `shift` logits on the branch only, answer AI right 51%. Keys suffixed _src{shift}.
    Report-only under HARNESS_1104."""
    keep = W.ANSWER_AI_P
    W.ANSWER_AI_P = 0.51
    try:
        return {f"{k}_src{shift:g}": v for k, v in z1_ai_arms(w, shift=shift).items()}
    finally:
        W.ANSWER_AI_P = keep


def z1_ai_arms(w, shift=0.0):
    b = W.branch(w)
    if shift:  # harder practice items, on the branch only (the world itself is untouched)
        b.delta_item = b.delta_item.copy()
        first = W.comp(W.MATHS, 0) * W.ITEMS_PER_COMP
        b.delta_item[first:first + W.PER_DOMAIN * W.ITEMS_PER_COMP] += shift
    arm = b.rng.integers(0, 3, size=W.N_LEARNERS)  # 0 none, 1 answer AI, 2 hint AI
    score = np.zeros(W.N_LEARNERS)
    count = np.zeros(W.N_LEARNERS)
    every = np.arange(W.N_LEARNERS)
    practised = set()
    def unit(x):
        q = min(W.PER_DOMAIN - 1, x.day // W.DAYS_PER_COMP)
        practised.add(W.comp(W.MATHS, q))
        for _ in range(6):
            use = x.rng.random(W.N_LEARNERS) < 0.8
            sup = np.where(use & (arm == 1), W.ANSWER_AI, np.where(use & (arm == 2), W.HINT_AI, W.NONE))
            y = W.attempt(x, every, W.MATHS, np.full(W.N_LEARNERS, W.comp(W.MATHS, q)), np.full(W.N_LEARNERS, -1),
                          support=sup, log=False)
            score[:] += y
            count[:] += 1
    for _ in range(10):
        W.school_day(b, extra=unit)
    practice = score / count
    control_practice = float(practice[arm == 0].mean())
    test = W.test_score(b, W.MATHS, form=3001)
    out = {}
    for a, name in ((1, "answer"), (2, "hint")):
        out[f"Z1_{name}_practice"] = float(practice[arm == a].mean() - practice[arm == 0].mean())
        out[f"Z1_{name}_test"] = float(test[arm == a].mean() - test[arm == 0].mean())
    # triage 2026-11-03 (PREREGISTRATION "Harness corrections from the triage"): the source's exam covered the unit's own
    # material; this test samples only the practised components. Report-only until reviewed; drawn after the keys above.
    unit_test = W.test_score(b, W.MATHS, form=3002, comps=sorted(practised))
    out["Z1_control_practice"] = control_practice
    for a, name in ((1, "answer"), (2, "hint")):
        out[f"Z1_{name}_test_unit"] = float(unit_test[arm == a].mean() - unit_test[arm == 0].mean())
    return out


Z3_MIN_LEARNERS = 10  # below this the four-column fit is near-saturated and its r means nothing


def z3_assistance(lg, post_maths):
    m = (lg["domain"] == W.MATHS) & (lg["comp"] >= 0) & (lg["day"] >= W.SUMMER_AT)
    i = lg["learner"][m].astype(int)
    n = np.bincount(i, minlength=W.N_LEARNERS)
    unaided = np.bincount(i, weights=(lg["correct"][m] & (lg["help"][m] == 0)), minlength=W.N_LEARNERS) / n
    hint = np.bincount(i, weights=(lg["help"][m] > 0), minlength=W.N_LEARNERS) / n
    bottom = np.bincount(i, weights=(lg["help"][m] == 2), minlength=W.N_LEARNERS) / n
    # A learner with no year-2 maths attempt has n = 0 and NaN rates, and lstsq raises on NaN rows (a calibration run
    # crashed on it at a setting with few attempts). Such learners leave every Z3 key; NaN when fewer than
    # Z3_MIN_LEARNERS remain. Where every learner has attempts the mask keeps all rows, so the keys are unchanged.
    has = n > 0
    if has.sum() < Z3_MIN_LEARNERS:
        return dict.fromkeys(("Z3_r_correct", "Z3_r_with_help", "Z3_increase", "Z3_r_hint_rate"), float("nan"))
    post_maths, unaided, hint, bottom = post_maths[has], unaided[has], hint[has], bottom[has]
    r1 = corr(post_maths, unaided)
    X = np.column_stack([np.ones(len(post_maths)), unaided, hint, bottom])
    fit = X @ np.linalg.lstsq(X, post_maths, rcond=None)[0]
    r2 = corr(post_maths, fit)
    out = {"Z3_r_correct": r1, "Z3_r_with_help": r2, "Z3_increase": r2 - r1, "Z3_r_hint_rate": corr(post_maths, hint)}
    if HARNESS_Z3CV:
        out.update(z3_cv(post_maths, X))
    return out


# HARNESS_Z3CV (default 0; a corrected statistic definition, from a blind derivation of the source's estimand):
# Z3_increase compares r(test, unaided share) with r(test, in-sample OLS fit on three predictors that include the
# unaided share). The multiple correlation of an in-sample fit is at least |r1|, so Z3_increase >= 0 by construction and
# a sign test on it cannot fail. The source (Feng, Heffernan & Koedinger 2009) also reports the models on held-out
# years. 1 adds Z3_increase_cv: K-fold out-of-sample predictions for the lean model (intercept + unaided share) and the
# full one (+ hint rate, bottom-out rate), r of each with the test, difference. It can be negative when the added rates
# carry no information. Folds come from their own stream (Z3_CV_SEED), so nothing the run draws moves.
HARNESS_Z3CV = 0
Z3_CV_K, Z3_CV_SEED = 10, 3303


def z3_cv(y, X, k=Z3_CV_K, seed=Z3_CV_SEED):
    """Out-of-sample r for the lean (columns 0-1 of X) and full (all columns) OLS models, K folds; returns their keys."""
    fold = np.random.default_rng(seed).permutation(len(y)) % k
    pred = {"lean": np.empty(len(y)), "full": np.empty(len(y))}
    for f in range(k):
        tr, te = fold != f, fold == f
        for name, cols in (("lean", slice(0, 2)), ("full", slice(None))):
            beta = np.linalg.lstsq(X[tr][:, cols], y[tr], rcond=None)[0]
            pred[name][te] = X[te][:, cols] @ beta
    r_lean, r_full = corr(y, pred["lean"]), corr(y, pred["full"])
    return {"Z3_r_correct_cv": r_lean, "Z3_r_with_help_cv": r_full, "Z3_increase_cv": r_full - r_lean}


# ---- v5b patterns ----

GOAL_REL = {W.MAP: 0.85, W.PAP: 0.89, W.PAV: 0.74}  # PALS revised scales, grades 3-9 (Midgley et al. 2000)


def g1_reported(g_start, post):
    """G1 as the source measured it (reviews/structural/G1_reporting.md): goals self-reported early in the year
    (here the start of year 2), achievement at its end. A report adds error at the scale's reliability rho: noise
    N(0, SD * sqrt((1 - rho) / rho)) on each goal column, from its own stream so nothing else moves. The source
    reports observed correlations, so no correction for the achievement side's unknown reliability."""
    rng = np.random.default_rng(6161)  # fixed stream; noise per learner differs by seed through the learners
    out = {}
    for name, j in (("map", W.MAP), ("pap", W.PAP), ("pav", W.PAV)):
        g = g_start[:, j]
        rho = GOAL_REL[j]
        out["G1R_" + name] = corr(g + rng.normal(scale=g.std() * np.sqrt((1 - rho) / rho), size=len(g)), post)
    return out

def readout(x, rel, rng):
    """x read with error at reliability rel."""
    return x + rng.normal(scale=x.std() * np.sqrt((1 - rel) / rel), size=len(x))


def g2_time_sampled(lg, m):
    """G2_heavy_ts (D0031): gaming read as Baker, Corbett, Koedinger & Wagner (2004) sampled it, not over every attempt.
    The source observed each student about 8 times (563 observations, 70 students), each a 20-s window, over two class
    periods of one tutor lesson, and counted a student as gaming "more than 10% of the time". Here, per learner with maths
    attempts in year 2 (the mask m, as G2_share's), one pair of consecutive days on which they attempted maths is drawn,
    and 8 of their attempts in those two days are drawn uniformly (with replacement where there are fewer than 8); a
    window is coded gaming when its attempt is a gaming attempt (behav 1). G2_heavy_ts = the share of learners whose
    gaming windows exceed 10% of their 8 (with 8 windows, at least one). Own fixed stream: nothing else moves."""
    rng = np.random.default_rng(6264)
    i, day, beh = lg["learner"][m].astype(int), lg["day"][m].astype(int), lg["behav"][m]
    order = np.lexsort((day, i))
    i, day, beh = i[order], day[order], beh[order]
    starts = np.flatnonzero(np.r_[True, i[1:] != i[:-1]])
    ends = np.r_[starts[1:], len(i)]
    heavy = []
    for a, b in zip(starts, ends):
        days = np.unique(day[a:b])
        d0 = days[rng.integers(len(days))]
        sel = np.flatnonzero((day[a:b] >= d0) & (day[a:b] <= d0 + 1)) + a
        pick = rng.choice(sel, 8, replace=len(sel) < 8)
        heavy.append((beh[pick] == 1).sum() > 0.10 * 8)
    return {"G2_heavy_ts": float(np.mean(heavy)) if heavy else float("nan")}


def g2_time_share(lg, m):
    """G2_share_time (issue #374): gaming as a share of time, the unit of its source. Baker, Corbett, Koedinger & Wagner
    (2004) coded each 20-s observation by the first behaviour seen, so a window's code is the behaviour in progress when
    it opens, and the expected share of gaming windows is gaming's share of the time observed. G2_share counts attempts,
    and a gamed attempt is rapid (rt 2-6 s, world.py:3030), so it is not that share. Here: sum of rt over gaming attempts
    (behav 1) / sum of rt, over G2_share's mask, pooled as G2_share pools. The model logs no off-task time; the source's
    denominator includes it. Reads the log only: nothing else moves."""
    rt = lg["rt"][m].astype(float)
    tot = rt.sum()
    return {"G2_share_time": float(rt[lg["behav"][m] == 1].sum() / tot) if tot > 0 else float("nan")}


def _zc(x, cls):
    """Within-class z-scores (each class's mean and SD, ddof 1)."""
    n = np.bincount(cls)
    m = np.bincount(cls, x) / n
    sd = np.sqrt(np.bincount(cls, (x - m[cls]) ** 2) / np.maximum(n - 1, 1))
    return (x - m[cls]) / np.where(sd > 0, sd, np.nan)[cls]


def r422_belonging(cls, bz, bel1, bel2, ach1, ach2):
    """#422, report-only diagnostics (D0065): belonging year to year, maths domain.

    bel_next_ach_beta: standardised partial coefficient of belonging at the end of year 1 (the last school day before
    the break) on maths at the end of year 2, controlling for year-1 maths (the spring sitting). Each variable is
    z-scored within class, and one OLS is fitted pooled over classes, so the coefficient is in within-class SD units.
    bel_resid_stability_1y: r of year-1 and year-2 belonging (end of each year), each class-demeaned and residualised
    (linear, pooled) on that year's class-relative maths standing, the mean weekly z over the year's second half (the
    within-year diagnostic diag/c1_belonging_pp.py's standing). bel_raw_stability_1y is the same r without the
    residualisation, beside it. Classes are the same in both years of the standard run."""
    days = np.array([d for d, _ in bz])
    Z = np.array([z for _, z in bz])
    h1, h2 = W.SUMMER_AT // 2, W.SUMMER_AT + (W.SCHOOL_DAYS - W.SUMMER_AT) // 2
    s1 = Z[(days >= h1) & (days < W.SUMMER_AT)].mean(0)
    s2 = Z[days >= h2].mean(0)
    y, b, a = _zc(ach2, cls), _zc(bel1, cls), _zc(ach1, cls)
    ok = np.isfinite(y) & np.isfinite(b) & np.isfinite(a)
    X = np.column_stack([np.ones(ok.sum()), b[ok], a[ok]])
    beta = np.linalg.lstsq(X, y[ok], rcond=None)[0][1]

    def cdm(x):
        return x - (np.bincount(cls, x) / np.bincount(cls))[cls]

    def res(x, s):
        return x - np.polyval(np.polyfit(s, x, 1), s)
    e1, e2 = cdm(bel1), cdm(bel2)
    return {"bel_next_ach_beta": float(beta), "bel_resid_stability_1y": corr(res(e1, s1), res(e2, s2)),
            "bel_raw_stability_1y": corr(e1, e2)}


R422_MIN_ITEMS = 5  # a sitting counts with at least this many maths attempts


def r422_rapid(lg, rules=(("", 0.10), ("_nt30", 0.30)), cap=10.0):
    """#422, report-only diagnostics (D0065): effort within a sitting, maths.

    A sitting is one learner's maths attempts on one day (as PS's). An attempt is rapid when its response time is under
    the item's normative threshold (Wise & Ma 2012): a share of the item's mean response time over all logged attempts,
    capped at 10 s. NT10 (10%, the convention) is the primary rule; NT30 is reported beside it because the model's rapid
    guesses take 2 s or more while its item means are a few seconds, so NT10 flags almost nothing (D0065).
    sitting_rapid_acc_coupling: within-learner r across sittings between the sitting's rapid share and its accuracy on
    unrushed attempts, each centred on the learner's mean over their eligible sittings, pooled over learners. A sitting is
    eligible with at least R422_MIN_ITEMS attempts and one unrushed; a learner needs two eligible sittings. Undefined
    (NaN) when no centred rapid share varies. Positivity beside it: the rapid share of attempts and the number of eligible
    sittings whose centred rapid share is not zero."""
    out = {}
    m = lg["domain"] == W.MATHS
    item, rt, cor = lg["item"][m].astype(int), lg["rt"][m].astype(float), lg["correct"][m].astype(float)
    lrn, day = lg["learner"][m].astype(int), lg["day"][m].astype(int)
    imean = np.bincount(item, rt) / np.maximum(np.bincount(item), 1)
    key = lrn.astype(np.int64) * (int(day.max()) + 1) + day
    _, sit = np.unique(key, return_inverse=True)
    sit_l = np.zeros(sit.max() + 1, int)
    sit_l[sit] = lrn
    n = np.bincount(sit)
    for tag, frac in rules:
        rapid = rt < np.minimum(frac * imean[item], cap)
        nr = np.bincount(sit, rapid, minlength=len(n))
        un = n - nr
        acc = np.bincount(sit, cor * ~rapid, minlength=len(n)) / np.where(un > 0, un, 1)
        ok = (n >= R422_MIN_ITEMS) & (un > 0)
        k = np.bincount(sit_l[ok], minlength=sit_l.max() + 1)
        ok &= k[sit_l] >= 2
        share = nr / n
        li = sit_l[ok]
        cnt = np.bincount(li)

        def cen(x):
            return x - (np.bincount(li, x) / np.where(cnt > 0, cnt, 1))[li]
        cs, ca = cen(share[ok]), cen(acc[ok])
        vary = np.abs(cs) > 1e-12
        out["sitting_rapid_acc_coupling" + tag] = corr(cs, ca) if vary.any() and ca.std() > 0 else float("nan")
        out["sitting_rapid_share" + tag] = float(rapid.mean())
        out["sitting_rapid_n_varying" + tag] = int(vary.sum())
        out["sitting_rapid_n_eligible" + tag] = int(ok.sum())
    return out


def v5b_patterns(lg, w, pre, post):
    m = (lg["domain"] == W.MATHS) & (lg["day"] >= W.SUMMER_AT)
    i = lg["learner"][m].astype(int)
    n = np.bincount(i, minlength=W.N_LEARNERS).astype(float)
    beh, hp, yc = lg["behav"][m], lg["help"][m], lg["correct"][m]
    rate_of = lambda x: np.bincount(i, weights=x, minlength=W.N_LEARNERS) / np.maximum(n, 1)
    gaming, harvest = rate_of(beh == 1), rate_of(beh == 3)
    g = W.goals(w, np.arange(W.N_LEARNERS), W.MATHS)
    resid = lambda v: v - np.polyval(np.polyfit(pre, v, 1), pre)
    skip_share = w.skipped[:, W.MATHS] / np.maximum(w.assigned[:, W.MATHS], 1)
    lo, hi = np.quantile(pre, [1 / 3, 2 / 3])
    req = np.bincount(i, weights=(hp > 0) & (beh == 0), minlength=W.N_LEARNERS)
    err = np.bincount(i, weights=~yc, minlength=W.N_LEARNERS)
    per_err = lambda grp: float(req[grp].sum() / max(err[grp].sum(), 1))
    # H1 on engaged errors (a corrected statistic definition, from a code review): gamed, harvested and protest attempts
    # and rapid guesses are wrong by rule and carry the guess flag (world.py 3000-3002); the source (Wood & Wood 1999)
    # counted help after an engaged error, so they leave the denominator. Same numerator as H1_bottom/H1_top; careless
    # slips stay. Draws nothing.
    err_eng = np.bincount(i, weights=~yc & ~lg["guess"][m].astype(bool), minlength=W.N_LEARNERS)
    per_eng = lambda grp: float(req[grp].sum() / max(err_eng[grp].sum(), 1))
    return {"G1_map": corr(g[:, W.MAP], post), "G1_pap": corr(g[:, W.PAP], post), "G1_pav": corr(g[:, W.PAV], post),
            "G2_share": float((beh == 1).mean()), "G2_heavy": float((gaming > 0.10).mean()),
            "G2_partial": corr(resid(gaming), resid(post)),
            "G3_pap": corr(gaming, g[:, W.PAP]), "G3_value": corr(gaming, w.value[:, W.MATHS]),
            # v8e: C1 read as its source read value (self-report, alpha .89); own stream, reported only
            "V8E_G3_value_readout": corr(gaming, readout(w.value[:, W.MATHS], 0.89, np.random.default_rng(6263))),
            "G4_skip": corr(skip_share, post), "G4_wa": corr(g[:, W.WA], harvest), "G4_map": corr(g[:, W.MAP], harvest),
            "H1_bottom": per_err(pre <= lo), "H1_top": per_err(pre >= hi),
            "H1_bottom_eng": per_eng(pre <= lo), "H1_top_eng": per_eng(pre >= hi),
            "S1_harvesters": float((harvest >= 0.05).mean()),
            "careless_share": float((beh == 2).mean()), "harvest_share": float((beh == 3).mean()),
            **g2_time_sampled(lg, m), **g2_time_share(lg, m),
            **(h1_help_after_error(lg, pre) if HARNESS_1101B else {})}


def h1_help_after_error(lg, pre):
    """H1 as Wood & Wood 1999 (HARNESS_1101B): per learner, the chance that an error is followed by a help request,
    averaged over learners with such errors in each half of a median split on the pre-test (ties at the median go to
    the bottom half). Year-2 maths, as the registered harness.

    Followed by: the learner's next attempt on the same component (short item) or the same composite, on the same
    day; the source's next logged operation is on the same tutor step within the session, and the model never retries
    an item. Errors with no such attempt (the learner stopped, or moved on) have no next operation and are left out.
    Denominator: errors made while engaged; gamed, harvested and protest attempts and rapid or low-effort guesses
    (all logged as guess) are left out, careless slips stay. Numerator: those errors whose next attempt has any help
    (help > 0), whatever that attempt's behaviour, so gaming's bottom-out clicks count, as the source counted every
    request. A parent's homework hint is logged as help too; the log cannot tell it apart."""
    m = np.flatnonzero((lg["domain"] == W.MATHS) & (lg["day"] >= W.SUMMER_AT))
    i, day = lg["learner"][m].astype(int), lg["day"][m].astype(int)
    unit = np.where(lg["comp"][m] >= 0, lg["comp"][m].astype(int), W.PER_DOMAIN * W.N_DOMAINS + lg["hyper"][m].astype(int))
    o = np.lexsort((np.arange(len(m)), day, unit, i))  # log order within (learner, unit, day)
    same = (i[o][1:] == i[o][:-1]) & (unit[o][1:] == unit[o][:-1]) & (day[o][1:] == day[o][:-1])
    nxt = np.full(len(m), -1)
    nxt[o[:-1][same]] = o[1:][same]
    err = ~lg["correct"][m] & ~lg["guess"][m] & (nxt >= 0)
    helped = err & (lg["help"][m][np.maximum(nxt, 0)] > 0)
    n_err = np.bincount(i, weights=err, minlength=W.N_LEARNERS)
    n_help = np.bincount(i, weights=helped, minlength=W.N_LEARNERS)
    has = n_err > 0
    rate = n_help / np.maximum(n_err, 1)
    low = pre <= np.median(pre)
    engaged = ~lg["correct"][m] & ~lg["guess"][m]
    return {"H1_bottom_1101b": float(rate[low & has].mean()), "H1_top_1101b": float(rate[~low & has].mean()),
            "H1_n_bottom_1101b": int((low & has).sum()), "H1_n_top_1101b": int((~low & has).sum()),
            "H1_unfollowed_1101b": float(1 - err.sum() / max(engaged.sum(), 1))}


# ---- v5c patterns ----

def concept_items(w, per_comp=3):
    """Pairs (item, isomorphic item) of trap items on each misconception component."""
    out = []
    for k in w.mis_comps:
        traps = np.flatnonzero(w.item_trap[k * W.ITEMS_PER_COMP:(k + 1) * W.ITEMS_PER_COMP]) + k * W.ITEMS_PER_COMP
        out += [(int(traps[2 * j]), int(traps[2 * j + 1])) for j in range(min(per_comp, len(traps) // 2))]
    return out


def class_pairs(w, rng, idx_classes, by_level=None):
    """Pairs within each class: random, or adjacent in level when by_level (a per-learner array) is set."""
    a, b = [], []
    for c in idx_classes:
        m = np.flatnonzero(w.cls == c)
        m = m[np.argsort(by_level[m])] if by_level is not None else rng.permutation(m)
        m = m[:len(m) // 2 * 2]
        a.append(m[0::2]); b.append(m[1::2])
    return np.concatenate(a), np.concatenate(b)


def first_answers(w, item, inst=None):
    every = np.arange(W.N_LEARNERS)
    d = item // W.ITEMS_PER_COMP // W.PER_DOMAIN
    return W.answer_short(w, every, d, item, inst)


def m1_prevail_bounded(right, wrong):
    """M1_prevail_ratio = right / max(wrong, 1) has a pole: with few mixed pairs settling wrong it jumps by whole units
    from one seed to the next, so its distribution over runs is heavy-tailed and no emulator fits it (D0052). Two forms
    of the same comparison without the pole, beside it:
      M1_prevail_share     right / (right + wrong), the share of settled mixed pairs that settle right, in [0, 1]
                           (NaN with no settled mixed pair); ratio = share / (1 - share) wherever wrong > 0;
      M1_prevail_logratio  log((right + .5) / (wrong + .5)), the continuity-corrected log ratio (a rival form).
    Draws nothing."""
    n = right + wrong
    return {"M1_prevail_share": right / n if n else float("nan"),
            "M1_prevail_logratio": float(np.log((right + 0.5) / (wrong + 0.5)))}


def m1_m2_discussion(w):
    """Half the classes discuss concept questions in random pairs; the rest answer alone. Then an
    isomorphic item alone. M2: discussion classes again, from the same day, in pairs of similar level."""
    W.new_sitting(w)
    b = W.branch(w)
    rng = np.random.default_rng(5303)
    classes = np.unique(w.cls)
    disc = rng.permutation(classes)[:len(classes) // 2]
    in_disc = np.isin(w.cls, disc)
    rows, rw, wr, n_ans, gain_n, gain_c = [], 0, 0, 0, [], []
    tally = []  # each pair's answers before and after, for the prevail keys (M1_asymmetry corrected; no draw)
    for item, iso in concept_items(b):
        y, c = first_answers(b, item, instrument("M1"))
        a_, b_ = class_pairs(b, rng, disc)
        ca, cb = class_pairs(b, rng, np.setdiff1d(classes, disc))  # the same pairing, no discussion
        na, nb = W.discuss_pairs(b, a_, b_, item, y, c)
        tally.append((y[a_], y[b_], na, nb))
        after = y.copy(); after[a_], after[b_] = na, nb
        rw += int((y[a_] & ~na).sum() + (y[b_] & ~nb).sum())
        wr += int((~y[a_] & na).sum() + (~y[b_] & nb).sum())
        n_ans += 2 * len(a_)
        for cl in disc:
            m = w.cls == cl
            rows.append((y[m].mean(), after[m].mean() - y[m].mean()))
        W.new_sitting(b)  # PSTATE: discussion is learning (as HC1 feedback), so the isomorphic item is a new sitting
        y2, _ = first_answers(b, iso, instrument("M1"))
        neither = ~y[a_] & ~y[b_]
        gain_n.append(np.r_[y2[a_][neither], y2[b_][neither]])
        neither_c = ~y[ca] & ~y[cb]
        gain_c.append(np.r_[y2[ca][neither_c], y2[cb][neither_c]])
    rows = np.array(rows)
    bins = np.digitize(rows[:, 0], [0.35, 0.70])
    gains = [float(rows[bins == j, 1].mean()) if (bins == j).any() else float("nan") for j in range(3)]
    # A corrected statistic definition (the registry grades M1_neither_gain: "against classes without discussion is not
    # the source's contrast"): Smith et al. 2009 report the share answering the isomorphic question right in groups
    # where nobody had answered the first one right; they had no comparison classes. M1_neither_q2 is that share (no
    # draw).
    q2_neither = float(np.concatenate(gain_n).mean())
    out = {"M1_neither_q2": q2_neither, "M1_gain_low": gains[0], "M1_gain_mid": gains[1], "M1_gain_high": gains[2],
           "M1_n_low": int((bins == 0).sum()), "M1_n_mid": int((bins == 1).sum()), "M1_n_high": int((bins == 2).sum()),
           "M1_switch_rw": rw / n_ans, "M1_switch_wr": wr / n_ans, "M1_asymmetry": wr / max(rw, 1),
           "M1_neither_gain": float(np.concatenate(gain_n).mean() - np.concatenate(gain_c).mean())}
    # M1_asymmetry = wr / rw mixes the persuasion asymmetry with item difficulty and co-construction
    # (a blind derivation of the source's estimand: = q_r / q_w + (1 - p) c / (p q_w)). The source's quantity is the
    # prevail ratio in mixed pairs, base-rate free. The keys and definitions match an earlier readout of the same
    # quantity, so runs that read it stay comparable. Identity: rw == M1_prevail_wrong and
    # wr == M1_prevail_right + 2 x (both-wrong pairs reaching right).
    ya, yb, na, nb = (np.concatenate([t[i] for t in tally]) for i in range(4))
    mixed, bw = ya != yb, ~ya & ~yb
    right, wrong, co = int((mixed & na & nb).sum()), int((mixed & ~na & ~nb).sum()), int((bw & na & nb).sum())
    out.update({"M1_prevail_right": right, "M1_prevail_wrong": wrong, "M1_prevail_ratio": right / max(wrong, 1),
                "M1_p0": float(np.r_[ya, yb].mean()), "M1_coconstruct": co / max(int(bw.sum()), 1)})
    out.update(m1_prevail_bounded(right, wrong))
    # M2: pairs of similar level, no feedback
    b2 = W.branch(w)
    level = b2.theta[:, list(w.mis_comps)].mean(1)
    rw2 = wr2 = 0
    for item, _ in concept_items(b2):
        y, c = first_answers(b2, item, instrument("M2"))
        a_, b_ = class_pairs(b2, rng, disc, by_level=level)
        na, nb = W.discuss_pairs(b2, a_, b_, item, y, c)
        rw2 += int((y[a_] & ~na).sum() + (y[b_] & ~nb).sum())
        wr2 += int((~y[a_] & na).sum() + (~y[b_] & nb).sum())
    out["M2_ratio"] = rw2 / max(wr2, 1)
    out["M2_rw"], out["M2_wr"] = rw2, wr2
    return out


def m3_pair_counts(ya, yb, na, nb):
    """Counts behind M3_qw from pairs' answers before (ya, yb) and after (na, nb) discussion (booleans, True = right):
    mixed pairs (one right, one wrong), mixed pairs ending both wrong and both right, both-wrong pairs and those ending
    both right. Draws nothing."""
    mixed, bw = ya != yb, ~ya & ~yb
    return {"mixed": int(mixed.sum()), "mixed_wrong": int((mixed & ~na & ~nb).sum()),
            "mixed_right": int((mixed & na & nb).sum()), "pairs": int(len(ya)),
            "both_wrong": int(bw.sum()), "both_wrong_right": int((bw & na & nb).sum())}


def m3_qw_keys(n):
    """The matched readout of M3_pairs (D0050). The source (Levin & Druyan 1993, as the band derivation reads it)
    reports which answer prevails in mixed groups: q_w, the share of mixed pairs that settle on the wrong answer. M3_pairs'
    band is derived through M3 = p (2 q_w - 1) - (1 - p) c, with p (share of mixed pairs) and c (both-wrong pairs reaching
    right) taken as ranges; these keys read q_w, p and c directly. The simulator's mixed pairs always settle
    (world.discuss_pairs), so M3_qw_settled equals M3_qw; it is kept as the source's settled-groups reading."""
    nan = float("nan")
    settled = n["mixed_wrong"] + n["mixed_right"]
    return {"M3_qw": n["mixed_wrong"] / n["mixed"] if n["mixed"] else nan,
            "M3_qw_settled": n["mixed_wrong"] / settled if settled else nan,
            "M3_p_mixed": n["mixed"] / n["pairs"] if n["pairs"] else nan,
            "M3_coconstruct": n["both_wrong_right"] / n["both_wrong"] if n["both_wrong"] else nan,
            "M3_n_mixed": n["mixed"]}


def m3_central(w):
    """Revision on trap items: in random pairs, or after seeing a central source (confidence 0.85) whose
    answer is wrong or right. Relative change in the share answering wrong, pooled over classes and items.
    The pairs arm also gives M3_qw and its companions (m3_qw_keys), read from the answers with no draw."""
    W.new_sitting(w)
    out = {}
    counts = dict.fromkeys(("mixed", "mixed_wrong", "mixed_right", "pairs", "both_wrong", "both_wrong_right"), 0)
    for name in ("pairs", "wrong_hub", "right_hub"):
        b = W.branch(w)
        rng = np.random.default_rng(5304)
        w0 = w1 = 0
        for item, _ in concept_items(b):
            y, c = first_answers(b, item, instrument("M3"))
            if name == "pairs":
                a_, b_ = class_pairs(b, rng, np.unique(b.cls))
                after = y.copy()
                after[a_], after[b_] = W.discuss_pairs(b, a_, b_, item, y, c)
                for k, v in m3_pair_counts(y[a_], y[b_], after[a_], after[b_]).items():
                    counts[k] += v
            else:
                every = np.arange(W.N_LEARNERS)
                hub = np.full(W.N_LEARNERS, name == "right_hub")
                after = W.revise(b, every, item, y, c, hub, np.full(W.N_LEARNERS, 0.85))
            w0 += int((~y).sum()); w1 += int((~after).sum())
        out[f"M3_{name}"] = (w1 - w0) / w0
    out.update(m3_qw_keys(counts))
    return out


M4_Q = None  # share rule's threshold; None: fitted to a mean of 2.47 named each run (reported for comparison)
M4_C = 7  # count rule: name j after at least 7 of the asker's year-2 help events from j (m4 harness review; frozen, seed 0, N = 1,500)


def m4_nominations(w, q=None):
    """M4 as the source asked it (van Rijsewijk et al. 2016; K16 1): who an asker names as a helper.
    Registered rule (count): j is named when j gave at least M4_C of the asker's year-2 help events. M4_C was
    frozen once on the source's mean named (2.47), never on reciprocity; a low-volume asker names nobody, as in
    a survey, so a change in asking volume moves the named count by design. The share rule (j gave at least a
    share q of the asker's events, q fitted to 2.47 each run) is reported as `M4N_share_*` for earlier runs.
    Reciprocity is the share of nominations returned, per class, averaged. Its null: each asker names the same
    number of friends at random, which shows the reciprocity the friends-only candidate set implies alone; the
    count rule sits below its null by construction of the instrument, which is not a return-help mechanism."""
    ev = np.concatenate([e for e in w.help_edges if len(e)]) if any(len(e) for e in w.help_edges) else np.empty((0, 2), int)
    ev = ev[ev[:, 0] != ev[:, 1]]
    out = {}
    if not len(ev):
        return {"M4N_named_mean": 0.0, "M4N_reciprocity": float("nan"), "M4N_null_reciprocity": float("nan"),
                "M4N_isolates": 1.0, "M4_peer_help": 0}
    pairs, counts = np.unique(ev, axis=0, return_counts=True)  # (helper, asker), events
    total = np.bincount(pairs[:, 1], weights=counts, minlength=W.N_LEARNERS)
    share = counts / total[pairs[:, 1]]

    def recip(arcs):
        s = set(map(tuple, arcs))
        ret = np.array([(b, a) in s for a, b in arcs])
        cls = w.cls[arcs[:, 1]]
        return float(np.mean([ret[cls == c].mean() for c in np.unique(cls)]))

    def null(deg):
        rng = np.random.default_rng(4747)  # its own stream: the null draws nothing from the world's
        rows = []
        for a in np.flatnonzero(deg > 0):
            fr = w.friends[a][w.friends[a] >= 0]
            if len(fr):
                rows += [(h, a) for h in rng.choice(fr, size=min(deg[a], len(fr)), replace=False)]
        return recip(np.array(rows)) if rows else float("nan")

    def describe(nom, pre):
        out_deg = np.bincount(nom[:, 1], minlength=W.N_LEARNERS)
        in_deg = np.bincount(nom[:, 0], minlength=W.N_LEARNERS)
        d = {"named_mean": float(out_deg.mean()), "named_sd": float(out_deg.std()), "named_none": float(np.mean(out_deg == 0)),
             "reciprocity": recip(nom) if len(nom) else float("nan"), "null_reciprocity": null(out_deg)}
        if pre == "M4N_":
            skew = []
            for c in np.unique(w.cls):
                x = out_deg[w.cls == c].astype(float)
                skew.append(float(((x - x.mean()) ** 3).mean() / x.std() ** 3) if x.std() > 0 else 0.0)
            d.update(named_max=int(out_deg.max()), skew_mean=float(np.mean(skew)), skew_pos=float(np.mean(np.array(skew) > 0)),
                     in_sd=float(in_deg.std()), never_named=float(np.mean(in_deg == 0)))
        return {pre + k: v for k, v in d.items()}

    out.update(describe(pairs[counts >= M4_C], "M4N_"))
    # A corrected statistic definition (M4_isolates): the source's isolate is a pupil who names no helper and is named
    # by nobody, in a nomination network (van Rijsewijk et al. 2018); M4_isolates counts a learner as tied after one
    # help event in either direction. M4N_isolates is the share per class, averaged, on the registered count rule's
    # nominations. M4_peer_help is 0 where no peer help exists (the no-peer and teacher-only rivals): every isolate
    # share is 1 there by construction, so a reader can treat the row as that rival's definitional row.
    nom = pairs[counts >= M4_C]
    tied = np.zeros(W.N_LEARNERS, bool)
    tied[nom[:, 0]] = True
    tied[nom[:, 1]] = True
    out["M4N_isolates"] = float(np.mean([np.mean(~tied[w.cls == c]) for c in np.unique(w.cls)]))
    out["M4_peer_help"] = 1
    lo, hi = 0.0, 1.0  # share rule: mean named falls as q rises
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if np.sum(share >= mid) / W.N_LEARNERS > 2.47 else (lo, mid)
    q = M4_Q if q is None and M4_Q is not None else (hi if q is None else q)
    out["M4N_share_q"] = float(q)
    out.update(describe(pairs[share >= q], "M4N_share_"))
    return out


def m4_help_network(w):
    if not any(len(e) for e in w.help_edges):  # no peer help at all (the no_peers ablation)
        return {"M4_density": 0.0, "M4_isolates": 1.0, "M4_reciprocity": float("nan"), "M4_downhill": float("nan"), "M4_ties": 0}
    edges = np.unique(np.concatenate([e for e in w.help_edges if len(e)]), axis=0)  # (helper, asker), year 2
    edges = edges[edges[:, 0] != edges[:, 1]]
    level = w.theta[:, :W.PER_DOMAIN * len(W.TAUGHT)].mean(1)
    dens, iso, n_ties = [], [], 0
    tie = set(map(tuple, edges))
    recip = np.mean([(b_, a_) in tie for a_, b_ in edges])
    for c in np.unique(w.cls):
        m = np.flatnonzero(w.cls == c)
        e = edges[np.isin(edges[:, 0], m)]
        dens.append(len(e) / (len(m) * (len(m) - 1)))
        iso.append(np.mean(~np.isin(m, e)))
    return {"M4_density": float(np.mean(dens)), "M4_isolates": float(np.mean(iso)), "M4_reciprocity": float(recip),
            "M4_downhill": float(np.mean(level[edges[:, 0]] > level[edges[:, 1]])), "M4_ties": int(len(edges))}


def tk_teacher(w):
    """End-of-year accuracy on each misconception component's trap and non-trap items, by whether the
    class's teacher knows that misconception."""
    W.new_sitting(w)
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    trap_d, other_d = [], []
    for k in w.mis_comps:
        items = np.arange(k * W.ITEMS_PER_COMP, (k + 1) * W.ITEMS_PER_COMP)
        d = k // W.PER_DOMAIN
        knows = w.teacher_knows[w.cls, k]
        for kind, store in ((True, trap_d), (False, other_d)):
            sel = items[w.item_trap[items] == kind]
            if len(sel) == 0:  # guard (study pd's box): a component with no trap, or no non-trap, items adds nothing
                continue
            acc = np.mean([W.answer_short(b, every, d, it, instrument("TK"))[0] for it in sel], 0)
            store.append(acc[knows].mean() - acc[~knows].mean())
    return {"TK_trap": float(np.mean(trap_d)), "TK_other": float(np.mean(other_d))}


def ph_parents(w, pre, post):
    resid = lambda v: v - np.polyval(np.polyfit(pre, v, 1), pre)
    rp = resid(post)
    return {"PH_intrusive": corr(resid(w.par_int.astype(float)), rp), "PH_supportive": corr(resid(w.par_sup.astype(float)), rp),
            "PH_share_intrusive": float((w.parent == 2).mean()), "PH_share_supportive": float((w.parent == 1).mean()),
            # triage 2026-11-03 (PREREGISTRATION "PH: style, not counts"): the sources test the style of help, not how much
            # (Patall et al. 2008; Pomerantz et al. 2007). Report-only: among learners whose parent helps, the residual
            # gain on an intrusive (vs supportive) parent, and on the intrusive share of help received.
            **ph_style(w, pre, rp)}


def ph_style(w, pre, rp):
    helped = w.parent > 0
    tot = (w.par_int + w.par_sup).astype(float)
    some = helped & (tot > 0)
    share = np.where(some, w.par_int / np.maximum(tot, 1), np.nan)
    return {"PH_style_intrusive_r": corr((w.parent[helped] == 2).astype(float), rp[helped]) if helped.sum() > 10 else float("nan"),
            # a parent's type is fixed, so this is the style statistic on a subset, not a second test (PH review)
            "PH_share_intrusive_r_subset": corr(share[some], rp[some]) if some.sum() > 10 else float("nan")}


# ---- v5d patterns ----

def v5d_end(w, post, lg):
    bel = W.belonging(w)
    g = W.goals(w, np.arange(W.N_LEARNERS), W.MATHS)
    rel = (w.friends >= 0).sum(1) + w.help_given_year[:, W.MATHS]
    out = {"B2r_teacher": corr(w.tsup, bel[:, W.MATHS]), "B2r_peer": corr(rel, bel[:, W.MATHS]),
           "B1_test": corr(bel[:, W.MATHS], post), "B1_map": corr(bel[:, W.MATHS], g[:, W.MAP]),
           "B2_teacher": corr(w.tsup, bel[:, W.MATHS]), "B2_peer": corr(w.help_recv_year[:, W.MATHS], bel[:, W.MATHS]),
           "bel_mean": float(bel[:, list(W.TAUGHT)].mean()), "ident_sd": float(w.ident[:, list(W.TAUGHT)].std())}
    # A1: agentic engagement and the next week's change in support
    ae = np.array([a for a, _ in w.weekly_ae[1:-1]]).ravel()
    ts = np.array([t for _, t in w.weekly_ae[1:-1]]).ravel()
    ts_next = np.array([t for _, t in w.weekly_ae[2:]]).ravel()
    X = np.column_stack([np.ones(len(ts)), ts])
    res = lambda v: v - X @ np.linalg.lstsq(X, v, rcond=None)[0]
    out["A1_partial"] = corr(res(ae), res(ts_next - ts))
    # R1: protest answers and a misfit index
    m = (lg["day"] >= W.SUMMER_AT) & (lg["comp"] >= 0)
    i = lg["learner"][m].astype(int)
    n = np.bincount(i, minlength=W.N_LEARNERS).astype(float)
    prot = np.bincount(i, weights=lg["behav"][m] == 4, minlength=W.N_LEARNERS)
    bel_t = bel[:, list(W.TAUGHT)].mean(1)
    lo = bel_t <= np.quantile(bel_t, 1 / 3)
    out["R1_low_share"] = float(prot[lo].sum() / max(prot.sum(), 1))
    out["R1_protest_share"] = float(prot.sum() / n.sum())
    L = w.limit()
    comp = lg["comp"][m].astype(int)
    auto = w.theta[i, comp] / L[i, comp] > W.AUTOMATED
    k_auto = np.bincount(i, weights=auto, minlength=W.N_LEARNERS)
    miss = np.bincount(i, weights=auto & ~lg["correct"][m], minlength=W.N_LEARNERS) / np.maximum(k_auto, 1)
    protester = prot / np.maximum(n, 1) >= 0.005
    out["R1_protesters"] = float(protester.mean())
    out["R1_misfit_d"] = d_between(miss[protester], miss[~protester]) if protester.sum() > 2 else float("nan")
    return out


def w1_belonging_intervention(w):
    b = W.branch(w)
    rng = np.random.default_rng(5401)
    treat = np.zeros(W.N_LEARNERS, bool)
    for c in np.unique(b.cls):
        m = np.flatnonzero(b.cls == c)
        treat[rng.choice(m, len(m) // 2, replace=False)] = True
    prior = W.belonging(b)[:, list(W.TAUGHT)].mean(1)
    done0 = b.assigned[:, W.MATHS] - b.skipped[:, W.MATHS]
    a0 = b.assigned[:, W.MATHS].copy()
    b.app_trait[np.ix_(treat, list(W.TAUGHT))] += W.APP_SD
    while b.day < W.SCHOOL_DAYS:
        W.school_day(b)
    test = W.test_score(b, W.MATHS, form=5402)
    done = (b.assigned[:, W.MATHS] - b.skipped[:, W.MATHS] - done0) / np.maximum(b.assigned[:, W.MATHS] - a0, 1)
    hi_aff = b.afford[b.cls] > np.median(b.afford)
    sd = test.std(ddof=1)
    eff = lambda grp, v=test, s=sd: float((v[grp & treat].mean() - v[grp & ~treat].mean()) / s)
    lo, hi = np.quantile(prior, [1 / 3, 2 / 3])
    return {"W1_high_aff": eff(hi_aff), "W1_low_aff": eff(~hi_aff),
            "W1_doubters": eff(prior <= lo), "W1_confident": eff(prior >= hi),
            "W1_done_high_aff": eff(hi_aff, done, done.std()), "W1_done_low_aff": eff(~hi_aff, done, done.std())}


N1_REPS = 8  # further games per low C for N1_low_mean (D0054), each on its own stream [5403, C x 100, rep]
# N1_low_takeovers (D0066): a game counts as a takeover when the final share of uncommitted learners using the
# minority's practice is above one half, the source's success line (Centola et al. 2018; target_grades.NULL_VALUE N1_low)
N1_TAKEOVER = 0.5


def n1_tipping(w):
    rng = np.random.default_rng(5403)
    shares = {C: W.practice_game(w, C, rng=rng) for C in (0.10, 0.15, 0.20, 0.30, 0.35)}
    out = {f"N1_C{int(C * 100)}": v for C, v in shares.items()}
    out["N1_low"] = max(v for C, v in shares.items() if C <= 0.20)
    out["N1_high"] = min(v for C, v in shares.items() if C >= 0.30)
    out.update(n1_low_mean(w, shares))
    return out


def n1_low_mean(w, shares, reps=None):
    """N1_low is the largest of three games' final shares (C .10, .15, .20), one game each: a maximum of single noisy
    games, so about half its variance over spent seeds is the seed's (D0054). N1_low_mean is the mean of the low-C final
    shares over the same three games and N1_REPS further games per C, each on its own stream (practice_game reads the
    world and writes nothing, so nothing else moves): the same question, whether a committed minority at or below 20%
    leaves the convention standing, over 3 (1 + N1_REPS) games instead of a maximum over 3. N1_low_mean_1game is the
    mean over the three original games alone (the definition's change without the replication).
    N1_low_takeovers (D0066) is the number of those games (N1_low_games of them) in which the minority's practice took
    over: its final share among the uncommitted above N1_TAKEOVER. The share sits at or near 0 in most games, so a mean
    of shares is pinned at its floor; the count is a binomial statistic that asks the band's question directly."""
    reps = N1_REPS if reps is None else reps
    low = [C for C in shares if C <= 0.20]
    extra = [W.practice_game(w, C, rng=np.random.default_rng([5403, int(round(C * 100)), r])) for C in low for r in range(reps)]
    games = [shares[C] for C in low] + extra
    return {"N1_low_mean": float(np.mean(games)),
            "N1_low_mean_1game": float(np.mean([shares[C] for C in low])), "N1_low_games": len(low) * (1 + reps),
            "N1_low_takeovers": int(sum(v > N1_TAKEOVER for v in games))}


def n2_board(w, pre):
    res = {}
    for on in (False, True):
        b = W.branch(w)
        b.board = on
        start = b.opt_correct.copy()
        for _ in range(20):
            W.school_day(b)
        res[on] = b.opt_correct - start
    grp = w.hide[w.cls] > np.median(w.hide)
    q1, q3 = np.quantile(pre, [0.25, 0.75])
    rel = lambda m: float(res[True][m].sum() / max(res[False][m].sum(), 1) - 1)
    return {"N2_overall": rel(grp), "N2_top": rel(grp & (pre >= q3)), "N2_bottom": rel(grp & (pre <= q1)),
            "N2_other_classes": rel(~grp)}


# ---- v6a patterns ----

def halves(y):
    a, b = y[:, 0::2].mean(1), y[:, 1::2].mean(1)
    r = corr(a, b)
    return 2 * r / (1 + r)


def la_formats(w):
    b = W.branch(w)
    n_items = 20 if HARNESS_1101 else 40  # registered 20; 40 (test_score's default) was an undisclosed deviation
    mc = W.test_score(b, W.MATHS, form=6101, fmt="mc", raw=True, n_items=n_items)[0]
    cr = W.test_score(b, W.MATHS, form=6101, fmt="cr", raw=True, n_items=n_items)[0]
    sm, sc = mc.mean(1), cr.mean(1)
    pooled = np.sqrt((sm.var(ddof=1) + sc.var(ddof=1)) / 2)
    out = {"LA_diff": float((sm.mean() - sc.mean()) / pooled),
           "LA_r": float(corr(sm, sc) / np.sqrt(halves(mc) * halves(cr))), "LA_r_raw": corr(sm, sc)}
    if HARNESS_1101:  # the pre-review harness's keys too (v8e2: verdict under both carried lists in one batch)
        b0 = W.branch(w)
        mc = W.test_score(b0, W.MATHS, form=6101, fmt="mc", raw=True, n_items=40)[0]
        cr = W.test_score(b0, W.MATHS, form=6101, fmt="cr", raw=True, n_items=40)[0]
        sm, sc = mc.mean(1), cr.mean(1)
        pooled = np.sqrt((sm.var(ddof=1) + sc.var(ddof=1)) / 2)
        out.update({"LA_diff_h0": float((sm.mean() - sc.mean()) / pooled),
                    "LA_r_h0": float(corr(sm, sc) / np.sqrt(halves(mc) * halves(cr))), "LA_r_raw_h0": corr(sm, sc)})
    return out


def ex_gap_map(rows):
    """EX_gap_map, EX_r_expl_pap, EX_explain_share, EX_n_elig (the explain-goal-gate and explain-competence-rate rivals
    of peer-help-networks, as row 222 reads them). Over eligible peer-help events (a classmate is asked, her skill is
    automated and she passes no misconception; world._explain_record, written only under world.EXPLAIN_LOG 1, which
    draws nothing): the explaining rate of helpers with a mastery goal above 0 minus that of the others (1 under the
    base gate, about 0 at EXPLAIN_GOAL_SCALE 0, about -.025 under EXPLAIN_PROB 1); r(explains, the helper's
    performance-approach goal z-scored over the cohort that day); the share who explain; and the number of events. rows:
    the world's _explain_log (a list of (explains, g_MAP, g_PAP, cohort mean and SD of g_PAP) arrays) or None. NaN where
    there is no event, a goal group is empty, or a column is constant."""
    nan = float("nan")
    if not rows:
        return {"EX_gap_map": nan, "EX_r_expl_pap": nan, "EX_explain_share": nan, "EX_n_elig": 0.0}
    ex, gm, gp, mu, sd = np.vstack(rows).T
    ex = ex.astype(bool)
    hi = gm > 0
    zp = (gp - mu) / (sd + 1e-9)
    return {"EX_gap_map": float(ex[hi].mean() - ex[~hi].mean()) if hi.any() and (~hi).any() else nan,
            "EX_r_expl_pap": corr(ex.astype(float), zp) if ex.std() > 0 and zp.std() > 0 else nan,
            "EX_explain_share": float(ex.mean()), "EX_n_elig": float(len(ex))}


def lb_year(w):
    b = W.branch(w)
    W.decay_to(b, W.calendar(b.day) + 365)
    mc = W.test_score(b, W.MATHS, form=6102, fmt="mc", upto=7).mean()
    cr = W.test_score(b, W.MATHS, form=6102, fmt="cr", upto=7).mean()
    return {"LB_recognition": float(mc), "LB_recall": float(cr), "LB_ratio": float(mc / max(cr, 1e-9))}


# Conway, Cohen & Stanhope 1991, Table 1: retention intervals (months) and cohort sizes.
LB_MONTHS = (3, 15, 27, 39, 41, 53, 65, 77, 89, 101, 113, 125)
LB_N = (33, 37, 35, 25, 42, 48, 28, 27, 27, 23, 18, 30)


def v8_support_stability(p_t1, p_t2, ae_t1):
    """V8_P_stab_13w, V8_r_P_ae_t1 (a lead from a constant's source: Matos, Reeve, Herrera & Claux 2018, perceived
    autonomy support at weeks 1-2 (T1) and 14-15 (T2) of a course with a new teacher, stability beta .55-.59 and T1
    latent r(support, agentic engagement) .42; the model at defaults about .74 and .16 by a Monte Carlo of its weekly
    formulas). r(perceived support in week 2, in week 15) and r(perceived support, agentic engagement) in week 2, total
    across learners, latent. A lead for TS_AE, RHO_TS and V8E_ICC jointly, not a target."""
    return {"V8_P_stab_13w": corr(p_t1, p_t2), "V8_r_P_ae_t1": corr(p_t1, ae_t1)}


def lb_known(w):
    """LB restated by test format (corrections review, 2026-10-31): recognition as the share known under the
    know-or-guess model of response.py, (p - .25)/.75 on four options (Conway's old/new test gives
    (H - FA)/(1 - FA)); recall uncorrected on both sides. Means over Conway's intervals, weighted by cohort size,
    as the source's means are over subjects."""
    k, rec = [], []
    for months in LB_MONTHS:
        b = W.branch(w)
        W.decay_to(b, W.calendar(b.day) + months * 30.44)
        mc = W.test_score(b, W.MATHS, form=6102, fmt="mc", upto=7).mean()
        k.append((mc - RSP.chance()) / (1 - RSP.chance()))
        rec.append(W.test_score(b, W.MATHS, form=6102, fmt="cr", upto=7).mean())
    kn, rc = float(np.average(k, weights=LB_N)), float(np.average(rec, weights=LB_N))
    return {"LB_known": kn, "LB_recall_conway": rc, "LB_ratio_k": kn / max(rc, 1e-9)}


def _midrank(v):
    from scipy.stats import rankdata
    return rankdata(v)


def lc_levels(lg, w):
    m = lg["comp"] >= 0
    i, it, y = lg["learner"][m].astype(np.int64), lg["item"][m].astype(np.int64), lg["correct"][m].astype(float)
    _, first = np.unique(i * 10_000 + it, return_index=True)
    it, y = it[first], y[first]
    n = np.bincount(it, minlength=len(w.item_level))
    c = np.bincount(it, weights=y, minlength=len(w.item_level))
    ok = (n >= 30) & (w.item_level >= 0)
    diff = -np.log((c[ok] + 0.5) / (n[ok] - c[ok] + 0.5))
    lev = w.item_level[ok]
    rank = lambda v: np.argsort(np.argsort(v + 1e-9 * np.random.default_rng(0).random(len(v))))
    cr = lev >= 1  # triage 2026-11-03: level 0 is the MC format; the source's items were all one format (report-only)
    return {"LC_rho": corr(rank(lev.astype(float)), rank(diff)),
            "LC_rho_cr": corr(rank(lev[cr].astype(float)), rank(diff[cr])),
            # LC/Z1 harness review 2026-11-04: midrank Spearman (random tie-breaks shrink rho by ~.79 at two levels)
            "LC_rho_cr_mid": corr(_midrank(lev[cr].astype(float)), _midrank(diff[cr])),
            **{f"LC_diff_level{j}": float(diff[lev == j].mean()) for j in range(3)}}


def arms(b, seed):
    rng = np.random.default_rng(seed)
    return rng.random(W.N_LEARNERS) < 0.5


def ld_paired(w, stream=None):
    """LD_high on a paired design (D0041): every learner practises the high-success component in recall ('cr') on one
    branch and recognition ('mc') on an identical copy, then both run the same five days and sit form 6104. The copies
    share their state (common random numbers), so the per-learner difference carries little of the between-learner
    variance: SE about .011 against LD_high's .052. Scaled by the pooled SD of the two copies' scores.
    stream: None (the default) copies the world's own stream into both branches; a seed sequence gives both branches
    that fresh stream instead (still common to the two), so the readout can be repeated on one world (D0066)."""
    hi = W.comp(W.MATHS, 2)
    every = np.arange(W.N_LEARNERS)
    t = {}
    for fmt in ("cr", "mc"):
        b = W.branch(w)
        if stream is not None:
            b.rng = np.random.default_rng(stream)
        for _ in range(6):
            W.attempt(b, every, W.MATHS, np.full(len(every), hi), np.full(len(every), -1), **_no_help(),
                      cued=np.ones(len(every), bool), fmt=fmt, log=False)
        for _ in range(5):
            W.school_day(b)
        t[fmt] = W.test_score(b, W.MATHS, comps=[hi], select=False, form=6104)
    diff = t["cr"] - t["mc"]
    sd = float(np.sqrt((t["cr"].var(ddof=1) + t["mc"].var(ddof=1)) / 2))
    return {"LD_high_paired": float(diff.mean() / sd), "LD_high_paired_se": float(diff.std(ddof=1) / np.sqrt(len(diff)) / sd)}


def ld_practice(w):
    b = W.branch(w)
    a = arms(b, 6103)  # True: recall practice
    lo, hi = W.comp(W.MATHS, 7), W.comp(W.MATHS, 2)
    succ = {}
    for k in (lo, hi):
        ys = []
        for fmt, who in (("cr", np.flatnonzero(a)), ("mc", np.flatnonzero(~a))):
            for _ in range(6):
                ys.append(W.attempt(b, who, W.MATHS, np.full(len(who), k), np.full(len(who), -1), **_no_help(),
                                    cued=np.ones(len(who), bool), fmt=fmt, log=False).mean())
        succ[k] = float(np.mean(ys[:6]))
    for _ in range(5):
        W.school_day(b)
    out = {}
    for k, name in ((lo, "low"), (hi, "high")):
        t = W.test_score(b, W.MATHS, comps=[k], select=False, form=6104)
        out[f"LD_{name}"] = float((t[a].mean() - t[~a].mean()) / t.std(ddof=1))
        out[f"LD_{name}_success"] = succ[k]
    return out


def le_transfer(w):
    b = W.branch(w)
    a = arms(b, 6105)  # True: retrieval practice
    k = W.comp(W.MATHS, 6)
    who = np.flatnonzero(a)
    for _ in range(4):
        W.attempt(b, who, W.MATHS, np.full(len(who), k), np.full(len(who), -1), **_no_help(),
                  cued=np.ones(len(who), bool), fmt="cr", log=False)
        W.restudy(b, np.flatnonzero(~a), k)
    for _ in range(5):
        W.school_day(b)
    t = W.test_score(b, W.MATHS, comps=[k], select=False, dist=0.7, form=6106)
    return {"LE_d": float((t[a].mean() - t[~a].mean()) / t.std(ddof=1))}


def lf_fluency(lg):
    m = (lg["comp"] >= 0) & (lg["domain"] == W.MATHS) & (lg["behav"] == 0) & (lg["help"] == 0)
    i, k, y, rt = lg["learner"][m].astype(np.int64), lg["comp"][m].astype(np.int64), lg["correct"][m], lg["rt"][m]
    order = np.lexsort((np.arange(len(y)), k, i))
    key = (i * 64 + k)[order]
    y, rt = y[order].astype(float), rt[order]
    bounds = np.flatnonzero(np.r_[True, key[1:] != key[:-1], True])
    changes = []
    for s0, s1 in zip(bounds[:-1], bounds[1:]):
        if s1 - s0 < 70:
            continue
        acc = np.convolve(y[s0:s1], np.ones(10) / 10, "valid")
        hit = np.flatnonzero(acc > 0.9)
        if not len(hit):
            continue
        t = s0 + hit[0] + 10
        if t + 50 > s1:
            continue
        a, z = np.median(rt[t:t + 10]), np.median(rt[t + 40:t + 50])
        changes.append(z / a - 1)
    return {"LF_rt": float(np.median(changes)) if changes else float("nan"), "LF_n": len(changes)}


def tf_tg(w):
    k = W.comp(W.MATHS, 7)
    out = {}
    b = W.branch(w)
    a = arms(b, 6107)  # True: comparison
    W.case_lesson(b, np.flatnonzero(a), k, "compare")
    W.case_lesson(b, np.flatnonzero(~a), k, "separate")
    for _ in range(5):
        W.school_day(b)
    t = W.test_score(b, W.MATHS, comps=[k], select=False, dist=0.9, form=6108)
    out["TF_ratio"] = float(t[a].mean() / max(t[~a].mean(), 1e-9))
    out["TF_compare"], out["TF_separate"] = float(t[a].mean()), float(t[~a].mean())
    b = W.branch(w)
    a = arms(b, 6109)  # True: invention
    inv, tell = np.flatnonzero(a), np.flatnonzero(~a)
    W.case_lesson(b, inv, k, "invent")
    W.case_lesson(b, tell, k, "tell")
    for who, n_prac in ((inv, 4), (tell, 6)):
        for _ in range(n_prac):
            W.attempt(b, who, W.MATHS, np.full(len(who), k), np.full(len(who), -1), **_no_help(),
                      cued=np.ones(len(who), bool), fmt="cr", log=False)
    for _ in range(5):
        W.school_day(b)
    r = W.test_score(b, W.MATHS, comps=[k], select=False, form=6110)
    f = W.test_score(b, W.MATHS, comps=[k], select=False, dist=0.9, form=6111)
    out["TG_routine"] = float(r[a].mean() - r[~a].mean())
    out["TG_ratio"] = float(f[a].mean() / max(f[~a].mean(), 1e-9))
    out["TG_invent_far"], out["TG_tell_far"] = float(f[a].mean()), float(f[~a].mean())
    return out


def il_interleaving(w):
    b = W.branch(w)
    a = arms(b, 6112)  # True: interleaved
    rng = np.random.default_rng(6113)
    sets = [(W.CHESS, [W.comp(W.CHESS, q) for q in range(4)]), (W.TYPING, [W.comp(W.TYPING, q) for q in range(4)])]
    every = np.arange(W.N_LEARNERS)
    prac = {True: [], False: []}
    for d, ks in sets:
        for k in ks:
            W.case_lesson(b, every, k, "tell")
        blocked = np.repeat(ks, 6)
        mixed = rng.permutation(blocked)
        for t in range(len(blocked)):
            for arm, seq in ((True, mixed), (False, blocked)):
                who = np.flatnonzero(a == arm)
                y = W.attempt(b, who, d, np.full(len(who), seq[t]), np.full(len(who), -1), **_no_help(),
                              cued=np.full(len(who), not arm), fmt="cr", sel_hi=3, log=False)
                prac[arm].append(y.mean())
    out = {"IL1_prac_blocked": float(np.mean(prac[False])), "IL1_prac_interleaved": float(np.mean(prac[True]))}
    cal = W.calendar(b.day)
    for lag in (1, 30):
        c = W.branch(b)
        W.end_of_day(c)  # the practice day is ended before the jump, so its gain enters the forgetting floor
        W.decay_to(c, cal + lag)
        scores, per_comp = [], {}
        for j, (d, ks) in enumerate(sets):
            y, kk = W.test_score(c, d, comps=ks, n_items=40, form=6114 + j, raw=True)
            scores.append(y.mean(1))
            for k in ks:
                per_comp[k] = np.where((kk == k).any(1), (y * (kk == k)).sum(1) / np.maximum((kk == k).sum(1), 1), np.nan)
        s = np.mean(scores, 0)
        out[f"IL1_d{lag}"] = float((s[a].mean() - s[~a].mean()) / s.std(ddof=1))
        if lag == 1:
            sims = {}
            for d, ks in sets:
                for q, k in enumerate(ks):
                    nb = ([w.sim[k - 1]] if q > 0 else []) + ([w.sim[k]] if q < 3 else [])
                    sims[k] = np.mean(nb)
            med = np.median(list(sims.values()))
            for name, grp in (("high", [k for k in sims if sims[k] > med]), ("low", [k for k in sims if sims[k] <= med])):
                if not grp:  # every pair equally similar (the no_discrimination ablation)
                    out[f"IL3_{name}"] = float("nan")
                    continue
                v = np.nanmean(np.column_stack([per_comp[k] for k in grp]), 1)
                out[f"IL3_{name}"] = float((v[a].mean() - v[~a].mean()) / np.nanstd(v, ddof=1))
            if HARNESS_IL3Q:  # the within-position split (same formula, groups balanced by position)
                pairs = list(zip(sets[0][1], sets[1][1]))  # (chess q, typing q), q = 0..3
                if any(sims[x] == sims[y] for x, y in pairs):
                    out["IL3q_high"] = out["IL3q_low"] = float("nan")
                else:
                    groups = (("high", [x if sims[x] > sims[y] else y for x, y in pairs]),
                              ("low", [y if sims[x] > sims[y] else x for x, y in pairs]))
                    for name, grp in groups:
                        v = np.nanmean(np.column_stack([per_comp[k] for k in grp]), 1)
                        out[f"IL3q_{name}"] = float((v[a].mean() - v[~a].mean()) / np.nanstd(v, ddof=1))
                out["IL3q_D"] = out["IL3q_high"] - out["IL3q_low"]
    out["IL1_d30_minus_d1"] = out["IL1_d30"] - out["IL1_d1"]  # printed on every run (the report-only clause)
    return out


# ---- v6b patterns ----

def v6b_end(w, post):
    c = w.attr_counts
    weight = np.array([2.0, 1.0, 0.5])  # internality + stability: ability, effort, external
    comp = lambda o: (c[:, W.MATHS, o] * weight).sum(1) / np.maximum(c[:, W.MATHS, o].sum(1), 1)
    ok = (c[:, W.MATHS, 0].sum(1) > 5) & (c[:, W.MATHS, 1].sum(1) > 5)
    s_, f_ = comp(1)[ok], comp(0)[ok]
    ab_share = lambda d: c[:, d, 0, 0] / np.maximum(c[:, d, 0].sum(1), 1)
    quit_rate = w.quit_days[:, W.MATHS] / np.maximum(w.prac_days[:, W.MATHS], 1)
    return {"AT1_d": float((s_.mean() - f_.mean()) / np.sqrt((s_.var(ddof=1) + f_.var(ddof=1)) / 2)),
            "AT2_r": corr(ab_share(W.MATHS), ab_share(W.VERBAL)),
            "AT3_quit": corr(w.mindset, quit_rate), "AT3_beta": corr(w.mindset, w.beta[:, W.MATHS]),
            "AT4_r": corr(w.mindset, post), "quit_day_share": float(quit_rate.mean()),
            "fail_ability_share": float(c[:, W.MATHS, 0, 0].sum() / c[:, W.MATHS, 0].sum())}


def at5_mindset(w):
    b = W.branch(w)
    rng = np.random.default_rng(6201)
    treat = np.zeros(W.N_LEARNERS, bool)
    for cl in np.unique(b.cls):
        m = np.flatnonzero(b.cls == cl)
        treat[rng.choice(m, len(m) // 2, replace=False)] = True
    prior = W.test_score(b, W.MATHS, form=6202)
    b.mindset[treat] += 1.0
    while b.day < W.SCHOOL_DAYS:
        W.school_day(b)
    t = W.test_score(b, W.MATHS, form=6203)
    sd = t.std(ddof=1)
    lo, hi = np.quantile(prior, [1 / 3, 2 / 3])
    eff = lambda g: float((t[g & treat].mean() - t[g & ~treat].mean()) / sd)
    every = np.ones(W.N_LEARNERS, bool)
    return {"AT5_d": eff(every), "AT5_bottom": eff(prior <= lo), "AT5_top": eff(prior >= hi)}


def ps_skill_builder(w):
    b = W.branch(w)
    n = W.N_LEARNERS
    every = np.arange(n)
    q = min(W.PER_DOMAIN - 1, b.day // W.DAYS_PER_COMP)
    mastered = np.zeros((n, len(W.TAUGHT)), bool)
    quit = np.zeros((n, len(W.TAUGHT)), bool)
    n_tries = np.zeros((n, len(W.TAUGHT)), int)
    for j, d in enumerate(W.TAUGHT):
        b.err_run[:, d] = 0
        run = np.zeros(n, int)
        for t in range(10):
            act = every[~mastered[:, j] & ~quit[:, j]]
            if not len(act):
                break
            y = W.attempt(b, act, d, np.full(len(act), W.comp(d, q)), np.full(len(act), -1),
                          cued=np.ones(len(act), bool), log=False)
            n_tries[act, j] += 1
            run[act] = np.where(y, run[act] + 1, 0)
            mastered[act, j] = run[act] >= 3
            failed = act[~y]
            # row 184 (a),: the attempt's 0-based position in this run (read only under QUIT_CURVE)
            stop = failed[b.rng.random(len(failed)) < W.quit_chance(b, failed, d, slot=n_tries[failed, j] - 1)]
            quit[stop, j] = n_tries[stop, j] < 10
    spin = ~mastered & ~quit
    early_mastery = mastered & (n_tries < 10)
    return {"PS1_spin": float(spin.mean()), "PS2_quit": float(quit.mean()),
            "PS2_share": float(quit.sum() / max(quit.sum() + early_mastery.sum(), 1)),
            "PS_mastered": float(mastered.mean())}


def ps4_helpless(w):
    W.new_sitting(w)
    b = W.branch(w)
    n = W.N_LEARNERS
    every = np.arange(n)
    k = W.comp(W.MATHS, 2)
    items = [it for it in range(k * W.ITEMS_PER_COMP, (k + 1) * W.ITEMS_PER_COMP) if not b.item_trap[it]][:10]
    score = lambda: np.mean([W.answer_short(b, every, W.MATHS, it, instrument("PS4"))[0] for it in items], 0)
    pre = score()
    ability = np.zeros(n, bool)
    for _ in range(4):
        cat = W.attribute(b, every, W.MATHS, np.zeros(n, bool), W.judged(b, every, W.MATHS, np.full(n, 0.6)), np.full(n, 0.5))
        ability |= cat == 0
    change = score() - pre
    # A corrected statistic definition (from a blind derivation of the source's estimand): Diener & Dweck (1978, Table
    # 2) report the share of children whose performance deteriorated, stayed the same or improved after failure, with
    # ties as "same". These are those shares among the ability-attributing learners (no draw); a tie (no change in
    # proportion correct) is "same".
    ch = change[ability]
    return {"PS4_helpless": float(change[ability].mean()), "PS4_other": float(change[~ability].mean()),
            "PS4_share_helpless": float(ability.mean()),
            "PS4_share_deteriorated": float(np.mean(ch < 0)) if len(ch) else float("nan"),
            "PS4_share_same": float(np.mean(ch == 0)) if len(ch) else float("nan"),
            "PS4_share_improved": float(np.mean(ch > 0)) if len(ch) else float("nan")}


# ---- v6c patterns ----

def trap_items(w, k, ctx=None):
    its = np.arange(k * W.ITEMS_PER_COMP, (k + 1) * W.ITEMS_PER_COMP)
    its = its[w.item_trap[its]]
    return its if ctx is None else its[w.item_ctx[its] == ctx]


def density(kinds):
    """Bao-Redish model density from answer types (learners x items; 0 expert, 1 intuitive, 2 other). NaN for a group
    with no learner (issue #429: at TEACHER_KNOWS 0 or 1 every class's teacher knows, or none does, so kp_end's other
    group is empty, and eigvalsh of the 0/0 matrix crashed the whole run)."""
    if len(kinds) == 0:
        return np.full(3, np.nan), np.full(3, np.nan)
    c = np.stack([(kinds == j).mean(1) for j in range(3)], 1)
    u = np.sqrt(c)
    D = u.T @ u / len(u)
    ev = np.sort(np.linalg.eigvalsh(D))[::-1]
    return np.diag(D), ev


def kinds_on(w, idx, k, items, inst=None):
    """Answer kinds (learners x items); inst: one instrument for every item, a tuple by item position, or None."""
    d = k // W.PER_DOMAIN
    per = inst if isinstance(inst, tuple) else (inst,) * len(items)
    assert len(per) >= len(items)
    return np.column_stack([W.answer_kind(w, idx, d, it, i)[0] for it, i in zip(items, per)])


def kp_before(w):
    """Day 220: the q = 5 misconception components are taught at day 225. A component on which the world drew no trap
    item (possible at low TRAP_SHARE) is skipped, as kp_end skips one; NaN only when no domain has one (issue #373: an
    empty component crashed the whole run in np.column_stack). It draws nothing, so the other domains do not move."""
    W.new_sitting(w)
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    naive = []
    for d in W.TAUGHT:
        k = W.comp(d, 5)
        items = trap_items(b, k)[:5]
        if len(items) == 0:
            continue
        diag, _ = density(kinds_on(b, every, k, items, instrument("KP-b")))
        naive.append(diag[1])
    return {"KPb_before": float(np.mean(naive)) if naive else float("nan")}


# KP-b's post-test closes the course that taught the concept (Bao & Redish 2006): each misconception component
# (curriculum positions 1, 3, 5, taught mid-semester) is read when its semester ends, which is its block's end.
KP_TERM_END = {(q + 1) * W.DAYS_PER_COMP: q for q in (1, 3, 5)}


def kp_term_end(w, q):
    """kp_end's KP-b statistics on the misconception components at curriculum position q, with their count."""
    b = W.branch(w)
    b.mis_comps = tuple(k for k in w.mis_comps if k % W.PER_DOMAIN == q)
    out = kp_end(b)
    return {k: out[k] for k in ("KPb_strong", "KPb_weak_e", "KPb_weak_n")} | {"n": out["KP_comps_used"]}


def kp_term_pooled(parts):
    """Component-weighted, as kp_end averages over components. NaN when no term has a usable component (settings
    with no misconception component in use: study pd's box crashed 14 of 360 round-2 runs)."""
    n = sum(p["n"] for p in parts)
    if n == 0:
        return {k.replace("KPb_", "KPbT_"): float("nan") for k in ("KPb_strong", "KPb_weak_e", "KPb_weak_n")}
    return {k.replace("KPb_", "KPbT_"): sum(p[k] * p["n"] for p in parts if p["n"]) / n
            for k in ("KPb_strong", "KPb_weak_e", "KPb_weak_n")}


def eigen_ratio(kinds):
    """The model density's second eigenvalue over its first, in [0, 1]: 0 when every learner answers from the same mix of
    models. The density has trace 1 over three models, so its first eigenvalue is at least 1/3 and the ratio has no pole."""
    ev = density(kinds)[1]
    return float(ev[1] / ev[0])


def kp_end(w):
    W.new_sitting(w)
    b = W.branch(w)
    g_inst = instrument("KP-g")
    bg = W.branch(w) if g_inst is not None else None  # 2c: KP-g read on its own branch, both framings on its instrument
    every = np.arange(W.N_LEARNERS)
    out = {}
    acc_s, acc_e, intu, n_err = [], [], 0, 0
    strong, weak_e, weak_n, l1, ratio, within, across = [], [], [], [], [], [], []
    second = []  # per component: the second eigenvalue over the first, classes not taught the misconception (D0086)
    l1_cls, ratio_cls = [], []  # per-class density (triage 2026-11-03)
    for k in w.mis_comps:
        sch, evd = trap_items(b, k, 0), trap_items(b, k, 1)
        if len(sch) < 2 or len(evd) < 2:
            continue
        ks_ = kinds_on(b, every, k, sch, instrument("KPa-school"))
        ke = kinds_on(b, every, k, evd, instrument("KPa-everyday"))
        acc_s.append((ks_ == 0).mean())
        acc_e.append((ke == 0).mean())
        intu += (ke == 1).sum()
        n_err += (ke != 0).sum()
        five = kinds_on(b, every, k, trap_items(b, k)[:5], instrument("KP-b"))
        knows = w.teacher_knows[w.cls, k]
        strong.append(density(five[knows])[0][0])
        dw = density(five[~knows])[0]
        weak_e.append(dw[0]); weak_n.append(dw[1])
        diag, ev = density(five)
        l1.append(ev[0]); ratio.append(ev[0] / ev[1] if ev[1] > 1e-12 else np.nan)  # one model held by every learner: no second one to compare
        if not knows.all():
            second.append(eigen_ratio(five[~knows]))
        # triage 2026-11-03: the source computes density per class (report-only); classes with >= 20 learners
        for c in np.unique(w.cls):
            sel = w.cls == c
            if sel.sum() >= 20:
                e_c = density(five[sel])[1]
                l1_cls.append(e_c[0]); ratio_cls.append(e_c[0] / e_c[1] if e_c[1] > 0 else np.nan)
        if bg is None:
            a, c_ = ks_[:, :2] == 1, ke[:, :2] == 1
        else:
            a, c_ = kinds_on(bg, every, k, sch[:2], g_inst) == 1, kinds_on(bg, every, k, evd[:2], g_inst) == 1
        within.append(((a[:, 0] == a[:, 1]).mean() + (c_[:, 0] == c_[:, 1]).mean()) / 2)
        across.append(((a[:, 0] == c_[:, 0]).mean() + (a[:, 1] == c_[:, 1]).mean()) / 2)
    out["KPa_diff"] = float(np.mean(acc_s) - np.mean(acc_e))
    out["KPa_intuitive"] = float(intu / max(n_err, 1))
    out["KPb_strong"], out["KPb_weak_e"], out["KPb_weak_n"] = float(np.mean(strong)), float(np.mean(weak_e)), float(np.mean(weak_n))
    out["KPc_l1"], out["KPc_ratio"] = float(np.mean(l1)), float(np.mean(ratio))
    out["KPc_second_ord"] = float(np.mean(second)) if second else np.nan
    out["KPc_l1_class"], out["KPc_ratio_class"] = float(np.nanmean(l1_cls)), float(np.nanmean(ratio_cls))
    out["KPg_gap"] = float(np.mean(within) - np.mean(across))
    out["KP_comps_used"] = len(acc_s)
    return out


# ---- v7c patterns ----

def rf1_refutation(w):
    W.new_sitting(w)
    b = W.branch(w)
    a = arms(b, 7301)  # True: refutation lesson
    k = W.comp(W.MATHS, 5)
    W.refutation_lesson(b, np.flatnonzero(a), k)
    W.case_lesson(b, np.flatnonzero(~a), k, "tell")
    for _ in range(5):
        W.school_day(b)
    every = np.arange(W.N_LEARNERS)
    traps = trap_items(b, k)
    inst = instrument("RF1")

    def d_on(x, per):
        acc = np.mean([W.answer_kind(x, every, W.MATHS, it, per[j % len(per)])[0] == 0 for j, it in enumerate(traps)], 0)
        return float((acc[a].mean() - acc[~a].mean()) / acc.std(ddof=1))
    if inst is None:
        return {"RF1_d": d_on(b, (None,))}
    # 2c: half the items each format; the pure arms are diagnostics, read on their own branches
    return {"RF1_d_cr": d_on(W.branch(b), inst[:1]), "RF1_d_mc4": d_on(W.branch(b), inst[1:]), "RF1_d": d_on(b, inst)}


def hc1_hypercorrection(w):
    W.new_sitting(w)
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    L = b.limit()
    errs, confs, fixed = [], [], []
    inst = instrument("HC1")
    for k in w.mis_comps:
        d = k // W.PER_DOMAIN
        for it in trap_items(b, k)[:2]:
            kind, p = W.answer_kind(b, every, d, it, inst)
            if inst is None:  # step 3: confidence from a bare logistic, no format
                p = 1 / (1 + np.exp(-(W.ability(b.theta[:, k]) - b.delta_item[it])))
            conf = W.judged(b, every, d, p)
            wrong = np.flatnonzero(kind == 1)
            W.correct_error(b, wrong, np.full(len(wrong), k), np.full(len(wrong), it), conf[wrong], L)
            errs.append((k, it, wrong, conf[wrong]))
    W.school_day(b)
    W.new_sitting(b)  # PSTATE: feedback is learning, so the re-answers are a new sitting
    for k, it, wrong, conf in errs:
        d = k // W.PER_DOMAIN
        fixed.append(W.answer_kind(b, wrong, d, it, inst)[0] == 0)
        confs.append(conf)
    fixed, confs = np.concatenate(fixed), np.concatenate(confs)
    if not len(confs):  # no intuitive error to correct (e.g. the no_misconceptions arm): undefined, not 0
        return {"HC1_high": float("nan"), "HC1_low": float("nan")}
    lo, hi = np.quantile(confs, [1 / 3, 2 / 3])
    return {"HC1_high": float(fixed[confs >= hi].mean()), "HC1_low": float(fixed[confs <= lo].mean())}


# ---- v7d patterns ----

def v7d_end(lg, w):
    if W.MISVAR and not HARNESS_1101:
        raise ValueError("MISVAR's C4S is the expected-share form on HARNESS_1101's thirds: set patterns.HARNESS_1101=1")
    L = w.limit()
    m = (lg["comp"] >= 0) & (lg["day"] >= 300) & (lg["behav"] == 0) & (lg["help"] == 0)
    i, k, it = lg["learner"][m].astype(int), lg["comp"][m].astype(int), lg["item"][m].astype(int)
    know = (w.theta[i, k] / L[i, k] >= W.AUTOMATED) & ~w.item_trap[it]
    out = {"SL1_err": float(1 - lg["correct"][m][know].mean()), "SL1_n": int(know.sum())}
    if W.C4S_DIAG:  # C4S on its source's instrument: the diagnostic outcome (world.C4S_DIAG), thirds included
        lg = {**lg, "correct": lg["correct_diag"]}
        md = np.isin(lg["comp"], w.mis_comps) & (lg["day"] >= W.SUMMER_AT) & w.item_trap[lg["item"].astype(int)]
        md = md & w.item_mc[lg["item"].astype(int)]
        out["C4S_diag_acc"] = float(lg["correct"][md].mean())
    m = np.isin(lg["comp"], w.mis_comps) & (lg["day"] >= W.SUMMER_AT) & ~lg["correct"] & w.item_trap[lg["item"].astype(int)]
    # (row 251): C4t and C4m count misconception errors only (miserr & ~miserr_elim: the fragment's readout);
    # every C4S key stays on miserr, Eedi's observed option share, where a lure landing is a choice of the
    # misconception option whatever its cause
    i, mis = lg["learner"][m].astype(int), lg["miserr"][m]
    mis_only = mis & ~lg["miserr_elim"][m]
    level = w.theta[:, :W.PER_DOMAIN * len(W.TAUGHT)].mean(1)
    lo, hi = np.quantile(level, [1 / 3, 2 / 3])
    b_, t_ = float(mis_only[level[i] <= lo].mean()), float(mis_only[level[i] >= hi].mean())
    out.update({"C4t_bottom": b_, "C4t_top": t_, "C4t_gap": t_ - b_})
    mc = w.item_mc[lg["item"][m].astype(int)]
    b_, t_ = float(mis_only[mc & (level[i] <= lo)].mean()), float(mis_only[mc & (level[i] >= hi)].mean())
    out.update({"C4m_bottom": b_, "C4m_top": t_, "C4m_gap": t_ - b_})
    b_, t_ = float(mis[mc & (level[i] <= lo)].mean()), float(mis[mc & (level[i] >= hi)].mean())  # C4S's, on miserr
    # Eedi's statistic: S = 1 - 3 x least-chosen wrong option's share = (3m - 1) / 2 when the other two
    # wrong options share the non-misconception errors evenly, as in the model (correction, PREREGISTRATION)
    S = lambda m: (3 * m - 1) / 2
    if HARNESS_1101:  # the pre-review harness's keys too (v8e2), then Eedi M4's thirds
        out.update({"C4S_bottom_h0": S(b_), "C4S_top_h0": S(t_), "C4S_gap_h0": S(t_) - S(b_)})
    if HARNESS_1101:  # Eedi M4's thirds: deciles 1-3 / 4-7 / 8-10 by leave-one-out accuracy in the error's domain
        # A wrong guess lands on each of the three wrong options alike, so it picks the misconception option with
        # chance 1/3; miserr is never set for a guess, so count it at its expected 1/3 (c4 bands review, 2026-11-01).
        mis = mis + lg["guess"][m] / 3
        third = c4_loo_thirds(lg, m)
        ms = [float(mis[mc & (third == t)].mean()) for t in range(3)]
        out.update({"C4S_middle": S(ms[1]), "C4S_n_by_third": [int((mc & (third == t)).sum()) for t in range(3)]})
        b_, t_ = ms[0], ms[2]
    out.update({"C4S_bottom": S(b_), "C4S_top": S(t_), "C4S_gap": S(t_) - S(b_)})
    # C4G (a route check): reported beside C4S, never scored. Reads the log only; draws nothing.
    out.update(c4_guess_shares(lg["guess"][m], mc, c4_loo_thirds(lg, m)))
    if W.MISVAR:  # c4m: the same keys from the expected option shares (equal to the above at M = 1: c4m lemma in checks)
        sel = mc & (third >= 0)
        sub = {key: lg[key][m][sel] for key in ("miserr", "guess", "opt", "item", "learner")}
        sh = c4_option_shares(sub["miserr"], sub["guess"], sub["opt"])
        s3 = c4_expected_S(sh, sub["item"], third[sel])
        h3 = c4_holdout_S(sh, sub["item"], third[sel], sub["learner"], W.N_LEARNERS)
        out.update({"C4S_bottom": s3[0], "C4S_middle": s3[1], "C4S_top": s3[2], "C4S_gap": s3[2] - s3[0],
                    "C4S_bottom_holdout": h3[0], "C4S_top_holdout": h3[2], "C4S_gap_holdout": h3[2] - h3[0]})
    return out


# c4m (stub §2): Eedi's S from each logged wrong trap MC answer's expected option shares. Only fired answers and
# lure eliminations are landed in attempt; other wrong answers and guesses enter by expectation. At M = 1 options 2 and 3
# get equal shares, so where the keyed option's share m is at least 1/3, S_item = (3m - 1)/2 and the error-weighted mean
# is the registered C4S. Under MISVAR the realised j mix is also read on a split-half holdout (report-only).
C4M_HOLDOUT = (4545, 1101)  # the holdout halves' own stream


def c4_option_shares(mis, guess, opt=None):
    """Expected shares of the three wrong options (answers x 3, column j - 1) of wrong trap MC answers: a misconception
    error 1 on its logged option opt (None: the keyed option 1, M = 1); a guess 1/3 each; any other wrong answer 1/2 on
    each option but the lure (option 1). An answer both (gamed, GUESS_NO_RETRIEVAL 0) counts as its misconception."""
    mis = np.asarray(mis, bool)
    guess = np.asarray(guess, bool) & ~mis
    sh = np.zeros((len(mis), 3))
    sh[~mis & ~guess, 1:] = 0.5
    sh[guess] = 1 / 3
    j = np.ones(int(mis.sum()), int) if opt is None else np.asarray(opt)[mis].astype(int)
    assert np.all((j >= 1) & (j <= 3)), "a misconception error without its option"
    sh[np.flatnonzero(mis), j - 1] = 1.0
    return sh


def c4_expected_S(sh, item, third):
    """S per third (0, 1, 2): per item, S_item = 1 - 3 x the least of its mean expected shares; error-weighted mean."""
    out = []
    for t in range(3):
        num = den = 0.0
        for it in np.unique(item[third == t]):
            c = (third == t) & (item == it)
            num += c.sum() * (1 - 3 * sh[c].mean(0).min())
            den += c.sum()
        out.append(float(num / den) if den else float("nan"))
    return out


def c4_holdout_S(sh, item, third, learner, n):
    """S per third on a split-half holdout of learners (own stream): each item's least-chosen option picked on one half,
    its share measured on the other, error-weighted over the measured half; items with no error in either half skip."""
    pick = np.random.default_rng(C4M_HOLDOUT).permutation(n) < n // 2
    a = pick[learner]
    out = []
    for t in range(3):
        num = den = 0.0
        for it in np.unique(item[third == t]):
            c = (third == t) & (item == it)
            if not (c & a).any() or not (c & ~a).any():
                continue
            o = int(sh[c & a].mean(0).argmin())
            num += (c & ~a).sum() * (1 - 3 * sh[c & ~a, o].mean())
            den += (c & ~a).sum()
        out.append(float(num / den) if den else float("nan"))
    return out


def c4_guess_shares(guess, mc, third):
    """C4G_bottom / _middle / _top: the guessed share of wrong multiple-choice trap answers in each Eedi M4 third (0, 1, 2;
    -1 unplaced is left out). The model reaches C4S's bottom-third dispersion largely through guessed and coin-flip
    errors, where its sources (K41) put guessing at about 1-25% of low attainers' dispersed errors; this measures that
    route so the contradiction is disclosed beside the fit. NaN for a third with no answer."""
    guess, mc, third = np.asarray(guess, bool), np.asarray(mc, bool), np.asarray(third)
    out = {}
    for t, name in enumerate(("C4G_bottom", "C4G_middle", "C4G_top")):
        sel = mc & (third == t)
        out[name] = float(guess[sel].mean()) if sel.any() else float("nan")
    return out


def c4_loo_thirds(lg, m):
    """Third (0 bottom, 1 middle, 2 top, -1 unplaced) of each logged answer in m, by Eedi's deciles over the
    learner's year-2 answers in that answer's domain (the registered "domain level"), leaving the answer out."""
    n = W.N_LEARNERS
    yr2 = lg["day"] >= W.SUMMER_AT
    third = np.full(int(m.sum()), -1)
    i, y, dom = lg["learner"][m].astype(int), lg["correct"][m].astype(float), lg["domain"][m]
    for d in np.unique(dom):
        r = yr2 & (lg["domain"] == d)
        li = lg["learner"][r].astype(int)
        s, cnt = np.bincount(li, lg["correct"][r].astype(float), n), np.bincount(li, minlength=n)
        here = dom == d
        dec = loo_deciles(s, cnt, i[here], y[here])
        third[here] = np.select([dec == 0, dec <= 3, dec <= 7], [-1, 0, 1], 2)
    return third


# ---- v7f patterns ----

def sp1_spacing(w):
    b = W.branch(w)
    n = W.N_LEARNERS
    rng = np.random.default_rng(7601)
    gaps = [1, 2, 5, 10, 20]
    arm = rng.integers(0, len(gaps), size=n)
    sets = [(W.CHESS, [W.comp(W.CHESS, q) for q in range(4, 8)]), (W.TYPING, [W.comp(W.TYPING, q) for q in range(4, 8)])]
    every = np.arange(n)

    def session(who):
        for d, ks in sets:
            for k in ks:
                for _ in range(3):
                    W.attempt(b, who, d, np.full(len(who), k), np.full(len(who), -1), **_no_help(),
                              cued=np.ones(len(who), bool), fmt="cr", log=False)
    for d, ks in sets:
        for k in ks:
            W.case_lesson(b, every, k, "tell")
    session(every)
    scores = np.full(n, np.nan)
    for t in range(1, max(gaps) + 51):
        W.school_day(b)
        for j, g in enumerate(gaps):
            if t == g:
                session(np.flatnonzero(arm == j))
            if t == g + 50:
                who = arm == j
                s_ = np.mean([W.test_score(b, d, comps=ks, select=False, form=7602 + i_) for i_, (d, ks) in enumerate(sets)], 0)
                scores[who] = s_[who]
    means = [float(np.nanmean(scores[arm == j])) for j in range(len(gaps))]
    return {"SP1_best_gap": gaps[int(np.argmax(means))], "SP1_means": means}


# ---- harness correction: SP1 and LD on the studied material (item memory) ----

def _facts(b, k, diff_mean, seed):
    n = W.N_LEARNERS
    every = np.repeat(np.arange(n), W.ITEMS_PER_COMP)
    items = np.tile(k * W.ITEMS_PER_COMP + np.arange(W.ITEMS_PER_COMP), n)
    diff = np.random.default_rng(seed).normal(diff_mean, 0.7, size=W.ITEMS_PER_COMP)[np.tile(np.arange(W.ITEMS_PER_COMP), n)]

    def recall_p(cal, who=None):  # world.fact_recall_p: the one copy of the fact equation (row 266's FACT_FIX)
        return W.fact_recall_p(b, every, items, diff, cal, who)
    return every, items, diff, recall_p


FEEDBACK = True  # v7k: the fact paradigms show the answer after each attempt, as their sources did


def _retrieve(b, every, items, recall_p, cal, who, n_times=2, fmt="cr", k=None):
    inst = instrument("LDf")
    for _ in range(n_times):
        p = recall_p(cal, who)
        if fmt == "mc" and inst is None:  # step 3: recognition from FAM_REC alone
            p = RSP.observed(p, True, W.FAM_REC)
        elif fmt == "mc":  # 2c: the full rule, factors in answer_short's order
            p = RSP.observed(p, inst.mc, W.FAM_REC, b.fam[every[who], k], 1 - b.lure[items[who]],
                             options=inst.options, keyed=inst.keyed)
        y = b.rng.random(len(p)) < p
        W.fact_update_stability(b, every[who], items[who], y, p, cal, feedback=FEEDBACK)
        W.stamp_seen(b, every[who], items[who], cal)


AE_SKIP = 2  # weekly records left out at the start: the first carry the build's engagement


def ae_week_stats(rec):
    """AE_r_map, AE_r_pap, AE_r_val, AE_r_beta, AE_r_tsup, AE_r_bel, AE_partial_tsup (the ae-* rivals of
    belonging-identity, as row 222 reads them). rec: one
    dict a week, the agentic engagement the weekly update sets ("ae") beside the states it is set from, read just before
    that update: taught-domain means of the mastery ("gm") and performance-approach ("gp") goals, value ("val"),
    self-concept ("be") and the belonging logit ("bel"), and the teacher support of the week before ("ts"). Each r is
    across learners within a week, averaged over weeks; AE_partial_tsup is the weekly standardised slope of engagement
    on that support with belonging and the mastery goal held (the partial the ae-autonomy-support row reads, Reeve 2013
    Study 3), averaged. Latent states, no readout error: a source's reliability-corrected r is the comparison. The
    first AE_SKIP records are left out. NaN with no record left."""
    keys = (("AE_r_map", "gm"), ("AE_r_pap", "gp"), ("AE_r_val", "val"), ("AE_r_beta", "be"), ("AE_r_tsup", "ts"),
            ("AE_r_bel", "bel"))
    R = rec[AE_SKIP:]
    if not R:
        return {**{k: float("nan") for k, _ in keys}, "AE_partial_tsup": float("nan")}
    out = {k: float(np.mean([corr(x["ae"], x[f]) for x in R])) for k, f in keys}
    z = lambda v: (v - v.mean()) / v.std()
    sl = [np.linalg.lstsq(np.column_stack([np.ones(len(x["ae"])), z(x["ts"]), z(x["bel"]), z(x["gm"])]), z(x["ae"]),
                          rcond=None)[0][1] for x in R]
    out["AE_partial_tsup"] = float(np.mean(sl))
    return out


def sp1f_spacing(w):
    b = W.branch(w)
    every, items, diff, recall_p = _facts(b, W.comp(W.TYPING, 3), 2.0, 7701)
    gaps = [1, 3, 7, 14, 28]
    arm_l = np.random.default_rng(7702).integers(0, len(gaps), size=W.N_LEARNERS)
    arm = arm_l[every]
    cal0 = W.calendar(b.day)
    allm = np.ones(len(every), bool)
    W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal0, study=True)
    W.stamp_seen(b, every, items, cal0)
    _retrieve(b, every, items, recall_p, cal0, allm)
    means = []
    for j, g in enumerate(gaps):
        who = arm == j
        _retrieve(b, every, items, recall_p, cal0 + g, who)
        means.append(float(recall_p(cal0 + g + 70, who).mean()))
    return {"SP1f_best_gap": gaps[int(np.argmax(means))], "SP1f_means": means}


def h_ask_route(lg, goals_y2):
    """H_peer_share: the share of logged help requests in the taught domains that go to a classmate (the signature of
    peer-help-networks' teacher-only rival: teacher-only and the null send none; Araya & Gormaz 2021 about .75).
    H_r_ask_map, H_r_ask_pap, H_r_ask_pav: r across learners of the year-2 maths request rate (requests / attempts) with
    the mastery, performance-approach and performance-avoidance goals at the start of year 2 (a lead from the sources:
    Huet et al. 2011 r(PAp, help use) -.23 to -.32, which the model has no term for; and competence-threat-avoidance's
    help avoidance). From the log's `ask` only (0 none, 1 the teacher or the system, 2 a classmate; world.attempt). NaN
    with no request, or when the rate is constant."""
    nan = float("nan")
    ask, dom, day, who = lg["ask"], lg["domain"], lg["day"], lg["learner"]
    req = np.isin(dom, list(W.TAUGHT)) & (ask > 0)
    out = {"H_peer_share": float((ask[req] == 2).mean()) if req.any() else nan}
    y2 = (day >= W.SUMMER_AT) & (dom == W.MATHS)
    n_at = np.bincount(who[y2], minlength=len(goals_y2))
    n_ask = np.bincount(who[y2 & (ask > 0)], minlength=len(goals_y2))
    ok = n_at > 0
    rate = n_ask[ok] / n_at[ok]
    for name, j in (("map", W.MAP), ("pap", W.PAP), ("pav", W.PAV)):
        out[f"H_r_ask_{name}"] = corr(rate, goals_y2[ok, j]) if ok.sum() > 2 and np.ptp(rate) > 0 else nan
    return out


def ldf_practice(w):
    out = {}
    for name, diff_mean in (("low", 3.5), ("high", 0.5)):
        b = W.branch(w)
        k = W.comp(W.TYPING, 2)
        every, items, diff, recall_p = _facts(b, k, diff_mean, 7703)
        a_l = np.random.default_rng(7704).random(W.N_LEARNERS) < 0.5  # True: recall practice
        a = a_l[every]
        cal0 = W.calendar(b.day)
        W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal0, study=True)
        W.stamp_seen(b, every, items, cal0)
        _retrieve(b, every, items, recall_p, cal0, a, fmt="cr")
        _retrieve(b, every, items, recall_p, cal0, ~a, fmt="mc", k=k)
        final = recall_p(cal0 + 7).reshape(W.N_LEARNERS, W.ITEMS_PER_COMP).mean(1)
        out[f"LDf_{name}"] = float((final[a_l].mean() - final[~a_l].mean()) / final.std(ddof=1))
    return out


PS_EASY, PS_HARD = 0.8, 0.3  # item p bounds of the easy and the hard error (error-run-quitting's statistic)


def ps_stop_easy_hard(lg):
    """PS_stop_or_easy_hard (attribution-persistence's error-run-quitting rival; its statistic, to be read on EDM Cup
    2023's logs): within learner at equal error run, the odds ratio of stopping after an error on an easy item (item p
    >= PS_EASY) against one on a hard item (p <= PS_HARD), item p the population's first-attempt correctness. Read off
    the log as it would be off a platform's: a sitting is a learner's attempts in one domain on one school day, in
    logged order; an error 'stops' when it is the sitting's last attempt; its error run is the number of consecutive
    errors in the sitting ending at it (1, 2, 3 or more). Mantel-Haenszel odds ratio over the strata learner x run.
    Taught domains, the main year (day < SCHOOL_DAYS). PS_stop_easy and PS_stop_hard: the pooled stopping shares. NaN
    when no stratum holds a stop or a continuation on each side. Positivity (the row's design: errors on both easy and
    hard items): PS_n_easy_err and PS_n_hard_err count the errors on each side, and PS_item_p_max is the largest item p;
    on the release base no item reaches p .8 (N 500, seed 0), so the odds ratio and the easy share are NaN there:
    unanswerable at the source's cut, not null."""
    nan = float("nan")
    m = np.isin(lg["domain"], list(W.TAUGHT)) & (lg["day"] < W.SCHOOL_DAYS)
    who, day, dom = lg["learner"][m].astype(np.int64), lg["day"][m].astype(np.int64), lg["domain"][m].astype(np.int64)
    item, y = lg["item"][m].astype(np.int64), lg["correct"][m].astype(bool)
    o = np.lexsort((np.arange(len(who)), dom, day, who))  # learner, day, domain, then logged order
    who, day, dom, item, y = who[o], day[o], dom[o], item[o], y[o]
    if not len(who):
        return {"PS_stop_or_easy_hard": nan, "PS_stop_easy": nan, "PS_stop_hard": nan, "PS_n_easy_err": 0,
                "PS_n_hard_err": 0, "PS_item_p_max": nan}
    new = np.r_[True, (who[1:] != who[:-1]) | (day[1:] != day[:-1]) | (dom[1:] != dom[:-1])]
    last = np.r_[new[1:], True]
    pos = np.arange(len(y))
    err = ~y
    base = np.where(err, np.where(new, pos - 1, -1), pos)  # a reset at each correct answer and before each sitting
    run = pos - np.maximum.accumulate(base)
    key = item * 64 + dom  # an item within its domain
    first = np.unique(np.column_stack([who, key]), axis=0, return_index=True)[1]
    ks, inv = np.unique(key[first], return_inverse=True)
    p_item = np.bincount(inv, weights=y[first]) / np.bincount(inv)
    p = p_item[np.searchsorted(ks, key)]
    easy, hard = err & (p >= PS_EASY), err & (p <= PS_HARD)
    sel = easy | hard
    stratum = who[sel] * 3 + np.minimum(run[sel], 3) - 1
    stop, e = last[sel], easy[sel]
    su, si = np.unique(stratum, return_inverse=True)
    cnt = lambda mask: np.bincount(si, weights=mask.astype(float), minlength=len(su))
    a, b, c, d = cnt(stop & e), cnt(~stop & e), cnt(stop & ~e), cnt(~stop & ~e)
    n = a + b + c + d
    num, den = (a * d / np.maximum(n, 1)).sum(), (b * c / np.maximum(n, 1)).sum()
    return {"PS_stop_or_easy_hard": float(num / den) if den > 0 and num > 0 else nan,
            "PS_stop_easy": float(last[easy].mean()) if easy.any() else nan,
            "PS_stop_hard": float(last[hard].mean()) if hard.any() else nan,
            "PS_n_easy_err": int(easy.sum()), "PS_n_hard_err": int(hard.sum()), "PS_item_p_max": float(p_item.max())}


# PS_rel (D0055): error-run quitting at the model-relative cut, with forced ends out. The source cut (item p >= .8 easy,
# <= .3 hard) is unanswerable in the model (no item reaches p .8: PS_n_easy_err is 0), so the readout cuts at the 80th
# and 20th percentiles of item p over the items (each item in its domain counted once). Classroom data remove forced
# ends (an error on a completed assignment's last problem) from the risk set before reading stopping; the log tells a
# quit from a forced end only with QUIT_LOG=1 (D0049). Every step up to the odds ratio is ps_stop_easy_hard's.
#   PS_rel_or, PS_rel_stop_easy, PS_rel_stop_hard   mathematics only (the source's platform is a mathematics one),
#        forced ends out: a forced error leaves the risk set, and a stop is a sitting's last attempt that is not forced;
#        NaN without the quit column
#   PS_rel_cut_easy, PS_rel_cut_hard, PS_rel_n_easy_err, PS_rel_n_hard_err, PS_rel_n_forced_err   the cuts and counts
#   PS_rel_*_literal   mathematics only, every error on a sitting's last attempt a stop (the reading without the column)
#   PS_rel_*_all       every taught domain, forced ends out (the all-domain pool, a rival reading)
#   PS_rel_quit_log    1 when the log carried the quit column
PS_REL_Q = (0.2, 0.8)


def ps_prep(lg, domains):
    """ps_stop_easy_hard's steps up to the cut, on the given domains: sittings, error runs, item p, and (with the quit
    column) forced ends: a sitting's last attempt that is not a quit."""
    m = np.isin(lg["domain"], list(domains)) & (lg["day"] < W.SCHOOL_DAYS)
    who, day, dom = lg["learner"][m].astype(np.int64), lg["day"][m].astype(np.int64), lg["domain"][m].astype(np.int64)
    item, y = lg["item"][m].astype(np.int64), lg["correct"][m].astype(bool)
    o = np.lexsort((np.arange(len(who)), dom, day, who))
    who, day, dom, item, y = who[o], day[o], dom[o], item[o], y[o]
    quit = np.asarray(lg["quit"])[m].astype(bool)[o] if "quit" in lg and len(lg["quit"]) == len(lg["learner"]) else None
    if not len(who):
        return None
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
    return dict(who=who, err=err, last=last, run=run, p=p, p_item=p_item, forced=forced)


def ps_or(d, easy_cut, hard_cut, forced=None):
    """ps_stop_easy_hard's Mantel-Haenszel odds ratio and pooled stopping shares at the given cuts; with `forced`, forced
    errors leave the risk set and a stop is a last attempt that is not forced."""
    nan = float("nan")
    err, p, who, run, last = d["err"], d["p"], d["who"], d["run"], d["last"]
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


def ps_rel(lg):
    """The PS_rel keys (D0055; the block comment above)."""
    nan = float("nan")
    out = {}
    for suffix, domains in (("", (W.MATHS,)), ("_all", W.TAUGHT)):
        d = ps_prep(lg, domains)
        if d is None:
            continue
        lo, hi = np.quantile(d["p_item"], PS_REL_Q)
        out[f"PS_rel_cut_easy{suffix}"], out[f"PS_rel_cut_hard{suffix}"] = float(hi), float(lo)
        if d["forced"] is not None:
            r = ps_or(d, hi, lo, forced=d["forced"])
            out[f"PS_rel_n_forced_err{suffix}"] = int((d["err"] & d["forced"]).sum())
        else:
            r = {"or": nan, "stop_easy": nan, "stop_hard": nan, "n_easy": 0, "n_hard": 0}
        out.update({f"PS_rel_or{suffix}": r["or"], f"PS_rel_stop_easy{suffix}": r["stop_easy"],
                    f"PS_rel_stop_hard{suffix}": r["stop_hard"], f"PS_rel_n_easy_err{suffix}": r["n_easy"],
                    f"PS_rel_n_hard_err{suffix}": r["n_hard"]})
        if suffix == "":
            lit = ps_or(d, hi, lo)
            out.update({"PS_rel_or_literal": lit["or"], "PS_rel_stop_easy_literal": lit["stop_easy"],
                        "PS_rel_stop_hard_literal": lit["stop_hard"], "PS_rel_n_easy_err_literal": lit["n_easy"],
                        "PS_rel_n_hard_err_literal": lit["n_hard"]})
            out["PS_rel_quit_log"] = int(d["forced"] is not None)
    return out


# ---- EE: the model against the programme's Eedi results ----

def ee_check(w):
    W.new_sitting(w)
    b = W.branch(w)
    n = W.N_LEARNERS
    every = np.arange(n)
    L = b.limit()
    level = (b.theta[:, :W.PER_DOMAIN * len(W.TAUGHT)] / L[:, :W.PER_DOMAIN * len(W.TAUGHT)]).mean(1)
    dec = np.minimum(9, (np.argsort(np.argsort(level)) * 10) // n)
    third = np.minimum(2, (np.argsort(np.argsort(level)) * 3) // n)
    rng = np.random.default_rng(7801)
    kinds, confs, items = [], [], []
    inst = instrument("EE")
    for k in w.mis_comps:
        d = k // W.PER_DOMAIN
        for it in trap_items(b, k):
            if inst is None and not b.item_mc[it]:  # step 3: the drawn-MC trap items only; 2c: all, on MC4
                continue
            if inst is None:  # step 3: confidence from a bare logistic on MC
                p = 1 / (1 + np.exp(-(W.ability(b.theta[:, k]) - b.delta_item[it])))
                conf = W.judged(b, every, d, RSP.observed(p, True))
                kind, _, j = W.answer_kind(b, every, d, it, with_option=True)
            else:  # 2c: confidence from the p the answer was drawn from
                kind, p, j = W.answer_kind(b, every, d, it, inst, with_option=True)
                conf = W.judged(b, every, d, p)
            other = ee_options(kind, j, rng)
            kinds.append(other); confs.append(conf); items.append(it)
    K_ = np.column_stack(kinds); C_ = np.column_stack(confs)
    # per question: most- and least-chosen wrong option
    pop, least = [], []
    for j in range(K_.shape[1]):
        counts = np.array([(K_[:, j] == o).sum() for o in (1, 2, 3)])
        pop.append(1 + counts.argmax()); least.append(1 + counts.argmin())
    pop, least = np.array(pop), np.array(least)
    on_pop = K_ == pop[None, :]
    on_least = K_ == least[None, :]
    attr = [float(on_pop[dec == q].mean()) for q in range(10)]
    attr_least = [float(on_least[dec == q].mean()) for q in range(10)]
    old = {}
    if HARNESS_1101:  # the pre-review harness's keys too (v8e2)
        old = {"EE1_attraction_by_decile_h0": attr, "EE1_least_by_decile_h0": attr_least,
               "EE1_peak_decile_h0": int(np.argmax(attr)) + 1, "EE1_top_over_bottom_h0": attr[9] / max(attr[0], 1e-9)}
        attr, attr_least = ee1_m2(K_)
    wrong = K_ != 0
    def S(mask):
        e = wrong[mask].sum()
        return float(1 - 3 * on_least[mask].sum() / max(e, 1))
    Cc = C_ - C_.mean(1, keepdims=True)
    out = {"EE1_attraction_by_decile": attr, "EE1_least_by_decile": attr_least,
           "EE1_peak_decile": int(np.argmax(attr)) + 1, "EE1_top_over_bottom": attr[9] / max(attr[0], 1e-9),
           "EE2_S_by_third": [S(third == t) for t in range(3)],
           "EE3_correct": float(100 * Cc[K_ == 0].mean()), "EE3_popular": float(100 * Cc[on_pop].mean()),
           "EE3_other": float(100 * Cc[wrong & ~on_pop].mean())}
    out.update(old)
    return out


def ee_options(kind, j, rng):
    """EE's option per answer (0 right, 1-3 wrong options): kind 2 on option 2 or 3, the two other than the lure, from
    rng (n draws on every call); kind 1 on option 1, or under MISVAR on its misconception's option j (c4m)."""
    other = np.where(kind == 2, 2 + (rng.random(len(kind)) < 0.5), kind)
    return np.where(kind == 1, j, other) if W.MISVAR else other


def ee1_m2(K_):
    """Eedi M2 on EE's answers K_ (learners x items; 0 right, 1 the misconception's option, 2 and 3 the others):
    deciles by leave-one-out accuracy on the learner's other EE answers; each item's most- and least-chosen wrong
    options picked on one random half of learners, attraction measured on the other, answer-weighted."""
    n, n_items = K_.shape
    y = (K_ == 0).astype(float)
    dec = loo_deciles(y.sum(1), np.full(n, n_items), np.broadcast_to(np.arange(n)[:, None], K_.shape), y)
    pick = np.random.default_rng(H1101_HOLDOUT).permutation(n) < n // 2
    counts = np.stack([(K_[pick] == o).sum(0) for o in (1, 2, 3)])  # (3, items)
    pop, least = 1 + counts.argmax(0), 1 + counts.argmin(0)
    meas = ~pick[:, None] & (dec > 0)
    attr = [float((K_ == pop)[meas & (dec == q + 1)].mean()) for q in range(10)]
    attr_least = [float((K_ == least)[meas & (dec == q + 1)].mean()) for q in range(10)]
    return attr, attr_least



# ---- c4e: ES1, within-learner inconsistency (reviews/2026-11-01-c4e-counted-tests-stub.md) ----
# Calibration only: computes no C4, EE, KP, TK, LA, P1, H1, SL1 or RG statistic. S&P's problems were free response, so
# both items are read on CR and an answer's kind is its strategy route: 0 right, 1 misconception, 2 other wrong.
ES1_INST = RSP.CR
ES1_LOW = 0.35  # S&P's split: bottom 35% of the previous year's state test vs the top 65%


def es1_low(pre):
    """Bottom ES1_LOW of pre, ties at the cut included."""
    return pre <= np.sort(pre)[int(np.ceil(ES1_LOW * len(pre))) - 1]


def es1_answers(b):
    """Answer kinds (learners x pairs x 2) on the maths misconception components' school-framed trap items, paired as
    disjoint consecutive pairs in item order (an odd last item is dropped). One branch, no learning between items."""
    every = np.arange(W.N_LEARNERS)
    pairs = []
    for k in (k for k in b.mis_comps if k // W.PER_DOMAIN == W.MATHS):
        its = trap_items(b, k, 0)
        for it1, it2 in zip(its[0::2], its[1::2]):
            pairs.append(np.stack([W.answer_kind(b, every, W.MATHS, it, ES1_INST)[0] for it in (it1, it2)], 1))
    if not pairs:  # no maths misconception component with two trap items (a small world: N 500, seed 12)
        return np.zeros((len(every), 0, 2), int)
    return np.stack(pairs, 1)


# Not computable (patterns-empty-es1, 11 Nov 2026): with no item pair, every ES1-ES3 statistic is None (JSON null) and
# ES1_pairs is 0, rather than a raise (np.stack of an empty list) or a NaN; PSTATE_repeat likewise with no item.
NOT_COMPUTABLE = None
ES_KEYS = ("ES1_gap", "ES1_LA", "ES1_HA", "ES1_by_third", "ES1_gap_thirds", "ES1_pairs", "ES2_LA", "ES2_HA", "ES3_LA",
           "ES3_HA")


def es1_stats(K_, pre):
    """ES1 (and report-only ES2, ES3) from kinds K_ (learners x pairs x 2) and the grouping test pre."""
    if K_.shape[1] == 0:
        return {k: 0 if k == "ES1_pairs" else NOT_COMPUTABLE for k in ES_KEYS}
    inc = K_[:, :, 0] != K_[:, :, 1]
    share = inc.mean(1)
    cw = inc & ((K_[:, :, 0] == 0) | (K_[:, :, 1] == 0))  # inconsistent, correct vs wrong
    low = es1_low(pre)
    third = np.minimum(2, (np.argsort(np.argsort(pre)) * 3) // len(pre))
    by_third = [float(share[third == t].mean()) for t in range(3)]
    return {"ES1_gap": float(share[low].mean() - share[~low].mean()), "ES1_LA": float(share[low].mean()),
            "ES1_HA": float(share[~low].mean()), "ES1_by_third": by_third, "ES1_gap_thirds": by_third[0] - by_third[2],
            "ES1_pairs": int(K_.shape[1]),
            "ES2_LA": float((inc[low].sum(1) > 0).mean()), "ES2_HA": float((inc[~low].sum(1) > 0).mean()),
            "ES3_LA": float(cw[low].sum() / max(inc[low].sum(), 1)), "ES3_HA": float(cw[~low].sum() / max(inc[~low].sum(), 1))}


def es1_pairs(w, pre_maths):
    """ES1 (Siegler & Pyke 2013): one sitting on a branch at the end of year 2, groups by the start-of-year-2 test."""
    W.new_sitting(w)
    return es1_stats(es1_answers(W.branch(w)), pre_maths)


def pstate_repeat(w):
    """PSTATE's report-only row (stub; K44 SD7, Genz: .063 at 87%): each item ES1 reads answered twice in one
    sitting on one branch, on ES1's instrument; the share of repeated answers whose kind differs. Report-only, on a branch."""
    W.new_sitting(w)
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    differ = []
    for k in (k for k in b.mis_comps if k // W.PER_DOMAIN == W.MATHS):
        for it in trap_items(b, k, 0):
            first = W.answer_kind(b, every, W.MATHS, it, ES1_INST)[0]
            differ.append(first != W.answer_kind(b, every, W.MATHS, it, ES1_INST)[0])
    return {"PSTATE_repeat": float(np.mean(differ)) if differ else NOT_COMPUTABLE}


# ---- branch experiments ----

def p3_far_transfer(w):
    b = W.branch(w)
    treat = b.rng.random(W.N_LEARNERS) < 0.5
    pre = (W.test_score(b, W.MATHS) + W.test_score(b, W.VERBAL)) / 2
    def train(x):
        for d, who in ((W.CHESS, np.flatnonzero(treat)), (W.TYPING, np.flatnonzero(~treat))):
            for _ in range(4):
                W.attempt(x, who, d, W.comp(d, 0) + x.rng.integers(0, W.PER_DOMAIN, size=len(who)), np.full(len(who), -1), log=False)
    for _ in range(50):
        W.school_day(b, extra=train)
    post10 = (W.test_score(b, W.MATHS) + W.test_score(b, W.VERBAL)) / 2
    for _ in range(80):
        W.school_day(b)
    post26 = (W.test_score(b, W.MATHS) + W.test_score(b, W.VERBAL)) / 2
    sd = post10.std(ddof=1)
    g10, g26 = post10 - pre, post26 - pre
    return {"P3_d10": float((g10[treat].mean() - g10[~treat].mean()) / sd),
            "P3_d26": float((g26[treat].mean() - g26[~treat].mean()) / post26.std(ddof=1)),
            "P3_chess_gain_true": float(b.theta[treat, 32:40].mean() - b.theta[~treat, 32:40].mean())}


def p4_assistance(w):
    b = W.branch(w)
    # The unit is content some learners already know (components 3 and 4, taught from days 135 and
    # 180); v0 and v1 used a component introduced that day, so no one was expert (v2 harness fix).
    e = next(ix for ix, (d, comps) in enumerate(b.hyper) if d == W.SCIENCE and comps == tuple(W.comp(W.SCIENCE, q) for q in (3, 4)))
    every = np.arange(W.N_LEARNERS)
    inst = instrument("P4")
    fmt = None if inst is None else ("mc" if inst.mc else "cr")  # 2c: a worked problem has no options
    def probe(x, reps=10):
        return np.mean([W.attempt(x, every, W.SCIENCE, np.full(W.N_LEARNERS, -1), np.full(W.N_LEARNERS, e), learn=False, log=False,
                                  fmt=fmt) for _ in range(reps)], 0)
    pre = probe(b)
    assist = b.rng.random(W.N_LEARNERS) < 0.5
    def unit(x):
        for _ in range(4):
            W.attempt(x, every, W.SCIENCE, np.full(W.N_LEARNERS, -1), np.full(W.N_LEARNERS, e), assist=assist, log=False)
    for _ in range(15):
        W.school_day(b, extra=unit)
    post = probe(b)
    lo, hi = np.quantile(pre, [1 / 3, 2 / 3])
    nov, exp_ = pre <= lo, pre >= hi
    return {"P4_novice": d_between(post[nov & assist], post[nov & ~assist]),
            "P4_expert": d_between(post[exp_ & assist], post[exp_ & ~assist]),
            "P4_n_novice": int(nov.sum()), "P4_n_expert": int(exp_.sum())}


def p5_p6_rich(w):
    rng = np.random.default_rng(7)
    idx = rng.choice(W.N_LEARNERS, 400, replace=False)
    tasks = []
    for _ in range(12):
        d1, d2 = rng.choice(W.TAUGHT, 2, replace=False)
        comps = sorted(set(W.comp(d1, q) for q in rng.choice(8, 3, replace=False)) | set(W.comp(d2, q) for q in rng.choice(8, 2, replace=False)))
        tasks.append((comps, len(tasks), rng.normal(scale=0.4)))
    S = np.column_stack([W.rich_score(w, idx, c, ctx, task_class=ctx % W.N_TASK_CLASSES) - dlt for c, ctx, dlt in tasks])
    n_p, n_t = S.shape
    gm = S.mean()
    ms_p = n_t * ((S.mean(1) - gm) ** 2).sum() / (n_p - 1)
    ms_t = n_p * ((S.mean(0) - gm) ** 2).sum() / (n_t - 1)
    res = S - S.mean(1, keepdims=True) - S.mean(0, keepdims=True) + gm
    ms_r = (res ** 2).sum() / ((n_p - 1) * (n_t - 1))
    vp, vt, vr = max(0, (ms_p - ms_r) / n_t), max(0, (ms_t - ms_r) / n_p), ms_r
    sup = np.column_stack([W.rich_score(w, idx, c, ctx, support=True, task_class=ctx % W.N_TASK_CLASSES) - dlt for c, ctx, dlt in tasks[:6]])
    nos = np.column_stack([W.rich_score(w, idx, c, ctx, task_class=ctx % W.N_TASK_CLASSES) - dlt for c, ctx, dlt in tasks[:6]])
    a, b2 = sup.mean(1), nos.mean(1)
    return {"P5_rich_pt": vr / (vp + vt + vr), "P5_rich_p": vp / (vp + vt + vr), "P5_rich_t": vt / (vp + vt + vr),
            "P6_support": float((a - b2).mean() / np.sqrt((a.var(ddof=1) + b2.var(ddof=1)) / 2))}


def p9_testing(w):
    """Retrieval practice vs restudy on new facts, final test 7 calendar days later. Facts are pure item
    memory: recall = sigmoid(logit R + boost - difficulty), with the world's own stability rules."""
    b = W.branch(w)
    n = W.N_LEARNERS
    every = np.repeat(np.arange(n), 20)
    items = np.tile(W.comp(W.TYPING, 0) * W.ITEMS_PER_COMP + np.arange(20), n)
    # counterbalanced: half the learners retrieve the even facts, half the odd (v5c harness fix; with one
    # assignment for all, which arm drew the easier facts swung d from .08 to .74 across seeds)
    retrieval = (np.arange(20)[None, :] % 2 == np.arange(n)[:, None] % 2).ravel()
    diff = b.rng.normal(2.0, 0.7, size=20)[np.tile(np.arange(20), n)]

    def recall_p(cal):  # world.fact_recall_p (row 266)
        return W.fact_recall_p(b, every, items, diff, cal)

    cal = W.calendar(b.day)
    W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal, study=True)  # one study of every fact
    W.stamp_seen(b, every, items, cal)
    for _ in range(3):
        p = recall_p(cal)
        y = b.rng.random(len(p)) < p
        r = retrieval
        W.fact_update_stability(b, every[r], items[r], y[r], p[r], cal)
        W.fact_update_stability(b, every[~r], items[~r], None, p[~r], cal, study=True)
        W.stamp_seen(b, every, items, cal)
    for _ in range(5):
        W.school_day(b)
    y = b.rng.random(len(items)) < recall_p(W.calendar(b.day))
    score = y.reshape(n, 20)
    ret = retrieval.reshape(n, 20)
    tested, restudied = score[ret].reshape(n, 10).mean(1), score[~ret].reshape(n, 10).mean(1)
    return {"P9_testing": d_between(tested, restudied),
            "P9_recall_tested": float(tested.mean()), "P9_recall_restudied": float(restudied.mean())}


def p12_design(w):
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    q_cur = min(W.PER_DOMAIN - 1, b.day // W.DAYS_PER_COMP)
    pool = np.arange(W.comp(W.MATHS, 0) * W.ITEMS_PER_COMP, (W.comp(W.MATHS, q_cur) + 1) * W.ITEMS_PER_COMP)
    med = np.median(b.delta_item[pool])
    curated = pool[np.argsort(np.abs(b.delta_item[pool] - med))[:60]]

    def run(item_for):
        rows = []
        for s in range(20):
            item = item_for(s)
            k = item // W.ITEMS_PER_COMP
            tau = W.effort(b, every, W.MATHS)
            eta = W.item_eta(b, W.ability(b.theta[every, k]), item) + b.idio[every, item] + W.ZETA * tau
            y = b.rng.random(W.N_LEARNERS) < 1 / (1 + np.exp(-eta))
            rows.append((every, item, y.astype(float)))
        i = np.concatenate([r[0] for r in rows]); it = np.concatenate([r[1] for r in rows]); y = np.concatenate([r[2] for r in rows])
        a, c = np.zeros(W.N_LEARNERS), np.zeros(it.max() + 1)
        mu = y.mean()
        for _ in range(30):
            a = np.bincount(i, weights=y - mu - c[it], minlength=W.N_LEARNERS) / np.bincount(i, minlength=W.N_LEARNERS)
            n_it = np.bincount(it, minlength=len(c))
            c = np.where(n_it > 0, np.bincount(it, weights=y - mu - a[i], minlength=len(c)) / np.maximum(n_it, 1), 0)
        return float(a[i].var() / y.var()), float(c[it].var() / y.var())

    quiz_items = {cl: b.rng.choice(curated, 20, replace=False) for cl in np.unique(b.cls)}
    quiz = run(lambda s: np.array([quiz_items[c][s] for c in b.cls]))
    selfpaced = run(lambda s: b.rng.choice(np.arange(W.comp(W.MATHS, 0) * W.ITEMS_PER_COMP, W.comp(W.MATHS, 7) * W.ITEMS_PER_COMP + W.ITEMS_PER_COMP), W.N_LEARNERS))
    return {"P12_quiz_learner": quiz[0], "P12_quiz_item": quiz[1], "P12_self_learner": selfpaced[0], "P12_self_item": selfpaced[1]}


SEALED = _SB.SEALED  # a check on a held-out band this checkout does not hold: no verdict (D0068)


def inside(key, val):
    import targets as T  # imported here: targets reads BANDS from this module
    cur = T.current()
    if key not in cur and not _SB.available() and _SB.held_out(key):
        return SEALED
    lo, hi = cur[key]
    return bool(lo <= val <= hi)


def _vstr(label, d, n):
    """A verdict line, "LABEL: passed OF n | failed: ...", with SEALED checks counted apart (none: the line as before)."""
    sealed = [k for k, v in d.items() if v is SEALED]
    live = {k: v for k, v in d.items() if v is not SEALED}
    out = f"{label}: {sum(bool(v) for v in live.values())} OF {n - len(sealed)}"
    if not all(live.values()):
        out += " | failed: " + ", ".join(k for k, v in live.items() if not v)
    return out + (" | sealed: " + ", ".join(sealed) if sealed else "")


def _all(vs):
    """all() over checks, SEALED if any is (a held-out band absent, D0068)."""
    vs = list(vs)
    return SEALED if any(v is SEALED for v in vs) else all(vs)


def _pf(v, yes="pass", no="fail", sealed="sealed"):
    return sealed if v is SEALED else yes if v else no


def v8e4_stats(w, v8, pre, post, post_verbal, seed):
    """v8e4 (PREREGISTRATION, "v8e4: registration"). Counted: V8E4_CH2 (b_V - b_S on weekly optional-practice choice) and
    V8E4_PF2 (value's direct path to the post-test). Report-only (design mismatch): CH1, PE1, PE2. Reported: PF1, PF3,
    PF2 with latent level as the control, the L2 checks. Computed for every run, base included (the null). Readouts value
    alpha .80, self-concept alpha .85 at the start of year 2, own harness stream seed + 7791; year-2 maths."""
    rng = np.random.default_rng(seed + 7791)
    z = lambda x: (x - x.mean()) / (x.std() + 1e-12)
    vr, sr = z(readout(v8["value_y2"], 0.80, rng)), z(readout(v8["beta_y2"], 0.85, rng))
    zp = z(pre)

    def ols(y, *xs):
        X = np.column_stack([np.ones(len(y))] + [z(x) for x in xs])
        return np.linalg.lstsq(X, z(y), rcond=None)[0][1:]
    n, nw = w.opt_wk.shape
    yw = (w.opt_wk > 0).ravel()  # learner-weeks: any optional maths attempt that week
    rep_ = lambda x: np.repeat(x, nw)
    b_ch = fit_logistic(np.column_stack([rep_(vr), rep_(sr), rep_(zp)]), yw.astype(float), np.zeros(len(yw)))[1:]
    pd_ = w.prac_day.ravel()  # learner-days with maths practice
    yq = w.quit_day.ravel()[pd_].astype(float)
    nd = w.prac_day.shape[1]
    sel = lambda x: np.repeat(x, nd)[pd_]
    b_pe1 = fit_logistic(np.column_stack([sel(vr), sel(zp)]), yq, np.zeros(len(yq)))[1]
    b_pe2 = fit_logistic(np.column_stack([sel(sr), sel(zp)]), yq, np.zeros(len(yq)))[1]
    pf = ols(post, sr, vr, pre)
    pf_lat = ols(post, sr, vr, v8["level_y2"])
    m = 0.3 + 0.7 / (1 + np.exp(-2 * z(v8["level_y2"])))  # monitoring accuracy (judged), at the start of year 2
    return {"V8E4_CH2_choice_contrast": float(b_ch[0] - b_ch[1]), "V8E4_PF2_value_direct": float(pf[1]),
            "V8E4_CH1_value_choice_or": float(np.exp(b_ch[0])), "V8E4_CH1_sc_choice_or": float(np.exp(b_ch[1])),
            "V8E4_PE1_value_quit_or": float(np.exp(b_pe1)), "V8E4_PE2_sc_quit_or": float(np.exp(b_pe2)),
            "V8E4_PF1_sc_direct": float(pf[0]), "V8E4_PF3_contrast": float(pf[0] - pf[1]),
            "V8E4_PF2_latent_level_control": float(pf_lat[1]),
            "V8E4_r_monitoring_post": corr(m, post),
            "V8E4_r_gain_maths_verbal": corr(post - pre, post_verbal - v8["verbal_pre"]),
            "V8E4_optional_week_share": float(yw.mean()), "V8E4_quit_day_share": float(yq.mean())}


VS6_DAYS = (0, 85, 170, 255, 340)


def v8f_stats(w, post, seed):
    """v8f r4 calibration rows (stub amendment 2; K42): TE1 r(test-effort readout, score) and TE3 the score on the
    test-effort readout given the self-concept readout, at the year-end sitting. The motive is the model's own (b_V z(value)
    + b_I m under V8F; b_V z(value) otherwise); readouts alpha .80 / .85, stream seed + 7793."""
    M = W.MATHS
    zv = (w.value[:, M] - w.value[:, M].mean()) / w.value[:, M].std()
    mot = W.V8F_BV * zv + W.V8F_BI * w.f_m if W.V8F else W.V8E2_BV * zv
    rng = np.random.default_rng(seed + 7793)
    ter, scr = readout(mot, 0.80, rng), readout(w.beta[:, M].copy(), 0.85, rng)
    s = lambda x: (x - x.mean()) / x.std()
    X = np.column_stack([np.ones(len(post)), s(ter), s(scr)])
    return {"V8F_TE1_r_effort_score": corr(ter, post), "V8F_TE3_effort_given_sc": float(np.linalg.lstsq(X, s(post), rcond=None)[0][1])}


def v8e6_stats(v8, pre, seed):
    """v8e6 (stub reviews/2026-11-01-v8e6-counted-tests-stub.md, committed alone). VS6: within-person carry-over of
    latent maths value at a 17-week lag under a random intercept + AR(1), from first differences (phi = 1 + 2 r_D, r_D the
    lag-1 correlation of successive differences; stub amendment 1). Also ach -> value with general
    ability controlled (readout of b, alpha .85, stream seed + 7792), the row's design-matched form (Garon-Carrier 2016;
    PREREGISTRATION "Harness correction: ach -> value controls general ability"). Exploration must stub this function."""
    V = np.array(v8["vs6"])[1:]  # waves 85-340 (v8f stub: wave 0 is the build draw)
    D = np.diff(V, axis=0)  # first differences remove the random intercept (v8e6 stub amendment 1)
    D = D - D.mean(1, keepdims=True)
    num = np.mean([np.mean(D[t] * D[t + 1]) for t in range(len(D) - 1)])
    phi = 1 + 2 * num / np.mean(D ** 2)  # lag-1 r of differences = -(1 - phi) / 2 under RI + AR(1)
    rng = np.random.default_rng(seed + 7792)
    s = lambda x: (x - x.mean()) / x.std()
    Xr = np.column_stack([np.ones(len(pre)), s(v8["value_y2"]), s(pre), s(readout(v8["b"], 0.85, rng))])
    ab = float(np.linalg.lstsq(Xr, s(v8["value_end"]), rcond=None)[0][2])
    Bt = np.array(v8["vs6_beta"])[1:]
    cv, cb = V - V.mean(0), Bt - Bt.mean(0)  # each learner's four-wave mean removed
    ey4 = float(np.corrcoef(cv.ravel(), cb.ravel())[0, 1])  # within-person occasion r(beta, value) (v8f, K39 EY4)
    return {"V8E6_VS6_within_ar": float(phi), "V8E_ach_to_value_ab": ab, "V8F_EY4_within_r": ey4}


def v8e5_stats(w, v8, pre, post, seed):
    """v8e5 counted tests (stub, reviews/2026-11-01-v8e5-counted-tests-stub.md; in an earlier commit). Readouts as v8e4 (value
    alpha .80, then self-concept alpha .85, stream seed + 7791, start of year 2), so they equal v8e4's. EV1: zero-order
    r(S, v). CC2 / CC3: b_V, b_S in the learner-level logit P(opts in) ~ z(v) + z(S) + z(pre), opts in = any optional
    maths attempt in >= 50% of year-2 weeks; a seed whose opt-in share is outside .05-.95 reports NaN (counts as wrong
    sign). Amendment 1: CC2/CC3 report-only, with single-belief ORs (HSLS's form); VP3/VP3b (calibration): beta of one
    belief on z(log(1 + year-2 optional maths attempts)) given z(pre). Computed for every run. Exploration must stub
    this function."""
    rng = np.random.default_rng(seed + 7791)
    z = lambda x: (x - x.mean()) / (x.std() + 1e-12)
    vr, sr = z(readout(v8["value_y2"], 0.80, rng)), z(readout(v8["beta_y2"], 0.85, rng))
    er = z(readout(v8["effort_y2"], 0.80, rng))  # drawn after vr, sr: their values are unchanged
    X = np.column_stack([np.ones(len(er)), vr, sr])
    eff_v = float(np.linalg.lstsq(X, er, rcond=None)[0][1])  # Guo 2016's effort on value given SC (calibration, review B2)
    opt_in = ((w.opt_wk > 0).mean(1) >= 0.5).astype(float)
    share = float(opt_in.mean())
    ok = 0.05 <= share <= 0.95
    lg = lambda *xs: fit_logistic(np.column_stack(xs), opt_in, np.zeros(len(opt_in)))[1:] if ok else np.full(len(xs), np.nan)
    b, bv1, bs1 = lg(vr, sr, z(pre)), lg(vr, z(pre)), lg(sr, z(pre))
    vol = z(np.log1p(w.opt_n[:, W.MATHS]))

    def beta1(x):  # standardised OLS beta of one belief on volume, given pre (PISA's form; amendment 1)
        X = np.column_stack([np.ones(len(x)), x, z(pre)])
        return float(np.linalg.lstsq(X, vol, rcond=None)[0][1])
    return {"V8E5_EV1_sc_value_r": corr(sr, vr), "V8E5_CC2_value_choice_sign": float(np.exp(b[0])),
            "V8E5_CC3_sc_choice_sign": float(np.exp(b[1])), "V8E5_opt_in_share": share,
            "V8E5_CC2_value_or_single": float(np.exp(bv1[0])), "V8E5_CC3_sc_or_single": float(np.exp(bs1[0])),
            "V8E5_VP3_value_volume_b": beta1(vr), "V8E5_VP3b_sc_volume_b": beta1(sr),
            "V8E5_r_volume_pi": corr(vol, w.pi), "V8E5_HT1_volume_post_r": corr(vol, post),
            "V8E5_effort_on_value_given_sc": eff_v}


def v8e2_stats(w, v8, lg, pre, post, seed):
    """v8e2 (PREREGISTRATION, "v8e2: registration"). Nothing here is counted. EVC1-EVC5 are construction checks of the
    EVT wiring (reported for every run, base included, as the null); the rest are reported. Readouts value alpha .80,
    self-concept alpha .85, on the harness stream seed + 7790; year-2 maths behaviour; standardised OLS coefficients."""
    rng = np.random.default_rng(seed + 7790)
    M, cls = W.MATHS, v8["cls"]
    s = lambda x: (x - x.mean()) / (x.std() + 1e-12)

    def coef(y, *xs):
        X = np.column_stack([np.ones(len(y))] + [s(x) for x in xs])
        return np.linalg.lstsq(X, s(y), rcond=None)[0][1:]
    cm = lambda x: (np.bincount(cls, weights=x) / np.bincount(cls))[cls]
    val, sc = readout(v8["value_y2"], 0.80, rng), readout(v8["beta_y2"], 0.85, rng)
    m = (lg["day"] >= W.SUMMER_AT) & (lg["domain"] == M)
    i = lg["learner"][m].astype(int)
    n_att = np.maximum(np.bincount(i, minlength=W.N_LEARNERS), 1)
    dis = np.bincount(i, weights=lg["guess"][m] & (lg["behav"][m] == 0), minlength=W.N_LEARNERS) / n_att
    rapid = w.rapid_d[:, M] / n_att
    opt = np.log1p(w.opt_n[:, M])
    quit = (w.quit_days[:, M] - v8["quit_y1"]) / np.maximum(w.prac_days[:, M] - v8["prac_y1"], 1)
    b_opt = coef(opt, val, pre, sc)
    hv, hb = v8["value_y2"] / v8["value_y2"].std(), v8["beta_y2"] / v8["beta_y2"].std()
    mot = W.V8E2_BV * hv if W.V8E2 else 0.5 * v8["value_y2"]
    et = mot + 0.4 * w.pi + w.incentive[cls]  # test-sitting effort, learner level
    zp = s(pre)
    bf = np.linalg.lstsq(np.column_stack([np.ones(len(pre)), zp, cm(zp)]), s(sc), rcond=None)[0][1:]
    return {"V8E2_EVC1_value_optional": float(b_opt[0]), "V8E2_EVC2_choice_contrast": float(b_opt[0] - b_opt[2]),
            "V8E2_EVC3_value_quit": float(coef(quit, val, pre, sc)[0]),
            "V8E2_EVC4_value_disengaged": float(coef(dis, val, pre, sc)[0]),
            "V8E2_EVC5_sc_rapid": float(coef(rapid, sc, pre, val)[0]),
            "V8E2_r_sc_pre": corr(sc, pre), "V8E2_r_sc_pre_within": corr(sc - cm(sc), pre - cm(pre)),
            "V8E2_bf1_ctx": float(bf[1]), "V8E2_bf2_ratio": float(bf[1] / bf[0]),
            "V8E2_r_testeffort_value": corr(et, hv), "V8E2_r_testeffort_beta": corr(et, hb),
            "V8E2_sc_to_post_given_pre_effort": float(coef(post, sc, pre, et)[0]),
            "V8E2_sd_beta": float(w.beta[:, list(W.TAUGHT)].std()), "V8E2_disengaged_share": float(dis.mean()),
            "V8E2_rapid_share": float(rapid.mean()), "V8E2_optional_mean": float(w.opt_n[:, M].mean()),
            **({"V8E2_kb_r_sc_mean_logit_e": corr(sc, w.v8e2_le[:, M] / np.maximum(w.v8e2_le_n[:, M], 1)),
                "V8E2_sd_value": float(v8["value_y2"].std())} if W.V8E2 else {})}


def v8e_stats(v8, pre, post, start_full):
    """v8e (PREREGISTRATION, "v8e: sources of value — registration"). V8E_C2_class_support is counted (C2: class-mean
    perceived support after week 1 -> class-mean change in maths value over year 1, given its day-0 class mean;
    Lazarides et al. 2019, between level). The rest is reported: K25/K22 statistics at the start of year 2 (pre-test),
    over year 2, and the inputs' class shares. Readout error on its own stream; no world stream is drawn."""
    rng = np.random.default_rng(6262)
    cls = v8["cls"]
    cnt = np.bincount(cls)
    cm = lambda x: np.bincount(cls, weights=x, minlength=len(cnt)) / cnt
    within = lambda x: x - cm(x)[cls]
    icc = lambda x: float(cm(x)[cls].var() / x.var())
    s = lambda x: (x - x.mean()) / x.std()

    def coef(y, *xs):
        X = np.column_stack([np.ones(len(y))] + [s(x) for x in xs])
        return np.linalg.lstsq(X, s(y), rcond=None)[0][1:]

    v0, v1, p1 = cm(v8["value_day0"]), cm(v8["value_y1"]), cm(v8["P_week1"])
    r = {"V8E_C2_class_support": float(coef(v1 - v0, p1, v0)[0]),
         "V8E_C2_ach_controlled": float(coef(v1 - v0, p1, v0, cm(start_full))[0])}
    val, bet, eff, P = v8["value_y2"], v8["beta_y2"], v8["effort_y2"], v8["P_y2"]
    rv = readout(val, 0.80, rng)
    r.update({"V8E_r_value_pre": corr(rv, pre), "V8E_r_value_pre_within": corr(within(rv), within(pre)),
              "V8E_r_beta_pre": corr(bet, pre), "V8E_r_beta_pre_noisy": corr(readout(bet, 0.80, rng), pre),
              "V8E_r_effort_pre": corr(readout(eff, 0.80, rng), pre),
              "V8E_r_value_post": corr(readout(v8["value_end"], 0.80, rng), post),
              "V8E_value_to_ach": float(coef(post, pre, val)[1]),
              "V8E_ach_to_value": float(coef(v8["value_end"], val, pre)[1]),
              "V8E_stab_value": corr(v8["value_y1"], v8["value_end"]),
              "V8E_r_P_value_within_a70": corr(within(readout(P, 0.90, rng)), within(readout(val, 0.70, rng))),
              "V8E_r_P_value": corr(P, val), "V8E_r_P_pre": corr(P, pre), "V8E_r_value_beta": corr(val, bet),
              "V8E_icc_P_day0": icc(v8["P_day0"]), "V8E_icc_P_y1": icc(v8["P_y1"]), "V8E_icc_P_y2": icc(P),
              "V8E_icc_value": icc(val), "V8E_value_mean": float(val.mean()), "V8E_value_sd": float(val.std())})
    # value-harness (_gc4 is the key V8E_r_value_pre is scored on): the value readout scored at
    # its expected value, sqrt(rel) x r(latent value, .), which removes the single readout draw (harness noise, no
    # source needed); _gc4 reads it at Garon-Carrier 2016 Grade 4's instruments (value alpha .78, test alpha .81, against
    # the model pre-test's .855; traces/value_pre_harness.md §2-3), the source-description band's source. No
    # random draw: every other key, and every stream, is unchanged.
    rl = corr(val, pre)
    r.update({"V8E_r_value_pre_exp": float(np.sqrt(0.80) * rl),
              "V8E_r_value_pre_gc4": float(np.sqrt(0.78) * np.sqrt(0.81 / 0.855) * rl),
              "V8E_r_value_post_exp": float(np.sqrt(0.80) * corr(v8["value_end"], post))})
    return r


def v8_lag_ratios(v8, pre, post):
    """V8_lag_Q and V8_lag_Q_end (value-achievement's R1, value as a year-long average of competence information, from
    a design note on value's form).
    Q = r(value at the end of year 2, pre) / r(value at the start of year 2, pre): value against the year-old pre-test
    over value at the time of that test. Q_end = r(value_end, pre) / r(value_end, post): the end value's lag profile
    over a year. Latent maths value (a readout's reliability cancels in each ratio), the observed pre and post tests.
    Predicted: the base form Q about .89; R1 .92-1.00 and a flat profile; an age-graded weight about 1.05. NaN if a
    denominator is 0 (or NaN, as on empty input)."""
    nan = float("nan")
    r1, r0, rp = corr(v8["value_end"], pre), corr(v8["value_y2"], pre), corr(v8["value_end"], post)
    return {"V8_lag_Q": float(r1 / r0) if abs(r0) > 1e-12 else nan,
            "V8_lag_Q_end": float(r1 / rp) if abs(rp) > 1e-12 else nan,
            **v8_lag_angle(r1, r0)}


V8_LAG_CUT = -0.75 * np.pi  # the angle's cut: the ray r1 = r0 < 0, opposite the predicted Q near 1 (angle near pi / 4)


def v8_lag_angle(r1, r0):
    """V8_lag_Q without its pole (D0053). V8_lag_Q = r1 / r0 runs to infinity where r0, value's correlation with the pre-test
    at the start of year 2, nears 0, as it does where value carries little competence information; over the search's
    designs that made it the most heavy-tailed statistic and no emulator could fit it. The angle atan2(r1, r0), wrapped to
    [V8_LAG_CUT, V8_LAG_CUT + 2 pi) as D0041's angles are, is continuous through r0 = 0, and tan of it is r1 / r0 wherever
    r0 > 0, so a ratio band (q1, q2) on a positive r0 is the band (atan q1, atan q2) on the angle. r1 and r0 are kept as
    keys. NaN where either is NaN (empty input). Draws nothing."""
    ok = np.isfinite(r1) and np.isfinite(r0)
    ang = float((np.arctan2(r1, r0) - V8_LAG_CUT) % (2 * np.pi) + V8_LAG_CUT) if ok else float("nan")
    return {"V8_lag_Q_angle": ang, "V8_lag_r1": float(r1), "V8_lag_r0": float(r0)}


def score(r):
    checks = {
        "P1": inside("P1_share", r["P1_share"]) and inside("P1_gain", r["P1_gain"]),
        "P2": inside("P2_achievement", r["P2_achievement"]) and inside("P2_self_concept", r["P2_self_concept"]),
        "P3": inside("P3_d10", r["P3_d10"]),
        "P4": inside("P4_novice", r["P4_novice"]) and inside("P4_expert", r["P4_expert"]),
        "P5": inside("P5_rich_pt", r["P5_rich_pt"]) and inside("P5_item_repeat", r["P5_item_repeat"]),
        "P6": inside("P6_support", r["P6_support"]),
        "P7": inside("P7_item_ratio", r["P7_item_ratio"]) and inside("P7_level_ratio", r["P7_level_ratio"]),
        "P8": inside("P8_pre_post", r["P8_pre_post"]) and inside("P8_pre_gain", r["P8_pre_gain"]),
        "P9": inside("P9_testing", r["P9_testing"]),
        "P10": inside("P10_spurt", r["P10_spurt"]) and inside("P10_var_ratio", r["P10_var_ratio"]),
        "P11": (np.sign(r["P11_between"]) != np.sign(r["P11_within"])) or abs(r["P11_ratio"]) >= 3,
        "P12": (r["P12_quiz_learner"] > r["P12_quiz_item"]) and (r["P12_self_item"] > r["P12_self_learner"]),
    }
    sealed = [p for p in checks if checks[p] is SEALED]  # held-out bands absent: no verdict (D0068)
    emergent = [p for p in checks if p not in BUILT_IN and p not in sealed]
    passed = [p for p in emergent if checks[p]]
    verdict = f"REPRODUCES {len(passed)} OF {len(emergent)} EMERGENT PATTERNS" + (f" ({len(sealed)} SEALED)" if sealed else "")
    failed = [p for p in emergent if not checks[p]]
    plumbing = "PLUMBING OK" if all(checks[p] for p in BUILT_IN) else "PLUMBING FAILED"
    return checks, verdict, failed, plumbing


def summer_loss(before, after):
    """P13_summer_loss: the fall in the cohort's mean from the spring sitting to the autumn one, in SDs (n - 1) of the spring one."""
    return float((before.mean() - after.mean()) / before.std(ddof=1))


def self_concept_r(beta):
    """P2_self_concept: the correlation across learners of maths and verbal self-concept (learners x domains)."""
    return corr(beta[:, W.MATHS], beta[:, W.VERBAL])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    t0 = time.time()
    w = W.build(args.seed)
    # ae-* rivals: each weekly update of the main world records its engagement beside the states it is set
    # from (ae_week_stats). A wrapper that reads only, on the main world only; restored after the year.
    ae_rec, _wb = [], W.weekly_belonging
    bz_rec = []  # #422: (day, class-relative maths standing z) at each weekly update of the main world

    def _wb_rec(world, *a, **kw):
        if world is not w:
            return _wb(world, *a, **kw)
        T = list(W.TAUGHT)
        g = world.goal_trait + world.goal_state
        pre = {"gm": g[:, T, W.MAP].mean(1), "gp": g[:, T, W.PAP].mean(1), "val": world.value[:, T].mean(1),
               "be": world.beta[:, T].mean(1), "bel": W.bel_logit(world)[:, T].mean(1), "ts": world.tsup.copy()}
        bz_rec.append((world.day, np.asarray(a[0] if a else kw["z"])[:, W.MATHS].copy()))  # #422
        res = _wb(world, *a, **kw)
        pre["ae"] = world.ae.copy()
        ae_rec.append(pre)
        return res
    W.weekly_belonging = _wb_rec
    r = {}
    sig = {}
    start_full = W.test_score(W.branch(w), W.MATHS, form=7101, upto=7)  # signature: growth vs start (v7a)
    st3 = {}
    if HARNESS_ST3:
        st3["X1"] = W.test_score(W.branch(w), W.MATHS, form=ST3_FORMS[0], upto=7)
        st3["T1"] = w.theta[:, W.comp(W.MATHS, 0):W.comp(W.MATHS, 0) + W.PER_DOMAIN].mean(1)
    v8 = {"cls": w.cls.copy(), "value_day0": w.value[:, W.MATHS].copy(), "P_day0": W.perceived_support(w).copy()}
    kp_term = []
    v8["b"], v8["vs6"], v8["vs6_beta"] = w.b.copy(), [], []
    # SU5 / DF1 (out/audit/memory.md sections 7, 9, 10; report-only until M1F is registered): latent maths level and
    # form 1301 at day 0, read on a branch so the run's draws are unchanged.
    # True scores follow K15's definition: each learner's expected score on form 1301 over the components taught by the
    # summer (mean of SU_R sittings on branches), at day 0 too (corrected 4 Nov, traces/summer_use_measure.py: the
    # mean theta over all 8 components gave SU5 -.94 where the expected score gives -.60). Theta versions are kept.
    mcomp = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
    su_upto = min(W.PER_DOMAIN - 1, W.SUMMER_AT // W.DAYS_PER_COMP)

    def escore(world):
        # Sitting r draws from its own stream [seed, 9950, r] at every time point: the noise averages over SU_R sittings
        # and is common to the before and after scores, so it cancels in each learner's change. (A plain branch copies
        # the run's stream, which made every sitting identical: fixed 4 Nov before any use of the keys.)
        out = []
        for rr in range(SU_R):
            bw = W.branch(world)
            bw.rng = np.random.default_rng([int(w.seed), 9950, rr])
            out.append(W.test_score(bw, W.MATHS, form=1301, upto=su_upto))
        return np.mean(out, axis=0)

    su5 = {"T0": w.theta[:, mcomp].mean(1).copy(), "X0": W.test_score(W.branch(w), W.MATHS, form=1301, upto=su_upto),
           "E0": escore(w)}
    if HARNESS_SUFIX:
        su5["TH0"] = w.theta[:, mcomp].copy()
    for day in range(W.SCHOOL_DAYS):
        if day in VS6_DAYS:  # VS6 / EY4 waves (17-week spacing), before the day's events; no draw
            v8["vs6"].append(w.value[:, W.MATHS].copy())
            v8["vs6_beta"].append(w.beta[:, W.MATHS].copy())
        if day == 5:  # after the first weekly update
            v8["P_week1"] = W.perceived_support(w).copy()
        if day in KP_TERM_END:  # before that day's events, the next lesson and (day 180) the summer break
            kp_term.append(kp_term_end(w, KP_TERM_END[day]))
        if day == 300:
            b = W.branch(w)
            first = W.test_score(b, W.MATHS, form=7102)
            for _ in range(2):
                W.school_day(b)
            sig["SIG_retest_r"] = corr(first, W.test_score(b, W.MATHS, form=7102))
        if day == W.SUMMER_AT:
            bel_y1 = W.belonging(w)[:, W.MATHS].copy()  # #422: end of year 1, before the break
            # The same test form before and after the break: a change of form moves the mean by itself
            # (von Hippel & Hamrock 2019), which v4's first run showed (harness fix, see README).
            v8.update(value_y1=w.value[:, W.MATHS].copy(), P_y1=W.perceived_support(w).copy())
            # The spring sitting is the last school day before the break, so its occasion draw is that day's
            # (with OCC_SD on, the two sittings are different occasions, as in the sources).
            before = W.test_score(w, W.MATHS, form=1301, occ_cal=W.calendar(day - 1))
            ach_y1 = before  # #422: year-1 maths, the spring sitting
            th_b, floor_b = w.theta[:, mcomp].copy(), np.maximum(w.theta0, W.FLOOR_FRAC * w.peak)[:, mcomp]
            e1 = escore(w)
            if HARNESS_A3:
                before_t = W.test_score(_own_stream(w, args.seed, 0), W.MATHS, form=1301, upto=taught_upto(day),
                                        occ_cal=W.calendar(day - 1))
            W.decay_to(w, W.calendar(day))  # the summer break
            after = W.test_score(w, W.MATHS, form=1301)
            if HARNESS_A3:
                after_t = W.test_score(_own_stream(w, args.seed, 1), W.MATHS, form=1301, upto=taught_upto(day))
                r["P13_summer_loss_taught"] = summer_loss(before_t, after_t)
            r["P13_summer_loss"] = summer_loss(before, after)
            th_a = w.theta[:, mcomp]
            t1, t2 = th_b.mean(1), th_a.mean(1)
            e2 = escore(w)
            r["SU5_true_r"] = corr(e1 - su5["E0"], e2 - e1)  # -.65 to -.20 (expected score, K15)
            r["SU5_theta_r"] = corr(t1 - su5["T0"], t2 - t1)  # report-only (mean theta, all 8 components)
            r["SU5_obs_r"] = corr(before - su5["X0"], after - before)  # report-only (blind review)
            r["SU5_obs_more_negative"] = bool(r["SU5_obs_r"] < r["SU5_true_r"])  # guard
            if HARNESS_SUFIX:
                r["SU_year_gain_sd_ratio_logit"] = su_ratio(su_level(su5["TH0"], SU_TAUGHT), su_level(th_b, SU_TAUGHT))
                su5["TH_fall"] = th_a.copy()
            over = th_b > floor_b
            num = np.where(over, th_a - floor_b, 0).sum(1)
            den = np.where(over, th_b - floor_b, 0).sum(1)
            ok = den > 0
            r["DF1_above_floor_r"] = corr((num[ok] / den[ok]), su5["T0"][ok])  # report-only (section 9)
            r["DF1_share_r"] = corr(th_a.sum(1) / th_b.sum(1), su5["T0"])
            third = np.digitize(su5["T0"], np.quantile(su5["T0"], [1 / 3, 2 / 3]))
            r["DF1_loss_by_third"] = [float((t1 - t2)[third == j].mean()) for j in range(3)]
            # K15's summer spread patterns (report-only; K15 "Patterns a simulator can be checked against"), on the
            # latent level. Pure decay cannot give SU2 > 0: no learner's level rises over a break with no use.
            for tag, (l0, l1, l2) in (("", (su5["E0"], e1, e2)), ("_theta", (su5["T0"], t1, t2))):
                sd_b, dy, ds = l1.std(ddof=1), l1 - l0, l2 - l1
                r["P13r_loss_over_gain" + tag] = float(-ds.mean() / dy.mean())  # .05-.35
                r["SU1_sd_change_ratio" + tag] = float(ds.std(ddof=1) / sd_b)  # .20-.35
                r["SU2_share_rising" + tag] = float((ds > 0).mean())  # .10-.30
                r["SU3_monthly_sd_ratio" + tag] = float((ds.std(ddof=1) / (W.SUMMER_DAYS / 30.4)) / (dy.std(ddof=1) / 9.0))  # 1.5-2.5
                r["SU4_home_r2" + tag] = corr(ds, w.h) ** 2  # guard, <= .10 (K15)
                r["SU_year_gain_sd_ratio" + tag] = float(dy.std(ddof=1) / sd_b)  # sources (NWEA) .39-.46
            if HARNESS_SU4R:
                tq = list(range(W.SUMMER_AT // W.DAYS_PER_COMP))  # components taught before the summer
                r["SU4_home_r_logit"] = corr(W.ability(th_a[:, tq]).mean(1) - W.ability(th_b[:, tq]).mean(1), w.h)
                r["SU4_home_r_escore"] = corr(e2 - e1, w.h)
            if W.SUMMER_USE:
                r["SU_share_no_use"] = float((w.su_n == 0).mean())
                r["SU_mean_uses"] = float(w.su_n.mean())
            if HARNESS_ST3:
                st3["X2"] = W.test_score(W.branch(w), W.MATHS, form=ST3_FORMS[1], upto=7)
                st3["T2"] = w.theta[:, W.comp(W.MATHS, 0):W.comp(W.MATHS, 0) + W.PER_DOMAIN].mean(1)
            pre_maths = W.test_score(w, W.MATHS)
            if HARNESS_P8REL:
                sig["P8_rel_pre"] = parallel_rel(w, args.seed, 0)
            if HARNESS_OCCRT:
                sig.update(occ_retest(w, args.seed))
            goals_y2 = W.goals(w, np.arange(W.N_LEARNERS), W.MATHS).copy()
            v8.update(quit_y1=w.quit_days[:, W.MATHS].copy(), prac_y1=w.prac_days[:, W.MATHS].copy(),
                      value_y2=w.value[:, W.MATHS].copy(), beta_y2=w.beta[:, W.MATHS].copy(),
                      P_y2=W.perceived_support(w).copy(),
                      effort_y2=W.effort(W.branch(w), np.arange(W.N_LEARNERS), W.MATHS),
                      level_y2=w.theta[:, W.comp(W.MATHS, 0):W.comp(W.MATHS, 0) + W.PER_DOMAIN].mean(1),
                      verbal_pre=W.test_score(W.branch(w), W.VERBAL))  # a branch: the main stream is untouched
            # A new statistic (from a blind derivation of the source's estimand): no key computed the cross-domain
            # correlation of value, which Goetz et al. (2007) measure (maths with the language of instruction, latent).
            # Day 0 sets it to VALUE_SD_G^2 / (VALUE_SD_G^2 + VALUE_SD_D^2); under V8E2 the weekly update moves it. Read
            # beside value_y2.
            r["V8_value_r_cross_y2"] = corr(w.value[:, W.MATHS], w.value[:, W.VERBAL])
            r.update(p3_far_transfer(w))
        if day == 220:
            r.update(kp_before(w))
        if day == 200:
            r.update(w1_belonging_intervention(w))
            r.update(at5_mindset(w))
        if day == 270:
            r.update(p4_assistance(w))
        if day == 70 and len(w.weekly_ae) > 1:  # week 15, 13 weeks after P_week1 (week 2); no draw
            r.update(v8_support_stability(v8["P_week1"], W.perceived_support(w), w.weekly_ae[1][0]))
        if day == 300:
            r.update(z1_ai_arms(w))
            if HARNESS_1104:  # report-only: Z1 with the source's answer tool (K36 3.2); own branch, after the registered keys
                r.update(z1_gptbase(w))
                for sh in Z1_SHIFTS:  # and at the source's task difficulty (J3 5.6: control practice .284)
                    r.update(z1_src(w, sh))
        if day == 300:
            r.update(n2_board(w, pre_maths))
            r.update(ld_practice(w))
            r.update(ld_paired(w))
            r.update(le_transfer(w))
            r.update(tf_tg(w))
            r.update(il_interleaving(w))
            r.update(ps_skill_builder(w))
            r.update(ps4_helpless(w))
            r.update(rf1_refutation(w))
            r.update(hc1_hypercorrection(w))
            r.update(sp1_spacing(w))
        if day == 330:
            r.update(n1_tipping(w))
            r.update(m1_m2_discussion(w))
            r.update(m3_central(w))
            r.update(p9_testing(w))
            r.update(p12_design(w))
        W.school_day(w)
    if HARNESS_ST3:
        r.update(st3_stability(w, st3))
    if HARNESS_STAMINA:
        r.update(stamina_stats(w))
    if HARNESS_SUFIX:  # before the end-of-year sittings (they draw, but do not change theta)
        r["SU_y2_gain_sd_ratio_logit"] = su_ratio(su_level(su5["TH_fall"]), su_level(w.theta[:, mcomp]))
    post_maths, post_verbal = W.test_score(w, W.MATHS), W.test_score(w, W.VERBAL)
    v8["value_end"] = w.value[:, W.MATHS].copy()
    r.update(v8e_stats(v8, pre_maths, post_maths, start_full))
    r.update(v8e2_stats(w, v8, W.logs(w), pre_maths, post_maths, args.seed))
    r.update(v8e4_stats(w, v8, pre_maths, post_maths, post_verbal, args.seed))
    W.weekly_belonging = _wb  # the year is over
    r.update(ae_week_stats(ae_rec))
    r.update(v8e5_stats(w, v8, pre_maths, post_maths, args.seed))
    r.update(v8e6_stats(v8, pre_maths, args.seed))
    r.update(v8f_stats(w, post_maths, args.seed))
    r["P2_achievement"] = corr(post_maths, post_verbal)
    r["P2_self_concept"] = self_concept_r(w.beta)
    r["P8_pre_post"] = corr(pre_maths, post_maths)
    r["P8_pre_gain"] = corr(pre_maths, post_maths - pre_maths)
    r.update(v8_lag_ratios(v8, pre_maths, post_maths))  # value-achievement R1's lag ratios
    if HARNESS_P8REL:  # the scored form of P8 (D0030)
        r["P8_rel_pre"], r["P8_rel_post"] = sig["P8_rel_pre"], parallel_rel(w, args.seed, 1)
        r["P8_pre_post_dis"] = r["P8_pre_post"] / np.sqrt(r["P8_rel_pre"] * r["P8_rel_post"])
    r.update(p5_p6_rich(w))
    lg = W.logs(w)
    r.update(r422_belonging(w.cls, bz_rec, bel_y1, W.belonging(w)[:, W.MATHS], ach_y1, post_maths))
    r.update(r422_rapid(lg))
    r.update(p1_cold_nodes(lg))
    r.update(p5_item_repeat(lg))
    r.update(p7_memory(lg))
    r.update(GC.gap_carry_stats(lg, w, W))  # long-gap accuracy and day-to-day carry (D0072; no draw)
    r.update(p10_chunks(lg, w))
    r.update(p11_between_within(lg))
    r.update(h_ask_route(lg, goals_y2))  # where help requests go (teacher-only), and help by goal
    r.update(t1_transitions(lg, w))
    r.update(c4_misconceptions(lg, w))
    r.update(d1_item_difficulty(lg, w))
    r.update(z3_assistance(lg, post_maths))
    r.update(v5b_patterns(lg, w, pre_maths, post_maths))
    r.update(g1_reported(goals_y2, post_maths))
    r.update(kp_term_pooled(kp_term))
    r.update(m4_help_network(w))
    r.update(m4_nominations(w))
    if W.EXPLAIN_LOG:  # explain-* rivals: the gap map needs the event record, which EXPLAIN_LOG 1 keeps
        r.update(ex_gap_map(getattr(w, "_explain_log", None)))
    r.update(tk_teacher(w))
    r.update(ph_parents(w, pre_maths, post_maths))
    r.update(v5d_end(w, post_maths, lg))
    r.update(la_formats(w))
    r.update(lb_year(w))
    r.update(lb_known(w))
    r.update(lc_levels(lg, w))
    r.update(ps_stop_easy_hard(lg))  # easy-vs-hard stopping odds (error-run-quitting)
    r.update(ps_rel(lg))  # the same at the model-relative cut, forced ends out (D0055; no draw)
    r.update(lf_fluency(lg))
    if HARNESS_IAFM:
        r.update(iafm_stats(lg))
    r.update(v6b_end(w, post_maths))
    r.update(kp_end(w))
    r.update(v7d_end(lg, w))
    r.update(ee_check(w))
    r.update(es1_pairs(w, pre_maths))  # c4e's calibration row, reported in every run
    r.update(pstate_repeat(w))  # PSTATE stub: identical item twice in one sitting (report-only, Genz SD7)
    lo3 = pre_maths <= np.quantile(pre_maths, 1 / 3)
    r["RG1_bottom_share"] = float(w.rapid_n[lo3].sum() / max(w.rapid_n.sum(), 1))
    r["RG_rate"] = float(w.rapid_n.sum() / max(int((lg["day"] >= W.SUMMER_AT).sum()), 1))
    r.update(O.run(w, args.seed))
    b = W.branch(w)
    end_full = W.test_score(b, W.MATHS, form=7101, upto=7)
    sig["SIG_slope_start_r"] = corr(start_full, end_full - start_full)
    sig["SIG_routine"] = float(W.test_score(b, W.MATHS, form=7103, dist=0.0).mean())
    sig["SIG_far"] = float(W.test_score(b, W.MATHS, form=7103, dist=0.9).mean())
    r.update(sig)
    r = {k: (float(v) if isinstance(v, (np.floating, float)) else v) for k, v in r.items()}
    checks, verdict, failed, plumbing = score(r)
    summer = "SUMMER LOSS REPRODUCED" if inside("P13_summer_loss", r["P13_summer_loss"]) else "SUMMER LOSS NOT REPRODUCED"
    v5a = {
        "T1": inside("T1_dip_share", r["T1_dip_share"]),  # its pass share is built in (targets.STAT_IN_DOUBT)
        "C4": inside("C4S_bottom", r["C4S_bottom"]) and inside("C4S_top", r["C4S_top"]) and inside("C4S_gap", r["C4S_gap"]),
        "D1": inside("D1_trap", r["D1_trap"]) and inside("D1_interactivity", r["D1_interactivity"])
              and r["D1_trap"] >= 2 * r["D1_interactivity"],
        "Z1": r["Z1_answer_practice"] > 0 and inside("Z1_answer_test", r["Z1_answer_test" + ("_unit" if HARNESS_1104 else "")])
              and r["Z1_hint_practice"] > r["Z1_answer_practice"]
              and inside("Z1_hint_test", r["Z1_hint_test" + ("_unit" if HARNESS_1104 else "")]),
        "Z3": inside("Z3_increase", r["Z3_increase"]),
    }
    v5b = {
        "G1": _all(inside(k, r[k]) for k in ("G1R_map", "G1R_pap", "G1R_pav")),  # restated 2026-10-31 (G1_* reported)
        "G2": _all(inside(k, r[k]) for k in ("G2_share", "G2_heavy", "G2_partial")),
        "G3": _all(inside(k, r[k]) for k in ("G3_pap", "G3_value")),
        "G4": _all(inside(k, r[k]) for k in ("G4_skip", "G4_wa", "G4_map")),
        "H1": inside("H1_bottom", r["H1_bottom"]) and inside("H1_top", r["H1_top"]) and r["H1_top"] > r["H1_bottom"],
        "S1": inside("S1_harvesters", r["S1_harvesters"]),
    }
    v5c = {
        "M1": r["M1_gain_mid"] > max(r["M1_gain_low"], r["M1_gain_high"])
              and _all(inside(k, r[k]) for k in ("M1_switch_rw", "M1_asymmetry", "M1_neither_gain")),
        "M2": inside("M2_ratio", r["M2_ratio"]),
        "M3": _all(inside(k, r[k]) for k in ("M3_pairs", "M3_wrong_hub", "M3_right_hub")),
        "M4": _all(inside(k, r[k]) for k in ("M4_density", "M4N_isolates", "M4_reciprocity", "M4_downhill")),  # restated D0071 (M4_isolates reported)
        "TK": inside("TK_trap", r["TK_trap"]) and r["TK_other"] < r["TK_trap"],
        "PH": (r["PH_style_intrusive_r"] < 0 if HARNESS_1104 else  # PH style review 2026-11-04 (a calibration check)
               inside("PH_intrusive", r["PH_intrusive"]) and inside("PH_supportive", r["PH_supportive"])),
    }
    v5c_verdict = _vstr("V5C", v5c, 6)
    v5c_verdict += " | re-reported: " + ", ".join(f"{k} {_pf(v5b[k])}" for k in ("G2", "H1", "S1"))
    v5d = {
        "B1": inside("B1_test", r["B1_test"]) and r["B1_map"] > r["B1_test"],
        "B2": r["B2_teacher"] > 0 and r["B2_peer"] > 0 and r["B2_teacher"] >= r["B2_peer"],
        "W1": r["W1_high_aff"] > 0 and r["W1_high_aff"] >= 2 * r["W1_low_aff"] and r["W1_doubters"] > r["W1_confident"],
        "N1": inside("N1_low", r["N1_low"]) and inside("N1_high", r["N1_high"]),
        "N2": inside("N2_overall", r["N2_overall"]) and r["N2_top"] < r["N2_overall"] and inside("N2_bottom", r["N2_bottom"]),
    }
    v5d_verdict = _vstr("V5D", v5d, 5)
    v5d_verdict += " | A1 plumbing " + ("OK" if r["A1_partial"] > 0 else "FAILED")
    v6a = {
        "LA": inside("LA_diff", r["LA_diff"]) and inside("LA_r", r["LA_r"]),
        "LB": inside("LB_ratio_k", r["LB_ratio_k"]),  # restated 2026-10-31 (LB_ratio reported)
        "LC": inside("LC_rho", r["LC_rho_cr_mid"] if HARNESS_1104 else r["LC_rho"]),
        "LD": inside("LD_low", r["LD_low"]) and inside("LD_high", r["LD_high"]),
        "LE": inside("LE_d", r["LE_d"]),
        "LF": inside("LF_rt", r["LF_rt"]),
        "TF": inside("TF_ratio", r["TF_ratio"]),
        "TG": inside("TG_routine", r["TG_routine"]) and inside("TG_ratio", r["TG_ratio"]),
        "IL1": r["IL1_prac_blocked"] > r["IL1_prac_interleaved"] and inside("IL1_d1", r["IL1_d1"]) and r["IL1_d30"] > r["IL1_d1"],
        "IL3": r["IL3_high"] > r["IL3_low"],
    }
    v6a_verdict = _vstr("V6A", v6a, 10)
    v6b = {
        "AT2": inside("AT2_r", r["AT2_r"]),
        "AT3": inside("AT3_quit", r["AT3_quit"]) and inside("AT3_beta", r["AT3_beta"]),
        "AT4": inside("AT4_r", r["AT4_r"]),
        "AT5": inside("AT5_d", r["AT5_d"]) and r["AT5_bottom"] > r["AT5_top"],
        "PS1": inside("PS1_spin", r["PS1_spin"]),
        "PS2": inside("PS2_quit", r["PS2_quit"]) and inside("PS2_share", r["PS2_share"]),
        "PS4": r["PS4_helpless"] < 0 and r["PS4_helpless"] < r["PS4_other"],
    }
    v6b_verdict = _vstr("V6B", v6b, 7)
    v6b_verdict += " | AT1 plumbing " + _pf(inside("AT1_d", r["AT1_d"]), "OK", "FAILED", "SEALED")
    v6c = {
        "KP-a": inside("KPa_diff", r["KPa_diff"]) and inside("KPa_intuitive", r["KPa_intuitive"]),
        "KP-b": inside("KPb_before", r["KPb_before"]) and inside("KPbT_strong", r["KPbT_strong"])  # restated 2026-10-31
                and inside("KPbT_weak_e", r["KPbT_weak_e"]) and inside("KPbT_weak_n", r["KPbT_weak_n"]),
        "KP-c": inside("KPc_l1", r["KPc_l1"]) and inside("KPc_second_ord", r["KPc_second_ord"]),  # restated D0086
        "KP-g": inside("KPg_gap", r["KPg_gap"]),
    }
    v6c_verdict = _vstr("V6C", v6c, 4)
    v6d = {
        "NW-a": inside("NWa_r", r["NWa_r"]),
        "NW-c": inside("NWc_gap_sd", r["NWc_gap_sd"]) and abs(r["NWc_ratio_top"] - 1) < abs(r["NWc_ratio_all"] - 1),
        "NW-h": __import__("consolidate").nwh_check(r),  # corrected rule, one place (PREREGISTRATION "NW-h harness correction")
        "NW-i": inside("NWi_wicked", r["NWi_wicked"]) and r["NWi_structured"] < r["NWi_wicked"],
    }
    v6d_verdict = _vstr("V6D", v6d, 4)
    v7c = {"RF1": inside("RF1_d", r["RF1_d"]), "KP-a": v6c["KP-a"], "KP-b": v6c["KP-b"], "C4": v5a["C4"]}
    v7c_verdict = _vstr("V7C", v7c, 4)
    v7c_verdict += " | HC1 plumbing " + ("OK" if r["HC1_high"] > r["HC1_low"] else "FAILED")
    v7d = {"SL1": inside("SL1_err", r["SL1_err"]),
           "C4t": inside("C4_bottom", r["C4t_bottom"]) and inside("C4_top", r["C4t_top"]) and inside("C4_gap", r["C4t_gap"]),
           "RF1": inside("RF1_d", r["RF1_d"]), "KP-a": v6c["KP-a"]}
    v7d_verdict = _vstr("V7D", v7d, 4)
    v7e = {"C4m": inside("C4_bottom", r["C4m_bottom"]) and inside("C4_top", r["C4m_top"]) and inside("C4_gap", r["C4m_gap"]),
           "RF1": inside("RF1_d", r["RF1_d"]), "SL1": inside("SL1_err", r["SL1_err"])}
    v7e_verdict = _vstr("V7E", v7e, 3)
    v7f = {"SP1": r["SP1_best_gap"] in (5, 10), "P13": inside("P13_summer_loss", r["P13_summer_loss"]), "IL1": v6a["IL1"]}
    v7f_verdict = _vstr("V7F", v7f, 3)
    v7g = {"B2r": r["B2r_teacher"] > 0 and r["B2r_peer"] > 0 and r["B2r_teacher"] >= r["B2r_peer"],
           "NW-a": inside("NWa_r", r["NWa_r"])}
    v7g_verdict = _vstr("V7G", v7g, 2)
    v7h = {"SP1": v7f["SP1"], "IL1": v6a["IL1"], "C4m": v7e["C4m"], "P13": v7f["P13"], "RG1": r["RG1_bottom_share"] >= 0.5}
    v7h_verdict = _vstr("V7H", v7h, 5)
    v7i = {"LD": v6a["LD"], "LE": v6a["LE"], "SP1": v7f["SP1"], "IL1": v6a["IL1"], "P13": v7f["P13"]}
    v7i_verdict = _vstr("V7I", v7i, 5)
    v7j = {"AT2": v6b["AT2"], "AT3": v6b["AT3"], "AT4": v6b["AT4"]}
    v7j_verdict = _vstr("V7J", v7j, 3)
    ee = {"EE1": r["EE1_peak_decile"] <= 2 and r["EE1_top_over_bottom"] <= 1 / 3,
          "EE2": 0.38 <= r["EE2_S_by_third"][1] <= 0.58,
          "EE3": r["EE3_correct"] > r["EE3_popular"] > r["EE3_other"]}
    ee_verdict = _vstr("EE", ee, 3)
    v5b_verdict = _vstr("V5B", v5b, 6)
    v5a_verdict = _vstr("V5A", v5a, 5)
    out = {"version": VERSION, "seed": args.seed, "seconds": round(time.time() - t0), "verdict": verdict, "summer": summer,
           "v5a": v5a_verdict, "v5a_checks": v5a, "v5b": v5b_verdict, "v5b_checks": v5b, "v5c": v5c_verdict, "v5c_checks": v5c, "v5d": v5d_verdict, "v5d_checks": v5d, "v6a": v6a_verdict, "v6a_checks": v6a, "v6b": v6b_verdict, "v6b_checks": v6b, "v6c": v6c_verdict, "v6c_checks": v6c, "v6d": v6d_verdict, "v6d_checks": v6d, "v7c": v7c_verdict, "v7c_checks": v7c, "v7d": v7d_verdict, "v7d_checks": v7d, "v7e": v7e_verdict, "v7e_checks": v7e, "v7f": v7f_verdict, "v7f_checks": v7f, "v7g": v7g_verdict, "v7g_checks": v7g, "v7h": v7h_verdict, "v7h_checks": v7h, "v7i": v7i_verdict, "v7i_checks": v7i, "v7j": v7j_verdict, "v7j_checks": v7j, "ee": ee_verdict, "ee_checks": ee,
           "note_P7b": "target in doubt: see the Corrections section of the pre-registration (not yet published)",
           "failed": failed, "plumbing": plumbing, "checks": checks, "stats": r, "bands": {k: list(v) for k, v in BANDS.items()},
           "attempts": int(len(lg["correct"])), "switches": {"INSTR_2C": W.INSTR_2C, "COMPOSITE_CR": W.COMPOSITE_CR,
                                                              **({"HARNESS_1101": HARNESS_1101} if HARNESS_1101 else {}),
                                                              **({"HARNESS_1101B": HARNESS_1101B} if HARNESS_1101B else {}),
                                                              **({"V8E": W.V8E, "EXT_TRANSIENT": W.EXT_TRANSIENT}
                                                                 if W.V8E or W.EXT_TRANSIENT else {}),
                                                              **({"V8E2": W.V8E2} if W.V8E2 else {}),
                                                              **({"FRAG": W.FRAG, "FRAG_H": W.FRAG_H} if W.FRAG else {}),
                                                              **({"PSTATE": W.PSTATE} if W.PSTATE else {}),
                                                              **({"MISVAR": W.MISVAR} if W.MISVAR else {}),
                                                              **({"GUESS_NO_RETRIEVAL": 1} if W.GUESS_NO_RETRIEVAL else {}),
                                                              **({"V8E4": W.V8E4} if W.V8E4 else {}),
                                                              **({"OBS_2PL": W.OBS_2PL} if W.OBS_2PL else {}),
                                                              **({"COPY_NO_RETRIEVAL": W.COPY_NO_RETRIEVAL}
                                                                 if W.COPY_NO_RETRIEVAL else {})}}
    Path(__file__).with_name("out").mkdir(exist_ok=True)
    Path(__file__).with_name("out").joinpath(f"patterns-{VERSION}-seed{args.seed}.json").write_text(json.dumps(out, indent=1, default=_SB.jsonable))
    print(verdict, "| failed:", ", ".join(failed) or "none", "|", plumbing, "|", summer, "|", v5a_verdict, "|", v5b_verdict, "|", v5c_verdict, "|", v5d_verdict, "|", v6a_verdict, "|", v6b_verdict, "|", v6c_verdict, "|", v6d_verdict, "|", v7c_verdict, "|", v7d_verdict, "|", v7e_verdict, "|", v7f_verdict, "|", v7g_verdict, "|", v7h_verdict, "|", v7i_verdict, "|", v7j_verdict, "|", ee_verdict)
    for k, v in r.items():
        print(f"  {k:22s} {v:.4f}" if isinstance(v, float) else f"  {k:22s} {v}")


W.apply_overrides(globals(), "patterns")  # OVERRIDE="patterns.NAME=value"

if __name__ == "__main__":
    main()
