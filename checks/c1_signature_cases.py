#!/usr/bin/env python3
"""The worked cases behind three C1 specifications (model/out/audit/c1-drafts-2026-12-25/): response-and-within-task-
learning, effort-state and summer-break. Every size those files state is printed here, so a reader can check it.

    python3 checks/c1_signature_cases.py closed      # arithmetic on world.py's constants; seconds; exit 1 if a stated
                                                     # size no longer follows from the constants
    python3 checks/c1_signature_cases.py response    # the gain line and the easy-or-failing practice trial, on the world
    python3 checks/c1_signature_cases.py effort      # the day state in tau and in the log: form, null, ten-day rival
    python3 checks/c1_signature_cases.py rapid       # disengaged guesses by judged chance and within a sitting: form, null
    python3 checks/c1_signature_cases.py summer      # the break: per-component change, spread, double risers
    python3 checks/c1_signature_cases.py <part> --seeds 0 1 2 --out FILE.json

The four world parts run the simulator itself on world.py's defaults (the release base), 1500 learners, one process,
about twenty minutes in all for three seeds on an idle core. They read latent quantities (tau, theta) as well as the log, so they are
derivations of what the code predicts, not tests against data. No held-out statistic is computed or printed.

Not a test_ file: nothing here gates a change. `closed` is the part that can fail.
"""
from __future__ import annotations

import argparse
import copy
import itertools
import json
import os
import sys
from math import erf, exp, log, sqrt
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))

import numpy as np  # noqa: E402
import world as W  # noqa: E402


def sig(x):
    return 1 / (1 + exp(-x))


