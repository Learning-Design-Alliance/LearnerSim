"""
Row 401, the same-day failure rule: a third form, R401_SDF 3 (SHOWN, FLOORED), registered under row 401's pass rule
(diag/row401sdf_failure.py) beside form 1 and the release form 2, with Pashler et al. (2005) Fig. 2's order added as a
known-answer contrast. DEVELOPMENT EVIDENCE ON SPENT SEEDS (0-5). This docstring is the pre-registration (forms, jobs,
readouts, pass rule, adoption rule, rival scoring and verdict strings); the file is committed alone, before the build
and before any run. A failure is fixed only by a dated amendment committed before the read it affects. Written 22 Dec
2026.

WHY. The evaluator hole feedback-same-day-reversal (evaluator/levers.yaml; checks/test_feedback_type.py I6b, I8 and the
pinned leg): in the release base (R401_SDF 2, D0029) a graded failure on a fact already graded that day takes FSRS-6's
same-day Again rule when the answer is shown, S' = max(.001, .355 S^.934) (x .31-.36), and the engine's halving rule
when it is not (S x .5). So after the day's first graded attempt a failure WITH the answer keeps LESS stability than one
without, and with two or more graded rounds a day 30-day recall with the answer falls below recall without it. That runs
against Pashler et al. (2005). Row 401's test (diag/out/sameday-failure) rejected form 1 (FSRS's rule on every same-day
failure, which restores the order) because P9_testing left its band on one seed of six.

THE SOURCE FOR THE KNOWN ANSWER. Pashler, H., Cepeda, N. J., Wixted, J. T., & Rohrer, D. (2005). When does feedback
facilitate learning of words? JEP:LMC 31(1), 3-8. https://doi.org/10.1037/0278-7393.31.1.3 (Crossref record checked
22 Dec 2026: title, four authors, 2005, 31(1), 3-8). Read 22 Dec 2026 from the authors' manuscript on eScholarship
(qt7fg8h6zq, the "Previously Published Works" PDF; SHA-256 c09047ea39de8a882e359dc7787dcbfe73d1ee7c9d807ad9ef31bcc31ddfc68d),
Method (pp. 4-5) and Results with Fig. 2 (pp. 5-6): N 258 adults, 20 Luganda-English pairs, two study presentations,
then Test 1 and Test 2 in the same session with feedback between subjects (0-s blank, 5-s blank, correct/incorrect,
correct answer for 5 s), and a final test about one week later with no feedback. Fig. 2 panels B and C (items given no
response or a wrong response on Test 1): "the correct-answer feedback condition showed better final-test performance
than did any other condition (all pairwise comparisons of correct-answer vs. other feedback conditions, p < .05)";
"supplying the correct answer after an incorrect response increased 1-week retention by 494% as compared with the
no-feedback condition". Panel A (Test 1 correct): feedback condition made little difference (no main effect or
interaction of feedback, all ps > .05). Used here as an ORDER only (answer after an error beats no feedback at one
week); its 494% is reported beside the model's ratio, not banded (adult web sample, word pairs, and the model's scale
is not the source's).

BASE: the release base on LearnerSim dev as of 22 Dec 2026, this branch's base (release_base.REL + HARNESS; world.py's defaults are that base,
D0026), which reads R401_SD 3 and R401_SDF 2 (D0029).

THE BUILD (the commit after this one). world.py's R401_SDF accepts 3: in both item-memory updates (update_stability and
fact_update_stability), on the non-study branch, a same-day graded FAILURE on an item with S > 0 WITH the answer shown
(feedback) sets S' = max(R401_SDF_SMIN, S e^(w17 (w18 - 2)) S^-w19, S x FAIL_FRAC): FSRS-6's same-day Again rule,
floored at the engine's failure WITHOUT the answer (S x FAIL_FRAC, the rule an unshown same-day failure keeps at forms 2
and 3). A same-day failure without the answer keeps S x FAIL_FRAC; everything else is form 2's code. Reading: FSRS's
Again is a failure followed by the answer, so its rule applies to the same event, but showing the answer never leaves
less than not showing it (the order Pashler et al. report and the lever's invariant I6 states). Since the FSRS factor is
below FAIL_FRAC for every S above about .005, form 3 in effect gives a same-day failure with the answer S x .5, as
without it. R401_SDF outside {0, 1, 2, 3} raises ValueError at build() (the refusal now names 3 as allowed);
R401_SDF 3 with R401_SD 0 raises it as for 1 and 2. No random draw is added; no stamp changes. The default stays 2.
The build commit adds the Hypothesis invariant I9 (checks/test_feedback_type.py): at form 3 a same-day failure with the
answer is at least the one without it, and equals max(.001, FSRS, S x .5) exactly.

PREDICTIONS (arithmetic from the code, registered; G gates are verdict conditions below).
- (G1') F3 leaves P9_testing, P9_recall_tested and P9_recall_restudied exactly equal to REL on every seed (p9_testing's
  graded calls pass no feedback, and F3 differs from F2 only on failures with feedback).
- (G2) F1 lowers P9_testing or leaves it equal: a rise of the 6-seed paired mean by more than 2 paired SE is against it.
- FULL: in row 401's test F2 changed no FULL statistic against R401_SDF 0, so F3 (which differs from F2 only where F2's
  rule fires) is expected to leave every FULL statistic equal to REL. Not a gate: reported (count of moved targets).
- KA-C08 (study, same-day rounds with feedback until a success, gap, two retrievals with feedback, final): F3 gives a
  same-day failure with the answer S x .5 where F2 gives .31-.36 S, so gap 0 loses less than at F2 and the ratio is
  expected to FALL toward the R401_SDF 0 value (1.54 on the base of row 401's test; F2 1.64). Not a gate (its band is).
- PASH (below): + at F3 and F1; at REL its sign is not predicted (two graded rounds a day, the hole's boundary).
- HOLE (below): shown >= none on every seed at F1 (I8's own leg) and expected at F3; < at REL (the pinned leg).

SPECS (on top of world.py's defaults = the release base): REL = release_base.REL written (R401_SDF 2); F1 = REL +
R401_SDF 1; F3 = REL + R401_SDF 3; OFF0 = REL + R401_SDF 0 (reported beside PASH and HOLE only); BAD4 = REL + R401_SDF 4
(refusal); NOSD3 = REL + R401_SD 0 + R401_SDF 3 (refusal).

JOBS (each a fresh interpreter in a git worktree of the commit named; PRE = this commit, POST = the build commit;
per-job records in the scratch named by $R401SDF3_SCRATCH, deleted at the end; aggregates only to
diag/out/sameday-failure-shown/).
  FULL  patterns.py --seed s (N 1500, OVERRIDE = the spec, PORTABLE env as checks/fast_tier.py), every statistic.
        POST: REL, F1, F3 at seeds 0-5. PRE: REL at seed 0.
  KA    the known-answer battery (lab/clone_lab.readout_ka, N 1500, diag/known_answers.SPECS), REL, F1, F3 at seeds 0-5
        on POST; REL seed 0 on PRE. Scored by clone_lab.ka_table and ka_compare.
  C08S  KA-C08, row401sdf_failure.py's replica unchanged (N 1500): ratio = mean final at RI 35 gap 11 / gap 0. REL,
        F1, F3 at seeds 0-5 on POST, with and without the + .30 logit plant on the gap-11 RI-35 final; REL seed 0 on PRE.
  PASH  Pashler et al. (2005) Fig. 2 replica (N 1500; world.build(seed); the 20 facts of patterns._facts on
        comp(TYPING, 3), difficulty mean 2.0, item seed 7701, as C08S): two studies of the list at day c (study, as
        p9_testing's restudy), Test 1 and Test 2 graded at c, each fact once per test, final recall probability at
        c + 7 (no feedback, no update). Two arms on branches of one world: CA (feedback True after every graded attempt:
        the correct answer) and NONE (feedback False). Test 1 draws are equal in both arms (asserted; the arms differ
        only after Test 1). Per learner with at least one Test-1 failure, the mean final probability over the facts
        failed on Test 1 (Fig. 2 panels B and C pooled); averaged over those learners. PASH = CA - NONE. Also reported:
        the same over Test-1 successes (panel A), Test-2 accuracy on Test-1 failures, the list's mean final, and CA/NONE
        - 1 beside the source's +494%. REL, F1, F3, OFF0 at seeds 0-5 on POST; REL seed 0 on PRE. Floor variants at
        REL seeds 0-5: PLANT (+ .30 logit on CA's final probability on every fact) and NULLFB (the CA arm run with
        feedback False).
  HOLE  the hole's own route, as checks/test_feedback_type.recall_30 at N 1500 (world.build(seed), one school day,
        branch; one study of the 20 facts at c, graded rounds, recall probability at c + 44): MASSED = 12 rounds at c
        (MEM_FAST as the base); SPACED = 3 rounds at each of c, c + 2, c + 7, c + 14 with MEM_FAST 0 (the world without
        the short boost). Arms SHOWN (feedback True) and NONE. HOLE_M and HOLE_S = SHOWN - NONE. REL, F1, F3, OFF0 at
        seeds 0-5 on POST; REL seed 0 on PRE.
  MECH  row401sdf_failure.py's exact rule check (N 400, seeds 0-3; 3 school days; on the component path and the fact
        engine, steps c1 study at c, c2 c3 graded at c, c4 study at c, c5 graded at c, c6 c7 graded at c + 1, once
        without feedback and once with it), at R401_SDF 0, 1, 2 and 3, each call against its R401_SDF 0 result. Plus
        the two refusals.

NULL (nothing below is read unless it passes). N1 the fast tier on POST passes with IDENTITY exact (checks/fast_tier.py),
and E3's smoke check on POST passes. N2 FULL REL seed 0, KA REL seed 0, C08S REL seed 0, PASH REL seed 0, HOLE REL seed
0: POST = PRE by digest. Verdict "NULL: PASS (<n> of <n>)" or "NULL: FAIL (<list>)".

FLOOR (nothing below is read unless it passes).
  F1 THE RULE, exactly (MECH, both paths, both feedback sequences, modes 1, 2, 3): on every rule cell S' =
     float32(max(.001, S e^(w17 (w18 - 2)) S^-w19)) at modes 1 and 2 and float32(max(.001, that, S x FAIL_FRAC)) at
     mode 3, to 2.5e-7 relative; every other cell equals R401_SDF 0's result bit for bit; every stamp equals it; the
     generator's state is unchanged by any call.
  F2 WHERE THE RULE FIRES (MECH): mode 1 at c3, c5, c7 in both sequences and nowhere else; modes 2 and 3 the same calls
     in the feedback sequence and none in the other; mode 0 nowhere. Each path, seed and firing mode has >= 100 rule
     cells.
  F3 REFUSALS: BAD4 and NOSD3 raise ValueError at build().
  F4 PLANT on KA-C08: the ratio with the plant minus without, at REL, F1 and F3, > 0 on every seed and its mean > 3
     paired SE.
  F5 PASH SEES A KNOWN EFFECT: PASH(PLANT) - PASH(REL) > 0 on every seed 0-5 and its mean > 3 paired SE; PASH(NULLFB) is
     exactly 0 on every seed (both arms identical: the contrast is not built in).
Verdict "FLOOR: PASS" or "FLOOR: FAIL (<checks>)".

READ (POST, seeds 0-5, paired by seed against REL; reported in full).
  - P9_testing per seed against [.2, .9] with the plumbing string per seed; P6_support likewise.
  - EVERY BANDED TARGET of targets.current() that FULL reports (held-out bands are absent without the private file,
    D0068, and are not read): 6-seed mean at REL, F1, F3, band, the paired change, its SE and sign, IN/OUT. Every moved
    target is printed; the count of unmoved ones is printed.
  - KA-C08: ratio mean, SE, band label, every condition's mean, the change's sign against REL.
  - The known-answer battery: g and sign verdict per contrast at REL, F1, F3; ka_compare REL -> F1, REL -> F3.
  - PASH and HOLE at REL, F1, F3, OFF0: per seed, mean, SE; PASH's panel A, Test-2 and ratio readouts.

PASS RULE, per form s in {F1, F3} (row 401's (a)-(f), with (f) G1' for F3, and three additions):
  (a) NULL and FLOOR pass;
  (b) P9_testing inside [.2, .9] on every seed 0-5 with "PLUMBING OK" on every seed;
  (c) the KA-C08 ratio's 6-seed mean inside [1.2, 2.5];
  (d) no known-answer contrast's sign verdict at s moves against its expected sign relative to REL (as row 401);
  (e) no banded target whose 6-seed mean is inside its band at REL is outside it at s;
  (f) the direction gates: G1' for F3, G2 for F1;
  (g) PASHLER'S ORDER: PASH at s > 0 on every seed 0-5, and its mean - 2.571 SE > 0 (t, 5 df, two-sided 95%);
  (h) THE HOLE IS CLOSED: HOLE_M and HOLE_S at s >= 0 on every seed 0-5 (I8's property, shown at least none);
  (i) NON-INFERIORITY in every stratum (CLAUDE.md's adoption rule, 11 Dec 2026): for every banded target with finite
      band edges that is inside its band at REL and moved by s, and for KA-C08's ratio, REL's mean plus each end of the
      paired change's 95% interval (mean change -/+ 2.571 SE) lies inside the band. Margin and basis: each stratum's
      margin is its own distance from REL's mean to the band edge, because the band is where a decision changes (a
      target out of band fails the release gate); a move that stays inside the band in the worst case changes no
      decision. A target outside its band at REL is not a stratum the form can make worse in this sense; its change is
      reported.
  A form passes when all of (a)-(i) hold; otherwise its reasons are listed.

ADOPTION RULE ("better overall and no worse anywhere"). "No worse anywhere" is (a)-(f) and (i). "Better overall" is
(g) and (h) at s where REL fails (g) or (h): the form closes the defect that REL carries. If REL passes both (g) and (h)
there is nothing to close and no form is adopted. Among forms that pass and are better, the one with the higher rival
probability (below) is adopted; a tie in probability (within .01) goes to F3, the smaller change (it moves only failures
with the answer shown).

RIVAL SCORING (D0003; row 401's, reported for REL, F1 and F3, and used only to choose between forms that pass). Over the
banded targets with finite bands that move at F1 or F3, plus KA-C08's ratio with its band [1.2, 2.5]: per form the log
score -1/2 sum_t z_t^2 with z_t = |m - c| / sqrt(se^2 + (h/2)^2 + (h/4)^2), probabilities over {REL, F1, F3} with equal
priors, and a seed bootstrap (2000 resamples, default_rng(4017)) for a 95% interval and the share in which each form is
best. PASH and HOLE have no band and are not scored.

VERDICT (one line, exactly one of):
  "R401_SDF <s> PASSES: ADOPTED INTO THE RELEASE BASE" (s the adopted form);
  "R401_SDF STAYS 2: REL ALREADY HOLDS PASHLER'S ORDER AND THE HOLE IS CLOSED" (REL passes (g) and (h));
  "R401_SDF STAYS 2 (F1: <reasons>; F3: <reasons>)" when no form passes.
On adoption, in its own commit after the report: R401_SDF <s> in release_base.REL and as world.py's default (D0026),
the fast tier's reference and seed SDs and E3's smoke reference regenerated if they move, a plant in checks/plants.yaml,
the pinned hole leg (I6b, I8) and the hole in evaluator/levers.yaml updated, a band review and a D-record; the fast tier
must then pass. Otherwise R401_SDF stays 2, form 3 stays a switch value, and a D-record discloses what was tried. No
band, fast target or check is changed to make a form pass; if one would have to be, the job stops and goes to the
maintainer.

COMPUTE. Local, at most 2 jobs at once (memory under 3 GB; a FULL job about 1 GB), nice 10. FULL about 6-15 min a job
on a shared machine (19), KA 2-5 min (19), C08S, PASH, HOLE, MECH under 2 min each (about 80). Launched in batches that
each end within 30 minutes (`go --max-minutes 25`: no new job starts after that; per-job records are the checkpoint, a
finished job is never re-run), each batch tracked by a watcher.

    python3 diag/row401sdf3_shown.py setup <PRE commit> <POST commit>   # the two worktrees
    python3 diag/row401sdf3_shown.py go [workers] [--max-minutes M]    # jobs (resumable)
    python3 diag/row401sdf3_shown.py report                            # NULL, FLOOR, READ, scoring, verdict
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent  # model/diag
MODEL = HERE.parent
SCR = Path(os.environ["R401SDF3_SCRATCH"]) if os.environ.get("R401SDF3_SCRATCH") else None
OUT = HERE / "out" / "sameday-failure-shown"
SPENT = frozenset(range(32)) - {12}
SEEDS = [0, 1, 2, 3, 4, 5]
MECH_SEEDS = [0, 1, 2, 3]
N_FULL, N_KA, N_C08, N_MECH, N_PASH = 1500, 1500, 1500, 400, 1500
PLANT = 0.30
BAND_P9 = (0.2, 0.9)
BAND_C08 = (1.2, 2.5)
T5 = 2.571  # t quantile, 5 df, two-sided 95%
KA_CONDS = [(35, 0), (35, 1), (35, 11), (35, 21), (7, 0), (7, 1)]  # row 405's KA-C08
PORTABLE = {"NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR", "OPENBLAS_CORETYPE": "Haswell"}
IGNORED = {"seconds", "version"}
FORMS = ("F1", "F3")
NBOOT = 2000
MASSED = [(0, 12)]
SPACED = [(0, 3), (2, 3), (7, 3), (14, 3)]


def rel():
    sys.path.insert(0, str(MODEL))
    import release_base as RB
    sys.path.pop(0)
    return dict(RB.REL), dict(RB.HARNESS)


def spec_set(name: str) -> dict:
    """World constants of a spec (on top of world.py's defaults)."""
    R, _ = rel()
    return {"REL": R, "F1": {**R, "R401_SDF": 1}, "F3": {**R, "R401_SDF": 3}, "OFF0": {**R, "R401_SDF": 0},
            "BAD4": {**R, "R401_SDF": 4}, "NOSD3": {**R, "R401_SD": 0, "R401_SDF": 3}}[name]


def override(name: str) -> list[str]:
    return [f"{k}={int(v) if isinstance(v, bool) else v}" for k, v in spec_set(name).items()]


def canon(o) -> str:
    return json.dumps(o, sort_keys=True, separators=(",", ":"), default=repr)


def dig(o) -> str:
    return hashlib.sha256(canon(o).encode()).hexdigest()


# ------------------------------------------------------------------------------------------------ job side
def _paths(tree_model: Path):
    for p in (tree_model / "lab", tree_model / "emulator", tree_model / "evaluator", tree_model):
        sys.path.insert(0, str(p))
    os.chdir(tree_model)


def _world(tree_model: Path, name: str, n: int):
    """The world module of this tree, with the spec's constants set and asserted."""
    os.environ["OVERRIDE"] = ""
    import world as W
    assert Path(W.__file__).resolve().is_relative_to(tree_model.resolve()), W.__file__
    for k, v in spec_set(name).items():
        setattr(W, k, type(getattr(W, k))(v))
        assert getattr(W, k) == type(getattr(W, k))(v), k
    W.N_LEARNERS = int(n)
    return W


def _fresh():
    for m in list(sys.modules):
        if m in ("world", "patterns", "response", "open_tasks", "consolidate", "iafm", "targets"):
            sys.modules.pop(m)


def job_full(tree_model: Path, name: str, seed: int) -> dict:
    tag = f"r401sdf3-{name}-{os.getpid()}"
    env = dict(os.environ, OMP_NUM_THREADS="1", TAG=tag, **PORTABLE, OVERRIDE=",".join(override(name)))
    out = tree_model / "out" / f"patterns-v7k-ee-{tag}-seed{seed}.json"
    p = subprocess.run([sys.executable, "patterns.py", "--seed", str(seed)], cwd=tree_model, env=env,
                       capture_output=True, text=True)
    if p.returncode != 0 or not out.exists():
        raise RuntimeError(f"patterns.py failed ({p.returncode}): {p.stderr[-3000:]}")
    d = json.loads(out.read_text())
    out.unlink()
    body = {k: v for k, v in d.items() if k not in IGNORED}
    return {"stats": body, "digest": dig(body)}


def job_ka(tree_model: Path, name: str, seed: int) -> dict:
    import clone_lab as CL
    _, H = rel()
    spec = {"set": spec_set(name), "harness": H}
    CL._use(tree_model)
    KA = CL.known_answers_module()
    r = CL.readout_ka(tree_model, spec, seed, {"n": N_KA, "specs": KA.SPECS})
    return {"stats": r["stats"], "digest": r["digest"]}


def _c08s(W, P, seed, plant=0.0):
    """Row 405's KA-C08 replica, as diag/row401sdf_failure.py ran it (C08S); per condition the per-learner mean final
    recall. plant: + that logit on the gap-11 RI-35 final recall only (the floor's plant)."""
    import numpy as np
    w = W.build(seed)
    k = W.comp(W.TYPING, 3)
    n = W.N_LEARNERS
    res = {}
    for ri, gap in KA_CONDS:
        b = W.branch(w)
        every, items, diff, recall_p = P._facts(b, k, 2.0, 7701)
        cal0 = W.calendar(b.day)
        W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal0, study=True)
        W.stamp_seen(b, every, items, cal0)
        done = np.zeros(len(items), bool)
        for _ in range(10):
            who = ~done
            if not who.any():
                break
            p = recall_p(cal0, who)
            y = b.rng.random(len(p)) < p
            W.fact_update_stability(b, every[who], items[who], y, p, cal0, feedback=True)
            W.stamp_seen(b, every[who], items[who], cal0)
            done[np.flatnonzero(who)[y]] = True
        cal2 = cal0 + gap
        for _ in range(2):
            p = recall_p(cal2)
            y = b.rng.random(len(p)) < p
            W.fact_update_stability(b, every, items, y, p, cal2, feedback=True)
            W.stamp_seen(b, every, items, cal2)
        pf = recall_p(cal2 + ri)
        if plant and (ri, gap) == (35, 11):
            pf = 1 / (1 + np.exp(-(np.log(pf / (1 - pf)) + plant)))
        res[f"ri{ri}_g{gap}"] = pf.reshape(n, -1).mean(1)
    return res


