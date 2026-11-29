"""
Fix-queue row 266 (21 Nov 2026; decision): does the base model, at DAY LEVEL with every row 401 flag off (which
is what V1 and the flights run), forget a once-studied fact far faster than the evidence says?

DEVELOPMENT EVIDENCE ON SPENT SEEDS 0-3. Nothing is adopted and no constant or default is changed. This
docstring is the pre-registration: the readout, the references, the bands, the floor and the verdict strings were
committed before any run of this script. No statistic named below was computed before that commit. One thing was
worked out by hand from the constants before writing (disclosed, not hidden): a once-studied fact's stability is
STUDY_FRAC x S0 = 0.2 days, so its FSRS retrievability is about .68 after one day and .33 after seven, and the fact
engine adds MEM_FAST x exp(-t / MEM_FAST_DAYS) and subtracts a difficulty of mean 2.0 on the logit scale. That
arithmetic is why the bands below were written with a TOO FAST outcome in mind; it did not set any band edge, which
comes only from the sources listed.

Reads no corpus. Writes aggregates to out/row266-fact-retention/ and per-seed records to a working copy
(shared/paths scratch_root()/r266; no new environment variable is read).

WHAT IS RUN (the fact engine exactly as V1 and the evaluator call it; world.py on this branch has no row 401 flag, so
"every row 401 flag off" is HEAD world.py itself).
  World. config C2 = emulator_v2.R5 + emulator_v2.H via OVERRIDE (the configuration row 401's readouts and the flights'
         patterns runs use; none of its constants is read by the fact engine), N 1500, built with world.build(seed) and
         run with school_day to school day 180 (a warm world, as row 401's LAG and NIGHT). Seeds 0, 1, 2, 3 (spent).
  Facts. patterns._facts(b, comp(TYPING, 3), diff_mean, 7701): 20 fresh facts per learner on TYPING component 3 (TYPING
         is not a taught domain), difficulty drawn N(diff_mean, 0.7) once per fact from stream 7701 (run_facts' stream
         and FACT_DIFF). Asserted fresh before study: stab 0 and last_seen < 0 for every learner-fact. If not, the run
         stops: "NOT FRESH: NOT READ".
  Arms (each on its own W.branch of the warm world; calendar day cal0 = calendar(day 180)):
    ST  (primary) one study (update_stability study=True; last_seen = cal0), then one immediate retrieval of every fact
        with the answer shown (patterns._retrieve's constructed-response rule, n_times 1: y ~ recall_p, update_stability
        with feedback=patterns.FEEDBACK, last_seen = cal0). TRAINING ACCURACY = proportion of those retrievals correct.
    SS  one study, then a second study (study=True again) at cal0: Roediger & Karpicke's restudy arm.
    S   one study only.
  Retention: the expected recall probability recall_p(cal0 + t), mean over a learner's 20 facts, then over learners,
    at t = 0 (after training), 1, 2 and 7 calendar days. "Proportion correct" is this expectation; one Bernoulli draw per
    fact (own stream default_rng([seed, 2661])) gives the observed proportion used only for the learner-SD readout.
  Two difficulty levels: diff_mean 2.0 (PRIMARY: the engine's own FACT_DIFF, p9_testing, sp1f_spacing, run_facts), and
    diff_mean 3.0 (SECONDARY, "matched level"): chosen by hand before any run so that training accuracy sits near the
    sources' 70-79% (logit(.95) + 1.2 - logit(.73) is about 3.15; the 0.7 spread lowers mean p, so 3.0). Its verdict is
    reported and decides nothing.

THE READOUT AND THE STATISTIC.
  Primary statistic: the RETAINED RATIO r(t) = retention(t) / training accuracy, ST arm, diff 2.0, at t = 1 and t = 7
  days; mean over seeds, with SE over seeds. A ratio, not the absolute level, because the absolute level is set by the
  harness's difficulty (a choice) and every source below is read against its own immediate or criterion level.
  Also reported: absolute retention at 1 and 7 days, training accuracy, r(2) and the ratio to the t = 0 recall after
  training (rr0(t) = retention(t) / retention(0), Roediger & Karpicke's denominator, their 5-minute test), for ST, SS, S.

REFERENCES (only sources already read in full in this repo; pages are the sources' own; no wiki number is used).
  RK1 Roediger & Karpicke 2006, Psychological Science 17(3) 249-255, doi:10.1111/j.1467-9280.2006.01693.x, Exp 1,
      Fig. 1 p. 250, text p. 251 (read FULL: diag/SOURCE-CHECKS.md, row 176). Undergraduates, prose (idea units), one
      7-min study then a restudy (SS) or one free-recall test without feedback (ST); final test between subjects.
      ST 75% (5 min), 68% (2 d), 56% (1 wk): rr0(2 d) = .907, rr0(7 d) = .747.
      SS 81%, 54%, 42%: rr0(2 d) = .667, rr0(7 d) = .519.
  RK2 the same paper, Exp 2, pp. 251-253: SSST 78% -> 56% (rr0 7 d .718); STTT 71% -> 61% (.859); SSSS 83% -> 40% (.482).
  PAY Payne et al. 2012, PLoS ONE 7(3) e33079, doi:10.1371/journal.pone.0033079, Fig. 2 and text p. 4 (read FULL:
      reviews/2026-11-21-row401-sleep-sources.md section 3d). Adults, word pairs, trained to a 60% criterion (final
      training trial 68.6-78.6%, Table 2 p. 4). Retest minus training: 12 h awake +0.8 points; 24 h (one night either
      way) sleep-first +0.7 (SE 2.1), wake-first -6.5 (SE 2.6). Ratio to training at 24 h: .90 to 1.01 (computed here
      from the printed range of training levels; rounded once).
  WIL Wilhelm, Diekelmann & Born 2008, Learning & Memory 15(5) 373-377, doi:10.1101/lm.803708, Fig. 1A p. 374 (read
      FULL: sleep review section 1). Children 6-8, 20 word pairs to a 60% criterion; change over ~11 h awake +0.2 pairs
      (fig. read-off), over a night +1.8. With the criterion at 12 of 20 (its minimum), ratio about 1.02 awake, 1.15
      asleep. Indicative only (criterion level not printed).
  JAM James, Gaskell & Henderson 2020, JCPP 61(10) 1104-1115, doi:10.1111/jcpp.13253, Figs 2 and 4 pp. 5-6 (read FULL:
      sleep review section 3c). Children 8-12, novel names; 0 h -> 12 h awake ratios .77-.95; 0 h -> 24 h (AM group, a
      day then a night) .87-1.15 (fig. read-off, computed here).
  POT Potkin & Bunney 2012, PLoS ONE 7(8) e42191, doi:10.1371/journal.pone.0042191, Table 1 p. 3 (read FULL: sleep
      review section 3a). Ages 10-14, 10 paired associates, three study passes, no immediate test: after 12 h awake
      6.11 of 10 (SD 1.60), after 12 h with a night 7.37 (SD 1.74). No ratio (no immediate test); used for the learner SD.
  Not usable here and not used: Henderson et al. 2012 (novel word FORMS; recall rises over a week; levels in tables not
  in the manuscript read), Cepeda et al. 2008 (no single-study arm), Rohrer & Taylor 2007 (mathematics problems).

BANDS (written from the references above; widened for the mismatch: the sources are adults or children 6-14 with word
pairs or prose, trained to criterion or studied several times, while the simulated fact is studied once and retrieved
once; their denominators differ: criterion trial (PAY, WIL) or a 5-minute test (RK); every interval of a day or more
crosses at least one night, which the day-level model folds into its day curve).
  r(1 d): central about .95 (PAY .90-1.01, WIL about 1.02, JAM 24 h .87-1.15, and RK1 ST's 2-day .91 as a floor for
      1 day). BAND [.70, 1.15]. Lower edge: between the lowest ratio read at 12 h-2 d in any arm (RK1 SS .667) and the
      lowest test-arm ratio (JAM 12 h .77), lowered for one study against criterion training. Upper edge: JAM's 1.15.
  r(7 d): central about .75 (RK1 ST .747; RK2 SSST .718, STTT .859). BAND [.40, .95]. Lower edge: the weakest one-week
      arm read, restudy only (RK2 SSSS .482, RK1 SS .519), lowered by .08 for age and a single study. Upper edge: above
      STTT .859.
THE CEILING (stated, not tested): the references disagree with each other by about .15-.3 in ratio at a day (.77 to
  1.15 across PAY, WIL, JAM) and by about .14 at a week across RK's test arms (.72 to .86); differences in the model
  smaller than that cannot be called against them. The bands are therefore wide, and IN BAND means only "not outside
  what this set of sources allows", never "matches".

VERDICT (primary: ST arm, diff 2.0, seed means). Applied in order:
  "NO COMPARABLE SOURCE"  if training accuracy is outside [.40, .97] (no source trains so low or so high; the ratio's
                          meaning changes with the level on a logit scale).
  "TOO FAST"              if r(1 d) < .70 or r(7 d) < .40.
  "TOO SLOW"              if r(1 d) > 1.15 or r(7 d) > .95.
  "IN BAND"               otherwise.
  The same rule is applied and reported for diff 3.0 (secondary, decides nothing) and, with rr0 in place of r, to the
  SS arm against RK1 SS (reported only).

DETECTION FLOOR (run first; a FAIL stops the reading: "FLOOR FAIL: NOT READ").
  F1 plant MEM_FAST 1.2 -> 0.6 (halved). F2 plant MEM_FAST_DAYS 1.2 -> 2.4 (doubled). Each is applied on its own branch
  of the same warm world after the warm-up, by setting the module constant for the fact readout only (the fact items
  are fresh and recall_p has no learner term, so the warm world's history does not enter the readout; the plant is
  therefore exactly a change of MEM_FAST in the fact engine). Then restored, and asserted restored.
  PASS needs both: F1 lowers ST absolute retention at 1 day (diff 2.0) by more than 3 seed SE of the difference and
  lowers training accuracy; F2 raises ST retention at 1 day by more than 3 seed SE and leaves training accuracy within
  .005 of base. (A readout that cannot see a halving of the fast term cannot call its size.)
  NULL: the base arm run twice on two branches gives identical numbers (determinism of the readout), else "FLOOR FAIL".

DIAGNOSIS (computed for every run; read and written up only if the verdict is TOO FAST), ST arm, diff 2.0:
  D1 logit decomposition. recall logit = logit(clip(R, .02, .95)) + boost - difficulty exactly, so the mean drop from
     t = 0 to t is the sum of a retrievability part and a fast-term part; their shares at 1 and 7 days are reported,
     with the share of facts whose R is at the .95 clip at t = 0.
  D2 counterfactuals: retention at 1 and 7 days with the fast term held at its t = 0 value, with R held at its t = 0
     value, and the stability that would give RK1 ST's 7-day ratio (reported, not applied).
  D3 the engine's own rules: mean stability after training by training outcome (success vs failure with feedback) and
     retention at 7 days by training outcome. A failure-with-feedback item ending with HIGHER stability than a success is
     reported as "FEEDBACK RULE INVERTS" (update_stability: a failure with feedback gets max(S x FAIL_FRAC, FB_S x S0)).
  D4 tuned and held-out targets: P9 (patterns.p9_testing) on the same warm world, giving P9_recall_tested and
     P9_recall_restudied at 7 days; and a listing (by reading targets.yaml and holdout.yaml, no run) of every target or
     known answer whose harness goes through the fact engine (_facts, p9_testing, sp1f_spacing, ldf_practice,
     evaluate.run_facts).
  D5 learner variance. Latent SD (SD over learners of the 20-fact mean expected recall) at 1 and 7 days, observed SD
     (one draw per fact), the binomial-only SD, and the implied true-score SD in POT (sqrt(SD^2 - p(1-p)/10): wake
     .611 and SD .160 give about .04; sleep .737 and SD .174 give about .10). Reported as "LEARNER SD BELOW SOURCES" if
     the latent SD at 1 day is below .02 (half POT's lower value), else "LEARNER SD WITHIN SOURCES". The engine's
     recall_p has no learner term (no ability, no idiosyncratic term): the SD comes only from training outcomes.

COMMANDS
  python3 diag/row266_fact_retention.py job <seed>   one seed; writes $SCRATCH/seed<seed>.json
  python3 diag/row266_fact_retention.py smoke <seed> crash test at N 40, 4 days (output not read)
  python3 diag/row266_fact_retention.py run          seeds 0-3, two at a time, then report
  python3 diag/row266_fact_retention.py report       aggregates -> out/row266-fact-retention/result.json
Rounded numbers are rounded once, from the unrounded means.
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WM = HERE.parent
OUT = WM / "out" / "row266-fact-retention"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
sys.path.insert(0, str(layout.repo(WM) / "shared"))
import paths as _paths  # noqa: E402

SCRATCH = _paths.scratch_root() / "r266"
SEEDS = (0, 1, 2, 3)
DAY = 180
N = 1500
COMP_Q = 3
DIFF_SEED = 7701
DIFFS = (2.0, 3.0)
TIMES = (0, 1, 2, 7)
BAND = {1: (0.70, 1.15), 7: (0.40, 0.95)}
TRAIN_OK = (0.40, 0.97)
PLANTS = {"F1": ("MEM_FAST", 0.6), "F2": ("MEM_FAST_DAYS", 2.4)}
POT = {"wake": (0.611, 0.160), "sleep": (0.737, 0.174)}
SD_FLOOR = 0.02
REFS = {"RK1_ST": {2: 68 / 75, 7: 56 / 75}, "RK1_SS": {2: 54 / 81, 7: 42 / 81}, "RK2_SSST": {7: 56 / 78},
        "RK2_STTT": {7: 61 / 71}, "RK2_SSSS": {7: 40 / 83}, "PAY_24h": {1: (0.90, 1.01)},
        "WIL_wake_11h": {1: 1.02}, "JAM_24h": {1: (0.87, 1.15)}}


def c2_override():
    txt = (WM / "emulator" / "emulator_v2.py").read_text()
    r5 = re.search(r'^R5 = "([^"]*)"', txt, re.M).group(1)
    h = re.search(r'^H = "([^"]*)"', txt, re.M).group(1)
    return r5 + "," + h


def logit(p):
    return np.log(p / (1 - p))


def facts_readout(W, P, w, seed, diff_mean, arm, plant=None):
    """One arm on a fresh branch. Returns per-learner arrays and the decomposition pieces."""
    saved = {}
    if plant:
        name, val = plant
        saved[name] = getattr(W, name)
        setattr(W, name, val)
    try:
        b = W.branch(w)
        n = W.N_LEARNERS
        k = W.comp(W.TYPING, COMP_Q)
        every, items, diff, recall_p = P._facts(b, k, diff_mean, DIFF_SEED)
        if not ((b.stab[every, items] == 0).all() and (b.last_seen[every, items] < 0).all()):
            raise SystemExit("NOT FRESH: NOT READ")
        cal0 = W.calendar(b.day)
        allm = np.ones(len(every), bool)
        W.update_stability(b, every, items, None, np.zeros(len(items)), cal0, study=True)
        b.last_seen[every, items] = cal0
        train = None
        y = None
        if arm == "ST":
            p = recall_p(cal0, allm)
            y = b.rng.random(len(p)) < p
            W.update_stability(b, every, items, y, p, cal0, feedback=P.FEEDBACK)
            b.last_seen[every, items] = cal0
            train = y.reshape(n, -1).mean(1)
        elif arm == "SS":
            W.update_stability(b, every, items, None, np.zeros(len(items)), cal0, study=True)
            b.last_seen[every, items] = cal0
        stab = b.stab[every, items].astype(float)
        rev = b.rev_day[every, items].astype(float)
        seen = b.last_seen[every, items].astype(float)
        ret, parts = {}, {}
        for t in TIMES:
            cal = cal0 + t
            ret[t] = recall_p(cal).reshape(n, -1).mean(1)
            R = np.clip(W.retrievability(stab, cal - rev), 0.02, 0.95)
            boost = W.MEM_FAST * np.exp(-(cal - seen) / W.MEM_FAST_DAYS)
            parts[t] = (R, boost)
        return {"every": every, "items": items, "diff": diff, "train": train, "y": y, "stab": stab, "ret": ret,
                "parts": parts, "n": n}
    finally:
        for name, val in saved.items():
            setattr(W, name, val)
        if plant:
            assert getattr(W, plant[0]) == {"MEM_FAST": 1.2, "MEM_FAST_DAYS": 1.2}[plant[0]]


def summarise(r, seed):
    n = r["n"]
    out = {"ret": {str(t): float(v.mean()) for t, v in r["ret"].items()}}
    if r["train"] is not None:
        tr = float(r["train"].mean())
        out["train"] = tr
        out["ratio"] = {str(t): float(r["ret"][t].mean()) / tr for t in TIMES if t}
    out["ratio0"] = {str(t): float(r["ret"][t].mean() / r["ret"][0].mean()) for t in TIMES if t}
    out["latent_sd"] = {str(t): float(v.std(ddof=1)) for t, v in r["ret"].items()}
    rng = np.random.default_rng([seed, 2661])
    obs = {}
    for t in (1, 7):
        R, boost = r["parts"][t]
        pf = 1 / (1 + np.exp(-(logit(R) + boost - r["diff"])))
        draw = (rng.random(len(pf)) < pf).reshape(n, -1).mean(1)
        binom = float(np.sqrt((pf * (1 - pf)).reshape(n, -1).sum(1).mean()) / pf.reshape(n, -1).shape[1])
        obs[str(t)] = {"observed_sd": float(draw.std(ddof=1)), "binomial_sd": binom, "observed_mean": float(draw.mean())}
    out["obs"] = obs
    return out


def diagnose(r):
    R0, b0 = r["parts"][0]
    d = {"share_R_clipped_t0": float((R0 >= 0.95 - 1e-12).mean())}
    for t in (1, 7):
        R, bt = r["parts"][t]
        dR = float((logit(R0) - logit(R)).mean())
        dB = float((b0 - bt).mean())
        hold_b = 1 / (1 + np.exp(-(logit(R) + b0 - r["diff"])))
        hold_R = 1 / (1 + np.exp(-(logit(R0) + bt - r["diff"])))
        d[str(t)] = {"logit_drop_R": dR, "logit_drop_fast": dB, "share_R": dR / (dR + dB),
                     "ret_fast_held": float(hold_b.mean()), "ret_R_held": float(hold_R.mean())}
    y = r["y"]
    if y is not None:
        R7, b7 = r["parts"][7]
        p7 = 1 / (1 + np.exp(-(logit(R7) + b7 - r["diff"])))
        d["stab_after_success"] = float(r["stab"][y].mean())
        d["stab_after_failure"] = float(r["stab"][~y].mean()) if (~y).any() else None
        d["ret7_after_success"] = float(p7[y].mean())
        d["ret7_after_failure"] = float(p7[~y].mean()) if (~y).any() else None
        d["feedback_rule_inverts"] = bool((~y).any() and d["stab_after_failure"] > d["stab_after_success"])
    return d


def job(seed, smoke=False):
    """smoke: N 40, 4 warm days, written to $SCRATCH/smoke/ and never read (a crash test only)."""
    global N, DAY, SCRATCH
    seed = int(seed)
    assert seed in SEEDS, "spent seeds 0-3 only"
    if smoke:
        N, DAY, SCRATCH = 40, 4, SCRATCH / "smoke"
    os.environ["OVERRIDE"] = c2_override() + (f",N_LEARNERS={N}" if smoke else "")
    os.environ.setdefault("EMU_SCRATCH", str(SCRATCH))
    sys.path.insert(0, str(WM))
    os.chdir(WM)
    import world as W
    import patterns as P
    assert W.N_LEARNERS == N and not hasattr(W, "WD_CLOCK"), "HEAD world, no row 401 flag"
    t0 = time.time()
    w = W.build(seed)
    while w.day < DAY:
        W.school_day(w)
    rec = {"seed": seed, "warm_seconds": round(time.time() - t0, 1), "cal0": int(W.calendar(w.day))}
    base_a = facts_readout(W, P, w, seed, 2.0, "ST")
    base_b = facts_readout(W, P, w, seed, 2.0, "ST")
    rec["null_identical"] = bool(all(np.array_equal(base_a["ret"][t], base_b["ret"][t]) for t in TIMES)
                                 and np.array_equal(base_a["train"], base_b["train"]))
    del base_b
    arms = {}
    for dm in DIFFS:
        for arm in ("ST", "SS", "S"):
            r = base_a if (dm == 2.0 and arm == "ST") else facts_readout(W, P, w, seed, dm, arm)
            s = summarise(r, seed)
            if arm == "ST":
                s["diag"] = diagnose(r)
            arms[f"{arm}_d{dm}"] = s
    rec["arms"] = arms
    rec["plants"] = {}
    for key, pl in PLANTS.items():
        r = facts_readout(W, P, w, seed, 2.0, "ST", plant=pl)
        rec["plants"][key] = summarise(r, seed)
    p9 = P.p9_testing(w)
    rec["p9"] = {k: float(v) for k, v in p9.items()}
    rec["seconds"] = round(time.time() - t0, 1)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    (SCRATCH / f"seed{seed}.json").write_text(json.dumps(rec, indent=1))
    print(f"seed {seed}: {rec['seconds']} s", flush=True)


def ms(vals):
    v = np.asarray(vals, float)
    return {"mean": float(v.mean()), "se": float(v.std(ddof=1) / np.sqrt(len(v))), "per_seed": v.tolist()}


def verdict(train, r1, r7):
    if not (TRAIN_OK[0] <= train <= TRAIN_OK[1]):
        return "NO COMPARABLE SOURCE"
    if r1 < BAND[1][0] or r7 < BAND[7][0]:
        return "TOO FAST"
    if r1 > BAND[1][1] or r7 > BAND[7][1]:
        return "TOO SLOW"
    return "IN BAND"


def report():
    recs = [json.loads((SCRATCH / f"seed{s}.json").read_text()) for s in SEEDS]
    res = {"seeds": list(SEEDS), "n": N, "day": DAY, "config": "C2 (emulator_v2.R5 + H)", "bands": BAND,
           "references": REFS, "train_ok": TRAIN_OK}
    # floor
    null_ok = all(r["null_identical"] for r in recs)
    base1 = [r["arms"]["ST_d2.0"]["ret"]["1"] for r in recs]
    baset = [r["arms"]["ST_d2.0"]["train"] for r in recs]
    fl = {"null_identical": null_ok}
    ok = null_ok
    for key in PLANTS:
        d1 = ms([r["plants"][key]["ret"]["1"] - b for r, b in zip(recs, base1)])
        dt = ms([r["plants"][key]["train"] - b for r, b in zip(recs, baset)])
        z = d1["mean"] / d1["se"] if d1["se"] > 0 else float("inf") * np.sign(d1["mean"])
        if key == "F1":
            p = d1["mean"] < 0 and z < -3 and dt["mean"] < 0
        else:
            p = d1["mean"] > 0 and z > 3 and abs(dt["mean"]) <= 0.005
        fl[key] = {"d_ret1": d1, "z": float(z), "d_train": dt, "pass": bool(p),
                   "ratio1": ms([r["plants"][key]["ratio"]["1"] for r in recs]),
                   "ratio7": ms([r["plants"][key]["ratio"]["7"] for r in recs])}
        ok = ok and p
    fl["verdict"] = "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"
    res["floor"] = fl
    arms = {}
    for a in recs[0]["arms"]:
        A = {"ret": {t: ms([r["arms"][a]["ret"][t] for r in recs]) for t in recs[0]["arms"][a]["ret"]},
             "ratio0": {t: ms([r["arms"][a]["ratio0"][t] for r in recs]) for t in recs[0]["arms"][a]["ratio0"]},
             "latent_sd": {t: ms([r["arms"][a]["latent_sd"][t] for r in recs]) for t in recs[0]["arms"][a]["latent_sd"]},
             "obs": {t: {k: ms([r["arms"][a]["obs"][t][k] for r in recs]) for k in recs[0]["arms"][a]["obs"][t]}
                     for t in recs[0]["arms"][a]["obs"]}}
        if "train" in recs[0]["arms"][a]:
            A["train"] = ms([r["arms"][a]["train"] for r in recs])
            A["ratio"] = {t: ms([r["arms"][a]["ratio"][t] for r in recs]) for t in recs[0]["arms"][a]["ratio"]}
            A["verdict"] = verdict(A["train"]["mean"], A["ratio"]["1"]["mean"], A["ratio"]["7"]["mean"])
            dg = [r["arms"][a]["diag"] for r in recs]
            D = {"share_R_clipped_t0": ms([x["share_R_clipped_t0"] for x in dg])}
            for t in ("1", "7"):
                D[t] = {k: ms([x[t][k] for x in dg]) for k in dg[0][t]}
            for k in ("stab_after_success", "stab_after_failure", "ret7_after_success", "ret7_after_failure"):
                if all(x[k] is not None for x in dg):
                    D[k] = ms([x[k] for x in dg])
            D["feedback_rule_inverts"] = [x["feedback_rule_inverts"] for x in dg]
            A["diag"] = D
        arms[a] = A
    ss = arms["SS_d2.0"]
    arms["SS_d2.0"]["verdict_vs_RK1_SS_rr0"] = verdict(0.75, ss["ratio0"]["1"]["mean"], ss["ratio0"]["7"]["mean"])
    res["arms"] = arms
    prim = arms["ST_d2.0"]
    res["verdict"] = prim["verdict"] if ok else "FLOOR FAIL: NOT READ"
    res["verdict_secondary_d3.0"] = arms["ST_d3.0"]["verdict"]
    sd1 = prim["latent_sd"]["1"]["mean"]
    res["learner_sd"] = {"latent_sd_1d": sd1, "pot_true_sd": {k: float(np.sqrt(max(0.0, s ** 2 - p * (1 - p) / 10)))
                                                            for k, (p, s) in POT.items()},
                         "verdict": "LEARNER SD BELOW SOURCES" if sd1 < SD_FLOOR else "LEARNER SD WITHIN SOURCES"}
    res["p9"] = {k: ms([r["p9"][k] for r in recs]) for k in recs[0]["p9"]}
    res["seconds"] = [r["seconds"] for r in recs]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({"verdict": res["verdict"], "floor": fl["verdict"], "train": prim["train"]["mean"],
                      "ret1": prim["ret"]["1"]["mean"], "ret7": prim["ret"]["7"]["mean"],
                      "r1": prim["ratio"]["1"]["mean"], "r7": prim["ratio"]["7"]["mean"],
                      "secondary": res["verdict_secondary_d3.0"], "learner_sd": res["learner_sd"]["verdict"]}, indent=1))


def run():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    todo = [s for s in SEEDS if not (SCRATCH / f"seed{s}.json").exists()]
    live = []
    while todo or live:
        while todo and len(live) < 2:
            s = todo.pop(0)
            log = open(SCRATCH / f"seed{s}.log", "w")
            live.append((subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "job", str(s)], cwd=WM,
                                          stdout=log, stderr=subprocess.STDOUT), s))
        time.sleep(5)
        for p, s in list(live):
            if p.poll() is not None:
                live.remove((p, s))
                if p.returncode:
                    raise SystemExit(f"seed {s} failed: see {SCRATCH}/seed{s}.log")
    report()


if __name__ == "__main__":
    cmd = sys.argv[1]
    {"job": lambda: job(sys.argv[2]), "smoke": lambda: job(sys.argv[2], smoke=True), "run": run, "report": report}[cmd]()