def phi(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


# ---------------------------------------------------------------------------------------------------------- closed forms
def bonus(p, re_c=None):
    """attempt(): effort_bonus, the factor on a success through recall."""
    re_c = W.RE_C if re_c is None else re_c
    return (1 + re_c * (1 - p)) / (1 + re_c / 2)


def retrieved(s, fail):
    """Expected `retrieved` factor of one constructed-response attempt at a single component whose chance of success is
    s: s x bonus(s) + (1 - s) x fail (attempt(): a success through recall gets the bonus, a failure FAIL_LEARN)."""
    return s * bonus(s) + (1 - s) * fail


def weak_share(gap, n=2):
    """elements(): level = .5 min + .5 mean. With single-component abilities a_j = 1.6 ln(theta_j / .6), one weakest
    component and n - 1 others gap logits above it, the share of the composite logit's slope that falls on the weakest
    component, and the composite logit minus the weakest component's own."""
    wk, st = 0.5 + 0.5 / n, 0.5 / n
    e = exp(gap / 1.6)
    return wk / (wk + (n - 1) * st * e), 1.6 * log(wk + (n - 1) * st * e)


# Atteberry & McEachin (2019), EdWorkingPaper 19-82 (June 2019 version), Table 3, p. 28, maths, model-based estimates:
# grade: (mean summer change in RIT points, student-level SD of the summer change). Read 25 Dec 2026 from the open PDF.
AM2019_MATHS = {1: (-6.4, 10.7), 2: (-4.8, 5.9), 3: (-4.6, 3.7), 4: (-4.3, 4.7), 5: (-4.0, 5.2), 6: (-2.7, 4.9), 7: (-2.0, 4.6)}


def closed():
    out, bad = {}, []

    def need(name, got, want, tol=0.006):
        out[name] = round(got, 4)
        if abs(got - want) > tol:
            bad.append(f"{name}: {got:.4f}, the specifications state {want}")

    # --- response-and-within-task-learning
    f = W.FAIL_LEARN
    need("R.success_over_failure_gain_at_p1", bonus(1.0) / f, 1.333)
    need("R.success_over_failure_gain_at_p0", bonus(0.0) / f, 2.667)
    need("R.failure_weight_that_equals_a_success_at_p1", bonus(1.0), 0.667)
    need("R.failure_weight_that_equals_a_success_at_p0", bonus(0.0), 1.333)
    for fl, want in ((f, -0.187), (0.0, -0.808), (0.9, 0.247), (1.3, 0.641), (1.5, 0.823)):
        need(f"R.failing_vs_easy_practice_gain_ratio_minus_1_at_failure_weight_{fl}", retrieved(0.1, fl) / retrieved(0.9, fl) - 1, want)
    out["R.expected_retrieved_factor_by_success_chance"] = {s: round(retrieved(s, f), 3) for s in (0, 0.1, 0.3, 0.5, 0.625, 0.7, 0.9, 1)}
    need("R.expected_retrieved_factor_max_at_s_0.625", retrieved(0.625, f), 0.760)
    need("R.expected_retrieved_factor_min_at_s_0", retrieved(0.0, f), 0.500)
    for gap, want_w, want_lift in ((0, 0.75, 0.0), (1, 0.616, 0.314), (2, 0.462, 0.774), (3, 0.315, 1.387)):
        ws, lift = weak_share(gap)
        need(f"R.blend_two_components_gap_{gap}_weak_share", ws, want_w)
        need(f"R.blend_two_components_gap_{gap}_logit_above_weakest", lift, want_lift)
        out[f"R.mean_rule_gap_{gap}_logit_above_weakest"] = round(1.6 * log(0.5 + 0.5 * exp(gap / 1.6)), 3)
    need("R.blend_three_components_gap_2_weak_share", weak_share(2, 3)[0], 0.364)
    # the gain line in ability logits per attempt, at rate 1, tau 0, limit 1.2, retrieved .72 (success chance .85)
    g = W.G_PRACTICE * sig(1.5) * retrieved(0.85, f)
    need("R.gain_line_level_units_per_attempt_before_the_room_term", g, 0.0246, 0.0005)
    for x, want in ((0.2, 0.131), (0.3, 0.076), (0.45, 0.040), (0.62, 0.020), (0.7, 0.014), (0.75, 0.011)):
        need(f"R.gain_line_ability_logit_per_attempt_at_level_over_limit_{x}", 1.6 * g * (1 - x) / (x * 1.2), want, 0.002)
    need("R.gain_line_ratio_level_.3_to_.7", ((1 - 0.3) / 0.3) / ((1 - 0.7) / 0.7), 5.444)

    # --- effort-state
    s2, e2, d2 = W.STATE_SD ** 2, W.ENGAGE_SD ** 2, W.DAILY_SD ** 2
    rho = 0.5 ** (1 / W.EFF_HALF)
    rho_e = 1 - (1 - 0.5 ** (1 / W.ENGAGE_HALF_LIFE)) / 5      # the weekly step spread over five school days
    need("E.day_state_carry_per_school_day", rho, 0.21)
    need("E.same_day_cross_subject_coupling_of_tau_three_terms_only", (s2 + e2) / (s2 + e2 + d2), 0.471)
    need("E.next_day_cross_subject_coupling_three_terms_only", (s2 * rho + e2 * rho_e) / (s2 + e2 + d2), 0.281)
    need("E.same_day_excess_three_terms_only", (s2 * (1 - rho) + e2 * (1 - rho_e)) / (s2 + e2 + d2), 0.190)
    need("E.same_day_excess_ten_day_state_three_terms_only", (s2 * (1 - 0.5 ** 0.1) + e2 * (1 - rho_e)) / (s2 + e2 + d2), 0.020)
    # Martin, Mansour & Malmberg (2020) Table 2 as the record quotes it (not re-read here): persistence variance by level
    lesson, day, week = 0.34, 0.01, 0.01
    need("E.source_same_day_cross_lesson_coupling_persistence", (day + week) / (lesson + day + week), 0.056)
    out["E.rapid_guess_chance_by_judged_chance"] = {e: round(sig(W.RG0 + W.RG_K * (0.4 - e)), 4) for e in (0.1, 0.3, 0.5, 0.7, 0.9)}
    need("E.rapid_guess_chance_at_judged_.1", sig(W.RG0 + W.RG_K * 0.3), 0.142)
    need("E.rapid_guess_chance_at_judged_.9", sig(W.RG0 + W.RG_K * -0.5), 0.0067, 0.0005)
    need("E.rapid_guess_odds_ratio_judged_.2_against_.9", exp(W.RG_K * 0.7), 16.44, 0.05)
    need("E.test_logit_fall_first_to_last_of_40_items", W.ZETA * W.STAMINA / 10 * 39, 0.312)
    for z, pos, want in ((0, 0, 0.0001), (0, 39, 0.0094), (-1, 0, 0.0014), (-1, 39, 0.0462), (-2, 0, 0.0102), (-2, 39, 0.1547)):
        tau_mean = W.V8F_BI * z - W.STAMINA * (pos - 19.5) / 10
        need(f"E.test_floor_share_importance_z_{z}_item_{pos + 1}", phi((-1.8 - tau_mean) / 0.6), want, 0.002)

    # --- summer-break
    brk = W.calendar(W.SUMMER_AT) - W.calendar(W.SUMMER_AT - 1)
    need("S.calendar_days_from_last_school_day_to_first", brk, 87, 0)
    out["S.atteberry_mceachin_2019_maths_sd_over_mean"] = {g_: round(sd / -m, 2) for g_, (m, sd) in AM2019_MATHS.items()}
    out["S.atteberry_mceachin_2019_maths_share_gaining_if_normal"] = {g_: round(phi(m / sd), 3) for g_, (m, sd) in AM2019_MATHS.items()}
    need("S.source_sd_over_mean_lowest_grade_3", min(sd / -m for m, sd in AM2019_MATHS.values()), 0.804)
    need("S.source_share_gaining_if_normal_grade_4", phi(-4.3 / 4.7), 0.180)
    # two spring and two autumn sittings with exchangeable errors and no true change: both autumn above both spring
    orders = list(itertools.permutations(range(4)))           # ranks of (S1, S2, F1, F2)
    need("S.double_riser_bound_one_sixth", sum(min(o[2], o[3]) > max(o[0], o[1]) for o in orders) / len(orders), 1 / 6, 1e-9)
    return out, bad


# -------------------------------------------------------------------------------------------------------- world helpers
def set_const(pairs):
    old = {k: getattr(W, k) for k in pairs}
    for k, v in pairs.items():
        setattr(W, k, v)
    return old


def run_days(seed, days, record_tau=False):
    """The world after `days` school days; with record_tau, each day's effort() draw per taught domain."""
    taus, eff = [], W.effort

    def eff_(w, idx, d):
        r = eff(w, idx, d)
        if record_tau and len(idx) == W.N_LEARNERS:
            taus.append((w.day, d, r.astype(np.float32)))
        return r

    W.effort = eff_
    try:
        w = W.build(seed)
        for _ in range(days):
            W.school_day(w)
    finally:
        W.effort = eff
    return w, taus


def pooled_r(P, Q):
    ok = np.isfinite(P) & np.isfinite(Q)
    return float((P[ok] * Q[ok]).sum() / np.sqrt((P[ok] ** 2).sum() * (Q[ok] ** 2).sum()))


def cross_subject(X, lag):
    """X: domain x day x learner, centred within learner and domain. The pooled correlation between one subject on a
    day and another subject `lag` school days later, averaged over ordered pairs of subjects."""
    nd = X.shape[1]
    return float(np.mean([pooled_r(X[a][:nd - lag], X[b][lag:]) for a in range(len(X)) for b in range(len(X)) if a != b]))


# ---------------------------------------------------------------------------------------------------------------- effort
def effort_case(seed, days, consts):
    old = set_const(consts)
    try:
        w, taus = run_days(seed, days, record_tau=True)
    finally:
        set_const(old)
    lg = {k: np.concatenate(v) for k, v in w.log.items() if k in ("learner", "day", "domain", "correct", "rt", "behav", "guess", "item", "comp")}
    dom = np.array([t[1] for t in taus])
    tv = np.stack([t[2] for t in taus]).astype(float)
    A = np.stack([tv[dom == d] for d in W.TAUGHT])
    X = A - A.mean(1, keepdims=True)
    tot = A.var()
    stu = A.mean((0, 1)).var()
    sxd = (A.mean(1) - A.mean((0, 1))).var()
    shared = np.mean([(X[a] * X[b]).mean() for a in range(len(X)) for b in range(len(X)) if a != b])  # day-level variance
    r = {"tau_variance_shares": {"student": round(stu / tot, 3), "student_x_subject": round(sxd / tot, 3),
                                 "shared_by_the_day's_subjects": round(shared / tot, 3),
                                 "subject_within_day": round(1 - (stu + sxd + shared) / tot, 3)},
         "tau_shared_share_of_within_learner_variance": round(shared / (tot - stu - sxd), 3),
         "tau_cross_subject_coupling": {k: round(cross_subject(X, k), 4) for k in (0, 1, 2, 5)},
         # the same subject k school days later (within learner): what a carry-over read on one subject's log sees
         "tau_same_subject_carry": {k: round(float(np.mean([pooled_r(X[a][:days - k], X[a][k:]) for a in range(len(X))])), 4) for k in (1, 2, 5)}}
    nl, nd = W.N_LEARNERS, days

    def grid(val, mask):
        G = np.full((len(W.TAUGHT), nd, nl), np.nan)
        for j, d in enumerate(W.TAUGHT):
            m = mask & (lg["domain"] == d)
            S, N = np.zeros((nd, nl)), np.zeros((nd, nl))
            np.add.at(S, (lg["day"][m], lg["learner"][m]), val[m])
            np.add.at(N, (lg["day"][m], lg["learner"][m]), 1)
            G[j] = np.where(N >= 2, S / np.maximum(N, 1), np.nan)
        return G - np.nanmean(G, 1, keepdims=True)

    allm = np.ones(len(lg["day"]), bool)
    dis = lg["guess"] & (lg["behav"] == 0)                     # tau under the floor, or the rapid-guess draw
    for name, val in (("disengaged_guess_share", dis), ("share_under_3s_and_wrong", (lg["rt"] < 3) & ~lg["correct"])):
        G = grid(val.astype(float), allm)
        r[name + "_cross_subject_coupling"] = {k: round(cross_subject(G, k), 4) for k in (0, 1, 2)}
    r["disengaged_guess_rate"] = round(float(dis.mean()), 4)
    fast = lg["rt"] < 3
    r["of_answers_under_3s"] = {"disengaged_guesses": round(float(dis[fast].mean()), 3), "gaming_harvest_protest": round(float((lg["guess"] & ~dis)[fast].mean()), 3),
                                "ordinary_answers": round(float((~lg["guess"])[fast].mean()), 3)}
    mc = w.item_mc[lg["item"]] & (lg["comp"] >= 0)
    r["accuracy_of_disengaged_guesses"] = {"multiple_choice": round(float(lg["correct"][dis & mc].mean()), 4),
                                           "constructed_response_single_component": round(float(lg["correct"][dis & ~mc & (lg["comp"] >= 0)].mean()), 4)}
    # the registered day-carry estimator (gap_carry.es_day_carry), read on this run's maths log
    import gap_carry as G_
    m = (lg["domain"] == W.MATHS) & (lg["comp"] >= 0)
    d_ = lg["day"][m].astype(np.int64)
    es = G_.es_day_carry(lg["learner"][m].astype(np.int64), d_, G_.calendar_days(d_, W.SUMMER_AT, W.SUMMER_DAYS),
                         lg["item"][m].astype(np.int64), lg["comp"][m].astype(np.int64), lg["correct"][m].astype(float))
    r["registered_day_carry_estimator"] = round(es["ES_day_carry_r"], 4)
    return r, w


def rapid_by_judged(seed, days, consts):
    """Practice attempts by the judged chance that enters the rapid-guess draw: the rate of disengaged guesses."""
    old = set_const(consts)
    ex, last = {"e": [], "tau": []}, {}
    exp_, att_ = W.v8e2_expectancy, W.attempt

    def e_(w, idx, d, p0):
        last["e"] = exp_(w, idx, d, p0)
        return last["e"]

    def a_(w, idx, d, k_short, e_comp, *a, **kw):
        n0 = len(w.log["learner"])
        last.pop("e", None)
        y = att_(w, idx, d, k_short, e_comp, *a, **kw)
        if len(w.log["learner"]) > n0:
            ex["e"].append(last.get("e", np.full(len(idx), np.nan)))
            ex["tau"].append(kw.get("tau", np.full(len(idx), np.nan)))
        return y

    W.v8e2_expectancy, W.attempt = e_, a_
    try:
        w, _ = run_days(seed, days)
    finally:
        W.v8e2_expectancy, W.attempt = exp_, att_
        set_const(old)
    e, tau = np.concatenate(ex["e"]), np.concatenate(ex["tau"])
    dis = np.concatenate(w.log["guess"]) & (np.concatenate(w.log["behav"]) == 0)
    out = {}
    for lo, hi in ((0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 1.01)):
        b = np.isfinite(e) & (e >= lo) & (e < hi)
        out[f"judged {lo}-{min(hi, 1.0)}"] = {"attempts": int(b.sum()), "disengaged_guess_rate": round(float(dis[b].mean()), 4),
                                               "of_which_tau_under_floor": round(float((dis & (tau < -1.8))[b].mean()), 4)}
    # within a sitting (one learner, day and subject, in log order): what follows a disengaged guess
    who, day, dom = (np.concatenate(w.log[k]).astype(np.int64) for k in ("learner", "day", "domain"))
    other = np.concatenate(w.log["guess"]) & ~dis               # gamed, harvested and protest attempts: left out
    key = (who * (days + 1) + day) * 8 + dom
    o = np.argsort(key, kind="stable")
    k_, g_, o_ = key[o], dis[o], other[o]
    same = k_[1:] == k_[:-1]
    after_guess = same & g_[:-1] & ~o_[1:]
    after_engaged = same & ~g_[:-1] & ~o_[:-1] & ~o_[1:]
    out["within_a_sitting"] = {"pairs_after_a_disengaged_guess": int(after_guess.sum()),
                               "next_answer_engaged_after_a_disengaged_guess": round(float((~g_[1:][after_guess]).mean()), 4),
                               "disengaged_guess_after_an_engaged_answer": round(float(g_[1:][after_engaged].mean()), 4),
                               "disengaged_guess_rate": round(float(dis.mean()), 4)}
    return out


def part_rapid(seeds, days=180):
    res = {}
    for name, consts in (("form", {}), ("null_no_rapid_rule", {"RG0": -50.0})):
        for s in seeds:
            res[f"{name} seed {s}"] = rapid_by_judged(s, days, consts)
            print(name, s, json.dumps(res[f"{name} seed {s}"]["within_a_sitting"]), flush=True)
    return res


def test_position(seed_world):
    """A 40-item maths test on fresh items at the end of the run: accuracy in the first and last ten places."""
    out = {}
    for name, stam in (("form", W.STAMINA), ("no_stamina", 0.0)):
        old = set_const({"STAMINA": stam})
        try:
            bw = copy.deepcopy(seed_world)
            bw.rng = np.random.default_rng([int(seed_world.seed), 9951])
            y, _ = W.test_score(bw, W.MATHS, n_items=40, raw=True)
        finally:
            set_const(old)
        out[name] = {"first_ten": round(float(y[:, :10].mean()), 4), "last_ten": round(float(y[:, 30:].mean()), 4)}
    fm = seed_world.f_m
    out["importance_belief_f_m"] = {"mean": round(float(fm.mean()), 3), "sd": round(float(fm.std()), 3)}
    return out


def part_effort(seeds, days=180):
    res = {}
    for name, consts in (("form", {}), ("null_no_state", {"STATE_SD": 0.0, "ENGAGE_SD": 0.0}), ("rival_ten_day_state", {"EFF_HALF": 10.0})):
        for s in seeds:
            r, w = effort_case(s, days, consts)
            res[f"{name} seed {s}"] = r
            print(name, s, json.dumps(r), flush=True)
            if name == "form" and s == seeds[0]:
                res["test_position seed %d" % s] = test_position(w)
    return res


# -------------------------------------------------------------------------------------------------------------- response
def part_response(seeds, day=60, k=1):
    """Maths component 1 (taught from day 45) on day 60. (a) the gain line by outcome on the second of two back-to-back
    attempts; (b) ten practice attempts with every item made 3 logits easier or 6 logits harder, under the coded
    failure weight and four others, clean (no help, no rapid guessing, effort fixed) and in the full world."""
    res = {}
    n, idx = W.N_LEARNERS, np.arange(W.N_LEARNERS)
    ks, ec = np.full(n, k), np.full(n, -1)
    for s in seeds:
        w, _ = run_days(s, day)
        W.decay_to(w, W.calendar(w.day))
        stash, obs = {}, W.RSP.observed

        def obs_(q, mc, *a, **kw):
            stash["p"] = obs(q, mc, *a, **kw)
            return stash["p"]

        W.RSP.observed = obs_
        try:
            ww = copy.deepcopy(w)
            W.attempt(ww, idx, 0, ks, ec, log=False, tau=np.zeros(n), help_ok=False, fmt="cr")
            th0, L = ww.theta[:, k].copy(), ww.limit()[:, k]
            y = W.attempt(ww, idx, 0, ks, ec, log=False, tau=np.zeros(n), help_ok=False, fmt="cr")
        finally:
            W.RSP.observed = obs
        p = stash["p"]
        rel = (ww.theta[:, k] - th0) / (W.G_PRACTICE * W.rate(ww) * sig(1.5) * np.maximum(1e-9, 1 - th0 / L))
        line = {}
        for lo, hi in ((0.3, 0.5), (0.5, 0.7), (0.7, 0.9), (0.9, 1.01)):
            b = (p >= lo) & (p < hi)
            if (b & y).sum() > 20 and (b & ~y).sum() > 20:
                line[f"p {lo}-{min(hi, 1.0)}"] = {"after_success": round(float(np.median(rel[b & y])), 3), "after_failure": round(float(np.median(rel[b & ~y])), 3),
                                                  "ratio": round(float(np.median(rel[b & y]) / np.median(rel[b & ~y])), 2)}
        res[f"gain_line_over_base seed {s}"] = line
        off, iev = {"v": 0.0}, W.item_eta_v
        W.item_eta_v = lambda w_, A, item, var: iev(w_, A, item, var) + off["v"]
        A0 = W.ability(w.theta[:, k])
        sub = (w.theta[:, k] / w.limit()[:, k]) < 0.5           # learners below half the limit: not in the known state

        def arm(shift, fail, clean):
            old = set_const({"FAIL_LEARN": fail})
            try:
                a = copy.deepcopy(w)
                off["v"] = shift
                acc = [W.attempt(a, idx, 0, ks, ec, **(dict(log=False, help_ok=False, tau=np.zeros(n)) if clean else dict(log=False)))[sub].mean()
                       for _ in range(10)]
                off["v"] = 0.0
                chk = np.mean([W.attempt(a, idx, 0, ks, ec, learn=False, log=False, help_ok=False, tau=np.zeros(n), fmt="cr")[sub].mean()
                               for _ in range(10)])
            finally:
                off["v"] = 0.0
                set_const(old)
            return float(np.mean(acc)), (W.ability(a.theta[:, k]) - A0)[sub], float(chk)

        res[f"check_accuracy_before_practice seed {s}"] = round(float(np.mean([
            W.attempt(copy.deepcopy(w), idx, 0, ks, ec, learn=False, log=False, help_ok=False, tau=np.zeros(n), fmt="cr")[sub].mean() for _ in range(10)])), 3)
        try:
            for clean in (True, False):
                for fail in (W.FAIL_LEARN, 0.0, 0.9, 1.3, 1.5):
                    e, h = arm(+3.0, fail, clean), arm(-6.0, fail, clean)
                    d = h[1] - e[1]
                    res[f"{'clean' if clean else 'full world'}, failure weight {fail} seed {s}"] = {
                        "learners": int(sub.sum()), "practice_accuracy_easy": round(e[0], 3), "practice_accuracy_failing": round(h[0], 3),
                        "gain_logit_easy": round(float(e[1].mean()), 3), "gain_logit_failing": round(float(h[1].mean()), 3),
                        "failing_minus_easy_logit": round(float(d.mean()), 3), "se": round(float(d.std() / sqrt(sub.sum())), 4),
                        "R_failing_over_easy_minus_1": round(float(h[1].mean() / e[1].mean() - 1), 3),
                        "check_accuracy_easy": round(e[2], 3), "check_accuracy_failing": round(h[2], 3)}
        finally:
            W.item_eta_v = iev
        res[f"hyperedge_sizes seed {s}"] = sorted({len(c[1]) for c in w.hyper})
        print("response", s, "done", flush=True)
    return res


# ---------------------------------------------------------------------------------------------------------------- summer
def part_summer(seeds, sittings=24):
    res = {}
    for s in seeds:
        w = W.build(s)

        def escore(ww):
            out = []
            for r in range(sittings):
                bw = copy.deepcopy(ww)
                bw.rng = np.random.default_rng([s, 9950, r])
                out.append(W.test_score(bw, W.MATHS, form=1301, upto=3))
            return np.mean(out, 0)

        def sit(ww, form, occ, r):
            bw = copy.deepcopy(ww)
            bw.rng = np.random.default_rng([s, 9960, r])
            return W.test_score(bw, W.MATHS, form=form, upto=3, occ_cal=occ)

        E0 = escore(w)
        for _ in range(W.SUMMER_AT):
            W.school_day(w)
        c_last, c_back = W.calendar(W.SUMMER_AT - 1), W.calendar(W.SUMMER_AT)
        b = copy.deepcopy(w)
        W.decay_to(b, c_last + 3)                               # the state a plain weekend would leave
        Eb = escore(b)
        S1, S2 = sit(b, 1301, c_last - 1, 1), sit(b, 1302, c_last, 2)
        ks = [W.comp(W.MATHS, q) for q in range(4)]
        Ab = W.ability(b.theta[:, ks])
        for name, use, cons in (("form", 0, {}), ("rival_summer_use_as_coded", 1, {}), ("rival_summer_use_rate_4_gain_.2", 1, {"US_RATE": 4.0, "US_G": 0.2}),
                                ("rival_summer_use_rate_16_gain_.1", 1, {"US_RATE": 16.0, "US_G": 0.1})):
            old = set_const({"SUMMER_USE": use, **cons})
            try:
                a = copy.deepcopy(w)
                W.decay_to(a, c_back)
            finally:
                set_const(old)
            dA = W.ability(a.theta[:, ks]) - Ab
            d = escore(a) - Eb
            F1, F2 = sit(a, 1301, c_back, 3), sit(a, 1302, c_back + 1, 4)
            res[f"{name} seed {s}"] = {
                "change_in_ability_logit_by_component_first_to_last_taught": [round(float(x), 3) for x in dA.mean(0)],
                "share_of_gain_above_start_lost_by_component": [round(float(x), 3) for x in
                                                                1 - (a.theta[:, ks] - w.theta0[:, ks]).mean(0) / (b.theta[:, ks] - w.theta0[:, ks]).mean(0)],
                "last_minus_first_taught_logit": round(float((dA[:, 3] - dA[:, 0]).mean()), 3),
                "share_of_learners_whose_last_taught_loses_more": round(float((dA[:, 3] < dA[:, 0]).mean()), 3),
                "expected_score_mean_change_in_spring_sd": round(float(d.mean() / Eb.std(ddof=1)), 3),
                "expected_score_sd_of_change_over_abs_mean": round(float(d.std(ddof=1) / abs(d.mean())), 2),
                "share_whose_expected_score_rises": round(float((d > 0).mean()), 3),
                "share_whose_level_rises_mean_of_four_components": round(float((dA.mean(1) > 0).mean()), 3),
                "loss_over_year_gain_expected_score": round(float(-d.mean() / (Eb - E0).mean()), 3),
                "one_sitting_each_side_share_rising": round(float((F1 > S1).mean()), 3),
                "two_sittings_each_side_double_risers": round(float((np.minimum(F1, F2) > np.maximum(S1, S2)).mean()), 3),
                "two_sittings_each_side_double_fallers": round(float((np.maximum(F1, F2) < np.minimum(S1, S2)).mean()), 3)}
            print(name, s, json.dumps(res[f"{name} seed {s}"]), flush=True)
        res[f"correlation_of_the_two_spring_sittings seed {s}"] = round(float(np.corrcoef(S1, S2)[0, 1]), 3)
        lp = w.last_prac[:, ks]
        res[f"days_since_last_practice_at_the_break_median_by_component seed {s}"] = [float(x) for x in np.nanmedian(np.where(lp >= 0, c_last - lp, np.nan), 0)]
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("part", choices=("closed", "response", "effort", "rapid", "summer"))
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.part == "closed":
        res, bad = closed()
    else:
        res, bad = {"response": part_response, "effort": part_effort, "rapid": part_rapid, "summer": part_summer}[a.part](a.seeds), []
    text = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(text + "\n")
    if a.part == "closed" or not a.out:
        print(text)
    for b in bad:
        print("FAIL", b)
    print("c1_signature_cases", a.part, "FAILED" if bad else "ok")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
