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

import numpy as np

import open_tasks as O
import world as W

VERSION = "v7i"
BANDS = {  # copied from PREREGISTRATION.md
    "P1_share": (0.85, 1.05), "P1_gain": (0.02, 0.10),
    "P2_achievement": (0.55, 0.80), "P2_self_concept": (-0.05, 0.25),
    "P3_d10": (-0.10, 0.10),
    "P4_novice": (0.20, 0.90), "P4_expert": (-0.80, -0.10),
    "P5_rich_pt": (0.45, 0.85), "P5_item_repeat": (0.02, 0.12),
    "P6_support": (0.20, 1.20),
    "P7_item_ratio": (-np.inf, 0.20), "P7_level_ratio": (0.55, 0.85),
    "P8_pre_post": (0.40, 0.70), "P8_pre_gain": (-0.25, 0.10),
    "P9_testing": (0.20, 0.90),
    "P10_spurt": (0.05, np.inf), "P10_var_ratio": (1.15, np.inf),
    "P13_summer_loss": (0.03, 0.20),
    "T1_dip_share": (0.60, 0.90), "T1_pass_share": (0.70, np.inf),
    "C4_bottom": (0.20, 0.40), "C4_top": (0.50, 0.75), "C4_gap": (0.15, np.inf),
    "D1_trap": (0.10, 0.40), "D1_interactivity": (0.00, 0.15),
    "Z1_answer_test": (-0.10, -0.02), "Z1_hint_test": (-0.03, 0.03),
    "Z3_increase": (0.03, 0.15),
    "G1_map": (0.05, 0.21), "G1_pap": (0.02, 0.18), "G1_pav": (-0.22, -0.06),
    "G2_share": (0.01, 0.06), "G2_heavy": (0.05, 0.20), "G2_partial": (-0.50, -0.15),
    "G3_pap": (-0.10, 0.10), "G3_value": (-0.35, -0.12),
    "G4_skip": (-0.35, -0.10), "G4_wa": (0.08, 0.30), "G4_map": (-0.28, -0.06),
    "H1_bottom": (0.05, 0.20), "H1_top": (0.18, 0.40),
    "S1_harvesters": (0.01, 0.06),
    "M1_switch_rw": (0.02, 0.12), "M1_asymmetry": (5, np.inf), "M1_neither_gain": (1e-9, np.inf),
    "M2_ratio": (0.6, 1.6),
    "M3_pairs": (-0.30, -0.03), "M3_wrong_hub": (0.10, 0.60), "M3_right_hub": (-np.inf, -1e-9),
    "M4_density": (0.03, 0.29), "M4_isolates": (0.02, 0.10), "M4_reciprocity": (0.30, 0.60), "M4_downhill": (0.60, np.inf),
    "TK_trap": (1e-9, np.inf),
    "PH_intrusive": (-np.inf, -1e-9), "PH_supportive": (1e-9, np.inf),
    "B1_test": (0.05, 0.30),
    "N1_low": (-np.inf, 0.20), "N1_high": (0.60, np.inf),
    "N2_overall": (-0.40, -0.10), "N2_bottom": (-0.05, np.inf),
    "LA_diff": (0.4, 0.9), "LA_r": (0.90, np.inf), "LB_ratio": (2.0, np.inf), "LC_rho": (-0.20, 0.20),
    "LD_low": (-0.10, 0.10), "LD_high": (1e-9, np.inf), "LE_d": (0.25, 0.55), "LF_rt": (-np.inf, -0.10),
    "AT1_d": (0.6, 1.3), "AT2_r": (-np.inf, 0.35), "AT3_quit": (-0.40, -0.10), "AT3_beta": (0.05, 0.30),
    "AT4_r": (0.05, 0.20), "AT5_d": (-0.02, 0.15), "PS1_spin": (0.005, 0.12), "PS2_quit": (0.04, 0.20),
    "PS2_share": (0.30, 0.60),
    "RF1_d": (0.20, 0.60), "SL1_err": (0.03, 0.12),
    "NWa_r": (0.15, 0.35), "NWc_gap_sd": (2, 4), "NWi_wicked": (2, 4),
    "KPa_diff": (0.20, 0.45), "KPa_intuitive": (0.60, np.inf), "KPb_before": (0.60, 0.80), "KPb_strong": (0.55, 0.75),
    "KPb_weak_e": (0.40, 0.60), "KPb_weak_n": (0.40, 0.60), "KPc_l1": (0.70, 0.85), "KPc_ratio": (3, 5), "KPg_gap": (0.15, np.inf),
    "TF_ratio": (1.8, 3.0), "TG_routine": (-0.08, 0.08), "TG_ratio": (1.8, np.inf), "IL1_d1": (0.20, 0.70),
}
BUILT_IN = {"P6", "P9"}


def logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def fit_logistic(X, y, offset, ridge=1e-2, iters=50):
    X = np.column_stack([np.ones(len(y)), X])
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(X @ b + offset)))
        g = X.T @ (y - p) - ridge * np.r_[0, b[1:]]
        H = (X * (p * (1 - p))[:, None]).T @ X + ridge * np.diag(np.r_[0, np.ones(len(b) - 1)])
        step = np.linalg.solve(H, g)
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


def d_between(a, b):
    return float((a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))


# ---- patterns from the main run's records ----