def job_c08s(tree_model: Path, name: str, seed: int, plant: float = 0.0) -> dict:
    W = _world(tree_model, name, N_C08)
    import patterns as P
    res = _c08s(W, P, seed, plant)
    stats = {k: float(v.mean()) for k, v in res.items()}
    stats["ratio"] = stats["ri35_g11"] / stats["ri35_g0"]
    return {"stats": stats, "digest": dig({k: v.tolist() for k, v in res.items()})}


def _pash(W, P, seed, variant=""):
    """Pashler et al. 2005's design (PASH): two studies, Test 1 and Test 2 the same day with feedback per arm, final at
    +7 days. variant PLANT: + PLANT logit on CA's final; NULLFB: CA run with feedback False."""
    import numpy as np
    w = W.build(seed)
    k = W.comp(W.TYPING, 3)
    n = W.N_LEARNERS
    arms = {}
    for arm, fb in (("CA", variant != "NULLFB"), ("NONE", False)):
        b = W.branch(w)
        every, items, diff, recall_p = P._facts(b, k, 2.0, 7701)
        c = W.calendar(b.day)
        for _ in range(2):  # two presentations of the list (study, as p9_testing's restudy)
            W.fact_update_stability(b, every, items, None, np.zeros(len(items)), c, study=True)
            W.stamp_seen(b, every, items, c)
        ys = []
        for _ in range(2):  # Test 1, Test 2 (same session)
            p = recall_p(c)
            y = b.rng.random(len(p)) < p
            W.fact_update_stability(b, every, items, y, p, c, feedback=fb)
            W.stamp_seen(b, every, items, c)
            ys.append(y)
        pf = recall_p(c + 7)
        if variant == "PLANT" and arm == "CA":
            pf = 1 / (1 + np.exp(-(np.log(pf / (1 - pf)) + PLANT)))
        arms[arm] = (ys[0].reshape(n, -1), ys[1].reshape(n, -1), pf.reshape(n, -1))
    assert np.array_equal(arms["CA"][0], arms["NONE"][0]), "Test 1 draws differ between arms"
    y1 = arms["CA"][0]
    err, ok = ~y1, y1
    has_err, has_ok = err.any(1), ok.any(1)
    st = {}
    for arm, (_, y2, pf) in arms.items():
        st[f"{arm}_final_err"] = float(((pf * err).sum(1)[has_err] / err.sum(1)[has_err]).mean())
        st[f"{arm}_final_ok"] = float(((pf * ok).sum(1)[has_ok] / ok.sum(1)[has_ok]).mean())
        st[f"{arm}_t2_err"] = float(((y2 * err).sum(1)[has_err] / err.sum(1)[has_err]).mean())
        st[f"{arm}_final_all"] = float(pf.mean())
    st["test1_acc"] = float(y1.mean())
    st["learners_with_error"] = int(has_err.sum())
    st["PASH"] = st["CA_final_err"] - st["NONE_final_err"]
    st["PASH_ok"] = st["CA_final_ok"] - st["NONE_final_ok"]
    st["PASH_ratio_minus_1"] = st["CA_final_err"] / st["NONE_final_err"] - 1
    return st, {a: v[2].tolist() for a, v in arms.items()}


