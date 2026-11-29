"""
Fix-queue row 266, the fix (21 Nov 2026; decision): a default-off switch FACT_FIX for the three defects row 266
found in the fact engine (diag/row266_fact_retention.py; out/row266-fact-retention/result.json; diag/README.md "Row
266"). DEVELOPMENT EVIDENCE ON SPENT SEEDS. No default changes; adoption is David's. This docstring is the
pass rule; it was committed alone, before any run of this script or of the build.

DISCLOSED BEFORE THE COMMIT (not hidden): the two settings below were derived with a numpy replica of the fact
engine's equations (world.py constants, row 266's ST arm: one study, one retrieval with the answer shown, difficulty
N(2.0, 0.7) from stream 7701, N 1500 and 40000, no world). The replica reproduces row 266's committed base numbers
(r(1 d) .467, r(7 d) .102, latent SD .019; row 266: .469, .103, .019). Under the derived settings it gives r(1 d) .896,
r(7 d) .747, latent SD at 1 day .074, training .869, and at difficulty 3.0 r .810 and .599. These are the replica's,
not the readouts below; no statistic of P1, P2 or P3 was computed before this commit.

THE BUILD (world.py, default FACT_FIX 0 = the code before it, bit-identical; the flag changes the fact engine only).
  One copy of each fact-engine equation, in world.py, called by every fact paradigm:
    fact_recall_p          patterns._facts' recall_p and p9_testing's recall_p (two copies before) now call it.
    fact_update_stability  every update_stability call of the fact engine: patterns._retrieve, sp1f_spacing,
                           ldf_practice, p9_testing; evaluate.run_facts (the evaluator's fact designs and B9);
                           checks.py's frozen reference for _retrieve. With FACT_FIX 0 it calls update_stability.
  Skill items are not changed: attempt(), restudy() and evaluator/workarounds.py (whose lines 88-91 copy attempt()'s
  memory term MEM_FAST + MEM_DUR x R for skill items, R30_CHECK_MEM only; no fact-engine equation) read the world's
  stability rules as before. facts.py (v7l's separate fact module, used by srl/cascade/choice, not by V1's
  patterns.main, the evaluator or the known answers) is a different engine and is not touched.

THE SETTINGS (each with its derivation; numbers rounded once, from the unrounded replica values).
 (1) FACT_S_STUDY = 11.0 days: the stability a first study of a fact leaves (was STUDY_FRAC x S0 = 0.2, two unsourced
     judgements). Derivation: the only one-study-one-test one-week ratio read in full is Roediger & Karpicke 2006
     (Psychological Science 17(3) 249-255, doi:10.1111/j.1467-9280.2006.01693.x), Exp 1 ST arm, Fig. 1 p. 250 and text
     p. 251: 75% at 5 min, 68% at 2 days, 56% at 1 week, so rr(2 d) = 68/75 = .907 and rr(7 d) = 56/75 = .747. The
     engine's ST retained ratio at 7 days, r(7) = recall(7 d) / training accuracy (row 266's readout), rises
     monotonically with the first-study stability; bisection on the replica gives r(7) = .747 at 11.0 days (with
     FACT_SD 0.46; 10.99 with FACT_SD 0). BAND: lower edge 9.6 days, the stability giving Exp 2's SSST ratio 56/78 =
     .718 (p. 252); no upper edge: with R clipped at .95 and the fast term gone after a week, the engine's r(7)
     saturates at .79 for stabilities above about 20 days, below Exp 2's STTT 61/71 = .859, so every value above about
     20 days is equally consistent with the sources. The 1-day ratio is not used to set it (it is .896 for any
     stability above about 5 days: the clip holds R at .95 for 0.46 x S days, so only the fast term falls by then);
     it is checked against row 266's band [.70, 1.15] (Payne et al. 2012 p. 4, .90-1.01 at 24 h; James et al. 2020
     pp. 5-6, .87-1.15). Mismatch, stated: RK used undergraduates, prose and a test WITHOUT feedback; the engine's ST
     arm shows the answer. A later study, a success and a failure without feedback keep the world's rules (a success
     at S > 0 multiplies S by grow; a failure halves it).
 (2) The feedback rule. Was: a failure with the answer shown leaves max(S x FAIL_FRAC, FB_S x S0) = 1.0 day, above a
     success's 0.28 at row 266's readout, so failed facts were recalled better a week later (.146 against .082). Now: a
     failure with the answer shown is the failure rule (S x FAIL_FRAC) followed by one study of the fact (the study
     rule, p 0 as every fact-paradigm study passes; FACT_S_STUDY if the trace is empty), never above the stability a
     success at the same S and p would give (min). No new constant: it composes two existing rules, and the cap makes
     "a success leaves stability at least as high as a failure with the answer shown" hold per item. FB_S is no longer
     read with FACT_FIX 1. UNVERIFIED, BAND WIDENED: FB_S's citation, Kornell, Hays & Bjork 2009
     (doi:10.1037/a0015729), has not been read and none of its numbers is used; the main session has asked David for
     the article. Until it is read the rule's outcome is bounded only by its two edges: S x FAIL_FRAC (the answer adds
     nothing) and the success's stability (the answer is as good as a correct retrieval). Both edges are reported
     (replica: r(7) .733 and .763; mean 7-day recall after a failure .384 and .586 against .674 after a success; at the
     upper edge a failed fact's mean stability exceeds the mean success's, 14.4 against 13.3, because failures are the
     low-p facts, though never above its own success counterfactual).
 (3) FACT_SD = 0.46 logits: a per-learner fact-memory term u ~ N(0, FACT_SD) added to the recall logit, drawn from its
     own stream np.random.default_rng([seed, 2664]) (no other stream moves; independent of every other learner trait,
     for want of a source on its correlation). Derivation: Potkin & Bunney 2012 (PLoS ONE 7(8) e42191,
     doi:10.1371/journal.pone.0042191), Table 1 p. 3, ages 10-14, 10 paired associates: 6.11 of 10 (SD 1.60) after 12 h
     awake and 7.37 (SD 1.74) after 12 h with a night. True-score SD = sqrt(SD^2 - p(1-p)/10) on the proportion scale:
     .0428 and .1044 (row 266's computation); midpoint .0736. The replica's between-learner SD of the 20-fact mean
     expected recall one day after training (row 266's latent SD) equals .0736 at FACT_SD 0.455; BAND 0.27-0.65 (SD
     .043-.104). Mismatch, stated: POT measures at 12 h with no immediate test and at levels .61-.74; the engine's
     1-day level is about .78, and a logit term gives a smaller SD on the proportion scale at a higher level.

THE READOUTS (a clone lab, lab/clone_lab.py, as rows 250 and 401 used it: Lab.freeze_applied, head/ = the commit before
the build, edit/ = HEAD with the build; R266F_SCRATCH/lab; per-seed records kept in out/row266-fact-fix/records/).
Specs: base {} (FACT_FIX 0) and fix {"set": {"FACT_FIX": 1}}. Seeds spent only.
  MAIN   patterns.main at config C2 (emulator_v2.R5 + H), N 1500: every stat and band check, digest without version
         (diag/row250_elim_correct.readout_main, imported).
  TGT    the 33 C2 targets (Readout.targets(1500)).    KA  the known-answer battery B1-B9 (Readout.ka(), N 400).
  EVAL   each evaluator design a-e as written (Readout.design(name), N 400).
  WORLD  a World hash: build(seed) at C2, N 1500, 60 school days; sha256 of every array attribute, the RNG states and
         the scalar fields.
  FACTS  row 266's readout (diag/row266_fact_retention.py's ST, SS and S arms, difficulty 2.0 and 3.0, times 0, 1, 2,
         7 days, on a C2 world warmed to school day 180, N 1500), with its update_stability calls routed through
         fact_update_stability (row 266's script calls update_stability directly, so it cannot see the flag; its own
         file is not edited), plus: per-item rule check (each failure's stability against the success counterfactual
         S x grow(S, p)), the two feedback-rule edges (failures' stabilities replaced, recall recomputed), two in-job
         plants (FACT_SD 0, FACT_S_STUDY 0.2; set on the module and restored, asserted), a determinism null, and
         patterns.p9_testing, sp1f_spacing and ldf_practice on the same warm world.
  DV2    patterns.main at discrimination_v2's BASE_OV (the harness flags HARNESS_1101, HARNESS_1101B, HARNESS_IAFM),
         N 1500, as discrimination_v2 Amendment 3's base runs; every stat. The base is those runs (R266F_BASE,
         seeds 0-9), used only if every simulator module their code fingerprint lists has the sha256 of head/'s copy.

PASS RULE (fixed here, before any run).
  P1 NULL (FACT_FIX 0, edit/ against head/, seed 0): MAIN, TGT, KA, EVAL (each of a-e) and WORLD digests identical.
     If not: "P1 FAIL", nothing else is run or read.
  P2 FIXES THE DEFECT (FACTS, edit/ fix, seeds 0-3, seed means; row 266's verdict rule and bands, unchanged):
     P2.0 preconditions, every one required before P2 is read:
          R0  FACTS at FACT_FIX 0 on edit/ reproduces row 266's committed per-seed ST d2.0 training accuracy and
              retention at 0, 1, 2 and 7 days (out/row266-fact-retention/result.json) to 1e-12, every seed 0-3;
          NULL the ST arm run twice on two branches is identical (every seed);
          FLOOR plant FACT_SD 0 (with FACT_FIX 1) gives latent SD at 1 day below .02 on every seed, and plant
              FACT_S_STUDY 0.2 gives r(7 d) below .40 on every seed (the readout sees both settings).
          If one fails: "P2 NOT READ" with the precondition.
     P2a RETENTION: row 266's verdict on ST d2.0 is "IN BAND": training in [.40, .97], r(1 d) in [.70, 1.15], r(7 d) in
         [.40, .95].
     P2b FEEDBACK NOT INVERTED: on every seed, (i) no failure with the answer shown has stability above its success
         counterfactual by more than 1e-9 days; (ii) mean stability after a failure <= after a success; (iii) mean
         expected recall at 7 days after a failure <= after a success.
     P2c LEARNER SD: latent SD (SD over learners of the 20-fact mean expected recall) at 1 day, ST d2.0, in
         [.0428, .1044] (Potkin & Bunney's implied true-score SDs, row 266).
  P3 NO HARM (edit/ fix against the base, paired seeds):
     P3.0 preconditions: the base runs' fingerprint matches head/ (above), and DV2 at FACT_FIX 0 on edit/, seed 0, gives
          stats identical to base-seed0's (canonical JSON). If one fails, the base is run on edit/ base, seeds 0-9,
          instead, and that is recorded.
     P3a TARGETS: every targets.yaml entry with role tuned or held-out and a band: IN if lo <= mean over seeds 0-9 <=
         hi, else OUT (row 262's verdict code, copied: a non-finite or missing value on any seed is NOT COMPUTABLE).
         A HARM is IN under the base and OUT under the fix, or computable under the base and NOT COMPUTABLE under the
         fix. EDGE as row 262 (a flip within one SE of a band edge), still a harm. OUT->IN is reported, not a harm.
     P3b KNOWN ANSWERS: KA head/ base against edit/ fix, known_answers.SEEDS: any contrast whose verdict changes is a
         harm (lab.ka_side_effects' verdicts_changed), whatever its direction; the direction (toward or away from the
         expected sign) is reported beside it.
     P3 passes with no harm in P3a and P3b.
  REPORTED, NOT CRITERIA: P9_testing's d and its two levels (DV2, seeds 0-9, base and fix; and FACTS, seeds 0-3),
     SP1f_best_gap and SP1f_means, LDf_low and LDf_high (FACTS, base and fix), B1, B2 and B9 (g, sign, verdict, z),
     each with the direction of the change; the diff 3.0 verdict; the SS arm's rr0 against Roediger & Karpicke Exp 1
     SS; the feedback-rule edges; every DV2 stat that moves by 3 base SDs.
  DECISION: "VALID CANDIDATE (P1, P2, P3 pass)" or "NOT A CANDIDATE: " followed by each failed criterion.

QUIT_CURVE (another session tests QUIT_CURVE 2 for V1): this build and every readout here run QUIT_CURVE at its world
default. The fact engine's recall and stability read no quitting state, and the facts are fresh to every learner, so
P2 cannot depend on it; P3's non-fact targets are unchanged by FACT_FIX by construction (only fact-engine calls
change), whichever QUIT_CURVE the world runs.

AMENDMENT 1 (21 Nov, before any readout ran): the first launch stopped in _first_build_commit (its git pathspec was
relative to the repository root but run from model/, so it found no commit); the pathspec is now world.py. No job
had started; nothing else changes.

AMENDMENT 2 (21 Nov, after P1's first run, before anything on the fix was run or read): P1's EVAL readout for design c
(c-third-grade-leaderboard) failed on BOTH trees before running anything: clone_lab's design readout refuses a design
with a population setting (above_factor 0.6) and says to run it through evaluate.run_component. Every other P1 digest
was identical. Design c is now read by a custom readout (EVALC: evaluate.run_component at levers world "base", N 400,
the plan's own population settings applied as evaluate.job applies them; digest of its full output); designs a, b, d
and e keep Readout.design. Nothing else changes.

AMENDMENT 3 (21 Nov, same rerun, nothing on the fix run or read): design c's head/ job failed because head/ holds
this script as it was at the commit before the build (no readout_evalc). The harness readouts (this script and
row250_elim_correct) are now imported from edit/diag for jobs on both trees; the simulator modules (world, patterns,
evaluate, ...) still come from each job's own tree, which is what P1 compares. Nothing else changes.

Reads no corpus. Scratch: R266F_SCRATCH (the lab); base runs: R266F_BASE. Aggregates: out/row266-fact-fix/.
    R266F_SCRATCH=<dir> R266F_BASE=<runs dir> python3 diag/row266_fact_fix.py run      # P1, P2, P3, report
    R266F_SCRATCH=<dir> R266F_BASE=<runs dir> python3 diag/row266_fact_fix.py report
"""
from __future__ import annotations

