#!/usr/bin/env python3
"""The worked cases behind three C1 specifications (model/out/audit/c1-drafts-2026-12-25/): response-and-within-task-
learning, effort-state and summer-break. Every size those files state is printed here, so a reader can check it.

    python3 checks/c1_signature_cases.py closed      # arithmetic on world.py's constants and small seeded normal cases;
                                                     # about a second; exit 1 if a stated size no longer follows
    python3 checks/c1_signature_cases.py response_obs  # S1 and S2 on a fresh-item check against a no-practice arm,
                                                       # over the ranges of the failure weight, RE_C, RG0 and RG_K
    python3 checks/c1_signature_cases.py effort_obs    # same-day coupling with class-by-day means removed, on 180 days
                                                       # and 20-day windows; guesses within sittings; the fall along a
                                                       # test on scores; form, nulls, rivals and in-range values
    python3 checks/c1_signature_cases.py summer_obs    # the break on topic scores and totals from two sittings a side
    python3 checks/c1_signature_cases.py response | effort | rapid | summer   # the first draft's latent readings
    python3 checks/c1_signature_cases.py process_obs   # second wave: failing arm against an arm at one success in two
    python3 checks/c1_signature_cases.py blend_obs     # second wave: which composite tasks gain from training which component
    python3 checks/c1_signature_cases.py fatigue_obs   # second wave: falls across two subjects; blocks; a test that does not count
    python3 checks/c1_signature_cases.py use_obs       # second wave: topic score change on logged summer use (withdrawn)
    python3 checks/c1_signature_cases.py prompt_obs    # after the reviews: randomly prompted topics over the break
    python3 checks/c1_signature_cases.py <part> --seeds 0 1 --out FILE.json

The decision lines in the three files come from the `_obs` parts (added after the two reviews of 25 Dec), which read
what the named designs would observe. The world parts run the simulator itself on world.py's defaults (the release
base), 1500 learners, one process: response_obs about 80 s a seed, summer_obs about 40 s, effort_obs about 40 s a case
(twelve cases) on an idle core. They also read latent quantities (tau, theta), so they are derivations of what the
code predicts, not tests against data. No held-out statistic is computed or printed.

The second-wave parts (about 40 s, 25 s, 50 s and 40 s a seed) were tried on seed 0, their lines written down, and
then run once on seeds 5 and 6 (commit 3fdd798). After two reviews of that commit process_obs and fatigue_obs were
redesigned and prompt_obs added (50 s a seed); those three were tried on seeds 0 and 5 (fatigue_obs also on 6) and
run once on seeds 10 and 11, which is what their case files hold. blend_obs and use_obs files hold seeds 5 and 6;
use_obs's statistic is withdrawn (summer-break.md, section 8).

Not a test_ file: nothing here gates a change. `closed` is the part that can fail and the only part sized for CI.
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

    # after the reviews: R at the success rates the world's two arms reach (.82 easy, .38 failing; clean), by the failure
    # weight and RE_C over RE_C's range. R = retrieved(.38) / retrieved(.82) - 1.
    def r_at(fl, c):
        rt = lambda s_: s_ * bonus(s_, c) + (1 - s_) * fl
        return rt(0.38) / rt(0.82) - 1
    out["R.clean_R_at_success_.82_and_.38_by_RE_C_and_failure_weight"] = {
        f"RE_C {c}": {f"weight {fl}": round(r_at(fl, c), 3) for fl in (0.0, 0.5, 0.9, 1.3)} for c in (0.5, 1.0, 2.0)}
    need("R.form_at_RE_C_2_reads_above_weight_.9_at_RE_C_.5", r_at(0.5, 2.0) - r_at(0.9, 0.5), 0.045, 0.01)
    need("R.errorless_highest_over_RE_C_range", max(r_at(0.0, c) for c in (0.5, 1.0, 2.0)), -0.237, 0.01)
    need("R.form_lowest_over_RE_C_range", min(r_at(0.5, c) for c in (0.5, 1.0, 2.0)), -0.123, 0.01)
    # a gain c common to both arms (retest, regression to the mean) pulls a ratio toward 0: easy-arm gain .30
    out["R.ratio_read_with_a_common_gain_added_to_both_arms"] = {
        f"true R {R}": {f"common {c}": round((0.30 * (1 + R) + c) / (0.30 + c) - 1, 2) for c in (0, 0.1, 0.2, 0.3)} for R in (-0.6, -0.27, -0.05)}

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
    # after the reviews: the three-term profile over the constants' ranges. C_k is the coupling of two subjects k school
    # days apart; the carry ratio (C1 - C2) / (C0 - C1) is the day state's carry only where the episode adds little.
    def three(sd_s, sd_e, sd_d, r=rho):
        a2, b2, c2 = sd_s ** 2, sd_e ** 2, sd_d ** 2
        c = [(a2 * r ** k_ + b2 * rho_e ** k_) / (a2 + b2 + c2) for k_ in (0, 1, 2)]
        return {"C0": round(c[0], 3), "C0_minus_C1": round(c[0] - c[1], 3), "carry_ratio": round((c[1] - c[2]) / (c[0] - c[1]), 2)}
    out["E.three_term_profile_over_the_ranges"] = {
        "defaults": three(0.3, 0.3, 0.45), "ten-day state": three(0.3, 0.3, 0.45, 0.5 ** 0.1), "episode only": three(0.0, 0.3, 0.45),
        "STATE_SD .15": three(0.15, 0.3, 0.45), "STATE_SD .07": three(0.07, 0.3, 0.45), "DAILY_SD .75": three(0.3, 0.3, 0.75),
        "DAILY_SD .15": three(0.3, 0.3, 0.15), "ENGAGE_SD 1.0": three(0.3, 1.0, 0.45), "ENGAGE_SD .15": three(0.3, 0.15, 0.45),
        "STATE_SD .15, DAILY_SD .75": three(0.15, 0.3, 0.75), "STATE_SD .07, ENGAGE_SD 1.0": three(0.07, 1.0, 0.45),
        "EFF_HALF .23": three(0.3, 0.3, 0.45, 0.5 ** (1 / 0.23)), "EFF_HALF .63": three(0.3, 0.3, 0.45, 0.5 ** (1 / 0.63))}
    need("E.three_term_carry_ratio_defaults", three(0.3, 0.3, 0.45)["carry_ratio"], 0.23, 0.011)
    need("E.three_term_carry_ratio_ten_day_state", three(0.3, 0.3, 0.45, 0.5 ** 0.1)["carry_ratio"], 0.94, 0.011)
    # Martin et al. (2015) Table 1 as model/constants.yaml (STATE_SD) quotes it, read level PARTIAL there, not re-read
    # here: variance within day / between days / between weeks, item mean and persistence
    need("E.source_2015_same_day_coupling_item_mean", (0.03 + 0.07) / (0.24 + 0.03 + 0.07), 0.294)
    need("E.source_2015_same_day_coupling_persistence", (0.02 + 0.06) / (0.28 + 0.02 + 0.06), 0.222)
    need("E.source_2015_day_part_of_the_shared_variance_item_mean", 0.03 / 0.10, 0.30)
    need("E.source_2015_day_part_of_the_shared_variance_persistence", 0.02 / 0.08, 0.25)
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
    # after the reviews
    # an artefact that is not the same for every topic: constructed response, spring scores .8 (first topic) and .5
    # (last), autumn rapid guesses on 3% and 15% of items, no loss of knowledge
    need("S.D_from_autumn_guessing_alone", (lgt_(0.5 * 0.85) - lgt_(0.5)) - (lgt_(0.8 * 0.97) - lgt_(0.8)), -0.158)
    # losses of one sign, no riser: SD / mean of a lognormal loss with log SD s is sqrt(exp(s^2) - 1)
    out["S.sd_over_mean_of_lognormal_losses_nobody_gains"] = {s_: round(sqrt(exp(s_ * s_) - 1), 2) for s_ in (0.5, 0.7, 0.8, 0.9, 1.0)}
    need("S.sd_over_mean_lognormal_log_sd_.7", sqrt(exp(0.49) - 1), 0.795)
    # leftover error in each score (RIT points) that alone brings the source's ratio down to a given value:
    # SD_true^2 = SD^2 - 2 e^2
    out["S.atteberry_mceachin_leftover_error_per_score_that_brings_the_ratio_to_.77"] = {
        g_: round(sqrt(max(0.0, sd * sd - (0.77 * m) ** 2) / 2), 1) for g_, (m, sd) in AM2019_MATHS.items()}
    # double risers with no true change when the two sittings of a side share part of their error, when the sides
    # differ in error, and in a group chosen on its spring score (normal scores, seeded; reliability .87)
    rg = np.random.default_rng(20261225)
    n_ = 400000

    def dr(share=0.0, ratio=1.0, lowest_third=False, rel=0.87):
        ev = (1 - rel) / rel
        t = rg.normal(0, 1, n_)
        us, uf = rg.normal(0, sqrt(ev * share), (2, n_))
        e_ = rg.normal(0, sqrt(ev * (1 - share)), (4, n_))
        s1, s2_, f1, f2 = t + us + e_[0], t + us + e_[1], t + uf + ratio * e_[2], t + uf + ratio * e_[3]
        m = (s1 + s2_) <= np.quantile(s1 + s2_, 1 / 3) if lowest_third else np.ones(n_, bool)
        return float((np.minimum(f1, f2) > np.maximum(s1, s2_))[m].mean())
    need("S.double_risers_no_change_independent_errors_all_learners", dr(), 1 / 6, 0.003)
    out["S.double_risers_no_change_by_share_of_error_shared_within_a_side"] = {sh: round(dr(share=sh), 3) for sh in (0.1, 0.2, 0.3, 0.4, 0.5)}
    out["S.double_risers_no_change_autumn_error_sd_twice_spring"] = round(dr(ratio=2.0), 3)
    out["S.double_risers_no_change_lowest_third_on_spring_scores"] = round(dr(lowest_third=True), 3)

    # ------------------------------------------------------------------ second wave: the pairs the drafts left open
    # response, against "a failure teaches as much as a success or more". Arms: nearly always failing, and success .5.
    # The bonus on a success is exactly 1 at p = .5, so RE_C drops out of the half arm and Q = 2 F / (1 + F).
    for c in (0.5, 1.0, 2.0):
        need(f"P.bonus_at_success_chance_.5_RE_C_{c}", bonus(0.5, c), 1.0, 1e-12)
    for fl, want in ((0.0, 0.0), (0.5, 0.667), (0.9, 0.947), (1.3, 1.130)):
        need(f"P.Q_failing_over_half_arm_at_failure_weight_{fl}", q_closed(fl, 1.0), want)
        need(f"P.Q_does_not_move_with_RE_C_at_failure_weight_{fl}", q_closed(fl, 2.0) - q_closed(fl, 0.5), 0.0, 1e-12)
    # with the failing arm succeeding on .03 and a variance of .08 in the chance that enters the bonus (the world's
    # half arm: misconception errors and confusions leave that chance well away from the observed .5)
    qv = {fl: [q_closed(fl, c, 0.03, 0.08) for c in (0.5, 1.0, 2.0)] for fl in (0.5, 0.9)}
    out["P.Q_with_success_.03_and_variance_.08_over_RE_C"] = {f"weight {fl}": [round(x, 3) for x in v] for fl, v in qv.items()}
    need("P.Q_form_highest_over_RE_C", max(qv[0.5]), 0.790)
    need("P.Q_weight_.9_lowest_over_RE_C", min(qv[0.9]), 0.987)
    # the old statistic for contrast: easy arm (.82) against failing arm (.38), the form at RE_C 2 against .9 at RE_C .5
    need("P.old_R_overlap_form_RE_C_2_minus_weight_.9_RE_C_.5", r_at(0.5, 2.0) - r_at(0.9, 0.5), 0.045, 0.01)
    # a plain artefact: the failing arm tries less on the check. A share r of rapid guesses on a constructed-response
    # check at score .4 lowers the check logit; divided by the half arm's gain (.27) it is the fall in Q
    for r_, want in ((0.01, -0.062), (0.03, -0.187)):
        need(f"P.fall_in_Q_from_check_rapid_guess_share_{r_}_in_the_failing_arm_only", (lgt_(0.4 * (1 - r_)) - lgt_(0.4)) / 0.27, want)
    se_q = lambda n_, q_=0.93, gh=0.27, var=0.7: sqrt(var * (1 + q_ * q_ + (1 - q_) ** 2) / n_) / gh
    need("P.se_of_Q_at_8500_learners_an_arm", se_q(8500), 0.046, 0.001)
    need("P.se_of_Q_at_20000_learners_an_arm", se_q(20000), 0.030, 0.001)
    # response, against a task-specific rule. A worked two-component task j has level kappa_j min + (1 - kappa_j) mean.
    # Weak component at .11 of the limit and strong at .55; ten attempts raise the weak one's own ability by 1.0 logit
    # and the strong one's by .19 (the world's day-20 values). d(kappa) = logit after training the weak component minus
    # logit after training the strong one; load is left out (it is over capacity on every task there).
    a0, b0 = 0.11, 0.55
    a1, b1 = a0 * exp(1.0 / 1.6), b0 * exp(0.19 / 1.6)
    lev = lambda k_, a_, b_: k_ * min(a_, b_) + (1 - k_) * (a_ + b_) / 2
    d_k = lambda k_: 1.6 * (log(lev(k_, a1, b0)) - log(lev(k_, a0, b1)))
    need("B.d_form_every_task", d_k(0.5), 0.330, 0.01)
    need("B.d_min_task", d_k(1.0), 1.0, 0.001)
    need("B.d_mean_task", d_k(0.0), 0.056, 0.01)
    sd_ = lambda ks_: float(np.std([d_k(k_) for k_ in ks_], ddof=1))
    need("B.H_form", sd_([0.5] * 10), 0.0, 1e-12)
    need("B.H_two_of_ten_tasks_min", sd_([1, 1] + [0] * 8), 0.398, 0.01)
    need("B.H_weights_spread_SD_.21", sd_(np.linspace(0.5 - 0.21 * sqrt(3), 0.5 + 0.21 * sqrt(3), 10)), 0.206, 0.01)
    need("B.H_from_task_discrimination_sd_.3_alone_at_mean_d_.12", 0.3 * 0.12, 0.036, 1e-9)
    need("B.error_sd_of_H_squared_at_6000_answers_a_task_an_arm", sqrt(2 / 9) * (2 / (6000 * 0.24)), 0.00065, 0.0001)
    # effort, per-learner fatigue on scores: the partial correlation of two subjects' falls grows with the number of
    # sittings T as (sd of the fall at 16 sittings / sd at T)^2. World values at 16 sittings: trait .21, form .05,
    # sd of the fall .043 (16), .077 (4), .149 (1). Learners for 3 standard errors either side of the midway line.
    for T, sd_t, want_gap, want_n in ((16, 0.043, 0.16, 1410), (4, 0.077, 0.050, 14500), (1, 0.149, 0.0133, 203000)):
        gap = (0.21 - 0.05) * (0.043 / sd_t) ** 2
        need(f"F.trait_minus_form_partial_r_at_{T}_sittings", gap, want_gap, 0.002)
        need(f"F.learners_for_3_se_either_side_at_{T}_sittings", (6 / gap) ** 2, want_n, 0.04 * want_n)
    # effort, low stakes: with a share LOW_STOP barely trying on the sitting that does not count, the floor share
    # rises by LOW_STOP x (1 - the share already there, .017)
    for st_, want in ((0.05, 0.049), (0.10, 0.098)):
        need(f"F.low_stakes_rise_in_floor_share_LOW_STOP_{st_}", st_ * (1 - 0.017), want, 0.001)
    need("F.low_stakes_learners_for_3_se_above_the_line", 1500 * (0.0065 / ((0.049 - 0.025) / 3)) ** 2, 990, 30)
    # summer, with a log of use: the slope's standard error was .0018 at 1,500 learners with 4 uses each on average;
    # the line is .003, the form 0 and the coded rival .0055: learners for 3 standard errors either side of the line
    need("U.learners_for_3_se_between_form_and_line", 1500 * (0.0018 / (0.003 / 3)) ** 2, 4860, 10)
    need("U.learners_for_3_se_between_line_and_coded_rival", 1500 * (0.0019 / ((0.0055 - 0.003) / 3)) ** 2, 7800, 100)
    need("U.learners_if_a_quarter_as_many_uses_are_logged", 1500 * (0.0039 / (0.003 / 3)) ** 2, 22800, 100)

    # ------------------------------------------------------------ after the reviews of 3fdd798 (second revision)
    # S4 with engaged attempts equalised by design: half-arm gain .23, line .89
    need("P.se_of_Q_at_30000_learners_an_arm_revised_design", se_q(30000, 0.89, 0.23), 0.028, 0.001)
    # the step-level signature (S6, reworked): ten K = .19 / F logits; both arms make one step attempt after each failed
    # task, so the form's difference is 10 K (a - F) x (difference in step success rates), a at most (1 + RE_C) / (1 + RE_C / 2)
    need("P.S6_form_largest_value_step_success_within_.05_RE_C_2", (0.19 / 0.5) * ((1 + 2.0) / (1 + 2.0 / 2) - 0.5) * 0.05, 0.019, 0.0005)
    need("P.S6_rival_if_a_repair_is_worth_one_failed_step_ten_tasks", (0.19 / 0.5) * W.FAIL_LEARN, 0.19, 1e-9)
    need("P.S5_two_sided_5pc_point_of_a_correlation_over_ten_tasks", 2.306 / sqrt(8 + 2.306 ** 2), 0.632, 0.001)
    # effort, the day state lowers the ceiling: P = (1 - c) logistic(eta) on a low day, c set so that an item of pass
    # rate .7 falls by ZETA x STATE_SD = .12 logits, as under the form. Fall on easy (.9) and hard (.4) items; ratio G.
    fall_c = lambda p_, c_: lgt_(p_) - lgt_((1 - c_) * p_)
    lo_, hi_ = 0.0, 0.2
    for _ in range(60):
        mid_ = (lo_ + hi_) / 2
        lo_, hi_ = (mid_, hi_) if fall_c(0.7, mid_) < W.ZETA * W.STATE_SD else (lo_, mid_)
    c_low = (lo_ + hi_) / 2
    need("E.ceiling_rival_c_for_a_low_day_one_sd", c_low, 0.0368, 0.001)
    need("E.ceiling_rival_logit_fall_easy_items_.9", fall_c(0.9, c_low), 0.324, 0.005)
    need("E.ceiling_rival_logit_fall_hard_items_.4", fall_c(0.4, c_low), 0.062, 0.003)
    need("E.ceiling_rival_G_easy_fall_over_hard_fall", fall_c(0.9, c_low) / fall_c(0.4, c_low), 5.25, 0.15)
    need("E.form_G_easy_fall_over_hard_fall", 1.0, 1.0, 1e-12)
    # leftover unflagged guesses on a low day lower every pass rate by the same factor, which is the ceiling rival's
    # form: with a share g of the form's fall coming that way, G = 1 + g (5.25 - 1) to first order
    need("E.G_under_the_form_if_a_fifth_of_the_low_day_fall_is_unflagged_guesses", 1 + 0.2 * (fall_c(0.9, c_low) / fall_c(0.4, c_low) - 1), 1.85, 0.05)
    # effort and attention as two states: under the form a session's effort moves response time and guessing
    # together in one direction. d ln(rt) / d tau at tau 0, and the share of answers in the slow tenth after a fall
    # of one within-learner SD of tau (.62), response-time log SD RT_SD
    dln = 0.4 * sig(1.5) * (1 - sig(1.5)) / (0.6 + 0.4 * sig(1.5))
    need("E.form_d_log_response_time_per_unit_tau", dln, 0.064, 0.002)
    need("E.form_slow_tenth_share_after_tau_falls_.62", 1 - phi(1.2816 + dln * 0.62 / W.RT_SD), 0.079, 0.003)
    # S3 as revised (random prompts): se of one draw .0028 at 1,500 learners, line .0025, form 0, coded rival .005
    need("U.learners_for_3_se_either_side_random_prompt_design", 1500 * (0.0028 / (0.0025 / 3)) ** 2, 16934, 50)
    # task-level value: the record's source gives a within-child slope of .078 to .100; line .04; child-task pairs
    # for 3 standard errors either side (standardised slope, se = 1 / sqrt(pairs))
    need("E.task_value_pairs_for_3_se_either_side", (3 / 0.038) ** 2, 6230, 50)
    return out, bad


def lgt_(p):
    return log(p / (1 - p))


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


# ============================================================================================ the observed statistics
# Added after the two reviews of 25 Dec: every size a draft uses as a decision line is read here on the statistic its
# design names (a score on fresh items, a log's flags), across the ranges in model/constants.yaml as well as at the
# defaults. The parts above read latent quantities and are kept as the derivations they are.
def lgt(p):
    return float(np.log(p / (1 - p)))


def part_response_obs(seeds, day=60, k=1, reps=20):
    """S1 and S2 on the check the design names: fresh items of the component, unaided (test_score(comps=[k])), with
    gains taken against a no-practice arm. Failure weight, RE_C and the rapid-guess constants are varied over their
    ranges; 'clean' is no help, no rapid guessing, effort fixed at 0."""
    res = {}
    n, idx = W.N_LEARNERS, np.arange(W.N_LEARNERS)
    ks, ec = np.full(n, k), np.full(n, -1)
    for s in seeds:
        w, _ = run_days(s, day)
        W.decay_to(w, W.calendar(w.day))
        sub = (w.theta[:, k] / w.limit()[:, k]) < 0.5
        A0 = W.ability(w.theta[:, k])
        off, iev = {"v": 0.0}, W.item_eta_v
        W.item_eta_v = lambda w_, A, item, var: iev(w_, A, item, var) + off["v"]

        def fresh(a):
            v = []
            for r in range(reps):
                c = copy.copy(a)
                c.rng = np.random.default_rng([s, 5, r])
                v.append(W.test_score(c, W.MATHS, n_items=40, comps=[k], form=500 + r, occ_cal=9000 + r)[sub])
            return np.mean(v, 0)                                   # each learner's mean score over the forms

        def arm(shift, consts, clean):
            old = set_const(consts)
            try:
                a = copy.deepcopy(w)
                off["v"] = shift
                kw = dict(log=False, help_ok=False, tau=np.zeros(n)) if clean else dict(log=False)
                acc = float(np.mean([W.attempt(a, idx, 0, ks, ec, **kw)[sub].mean() for _ in range(10)]))
            finally:
                off["v"] = 0.0
                set_const(old)
            return acc, float((W.ability(a.theta[:, k]) - A0)[sub].mean()), fresh(a)

        try:
            f0 = fresh(w)
            base = lgt(f0.mean())
            res[f"no_practice_arm seed {s}"] = {"learners": int(sub.sum()), "fresh_item_score": round(float(f0.mean()), 3)}
            cases = [(f"failure weight {f}", {"FAIL_LEARN": f}, c, -6.0) for c in (False, True) for f in (0.0, 0.5, 0.9, 1.3)]
            cases += [(f"failure weight {f}, RE_C {r}", {"FAIL_LEARN": f, "RE_C": r}, c, -6.0) for c in (False, True) for r in (0.5, 2.0) for f in (0.0, 0.5, 0.9)]
            cases += [(f"failure weight {f}, RG0 -2, RG_K 8", {"FAIL_LEARN": f, "RG0": -2.0, "RG_K": 8.0}, False, -6.0) for f in (0.0, 0.5, 0.9)]
            cases += [(f"failure weight {f}, RE_C 0.5, RG0 -2, RG_K 8", {"FAIL_LEARN": f, "RE_C": 0.5, "RG0": -2.0, "RG_K": 8.0}, False, -6.0) for f in (0.0, 0.5)]
            cases += [(f"failure weight {f}, RE_C 2.0, RG0 -5.5, RG_K 2", {"FAIL_LEARN": f, "RE_C": 2.0, "RG0": -5.5, "RG_K": 2.0}, False, -6.0) for f in (0.0, 0.5)]
            cases += [(f"failure weight {f}, failing arm 12 logits harder", {"FAIL_LEARN": f}, c, -12.0) for c in (False, True) for f in (0.0, 0.5)]
            for name, consts, clean, hard in cases:
                e, h = arm(+3.0, consts, clean), arm(hard, consts, clean)
                ge, gh = lgt(e[2].mean()) - base, lgt(h[2].mean()) - base
                res[f"{'clean' if clean else 'full world'}, {name} seed {s}"] = {
                    "practice_accuracy_easy": round(e[0], 3), "practice_accuracy_failing": round(h[0], 3),
                    "latent_gain_easy": round(e[1], 3), "latent_gain_failing": round(h[1], 3), "R_latent": round(h[1] / e[1] - 1, 3),
                    "fresh_gain_easy_vs_no_practice": round(ge, 3), "fresh_gain_failing_vs_no_practice": round(gh, 3),
                    "R_fresh": round(gh / ge - 1, 3), "failing_minus_easy_fresh_logit": round(gh - ge, 3)}
                print(s, name, clean, json.dumps(res[f"{'clean' if clean else 'full world'}, {name} seed {s}"]), flush=True)
        finally:
            W.item_eta_v = iev
    return res


EFFORT_CASES = {
    "form": {}, "null_no_state": {"STATE_SD": 0.0, "ENGAGE_SD": 0.0}, "rival_ten_day_state": {"EFF_HALF": 10.0},
    "rival_episode_only": {"STATE_SD": 0.0}, "null_no_rapid_rule": {"RG0": -50.0},
    "rival_noise_per_attempt_no_rule": {"RG0": -50.0, "DAILY_SD": sqrt(0.45 ** 2 - 0.3 ** 2), "_attempt_sd": 0.3},
    "form_RG0_-5.5": {"RG0": -5.5}, "form_STATE_SD_.15": {"STATE_SD": 0.15}, "form_DAILY_SD_.75": {"DAILY_SD": 0.75},
    "form_ENGAGE_SD_1.0": {"ENGAGE_SD": 1.0}, "form_STATE_SD_.07": {"STATE_SD": 0.07}, "form_RG_K_2": {"RG_K": 2.0}}


def effort_obs_case(seed, days, consts):
    consts = dict(consts)
    att_sd = consts.pop("_attempt_sd", 0.0)
    old = set_const(consts)
    ex, last = {"e": [], "tau": []}, {}
    exp_, att_, eff = W.v8e2_expectancy, W.attempt, W.effort
    nrng = np.random.default_rng([seed, 9970])
    T = np.full((len(W.TAUGHT), days, W.N_LEARNERS), np.nan)
    doms = list(W.TAUGHT)

    def eff_(w, idx, d):
        r = eff(w, idx, d)
        if len(idx) == W.N_LEARNERS and d in doms and np.isnan(T[doms.index(d), w.day, 0]):
            T[doms.index(d), w.day] = r
        return r

    def e_(w, idx, d, p0):
        last["e"] = exp_(w, idx, d, p0)
        return last["e"]

    def a_(w, idx, d, k_short, e_comp, *a, **kw):
        n0 = len(w.log["learner"])
        last.pop("e", None)
        if att_sd and "tau" in kw:
            kw["tau"] = kw["tau"] + nrng.normal(0, att_sd, len(idx))
        y = att_(w, idx, d, k_short, e_comp, *a, **kw)
        if len(w.log["learner"]) > n0:
            ex["e"].append(last.get("e", np.full(len(idx), np.nan)))
            ex["tau"].append(np.asarray(kw.get("tau", np.full(len(idx), np.nan)), float))
        return y

    W.v8e2_expectancy, W.attempt, W.effort = e_, a_, eff_
    try:
        w = W.build(seed)
        for _ in range(days):
            W.school_day(w)
    finally:
        W.v8e2_expectancy, W.attempt, W.effort = exp_, att_, eff
        set_const(old)
    lg = {k: np.concatenate(v) for k, v in w.log.items() if k in ("learner", "day", "domain", "correct", "rt", "behav", "guess", "item")}
    e, tau = np.concatenate(ex["e"]), np.concatenate(ex["tau"])
    dis = lg["guess"] & (lg["behav"] == 0)
    other = lg["guess"] & ~dis
    handed = ~lg["guess"] & (tau < -1.8)       # under the floor and not flagged: the answer was handed over (attempt())
    cls = np.asarray(w.cls)
    nc = cls.max() + 1
    G = np.full_like(T, np.nan)
    for j, d in enumerate(doms):
        m = (lg["domain"] == d) & ~other & ~handed
        S, N = np.zeros((days, W.N_LEARNERS)), np.zeros((days, W.N_LEARNERS))
        np.add.at(S, (lg["day"][m], lg["learner"][m]), dis[m])
        np.add.at(N, (lg["day"][m], lg["learner"][m]), 1)
        G[j] = np.where(N >= 2, S / np.maximum(N, 1), np.nan)

    def centred(A, class_day):
        X = A.copy()
        if class_day:                                              # take out each class's mean for that subject and day
            for c in range(nc):
                X[:, :, cls == c] -= np.nanmean(X[:, :, cls == c], 2, keepdims=True)
        return X - np.nanmean(X, 1, keepdims=True)                 # then each learner's own mean in that subject

    def profile(A, win, class_day=True):
        out = []
        for s0 in range(0, days - win + 1, win):
            X = centred(A[:, s0:s0 + win], class_day)
            out.append([cross_subject(X, lag) for lag in (0, 1, 2)])
        c0, c1, c2 = np.mean(out, 0)
        return {"C0": round(c0, 4), "C1": round(c1, 4), "C2": round(c2, 4), "C0_minus_C1": round(c0 - c1, 4),
                "carry_ratio_(C1-C2)/(C0-C1)": round((c1 - c2) / (c0 - c1), 3) if abs(c0 - c1) > 1e-4 else None,
                "windows": len(out), "sd_of_C0_over_windows": round(float(np.std([o[0] for o in out])), 4) if len(out) > 1 else None}

    r = {"tau": {f"{win}_days": profile(T, win) for win in (180, 20) if win <= days},
         "tau_180_days_class_by_day_means_left_in": profile(T, min(days, 180), False),
         "guess_share": {f"{win}_days": profile(G, win) for win in (180, 20) if win <= days},
         "guess_share_pairs_per_20_day_window": int(np.isfinite(G[0, :20] * G[1, :20]).sum()) * len(doms) * (len(doms) - 1)}
    # S2: within a sitting (learner, day, subject, in log order), gamed / harvested / protest and handed answers out
    keep = ~other & ~handed
    who, dday, dom = (lg[k].astype(np.int64) for k in ("learner", "day", "domain"))
    key = ((who * (days + 1) + dday) * 8 + dom)[keep]
    g, ee = dis[keep], e[keep]
    o = np.argsort(key, kind="stable")
    k_, g_, e_o = key[o], g[o], ee[o]
    same = k_[1:] == k_[:-1]
    after = same & g_[:-1]
    r["after_a_disengaged_guess"] = {"pairs": int(after.sum()), "next_answer_engaged": round(float((~g_[1:][after]).mean()), 4),
                                     "the_same_with_handed_answers_left_in": None, "disengaged_guess_rate": round(float(dis.mean()), 4)}
    key2 = (who * (days + 1) + dday) * 8 + dom
    o2 = np.argsort(key2[~other], kind="stable")
    k2, g2 = key2[~other][o2], dis[~other][o2]
    s2 = (k2[1:] == k2[:-1]) & g2[:-1]
    r["after_a_disengaged_guess"]["the_same_with_handed_answers_left_in"] = round(float((~g2[1:][s2]).mean()), 4)
    # the rule's own signature: inside sittings that hold both kinds of answer, are the guesses on the items judged hard?
    ease = np.zeros(lg["item"].max() + 1)
    cnt = np.zeros_like(ease)
    np.add.at(ease, lg["item"][~lg["guess"]], lg["correct"][~lg["guess"]])
    np.add.at(cnt, lg["item"][~lg["guess"]], 1)
    ease = (ease / np.maximum(cnt, 1))[lg["item"]][keep][o]       # the item's pass rate among engaged answers: seen in a log
    ok = np.isfinite(e_o)
    uniq, inv = np.unique(k_, return_inverse=True)
    ng, nn = np.bincount(inv, g_ & ok), np.bincount(inv, ~g_ & ok)
    mixed = (ng > 0) & (nn > 0)
    out_ = {"sittings_with_both": int(mixed.sum()), "share_of_sittings_with_a_guess_that_have_both": round(float(mixed.sum() / max(1, (ng > 0).sum())), 3)}
    for nm, x in (("judged_chance", e_o), ("item_pass_rate", ease)):
        xg = np.bincount(inv, np.where(g_ & ok, x, 0.0))[mixed] / ng[mixed]
        xn = np.bincount(inv, np.where(~g_ & ok, x, 0.0))[mixed] / nn[mixed]
        dlt = xg - xn
        out_[nm + "_of_guessed_minus_engaged_answers"] = round(float(dlt.mean()), 4) if mixed.any() else None
        out_[nm + "_se"] = round(float(dlt.std() / sqrt(max(1, mixed.sum()))), 4) if mixed.any() else None
    r["within_sittings_that_hold_both"] = out_
    return r, w


def stamina_obs(w, seed, forms=60):
    """S3 on scores: each learner gets their own fresh items in every place (rotation), so the fall by place is not the
    items'. Fall in the logit of the score from place 1 to place 40 (a line through the forty place means), and the
    first-ten against last-ten fall for the lowest and highest third of the importance belief."""
    out = {}
    lo, hi = w.f_m <= np.quantile(w.f_m, 1 / 3), w.f_m >= np.quantile(w.f_m, 2 / 3)
    for name, stam in (("form", W.STAMINA), ("no_stamina", 0.0), ("STAMINA_at_half", W.STAMINA / 2)):
        old = set_const({"STAMINA": stam})
        try:
            Y = np.zeros((W.N_LEARNERS, 40))
            for f in range(forms):
                b = copy.copy(w)
                b.rng = np.random.default_rng([seed, 77, f])
                Y += W.test_score(b, W.MATHS, n_items=40, raw=True)[0]
        finally:
            set_const(old)
        Y /= forms
        P = Y.mean(0)
        fall = lambda m: lgt(Y[m][:, :10].mean()) - lgt(Y[m][:, 30:].mean())
        allm = np.ones(W.N_LEARNERS, bool)
        out[name] = {"logit_fall_place_1_to_40": round(float(-39 * np.polyfit(np.arange(40), np.log(P / (1 - P)), 1)[0]), 3),
                     "first_ten_minus_last_ten_logit": round(fall(allm), 3), "lowest_third_of_importance_belief": round(fall(lo), 3),
                     "highest_third": round(fall(hi), 3), "lowest_minus_highest_third": round(fall(lo) - fall(hi), 3)}
    return out


def part_effort_obs(seeds, days=180, only=None):
    res = {}
    for name, consts in EFFORT_CASES.items():
        if only and name not in only:
            continue
        for s in seeds:
            if s != seeds[0] and name.startswith("form_"):
                continue                                           # the range cases: first seed only
            r, w = effort_obs_case(s, days, consts)
            if name == "form":
                r["stamina_on_scores"] = stamina_obs(w, s)
            res[f"{name} seed {s}"] = r
            print(name, s, json.dumps(r), flush=True)
    return res


def part_summer_obs(seeds, boot=300):
    """The break on what a study would see: topic scores from two sittings on each side (ten fresh items a topic a
    sitting, the same forms in spring and autumn, sittings on different days), their totals, and the home measure."""
    res = {}
    for s in seeds:
        w, _ = run_days(s, W.SUMMER_AT)
        c_last, c_back = W.calendar(W.SUMMER_AT - 1), W.calendar(W.SUMMER_AT)
        b = copy.deepcopy(w)
        W.decay_to(b, c_last + 3)
        ks = [W.comp(W.MATHS, q) for q in range(4)]
        n = W.N_LEARNERS

        def sit(x, j, occ, tag):                                   # learner x topic score, ten items a topic
            out = []
            for q, k in enumerate(ks):
                c = copy.copy(x)
                c.rng = np.random.default_rng([s, 9980, j, q, tag])
                out.append(W.test_score(c, W.MATHS, n_items=10, comps=[k], form=3000 + 100 * j + q, occ_cal=occ))
            return np.stack(out, 1)

        S = [sit(b, 0, c_last - 1, 0), sit(b, 1, c_last, 0)]
        S_same_day = sit(b, 1, c_last - 1, 0)                      # second form on the first sitting's day: shared occasion
        Ab = W.ability(b.theta[:, ks])
        variants = [("form", 0, {}, 0.0), ("rival_summer_use_as_coded", 1, {}, 0.0), ("rival_summer_use_rate_4_gain_.2", 1, {"US_RATE": 4.0, "US_G": 0.2}, 0.0),
                    ("rival_forgetting_differs_log_sd_.8_no_use", 0, {}, 0.8), ("rival_forgetting_differs_log_sd_.5_no_use", 0, {}, 0.5)]
        z = np.random.default_rng([s, 9981]).standard_normal(n)
        h = (w.h - w.h.mean()) / w.h.std()
        rb = np.random.default_rng([s, 9982])
        for name, use, cons, het in variants:
            old = set_const({"SUMMER_USE": use, **cons})
            try:
                a = copy.deepcopy(w)
                W.decay_to(a, c_back)
            finally:
                set_const(old)
            if het:                                                # each learner's loss (ability logits, every component) times a
                f = np.exp(het * z - het * het / 2)[:, None]       # lognormal factor of mean 1: nobody gains, rates differ
                Aa = W.ability(b.theta) - (W.ability(b.theta) - W.ability(a.theta)) * f
                a.theta = 0.6 * np.exp(Aa / 1.6)
                assert np.allclose(W.ability(a.theta), Aa)
            dA = W.ability(a.theta[:, ks]) - Ab
            F = [sit(a, 0, c_back, 1), sit(a, 1, c_back + 1, 1)]
            F_same_day = sit(a, 1, c_back, 1)
            sp, au = (S[0] + S[1]) / 2, (F[0] + F[1]) / 2          # learner x topic, twenty items a side

            def D_of(ix):
                ch = [lgt(au[ix, q].mean()) - lgt(sp[ix, q].mean()) for q in range(4)]
                return ch, ch[3] - ch[0]

            ch, D = D_of(np.arange(n))
            Db = [D_of(rb.integers(0, n, n))[1] for _ in range(boot)]
            tot = lambda X: X.mean(1)
            s1, s2, f1, f2 = tot(S[0]), tot(S[1]), tot(F[0]), tot(F[1])
            d_obs = (f1 + f2) / 2 - (s1 + s2) / 2
            dr = lambda p, q, u, v: float((np.minimum(u, v) > np.maximum(p, q)).mean())
            low = (s1 + s2) / 2 <= np.quantile((s1 + s2) / 2, 1 / 3)
            res[f"{name} seed {s}"] = {
                "latent_change_by_topic_first_to_last_taught": [round(float(x), 3) for x in dA.mean(0)], "D_latent": round(float((dA[:, 3] - dA[:, 0]).mean()), 3),
                "topic_score_spring": [round(float(x), 3) for x in sp.mean(0)], "topic_score_logit_change": [round(x, 3) for x in ch],
                "D_on_topic_scores": round(D, 3), "D_se_at_1500_learners": round(float(np.std(Db)), 3),
                "share_whose_ability_rises_latent": round(float((dA.mean(1) > 0).mean()), 3),
                "sd_over_mean_of_ability_change_latent": round(float(dA.mean(1).std() / abs(dA.mean(1).mean())), 2),
                "double_risers_sittings_on_different_days": round(dr(s1, s2, f1, f2), 3),
                "double_risers_both_sittings_of_a_side_on_one_day": round(dr(s1, tot(S_same_day), f1, tot(F_same_day)), 3),
                "double_risers_lowest_third_on_spring_score": round(dr(s1[low], s2[low], f1[low], f2[low]), 3),
                "r_two_sittings_same_side_different_days": round(float(np.corrcoef(s1, s2)[0, 1]), 3),
                "r_two_sittings_same_side_same_day": round(float(np.corrcoef(s1, tot(S_same_day))[0, 1]), 3),
                "r_across_the_break": round(float(np.mean([np.corrcoef(p_, q_)[0, 1] for p_ in (s1, s2) for q_ in (f1, f2)])), 3),
                "r_observed_change_with_home_measure": round(float(np.corrcoef(d_obs, h)[0, 1]), 3),
                "r_latent_change_with_home_measure": round(float(np.corrcoef(dA.mean(1), h)[0, 1]), 3),
                "r_spring_score_with_home_measure": round(float(np.corrcoef((s1 + s2) / 2, h)[0, 1]), 3),
                "partial_r_observed_change_with_home_given_spring_score": None}
            X = np.column_stack([np.ones(n), (s1 + s2) / 2])
            rd, rh = d_obs - X @ np.linalg.lstsq(X, d_obs, rcond=None)[0], h - X @ np.linalg.lstsq(X, h, rcond=None)[0]
            res[f"{name} seed {s}"]["partial_r_observed_change_with_home_given_spring_score"] = round(float(np.corrcoef(rd, rh)[0, 1]), 3)
            print(name, s, json.dumps(res[f"{name} seed {s}"]), flush=True)
    return res


# ================================================================================== second wave: the pairs left open
# Added 25 Dec after the revised drafts: designs for the rivals the drafts left without a signature. The closed forms
# are in closed(); each part below confirms one in the world on seeds named before they were run (5 and 6).
def half_arm_factor(fail, c, v=0.0):
    """Expected `retrieved` factor of an engaged constructed-response attempt in an arm whose chance of success has
    mean .5 and variance v over learners and attempts: (1 + fail) / 2 - c v / (1 + c / 2). At v = 0 RE_C drops out,
    because the bonus on a success is exactly 1 at p = .5."""
    return (1 + fail) / 2 - c * v / (1 + c / 2)


def q_closed(fail, c, s_f=0.0, v=0.0):
    """Q = (gain per engaged attempt in an arm that almost always fails, success chance s_f) / (the same in an arm at
    success chance .5)."""
    return (s_f * bonus(s_f, c) + (1 - s_f) * fail) / half_arm_factor(fail, c, v)


PROCESS_CASES = ([(f"failure weight {f}, RE_C {c}", {"FAIL_LEARN": f, "RE_C": c}) for f in (0.5, 0.9) for c in (0.5, 1.0, 2.0)]
                 + [(f"failure weight {f}, RE_C 1.0", {"FAIL_LEARN": f}) for f in (0.0, 1.3)]
                 + [(f"failure weight {f}, RE_C {c}, RG0 {a}, RG_K {b}", {"FAIL_LEARN": f, "RE_C": c, "RG0": a, "RG_K": b})
                    for a, b in ((-4.5, 4.0), (-2.5, 4.0), (-2.0, 4.0), (-2.5, 6.0), (-2.0, 8.0)) for f, c in ((0.5, 2.0), (0.9, 0.5))])


def part_process_obs(seeds, day=60, k=1, reps=20, half=-3.5, hard=-12.0, warm=2, step=1.0, engaged=10, cap=40, filler=0):
    """S4 as revised after the reviews of 3fdd798: a test of the failure weight. Three random arms on constructed-
    response items with no hint button. Every practice item is preceded by an item of an earlier component (`filler`,
    announced), in every arm: a run of one component's items raises the check by itself (the commonality state,
    IL_D2), whatever the attempts' outcomes. Every arm starts with `warm` attempts. Then: fillers only; attempts kept
    near one success in two (one-up one-down staircase); attempts that almost all fail (`hard` logits harder). The
    two practice arms go on until each learner has `engaged` attempts the log does not flag as disengaged or gamed
    (at most `cap`), so the arms are equal in engaged attempts by design and nothing is divided afterwards. The
    answer is shown after each attempt. Check: fresh items, unaided. Q = failing arm's gain / half arm's gain, each
    against the fillers-only arm."""
    res = {}
    n, idx = W.N_LEARNERS, np.arange(W.N_LEARNERS)
    for s in seeds:
        w, _ = run_days(s, day)
        W.decay_to(w, W.calendar(w.day))
        sub = (w.theta[:, k] / w.limit()[:, k]) < 0.5
        A0 = W.ability(w.theta[:, k])
        off, iev = {"v": 0.0}, W.item_eta_v
        W.item_eta_v = lambda w_, A, item, var: iev(w_, A, item, var) + off["v"]

        def fresh(a):
            v = []
            for r in range(reps):
                c = copy.copy(a)
                c.rng = np.random.default_rng([s, 5, r])
                v.append(W.test_score(c, W.MATHS, n_items=40, comps=[k], form=500 + r, occ_cal=9000 + r)[sub])
            return np.mean(v, 0)

        def one(a, act, shift):
            m = len(act)
            off["v"] = 0.0
            W.attempt(a, act, W.MATHS, np.full(m, filler), np.full(m, -1), fmt="cr", hints=False, log=False, cued=np.ones(m, bool))
            if shift is None:
                return None, None
            off["v"] = shift
            y = W.attempt(a, act, W.MATHS, np.full(m, k), np.full(m, -1), fmt="cr", hints=False)
            off["v"] = 0.0
            return y, a.log["guess"][-1]

        def arm(shift, consts):
            old = set_const(consts)
            try:
                a = copy.deepcopy(w)
                a.log = {key: [] for key in a.log}
                for _ in range(warm):
                    one(a, idx, 0.0)
                eng, tot, suc = np.zeros(n, int), np.zeros(n, int), np.zeros(n, int)
                sh = np.full(n, 0.0 if shift is None else shift)
                for _ in range(cap if shift is not None else engaged):  # settles: the share who reach the engaged count by the cap is reported (`reached`)
                    act = idx if shift is None else np.flatnonzero(eng < engaged)
                    if len(act) == 0:
                        break
                    y, g = one(a, act, None if shift is None else sh[act])
                    if shift is None:
                        continue
                    eng[act] += ~g
                    tot[act] += 1
                    suc[act] += y & ~g
                    if shift == half:
                        sh[act] += np.where(y, -step, step)
            finally:
                off["v"] = 0.0
                set_const(old)
            r = {"latent": float((W.ability(a.theta[:, k]) - A0)[sub].mean()), "fresh": fresh(a)}
            if shift is not None:
                r.update(engaged=float(eng[sub].sum() / tot[sub].sum()), success=float(suc[sub].sum() / eng[sub].sum()),
                         reached=float((eng[sub] >= engaged).mean()), attempts=float(tot[sub].mean()))
            return r

        try:
            for name, consts in PROCESS_CASES:
                ref, h, f = arm(None, consts), arm(half, consts), arm(hard, consts)
                base = lgt(ref["fresh"].mean())
                gh, gf = lgt(h["fresh"].mean()) - base, lgt(f["fresh"].mean()) - base
                res[f"{name} seed {s}"] = r = {
                    "learners": int(sub.sum()), "success_of_engaged_half_arm": round(h["success"], 3), "success_of_engaged_failing_arm": round(f["success"], 3),
                    "engaged_share_half_arm": round(h["engaged"], 3), "engaged_share_failing_arm": round(f["engaged"], 3),
                    "attempts_a_learner_half_arm": round(h["attempts"], 1), "attempts_a_learner_failing_arm": round(f["attempts"], 1),
                    "share_reaching_the_engaged_count_failing_arm": round(f["reached"], 3),
                    "fresh_gain_half_arm": round(gh, 3), "fresh_gain_failing_arm": round(gf, 3), "Q": round(gf / gh, 3),
                    "Q_latent": round((f["latent"] - ref["latent"]) / (h["latent"] - ref["latent"]), 3)}
                print(s, name, json.dumps(r), flush=True)
        finally:
            W.item_eta_v = iev
    return res


def fall_r(Y, belief=None, places=40, keep=None):
    """Y: subject x sitting x learner x place. The correlation over learners of the two subjects' falls (first half of
    the places minus second half, mean over sittings), with both total scores and their squares partialled out and,
    if belief is given, the importance belief, its square and cube and its products with the two totals."""
    y = Y.mean(1)[:, :, :places]
    if keep is not None:
        y, belief = y[:, keep], belief[keep]
    h = places // 2
    fall = y[:, :, :h].mean(2) - y[:, :, h:].mean(2)
    tot = y.mean(2)
    cols = [np.ones(len(tot[0])), tot[0], tot[1], tot[0] ** 2, tot[1] ** 2]
    if belief is not None:
        m = (belief - belief.mean()) / belief.std()
        cols += [m, m ** 2, m ** 3, m * tot[0], m * tot[1]]
    X = np.column_stack(cols)
    e = [f_ - X @ np.linalg.lstsq(X, f_, rcond=None)[0] for f_ in fall]
    return float(np.corrcoef(e[0], e[1])[0, 1])


FATIGUE_TRAIT = {"FATIGUE": 1, "FAT_SD": 0.6, "FAT_RHO": 0.9}


def part_fatigue_obs(seeds, T=16):
    """Against per-learner fatigue as a trait, on scores (revised after the reviews of 3fdd798). Low-stakes 40-item
    tests with rotated places in two subjects, sixteen sittings a subject. Statistic: fall_r(), without and with the
    importance belief partialled out (as the world holds it, and as a questionnaire of reliability .75 would give
    it). Run over V8F_BI, the weight of the importance belief in test effort, because the form's own value comes
    from it. Two planted artefacts: a shared drift with place that is not fatigue (POS_DRIFT), and items not reached
    (5% of learners leave the last three places of every sitting unanswered, scored wrong)."""
    res = {}
    doms = (W.MATHS, W.TAUGHT[1] if W.TAUGHT[0] == W.MATHS else W.TAUGHT[0])
    arms = [(f"{nm}, V8F_BI {bi}", {**c, "V8F_BI": bi}) for bi in (0.15, 0.4, 0.6, 1.0) for nm, c in (("form", {}), ("trait (FAT_SD .6, FAT_RHO .9)", FATIGUE_TRAIT))]
    arms += [("unshared (FAT_SD .6, FAT_RHO 0), V8F_BI 0.4", {"FATIGUE": 1, "FAT_SD": 0.6, "FAT_RHO": 0.0}), ("no stamina, V8F_BI 0.4", {"STAMINA": 0.0}),
             ("artefact: shared drift with place SD .1 (POS_DRIFT), one slope for all", {"POS_DRIFT": 1, "POS_DRIFT_SD_BY_SUBJECT": (0.1,) * W.N_DOMAINS, "POS_DRIFT_RHO": 1.0}),
             ("artefact: 5% of learners do not reach the last 3 places, one slope for all", {"_unreached": 0.05})]
    for s in seeds:
        w, _ = run_days(s, 180)
        n = W.N_LEARNERS
        m = w.f_m
        noisy = (m - m.mean()) / m.std() + np.random.default_rng([s, 82]).normal(0, sqrt(0.25 / 0.75), n)
        slow = np.random.default_rng([s, 83]).random(n)
        for name, consts in arms:
            consts = dict(consts)
            unreached = consts.pop("_unreached", 0.0)
            old = set_const(consts)
            try:
                Y = np.zeros((2, T, n, 40))
                for j, d in enumerate(doms):
                    for f in range(T):
                        b = copy.copy(w)
                        b.rng = np.random.default_rng([s, 78, j, f])
                        Y[j, f] = W.test_score(b, d, n_items=40, raw=True, occ_cal=9100 + f)[0]
            finally:
                set_const(old)
            if unreached:
                Y[:, :, slow < unreached, 37:] = 0.0
            res[f"{name} seed {s}"] = r = {
                "partial_r_of_falls": round(fall_r(Y), 4), "with_importance_belief_partialled_out": round(fall_r(Y, m), 4),
                "with_a_belief_measure_of_reliability_.75": round(fall_r(Y, noisy), 4),
                "last_four_places_dropped_for_all_belief_partialled_out": round(fall_r(Y, m, places=36), 4),
                "upper_half_of_belief_only_belief_partialled_out": round(fall_r(Y, m, keep=m > np.median(m)), 4),
                "upper_half_of_the_.75_measure_last_four_places_dropped": round(fall_r(Y, noisy, places=36, keep=noisy > np.median(noisy)), 4)}
            print(s, name, json.dumps(r), flush=True)
        res.update(blocks_obs(w, s))
        res.update(stakes_obs(w, s))
    return res


def blocks_obs(w, s, blocks=8):
    """Against a slope that starts again at each block, and its difference from per-learner fatigue. One 96-item maths
    test of eight 12-item blocks, places rotated. h_b: block b's last six items minus its first six (score). A: the
    correlation over learners of the mean h of blocks 1, 3, 5, 7 with that of blocks 2, 4, 6, 8. J: the first six of
    block 2 minus the last six of block 1, and the same for blocks 5 and 6; B: the correlation of J with the mean h of
    blocks 3, 4, 7, 8 (no item shared). A restart gives A > 0 and B < 0; fatigue that differs by learner A > 0 and
    B > 0; one slope for all gives both near 0."""
    out, n = {}, W.N_LEARNERS
    arms = [("form (one slope for all)", {}), ("block slope SD .5 logits a block", {"BLOCK_SLOPE": 1, "BLOCK_SLOPE_SD": 0.5}),
            ("block slope SD 1.0", {"BLOCK_SLOPE": 1, "BLOCK_SLOPE_SD": 1.0}), ("per-learner fatigue (FAT_SD .6, FAT_RHO .9)", {"FATIGUE": 1, "FAT_SD": 0.6, "FAT_RHO": 0.9}),
            ("per-learner fatigue (FAT_SD 1.0, FAT_RHO 1)", {"FATIGUE": 1, "FAT_SD": 1.0, "FAT_RHO": 1.0})]
    for name, consts in arms:
        old = set_const(consts)
        try:
            b = copy.copy(w)
            b.rng = np.random.default_rng([s, 79])
            Y = W.test_score(b, W.MATHS, n_items=12 * blocks, raw=True, occ_cal=9200)[0].reshape(n, blocks, 2, 6).mean(3)
        finally:
            set_const(old)
        h = Y[:, :, 1] - Y[:, :, 0]
        J = ((Y[:, 1, 0] - Y[:, 0, 1]) + (Y[:, 5, 0] - Y[:, 4, 1])) / 2
        out[f"blocks: {name} seed {s}"] = r = {
            "A_r_of_block_falls_odd_and_even_blocks": round(float(np.corrcoef(h[:, 0::2].mean(1), h[:, 1::2].mean(1))[0, 1]), 4),
            "B_r_of_boundary_jump_with_other_blocks_fall": round(float(np.corrcoef(J, h[:, [2, 3, 6, 7]].mean(1))[0, 1]), 4)}
        print(s, "blocks:", name, json.dumps(r), flush=True)
    return out


def stakes_obs(w, s):
    """Against the low-stakes rival. Every learner sits two 40-item constructed-response maths forms on two days; one
    counts and one, they are told, does not; which form counts is set at random for each learner (so the forms'
    difficulty cancels). Statistic: the share scoring 2 of 40 or fewer on the sitting that does not count, minus that
    share on the sitting that counts."""
    out, n = {}, W.N_LEARNERS
    g = np.random.default_rng([s, 81]).random(n) < 0.5              # True: the first form is the one that counts
    for name, consts in (("form (stakes do nothing)", {}), ("low stakes, LOW_STOP .10", {"LOW_STAKES": 1}), ("low stakes, LOW_STOP .05", {"LOW_STAKES": 1, "LOW_STOP": 0.05}),
                         ("artefact: the second form is 1 logit harder, stakes do nothing", {"_offset": 1.0})):
        consts = dict(consts)
        offset = consts.pop("_offset", 0.0)
        old = set_const(consts)
        try:
            sc = {}
            for j, off_ in ((0, 0.0), (1, offset)):
                for counts in (True, False):
                    b = copy.copy(w)
                    b.rng = np.random.default_rng([s, 80, j])
                    sc[j, counts] = W.test_score(b, W.MATHS, n_items=40, form=4000 + j, occ_cal=9300 + j, counts=counts, offset=off_)
        finally:
            set_const(old)
        yes = np.where(g, sc[0, True], sc[1, True])                 # each learner's score on the sitting that counts
        no = np.where(g, sc[1, False], sc[0, False])
        low = lambda x: float((x <= 2 / 40 + 1e-9).mean())
        out[f"stakes: {name} seed {s}"] = r = {"share_at_2_of_40_or_fewer_counts": round(low(yes), 4), "share_at_2_of_40_or_fewer_does_not_count": round(low(no), 4),
                                             "difference": round(low(no) - low(yes), 4), "se_of_difference_at_1500": round(float(((no <= 0.0501).astype(float) - (yes <= 0.0501)).std() / sqrt(n)), 4),
                                             "fall_in_logit_of_mean_score": round(lgt(yes.mean()) - lgt(no.mean()), 3)}
        print(s, "stakes:", name, json.dumps(r), flush=True)
    return out


def use_slope(c, U, cov=None, boot=200, rng=None):
    """The within-learner slope of a topic's score change on the logged uses of that topic: c and U are learner x
    topic, both centred within learner and within topic (so a learner's own rate of loss, a sitting's error and a
    topic's own loss drop out); cov, if given, is centred the same way and partialled out. Returns the slope and a
    standard error from resampling learners."""
    dc = lambda X: X - X.mean(1, keepdims=True) - X.mean(0, keepdims=True) + X.mean()

    def fit(ix):
        cc, uu = dc(c[ix]), dc(U[ix].astype(float))
        if cov is not None:
            vv = dc(cov[ix])
            cc, uu = cc - vv * (cc * vv).sum() / (vv * vv).sum(), uu - vv * (uu * vv).sum() / (vv * vv).sum()
        return float((cc * uu).sum() / (uu * uu).sum())

    n = len(c)
    rng = rng or np.random.default_rng(1)
    return fit(np.arange(n)), float(np.std([fit(rng.integers(0, n, n)) for _ in range(boot)]))


def part_use_obs(seeds):
    """Against summer use, with a log of the break (an app's record, or a diary by topic). Two sittings a side, ten
    constructed-response items a topic a sitting. Statistic: the within-learner slope of a topic's score change
    (autumn minus spring, share correct) on the number of logged uses of that topic. The form says the break is the
    forgetting clock alone, so logged use carries nothing: slope 0. Summer use says each use refreshes and adds."""
    res = {}
    for s in seeds:
        w, _ = run_days(s, W.SUMMER_AT)
        c_last, c_back = W.calendar(W.SUMMER_AT - 1), W.calendar(W.SUMMER_AT)
        b = copy.deepcopy(w)
        W.decay_to(b, c_last + 3)
        k0 = W.comp(W.MATHS, 0)
        ks = [k0 + q for q in range(4)]
        n = W.N_LEARNERS

        def sit(x, j, occ, tag):
            out = []
            for q, k in enumerate(ks):
                c = copy.copy(x)
                c.rng = np.random.default_rng([s, 9980, j, q, tag])
                out.append(W.test_score(c, W.MATHS, n_items=10, comps=[k], form=3000 + 100 * j + q, occ_cal=occ))
            return np.stack(out, 1)

        def use_log(rate):
            """The uses summer_use() makes, by learner and topic: the same draws from its stream, in its order."""
            rng = np.random.default_rng([int(w.seed), 9940])
            z = (w.h - w.h.mean()) / w.h.std()
            u = W.US_RH * z + np.sqrt(1 - W.US_RH ** 2) * rng.standard_normal(n)
            n_use = rng.poisson(rate * np.exp(W.US_SD * u - W.US_SD ** 2 / 2))
            U = np.zeros((n, W.PER_DOMAIN), int)
            for i in np.flatnonzero(n_use):
                practised = k0 + np.flatnonzero(w.last_prac[i, k0:k0 + W.PER_DOMAIN] >= 0)
                if len(practised) == 0:
                    continue
                kk = rng.choice(practised, size=n_use[i])
                rng.integers(c_last + 1, c_back, size=n_use[i])
                np.add.at(U[i], kk - k0, 1)
            return U[:, :4], n_use

        sp = (sit(b, 0, c_last - 1, 0) + sit(b, 1, c_last, 0)) / 2
        Ab = W.ability(b.theta[:, ks])
        z8 = np.random.default_rng([s, 9981]).standard_normal(n)
        variants = [("form, logged use does nothing", 0, {}, 0.0, None), ("summer use as coded", 1, {}, 0.0, None),
                    ("summer use, gain .2", 1, {"US_G": 0.2}, 0.0, None), ("summer use, rate 1, gain .05", 1, {"US_RATE": 1.0}, 0.0, None),
                    ("artefact: forgetting differs by learner (log SD .8), logged use does nothing", 0, {}, 0.8, None),
                    ("artefact: uses fall on the topics a learner knows best, and do nothing", 0, {}, 0.0, 2.0),
                    ("artefact: autumn rapid guessing on 15% of items for a third of learners, logged use does nothing", 0, {}, 0.0, -1.0)]
        for name, use, cons, het, sel in variants:
            old = set_const({"SUMMER_USE": use, **cons})
            try:
                a = copy.deepcopy(w)
                W.decay_to(a, c_back)
                U, n_use = use_log(W.US_RATE)
                if use:
                    assert (U.sum(1) == a.su_n).all(), "the rebuilt log is not summer_use()'s"
            finally:
                set_const(old)
            if het:
                f = np.exp(het * z8 - het * het / 2)[:, None]
                a.theta = 0.6 * np.exp((W.ability(b.theta) - (W.ability(b.theta) - W.ability(a.theta)) * f) / 1.6)
            if sel and sel > 0:                                    # the same counts a learner, moved to the best-known topics
                rs = np.random.default_rng([s, 9983])
                pr = np.exp(sel * (Ab - Ab.mean(1, keepdims=True)) / Ab.std())
                pr /= pr.sum(1, keepdims=True)
                U = np.stack([rs.multinomial(m, q) for m, q in zip(U.sum(1), pr)])
            au = (sit(a, 0, c_back, 1) + sit(a, 1, c_back + 1, 1)) / 2
            if sel and sel < 0:                                    # low effort on return: a third of learners lose 15% of items
                lazy = np.random.default_rng([s, 9984]).random(n) < 1 / 3
                au = np.where(lazy[:, None], au * 0.85, au)
            ch = au - sp
            d, se = use_slope(ch, U, rng=np.random.default_rng([s, 9985]))
            d2, se2 = use_slope(ch, U, cov=sp, rng=np.random.default_rng([s, 9985]))
            dl = use_slope(W.ability(a.theta[:, ks]) - Ab, U, boot=2)[0]
            res[f"{name} seed {s}"] = r = {
                "uses_per_learner_mean": round(float(U.sum(1).mean()), 2), "share_of_learners_with_a_use": round(float((U.sum(1) > 0).mean()), 3),
                "slope_share_correct_per_use": round(d, 4), "se_at_1500_learners": round(se, 4),
                "slope_with_spring_topic_score_partialled_out": round(d2, 4), "se_of_that": round(se2, 4),
                "slope_on_latent_ability_logit_per_use": round(dl, 4)}
            print(s, name, json.dumps(r), flush=True)
    return res


def apply_uses(w, uses):
    """summer_use()'s update for a given list of (day, learner, component) uses: the same lines, so that a design can
    say which topics are used. part_prompt_obs checks it against summer_use() itself on that function's own draws."""
    L = w.limit()
    for d, i, k in sorted(uses):
        lp = w.last_prac[i, k]
        ref = max(W.calendar(W.SUMMER_AT - 1) + 1, lp)
        hl = w.half[i, k]
        f = (1 + (ref - lp) / hl) / (1 + (d - lp) / hl)
        floor = max(w.theta0[i, k], W.FLOOR_FRAC * w.peak[i, k])
        if w.theta[i, k] > floor:
            w.theta[i, k] = floor + (w.theta[i, k] - floor) * f
        hf = W.FAM_HALF_X * hl
        ff = (1 + (ref - lp) / hf) / (1 + (d - lp) / hf)
        floor_f = min(W.FLOOR_FRAC * W.ROLE_FLOOR_FAM, 1.0) * w.fam_peak[i, k]
        if w.fam[i, k] > floor_f:
            w.fam[i, k] = floor_f + (w.fam[i, k] - floor_f) * ff
        w.theta[i, k] += W.US_G * max(0.0, 1 - w.theta[i, k] / L[i, k])
        w.peak[i, k] = max(w.peak[i, k], w.theta[i, k])
        w.last_prac[i, k] = d


def part_prompt_obs(seeds, reps=8, only=None):
    """S3 as revised after the reviews of 3fdd798. Over the break an app prompts each learner on two of the four
    topics, drawn at random for each learner, and logs every use by topic. Spring sitting A is the one teachers and
    the app may see; spring sitting B is the baseline and plays no part in any choice; two autumn sittings. Ten
    constructed-response items a topic a sitting. Statistic: (mean change on a learner's prompted topics - mean change
    on the unprompted ones) / (logged uses a prompted topic - logged uses an unprompted topic): share correct per
    logged use, with the random prompt as the only source of contrast. Each case is the mean of `reps` draws of the
    prompts, the days of use and the forms' answers on one world."""
    res = {}
    for s in seeds:
        w, _ = run_days(s, W.SUMMER_AT)
        c_last, c_back = W.calendar(W.SUMMER_AT - 1), W.calendar(W.SUMMER_AT)
        c0 = c_last + 1
        b = copy.deepcopy(w)
        W.decay_to(b, c_last + 3)
        k0 = W.comp(W.MATHS, 0)
        ks = [k0 + q for q in range(4)]
        n = W.N_LEARNERS
        zh = (w.h - w.h.mean()) / w.h.std()

        def sit(x, j, occ, tag):
            out = []
            for q, k in enumerate(ks):
                c = copy.copy(x)
                c.rng = np.random.default_rng([s, 9980, j, q, tag])
                out.append(W.test_score(c, W.MATHS, n_items=10, comps=[k], form=3000 + 100 * j + q, occ_cal=occ))
            return np.stack(out, 1)

        # apply_uses() against summer_use() on that function's own draws
        g = np.random.default_rng([int(w.seed), 9940])
        u = W.US_RH * zh + np.sqrt(1 - W.US_RH ** 2) * g.standard_normal(n)
        n0 = g.poisson(W.US_RATE * np.exp(W.US_SD * u - W.US_SD ** 2 / 2))
        own = []
        for i in np.flatnonzero(n0):
            practised = k0 + np.flatnonzero(w.last_prac[i, k0:k0 + W.PER_DOMAIN] >= 0)
            for k_, d_ in zip(g.choice(practised, size=n0[i]), g.integers(c0, c_back, size=n0[i])):
                own.append((int(d_), int(i), int(k_)))
        old = set_const({"SUMMER_USE": 1})
        try:
            a1 = copy.deepcopy(w)
            W.decay_to(a1, c_back)
        finally:
            set_const(old)
        a2 = copy.deepcopy(w)
        W.decay_to(a2, c0)
        apply_uses(a2, own)
        W.decay_to(a2, c_back)
        assert np.allclose(a1.theta, a2.theta), "apply_uses() is not summer_use()"

        spA = sit(b, 0, c_last - 1, 0)
        Ab = W.ability(b.theta[:, ks])
        z8 = np.random.default_rng([s, 9981]).standard_normal(n)
        # name, uses act, US_G, share of uses on prompted topics, where the other uses go, unequal forgetting
        variants = [("form: prompted use is logged and does nothing", False, 0.05, 0.75, "any", 0.0),
                    ("summer use as coded (US_G .05)", True, 0.05, 0.75, "any", 0.0), ("summer use, US_G .2", True, 0.2, 0.75, "any", 0.0),
                    ("summer use as coded, half the uses follow the prompt", True, 0.05, 0.5, "any", 0.0),
                    ("artefact: other uses go to the lowest spring-A topics, use does nothing", False, 0.05, 0.75, "low", 0.0),
                    ("artefact: half the uses go to the lowest spring-A topics, use does nothing", False, 0.05, 0.5, "low", 0.0),
                    ("artefact: forgetting differs by learner (log SD .8), use does nothing", False, 0.05, 0.75, "any", 0.8),
                    ("not the design: no prompt, all uses on the lowest spring-A topics, do nothing, read by the first statistic", False, 0.05, 0.0, "low", 0.0)]
        low = np.exp(-2.0 * (spA - spA.mean(1, keepdims=True)) / spA.std())
        low /= low.sum(1, keepdims=True)
        for name, acts, us_g, comply, other, het in variants[:only]:
            out = []
            for r in range(reps):
                rg = np.random.default_rng([s, 9986, r])
                prompted = np.zeros((n, 4), bool)
                for i in range(n):
                    prompted[i, rg.choice(4, 2, replace=False)] = True
                U = np.zeros((n, 4), int)
                uses = []
                for i in np.flatnonzero(n0):
                    on = rg.random(n0[i]) < comply
                    q = np.where(on, rg.choice(np.flatnonzero(prompted[i]), n0[i]), rg.choice(4, n0[i], p=low[i] if other == "low" else None))
                    np.add.at(U[i], q, 1)
                    uses += [(int(d_), int(i), int(k0 + q_)) for d_, q_ in zip(rg.integers(c0, c_back, size=n0[i]), q)]
                a = copy.deepcopy(w)
                W.decay_to(a, c0)
                if acts:
                    old = set_const({"US_G": us_g})
                    try:
                        apply_uses(a, uses)
                    finally:
                        set_const(old)
                W.decay_to(a, c_back)
                if het:
                    f = np.exp(het * z8 - het * het / 2)[:, None]
                    a.theta = 0.6 * np.exp((W.ability(b.theta) - (W.ability(b.theta) - W.ability(a.theta)) * f) / 1.6)
                au = (sit(a, 0, c_back, 1 + r) + sit(a, 1, c_back + 1, 1 + r)) / 2
                spB_r = sit(b, 1, c_last, 100 + r)                 # this draw's baseline sitting (sitting A is fixed: it chose)
                ch = au - spB_r
                ch = ch - ch.mean(0)                               # each topic's own mean change taken out
                mean_of = lambda X, m: (X * m).sum(1) / m.sum(1)
                dc = mean_of(ch, prompted) - mean_of(ch, ~prompted)
                du = mean_of(U, prompted) - mean_of(U, ~prompted)
                bs = np.random.default_rng([s, 9987, r]).integers(0, n, (200, n))
                dn = du.mean() if abs(du.mean()) > 0.2 else np.nan       # no contrast in use: the slope is not defined
                out.append((dc.mean() / dn, np.std(dc[bs].mean(1) / dn), du.mean(), U.sum(1).mean(),
                            use_slope(au - (spA + spB_r) / 2, U, boot=2)[0],
                            (mean_of(W.ability(a.theta[:, ks]) - Ab, prompted) - mean_of(W.ability(a.theta[:, ks]) - Ab, ~prompted)).mean() / dn))
            o = np.mean(out, 0)
            res[f"{name} seed {s}"] = r_ = {
                "slope_share_correct_per_logged_use": round(float(o[0]), 4), "se_of_one_draw_at_1500_learners": round(float(o[1]), 4),
                "se_of_the_mean_of_the_draws": round(float(o[1] / sqrt(reps)), 4), "more_logged_uses_on_a_prompted_topic_than_an_unprompted_one": round(float(o[2]), 2),
                "uses_a_learner": round(float(o[3]), 2), "first_statistic_within_learner_slope_two_spring_sittings_as_baseline": round(float(o[4]), 4),
                "slope_on_latent_ability_logit_per_use": round(float(o[5]), 4)}
            print(s, name, json.dumps(r_), flush=True)
    return res


BLEND_RULES = {"form: every task .5 min + .5 mean": None,
               "rival: 2 of 10 tasks min, 8 mean (the record's 21.6% conjunctive)": np.array([1, 0, 0, 0, 1, 0, 0, 0, 0, 0.0]),
               "rival: task weights spread evenly from .17 to .83 (SD .21)": np.linspace(0.5 - 0.21 * sqrt(3), 0.5 + 0.21 * sqrt(3), 10)[[3, 8, 0, 5, 9, 2, 6, 1, 7, 4]]}


def blend_case(seeds, day=20, e=0, reps=40, shift=0.0, tag="", rules=None):
    """Against a task-specific combination rule. One two-component composite with ten tasks; three random arms: no
    practice, ten attempts on the weaker component alone, ten on the stronger alone. Then every learner answers the
    composite tasks (no hints, no learning). For task j, d_j = logit(pass rate, weak-trained arm) - logit(pass rate,
    strong-trained arm). Statistic H: the SD of d_j over tasks, the binomial error variance taken out. The rival is
    not in world.py: it is made here by recomputing the level of a worked composite attempt as kappa_j x min +
    (1 - kappa_j) x mean, the load terms left as the form has them."""
    res = {}
    n, idx = W.N_LEARNERS, np.arange(W.N_LEARNERS)
    none, ee = np.full(n, -1), np.full(n, e)
    for s in seeds:
        w, _ = run_days(s, day)
        W.decay_to(w, W.calendar(w.day))
        comps = list(w.hyper[e][1])
        fr = (w.theta[:, comps] / w.limit()[:, comps]).mean(0)
        kw_, ks_ = (comps[0], comps[1]) if fr[0] < fr[1] else (comps[1], comps[0])   # weaker and stronger on average
        st, kap = {}, {"v": None}
        ci, el, iev = W.composite_item, W.elements, W.item_eta_v

        def ci_(w_, e_):
            st["item"] = ci(w_, e_)
            return st["item"]

        def el_(w_, idx_, k_short, e_comp, L, alt=None):
            level, n_un, n_auto, route = el(w_, idx_, k_short, e_comp, L, alt=alt)
            if kap["v"] is not None:
                m = (k_short < 0) & ~route
                th = w_.theta[np.ix_(idx_[m], comps)]
                kj = kap["v"][(st["item"][m] - W.K * W.ITEMS_PER_COMP) % W.COMPOSITE_ITEMS]
                level = level.copy()
                level[m] = kj * th.min(1) + (1 - kj) * th.mean(1)
            return level, n_un, n_auto, route

        W.composite_item, W.elements = ci_, el_
        W.item_eta_v = lambda w_, A, item, var: iev(w_, A, item, var) + shift

        def trained(k):
            a = copy.deepcopy(w)
            if k is not None:
                for _ in range(10):
                    W.attempt(a, idx, W.MATHS, np.full(n, k), none, fmt="cr", hints=False, log=False)
            return a

        def check(a, tag_):
            c = copy.deepcopy(a)
            c.rng = np.random.default_rng([s, 6, tag_])
            c.log = {key: [] for key in c.log}
            for _ in range(reps):
                W.attempt(c, idx, W.MATHS, none, ee, learn=False, hints=False)
            it = (np.concatenate(c.log["item"]) - W.K * W.ITEMS_PER_COMP) % W.COMPOSITE_ITEMS
            y = np.concatenate(c.log["correct"])
            return np.bincount(it, y, 10), np.bincount(it, minlength=10)

        try:
            kap["v"] = None
            arms = {"none": trained(None), "weak": trained(kw_), "strong": trained(ks_)}
            gain = {nm: float((W.ability(a.theta[:, k_]) - W.ability(w.theta[:, k_])).mean()) for nm, a, k_ in (("weak", arms["weak"], kw_), ("strong", arms["strong"], ks_))}
            for name, kv in BLEND_RULES.items():
                if rules and name not in rules:
                    continue
                kap["v"] = kv
                c = {nm: check(a, j) for j, (nm, a) in enumerate(arms.items())}
                p = {nm: c[nm][0] / c[nm][1] for nm in c}
                d = np.log(p["weak"] / (1 - p["weak"])) - np.log(p["strong"] / (1 - p["strong"]))
                se2 = sum(1 / (c[nm][1] * p[nm] * (1 - p[nm])) for nm in ("weak", "strong"))
                h2 = float(d.var(ddof=1) - se2.mean())
                res[f"{tag}{name} seed {s}"] = r = {
                    "day": day, "share_of_learners_weaker_on_the_weak_component": round(float((w.theta[:, kw_] / w.limit()[:, kw_] < w.theta[:, ks_] / w.limit()[:, ks_]).mean()), 3),
                    "mean_level_over_limit_weak_strong": [round(float(x), 2) for x in sorted(fr)],
                    "single_component_gain_logit_weak_strong": [round(gain["weak"], 3), round(gain["strong"], 3)],
                    "pass_rate_no_practice": round(float(c["none"][0].sum() / c["none"][1].sum()), 3), "answers_a_task_an_arm": int(c["weak"][1].mean()),
                    "mean_d": round(float(d.mean()), 3), "sd_of_d_over_tasks": round(float(d.std(ddof=1)), 3),
                    "error_sd_of_one_d": round(float(sqrt(se2.mean())), 3), "H": round(float(np.sign(h2) * sqrt(abs(h2))), 3)}
                # added after the final reviews: the two arms' gains on a task, each against the no-practice arm, and
                # their correlation over the ten tasks. Then the planted artefact "training carries over to task j by
                # a factor of its own, independent in the two arms, SD .2, one rule for all": each gain times N(1, .2).
                lg = {nm: np.log(p[nm] / (1 - p[nm])) for nm in p}
                gw, gs = lg["weak"] - lg["none"], lg["strong"] - lg["none"]
                r["correlation_over_tasks_of_the_two_arms_gains"] = round(float(np.corrcoef(gw, gs)[0, 1]), 3)
                tr = np.random.default_rng([s, 61]).normal(1, 0.2, (4000, 2, 10))
                dw, ds_ = gw * tr[:, 0], gs * tr[:, 1]
                hh = (dw - ds_).var(1, ddof=1) - se2.mean()
                rr = np.array([np.corrcoef(x, y_)[0, 1] for x, y_ in zip(dw, ds_)])
                r["with_independent_transfer_sd_.2"] = {
                    "median_H": round(float(np.sqrt(np.maximum(np.median(hh), 0))), 3), "share_of_draws_with_H_above_.07": round(float((hh > 0.07 ** 2).mean()), 3),
                    "median_correlation": round(float(np.median(rr)), 3),
                    "share_with_H_above_.07_and_correlation_below_-.63": round(float(((hh > 0.07 ** 2) & (rr < -0.63)).mean()), 3)}
                print(s, tag + name, json.dumps(r), flush=True)
        finally:
            W.composite_item, W.elements, W.item_eta_v = ci, el, iev
    return res


def part_blend_obs(seeds):
    res = blend_case(seeds)
    # the same design where it must not be read: the stronger component near automation for many learners, so load is
    # over capacity on some tasks and not others, and training moves that too (the form itself, no task-specific rule)
    res.update(blend_case(seeds, day=60, tag="not to be read, day 60: ", rules=[next(iter(BLEND_RULES))]))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("part", choices=("closed", "response", "effort", "rapid", "summer", "response_obs", "effort_obs", "summer_obs", "process_obs", "fatigue_obs", "use_obs", "blend_obs", "prompt_obs"))
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    ap.add_argument("--out")
    ap.add_argument("--only", nargs="+", help="effort_obs: the cases to run")
    ap.add_argument("--days", type=int, default=180, help="effort_obs: school days")
    a = ap.parse_args()
    if a.part == "closed":
        res, bad = closed()
    elif a.part == "effort_obs":
        res, bad = part_effort_obs(a.seeds, a.days, a.only), []
    else:
        res, bad = {"response": part_response, "effort": part_effort, "rapid": part_rapid, "summer": part_summer,
                    "response_obs": part_response_obs, "summer_obs": part_summer_obs, "process_obs": part_process_obs,
                    "fatigue_obs": part_fatigue_obs, "use_obs": part_use_obs, "blend_obs": part_blend_obs, "prompt_obs": part_prompt_obs}[a.part](a.seeds), []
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