def job_pash(tree_model: Path, name: str, seed: int, variant: str = "") -> dict:
    W = _world(tree_model, name, N_PASH)
    import patterns as P
    st, raw = _pash(W, P, seed, variant)
    return {"stats": st, "digest": dig(raw)}


def _recall_44(W, P, w, days, shown, fast):
    import numpy as np
    old = W.MEM_FAST
    W.MEM_FAST = W.MEM_FAST if fast else 0.0
    try:
        b = W.branch(w)
        every, items, _, rp = P._facts(b, W.comp(W.TYPING, 3), 2.0, 7701)
        c0 = W.calendar(b.day)
        W.fact_update_stability(b, every, items, None, np.zeros(len(items)), c0, study=True)
        W.stamp_seen(b, every, items, c0)
        for d, k in days:
            for _ in range(k):
                pr = rp(c0 + d)
                y = b.rng.random(len(pr)) < pr
                W.fact_update_stability(b, every, items, y, pr, c0 + d, feedback=shown)
                W.stamp_seen(b, every, items, c0 + d)
        return rp(c0 + 44)
    finally:
        W.MEM_FAST = old


def job_hole(tree_model: Path, name: str, seed: int) -> dict:
    W = _world(tree_model, name, N_PASH)
    import patterns as P
    w = W.build(seed)
    W.school_day(w)
    st, raw = {}, {}
    for lab, days, fast in (("M", MASSED, True), ("S", SPACED, False)):
        for arm, shown in (("SHOWN", True), ("NONE", False)):
            r = _recall_44(W, P, w, days, shown, fast)
            st[f"{lab}_{arm}"] = float(r.mean())
            raw[f"{lab}_{arm}"] = r.tolist()
        st[f"HOLE_{lab}"] = st[f"{lab}_SHOWN"] - st[f"{lab}_NONE"]
    return {"stats": st, "digest": dig(raw)}