import contextlib
import hashlib
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WM = HERE.parent
OUT = WM / "out" / "row266-fact-fix"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
FACT_SEEDS = (0, 1, 2, 3)
DV2_SEEDS = tuple(range(10))
BASE_OV = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_IAFM=1"  # discrimination_v2.BASE_OV
DESIGNS = ("a-spaced-retrieval", "b-worked-examples-fading", "c-third-grade-leaderboard", "d-catalogue-adult-italian",
           "e-single-pack-retrieval")
SIM_MODULES = ("world.py", "patterns.py", "response.py", "open_tasks.py", "consolidate.py", "iafm.py", "targets.py")
# row 266's constants (diag/row266_fact_retention.py), unchanged
DIFFS, TIMES, COMP_Q, DIFF_SEED = (2.0, 3.0), (0, 1, 2, 7), 3, 7701
BAND = {1: (0.70, 1.15), 7: (0.40, 0.95)}
TRAIN_OK = (0.40, 0.97)
SD_BAND = (0.042803037275408386, 0.1043690567170174)  # row 266 result.json learner_sd.pot_true_sd
RK1_SS = {2: 54 / 81, 7: 42 / 81}
K = 3.0


# ------------------------------------------------------------------------------------------------ readouts (job side)
def _c2():
    import emulator_v2 as V2
    return [V2.R5, V2.H]


