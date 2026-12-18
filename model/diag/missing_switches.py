"""
Rival screen, Amendment 3 (diag/rival_screen.py's docstring is the pre-registration; this file is its code): the
expressibility floor for the 40 non-base class-A rivals, and the 8 switches the screen had left "not a world setting",
built on a clone. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS. No repository file other than this
one, rival_screen.py's docstring and the documents it names is edited; no pinned file is touched (the clone edits sit
in scratch behind default-off constants and are bit-identical off).

Readouts (each one job per spec and seed, through lab/clone_lab.py):
  SIG    patterns.main at C2 (R5 + H) with patterns.HARNESS_IAFM=1, N 500, every statistic it computes, plus five
         readings computed from the run's own log and world at the end (no draws; X_* below). The rivals' signatures.
  TGTX   clone_lab's 33-target job (emulator_v2.narrow, then explore_selfconcept), N 1500, with hooks that only take
         branches (the 33 are unchanged; checked by the null) for the statistic-reading switches: the test-dated
         summer reading, the value reliability readings, the far-domain self-concept path and an experimental
         cross-domain manipulation.
  EVA,KA rival_screen.readout_eva / readout_ka, unchanged (for the one new world switch).
  E3F    the state estimation model's feed: a C0 world, N 800, 120 school days; E3 calibrated on half the learners
         (estimator.calibrate, pinned, imported) and run on the other half through filter_x, a clone of
         estimator.run_filter's own engine with four default-off forms (class prior, per-learner practice slope,
         non-linear link, a day state). Off, filter_x equals estimator.run_filter exactly (asserted per job).

    RMISS_SCRATCH=<dir> python3 diag/missing_switches.py setup|floor|run|report
    python3 diag/missing_switches.py table      # no simulation: states.json and table.md from the committed JSON
At most one worker at nice 10, one BLAS thread.

SOURCE AMENDMENT (16 Nov 2026, fix-queue row 82; diag/known_answers.py's docstring holds it in full). B2's size was read
from the primary (Rohrer & Taylor 2007 Exp 1, p. 489: d .62, SE .32; diag/SOURCE-CHECKS.md), so Amendment 3a's
"wiki-sourced, unverified" doubling of its spread is dropped: report() now takes the size and the spread
sqrt(spread^2 + widen^2) from known_answers.PUBLISHED, undoubled. amend3.json keeps what was recorded under 3a (v7f's
B2 floor failed on sign, so no verdict there depends on the size); `known_answers.py reread` re-reads it.

STATES (PLAYBOOK 12.0 and 12.2 step 2a, 16 Nov; replaces Amendment 3's PARK). Every rival leaves with a settled state
(TESTED: DISFAVOURED, ADOPTED, SETTLED FOR ADVICE, or IS THE BASE for a form that is the current model) or with a next
action and its fix-queue row (NEXT_ACTION below). PARK is now OPEN with one sub-state, read from the screen's flags:
  NEEDS A DESIGN     a SIZE flag: the rival changes the size of design advice but not its sign. A SIZE flag whose
                     ratio is negative on a base comparison within 3 SE of zero is a sign change on a null base, not a
                     size change (rival_screen's own SIZE definition says "same sign"); it is reported beside the state.
  NEEDS A JOINT FIT  no real SIZE flag, and the rival MOVES targets inside their bands or sideways.
  NEEDS A TARGET     nothing moves beyond seed SD on any target, known answer or design readout.
`report` and `table` fail (exit 1, message) when a rival has neither a settled state nor a next action with a row, or
when any state still reads PARK or a bare "equifinal". amend3.json keeps Amendment 3's registered classes as recorded;
states.json and table.md carry the 12.0 reading.

INERT-SWITCH GUARD (fix-queue row 81; amendment dated 17 Nov 2026, committed before diag/rate_drift_81.py ran and before
the guard was applied to any record). `effort/no-rate-drift` set DRIFT_SD 0, which world.py reads only when "C" is in
world.RIVAL, so the switch did nothing and was read PARK (equifinal): a switch that does nothing is the base, not a
rival that changes nothing (PLAYBOOK 12.2 step 2a). The report path now checks every screened rival before classing
it (`inert_guard`, in report() and in classify_all, so `table` applies it to the committed JSON too):
  - where per-seed records with digests exist (SIG here), the rival's digest equal to the base's on every seed;
  - otherwise from the screen record (rival_screen.py, whose logic is unchanged): every evaluator comparison's per-seed
    values identical to the base's (`identical`), every known-answer contrast's per-seed g identical, and every target
    row identical. That is equality of every statistic the screen kept, not of the full output (the screen's records
    were deleted): a stated limit.
A rival the guard finds inert is classed "IS THE BASE (inert switch: <basis>)", never PARK or OPEN; its expressibility
verdict says the same. It is SETTLED only with evidence (IS_BASE or SETTLED_EVIDENCE); otherwise it keeps a next action
naming the real rival to screen (for effort/no-rate-drift, drift on: diag/rate_drift_81.py). A rival the guard flags
that the screen classed otherwise is reported in amend3.json's `inert_guard` list.
RUNNER FIX (17 Nov, on the guard's first application, before diag/rate_drift_81.py ran): as committed the guard read
only the screen record (EVA, KA, TGT). Applied to the committed screen.json it called two switches inert:
effort/no-rate-drift (correct) and discussion/confidence-only, whose EVA, KA and targets are indeed identical to the base
but whose own signature on SIG moves (M1_asymmetry 2.18 -> 1.55, change -.629, SE .055; amend3.json): ARG acts only on
the discussion statistics, which no screen readout reads. So the guard now also reads the rival's expressibility record
(a signature on SIG or TGTX): a rival is inert only if every readout recorded for it equals the base's.
"""
from __future__ import annotations

import contextlib
import json
import math
import os
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
OUT = HERE / "out" / "rival-screen"
SEEDS = (0, 1, 2, 3)
K = 3.0
N_SIG, N_E3F, DAYS_E3F = 500, 800, 120
TS, TF = 30, 30            # school days before the break (spring test) and after it (fall test)
REL_HARNESS, REL_TIMSS = 0.80, 0.93   # the harness's value readout; TIMSS 2019 alpha (about .93 both grades)
REL_PLANT_Y1, REL_PLANT_END = 0.70, 0.93  # the R4 plant: a reliability that rises with age
PUB_R4 = (0.020, 0.012, 0.028)  # latent within-class r(like maths, maths) slope a year, TIMSS 2019 G4 -> G8
#                                 (the value-age-trend study README table; Methods ch. 16 appendix)

# ------------------------------------------------------------------------------------------------ clone edits
START_EDIT = ("world.py", "    theta = 0.12 * k_tilde * np.exp(0.2 * h[:, None])\n",
              "    theta = START_SCALE * k_tilde * np.exp(START_H * h[:, None])\n")
START_CONST = ("world.py", "GAME_HARD = 0.0\n",
               "GAME_HARD = 0.0\n# Starting level (fix-queue row 26: the literal 0.12 k_tilde exp(0.2 h) as two constants; "
               "defaults = the literal):\nSTART_SCALE, START_H = 0.12, 0.2\n")