STAMPS = ("rev_day", "wd_rev", "last_seen", "wd_seen", "r401_grev")


def _instrument(W, fn_name, log):
    """Wrap W.<fn_name> (an item-memory update; it draws nothing): each call is first made at R401_SDF 0 on the same
    cells (the OFF result), the cells and stamps restored, then made as configured; the record compares the two."""
    import numpy as np
    orig = getattr(W, fn_name)
    fac_c = math.exp(W.R401_SD_W17 * (W.R401_SD_W18 - 2))

    def wrapped(w, idx, item, success, p, cal, study=False, feedback=False):
        idx, item = np.asarray(idx), np.asarray(item)
        mode = W.R401_SDF
        assert len(set(zip(idx.tolist(), item.tolist()))) == len(idx), "a call names a cell twice"
        names = [a for a in STAMPS if hasattr(w, a)]
        keep = {a: getattr(w, a)[idx, item].copy() for a in names}
        S = w.stab[idx, item].copy()
        rng0 = canon(w.rng.bit_generator.state)
        same = np.asarray(W._r401_same_day(w, idx, item, cal), bool)
        W.R401_SDF = 0
        try:
            orig(w, idx, item, success, p, cal, study=study, feedback=feedback)
        finally:
            W.R401_SDF = mode
        off = w.stab[idx, item].copy()
        off_st = {a: getattr(w, a)[idx, item].copy() for a in names}
        for a, v in keep.items():
            getattr(w, a)[idx, item] = v
        w.stab[idx, item] = S
        orig(w, idx, item, success, p, cal, study=study, feedback=feedback)
        new = w.stab[idx, item].copy()
        fail = np.zeros(len(idx), bool) if study else ~np.asarray(success, bool)
        fires = mode == 1 or (mode in (2, 3) and bool(feedback))
        rule = (fail & (S > 0) & same) if fires else np.zeros(len(idx), bool)
        Sf = S.astype(float)
        exp = np.maximum(W.R401_SDF_SMIN, Sf * fac_c * np.maximum(Sf, 1e-12) ** -W.R401_SD_W19)
        if mode == 3:
            exp = np.maximum(exp, Sf * W.FAIL_FRAC)
        exp = exp.astype(np.float32)
        relerr = np.abs(new.astype(float) - exp.astype(float)) / np.maximum(np.abs(exp.astype(float)), 1e-30)
        log.append({"fn": fn_name, "cal": int(cal), "study": bool(study), "feedback": bool(feedback),
                    "mode": int(mode), "cells": int(len(idx)), "fail": int(fail.sum()), "rule": int(rule.sum()),
                    "rule_max_relerr": float(relerr[rule].max()) if rule.any() else 0.0,
                    "other_equal_off": bool(np.array_equal(new[~rule], off[~rule])),
                    "n_differ_off": int((new != off).sum()),
                    "stamps_equal_off": all(np.array_equal(getattr(w, a)[idx, item], v) for a, v in off_st.items()),
                    "rng_unchanged": canon(w.rng.bit_generator.state) == rng0,
                    "S_before": float(Sf.mean()), "S_off": float(off.mean()), "S_after": float(new.mean())})
    setattr(W, fn_name, wrapped)
    return orig