def _set(W, spec):
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"


def readout_world(root, spec, seed, params):
    """World hash: C2 world, N 1500, params['days'] school days."""
    os.environ["OVERRIDE"] = ",".join(_c2() + [f"{k}={v}" for k, v in spec.get("set", {}).items()])
    import world as W
    _set(W, spec)
    w = W.build(seed)
    for _ in range(int(params["days"])):
        W.school_day(w)
    h = hashlib.sha256()
    for name in sorted(vars(w)):
        v = getattr(w, name)
        if isinstance(v, np.ndarray):
            h.update(name.encode() + v.tobytes())
        elif isinstance(v, np.random.Generator):
            h.update(name.encode() + json.dumps(v.bit_generator.state, sort_keys=True, default=str).encode())
        elif isinstance(v, (int, float, bool, str)):
            h.update(f"{name}={v!r}".encode())
    return {"stats": {"day": int(w.day)}, "digest": h.hexdigest()}


def _arm(W, P, w, diff_mean, arm):
    """Row 266's facts_readout through the fact accessors: one branch, 20 fresh TYPING facts, one study, then ST (one
    retrieval with the answer shown), SS (a second study) or S (nothing)."""
    b = W.branch(w)
    n = W.N_LEARNERS
    every, items, diff, recall_p = P._facts(b, W.comp(W.TYPING, COMP_Q), diff_mean, DIFF_SEED)
    if not ((b.stab[every, items] == 0).all() and (b.last_seen[every, items] < 0).all()):
        raise SystemExit("NOT FRESH: NOT READ")
    cal0 = W.calendar(b.day)
    allm = np.ones(len(every), bool)
    W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal0, study=True)
    b.last_seen[every, items] = cal0
    s_pre = b.stab[every, items].astype(float)
    y = p = train = None
    if arm == "ST":
        p = recall_p(cal0, allm)
        y = b.rng.random(len(p)) < p
        W.fact_update_stability(b, every, items, y, p, cal0, feedback=P.FEEDBACK)
        b.last_seen[every, items] = cal0
        train = y.reshape(n, -1).mean(1)
    elif arm == "SS":
        W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal0, study=True)
        b.last_seen[every, items] = cal0
    ret = {t: recall_p(cal0 + t).reshape(n, -1).mean(1) for t in TIMES}
    return {"b": b, "every": every, "items": items, "recall_p": recall_p, "cal0": cal0, "s_pre": s_pre, "p": p, "y": y,
            "train": train, "ret": ret, "stab": b.stab[every, items].astype(float), "n": n}