# ------------------------------------------------------------------------------------------------ the 40 rivals
# Expressibility floor per rival (Amendment 3): signature statistic, source readout, the direction the rival's own
# literature predicts relative to the base form ('+', '-', or ('toward', v0)), and where its source prints a size, the
# size (value, spread) on that statistic. Single-reader mapping (one AI session), not validated (CLAUDE.md rule on
# model-coded constructs): a lead for where to look, carried with that status.
FLOOR = {
    # --- world constant switches already screened (32) ---
    "coupling/no-intrinsic-growth": ("IAFM_theta", "SIG", "-", None,
                                     "grey-box S3: the level does not grow on its own; without the term the level at first opportunity is lower"),
    "effort/no-rate-drift": (None, "BASE", None, None,
                             "DRIFT_SD acts only when 'C' is in world.RIVAL (world.py 1087, 2137); at HEAD the drift is zero, so DRIFT_SD 0 is the base"),
    "effort/short-day-state": ("X_day_carry", "SIG", "-", None,
                               "F-effort-persistence: next-day carry .21 against the model's .86 (programme finding, rig 1)"),
    "load/extraneous-design": (None, "NONE", None, None,
                               "no readout contrasts a worse with a better presentation of the same task (split attention; Sweller, Ayres & Kalyuga 2011)"),
    "memory/power-no-floor": ("P13_summer_loss", "TGT", "+", None,
                              "Wixted & Ebbesen 1991: forgetting keeps falling as a power law with no floor, so more is lost over a long gap"),
    "memory/storage-retrieval": (None, "NONE", None, None,
                                 "no readout of relearning savings after equal forgetting (Bjork & Bjork 1992)"),
    "memory/interference": ("P13_summer_loss", "TGT", "-", None,
                            "Wixted 2004: forgetting is driven by new learning in the interval, so a summer (little new learning) loses less"),
    "spacing/v7f-deficient-processing": ("B2", "KA", "+", (0.62, 0.41),  # report() reads known_answers.PUBLISHED["B2"]
                                         "Rohrer & Taylor 2007 Exp 1 (p. 489), Cepeda et al. 2008: spaced beats massed; B2's published size "
                                         "d .62 (spread .32, widening .25; source amendment of 16 Nov, diag/SOURCE-CHECKS.md)"),
    "spacing/m1f-failure-as-study": ("B7", "KA", "+", None,
                                     "Kornell, Hays & Bjork 2009: a failed attempt followed by the answer beats study alone (B7 is that design)"),
    "spacing/forgetting-only": ("E2", "EVA", ("toward", 0.0), None,
                                "Cepeda et al. 2006's null: no schedule effect on retention, so spaced minus massed at 30 days goes to 0 (no-quitting world)"),
    "item-memory/none": ("P5_item_repeat", "SIG", ("toward", 0.0), None,
                         "grey-box S3: item traces add nothing, so the repeat-item advantage goes to 0"),
    "response/common-rate": ("IAFM_sd_delta_i", "SIG", "-", None,
                             "learning-rate study: one rate, so the spread of learner learning rates falls"),
    "observation/2pl-items": ("X_item_rest_sd", "SIG", "+", None,
                              "TIMSS 2019 G4 item parameters: items differ in discrimination, so item-rest correlations spread"),
    "value/R1-slow-consolidation": ("V8E_ach_to_value", "TGT", "+", None,
                                    "value consolidates competence over a year, so achievement's lagged weight on value rises"),
    "value/R3-realism-rises": ("V8E2_r_sc_pre", "TGT", "+", None,
                               "TIMSS 2019 within-class slopes: self-concept realism rises, r(self-concept, test) rises"),
    "lesson/curriculum-ceiling": ("P8_pre_gain", "SIG", "-", None,
                                  "K21 stage 1: lessons teach toward the curriculum target, so low starters gain more (r(pre, gain) falls)"),
    "chunking/none": ("T1_dip_share", "SIG", "-", None, "PARSIMONY: no chunks, so transition dips vanish"),
    "transfer/no-span": ("TG_ratio", "SIG", "-", None, "PARSIMONY: no transfer barrier, so the TF and TG ratios collapse toward 1"),
    "discrimination/spacing-only": ("B5", "KA", "-", None,
                                    "L1, K49 2.1: interleaving pays through spacing, so with spacing held equal (B5) its benefit falls"),
    "discrimination/none": ("B5", "KA", "-", None, "PARSIMONY: no confusion between neighbours, so the interleaving advantage falls"),
    "known-state/logistic-only": ("X_master_err_diff_r", "SIG", "+", None,
                                  "K49: masters' errors spread with item difficulty instead of being slips"),
    "familiarity/none": ("LB_ratio_k", "SIG", "-", None, "PARSIMONY: no recognition route, so recognition's advantage over recall falls"),
    "options/misconception-only": ("C4S_gap", "SIG", "-", None,
                                   "PARSIMONY: the misconception alone sets the option, so the option-share gap by attainment falls"),
    "goals/no-harvest-link": ("G4_wa", "SIG", ("toward", _SB.lit("model/diag/missing_switches.py@147-1")), None, "Baker, Walonoski et al. 2008 (audit): G4_wa falls to about 0"),
    "gaming/hard-item": ("X_game_item_r", "SIG", "-", None,
                         "Cocea et al. 2009; Vanacore et al. 2024: gaming concentrates on hard items, r(share gamed, item accuracy) < 0"),
    "attribution/error-run-quitting": ("AT3_quit", "SIG", ("toward", _SB.lit("model/diag/missing_switches.py@150-2")), None,
                                       "K50, stopping-hazard: quitting set by error runs, not attributions, so the attribution-quitting link goes to 0"),
    "belonging/standing-only": ("B1_test", "SIG", "+", None, "belonging is standing in class, so r(belonging, test) rises"),
    "belonging/none": ("G4_skip", "SIG", ("toward", _SB.lit("model/diag/missing_switches.py@153-3")), None, "PARSIMONY: no belonging effects, so belonging's link to skipping goes to 0"),
    "peers/teacher-only": ("M4_density", "SIG", "-", None, "help comes from the teacher, so the peer help network thins"),
    "discussion/confidence-only": ("M1_asymmetry", "SIG", "-", None,
                                   "Tullis & Goldstone 2020 (as the rival reads it): reasons carry no weight, so the right-over-wrong switching asymmetry falls"),
    "parental/none": ("PH_supportive", "SIG", ("toward", 0.0), None, "Patall et al. 2008 null arm: no parental help, so its effect goes to 0"),
    "summer/use": ("SU2_share_rising", "SIG", "+", None,
                   "out/audit/summer-use.md, K15: home use over the summer, so some learners rise (SU2 .10-.30)"),
    # --- the 8 new switches (MISSING SWITCH until this amendment) ---
    "self-concept/suppression-artefact": ("X_DC2_far_latent", "TGTX:SUPPRESSION", "-", None,
                                          "Arens & Preckel 2018; Shieh 2006: with no causal comparison edge, regressing self-concept on correlated "
                                          "achievements still reads a negative far path"),
    "value/R4-reliability": ("X_r4_obs_minus_corr", "TGTX:base", "+", None,
                             "the rise is measurement: with a reliability that rises with age, the observed rise disappears once "
                             "value is disattenuated"),
    "peers/nominations-not-help": ("X_recip_nom_minus_help", "SIG:base", "-", None,
                                   "van Rijsewijk et al. 2016 (M4's source) asked for nominations: nominations are returned less "
                                   "often than any help event"),
    "summer/measurement-artefact": ("X_P13_dated_minus_immediate", "TGTX:base", "+", None,
                                    "Workman, von Hippel & Merry 2023: test dates and scaling inflate measured summer loss, so the "
                                    "test-dated reading shows more loss than one form given at the break"),
    "estimation/low-dimensional-state": ("LL_gain_LD", "E3F:WP_LD", "+", None,
                                         "floor: on a world with a strong day state the day-state form must improve held-out log loss "
                                         "(the instrument can see a richer state help); the rival then predicts no gain on the base world"),
    "estimation/per-learner-dynamics": ("LL_gain_PL", "E3F:WP_PL", "+", None,
                                        "grey-box M5, learning-rate study: per-learner slopes improve held-out forecasts where learners differ in rate"),
    "estimation/nonlinear-link": ("LL_gain_NL", "E3F:base", "+", None,
                                  "a non-linear link improves held-out log loss on a world whose response is non-linear in the state "
                                  "(the base world's known-state mixture)"),
    "estimation/class-prior": ("LL_gain_CP_cold", "E3F:WP_CP", "+", None,
                               "H-CTX C1: a class prior improves the first 20 answers' forecasts where classes differ in starting level"),
}
IS_BASE = {"value/R0-status-quo": "V8F_AF 0 is the world.py default",
           "attribution/mindset-mediator": "no parameters; the audit: this is the current form"}
NEW8 = ["self-concept/suppression-artefact", "value/R4-reliability", "peers/nominations-not-help",
        "summer/measurement-artefact", "estimation/low-dimensional-state", "estimation/per-learner-dynamics",
        "estimation/nonlinear-link", "estimation/class-prior"]
SIG_RIVALS = [r for r, f in FLOOR.items() if f[1] == "SIG"]

# world specs (constants only; START_H exists only on the edit tree)
SUPPRESSION = {"set": {"V8E2_A": 0.0, "V8E2_C": 0.0, "KAPPA_SELF": 0.0, "KAPPA_NEAR": 0.0, "SC_A": 0.0, "SC_C": 0.0}}
E3F_WORLDS = {"base": {}, "WP_PL": {"set": {"RATE_B": 0.75}}, "WP_CP": {"set": {"START_H": 0.6}},
              "WP_LD": {"set": {"DAILY_SD": 0.9}}, "WN_NL": {"set": {"USE_KNOWN": 0}}}


def spec_name(rid):
    return rid.replace("/", "__")


def _rs():
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    sys.path.pop(0)
    return RS


def _cl():
    if str(WM) not in sys.path:
        sys.path.append(str(WM))  # appended: inside a job the clone tree stays first on the path
    import lab.clone_lab as CL
    return CL


# ================================================================================================ job side
def _extras(W, lg, w):
    """Readings from the run's own log and world, no draws: the signatures the SIG keys do not hold."""
    import numpy as np
    out = {}
    short = (lg["comp"] >= 0) & (lg["behav"] == 0) & (lg["help"] == 0)
    # X_day_carry: r of a learner's residual accuracy on consecutive school days (maths), day and learner effects removed
    m = short & (lg["domain"] == W.MATHS)
    l, d, y = lg["learner"][m].astype(np.int64), lg["day"][m].astype(np.int64), lg["correct"][m].astype(float)
    D = int(d.max()) + 2
    key = l * D + d
    cnt = np.bincount(key, minlength=W.N_LEARNERS * D).reshape(W.N_LEARNERS, D)
    sm = np.bincount(key, weights=y, minlength=W.N_LEARNERS * D).reshape(W.N_LEARNERS, D)
    pres = cnt >= 3
    a = np.where(pres, sm / np.maximum(cnt, 1), np.nan)
    with np.errstate(all="ignore"):
        e = a - np.nanmean(a, 0)[None, :]
        e = e - np.nanmean(e, 1)[:, None]
    ok = pres[:, :-1] & pres[:, 1:]
    ok[:, W.SUMMER_AT - 1] = False
    x0, x1 = e[:, :-1][ok], e[:, 1:][ok]
    out["X_day_carry"] = float(np.corrcoef(x0, x1)[0, 1]) if len(x0) > 10 else float("nan")
    # X_item_rest_sd: SD over short items (>= 50 answers) of r(correct, the learner's accuracy on the component's other answers)
    l, k, it, y = (lg["learner"][short].astype(np.int64), lg["comp"][short].astype(np.int64),
                   lg["item"][short].astype(np.int64), lg["correct"][short].astype(float))
    lk = l * W.K + k
    S = np.bincount(lk, weights=y, minlength=W.N_LEARNERS * W.K)
    N = np.bincount(lk, minlength=W.N_LEARNERS * W.K)
    keep = N[lk] > 1
    rest = (S[lk] - y) / np.maximum(N[lk] - 1, 1)
    it_, y_, r_ = it[keep], y[keep], rest[keep]
    I = int(it.max()) + 1
    n = np.bincount(it_, minlength=I).astype(float)
    sy, sr = np.bincount(it_, y_, I), np.bincount(it_, r_, I)
    syy, srr, syr = np.bincount(it_, y_ * y_, I), np.bincount(it_, r_ * r_, I), np.bincount(it_, y_ * r_, I)
    with np.errstate(all="ignore"):
        cov = syr / n - sy * sr / n ** 2
        vy, vr = syy / n - (sy / n) ** 2, srr / n - (sr / n) ** 2
        rr = cov / np.sqrt(vy * vr)
    good = (n >= 50) & (vy > 0) & (vr > 0)
    out["X_item_rest_sd"] = float(np.std(rr[good], ddof=1)) if good.sum() > 2 else float("nan")
    out["X_item_rest_mean"] = float(np.mean(rr[good])) if good.sum() > 2 else float("nan")
    # X_game_item_r: over short items (>= 50 answers), r(share of answers gamed, accuracy on ungamed unhelped answers)
    allshort = lg["comp"] >= 0
    it2 = lg["item"][allshort].astype(np.int64)
    gm = (lg["behav"][allshort] == 1).astype(float)
    n2 = np.bincount(it2, minlength=I).astype(float)
    share = np.bincount(it2, gm, I) / np.maximum(n2, 1)
    acc = np.bincount(it_, y_, I) / np.maximum(n, 1)
    g2 = (n2 >= 50) & (n >= 20)
    out["X_game_item_r"] = (float(np.corrcoef(share[g2], acc[g2])[0, 1])
                            if g2.sum() > 2 and share[g2].std() > 0 else float("nan"))
    out["X_gamed_share"] = float(gm.mean())
    # X_master_err_diff_r: SL1's answers (day >= 300, known components, no traps): r(item difficulty, error)
    L = w.limit()
    m = (lg["comp"] >= 0) & (lg["day"] >= 300) & (lg["behav"] == 0) & (lg["help"] == 0)
    i, k, it = lg["learner"][m].astype(int), lg["comp"][m].astype(int), lg["item"][m].astype(int)
    know = (w.theta[i, k] / L[i, k] >= W.AUTOMATED) & ~w.item_trap[it]
    err = 1.0 - lg["correct"][m][know].astype(float)
    dif = np.asarray(w.delta_item)[it[know]]
    out["X_master_err_diff_r"] = float(np.corrcoef(dif, err)[0, 1]) if len(err) > 10 and err.std() > 0 else float("nan")
    return out