def job_mech(tree_model: Path, seed: int) -> dict:
    import numpy as np
    out = {}
    for mode in (0, 1, 2, 3):
        for fb in (False, True):
            _fresh()
            W = _world(tree_model, "REL", N_MECH)
            import patterns as P
            W.R401_SDF = mode
            w = W.build(seed)
            for _ in range(3):
                W.school_day(w)
            c = W.calendar(w.day)
            n = W.N_LEARNERS
            k = W.comp(W.MATHS, 0)
            paths = {"component": ("update_stability", np.arange(n), np.full(n, k * W.ITEMS_PER_COMP + 3))}
            ev, it, _, _ = P._facts(W.branch(w), W.comp(W.TYPING, 3), 2.0, 7701)
            paths["fact"] = ("fact_update_stability", ev, it)
            for pname, (fn, idx, item) in paths.items():
                b = W.branch(w)
                log = []
                orig = _instrument(W, fn, log)
                g = np.random.default_rng([seed, 4017])
                try:
                    for step, (study, day) in enumerate([(True, c), (False, c), (False, c), (True, c), (False, c),
                                                         (False, c + 1), (False, c + 1)], start=1):
                        p = g.uniform(0.3, 0.95, len(idx))
                        y = g.random(len(idx)) < p
                        getattr(W, fn)(b, idx, item, None if study else y, np.zeros(len(idx)) if study else p, day,
                                       study=study, feedback=(fb and not study))
                        log[-1]["step"] = f"c{step}"
                finally:
                    setattr(W, fn, orig)
                out[f"{pname}_m{mode}_fb{int(fb)}"] = log
    refusal = {}
    for nm in ("BAD4", "NOSD3"):
        _fresh()
        W = _world(tree_model, nm, 50)
        try:
            W.build(seed)
            refusal[nm] = "built"
        except ValueError as e:
            refusal[nm] = f"ValueError: {e}"
        except Exception as e:  # noqa: BLE001  (recorded: the rule wants ValueError)
            refusal[nm] = f"{type(e).__name__}: {e}"
    out["refusal"] = refusal
    return {"stats": out, "digest": dig(out)}


def job_main(spec_path: str):
    j = json.loads(Path(spec_path).read_text())
    assert j["seed"] in SPENT, j
    tree = Path(j["tree"]).resolve()
    _paths(tree)
    t0 = time.time()
    kind = j["kind"]
    if kind == "full":
        r = job_full(tree, j["spec"], j["seed"])
    elif kind == "ka":
        r = job_ka(tree, j["spec"], j["seed"])
    elif kind == "c08s":
        r = job_c08s(tree, j["spec"], j["seed"], j.get("plant", 0.0))
    elif kind == "pash":
        r = job_pash(tree, j["spec"], j["seed"], j.get("variant", ""))
    elif kind == "hole":
        r = job_hole(tree, j["spec"], j["seed"])
    elif kind == "mech":
        r = job_mech(tree, j["seed"])
    else:
        raise SystemExit(kind)
    r.update({k: j[k] for k in ("kind", "tree_name", "spec", "seed")}, plant=j.get("plant", 0.0),
             variant=j.get("variant", ""), seconds=round(time.time() - t0, 1))
    out = Path(j["out"])
    tmp = out.with_suffix(".tmp")
    tmp.write_text(json.dumps(r, default=float) + "\n")
    tmp.replace(out)


# ------------------------------------------------------------------------------------------------ parent side
def trees() -> dict:
    return json.loads((SCR / "trees.json").read_text())


def rec_path(kind, tree_name, spec, seed, plant=0.0, variant=""):
    tail = (f"-plant{plant}" if plant else "") + (f"-{variant}" if variant else "")
    return SCR / "runs" / kind / tree_name / f"{spec}{tail}-seed{seed}.json"


def jobs():
    J = []

    def add(kind, tn, spec, seeds, **kw):
        for s in seeds:
            J.append({"kind": kind, "tree_name": tn, "spec": spec, "seed": s, **kw})
    add("mech", "post", "REL", MECH_SEEDS)
    for sp in ("REL", "F1", "F3", "OFF0"):
        add("pash", "post", sp, SEEDS)
        add("hole", "post", sp, SEEDS)
    for v in ("PLANT", "NULLFB"):
        add("pash", "post", "REL", SEEDS, variant=v)
    for sp in ("REL", "F1", "F3"):
        add("c08s", "post", sp, SEEDS)
        add("c08s", "post", sp, SEEDS, plant=PLANT)
    for tn in ("pre",):
        add("pash", tn, "REL", [0]); add("hole", tn, "REL", [0]); add("c08s", tn, "REL", [0])
        add("ka", tn, "REL", [0]); add("full", tn, "REL", [0])
    for sp in ("REL", "F1", "F3"):
        add("ka", "post", sp, SEEDS)
    for sp in ("REL", "F1", "F3"):
        add("full", "post", sp, SEEDS)
    return J


def run_one(j, deadline=None):
    out = rec_path(j["kind"], j["tree_name"], j["spec"], j["seed"], j.get("plant", 0.0), j.get("variant", ""))
    if out.exists():
        return "kept"
    if deadline is not None and time.time() > deadline:
        return "deferred"
    out.parent.mkdir(parents=True, exist_ok=True)
    jp = SCR / "queue" / (out.stem + f"-{j['kind']}-{j['tree_name']}.json")
    jp.parent.mkdir(parents=True, exist_ok=True)
    jp.write_text(json.dumps({**j, "tree": str(Path(trees()[j["tree_name"]]) / "model"), "out": str(out)}))
    env = dict(os.environ, OMP_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1", **PORTABLE)
    t0 = time.time()
    p = subprocess.run(["nice", "-n", "10", sys.executable, str(Path(trees()["post"]) / "model" / "diag" /
                        Path(__file__).name), "job", str(jp)], env=env, capture_output=True, text=True)
    msg = f"{time.strftime('%H:%M:%S')} {j['kind']} {j['tree_name']} {j['spec']} s{j['seed']} " \
          f"plant={j.get('plant', 0.0)} variant={j.get('variant', '')} rc={p.returncode} {time.time() - t0:.0f}s"
    if p.returncode:
        msg += "\n" + p.stderr[-3000:]
    print(msg, flush=True)
    jp.unlink(missing_ok=True)
    return p.returncode


def setup(pre: str, post: str):
    SCR.mkdir(parents=True, exist_ok=True)
    t = {}
    for name, c in (("pre", pre), ("post", post)):
        d = SCR / f"wt-{name}"
        if not d.exists():
            subprocess.run(["git", "worktree", "add", "--detach", str(d), c], cwd=MODEL, check=True)
        t[name] = str(d)
        t[name + "_commit"] = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=d, text=True).strip()
    (SCR / "trees.json").write_text(json.dumps(t, indent=1))
    print(t)


def go(workers: int = 2, max_minutes: float | None = None):
    J = jobs()
    deadline = time.time() + 60 * max_minutes if max_minutes else None
    with ThreadPoolExecutor(max_workers=workers) as ex:
        res = list(ex.map(lambda j: run_one(j, deadline), J))
    bad = [j for j, r in zip(J, res) if r not in ("kept", "deferred", 0)]
    left = sum(r == "deferred" for r in res)
    print(f"done: {sum(r in ('kept', 0) for r in res)} of {len(J)}; failed {len(bad)}; deferred {left}")
    (SCR / "go-done.json").write_text(json.dumps({"failed": bad, "deferred": left}))