def p1_cold_nodes(lg):
    """First attempts at a newly introduced maths component, predicted from item difficulty, then a
    general level, then every earlier component separately."""
    gains_g, gains_c, n_total = 0.0, 0.0, 0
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
        n_total += len(y)
    return {"P1_share": gains_g / gains_c, "P1_gain": gains_c / n_total, "P1_first_attempts": n_total}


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
    cal = day + 2 * (day // 5)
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
    out = {"P7_item_adv_0_1": float(a01), "P7_item_adv_3": float(a3), "P7_item_ratio": float(a3 / a01)}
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


def p10_chunks(lg, w):
    m = lg["hyper"] >= 0
    i, e, day, y = lg["learner"][m].astype(int), lg["hyper"][m].astype(int), lg["day"][m].astype(int), lg["correct"][m].astype(float)
    spurt, var_before, var_base, n_ev, n_var = [], [], [], 0, 0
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
    return {"P10_spurt": float(np.mean(spurt)) if spurt else float("nan"), "P10_events": n_ev,
            "P10_var_ratio": float(np.mean(var_before) / np.mean(var_base)) if n_var else float("nan"), "P10_var_events": n_var}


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
    i, mis = lg["learner"][m].astype(int), lg["miserr"][m]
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


def z1_ai_arms(w):
    b = W.branch(w)
    arm = b.rng.integers(0, 3, size=W.N_LEARNERS)  # 0 none, 1 answer AI, 2 hint AI
    score = np.zeros(W.N_LEARNERS)
    count = np.zeros(W.N_LEARNERS)
    every = np.arange(W.N_LEARNERS)
    def unit(x):
        q = min(W.PER_DOMAIN - 1, x.day // W.DAYS_PER_COMP)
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
    test = W.test_score(b, W.MATHS, form=3001)
    out = {}
    for a, name in ((1, "answer"), (2, "hint")):
        out[f"Z1_{name}_practice"] = float(practice[arm == a].mean() - practice[arm == 0].mean())
        out[f"Z1_{name}_test"] = float(test[arm == a].mean() - test[arm == 0].mean())
    return out


def z3_assistance(lg, post_maths):
    m = (lg["domain"] == W.MATHS) & (lg["comp"] >= 0) & (lg["day"] >= W.SUMMER_AT)
    i = lg["learner"][m].astype(int)
    n = np.bincount(i, minlength=W.N_LEARNERS)
    unaided = np.bincount(i, weights=(lg["correct"][m] & (lg["help"][m] == 0)), minlength=W.N_LEARNERS) / n
    hint = np.bincount(i, weights=(lg["help"][m] > 0), minlength=W.N_LEARNERS) / n
    bottom = np.bincount(i, weights=(lg["help"][m] == 2), minlength=W.N_LEARNERS) / n
    r1 = corr(post_maths, unaided)
    X = np.column_stack([np.ones(W.N_LEARNERS), unaided, hint, bottom])
    fit = X @ np.linalg.lstsq(X, post_maths, rcond=None)[0]
    r2 = corr(post_maths, fit)
    return {"Z3_r_correct": r1, "Z3_r_with_help": r2, "Z3_increase": r2 - r1, "Z3_r_hint_rate": corr(post_maths, hint)}


# ---- v5b patterns ----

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
    return {"G1_map": corr(g[:, W.MAP], post), "G1_pap": corr(g[:, W.PAP], post), "G1_pav": corr(g[:, W.PAV], post),
            "G2_share": float((beh == 1).mean()), "G2_heavy": float((gaming > 0.10).mean()),
            "G2_partial": corr(resid(gaming), resid(post)),
            "G3_pap": corr(gaming, g[:, W.PAP]), "G3_value": corr(gaming, w.value[:, W.MATHS]),
            "G4_skip": corr(skip_share, post), "G4_wa": corr(g[:, W.WA], harvest), "G4_map": corr(g[:, W.MAP], harvest),
            "H1_bottom": per_err(pre <= lo), "H1_top": per_err(pre >= hi),
            "S1_harvesters": float((harvest >= 0.05).mean()),
            "careless_share": float((beh == 2).mean()), "harvest_share": float((beh == 3).mean())}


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


def first_answers(w, item):
    every = np.arange(W.N_LEARNERS)
    d = item // W.ITEMS_PER_COMP // W.PER_DOMAIN
    return W.answer_short(w, every, d, item)


def m1_m2_discussion(w):
    """Half the classes discuss concept questions in random pairs; the rest answer alone. Then an
    isomorphic item alone. M2: discussion classes again, from the same day, in pairs of similar level."""
    b = W.branch(w)
    rng = np.random.default_rng(5303)
    classes = np.unique(w.cls)
    disc = rng.permutation(classes)[:len(classes) // 2]
    in_disc = np.isin(w.cls, disc)
    rows, rw, wr, n_ans, gain_n, gain_c = [], 0, 0, 0, [], []
    for item, iso in concept_items(b):
        y, c = first_answers(b, item)
        a_, b_ = class_pairs(b, rng, disc)
        ca, cb = class_pairs(b, rng, np.setdiff1d(classes, disc))  # the same pairing, no discussion
        na, nb = W.discuss_pairs(b, a_, b_, item, y, c)
        after = y.copy(); after[a_], after[b_] = na, nb
        rw += int((y[a_] & ~na).sum() + (y[b_] & ~nb).sum())
        wr += int((~y[a_] & na).sum() + (~y[b_] & nb).sum())
        n_ans += 2 * len(a_)
        for cl in disc:
            m = w.cls == cl
            rows.append((y[m].mean(), after[m].mean() - y[m].mean()))
        y2, _ = first_answers(b, iso)
        neither = ~y[a_] & ~y[b_]
        gain_n.append(np.r_[y2[a_][neither], y2[b_][neither]])
        neither_c = ~y[ca] & ~y[cb]
        gain_c.append(np.r_[y2[ca][neither_c], y2[cb][neither_c]])
    rows = np.array(rows)
    bins = np.digitize(rows[:, 0], [0.35, 0.70])
    gains = [float(rows[bins == j, 1].mean()) if (bins == j).any() else float("nan") for j in range(3)]
    out = {"M1_gain_low": gains[0], "M1_gain_mid": gains[1], "M1_gain_high": gains[2],
           "M1_n_low": int((bins == 0).sum()), "M1_n_mid": int((bins == 1).sum()), "M1_n_high": int((bins == 2).sum()),
           "M1_switch_rw": rw / n_ans, "M1_switch_wr": wr / n_ans, "M1_asymmetry": wr / max(rw, 1),
           "M1_neither_gain": float(np.concatenate(gain_n).mean() - np.concatenate(gain_c).mean())}
    # M2: pairs of similar level, no feedback
    b2 = W.branch(w)
    level = b2.theta[:, list(w.mis_comps)].mean(1)
    rw2 = wr2 = 0
    for item, _ in concept_items(b2):
        y, c = first_answers(b2, item)
        a_, b_ = class_pairs(b2, rng, disc, by_level=level)
        na, nb = W.discuss_pairs(b2, a_, b_, item, y, c)
        rw2 += int((y[a_] & ~na).sum() + (y[b_] & ~nb).sum())
        wr2 += int((~y[a_] & na).sum() + (~y[b_] & nb).sum())
    out["M2_ratio"] = rw2 / max(wr2, 1)
    out["M2_rw"], out["M2_wr"] = rw2, wr2
    return out


def m3_central(w):
    """Revision on trap items: in random pairs, or after seeing a central source (confidence 0.85) whose
    answer is wrong or right. Relative change in the share answering wrong, pooled over classes and items."""
    out = {}
    for name in ("pairs", "wrong_hub", "right_hub"):
        b = W.branch(w)
        rng = np.random.default_rng(5304)
        w0 = w1 = 0
        for item, _ in concept_items(b):
            y, c = first_answers(b, item)
            if name == "pairs":
                a_, b_ = class_pairs(b, rng, np.unique(b.cls))
                after = y.copy()
                after[a_], after[b_] = W.discuss_pairs(b, a_, b_, item, y, c)
            else:
                every = np.arange(W.N_LEARNERS)
                hub = np.full(W.N_LEARNERS, name == "right_hub")
                after = W.revise(b, every, item, y, c, hub, np.full(W.N_LEARNERS, 0.85))
            w0 += int((~y).sum()); w1 += int((~after).sum())
        out[f"M3_{name}"] = (w1 - w0) / w0
    return out


def m4_help_network(w):
    edges = np.unique(np.concatenate(w.help_edges), axis=0)  # (helper, asker), year 2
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
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    trap_d, other_d = [], []
    for k in w.mis_comps:
        items = np.arange(k * W.ITEMS_PER_COMP, (k + 1) * W.ITEMS_PER_COMP)
        d = k // W.PER_DOMAIN
        knows = w.teacher_knows[w.cls, k]
        for kind, store in ((True, trap_d), (False, other_d)):
            acc = np.mean([W.answer_short(b, every, d, it)[0] for it in items[w.item_trap[items] == kind]], 0)
            store.append(acc[knows].mean() - acc[~knows].mean())
    return {"TK_trap": float(np.mean(trap_d)), "TK_other": float(np.mean(other_d))}


def ph_parents(w, pre, post):
    resid = lambda v: v - np.polyval(np.polyfit(pre, v, 1), pre)
    rp = resid(post)
    return {"PH_intrusive": corr(resid(w.par_int.astype(float)), rp), "PH_supportive": corr(resid(w.par_sup.astype(float)), rp),
            "PH_share_intrusive": float((w.parent == 2).mean()), "PH_share_supportive": float((w.parent == 1).mean())}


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


def n1_tipping(w):
    rng = np.random.default_rng(5403)
    shares = {C: W.practice_game(w, C, days=40, rng=rng) for C in (0.10, 0.15, 0.20, 0.30, 0.35)}
    out = {f"N1_C{int(C * 100)}": v for C, v in shares.items()}
    out["N1_low"] = max(v for C, v in shares.items() if C <= 0.20)
    out["N1_high"] = min(v for C, v in shares.items() if C >= 0.30)
    return out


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
    mc = W.test_score(b, W.MATHS, form=6101, fmt="mc", raw=True)[0]
    cr = W.test_score(b, W.MATHS, form=6101, fmt="cr", raw=True)[0]
    sm, sc = mc.mean(1), cr.mean(1)
    pooled = np.sqrt((sm.var(ddof=1) + sc.var(ddof=1)) / 2)
    return {"LA_diff": float((sm.mean() - sc.mean()) / pooled),
            "LA_r": float(corr(sm, sc) / np.sqrt(halves(mc) * halves(cr))), "LA_r_raw": corr(sm, sc)}


def lb_year(w):
    b = W.branch(w)
    W.decay_to(b, W.calendar(b.day) + 365)
    mc = W.test_score(b, W.MATHS, form=6102, fmt="mc", upto=7).mean()
    cr = W.test_score(b, W.MATHS, form=6102, fmt="cr", upto=7).mean()
    return {"LB_recognition": float(mc), "LB_recall": float(cr), "LB_ratio": float(mc / max(cr, 1e-9))}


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
    return {"LC_rho": corr(rank(lev.astype(float)), rank(diff)),
            **{f"LC_diff_level{j}": float(diff[lev == j].mean()) for j in range(3)}}


def arms(b, seed):
    rng = np.random.default_rng(seed)
    return rng.random(W.N_LEARNERS) < 0.5


def ld_practice(w):
    b = W.branch(w)
    a = arms(b, 6103)  # True: recall practice
    lo, hi = W.comp(W.MATHS, 7), W.comp(W.MATHS, 2)
    succ = {}
    for k in (lo, hi):
        ys = []
        for fmt, who in (("cr", np.flatnonzero(a)), ("mc", np.flatnonzero(~a))):
            for _ in range(6):
                ys.append(W.attempt(b, who, W.MATHS, np.full(len(who), k), np.full(len(who), -1), help_ok=False,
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
        W.attempt(b, who, W.MATHS, np.full(len(who), k), np.full(len(who), -1), help_ok=False,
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
            W.attempt(b, who, W.MATHS, np.full(len(who), k), np.full(len(who), -1), help_ok=False,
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
                y = W.attempt(b, who, d, np.full(len(who), seq[t]), np.full(len(who), -1), help_ok=False,
                              cued=np.full(len(who), not arm), fmt="cr", sel_hi=3, log=False)
                prac[arm].append(y.mean())
    out = {"IL1_prac_blocked": float(np.mean(prac[False])), "IL1_prac_interleaved": float(np.mean(prac[True]))}
    cal = W.calendar(b.day)
    for lag in (1, 30):
        c = W.branch(b)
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
                v = np.nanmean(np.column_stack([per_comp[k] for k in grp]), 1)
                out[f"IL3_{name}"] = float((v[a].mean() - v[~a].mean()) / np.nanstd(v, ddof=1))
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
            stop = failed[b.rng.random(len(failed)) < W.quit_chance(b, failed, d)]
            quit[stop, j] = n_tries[stop, j] < 10
    spin = ~mastered & ~quit
    early_mastery = mastered & (n_tries < 10)
    return {"PS1_spin": float(spin.mean()), "PS2_quit": float(quit.mean()),
            "PS2_share": float(quit.sum() / max(quit.sum() + early_mastery.sum(), 1)),
            "PS_mastered": float(mastered.mean())}


def ps4_helpless(w):
    b = W.branch(w)
    n = W.N_LEARNERS
    every = np.arange(n)
    k = W.comp(W.MATHS, 2)
    items = [it for it in range(k * W.ITEMS_PER_COMP, (k + 1) * W.ITEMS_PER_COMP) if not b.item_trap[it]][:10]
    score = lambda: np.mean([W.answer_short(b, every, W.MATHS, it)[0] for it in items], 0)
    pre = score()
    ability = np.zeros(n, bool)
    for _ in range(4):
        cat = W.attribute(b, every, W.MATHS, np.zeros(n, bool), W.judged(b, every, W.MATHS, np.full(n, 0.6)), np.full(n, 0.5))
        ability |= cat == 0
    change = score() - pre
    return {"PS4_helpless": float(change[ability].mean()), "PS4_other": float(change[~ability].mean()),
            "PS4_share_helpless": float(ability.mean())}


# ---- v6c patterns ----

def trap_items(w, k, ctx=None):
    its = np.arange(k * W.ITEMS_PER_COMP, (k + 1) * W.ITEMS_PER_COMP)
    its = its[w.item_trap[its]]
    return its if ctx is None else its[w.item_ctx[its] == ctx]


def density(kinds):
    """Bao-Redish model density from answer types (learners x items; 0 expert, 1 intuitive, 2 other)."""
    c = np.stack([(kinds == j).mean(1) for j in range(3)], 1)
    u = np.sqrt(c)
    D = u.T @ u / len(u)
    ev = np.sort(np.linalg.eigvalsh(D))[::-1]
    return np.diag(D), ev


def kinds_on(w, idx, k, items):
    d = k // W.PER_DOMAIN
    return np.column_stack([W.answer_kind(w, idx, d, it) for it in items])


def kp_before(w):
    """Day 220: the q = 5 misconception components are taught at day 225."""
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    naive = []
    for d in W.TAUGHT:
        k = W.comp(d, 5)
        diag, _ = density(kinds_on(b, every, k, trap_items(b, k)[:5]))
        naive.append(diag[1])
    return {"KPb_before": float(np.mean(naive))}


def kp_end(w):
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    out = {}
    acc_s, acc_e, intu, n_err = [], [], 0, 0
    strong, weak_e, weak_n, l1, ratio, within, across = [], [], [], [], [], [], []
    for k in w.mis_comps:
        sch, evd = trap_items(b, k, 0), trap_items(b, k, 1)
        if len(sch) < 2 or len(evd) < 2:
            continue
        ks_ = kinds_on(b, every, k, sch)
        ke = kinds_on(b, every, k, evd)
        acc_s.append((ks_ == 0).mean())
        acc_e.append((ke == 0).mean())
        intu += (ke == 1).sum()
        n_err += (ke != 0).sum()
        five = kinds_on(b, every, k, trap_items(b, k)[:5])
        knows = w.teacher_knows[w.cls, k]
        strong.append(density(five[knows])[0][0])
        dw = density(five[~knows])[0]
        weak_e.append(dw[0]); weak_n.append(dw[1])
        diag, ev = density(five)
        l1.append(ev[0]); ratio.append(ev[0] / ev[1])
        a, c_ = ks_[:, :2] == 1, ke[:, :2] == 1
        within.append(((a[:, 0] == a[:, 1]).mean() + (c_[:, 0] == c_[:, 1]).mean()) / 2)
        across.append(((a[:, 0] == c_[:, 0]).mean() + (a[:, 1] == c_[:, 1]).mean()) / 2)
    out["KPa_diff"] = float(np.mean(acc_s) - np.mean(acc_e))
    out["KPa_intuitive"] = float(intu / max(n_err, 1))
    out["KPb_strong"], out["KPb_weak_e"], out["KPb_weak_n"] = float(np.mean(strong)), float(np.mean(weak_e)), float(np.mean(weak_n))
    out["KPc_l1"], out["KPc_ratio"] = float(np.mean(l1)), float(np.mean(ratio))
    out["KPg_gap"] = float(np.mean(within) - np.mean(across))
    out["KP_comps_used"] = len(acc_s)
    return out


# ---- v7c patterns ----

def rf1_refutation(w):
    b = W.branch(w)
    a = arms(b, 7301)  # True: refutation lesson
    k = W.comp(W.MATHS, 5)
    W.refutation_lesson(b, np.flatnonzero(a), k)
    W.case_lesson(b, np.flatnonzero(~a), k, "tell")
    for _ in range(5):
        W.school_day(b)
    every = np.arange(W.N_LEARNERS)
    traps = trap_items(b, k)
    acc = np.mean([W.answer_kind(b, every, W.MATHS, it) == 0 for it in traps], 0)
    return {"RF1_d": float((acc[a].mean() - acc[~a].mean()) / acc.std(ddof=1))}


def hc1_hypercorrection(w):
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    L = b.limit()
    errs, confs, fixed = [], [], []
    for k in w.mis_comps:
        d = k // W.PER_DOMAIN
        for it in trap_items(b, k)[:2]:
            kind = W.answer_kind(b, every, d, it)
            p = 1 / (1 + np.exp(-(W.ability(b.theta[:, k]) - b.delta_item[it])))
            conf = W.judged(b, every, d, p)
            wrong = np.flatnonzero(kind == 1)
            W.correct_error(b, wrong, np.full(len(wrong), k), np.full(len(wrong), it), conf[wrong], L)
            errs.append((k, it, wrong, conf[wrong]))
    W.school_day(b)
    for k, it, wrong, conf in errs:
        d = k // W.PER_DOMAIN
        fixed.append(W.answer_kind(b, wrong, d, it) == 0)
        confs.append(conf)
    fixed, confs = np.concatenate(fixed), np.concatenate(confs)
    lo, hi = np.quantile(confs, [1 / 3, 2 / 3])
    return {"HC1_high": float(fixed[confs >= hi].mean()), "HC1_low": float(fixed[confs <= lo].mean())}


# ---- v7d patterns ----

def v7d_end(lg, w):
    L = w.limit()
    m = (lg["comp"] >= 0) & (lg["day"] >= 300) & (lg["behav"] == 0) & (lg["help"] == 0)
    i, k, it = lg["learner"][m].astype(int), lg["comp"][m].astype(int), lg["item"][m].astype(int)
    know = (w.theta[i, k] / L[i, k] >= W.AUTOMATED) & ~w.item_trap[it]
    out = {"SL1_err": float(1 - lg["correct"][m][know].mean()), "SL1_n": int(know.sum())}
    m = np.isin(lg["comp"], w.mis_comps) & (lg["day"] >= W.SUMMER_AT) & ~lg["correct"] & w.item_trap[lg["item"].astype(int)]
    i, mis = lg["learner"][m].astype(int), lg["miserr"][m]
    level = w.theta[:, :W.PER_DOMAIN * len(W.TAUGHT)].mean(1)
    lo, hi = np.quantile(level, [1 / 3, 2 / 3])
    b_, t_ = float(mis[level[i] <= lo].mean()), float(mis[level[i] >= hi].mean())
    out.update({"C4t_bottom": b_, "C4t_top": t_, "C4t_gap": t_ - b_})
    mc = w.item_mc[lg["item"][m].astype(int)]
    b_, t_ = float(mis[mc & (level[i] <= lo)].mean()), float(mis[mc & (level[i] >= hi)].mean())
    out.update({"C4m_bottom": b_, "C4m_top": t_, "C4m_gap": t_ - b_})
    return out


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
                    W.attempt(b, who, d, np.full(len(who), k), np.full(len(who), -1), help_ok=False,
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
    def probe(x, reps=10):
        return np.mean([W.attempt(x, every, W.SCIENCE, np.full(W.N_LEARNERS, -1), np.full(W.N_LEARNERS, e), learn=False, log=False)
                        for _ in range(reps)], 0)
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

    def recall_p(cal):
        R = np.clip(W.retrievability(b.stab[every, items], cal - b.rev_day[every, items]), 0.02, 0.95)
        boost = W.MEM_FAST * np.exp(-(cal - b.last_seen[every, items]) / W.MEM_FAST_DAYS)
        return 1 / (1 + np.exp(-(np.log(R / (1 - R)) + boost - diff)))

    cal = W.calendar(b.day)
    W.update_stability(b, every, items, None, np.zeros(len(items)), cal, study=True)  # one study of every fact
    b.last_seen[every, items] = cal
    for _ in range(3):
        p = recall_p(cal)
        y = b.rng.random(len(p)) < p
        r = retrieval
        W.update_stability(b, every[r], items[r], y[r], p[r], cal)
        W.update_stability(b, every[~r], items[~r], None, p[~r], cal, study=True)
        b.last_seen[every, items] = cal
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
            eta = W.ability(b.theta[every, k]) - b.delta_item[item] + b.idio[every, item] + W.ZETA * tau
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


def inside(key, val):
    lo, hi = BANDS[key]
    return bool(lo <= val <= hi)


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
    emergent = [p for p in checks if p not in BUILT_IN]
    passed = [p for p in emergent if checks[p]]
    verdict = f"REPRODUCES {len(passed)} OF {len(emergent)} EMERGENT PATTERNS"
    failed = [p for p in emergent if not checks[p]]
    plumbing = "PLUMBING OK" if all(checks[p] for p in BUILT_IN) else "PLUMBING FAILED"
    return checks, verdict, failed, plumbing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    t0 = time.time()
    w = W.build(args.seed)
    r = {}
    sig = {}
    start_full = W.test_score(W.branch(w), W.MATHS, form=7101, upto=7)  # signature: growth vs start (v7a)
    for day in range(W.SCHOOL_DAYS):
        if day == 300:
            b = W.branch(w)
            first = W.test_score(b, W.MATHS, form=7102)
            for _ in range(2):
                W.school_day(b)
            sig["SIG_retest_r"] = corr(first, W.test_score(b, W.MATHS, form=7102))
        if day == W.SUMMER_AT:
            # The same test form before and after the break: a change of form moves the mean by itself
            # (von Hippel & Hamrock 2019), which v4's first run showed (harness fix, see README).
            before = W.test_score(w, W.MATHS, form=1301)
            W.decay_to(w, W.calendar(day))  # the summer break
            after = W.test_score(w, W.MATHS, form=1301)
            r["P13_summer_loss"] = float((before.mean() - after.mean()) / before.std(ddof=1))
            pre_maths = W.test_score(w, W.MATHS)
            r.update(p3_far_transfer(w))
        if day == 220:
            r.update(kp_before(w))
        if day == 200:
            r.update(w1_belonging_intervention(w))
            r.update(at5_mindset(w))
        if day == 270:
            r.update(p4_assistance(w))
        if day == 300:
            r.update(z1_ai_arms(w))
        if day == 300:
            r.update(n2_board(w, pre_maths))
            r.update(ld_practice(w))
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
    post_maths, post_verbal = W.test_score(w, W.MATHS), W.test_score(w, W.VERBAL)
    r["P2_achievement"] = corr(post_maths, post_verbal)
    r["P2_self_concept"] = corr(w.beta[:, W.MATHS], w.beta[:, W.VERBAL])
    r["P8_pre_post"] = corr(pre_maths, post_maths)
    r["P8_pre_gain"] = corr(pre_maths, post_maths - pre_maths)
    r.update(p5_p6_rich(w))
    lg = W.logs(w)
    r.update(p1_cold_nodes(lg))
    r.update(p5_item_repeat(lg))
    r.update(p7_memory(lg))
    r.update(p10_chunks(lg, w))
    r.update(p11_between_within(lg))
    r.update(t1_transitions(lg, w))
    r.update(c4_misconceptions(lg, w))
    r.update(d1_item_difficulty(lg, w))
    r.update(z3_assistance(lg, post_maths))
    r.update(v5b_patterns(lg, w, pre_maths, post_maths))
    r.update(m4_help_network(w))
    r.update(tk_teacher(w))
    r.update(ph_parents(w, pre_maths, post_maths))
    r.update(v5d_end(w, post_maths, lg))
    r.update(la_formats(w))
    r.update(lb_year(w))
    r.update(lc_levels(lg, w))
    r.update(lf_fluency(lg))
    r.update(v6b_end(w, post_maths))
    r.update(kp_end(w))
    r.update(v7d_end(lg, w))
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
        "T1": inside("T1_dip_share", r["T1_dip_share"]) and inside("T1_pass_share", r["T1_pass_share"]),
        "C4": inside("C4_bottom", r["C4_bottom"]) and inside("C4_top", r["C4_top"]) and inside("C4_gap", r["C4_gap"]),
        "D1": inside("D1_trap", r["D1_trap"]) and inside("D1_interactivity", r["D1_interactivity"])
              and r["D1_trap"] >= 2 * r["D1_interactivity"],
        "Z1": r["Z1_answer_practice"] > 0 and inside("Z1_answer_test", r["Z1_answer_test"])
              and r["Z1_hint_practice"] > r["Z1_answer_practice"] and inside("Z1_hint_test", r["Z1_hint_test"]),
        "Z3": inside("Z3_increase", r["Z3_increase"]),
    }
    v5b = {
        "G1": all(inside(k, r[k]) for k in ("G1_map", "G1_pap", "G1_pav")),
        "G2": all(inside(k, r[k]) for k in ("G2_share", "G2_heavy", "G2_partial")),
        "G3": all(inside(k, r[k]) for k in ("G3_pap", "G3_value")),
        "G4": all(inside(k, r[k]) for k in ("G4_skip", "G4_wa", "G4_map")),
        "H1": inside("H1_bottom", r["H1_bottom"]) and inside("H1_top", r["H1_top"]) and r["H1_top"] > r["H1_bottom"],
        "S1": inside("S1_harvesters", r["S1_harvesters"]),
    }
    v5c = {
        "M1": r["M1_gain_mid"] > max(r["M1_gain_low"], r["M1_gain_high"])
              and all(inside(k, r[k]) for k in ("M1_switch_rw", "M1_asymmetry", "M1_neither_gain")),
        "M2": inside("M2_ratio", r["M2_ratio"]),
        "M3": all(inside(k, r[k]) for k in ("M3_pairs", "M3_wrong_hub", "M3_right_hub")),
        "M4": all(inside(k, r[k]) for k in ("M4_density", "M4_isolates", "M4_reciprocity", "M4_downhill")),
        "TK": inside("TK_trap", r["TK_trap"]) and r["TK_other"] < r["TK_trap"],
        "PH": inside("PH_intrusive", r["PH_intrusive"]) and inside("PH_supportive", r["PH_supportive"]),
    }
    v5c_verdict = f"V5C: {sum(v5c.values())} OF 6" + (" | failed: " + ", ".join(k for k, v in v5c.items() if not v) if not all(v5c.values()) else "")
    v5c_verdict += " | re-reported: " + ", ".join(f"{k} {'pass' if v5b[k] else 'fail'}" for k in ("G2", "H1", "S1"))
    v5d = {
        "B1": inside("B1_test", r["B1_test"]) and r["B1_map"] > r["B1_test"],
        "B2": r["B2_teacher"] > 0 and r["B2_peer"] > 0 and r["B2_teacher"] >= r["B2_peer"],
        "W1": r["W1_high_aff"] > 0 and r["W1_high_aff"] >= 2 * r["W1_low_aff"] and r["W1_doubters"] > r["W1_confident"],
        "N1": inside("N1_low", r["N1_low"]) and inside("N1_high", r["N1_high"]),
        "N2": inside("N2_overall", r["N2_overall"]) and r["N2_top"] < r["N2_overall"] and inside("N2_bottom", r["N2_bottom"]),
    }
    v5d_verdict = f"V5D: {sum(v5d.values())} OF 5" + (" | failed: " + ", ".join(k for k, v in v5d.items() if not v) if not all(v5d.values()) else "")
    v5d_verdict += " | A1 plumbing " + ("OK" if r["A1_partial"] > 0 else "FAILED")
    v6a = {
        "LA": inside("LA_diff", r["LA_diff"]) and inside("LA_r", r["LA_r"]),
        "LB": inside("LB_ratio", r["LB_ratio"]),
        "LC": inside("LC_rho", r["LC_rho"]),
        "LD": inside("LD_low", r["LD_low"]) and inside("LD_high", r["LD_high"]),
        "LE": inside("LE_d", r["LE_d"]),
        "LF": inside("LF_rt", r["LF_rt"]),
        "TF": inside("TF_ratio", r["TF_ratio"]),
        "TG": inside("TG_routine", r["TG_routine"]) and inside("TG_ratio", r["TG_ratio"]),
        "IL1": r["IL1_prac_blocked"] > r["IL1_prac_interleaved"] and inside("IL1_d1", r["IL1_d1"]) and r["IL1_d30"] > r["IL1_d1"],
        "IL3": r["IL3_high"] > r["IL3_low"],
    }
    v6a_verdict = f"V6A: {sum(v6a.values())} OF 10" + (" | failed: " + ", ".join(k for k, v in v6a.items() if not v) if not all(v6a.values()) else "")
    v6b = {
        "AT2": inside("AT2_r", r["AT2_r"]),
        "AT3": inside("AT3_quit", r["AT3_quit"]) and inside("AT3_beta", r["AT3_beta"]),
        "AT4": inside("AT4_r", r["AT4_r"]),
        "AT5": inside("AT5_d", r["AT5_d"]) and r["AT5_bottom"] > r["AT5_top"],
        "PS1": inside("PS1_spin", r["PS1_spin"]),
        "PS2": inside("PS2_quit", r["PS2_quit"]) and inside("PS2_share", r["PS2_share"]),
        "PS4": r["PS4_helpless"] < 0 and r["PS4_helpless"] < r["PS4_other"],
    }
    v6b_verdict = f"V6B: {sum(v6b.values())} OF 7" + (" | failed: " + ", ".join(k for k, v in v6b.items() if not v) if not all(v6b.values()) else "")
    v6b_verdict += " | AT1 plumbing " + ("OK" if inside("AT1_d", r["AT1_d"]) else "FAILED")
    v6c = {
        "KP-a": inside("KPa_diff", r["KPa_diff"]) and inside("KPa_intuitive", r["KPa_intuitive"]),
        "KP-b": inside("KPb_before", r["KPb_before"]) and inside("KPb_strong", r["KPb_strong"])
                and inside("KPb_weak_e", r["KPb_weak_e"]) and inside("KPb_weak_n", r["KPb_weak_n"]),
        "KP-c": inside("KPc_l1", r["KPc_l1"]) and inside("KPc_ratio", r["KPc_ratio"]),
        "KP-g": inside("KPg_gap", r["KPg_gap"]),
    }
    v6c_verdict = f"V6C: {sum(v6c.values())} OF 4" + (" | failed: " + ", ".join(k for k, v in v6c.items() if not v) if not all(v6c.values()) else "")
    v6d = {
        "NW-a": inside("NWa_r", r["NWa_r"]),
        "NW-c": inside("NWc_gap_sd", r["NWc_gap_sd"]) and abs(r["NWc_ratio_top"] - 1) < abs(r["NWc_ratio_all"] - 1),
        "NW-h": r["NWh_wicked_early"] > 0 and r["NWh_wicked_late"] < 0 and r["NWh_flat_late"] >= 0,
        "NW-i": inside("NWi_wicked", r["NWi_wicked"]) and r["NWi_structured"] < r["NWi_wicked"],
    }
    v6d_verdict = f"V6D: {sum(v6d.values())} OF 4" + (" | failed: " + ", ".join(k for k, v in v6d.items() if not v) if not all(v6d.values()) else "")
    v7c = {"RF1": inside("RF1_d", r["RF1_d"]), "KP-a": v6c["KP-a"], "KP-b": v6c["KP-b"], "C4": v5a["C4"]}
    v7c_verdict = f"V7C: {sum(v7c.values())} OF 4" + (" | failed: " + ", ".join(c for c, v in v7c.items() if not v) if not all(v7c.values()) else "")
    v7c_verdict += " | HC1 plumbing " + ("OK" if r["HC1_high"] > r["HC1_low"] else "FAILED")
    v7d = {"SL1": inside("SL1_err", r["SL1_err"]),
           "C4t": inside("C4_bottom", r["C4t_bottom"]) and inside("C4_top", r["C4t_top"]) and inside("C4_gap", r["C4t_gap"]),
           "RF1": inside("RF1_d", r["RF1_d"]), "KP-a": v6c["KP-a"]}
    v7d_verdict = f"V7D: {sum(v7d.values())} OF 4" + (" | failed: " + ", ".join(c for c, v in v7d.items() if not v) if not all(v7d.values()) else "")
    v7e = {"C4m": inside("C4_bottom", r["C4m_bottom"]) and inside("C4_top", r["C4m_top"]) and inside("C4_gap", r["C4m_gap"]),
           "RF1": inside("RF1_d", r["RF1_d"]), "SL1": inside("SL1_err", r["SL1_err"])}
    v7e_verdict = f"V7E: {sum(v7e.values())} OF 3" + (" | failed: " + ", ".join(c for c, v in v7e.items() if not v) if not all(v7e.values()) else "")
    v7f = {"SP1": r["SP1_best_gap"] in (5, 10), "P13": inside("P13_summer_loss", r["P13_summer_loss"]), "IL1": v6a["IL1"]}
    v7f_verdict = f"V7F: {sum(v7f.values())} OF 3" + (" | failed: " + ", ".join(c for c, v in v7f.items() if not v) if not all(v7f.values()) else "")
    v7g = {"B2r": r["B2r_teacher"] > 0 and r["B2r_peer"] > 0 and r["B2r_teacher"] >= r["B2r_peer"],
           "NW-a": inside("NWa_r", r["NWa_r"])}
    v7g_verdict = f"V7G: {sum(v7g.values())} OF 2" + (" | failed: " + ", ".join(c for c, v in v7g.items() if not v) if not all(v7g.values()) else "")
    v7h = {"SP1": v7f["SP1"], "IL1": v6a["IL1"], "C4m": v7e["C4m"], "P13": v7f["P13"], "RG1": r["RG1_bottom_share"] >= 0.5}
    v7h_verdict = f"V7H: {sum(v7h.values())} OF 5" + (" | failed: " + ", ".join(c for c, v in v7h.items() if not v) if not all(v7h.values()) else "")
    v7i = {"LD": v6a["LD"], "LE": v6a["LE"], "SP1": v7f["SP1"], "IL1": v6a["IL1"], "P13": v7f["P13"]}
    v7i_verdict = f"V7I: {sum(v7i.values())} OF 5" + (" | failed: " + ", ".join(c for c, v in v7i.items() if not v) if not all(v7i.values()) else "")
    v5b_verdict = f"V5B: {sum(v5b.values())} OF 6" + (" | failed: " + ", ".join(k for k, v in v5b.items() if not v) if not all(v5b.values()) else "")
    v5a_verdict = f"V5A: {sum(v5a.values())} OF 5" + (" | failed: " + ", ".join(k for k, v in v5a.items() if not v) if not all(v5a.values()) else "")
    out = {"version": VERSION, "seed": args.seed, "seconds": round(time.time() - t0), "verdict": verdict, "summer": summer,
           "v5a": v5a_verdict, "v5a_checks": v5a, "v5b": v5b_verdict, "v5b_checks": v5b, "v5c": v5c_verdict, "v5c_checks": v5c, "v5d": v5d_verdict, "v5d_checks": v5d, "v6a": v6a_verdict, "v6a_checks": v6a, "v6b": v6b_verdict, "v6b_checks": v6b, "v6c": v6c_verdict, "v6c_checks": v6c, "v6d": v6d_verdict, "v6d_checks": v6d, "v7c": v7c_verdict, "v7c_checks": v7c, "v7d": v7d_verdict, "v7d_checks": v7d, "v7e": v7e_verdict, "v7e_checks": v7e, "v7f": v7f_verdict, "v7f_checks": v7f, "v7g": v7g_verdict, "v7g_checks": v7g, "v7h": v7h_verdict, "v7h_checks": v7h, "v7i": v7i_verdict, "v7i_checks": v7i,
           "note_P7b": "target in doubt: see the Corrections section of the pre-registration (not yet published)",
           "failed": failed, "plumbing": plumbing, "checks": checks, "stats": r, "bands": {k: list(v) for k, v in BANDS.items()},
           "attempts": int(len(lg["correct"]))}
    Path(__file__).with_name("out").mkdir(exist_ok=True)
    Path(__file__).with_name("out").joinpath(f"patterns-{VERSION}-seed{args.seed}.json").write_text(json.dumps(out, indent=1, default=float))
    print(verdict, "| failed:", ", ".join(failed) or "none", "|", plumbing, "|", summer, "|", v5a_verdict, "|", v5b_verdict, "|", v5c_verdict, "|", v5d_verdict, "|", v6a_verdict, "|", v6b_verdict, "|", v6c_verdict, "|", v6d_verdict, "|", v7c_verdict, "|", v7d_verdict, "|", v7e_verdict, "|", v7f_verdict, "|", v7g_verdict, "|", v7h_verdict, "|", v7i_verdict)
    for k, v in r.items():
        print(f"  {k:22s} {v:.4f}" if isinstance(v, float) else f"  {k:22s} {v}")


if __name__ == "__main__":
    main()