def _summ(r):
    out = {"ret": {str(t): float(v.mean()) for t, v in r["ret"].items()},
           "ratio0": {str(t): float(r["ret"][t].mean() / r["ret"][0].mean()) for t in TIMES if t},
           "latent_sd": {str(t): float(v.std(ddof=1)) for t, v in r["ret"].items()}}
    if r["train"] is not None:
        tr = float(r["train"].mean())
        out["train"] = tr
        out["ratio"] = {str(t): float(r["ret"][t].mean()) / tr for t in TIMES if t}
    return out


def _st_diag(W, r, edges):
    y, s_pre, p, stab = r["y"], r["s_pre"], r["p"], r["stab"]
    grow = 1 + W.G_STAB * np.maximum(s_pre, 1e-6) ** -W.S_EXP * (np.exp(W.R_EFF * (1 - p)) - 1)
    succ_cf = np.where(s_pre > 0, s_pre * grow, W.S0)
    p7 = r["recall_p"](r["cal0"] + 7)
    d = {"stab_after_success": float(stab[y].mean()), "stab_after_failure": float(stab[~y].mean()),
         "ret7_after_success": float(p7[y].mean()), "ret7_after_failure": float(p7[~y].mean()),
         "max_excess_over_success_cf": float((stab[~y] - succ_cf[~y]).max()), "n_fail": int((~y).sum())}
    if edges:
        b, e, it = r["b"], r["every"], r["items"]
        keep = b.stab[e[~y], it[~y]].copy()
        tr = float(r["train"].mean())
        for name, val in (("none", s_pre[~y] * W.FAIL_FRAC), ("success", succ_cf[~y])):
            b.stab[e[~y], it[~y]] = val
            q = r["recall_p"](r["cal0"] + 7)
            d[f"edge_{name}"] = {"r7": float(q.reshape(r["n"], -1).mean(1).mean()) / tr,
                                 "ret7_after_failure": float(q[~y].mean()), "stab_after_failure": float(val.mean())}
        b.stab[e[~y], it[~y]] = keep
        assert np.array_equal(r["recall_p"](r["cal0"] + 7), p7)
    return d