def load(kind, tn, spec, seeds, plant=0.0, variant=""):
    out = []
    for s in seeds:
        p = rec_path(kind, tn, spec, s, plant, variant)
        out.append(json.loads(p.read_text()) if p.exists() else None)
    return out


def ms(x):
    import statistics as st
    x = [float(v) for v in x]
    return {"mean": sum(x) / len(x), "sd": st.stdev(x) if len(x) > 1 else float("nan"),
            "se": st.stdev(x) / math.sqrt(len(x)) if len(x) > 1 else float("nan"), "values": x}


def c08_label(r):
    if r > BAND_C08[1]:
        return "ABOVE THE BAND"
    if r >= BAND_C08[0]:
        return "INSIDE THE SOURCE BAND"
    if r > 1.0:
        return "BELOW THE BAND, RIGHT SIGN"
    return "NO SPACING EFFECT" if abs(r - 1.0) < 0.01 else "WRONG SIGN"


def flat(d):
    """Every scalar statistic of a run by its own key, wherever the run nests it (checks/fast_tier.py's flat)."""
    o = {}

    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    o.setdefault(k, v)
                else:
                    walk(v)
    walk(d)
    return o


def sign(x, se):
    if x == 0:
        return "0"
    return ("+" if x > 0 else "-") + ("" if abs(x) > 2 * se else "?")


def band_z(m, se, band):
    lo, hi = band
    c, hw = (lo + hi) / 2, (hi - lo) / 2
    return abs(m - c) / math.sqrt(se ** 2 + (hw / 2) ** 2 + (0.25 * hw) ** 2)


def noninf(rel_mean, ch, band):
    """(i): REL's mean plus each end of the paired change's 95% interval stays inside the band."""
    lo, hi = band
    a, b = rel_mean + ch["mean"] - T5 * ch["se"], rel_mean + ch["mean"] + T5 * ch["se"]
    return lo <= a <= hi and lo <= b <= hi