def readout_sig(root, spec, seed, params):
    """patterns.main at C2 + HARNESS_IAFM, N params['n']: every statistic, plus _extras at v7d_end."""
    import numpy as np
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params["n"])
    ov = [f"N_LEARNERS={n}", V2.R5, V2.H, "patterns.HARNESS_IAFM=1"] + list(spec.get("override", [])) \
        + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"sig-{os.getpid()}-s{seed}"
    import world as W
    import patterns as P
    assert W.N_LEARNERS == n and P.HARNESS_IAFM == 1
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    cap, extra = {}, {}
    o_score, o_v7d = P.score, P.v7d_end

    def score(r):
        cap.update(r)
        return o_score(r)

    def v7d(lg, w):
        extra.update(_extras(W, lg, w))
        return o_v7d(lg, w)
    P.score, P.v7d_end = score, v7d
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    for f in (Path(root) / "out").glob(f"patterns-*{os.environ['TAG']}*"):
        f.unlink()
    st = {}
    for k_, v_ in cap.items():
        if isinstance(v_, (bool, np.bool_)):
            continue
        if isinstance(v_, (int, float, np.integer, np.floating)):
            st[k_] = float(v_)
    st.update(extra)
    # peers/nominations-not-help: the M4 rows read on nominations (patterns.m4_nominations, the source's question)
    st["X_M4N_density"] = st.get("M4N_named_mean", float("nan")) / (W.CLASS_SIZE - 1)
    st["X_recip_nom_minus_help"] = st.get("M4N_reciprocity", float("nan")) - st.get("M4_reciprocity", float("nan"))
    st["X_density_nom_minus_help"] = st["X_M4N_density"] - st.get("M4_density", float("nan"))
    CL = _cl()
    return {"stats": st, "digest": CL.digest(st)}


def readout_tgtx(root, spec, seed, params):
    """clone_lab.readout_targets (the 33, C2, N 1500) with branch-only hooks for the statistic-reading switches."""
    import numpy as np
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + list(spec.get("override", [])) \
        + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["SEED"] = str(seed)
    os.environ["TAG"] = f"tgtx-{os.getpid()}-s{seed}"
    import world as W
    assert W.N_LEARNERS == n
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    import patterns as P
    st = {}
    o_sd = W.school_day
    MC = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)

    def snap(w, tag):
        b = W.branch(w)
        b.rng = np.random.default_rng([seed, 9960, len(st)])
        st[tag] = {"value": w.value[:, W.MATHS].copy(), "test": W.test_score(b, W.MATHS), "cls": w.cls.copy()}

    def experiment(w):
        """A randomised maths achievement manipulation (half the learners, own stream), 15 school days on a branch:
        the causal cross-domain path the DCT experiments read (verbal self-concept, treated minus control)."""
        b = W.branch(w)
        b.rng = np.random.default_rng([seed, 9975])
        T = np.random.default_rng([seed, 9976]).random(W.N_LEARNERS) < 0.5
        L = b.limit()
        b.theta[np.ix_(T, np.arange(W.K)[MC])] = np.minimum(L[T][:, MC], b.theta[T][:, MC] + 0.15 * L[T][:, MC])
        for _ in range(15):
            o_sd(b)
        sdv, sdm = b.beta[:, W.VERBAL].std(), b.beta[:, W.MATHS].std()
        st["X_exp_cross_verbal"] = float((b.beta[T, W.VERBAL].mean() - b.beta[~T, W.VERBAL].mean()) / sdv)
        st["X_exp_own_maths"] = float((b.beta[T, W.MATHS].mean() - b.beta[~T, W.MATHS].mean()) / sdm)

    def school_day(w, *a, **kw):
        if st.setdefault("_main", w) is w:
            d = w.day
            if d == W.SUMMER_AT - TS:
                b = W.branch(w)
                b.rng = np.random.default_rng([seed, 9960, 0])
                st["_spring"] = W.test_score(b, W.MATHS, form=1301)
                experiment(w)
            if d == W.SUMMER_AT:
                snap(w, "_y1")
            if d == W.SUMMER_AT + TF:
                for f, tag in ((1301, "_fall"), (1302, "_fall2")):
                    b = W.branch(w)
                    b.rng = np.random.default_rng([seed, 9960, 1, f])
                    st[tag] = W.test_score(b, W.MATHS, form=f)
        return o_sd(w, *a, **kw)
    W.school_day = school_day
    out = {k: (float(v) if v is not None else None) for k, v in V2.narrow(P, W, seed).items()}
    W.school_day = o_sd
    w = st.pop("_main")
    snap(w, "_end")
    import explore_selfconcept as X
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        X.main()
    f = Path(root) / "out" / f"explore-selfconcept-{os.environ['TAG']}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    for k, path in V2.SC_PATHS.items():
        x = d
        for p_ in path:
            x = x[p_]
        if isinstance(x, dict):
            x = x[k]
        out[k] = float(x) if x is not None else None
    # --- readings (the 8 new switches' statistic side) ---
    sp, fa, fa2 = st.pop("_spring"), st.pop("_fall"), st.pop("_fall2")
    out["X_P13_dated"] = float((sp.mean() - fa.mean()) / sp.std(ddof=1))
    out["X_P13_dated_form"] = float((sp.mean() - fa2.mean()) / sp.std(ddof=1))
    out["X_P13_dated_minus_immediate"] = out["X_P13_dated"] - out["P13_summer_loss"]

    def rwc(a_, b_, cls):
        a_, b_ = a_.astype(float).copy(), b_.astype(float).copy()
        for c in np.unique(cls):
            m_ = cls == c
            a_[m_] -= a_[m_].mean()
            b_[m_] -= b_[m_].mean()
        return float(np.corrcoef(a_, b_)[0, 1])
    y1, en = st.pop("_y1"), st.pop("_end")
    r1, r2 = rwc(y1["value"], y1["test"], y1["cls"]), rwc(en["value"], en["test"], en["cls"])
    out["X_r_value_test_wc_y1"], out["X_r_value_test_wc_end"] = r1, r2
    out["X_r4_corr_slope"] = r2 - r1                                         # value disattenuated (as TIMSS's r_latent)
    out["X_r4_obs_planted_slope"] = math.sqrt(REL_PLANT_END) * r2 - math.sqrt(REL_PLANT_Y1) * r1
    out["X_r4_obs_minus_corr"] = out["X_r4_obs_planted_slope"] - out["X_r4_corr_slope"]
    rp = float(np.corrcoef(y1["value"], y1["test"])[0, 1])
    out["X_r_value_pre_exp_harness"] = math.sqrt(REL_HARNESS) * rp
    out["X_r_value_pre_exp_timss"] = math.sqrt(REL_TIMSS) * rp
    for lab_ in ("latent", "observed"):
        out[f"X_DC2_far_{lab_}"] = float(d["year1"][lab_]["DC2_far"])
        out[f"X_DC1_near_{lab_}"] = float(d["year1"][lab_]["DC1_near"])
    out["X_exp_cross_verbal"], out["X_exp_own_maths"] = st.pop("X_exp_cross_verbal"), st.pop("X_exp_own_maths")
    CL = _cl()
    return {"stats": out, "digest": CL.digest(out)}