def readout_facts(root, spec, seed, params):
    """Row 266's readout on the tree, with the plants, the null, the edges and P9/SP1f/LDf (docstring, FACTS)."""
    os.environ["OVERRIDE"] = ",".join(_c2() + [f"{k}={v}" for k, v in spec.get("set", {}).items()])
    import world as W
    import patterns as P
    _set(W, spec)
    assert W.N_LEARNERS == int(params["n"]) and not hasattr(W, "WD_CLOCK")
    w = W.build(seed)
    while w.day < int(params["day"]):
        W.school_day(w)
    rec = {"seed": seed, "fact_fix": int(W.FACT_FIX), "cal0": int(W.calendar(w.day)), "arms": {}}
    a1, a2 = _arm(W, P, w, 2.0, "ST"), _arm(W, P, w, 2.0, "ST")
    rec["null_identical"] = bool(all(np.array_equal(a1["ret"][t], a2["ret"][t]) for t in TIMES)
                                 and np.array_equal(a1["train"], a2["train"]))
    del a2
    for dm in DIFFS:
        for arm in ("ST", "SS", "S"):
            r = a1 if (dm == 2.0 and arm == "ST") else _arm(W, P, w, dm, arm)
            s = _summ(r)
            if arm == "ST":
                s["diag"] = _st_diag(W, r, edges=bool(W.FACT_FIX))
            rec["arms"][f"{arm}_d{dm}"] = s
            del r
    del a1
    if W.FACT_FIX:
        rec["plants"] = {}
        for name, val in (("FACT_SD", 0.0), ("FACT_S_STUDY", 0.2)):
            old = getattr(W, name)
            setattr(W, name, val)
            try:
                rec["plants"][name] = _summ(_arm(W, P, w, 2.0, "ST"))
            finally:
                setattr(W, name, old)
            assert getattr(W, name) == {"FACT_SD": 0.46, "FACT_S_STUDY": 11.0}[name]
    rec["p9"] = {k: float(v) for k, v in P.p9_testing(w).items()}
    rec["sp1f"] = P.sp1f_spacing(w)
    rec["ldf"] = P.ldf_practice(w)
    return {"stats": rec, "digest": hashlib.sha256(json.dumps(rec, sort_keys=True, default=float).encode()).hexdigest()}


def readout_evalc(root, spec, seed, params):
    """Amendment 2: an evaluator design through evaluate.run_component (as evaluate.job runs it), world 'base'."""
    os.environ["OVERRIDE"] = ""
    import compile as C
    import evaluate as E
    levers = C.load_levers()
    plan = C.compile_design(C.load_spec(Path(root) / "evaluator" / "designs" / f"{params['design']}.yaml"), levers)
    plan["run"]["n_learners"] = int(params["n"])
    if spec.get("set"):
        levers["worlds"]["base"] = {**levers["worlds"]["base"],
                                    "set": {**(levers["worlds"]["base"].get("set") or {}), **spec["set"]}}
    r = E.run_component(plan, "base", seed, levers)
    return {"stats": {"design": params["design"]},
            "digest": hashlib.sha256(json.dumps(r, sort_keys=True, default=float).encode()).hexdigest()}


def readout_dv2(root, spec, seed, params):
    """patterns.main at discrimination_v2's BASE_OV plus the spec's constants: every stat."""
    os.environ["OVERRIDE"] = ",".join([BASE_OV] + [f"{k}={v}" for k, v in spec.get("set", {}).items()])
    os.environ["TAG"] = f"r266f-s{seed}"
    import world as W
    _set(W, spec)
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = Path(P.__file__).with_name("out") / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    stats = json.loads(json.dumps(d["stats"], default=float))
    return {"stats": stats, "digest": hashlib.sha256(json.dumps(stats, sort_keys=True).encode()).hexdigest()}


# ------------------------------------------------------------------------------------------------ lab (parent side)
def _first_build_commit():
    log = subprocess.check_output(["git", "log", "--format=%H", "-S", "FACT_FIX, FACT_S_STUDY, FACT_SD", "--",
                                   "world.py"], cwd=WM, text=True).split()
    assert log, "the build is not committed"
    return log[-1] + "^"


def _lab():
    sys.path.insert(0, str(WM))
    from lab.clone_lab import Lab, Readout
    scr = os.environ.get("R266F_SCRATCH")
    assert scr, "set R266F_SCRATCH"
    lab = Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze_applied(base=_first_build_commit(), extra_files=[
            f"{WMREL}/diag/row266_fact_fix.py", f"{WMREL}/diag/row250_elim_correct.py", f"{WMREL}/checks.py"])
    lab.add_spec("base", {})
    lab.add_spec("fix", {"set": {"FACT_FIX": 1}})
    R = {"MAIN": Readout.custom("row250_elim_correct:readout_main", {"n": 1500}, name="main-c2-n1500"),
         "TGT": Readout.targets(1500), "KA": Readout.ka(),
         "WORLD": Readout.custom("row266_fact_fix:readout_world", {"days": 60}, name="world-c2-d60"),
         "FACTS": Readout.custom("row266_fact_fix:readout_facts", {"n": 1500, "day": 180}, name="facts-c2-d180"),
         "DV2": Readout.custom("row266_fact_fix:readout_dv2", {}, name="dv2-base-ov")}
    for d in DESIGNS:
        R[f"EVAL:{d}"] = Readout.design(d) if d != "c-third-grade-leaderboard" else Readout.custom(
            "row266_fact_fix:readout_evalc", {"design": d, "n": 400}, name=f"evalc-{d}-n400")  # Amendment 2
    return lab, R