def report():
    import numpy as np
    post = Path(trees()["post"]) / "model"
    sys.path[:0] = [str(post / "lab"), str(post)]
    os.chdir(post)
    import targets as T
    import clone_lab as CL
    bands = T.current()
    sealed = set(json.loads((post.parent / "checks" / "sealed-keys.json").read_text()).get("names", []))
    rep = {"trees": "PRE = the pre-registration commit, POST = the build commit (git worktrees)", "seeds": SEEDS}
    lines = []

    def say(s=""):
        lines.append(s)
        print(s)

    # NULL
    nl = []

    def eq(label, a, b):
        nl.append((label, a is not None and b is not None and a["digest"] == b["digest"]))
    for kind in ("full", "ka", "c08s", "pash", "hole"):
        eq(f"{kind.upper()} REL s0 pre=post", load(kind, "pre", "REL", [0])[0], load(kind, "post", "REL", [0])[0])
    ft = SCR / "fasttier-post.txt"
    nl.append(("fast tier on POST (IDENTITY exact)", ft.exists() and "FAST TIER PASSED" in ft.read_text()
               and "IDENTITY  PASS" in ft.read_text()))
    e3 = SCR / "e3smoke-post.txt"
    nl.append(("E3 smoke on POST", e3.exists() and "rc=0" in e3.read_text()))
    null_ok = all(ok for _, ok in nl)
    say(f"NULL: {'PASS' if null_ok else 'FAIL'} ({sum(ok for _, ok in nl)} of {len(nl)})"
        + ("" if null_ok else " " + ", ".join(lb for lb, ok in nl if not ok)))
    rep["null"] = dict(nl)

    # FLOOR
    fl = {}
    mech = load("mech", "post", "REL", MECH_SEEDS)
    f1, f2, f2n = True, True, {}
    for s, m in zip(MECH_SEEDS, mech):
        if m is None:
            f1 = f2 = False
            continue
        for pname in ("component", "fact"):
            for mode in (0, 1, 2, 3):
                for fb in (0, 1):
                    log = m["stats"][f"{pname}_m{mode}_fb{fb}"]
                    for c in log:
                        f1 &= (c["rule_max_relerr"] <= 2.5e-7 and c["other_equal_off"] and c["stamps_equal_off"]
                               and c["rng_unchanged"])
                        if mode == 0:
                            f1 &= c["n_differ_off"] == 0
                    fires = mode == 1 or (mode in (2, 3) and fb)
                    exp = {"c3", "c5", "c7"} if fires else set()
                    got = {c["step"] for c in log if c["rule"] > 0}
                    f2 &= got == exp
                    if fires:
                        cnt = sum(c["rule"] for c in log)
                        f2n[f"{pname} m{mode} fb{fb} s{s}"] = cnt
                        f2 &= cnt >= 100
    fl["F1 the rule, exactly"] = f1
    fl["F2 where the rule fires"] = f2
    ref = [m["stats"]["refusal"] if m else {} for m in mech]
    fl["F3 refusals (BAD4, NOSD3 raise ValueError)"] = bool(ref) and all(
        str(r.get(k, "")).startswith("ValueError") for r in ref for k in ("BAD4", "NOSD3"))
    f4 = {}
    for sp in ("REL",) + FORMS:
        a, b = load("c08s", "post", sp, SEEDS, plant=PLANT), load("c08s", "post", sp, SEEDS)
        f4[sp] = None if None in a or None in b else ms([x["stats"]["ratio"] - y["stats"]["ratio"]
                                                         for x, y in zip(a, b)])
    fl["F4 plant seen on KA-C08"] = all(v is not None and min(v["values"]) > 0 and v["mean"] > 3 * v["se"]
                                        for v in f4.values())
    pp, pr, pn = (load("pash", "post", "REL", SEEDS, variant=v) for v in ("PLANT", "", "NULLFB"))
    f5 = None if None in pp or None in pr else ms([a["stats"]["PASH"] - b["stats"]["PASH"] for a, b in zip(pp, pr)])
    f5n = None if None in pn else [r["stats"]["PASH"] for r in pn]
    fl["F5 PASH sees a plant; its null is 0"] = (f5 is not None and min(f5["values"]) > 0 and f5["mean"] > 3 * f5["se"]
                                                 and f5n is not None and all(v == 0.0 for v in f5n))
    floor_ok = all(fl.values())
    say(f"FLOOR: {'PASS' if floor_ok else 'FAIL'}" + ("" if floor_ok else " (" + "; ".join(
        k for k, v in fl.items() if not v) + ")"))
    for k, v in fl.items():
        say(f"  {k}: {'pass' if v else 'FAIL'}")
    say(f"  F2 rule cells: {f2n}")
    say("  F4 plant change in the ratio: " + ", ".join(f"{k} {v['mean']:+.3f} (SE {v['se']:.3f})"
                                                       for k, v in f4.items() if v))
    if f5:
        say(f"  F5 PASH plant change {f5['mean']:+.4f} (SE {f5['se']:.4f}), min {min(f5['values']):+.4f}; "
            f"NULLFB per seed {f5n}")
    rep["floor"] = {"checks": fl, "f2_counts": f2n, "f4": f4, "f5": f5, "f5_null": f5n, "refusals": ref[:1]}

    # READ
    say("")
    specs = ("REL",) + FORMS
    full = {sp: load("full", "post", sp, SEEDS) for sp in specs}
    fv = {sp: [flat(r["stats"]) if r else {} for r in full[sp]] for sp in specs}
    plumb = {sp: [r["stats"].get("plumbing") if r else None for r in full[sp]] for sp in specs}
    digest_eq = {f: [a is not None and b is not None and a["digest"] == b["digest"]
                     for a, b in zip(full["REL"], full[f])] for f in FORMS}
    tab, moved, leave = {}, [], {f: [] for f in FORMS}
    for k, band in bands.items():
        if k in sealed:
            continue
        lo, hi = band
        vals = {sp: [x.get(k) for x in fv[sp]] for sp in specs}
        if any(v is None or not isinstance(v, (int, float)) or not math.isfinite(v)
               for sp in specs for v in vals[sp]):
            continue
        row = {"band": [lo, hi]}
        for sp in specs:
            m = ms(vals[sp])
            m["inside"] = lo <= m["mean"] <= hi
            m["seeds_inside"] = sum(lo <= v <= hi for v in vals[sp])
            row[sp] = m
        for f in FORMS:
            ch = ms([b - a for a, b in zip(vals["REL"], vals[f])])
            ch["sign"] = sign(ch["mean"], ch["se"])
            row[f + "_minus_REL"] = ch
            if row["REL"]["inside"] and not row[f]["inside"]:
                leave[f].append(k)
        if any(vals[f] != vals["REL"] for f in FORMS):
            moved.append(k)
        tab[k] = row
    say("READ, FULL: digest equal to REL per seed: " + "; ".join(f"{f} {digest_eq[f]}" for f in FORMS))
    for k in ("P9_testing", "P6_support"):
        say(f"READ, FULL (N 1500, seeds 0-5): {k}")
        for sp in specs:
            r = tab[k][sp]
            say(f"  {sp}: {r['mean']:+.3f} (SD {r['sd']:.3f}), per seed {', '.join(f'{v:+.3f}' for v in r['values'])};"
                f" {r['seeds_inside']} of 6 in [{tab[k]['band'][0]}, {tab[k]['band'][1]}]"
                + (f"; {plumb[sp]}" if k == "P9_testing" else ""))
    say(f"  banded targets reported (held-out ones excluded): {len(tab)}; moved by F1 or F3: {len(moved)}; "
        f"unmoved: {len(tab) - len(moved)}")
    say("  every moved target: mean REL | F1 | F3, band; F1 - REL and F3 - REL (SE, sign: ? = within 2 SE)")
    for k in moved:
        r = tab[k]
        flag = "".join(f" {f}-OUT" for f in FORMS if k in leave[f])
        say(f"    {k:22s} {r['REL']['mean']:+.4f} | {r['F1']['mean']:+.4f} | {r['F3']['mean']:+.4f}  "
            f"[{r['band'][0]}, {r['band'][1]}]  " + "  ".join(
                f"{r[f + '_minus_REL']['mean']:+.4f} ({r[f + '_minus_REL']['se']:.4f}, {r[f + '_minus_REL']['sign']})"
                for f in FORMS) + ("" if r["REL"]["inside"] else "  (REL out)") + flag)
    c08 = {sp: load("c08s", "post", sp, SEEDS) for sp in specs}
    c08t = {}
    say("READ, KA-C08 (C08S, N 1500, seeds 0-5): ratio gap 11 / gap 0 at RI 35; conditions")
    for sp, rs in c08.items():
        m = ms([r["stats"]["ratio"] for r in rs])
        m["label"] = c08_label(m["mean"])
        m["conditions"] = {k: sum(r["stats"][k] for r in rs) / len(rs) for k in rs[0]["stats"] if k.startswith("ri")}
        if sp != "REL":
            ch = ms([a["stats"]["ratio"] - b["stats"]["ratio"] for a, b in zip(rs, c08["REL"])])
            m["change"] = {**ch, "sign": sign(ch["mean"], ch["se"])}
        c08t[sp] = m
        say(f"  {sp}: {m['mean']:.3f} (SE {m['se']:.3f}) {m['label']}"
            + (f"; change {m['change']['mean']:+.3f} ({m['change']['sign']})" if "change" in m else "") + "; "
            + ", ".join(f"{k} {v:.3f}" for k, v in m["conditions"].items()))
    ka = {sp: CL.ka_table([r for r in load("ka", "post", sp, SEEDS)]) for sp in specs}
    cmps = {f: CL.ka_compare(ka["REL"], ka[f]) for f in FORMS}
    say("READ, known-answer battery (N 1500, seeds 0-5): g and sign verdict (REL | F1 | F3)")
    against = {f: [] for f in FORMS}
    for cid, r in ka["REL"]["contrasts"].items():
        if "g" not in r:
            continue
        gs = {f: ka[f]["contrasts"].get(cid, {}) for f in FORMS}
        say(f"  {cid:12s} {r['g']:+.3f} {r['verdict']:28s} | " + " | ".join(
            f"{gs[f].get('g', float('nan')):+.3f} {gs[f].get('verdict')}" for f in FORMS))
        exp, s0 = r.get("expected"), r.get("sign")
        for f in FORMS:
            s3 = gs[f].get("sign")
            if exp in ("+", "-"):
                opp = "-" if exp == "+" else "+"
                bad = s3 == opp and s0 != opp or (s0 == exp and s3 != exp)
            elif exp == "-or0":
                bad = s3 == "+" and s0 != "+"
            else:
                bad = r["verdict"] == "PASS" and str(gs[f].get("verdict")).startswith("FAIL")
            if bad:
                against[f].append(cid)
    say("  verdicts changed " + "; ".join(f"REL -> {f}: {cmps[f]['verdicts_changed']}" for f in FORMS)
        + "; against the expected sign: " + str(against))

    # PASH and HOLE
    pspecs = specs + ("OFF0",)
    pash = {sp: load("pash", "post", sp, SEEDS) for sp in pspecs}
    hole = {sp: load("hole", "post", sp, SEEDS) for sp in pspecs}
    pt, ht = {}, {}
    say("READ, PASH (Pashler et al. 2005 Fig. 2 replica, N 1500, seeds 0-5): final at +7 d on Test-1 failures, "
        "correct answer - none")
    for sp in pspecs:
        rs = pash[sp]
        m = ms([r["stats"]["PASH"] for r in rs])
        m["order_holds"] = min(m["values"]) > 0 and m["mean"] - T5 * m["se"] > 0
        for key in ("CA_final_err", "NONE_final_err", "PASH_ok", "CA_t2_err", "NONE_t2_err", "PASH_ratio_minus_1",
                    "test1_acc"):
            m[key] = sum(r["stats"][key] for r in rs) / len(rs)
        pt[sp] = m
        say(f"  {sp}: PASH {m['mean']:+.4f} (SE {m['se']:.4f}), per seed {', '.join(f'{v:+.4f}' for v in m['values'])}; "
            f"order {'HOLDS' if m['order_holds'] else 'FAILS'}; CA {m['CA_final_err']:.3f} vs NONE "
            f"{m['NONE_final_err']:.3f} (CA/NONE - 1 = {m['PASH_ratio_minus_1']:+.0%}; source +494%); panel A "
            f"{m['PASH_ok']:+.4f}; Test 2 on Test-1 errors CA {m['CA_t2_err']:.3f} NONE {m['NONE_t2_err']:.3f}; "
            f"Test 1 accuracy {m['test1_acc']:.3f}")
    say("READ, HOLE (the hole's route, N 1500, seeds 0-5): recall at +44 d, shown - none")
    for sp in pspecs:
        rs = hole[sp]
        row = {}
        for lab in ("M", "S"):
            m = ms([r["stats"][f"HOLE_{lab}"] for r in rs])
            m["closed"] = min(m["values"]) >= 0
            row[lab] = m
        row["closed"] = row["M"]["closed"] and row["S"]["closed"]
        ht[sp] = row
        say(f"  {sp}: MASSED {row['M']['mean']:+.4f} (min {min(row['M']['values']):+.4f}); SPACED, no short boost "
            f"{row['S']['mean']:+.4f} (min {min(row['S']['values']):+.4f}); hole {'CLOSED' if row['closed'] else 'OPEN'}")

    # direction gates
    g1 = all(fv["F3"][i].get(k) == fv["REL"][i].get(k) for i in range(len(SEEDS))
             for k in ("P9_testing", "P9_recall_tested", "P9_recall_restudied"))
    ch1 = tab["P9_testing"]["F1_minus_REL"]
    g2 = not (ch1["mean"] > 2 * ch1["se"])
    say(f"DIRECTION: G1' (F3 leaves P9 exactly equal) {'holds' if g1 else 'FAILS'}; G2 (F1 does not raise P9_testing) "
        f"{'holds' if g2 else 'FAILS'} (change {ch1['mean']:+.4f}, SE {ch1['se']:.4f})")

    # NON-INFERIORITY (i)
    ni = {f: [] for f in FORMS}
    for f in FORMS:
        for k in moved:
            r = tab[k]
            if not all(math.isfinite(x) for x in r["band"]) or not r["REL"]["inside"]:
                continue
            if r[f]["values"] == r["REL"]["values"]:
                continue
            if not noninf(r["REL"]["mean"], r[f + "_minus_REL"], r["band"]):
                ni[f].append(k)
        if not noninf(c08t["REL"]["mean"], c08t[f]["change"], BAND_C08):
            ni[f].append("KA-C08")
    say(f"NON-INFERIORITY (i), strata whose 95% interval reaches a band edge: {ni}")

    # RIVAL SCORING
    use = [k for k in moved if all(math.isfinite(x) for x in tab[k]["band"])]

    def ll(ia=None):
        out = {}
        for sp in specs:
            t = 0.0
            for k in use:
                v = np.asarray(tab[k][sp]["values"])[ia] if ia is not None else np.asarray(tab[k][sp]["values"])
                t += band_z(float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v))), tab[k]["band"]) ** 2
            v = np.asarray([r["stats"]["ratio"] for r in c08[sp]])
            v = v[ia] if ia is not None else v
            t += band_z(float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v))), BAND_C08) ** 2
            out[sp] = -0.5 * t
        return out

    def probs(l):
        a = np.array([l[sp] for sp in specs])
        p = np.exp(a - a.max())
        return dict(zip(specs, (p / p.sum()).tolist()))
    L0 = ll()
    P0 = probs(L0)
    rng = np.random.default_rng(4017)
    boot = {sp: [] for sp in specs}
    best = {sp: 0 for sp in specs}
    for _ in range(NBOOT):
        ia = rng.integers(0, len(SEEDS), len(SEEDS))
        if len(set(ia.tolist())) < 2:
            continue
        p = probs(ll(ia))
        for sp in specs:
            boot[sp].append(p[sp])
        best[max(p, key=p.get)] += 1
    nb = len(boot["REL"])
    score = {sp: {"log_score": L0[sp], "p": P0[sp], "ci95": [float(np.percentile(boot[sp], 2.5)),
                                                             float(np.percentile(boot[sp], 97.5))],
                  "p_best": best[sp] / nb} for sp in specs}
    say(f"RIVAL SCORING ({len(use)} moved targets with finite bands + KA-C08; equal priors; {nb} resamples):")
    for sp in specs:
        s_ = score[sp]
        say(f"  {sp}: log score {s_['log_score']:.2f}, P {s_['p']:.3f} [{s_['ci95'][0]:.3f}, {s_['ci95'][1]:.3f}], "
            f"best in {s_['p_best']:.0%}")

    # PASS RULE
    reasons = {}
    for f in FORMS:
        rs = []
        if not null_ok:
            rs.append("NULL failed")
        if not floor_ok:
            rs.append("FLOOR failed")
        if tab["P9_testing"][f]["seeds_inside"] != len(SEEDS):
            rs.append(f"P9_testing in band on {tab['P9_testing'][f]['seeds_inside']} of {len(SEEDS)} seeds")
        if any(p != "PLUMBING OK" for p in plumb[f]):
            rs.append(f"plumbing {plumb[f]}")
        if not (BAND_C08[0] <= c08t[f]["mean"] <= BAND_C08[1]):
            rs.append(f"KA-C08 {c08t[f]['mean']:.3f} {c08t[f]['label']}")
        if against[f]:
            rs.append(f"KA against expected sign: {against[f]}")
        if leave[f]:
            rs.append(f"targets leave their band: {leave[f]}")
        if f == "F3" and not g1:
            rs.append("G1' failed (P9 changed at F3)")
        if f == "F1" and not g2:
            rs.append("G2 failed (P9_testing rose at F1)")
        if not pt[f]["order_holds"]:
            rs.append("Pashler's order fails (g)")
        if not ht[f]["closed"]:
            rs.append("the hole stays open (h)")
        if ni[f]:
            rs.append(f"non-inferiority fails (i): {ni[f]}")
        reasons[f] = rs
    rel_ok = pt["REL"]["order_holds"] and ht["REL"]["closed"]
    passing = [f for f in FORMS if not reasons[f]]
    say("")
    for f in FORMS:
        say(f"{f}: {'PASSES' if not reasons[f] else 'FAILS (' + '; '.join(reasons[f]) + ')'}")
    say(f"REL: Pashler's order {'holds' if pt['REL']['order_holds'] else 'fails'}; hole "
        f"{'closed' if ht['REL']['closed'] else 'open'}")
    if rel_ok:
        verdict = "R401_SDF STAYS 2: REL ALREADY HOLDS PASHLER'S ORDER AND THE HOLE IS CLOSED"
    elif passing:
        top = max(P0[f] for f in passing)
        tied = [f for f in passing if top - P0[f] <= 0.01]
        win = "F3" if "F3" in tied else max(passing, key=lambda f: P0[f])
        verdict = f"R401_SDF {win[1]} PASSES: ADOPTED INTO THE RELEASE BASE"
    else:
        verdict = "R401_SDF STAYS 2 (" + "; ".join(f"{f}: {', '.join(reasons[f])}" for f in FORMS) + ")"
    say(verdict)
    rep.update({"read": {"targets": tab, "moved": moved, "leave": leave, "plumbing": plumb, "full_digest_equal": digest_eq,
                         "c08s": c08t, "pash": pt, "hole": ht,
                         "ka": {"tables": ka, "compare": {f: {k: cmps[f][k] for k in ("rows", "verdicts_changed")}
                                                          for f in FORMS}, "against": against}},
                "direction": {"G1prime": g1, "G2": g2, "P9_F1_minus_REL": ch1}, "noninferiority": ni,
                "scoring": {"use": use, "score": score}, "reasons": reasons, "rel_holds_order_and_closes_hole": rel_ok,
                "verdict": verdict})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    (OUT / "report.md").write_text("# Row 401, the same-day failure rule's third form (diag/row401sdf3_shown.py)\n\n"
                                   "Development evidence on spent seeds. Generated by `report`.\n\n```\n"
                                   + "\n".join(lines) + "\n```\n")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd != "job" and SCR is None:
        raise SystemExit("set R401SDF3_SCRATCH to the scratch folder")
    if cmd == "job":
        job_main(sys.argv[2])
    elif cmd == "setup":
        setup(sys.argv[2], sys.argv[3])
    elif cmd == "go":
        a = sys.argv[2:]
        mm = None
        if "--max-minutes" in a:
            i = a.index("--max-minutes")
            mm = float(a[i + 1])
            a = a[:i] + a[i + 2:]
        go(int(a[0]) if a else 2, mm)
    elif cmd == "report":
        report()
    else:
        raise SystemExit(__doc__)