# ----- the E3 feed
def filter_x(E, at, m, gmean=None, gprec=None, xscale=None, link_k=0.0, day_w=0.0, track_g=False):
    """estimator.run_filter, engine 'own', no gap term, no item uncertainty, copied; four default-off forms:
      gmean, gprec  per-learner prior of the general level g (default N(0, 1), as the pinned filter)  [class prior]
      xscale        per-learner multiplier on the practice term beta x                                 [per-learner dynamics]
      link_k        s -> s + link_k s^3 before the item response (the step at the same point, v scaled by h'^2) [non-linear link]
      day_w         + day_w x (the learner's mean residual y - P over earlier answers the same day)   [a day state]
    Off, its P, m and v equal the pinned function's (asserted by the caller)."""
    layout.elsewhere("filter_x's copy of the filter, which reads the earlier forgetting law (gstate.retention)")
    import numpy as np
    import gstate as GS
    import fstep as F
    pr = m.prior
    decay_read = m.meta.get("decay_read", False)
    a, b, c, d, beta = m.items()
    assert m.meta.get("gap") is None and m.item_var is None
    K_ = m.K
    W_, D_, mu = pr.W[:, 0], pr.D, pr.mu
    nl = at.nl
    q, sv = np.zeros((nl, K_)), np.zeros((nl, K_))
    tl = np.full((nl, K_), np.nan)
    Pout, mout, vout = np.empty(at.n), np.empty(at.n), np.empty(at.n)
    x = at.x if xscale is None else at.x * xscale[at.l]
    gl = np.zeros(nl) if track_g else None
    if day_w:
        dsum, dcnt, dday = np.zeros(nl), np.zeros(nl), np.full(nl, -1, np.int64)
    for idx in at.steps:
        l = at.l[idx]
        t = at.t[idx]
        M = at.M[idx]
        Mf = M.astype(float)
        Sc = np.where(M, at.S[idx], 0)
        rr_all = GS.retention(t[:, None] - tl[l])
        qL, sL = q[l], sv[l]
        if decay_read:
            qL, sL = qL * rr_all, sL * rr_all
        den = 1 + D_[None, :] * qL
        phi = qL / den
        psi = (sL - mu[None, :] * qL) / den
        if gprec is None:
            A = 1 + (phi * W_ * W_).sum(1)
            mg, vg = (psi * W_).sum(1) / A, 1 / A
        else:
            A = gprec[l] + (phi * W_ * W_).sum(1)
            mg, vg = (gmean[l] * gprec[l] + (psi * W_).sum(1)) / A, 1 / A
        if track_g:
            gl[l] = mg
        rows = np.arange(len(idx))[:, None]
        qk, sk = qL[rows, Sc], sL[rows, Sc]
        Dk, muk, Wk = D_[Sc], mu[Sc], W_[Sc]
        denk = 1 + Dk * qk
        rho = Dk * qk / denk
        mk = (1 - rho) * (muk + Wk * mg[:, None]) + Dk * sk / denk
        load = (1 - rho) * Wk * Mf
        resid = Dk / denk * Mf
        nS = at.nS[idx].astype(float)
        mm = (mk * Mf).sum(1) / nS
        v = (load.sum(1) ** 2 * vg + resid.sum(1)) / nS ** 2
        it = at.i[idx]
        sx = mm + beta * x[idx]
        if day_w:
            day = (t // E.DAY).astype(np.int64)
            same = dday[l] == day
            sx = sx + day_w * np.where(same & (dcnt[l] > 0), dsum[l] / np.maximum(dcnt[l], 1), 0.0)
        ve = v
        if link_k:
            hp = 1 + 3 * link_k * sx ** 2
            sx = sx + link_k * sx ** 3
            ve = v * hp ** 2
        Pout[idx] = GS._probit_P(a[it], b[it], c[it], d[it], sx, ve)
        mout[idx], vout[idx] = mm, v
        g, J = F.step(a[it], b[it], c[it], d[it], sx, ve, at.y[idx], True)
        if link_k:
            g, J = g * hp, J * hp ** 2
        if day_w:
            r_ = at.y[idx] - Pout[idx]
            new = dday[l] != day
            dsum[l] = np.where(new, 0.0, dsum[l]) + r_
            dcnt[l] = np.where(new, 0.0, dcnt[l]) + 1
            dday[l] = day
        if decay_read:
            qb, sb = qk, sk
        else:
            rr = rr_all[rows, Sc]
            qb, sb = qk * rr, sk * rr
        qn = (qb + (J / nS)[:, None]) * Mf
        sn = (sb + ((J[:, None] * mk + g[:, None]) / nS[:, None])) * Mf
        r_, c_ = np.nonzero(M)
        q[l[r_], Sc[r_, c_]] = qn[r_, c_]
        sv[l[r_], Sc[r_, c_]] = sn[r_, c_]
        tl[l[r_], Sc[r_, c_]] = t[r_]
    return {"P": Pout, "m": mout, "v": vout, "g": gl}


def _ll(P, y):
    import numpy as np
    P = np.clip(P, 1e-6, 1 - 1e-6)
    return -(y * np.log(P) + (1 - y) * np.log(1 - P))


def readout_e3f(root, spec, seed, params):
    """A C0 world (spec on top), N params['n'], params['days'] school days; E3 calibrated on learners < n/2 and run on the
    rest; the four forms; held-out log loss (all answers; each learner's first 20; each learner's second half)."""
    import numpy as np
    os.environ["OVERRIDE"] = ",".join(list(spec.get("override", [])) + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()])
    import world as W
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    n, days = int(params["n"]), int(params["days"])
    W.N_LEARNERS = n
    sys.path.append(str(WM))                      # estimator.py (pinned, imported read-only; not in the clone)
    import estimator as E
    assert Path(E.__file__).resolve().parent == WM
    w = W.build(seed)
    st = {}
    lvl0 = w.theta[:, W.comp(W.MATHS, 0):W.comp(W.MATHS, 0) + W.PER_DOMAIN].mean(1)
    cls = w.cls.copy()

    def icc(x):
        cm = np.array([x[cls == c].mean() for c in np.unique(cls)])
        within = np.mean([x[cls == c].var(ddof=1) for c in np.unique(cls)])
        return float(cm.var(ddof=1) / (cm.var(ddof=1) + within))
    st["S_icc_start_level"] = icc(np.log(lvl0))
    st["S_sd_log_rate"] = float(np.log(W.rate(w)).std())
    for _ in range(days):
        W.school_day(w)
    n_short = W.K * W.ITEMS_PER_COMP
    item_comp = np.r_[np.arange(n_short) // W.ITEMS_PER_COMP, np.full(len(w.delta_item) - n_short, -1)]
    comp_items = {n_short + e * W.COMPOSITE_ITEMS + j: list(cs) for e, (_, cs) in enumerate(w.hyper)
                  for j in range(W.COMPOSITE_ITEMS)}
    lg = W.logs(w)
    cal_days = np.array([W.calendar(d_) for d_ in range(days + 1)])
    item_mc = w.item_mc & (item_comp >= 0)
    ob = E.observe(lg, E.item_components(item_comp, comp_items), item_mc, lambda d_: int(cal_days[d_]), composites=False)
    cal, te = ob.subset(ob.l < n // 2), ob.subset(ob.l >= n // 2)
    m = E.calibrate(cal, item_comp, item_mc, W.K, log=lambda *a_: None, **E.E3_EARLIER)
    at, atc = E.Att(te), E.Att(cal)
    ref = E.run_filter(at, m, adf=True)
    base = filter_x(E, at, m)
    st["null_filter_identical"] = bool(np.array_equal(ref["P"], base["P"]) and np.array_equal(ref["m"], base["m"])
                                       and np.array_equal(ref["v"], base["v"]))
    y = at.y
    cnt = np.bincount(at.l)
    cold = at.step < 20
    late = at.step >= (cnt[at.l] // 2)
    first = ~late

    def metrics(P, tag):
        ll = _ll(P, y)
        st[f"LL_all_{tag}"] = float(ll.mean())
        st[f"LL_cold_{tag}"] = float(ll[cold].mean())
        st[f"LL_late_{tag}"] = float(ll[late].mean())
    metrics(base["P"], "E3")
    # class prior: empirical Bayes over the calibration cohort's final g means by class
    oc = filter_x(E, atc, m, track_g=True)
    gcal, ccal = oc["g"], cls[atc.learners]
    cs = np.unique(ccal)
    means = np.array([gcal[ccal == c].mean() for c in cs])
    nc = np.array([(ccal == c).sum() for c in cs])
    wv = np.mean([gcal[ccal == c].var(ddof=1) for c in cs])
    tau2 = max(float(means.var(ddof=1) - np.mean(wv / nc)), 0.0)
    Bc = tau2 / (tau2 + wv / nc)
    st["S_class_tau2_g"] = tau2
    lut = dict(zip(cs, Bc * means))
    lutB = dict(zip(cs, Bc))
    ct = cls[at.learners]
    gmean = np.array([lut.get(c, 0.0) for c in ct])
    gvar = np.array([max(1.0 - lutB.get(c, 0.0) * tau2, 0.3) for c in ct])
    cp = filter_x(E, at, m, gmean=gmean, gprec=1 / gvar)
    metrics(cp["P"], "CP")
    # per-learner practice slope: multiplier chosen per learner on its first-half answers, scored on its second half
    grid = (0.5, 0.75, 1.0, 1.33, 2.0)
    per = []
    for s in grid:
        o = filter_x(E, at, m, xscale=np.full(at.nl, s))
        per.append(np.bincount(at.l[first], _ll(o["P"], y)[first], minlength=at.nl) + 2.0 * math.log(s) ** 2)
    sl = np.array(grid)[np.argmin(np.array(per), 0)]
    st["S_pl_share_not_1"] = float(np.mean(sl != 1.0))
    pl = filter_x(E, at, m, xscale=sl)
    metrics(pl["P"], "PL")
    # non-linear link: k on the calibration cohort
    kg = (-0.02, -0.01, 0.0, 0.01, 0.02, 0.04)
    llc = [float(_ll(filter_x(E, atc, m, link_k=k_)["P"], atc.y).mean()) for k_ in kg]
    kk = kg[int(np.argmin(llc))]
    st["S_nl_k"] = kk
    metrics(filter_x(E, at, m, link_k=kk)["P"], "NL")
    # a day state: weight on the calibration cohort
    dg = (0.0, 0.5, 1.0, 2.0)
    lld = [float(_ll(filter_x(E, atc, m, day_w=w_)["P"], atc.y).mean()) for w_ in dg]
    dw = dg[int(np.argmin(lld))]
    st["S_ld_w"] = dw
    metrics(filter_x(E, at, m, day_w=dw)["P"], "LD")
    for tag, key in (("CP", "cold"), ("PL", "late"), ("NL", "all"), ("LD", "all")):
        st[f"LL_gain_{tag}"] = st[f"LL_{key}_E3"] - st[f"LL_{key}_{tag}"]
    st["LL_gain_CP_cold"] = st["LL_gain_CP"]
    CL = _cl()
    return {"stats": st, "digest": CL.digest({"ref": ref["P"], "st": st})}


# ================================================================================================ parent side
def _lab():
    CL = _cl()
    scr = os.environ.get("RMISS_SCRATCH")
    assert scr, "set RMISS_SCRATCH"
    os.environ.setdefault("RSCREEN_SCRATCH", scr)
    return CL.Lab(Path(scr) / "lab"), CL


def readouts():
    CL = _cl()
    RS = _rs()
    KA = RS._ka_specs()
    specs = {k: v for k, v in KA.SPECS.items() if k != "B9"}
    R = CL.Readout
    return {"SIG": R.custom("missing_switches:readout_sig", {"n": N_SIG}, name=f"sig-n{N_SIG}"),
            "TGTX": R.custom("missing_switches:readout_tgtx", {"n": 1500, "ts": TS, "tf": TF}, name="tgtx-n1500"),
            "EVA": R.custom("rival_screen:readout_eva", {"n": 400}, name="eva-n400"),
            "KA": R.custom("rival_screen:readout_ka", {"n": 400, "specs": specs}, name="ka-c0-n400"),
            "E3F": R.custom("missing_switches:readout_e3f", {"n": N_E3F, "days": DAYS_E3F}, name=f"e3f-n{N_E3F}-d{DAYS_E3F}")}


def setup():
    lab, CL = _lab()
    RS = _rs()
    lab.freeze()
    lab.apply_edits(RS.EDITS + [START_CONST, START_EDIT], label="rival-screen floor plants + START_SCALE/START_H")
    for rid in SIG_RIVALS:
        lab.add_spec(spec_name(rid), RS.RIVALS[rid])
    lab.add_spec("SUPPRESSION", SUPPRESSION)
    for k, s in E3F_WORLDS.items():
        if k != "base":
            lab.add_spec(k, s)
    lab.add_spec("PLANT_FLOOR", {"set": {"FLOOR_FRAC": 0.1}})
    lab.add_spec("PLANT_DRAW", {"set": {"PLANT_DRAW": 1}})
    print("frozen at", lab.meta["commit"])


def _jobs(lab, rd, tree, name, seeds):
    return [lab.job(rd, tree, name, s, pythonpath=[str(HERE)]) for s in seeds]


def _run(lab, js, label, deadline=None):
    t0 = time.time()
    r = lab.run(js, workers=1, nice=10, quiet=True, deadline=deadline)
    print(f"{label}: {r['done']} done, {len(r['failed'])} failed, {r.get('left')} left in {time.time() - t0:.0f} s", flush=True)
    for f in r["failed"]:
        print("  FAILED", f, flush=True)
    return r


def floor_jobs(lab, R):
    js = []
    for k in ("SIG", "TGTX", "E3F", "EVA", "KA"):
        js += _jobs(lab, R[k], "head", "base", [0]) + _jobs(lab, R[k], "edit", "base", [0])
    js += _jobs(lab, R["SIG"], "head", "base", SEEDS[1:]) + _jobs(lab, R["SIG"], "edit", "PLANT_FLOOR", SEEDS) \
        + _jobs(lab, R["SIG"], "edit", "PLANT_DRAW", SEEDS)
    return js


def run_jobs(lab, R, sig_seeds):
    js = _jobs(lab, R["TGTX"], "head", "base", SEEDS[1:]) + _jobs(lab, R["TGTX"], "edit", "SUPPRESSION", SEEDS)
    js += _jobs(lab, R["EVA"], "head", "base", SEEDS[1:]) + _jobs(lab, R["EVA"], "edit", "SUPPRESSION", SEEDS)
    js += _jobs(lab, R["KA"], "head", "base", SEEDS[1:]) + _jobs(lab, R["KA"], "edit", "SUPPRESSION", SEEDS)
    js += _jobs(lab, R["E3F"], "head", "base", SEEDS[1:])
    for k in E3F_WORLDS:
        if k != "base":
            js += _jobs(lab, R["E3F"], "edit", k, SEEDS)
    for rid in SIG_RIVALS:
        js += _jobs(lab, R["SIG"], "edit", spec_name(rid), sig_seeds)
    return js


def cmd_floor():
    lab, CL = _lab()
    R = readouts()
    _run(lab, floor_jobs(lab, R), "floor")


def cmd_run():
    lab, CL = _lab()
    R = readouts()
    seeds = tuple(int(x) for x in os.environ.get("RMISS_SIG_SEEDS", "0,1,2,3").split(","))
    hours = float(os.environ.get("RMISS_HOURS", "1.9"))
    _run(lab, run_jobs(lab, R, seeds), "run", deadline=time.time() + hours * 3600)


# ----- statistics
def psign(vals, k=K):
    CL = _cl()
    return CL.paired_sign(vals, k=k)


def judge_floor(base, riv, direction, size=None):
    """Paired change rival - base on one statistic; the floor verdict string (Amendment 3)."""
    import numpy as np
    b, r = np.asarray(base, float), np.asarray(riv, float)
    if not (np.isfinite(b).all() and np.isfinite(r).all()):
        return {"verdict": "SIGNATURE UNRESOLVED: the statistic is undefined on some seed", "base": b.tolist(), "rival": r.tolist()}
    dd = r - b
    ps = psign(dd)
    bse = float(b.std(ddof=1) / math.sqrt(len(b)))
    rec = {"base_mean": float(b.mean()), "rival_mean": float(r.mean()), "change": ps["mean"], "paired_se": ps["se"],
           "base_seed_sd": float(b.std(ddof=1)), "sign_k3": ps["sign"], "n": len(b)}
    if isinstance(direction, tuple):
        v0 = direction[1]
        if abs(b.mean() - v0) <= K * bse:
            rec["verdict"] = "SIGNATURE UNRESOLVED: base already at the rival's value"
            return rec
        want = "+" if v0 > b.mean() else "-"
    else:
        want = direction
    rec["want"] = want
    if ps["sign"] == want:
        if size is not None:
            z = (r.mean() - size[0]) / math.sqrt(size[1] ** 2 + (r.std(ddof=1) / math.sqrt(len(r))) ** 2)
            rec["z_from_published"] = float(z)
            rec["verdict"] = "EXPRESSIBLE (sign and size)" if abs(z) <= K else "EXPRESSIBLE (sign; size short)"
        else:
            rec["verdict"] = "EXPRESSIBLE (sign; no printed size)"
    elif ps["sign"] == "0":
        rec["verdict"] = "NOT YET EXPRESSIBLE (no change clear at 3 SE)"
    else:
        rec["verdict"] = "NOT YET EXPRESSIBLE (wrong direction)"
    return rec


def _from_screen(scr, rid, stat, source):
    """Paired change from screen.json (mean and paired SE only: the records were deleted after collation)."""
    x = scr["rivals"][rid]
    if source == "TGT":
        r = x["tgt_rows"][stat]
        return r["head"], r["edit"], r["change"], r["paired_se"], r["head_seed_sd"]
    if source == "KA":
        r = x["ka"][stat]
        return r["base"]["g"], r["rival"]["g"], r["change_g"]["mean"], r["change_g"]["se"], None
    r = x["eva"][stat]
    return r["base"]["mean"], r["rival"]["mean"], r["change"]["mean"], r["change"]["se"], r["base"]["se"] * 2


def judge_from_summary(bm, rm, ch, se, direction, bsd=None, size=None, rse=None):
    rec = {"base_mean": bm, "rival_mean": rm, "change": ch, "paired_se": se, "base_seed_sd": bsd, "n": 4,
           "from": "screen.json (mean and paired SE)"}
    sign = "+" if ch > K * se else ("-" if ch < -K * se else "0")
    rec["sign_k3"] = sign
    if isinstance(direction, tuple):
        v0 = direction[1]
        bse = (bsd / 2) if bsd else None
        if bse is not None and abs(bm - v0) <= K * bse:
            rec["verdict"] = "SIGNATURE UNRESOLVED: base already at the rival's value"
            return rec
        want = "+" if v0 > bm else "-"
    else:
        want = direction
    rec["want"] = want
    if sign == want:
        if size is not None:
            z = (rm - size[0]) / math.sqrt(size[1] ** 2 + (rse or 0) ** 2)
            rec["z_from_published"] = z
            rec["verdict"] = "EXPRESSIBLE (sign and size)" if abs(z) <= K else "EXPRESSIBLE (sign; size short)"
        else:
            rec["verdict"] = "EXPRESSIBLE (sign; no printed size)"
    elif sign == "0":
        rec["verdict"] = "NOT YET EXPRESSIBLE (no change clear at 3 SE)"
    else:
        rec["verdict"] = "NOT YET EXPRESSIBLE (wrong direction)"
    return rec


def report():
    import numpy as np
    lab, CL = _lab()
    RS = _rs()
    KA = RS._ka_specs()
    R = readouts()
    scr = json.loads((OUT / "screen.json").read_text())
    res = {"label": "development evidence on spent seeds and targets; Amendment 3 of diag/rival_screen.py",
           "commit": lab.meta["commit"], "k": K, "seeds": list(SEEDS)}

    def ld(rd, tree, name, seeds=SEEDS):
        return {r["seed"]: r["stats"] for r in lab.load(rd, tree, name, seeds)}

    def dig(rd, tree, name, s=0):
        r = lab.load(rd, tree, name, [s])
        return r[0]["digest"] if r else None
    # ---- floors of the instruments
    fl = {"null_edit_eq_head": {k: dig(R[k], "head", "base") == dig(R[k], "edit", "base") and dig(R[k], "head", "base") is not None
                                for k in ("SIG", "TGTX", "E3F", "EVA", "KA")}}
    sb = ld(R["SIG"], "head", "base")
    sig_seeds = sorted(sb)
    pf = ld(R["SIG"], "edit", "PLANT_FLOOR")
    fl["SIG_plant_floor"] = judge_floor([sb[s]["P13_summer_loss"] for s in sorted(pf)],
                                        [pf[s]["P13_summer_loss"] for s in sorted(pf)], "+")
    pdraw = ld(R["SIG"], "edit", "PLANT_DRAW")
    sigkeys = sorted({f[0] for f in FLOOR.values() if f[1] == "SIG"} | {"X_recip_nom_minus_help"})
    flagged = []
    for k_ in sigkeys:
        ss = sorted(set(pdraw) & set(sb))
        dd = [pdraw[s][k_] - sb[s][k_] for s in ss]
        if np.isfinite(dd).all() and psign(dd)["sign"] != "0":
            flagged.append(k_)
    fl["SIG_inert_flagged"] = flagged
    fl["SIG_inert_verdict"] = "FLOOR PASS" if len(flagged) <= 3 else "FLOOR FAIL: NOT READ"
    fl["SIG_plant_verdict"] = ("FLOOR PASS" if fl["SIG_plant_floor"].get("verdict", "").startswith("EXPRESSIBLE") else "FLOOR FAIL: NOT READ")
    e3b = ld(R["E3F"], "head", "base")
    fl["E3F_filter_null"] = all(v.get("null_filter_identical") for v in e3b.values())
    sig_ok = all(fl["null_edit_eq_head"].values()) and fl["SIG_inert_verdict"] == "FLOOR PASS" and fl["SIG_plant_verdict"] == "FLOOR PASS"
    res["floors"] = fl
    res["sig_floor_ok"] = sig_ok
    # ---- expressibility per rival
    ex = {}
    for rid, (stat, src, direction, size, why) in FLOOR.items():
        rec = {"signature": stat, "readout": src, "direction": direction, "source_effect": why}
        if src == "BASE":
            rec["verdict"] = "IS THE BASE (the switch is inert at HEAD)"
        elif src == "NONE":
            rec["verdict"] = "SIGNATURE UNRESOLVED: no readout of the rival's effect"
        elif src in ("TGT", "KA", "EVA"):
            bm, rm, ch, se, bsd = _from_screen(scr, rid, stat, src)
            rse = None
            if src == "KA":
                rse = scr["rivals"][rid]["ka"][stat]["rival"]["se_g"]
                if size is not None:  # source amendment (16 Nov): the primary's size; Amendment 3a's doubling dropped
                    size = (KA.PUBLISHED[stat][0], math.sqrt(KA.PUBLISHED[stat][1] ** 2 + KA.PUBLISHED[stat][2] ** 2))
            rec.update(judge_from_summary(bm, rm, ch, se, direction, bsd=bsd, size=size, rse=rse))
        elif src == "SIG":
            if not sig_ok:
                rec["verdict"] = "SIGNATURE UNRESOLVED: SIG floor failed (NOT READ)"
            else:
                rv = ld(R["SIG"], "edit", spec_name(rid))
                ss = sorted(set(rv) & set(sb))
                rec.update(judge_floor([sb[s][stat] for s in ss], [rv[s][stat] for s in ss], direction, size))
                rec["seeds"] = ss
        elif src.startswith("SIG:"):
            ss = sorted(sb)
            v = [sb[s][stat] for s in ss]
            ps = psign(v)
            rec.update({"value_mean": ps["mean"], "se": ps["se"], "sign_k3": ps["sign"], "want": direction,
                        "verdict": "EXPRESSIBLE (sign; no printed size)" if ps["sign"] == direction else
                        ("NOT YET EXPRESSIBLE (no change clear at 3 SE)" if ps["sign"] == "0" else "NOT YET EXPRESSIBLE (wrong direction)")})
        elif src.startswith("TGTX:"):
            tb = ld(R["TGTX"], "head", "base")
            w_ = src.split(":")[1]
            tv = tb if w_ == "base" else ld(R["TGTX"], "edit", w_)
            ss = sorted(set(tv) & set(tb))
            v = [tv[s][stat] for s in ss]
            ps = psign(v)
            rec.update({"value_mean": ps["mean"], "se": ps["se"], "sign_k3": ps["sign"], "want": direction, "seeds": ss,
                        "verdict": "EXPRESSIBLE (sign; no printed size)" if ps["sign"] == direction else
                        ("NOT YET EXPRESSIBLE (no change clear at 3 SE)" if ps["sign"] == "0" else "NOT YET EXPRESSIBLE (wrong direction)")})
        elif src.startswith("E3F:"):
            w_ = src.split(":")[1]
            ev = e3b if w_ == "base" else ld(R["E3F"], "edit", w_)
            v = [ev[s][stat] for s in sorted(ev)]
            ps = psign(v)
            rec.update({"value_mean": ps["mean"], "se": ps["se"], "sign_k3": ps["sign"], "want": direction, "world": w_,
                        "verdict": "EXPRESSIBLE (sign; no printed size)" if ps["sign"] == direction else
                        ("NOT YET EXPRESSIBLE (no change clear at 3 SE)" if ps["sign"] == "0" else "NOT YET EXPRESSIBLE (wrong direction)")})
        x_ = scr["rivals"].get(rid)
        dg_ = None
        if src == "SIG" and sig_ok:
            pairs = [(dig(R["SIG"], "head", "base", s_), dig(R["SIG"], "edit", spec_name(rid), s_)) for s_ in SEEDS]
            dg_ = {"SIG": pairs} if all(a_ and b_ for a_, b_ in pairs) else None
        g_ = inert_guard(x_, dg_, floor=rec)
        if x_ is not None or dg_:
            rec["inert_guard"] = g_
            if g_["inert"]:
                rec["verdict"] = f"IS THE BASE (inert switch: {g_['basis']})"
        ex[rid] = rec
    res["inert_guard"] = sorted(r_ for r_, e_ in ex.items() if e_.get("inert_guard", {}).get("inert"))
    res["expressibility"] = ex
    # ---- the 8 new switches' readouts
    new = {}
    tb = ld(R["TGTX"], "head", "base")
    ts_ = sorted(tb)
    bands = CL.fit_config_bands(lab.dir / "head" / CL.WMREL)
    # suppression: a world switch, screened as the 32 were
    be, bk = ld(R["EVA"], "head", "base"), ld(R["KA"], "head", "base")
    se_, sk = ld(R["EVA"], "edit", "SUPPRESSION"), ld(R["KA"], "edit", "SUPPRESSION")
    ev, ef, es = RS.eva_compare(be, se_)
    kv, kf, ka = RS.ka_compare(KA, bk, sk)
    tg = RS.tgt_compare(lab, R["TGTX"], "SUPPRESSION", SEEDS)
    keys33 = set(scr["rivals"]["familiarity/none"]["tgt_rows"])
    tgt33 = {k: v for k, v in tg["side_effects"]["rows"].items() if k in keys33}
    moved33 = [m_ for m_ in tg["MOVED"] if m_.split(" (")[0] in keys33]
    new["self-concept/suppression-artefact"] = {
        "switch": "world constants V8E2_A, V8E2_C, KAPPA_SELF, KAPPA_NEAR, SC_A, SC_C = 0 (no causal comparison edge in any "
                  "self-concept path), read through the same regression statistics",
        "eva_flags": ef, "eva_size": es, "ka_toward": kf, "ka_away": ka, "tgt_MOVED": moved33,
        "tgt_IN": [k for k in tg["IN"] if k in keys33], "tgt_AWAY": [k for k in tg["AWAY"] if k in keys33],
        "eva": ev, "ka": kv, "tgt_rows": {k: {x: r[x] for x in ("head", "edit", "change", "head_seed_sd", "paired_se", "identical")}
                                          for k, r in tgt33.items()},
        "extra": {k: tg["side_effects"]["rows"][k] for k in tg["side_effects"]["rows"] if k.startswith("X_")},
        "max_dp_pos": max(abs(v["p_pos_rival"] - v["p_pos_base"]) for c, v in ev.items() if not v.get("level_only")),
        "class_flags": RS.classify(ef, kf, [k for k in tg["IN"] if k in keys33], moved33, ka, es)}
    # readings: base worlds only; EVA and KA never call these statistics (checked by search, Amendment 3)

    def pair(a_, b_):
        dd = [tb[s][a_] - tb[s][b_] for s in ts_]
        return {**psign(dd), "base": float(np.mean([tb[s][b_] for s in ts_])), "reading": float(np.mean([tb[s][a_] for s in ts_]))}
    p13 = pair("X_P13_dated", "P13_summer_loss")
    b13 = bands.get("P13_summer_loss")
    new["summer/measurement-artefact"] = {
        "switch": f"P13 read as a test-dated change: form 1301 {TS} school days before the break against form 1301 {TF} "
                  "school days after it (form 1302 after it reported); every other key unchanged by construction",
        "P13_immediate_vs_dated": p13, "P13_dated_form_change": pair("X_P13_dated_form", "P13_summer_loss"),
        "band": b13}
    r4 = [tb[s]["X_r4_corr_slope"] for s in ts_]
    ps4 = psign(r4)
    pub_se = (PUB_R4[2] - PUB_R4[1]) / 3.92
    z4 = (ps4["mean"] - PUB_R4[0]) / math.sqrt(ps4["se"] ** 2 + pub_se ** 2)
    new["value/R4-reliability"] = {
        "switch": "r(value, maths) read at the instrument's reliability per age and disattenuated on the value side "
                  "(TIMSS's r_latent); the world is the base (constant coupling, V8F_AF 0)",
        "corrected_slope_per_year": ps4, "published_latent_slope": {"value": PUB_R4[0], "ci95": PUB_R4[1:], "se": pub_se},
        "z_corrected_vs_published": z4,
        "V8E_r_value_pre_exp": {"harness_.80": float(np.mean([tb[s]["X_r_value_pre_exp_harness"] for s in ts_])),
                                "timss_.93": float(np.mean([tb[s]["X_r_value_pre_exp_timss"] for s in ts_])),
                                "band": bands.get("V8E_r_value_pre")},
        "planted_obs_minus_corr": psign([tb[s]["X_r4_obs_minus_corr"] for s in ts_])}
    new["peers/nominations-not-help"] = {
        "switch": "M4 read on nominations (patterns.m4_nominations: a helper named when they gave at least M4_C of the "
                  "asker's help events) instead of any help event",
        "M4_reciprocity": {"help": float(np.mean([sb[s]["M4_reciprocity"] for s in sig_seeds])),
                           "nominations": float(np.mean([sb[s]["M4N_reciprocity"] for s in sig_seeds])),
                           "band": [0.3, 0.6]},
        "M4_density": {"help": float(np.mean([sb[s]["M4_density"] for s in sig_seeds])),
                       "nominations": float(np.mean([sb[s]["X_M4N_density"] for s in sig_seeds])), "band": [0.03, 0.29]},
        "change_recip": psign([sb[s]["X_recip_nom_minus_help"] for s in sig_seeds]),
        "change_density": psign([sb[s]["X_density_nom_minus_help"] for s in sig_seeds])}
    e3 = {}
    for wname in E3F_WORLDS:
        ev_ = e3b if wname == "base" else ld(R["E3F"], "edit", wname)
        ss = sorted(ev_)
        row = {"seeds": ss}
        for k_ in ("LL_gain_CP", "LL_gain_PL", "LL_gain_NL", "LL_gain_LD"):
            row[k_] = psign([ev_[s][k_] for s in ss])
        for k_ in ("S_icc_start_level", "S_sd_log_rate", "S_class_tau2_g", "S_pl_share_not_1", "S_nl_k", "S_ld_w",
                   "LL_all_E3", "LL_cold_E3", "LL_late_E3"):
            row[k_] = float(np.mean([ev_[s][k_] for s in ss]))
        row["null_filter_identical"] = all(ev_[s]["null_filter_identical"] for s in ss)
        e3[wname] = row
    new["estimation"] = e3
    res["new8"] = new
    res["classes"] = classify_all(scr, ex, new)
    (OUT / "amend3.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    write_table(scr, res)


def _null_sign_change(e):
    """A SIZE ratio that is negative on a base comparison within K SE of zero: a sign change on a null base."""
    return e.get("ratio", 1.0) < 0 and abs(e["base"]["mean"]) <= K * e["base"]["se"]


def open_substate(x):
    """PLAYBOOK 12.2 step 2a: the OPEN sub-state of an expressible rival with no ENSEMBLE, CANDIDATE or AWAY flag.
    x: the rival's screen record (flags, eva)."""
    f = x["flags"]
    real, null = [], []
    for s_ in f.get("size", []):
        e = x["eva"][s_.split()[1]]
        if _null_sign_change(e):
            null.append(f"{s_.split()[1]} is a sign change on a null base ({e['base']['mean']:+.4f}, SE "
                        f"{e['base']['se']:.4f} -> {e['rival']['mean']:+.4f}; P(+) {e['p_pos_base']:.2f} -> "
                        f"{e['p_pos_rival']:.2f}), not a size change")
        else:
            real.append(s_)
    note = f"; {'; '.join(null)}" if null else ""
    if real:
        return f"OPEN: NEEDS A DESIGN ({', '.join(real)}{note})"
    if f.get("tgt_moved"):
        return f"OPEN: NEEDS A JOINT FIT (moves inside or sideways: {', '.join(f['tgt_moved'])}{note})"
    return f"OPEN: NEEDS A TARGET (nothing moves beyond seed SD on a target, known answer or design{note})"


# Every rival's next action and its fix-queue row (a working note not in this repository section 0), or the evidence that
# settles it. Written by the sink audit (out/audit/sink-audit-2026-11-16.md). A rival missing here fails the report.
SETTLED = ("TESTED: DISFAVOURED", "ADOPTED", "SETTLED FOR ADVICE")
NEXT_ACTION = {
    # OPEN (was PARK)
    "coupling/no-intrinsic-growth": ("discriminating-design search on E3's size; measure its advice spread; fix the base "
                                     "failure on IAFM_theta (base outside its band) before reading the signature", [87]),
    "attribution/error-run-quitting": ("design search run (row 88): NOT READ, its plant floor failed (completion saturates at long "
                                       "sessions); leads: completion separates the rules on every variant, C_rs at L24 confirmed "
                                       "(-.021, SE .005, fresh seeds), one sign-change lead (L8, hints off, spaced minus massed); "
                                       "amend the floor (a non-saturating plant reading, 8 seeds) and rerun; the stopping data question (a learner's after-failure stop propensity "
                                       "at a fixed error run, split-half, in the stopping-hazard corpora) to the "
                                       "data-expert as a candidate target; rerun the search on row 12's curve", [88, 195]),
    "summer/use": ("discriminating-design search on E1's size; SU2_share_rising to the data-expert as a target", [89]),
    "lesson/curriculum-ceiling": ("joint fit with the switch as a dial (P13, P2_self_concept, RE1); r(pre, gain) on "
                                  "ECLS-K:2011, corrected for regression to the mean, as a target", [90]),
    "transfer/no-span": ("construct check done (row 91: TG_ratio 2.55 -> 0.96 at 16 seeds, widened z 1.6, L_w -1.29, "
                         "leans to the base, not settled); an on-age invention-before-instruction transfer known answer "
                         "(articles requested); the base's far transfer sits near the floor (.09 vs .035)", [91, 194]),
    "discrimination/spacing-only": ("joint fit with B5 (verified d 1.21) as a target: the rival takes B5 .14 -> -.03; "
                                    "the interleaving-with-spacing-equal known answer (Kang & Pashler 2012) as a "
                                    "separating target", [92]),
    "discrimination/none": ("joint fit with B5 as a target (B5 .14 -> -.00); the similarity moderator (Brunmair & "
                            "Richter 2019) separates it from spacing-only", [93]),
    "options/misconception-only": ("C4S_gap is banded (>= .15) but the base fails it: fix the base, then score the "
                                   "rival on it", [94]),
    "goals/no-harvest-link": ("construct check done (row 95: G4_wa [sealed] -> [sealed] at 16 seeds, inside Fritz et al. "
                              "2023's prediction interval, L_w 0); a band on gaming or hint abuse against goals "
                              "(articles requested, data-expert)", [95, 193]),
    "discussion/confidence-only": ("M1_asymmetry is banded (>= 5) and the base fails it: fix the base; school-age "
                                   "discussion data to the data-expert (none known)", [96]),
    "value/R4-reliability": ("decide the reliability reading (row 63); read R4 on timss2023-longitudinal-g45 "
                             "(alpha rises .01-.07, against the plant's .23)", [63, 97]),
    "peers/nominations-not-help": ("read M4 on nominations at the next registration (row 64); then fit the rest of "
                                   "the gap; help-event data at these ages needs a collection", [64]),
    "estimation/class-prior": ("replicate on a real corpus with class ids (edmcup2023 class_id), held-out log loss", [98]),
    "item-memory/none": ("discriminating design and target T-REP (same-item repeats), from the ranked search", [28, 38]),
    # CANDIDATE FIX
    "memory/power-no-floor": ("history match with MEM_C free on the G1R pair (stage 3)", [61]),
    "known-state/logistic-only": ("joint fit on B8 (toward) and H1_bottom (away); masters' error spread as a target",
                                  [99]),
    "estimation/per-learner-dynamics": ("check on a real corpus before weighing", [67]),
    "estimation/nonlinear-link": ("widen k's grid, then read the size", [68]),
    # NOT YET EXPRESSIBLE: a switch fix, then re-screen
    "self-concept/suppression-artefact": ("build a measurement piece (correlated error between achievements) and a "
                                          "larger cross-domain plant", [62]),
    "summer/measurement-artefact": ("build a test-scale piece (vertical scaling, non-equated forms)", [65]),
    "belonging/standing-only": ("fix the switch, then re-screen", [71]),
    "spacing/v7f-deficient-processing": ("fix the switch on G9 (row 58), then re-screen", [72]),
    "spacing/m1f-failure-as-study": ("fix the switch, then re-screen", [73]),
    "belonging/none": ("find the other path that carries belonging to skipping; fix the switch", [74]),
    "effort/short-day-state": ("fix the switch or the X_day_carry readout", [75]),
    "observation/2pl-items": ("plant a discrimination spread to check the readout, then the switch", [76]),
    "memory/interference": ("fix the switch (MEM_INTF), then re-screen", [77]),
    "response/common-rate": ("make the switch reach the IAFM rate spread, then re-screen", [78]),
    "value/R3-realism-rises": ("fix the switch (V8F_AF 4), then re-screen", [79]),
    # SIGNATURE UNRESOLVED: a readout
    "spacing/forgetting-only": ("the readout exists (row 80: design a at 30, 90, 180 days, quitting off) but the base "
                                "has no spacing advantage at any lag: fix the base's spacing (row 53), then re-read", [53, 197]),
    "load/extraneous-design": ("a split-attention known answer and a presentation-format lever (articles requested)", [196]),
    "parental/none": ("joint fit with the switch as a dial (it moves H1_bottom and H1_top inside or toward); "
                       "PH_supportive's band is a correlation and the rival makes it undefined: the band read as a "
                       "covariance (X_PH_sup_cov) needs the help-count SD from the source (data-expert)", [80, 198]),
    # IS THE BASE, switch inert: the rival itself is unscreened
    "effort/no-rate-drift": ("the dial over drift SD .4-1.2 (or a lower-noise r(start, growth) readout), then the "
                             "screen at a value where the signature shows", [192]),
}
SETTLED_EVIDENCE = {
    "value/R1-slow-consolidation": "V8E_r_value_beta -.145 (SE .004), V8E_ach_to_value +.066 (SE .007), "
                                   "V8E_r_effort_pre -.065 (SE .009), each away from its band",
    "gaming/hard-item": "G2_share .053 -> .061 (SE .001), over its band edge .06 (moderate)",
    "peers/teacher-only": "H1_bottom .209 -> .250 (SE .002), away from its edge .20",
    "familiarity/none": "H1_bottom .209 -> .218 (SE .0013), away; weak (edge target, seed SD .001)",
    "chunking/none": "row 80: expressible (X_T1_dip_rate .0705 -> 0, SE .0009); screen: H1_bottom .209 -> .215 (SE "
                     ".0009), further above its edge .20; weak (edge target, seed SD .001), as familiarity/none",
    "memory/storage-retrieval": "row 80: expressible (X_relearn_savings 0 -> +.026, SE .001); screen: G1R_pav -.302 -> "
                                "-.332 (SE .0024), further below [-.22, -.06]; weak: the base is itself outside that band "
                                "and the joint fit found the G1R terms carry the largest inert score (row 152); re-read "
                                "after the base's G1R fix (row 198)",
    "estimation/low-dimensional-state": "a day state improves E3's held-out log loss on the base world by .0007 nats "
                                        "(SE .00006); weak (row 69)",
    "value/R0-status-quo": "the current form (V8F_AF 0 is the world.py default)",
    "attribution/mindset-mediator": "the current form (no parameters)",
}


def inert_guard(x, digests=None, floor=None):
    """Row 81: is a screened switch inert? x: its screen.json record; digests: {readout: [(base, rival), ...]} where
    per-seed records exist; floor: its expressibility record (a signature read on a readout the screen record does not
    hold, SIG or TGTX). Inert only if every readout recorded for it equals the base's. Returns {"inert", "basis"}."""
    if digests:
        same = all(b == r for pairs in digests.values() for b, r in pairs)
        return {"inert": same, "basis": f"digests equal on {', '.join(sorted(digests))}" if same else "digests differ"}
    if floor and ("change" in floor or "rival_mean" in floor):
        if floor.get("change") not in (0, 0.0, None) or floor.get("rival_mean") != floor.get("base_mean"):
            return {"inert": False, "basis": f"its signature {floor.get('signature')} ({floor.get('readout')}) differs "
                                             "from the base's"}
    if not x or "eva" not in x:
        return {"inert": False, "basis": "no screen record"}
    eva = all(r.get("identical") for r in x["eva"].values())
    ka = all(r.get("identical") for r in x.get("ka", {}).values()) if x.get("ka") else True
    tgt = all(r.get("identical") for r in x.get("tgt_rows", {}).values())
    inert = eva and ka and tgt and bool(x["eva"])
    return {"inert": inert,
            "basis": ("every evaluator comparison, known-answer contrast and target identical to the base per seed "
                      "(screen record; not full-output digests)") if inert else "a recorded statistic differs from the base"}


def settle(cl):
    """PLAYBOOK 12.0: each rival's (state, next action, rows). Raises SystemExit naming every sink."""
    out, bad = {}, []
    for rid, c in cl.items():
        st = c["class"] or "NONE"
        if "PARK" in st or ("equifinal" in st.lower() and "OPEN" not in st):
            bad.append(f"{rid}: state {st!r} is a retired outcome")
        settled = st.startswith(SETTLED) or (st.startswith("IS THE BASE") and (rid in IS_BASE or rid in SETTLED_EVIDENCE))
        if settled:
            ev = SETTLED_EVIDENCE.get(rid)
            if not ev:
                bad.append(f"{rid}: settled as {st!r} with no evidence recorded")
            out[rid] = {"state": st, "settled": True, "evidence": ev, "next_action": None, "rows": []}
            continue
        na = NEXT_ACTION.get(rid)
        if not na or not na[0] or not na[1]:
            bad.append(f"{rid}: state {st!r} has no next action and fix-queue row")
            continue
        out[rid] = {"state": st, "settled": False, "evidence": None, "next_action": na[0], "rows": list(na[1])}
    if bad:
        raise SystemExit("SINK STATES (PLAYBOOK 12.0): every rival must settle with evidence or name its next action "
                         "and fix-queue row:\n  " + "\n  ".join(bad))
    return out


def classify_all(scr, ex, new):
    """Amendment 3's classes for all 42 (40 non-base + 2 base), with PARK read as OPEN plus a sub-state (12.2 2a)."""
    out = {}
    for rid, e in ex.items():
        v = e["verdict"]
        x = None
        if rid in scr["rivals"]:
            x = scr["rivals"][rid]
            f = x["flags"]
            old = x["class"]
        elif rid == "self-concept/suppression-artefact":
            n_ = new[rid]
            f = {"advice": n_["eva_flags"], "ka_toward": n_["ka_toward"], "ka_away": n_["ka_away"], "tgt_in": n_["tgt_IN"],
                 "tgt_away": n_["tgt_AWAY"], "tgt_moved": n_["tgt_MOVED"], "size": n_["eva_size"]}
            old = n_["class_flags"]
            x = {"flags": f, "eva": n_["eva"]}
        else:
            f, old = None, None
        away = (f or {}).get("ka_away", []) + [f"target {k} away" for k in (f or {}).get("tgt_away", [])]
        cand = "ENSEMBLE" in (old or "") or "CANDIDATE FIX" in (old or "")
        g = inert_guard(scr["rivals"].get(rid), floor=e) if rid in scr["rivals"] else {"inert": False}
        if v.startswith("IS THE BASE") or g["inert"]:
            c = "IS THE BASE"
        elif f is None:
            c = None  # readings and estimator forms: set below
        elif v.startswith("EXPRESSIBLE"):
            if cand:
                c = old
            elif away:
                c = "TESTED: DISFAVOURED"
            else:
                c = open_substate(x)  # 12.2 step 2a: OPEN replaces PARK (the screen's flags pick the sub-state)
        elif v.startswith("NOT YET EXPRESSIBLE"):
            c = "NOT YET EXPRESSIBLE" + (f" (screen: {old})" if cand else "")
        else:
            c = "SIGNATURE UNRESOLVED" + (f" (screen: {old})" if cand else "")
        out[rid] = {"class": c, "floor": v, "screen_class": old, "away": away}
    for rid in IS_BASE:
        out[rid] = {"class": "IS THE BASE", "floor": "n/a", "screen_class": "not run (the base)", "away": []}
    # readings and estimator forms (no world change: EVA, KA and the 33 other than the read key are unchanged)
    s = new["summer/measurement-artefact"]
    e = ex["summer/measurement-artefact"]
    if not e["verdict"].startswith("EXPRESSIBLE"):
        out["summer/measurement-artefact"]["class"] = "NOT YET EXPRESSIBLE"
    else:
        bd = s["band"] or [0.05, 0.35]
        dist = lambda x: max(bd[0] - x, 0.0, x - bd[1])
        a0, a1 = dist(s["P13_immediate_vs_dated"]["base"]), dist(s["P13_immediate_vs_dated"]["reading"])
        out["summer/measurement-artefact"]["class"] = ("TESTED: DISFAVOURED" if a1 > a0 else
                                                       ("CANDIDATE FIX (reading)" if a0 > 0 and a1 == 0 else
                                                        "OPEN: NEEDS A JOINT FIT (the reading moves P13 inside or sideways)"))
    r4 = new["value/R4-reliability"]
    if ex["value/R4-reliability"]["verdict"].startswith("EXPRESSIBLE"):
        out["value/R4-reliability"]["class"] = ("TESTED: DISFAVOURED" if r4["z_corrected_vs_published"] < -K else
                                                "OPEN: NEEDS A TARGET (the base's corrected slope already matches the "
                                                "published latent slope; a reliability-by-age reading decides it)")
    else:
        out["value/R4-reliability"]["class"] = "NOT YET EXPRESSIBLE"
    p = new["peers/nominations-not-help"]
    if ex["peers/nominations-not-help"]["verdict"].startswith("EXPRESSIBLE"):
        tow = abs(p["M4_reciprocity"]["nominations"] - 0.45) < abs(p["M4_reciprocity"]["help"] - 0.45)
        inside = 0.3 <= p["M4_reciprocity"]["nominations"] <= 0.6
        out["peers/nominations-not-help"]["class"] = ("CANDIDATE FIX (reading)" if inside else
                                                      ("OPEN: NEEDS A JOINT FIT (moves M4_reciprocity toward its band, not in)" if tow
                                                       else "TESTED: DISFAVOURED"))
    else:
        out["peers/nominations-not-help"]["class"] = "NOT YET EXPRESSIBLE"
    est = new["estimation"]
    for rid, key in (("estimation/low-dimensional-state", "LL_gain_LD"), ("estimation/per-learner-dynamics", "LL_gain_PL"),
                     ("estimation/nonlinear-link", "LL_gain_NL"), ("estimation/class-prior", "LL_gain_CP")):
        v = ex[rid]["verdict"]
        g = est["base"][key]["sign"]
        if not v.startswith("EXPRESSIBLE"):
            c = "NOT YET EXPRESSIBLE"
        elif rid == "estimation/low-dimensional-state":
            c = "TESTED: DISFAVOURED (on the E3 feed)" if g == "+" else "OPEN: NEEDS A TARGET (the day state adds no clear gain on the base world)"
        else:
            c = ("CANDIDATE FIX (E3 form)" if g == "+" else
                 ("TESTED: DISFAVOURED (on the E3 feed)" if g == "-" else "OPEN: NEEDS A TARGET (no clear gain at the base world's own structure)"))
        out[rid]["class"] = c
    return out


def write_table(scr, res):
    ex, cl = res["expressibility"], res["classes"]
    st = settle(cl)  # fails before anything is written if a rival leaves without a state or a next action
    order = list(scr["order"]) + NEW8
    (OUT / "states.json").write_text(json.dumps(
        {"label": "PLAYBOOK 12.0 states of the 42 class-A rivals, from screen.json and amend3.json (no simulation); "
                  "development evidence on spent seeds and targets", "k": K, "states": st}, indent=1) + "\n")
    n_open = {}
    for v in st.values():
        k_ = v["state"].split(" (")[0]
        n_open[k_] = n_open.get(k_, 0) + 1
    L = ["# Rival screen: all 42 class-A rivals, PLAYBOOK 12.0 states (development evidence, spent seeds and targets)", "",
         "Generated by `diag/missing_switches.py table` (or `report`) from `screen.json` (the 32 run on 16 Nov) and "
         "`amend3.json` (the expressibility floor and the 8 switches built under Amendment 3), with the floors of the "
         "rivals given a readout under fix-queue row 80 read from `out/row80/result.json` when it exists; no simulation. Flags at "
         "k = 3 paired SE. PARK is retired (PLAYBOOK 12.0): an expressible rival that no single readout settles is OPEN "
         "with a sub-state, NEEDS A DESIGN (a SIZE flag: advice size changes without sign), NEEDS A JOINT FIT (moves "
         "targets inside their bands or sideways) or NEEDS A TARGET (nothing moves beyond seed SD). Every unsettled "
         "rival names its next action and fix-queue row (a working note not in this repository section 0); the command fails "
         "if one does not. `amend3.json` keeps Amendment 3's classes as recorded; `states.json` holds these. Floor of the "
         f"instruments: null edit = head {res['floors']['null_edit_eq_head']}; SIG plant {res['floors']['SIG_plant_verdict']}; "
         f"SIG inert {res['floors']['SIG_inert_verdict']} (flagged {res['floors']['SIG_inert_flagged']}); E3 filter clone "
         f"identical off: {res['floors']['E3F_filter_null']}.", "",
         "States: " + "; ".join(f"{k} {v}" for k, v in sorted(n_open.items())) + ".", "",
         "| # | rival | state (PLAYBOOK 12.0) | next_action (fix-queue row) | expressibility floor: signature, base -> rival, "
         "verdict | screen (16 Nov): class; moves away |",
         "|---|---|---|---|---|---|"]
    for i, rid in enumerate(order, 1):
        e, c, s_ = ex[rid], cl[rid], st[rid]
        if e.get("signature") is None or not ("change" in e or "value_mean" in e):
            fs = (f"`{e['signature']}` ({e['readout']}): " if e.get("signature") else "") + e["verdict"]
        elif "change" in e:
            fs = (f"`{e['signature']}` ({e['readout']}) {e['base_mean']:+.3f} -> {e['rival_mean']:+.3f}, change "
                  f"{e['change']:+.3f} (SE {e['paired_se']:.3f}), want {e.get('want', '?')}: {e['verdict']}")
        else:
            fs = (f"`{e['signature']}` ({e['readout']}) {e['value_mean']:+.4g} (SE {e['se']:.2g}), want {e['want']}: "
                  f"{e['verdict']}")
        na = (f"settled: {s_['evidence']}" if s_["settled"] else
              f"{s_['next_action']} ({', '.join('row ' + str(r) for r in s_['rows'])})")
        L.append(f"| {i} | `{rid}` | {s_['state']} | {na} | {fs} | "
                 f"{c['screen_class'] or 'MISSING SWITCH before Amendment 3'}"
                 f"{'; away: ' + ', '.join(c['away']) if c['away'] else ''} |")
    L += ["", "The base: " + "; ".join(f"`{k}` ({v})" for k, v in IS_BASE.items()) + "."]
    (OUT / "table.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


ROW80 = HERE / "out" / "row80" / "result.json"


def with_row80(ex: dict) -> dict:
    """ROW-80 AMENDMENT (17 Nov 2026; diag/row80_readouts.py, its docstring the pre-registration). The SIGNATURE
    UNRESOLVED rivals given a readout there carry its expressibility floor (judge_floor, unchanged) in place of
    Amendment 3's; amend3.json is not rewritten. Their class then follows classify_all's registered rules from the
    screen's flags, exactly as for any other rival."""
    if not ROW80.exists():
        return ex
    r80 = json.loads(ROW80.read_text())["expressibility"]
    out = dict(ex)
    for rid, rec in r80.items():
        out[rid] = {**rec, "amend3_verdict": ex[rid]["verdict"], "from": "out/row80/result.json"}
    return out


def cmd_table():
    """The 12.0 states and table.md from the committed JSON alone (no lab records, no simulation)."""
    scr = json.loads((OUT / "screen.json").read_text())
    res = json.loads((OUT / "amend3.json").read_text())
    res["expressibility"] = with_row80(res["expressibility"])
    res = {**res, "classes": classify_all(scr, res["expressibility"], res["new8"])}
    write_table(scr, res)


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    cmd = a[0] if a else ""
    {"setup": setup, "floor": cmd_floor, "run": cmd_run, "report": report, "table": cmd_table}.get(cmd, lambda: (_ for _ in ()).throw(SystemExit(__doc__)))()


if __name__ == "__main__":
    main()