def _pp(lab, tree):
    return [lab.dir / "edit" / WMREL / "diag"]  # Amendment 3: one harness for both trees


def _jobs(lab, rd, tree, spec, seeds):
    return [lab.job(rd, tree, spec, s, pythonpath=_pp(lab, tree)) for s in seeds]


P1_KEYS = ("MAIN", "TGT", "KA", "WORLD") + tuple(f"EVAL:{d}" for d in DESIGNS)


def _p1(lab, R):
    out = {}
    for name in P1_KEYS:
        h, e = (lab.load(R[name], t, "base", [0], strict=True) for t in ("head", "edit"))
        out[name] = {"head": h[0]["digest"] if h else None, "edit": e[0]["digest"] if e else None}
        out[name]["identical"] = bool(h and e and h[0]["digest"] == e[0]["digest"])
    return out


def run():
    lab, R = _lab()
    W2 = dict(workers=2, nice=15)
    print(lab.run([j for k in P1_KEYS for t in ("head", "edit") for j in _jobs(lab, R[k], t, "base", [0])], **W2),
          flush=True)
    p1 = _p1(lab, R)
    print("P1", {k: v["identical"] for k, v in p1.items()}, flush=True)
    if not all(v["identical"] for v in p1.values()):
        return report()
    print(lab.run(_jobs(lab, R["FACTS"], "edit", "base", FACT_SEEDS) + _jobs(lab, R["FACTS"], "edit", "fix", FACT_SEEDS)
                  + _jobs(lab, R["DV2"], "edit", "base", [0]) + _jobs(lab, R["DV2"], "edit", "fix", DV2_SEEDS), **W2),
          flush=True)
    if not _p30(lab, R)["ok"]:
        print(lab.run(_jobs(lab, R["DV2"], "edit", "base", DV2_SEEDS), **W2), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    ka = lab.ka_side_effects("fix", preflight=False, **W2)
    (OUT / "ka.json").write_text(json.dumps(ka, indent=1, default=float) + "\n")
    return report()


# ------------------------------------------------------------------------------------------------ report
def _ms(v):
    v = np.asarray(v, float)
    return {"mean": float(v.mean()), "se": float(v.std(ddof=1) / np.sqrt(len(v))), "per_seed": v.tolist()}


def _verdict(train, r1, r7):  # row 266's verdict, unchanged
    if not (TRAIN_OK[0] <= train <= TRAIN_OK[1]):
        return "NO COMPARABLE SOURCE"
    if r1 < BAND[1][0] or r7 < BAND[7][0]:
        return "TOO FAST"
    if r1 > BAND[1][1] or r7 > BAND[7][1]:
        return "TOO SLOW"
    return "IN BAND"


def _facts_table(recs):
    arms = {}
    for a in recs[0]["arms"]:
        A = {f: {t: _ms([r["arms"][a][f][t] for r in recs]) for t in recs[0]["arms"][a][f]}
             for f in ("ret", "ratio0", "latent_sd")}
        if "train" in recs[0]["arms"][a]:
            A["train"] = _ms([r["arms"][a]["train"] for r in recs])
            A["ratio"] = {t: _ms([r["arms"][a]["ratio"][t] for r in recs]) for t in recs[0]["arms"][a]["ratio"]}
            A["verdict"] = _verdict(A["train"]["mean"], A["ratio"]["1"]["mean"], A["ratio"]["7"]["mean"])
            dg = [r["arms"][a]["diag"] for r in recs]
            A["diag"] = {k: _ms([x[k] for x in dg]) for k in dg[0] if not k.startswith("edge_")}
            for k in [k for k in dg[0] if k.startswith("edge_")]:
                A["diag"][k] = {f: _ms([x[k][f] for x in dg]) for f in dg[0][k]}
            A["diag"]["per_seed_rule"] = [{k: x[k] for k in ("stab_after_success", "stab_after_failure",
                                                             "ret7_after_success", "ret7_after_failure",
                                                             "max_excess_over_success_cf")} for x in dg]
        arms[a] = A
    ss = arms["SS_d2.0"]
    arms["SS_d2.0"]["vs_RK1_SS"] = {"rr0_2": ss["ratio0"]["2"]["mean"], "rk_2": RK1_SS[2],
                                     "rr0_7": ss["ratio0"]["7"]["mean"], "rk_7": RK1_SS[7]}
    return {"arms": arms,
            "p9": {k: _ms([r["p9"][k] for r in recs]) for k in recs[0]["p9"]},
            "sp1f_best_gap": [r["sp1f"]["SP1f_best_gap"] for r in recs],
            "sp1f_means": {str(g): _ms([r["sp1f"]["SP1f_means"][i] for r in recs]) for i, g in enumerate((1, 3, 7, 14, 28))},
            "ldf": {k: _ms([r["ldf"][k] for r in recs]) for k in recs[0]["ldf"]}}


def _p2(lab, R):
    base = [r["stats"] for r in lab.load(R["FACTS"], "edit", "base", FACT_SEEDS, strict=True)]
    fix = [r["stats"] for r in lab.load(R["FACTS"], "edit", "fix", FACT_SEEDS, strict=True)]
    assert len(base) == len(fix) == len(FACT_SEEDS), "FACTS records missing"
    r266 = json.loads((WM / "out" / "row266-fact-retention" / "result.json").read_text())["arms"]["ST_d2.0"]
    r0 = []
    for i, r in enumerate(base):
        st = r["arms"]["ST_d2.0"]
        ok = abs(st["train"] - r266["train"]["per_seed"][i]) <= 1e-12 and all(
            abs(st["ret"][t] - r266["ret"][t]["per_seed"][i]) <= 1e-12 for t in ("0", "1", "2", "7"))
        r0.append(bool(ok))
    nulls = [r["null_identical"] for r in base + fix]
    floor_sd = [r["plants"]["FACT_SD"]["latent_sd"]["1"] for r in fix]
    floor_s = [r["plants"]["FACT_S_STUDY"]["ratio"]["7"] for r in fix]
    pre = {"R0_reproduces_row266": r0, "null_identical": nulls,
           "floor_FACT_SD0_latent_sd1": floor_sd, "floor_FACT_S_STUDY0.2_r7": floor_s,
           "ok": all(r0) and all(nulls) and all(x < 0.02 for x in floor_sd) and all(x < BAND[7][0] for x in floor_s)}
    tb, tf = _facts_table(base), _facts_table(fix)
    st = tf["arms"]["ST_d2.0"]
    rule = st["diag"]["per_seed_rule"]
    p2a = {"verdict": st["verdict"], "train": st["train"]["mean"], "r1": st["ratio"]["1"]["mean"],
           "r7": st["ratio"]["7"]["mean"], "pass": st["verdict"] == "IN BAND"}
    p2b = {"per_seed": rule,
           "i_no_failure_above_success_cf": all(x["max_excess_over_success_cf"] <= 1e-9 for x in rule),
           "ii_stab_fail_le_success": all(x["stab_after_failure"] <= x["stab_after_success"] for x in rule),
           "iii_ret7_fail_le_success": all(x["ret7_after_failure"] <= x["ret7_after_success"] for x in rule)}
    p2b["pass"] = p2b["i_no_failure_above_success_cf"] and p2b["ii_stab_fail_le_success"] and \
        p2b["iii_ret7_fail_le_success"]
    sd1 = st["latent_sd"]["1"]["mean"]
    p2c = {"latent_sd_1d": sd1, "band": SD_BAND, "pass": SD_BAND[0] <= sd1 <= SD_BAND[1]}
    return {"pre": pre, "P2a": p2a, "P2b": p2b, "P2c": p2c,
            "pass": pre["ok"] and p2a["pass"] and p2b["pass"] and p2c["pass"],
            "base": tb, "fix": tf, "secondary_d3.0": {"base": tb["arms"]["ST_d3.0"]["verdict"],
                                                       "fix": tf["arms"]["ST_d3.0"]["verdict"]}}


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _p30(lab, R):
    bdir = os.environ.get("R266F_BASE")
    out = {"base_dir": bdir}
    head = lab.dir / "head" / WMREL
    fp_ok = False
    if bdir and all((Path(bdir) / f"base-seed{s}.json").exists() for s in DV2_SEEDS):
        B = [json.loads((Path(bdir) / f"base-seed{s}.json").read_text()) for s in DV2_SEEDS]
        codes = {json.dumps(r["code"], sort_keys=True) for r in B}
        ovs = {r.get("override") for r in B}
        code = json.loads(codes.pop()) if len(codes) == 1 else {}
        sims = [m for m in SIM_MODULES if m in code]
        fp_ok = (len(ovs) == 1 and ovs.pop() == BASE_OV and {"world.py", "patterns.py"} <= set(sims)
                 and all(code[m] == _sha(head / m) for m in sims))
        out["fingerprint_modules"] = sims
    out["fingerprint_matches_head"] = bool(fp_ok)
    e0 = lab.load(R["DV2"], "edit", "base", [0], strict=True)
    same = False
    if fp_ok and e0:
        b0 = json.loads((Path(bdir) / "base-seed0.json").read_text())["stats"]
        same = json.dumps(b0, sort_keys=True) == json.dumps(e0[0]["stats"], sort_keys=True)
    out["edit_base_seed0_equals_base_run"] = bool(same)
    out["ok"] = bool(fp_ok and same)
    return out


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _p3a(B, A):
    """Row 262's verdict code (diag/row262_fam_half.py report), copied; harms as this docstring."""
    import yaml

    def mse(runs, k):
        v = [runs[s].get(k) for s in DV2_SEEDS]
        if not all(_num(x) for x in v):
            return None
        m = sum(v) / len(v)
        sd = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
        return m, sd / math.sqrt(len(v)), sd

    ents = __import__("targets_files").load(WM)["entries"]
    verdicts, harms, gains = {}, [], []
    for e in ents:
        if e.get("role") not in ("tuned", "held-out") or not isinstance(e.get("band"), list):
            continue
        k, (lo, hi) = e["key"], e["band"]
        b, a = mse(B, k), mse(A, k)
        if b is None or a is None:
            verdicts[k] = {"role": e["role"], "verdict": "NOT COMPUTABLE", "base_ok": b is not None, "fix_ok": a is not None}
            if b is not None and a is None:
                harms.append(k)
            continue
        vin = lambda m: lo <= m <= hi  # noqa: E731
        edge = lambda m, se: min(abs(m - lo), abs(m - hi)) <= se  # noqa: E731
        r = {"role": e["role"], "band": [lo, hi], "base": b[0], "base_se": b[1], "fix": a[0], "fix_se": a[1],
             "base_in": vin(b[0]), "fix_in": vin(a[0]), "identical": all(B[s][k] == A[s][k] for s in DV2_SEEDS)}
        r["flip"] = r["base_in"] != r["fix_in"]
        r["edge"] = r["flip"] and (edge(b[0], b[1]) or edge(a[0], a[1]))
        verdicts[k] = r
        if r["base_in"] and not r["fix_in"]:
            harms.append(k)
        elif r["fix_in"] and not r["base_in"]:
            gains.append(k)
    roles = {e["key"]: e.get("role") for e in ents}
    moved = {}
    for k in sorted(set(B[0]) & set(A[0])):
        b, a = mse(B, k), mse(A, k)
        if b is None or a is None or b[2] == 0:
            continue
        z = (sum(A[s][k] - B[s][k] for s in DV2_SEEDS) / len(DV2_SEEDS)) / b[2]
        if abs(z) >= K:
            moved[k] = {"role": roles.get(k, "unregistered"), "z_base_sd": z, "base": b[0], "fix": a[0]}
    return {"verdicts": verdicts, "harms": harms, "edge_harms": [k for k in harms if verdicts[k].get("edge")],
            "out_to_in": gains, "n_identical": sum(1 for v in verdicts.values() if v.get("identical")),
            "n_checked": len(verdicts), "moved_3sd": moved, "pass": not harms}


def _ka_rows(ka):
    rows = {}
    for cid in ("B1", "B2", "B9"):
        h, e = ka["head"]["contrasts"].get(cid, {}), ka["edit"]["contrasts"].get(cid, {})
        rows[cid] = {f"{side}_{f}": d.get(f) for side, d in (("base", h), ("fix", e))
                     for f in ("g", "sign", "verdict", "expected", "z_from_published")}
    return rows


def report():
    lab, R = _lab()
    res = {"design": "diag/row266_fact_fix.py docstring (pass rule committed alone before any run)",
           "label": "development evidence on spent seeds; nothing adopted", "commit": lab.meta["commit"],
           "base_commit": lab.meta.get("base"),
           "settings": {"FACT_S_STUDY": 11.0, "FACT_SD": 0.46, "feedback": "failure x FAIL_FRAC then one study, "
                        "capped at the success counterfactual (unverified, band widened)"}}
    fails = []
    res["P1"] = _p1(lab, R)
    p1ok = all(v["identical"] for v in res["P1"].values())
    if not p1ok:
        fails.append("P1 FAIL: " + ", ".join(k for k, v in res["P1"].items() if not v["identical"]))
    else:
        res["P2"] = _p2(lab, R)
        if not res["P2"]["pre"]["ok"]:
            fails.append("P2 NOT READ (precondition)")
        for c in ("P2a", "P2b", "P2c"):
            if res["P2"]["pre"]["ok"] and not res["P2"][c]["pass"]:
                fails.append(f"{c} FAIL")
        p30 = _p30(lab, R)
        res["P3"] = {"pre": p30}
        if p30["ok"]:
            bdir = Path(os.environ["R266F_BASE"])
            B = {s: json.loads((bdir / f"base-seed{s}.json").read_text())["stats"] for s in DV2_SEEDS}
            res["P3"]["base_source"] = "discrimination_v2 Amendment 3 base runs (R266F_BASE)"
        else:
            B = {r["seed"]: r["stats"] for r in lab.load(R["DV2"], "edit", "base", DV2_SEEDS, strict=True)}
            res["P3"]["base_source"] = "edit/ base runs (the frozen base did not match)"
        A = {r["seed"]: r["stats"] for r in lab.load(R["DV2"], "edit", "fix", DV2_SEEDS, strict=True)}
        assert set(B) == set(A) == set(DV2_SEEDS), "DV2 runs missing"
        res["P3"]["P3a"] = _p3a(B, A)
        res["P3"]["p9_dv2"] = {k: {"base": _ms([B[s][k] for s in DV2_SEEDS]), "fix": _ms([A[s][k] for s in DV2_SEEDS])}
                               for k in ("P9_testing", "P9_recall_tested", "P9_recall_restudied")}
        ka = json.loads((OUT / "ka.json").read_text())
        res["P3"]["P3b"] = {"verdicts_changed": ka["verdicts_changed"], "identical": ka["identical"],
                            "rows": ka["rows"], "B1_B2_B9": _ka_rows(ka), "pass": not ka["verdicts_changed"]}
        if res["P3"]["P3a"]["harms"]:
            fails.append("P3a HARM: " + ", ".join(res["P3"]["P3a"]["harms"]))
        if ka["verdicts_changed"]:
            fails.append("P3b HARM: known-answer verdict changed: " + ", ".join(ka["verdicts_changed"]))
    res["decision"] = "VALID CANDIDATE (P1, P2, P3 pass)" if not fails else "NOT A CANDIDATE: " + "; ".join(fails)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(res["decision"])
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
