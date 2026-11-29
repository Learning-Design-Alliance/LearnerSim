"""
Row 401, FSRS-6's same-day rule for a FAILED review (Again): a switch R401_SDF, its rival forms, and the test for
adopting it into the release base. DEVELOPMENT EVIDENCE ON SPENT SEEDS (0-5). This docstring is the pre-registration
(forms, jobs, readouts, pass rule, rival scoring and verdict strings); the file is committed alone, before the build and
before any run. A failure is fixed only by a dated amendment committed before the read it affects. Written 24 Nov 2026.

BASE: the release base (release_base.REL + HARNESS; digest 7d366b40e642d4f8 at this commit; world.py's defaults are
that base, D0026). It reads R401_SD 3: a graded SUCCESS on an item whose last graded review fell on the same learning
day gets FSRS-6's Good rule, S' = S max(1, e^(w17 w18) S^-w19) (D0021, D0024, D0025). A same-day FAILURE keeps the
engine's rules. D0025 records that FSRS's same-day failure rule is not built; this is that job (approved by the
maintainer as a nice-to-have for V1).

AMENDMENT 1 (25 Nov 2026; committed before the build and before any run; no run has been read). The base has moved since
this registration: D0027 put the motivation stack R5 into the release base, so its digest is now 27c8636ceda0d0c5 (the
maintainer's instruction names it; read again at this amendment from release_base.REL + HARNESS with checks/fast_tier.py's
_digest rule and found equal). Every job here reads that base (spec_set takes release_base.REL, R5 included); "digest
7d366b40e642d4f8" above is the pre-D0027 base, which the fast tier still reads by setting R5 off (read_digest), so N1 is
unchanged in meaning: the fast tier on POST must pass as it does on PRE. PRE is the commit of this amendment, POST the
build commit; both are on the 27c8636ceda0d0c5 base, so N2 and N3 compare like with like. Nothing else is changed: the
forms, jobs, floor, pass rule, scoring and verdict strings stand as registered. The task adds one proof: a unit test
(checks/test_r401sdf_identity.py) that the switch off is byte-identical to the code before, run in the build commit.

THE SOURCE (primary, read 24 Nov 2026; the same two files D0021 and D0024 read, fetched again to the scratch, MD5s
equal to diag/SOURCE-CHECKS.md "Row 401 same-day rule"; no wiki page was used):
- py-fsrs v6.3.3, fsrs/scheduler.py (MD5 7c0372334bb52abff8c3760cb4d83a86):
  - l. 269-271: days_since_last_review = (review_datetime - card.last_review).days;
  - l. 284, 370, 420: in the Learning, Review and Relearning states alike, when days_since_last_review < 1 the new
    stability is _short_term_stability(stability, rating) FOR ANY RATING, Again included (an Again on a later day goes
    to _next_stability -> _next_forget_stability instead, l. 736-765, not this rule);
  - l. 697-714, _short_term_stability: SInc = e^(w17 (rating - 3 + w18)) S^-w19; the clamp SInc >= 1 is applied only
    `if rating in (Rating.Hard, Rating.Good, Rating.Easy)`, so for Again (rating 1) there is NO clamp; then
    S' = S SInc, then _clamp_stability (l. 654-661): S' >= STABILITY_MIN;
  - l. 56: STABILITY_MIN = 0.001; l. 32-54: DEFAULT_PARAMETERS w17 .5425, w18 .0912, w19 .0658 (indices 17-19).
- awesome-fsrs wiki "The Algorithm" (MD5 ba5ae96f1aa1306da009f7e060bd8b58), section FSRS-6, l. 190-196: "The formula
  of stability after a same-day review is changed in this update: S'(S,G) = S e^(w17 (G - 3 + w18)) S^-w19 ... In
  practice, we should ensure that SInc >= 1 when G >= 2." G is the grade, Again = 1.
So for a same-day Again: S' = max(STABILITY_MIN, S e^(w17 (w18 - 2)) S^-w19) = max(.001, .3550 S^.9342)
(e^(.5425 x -1.9088) = .35500). The factor is below 1 for every S above 1.5e-7, so a same-day Again always lowers S:
x.355 at S 1, x.313 at S 6.75, x.276 at S 45. It is the same rule (same w17-w19) as the Good rule already in the base,
at G = 1. Every FSRS review shows the answer: the card's back is seen before it is graded, so an FSRS Again is a failed
retrieval FOLLOWED BY THE ANSWER. FSRS has no failure without the answer.

THE ENGINE NOW (world.py and patterns.py at this commit, read before writing this). A graded failure, S > 0:
- update_stability (skill items): S x FAIL_FRAC .5 without feedback; max(S x .5, FB_S x S0) = max(.5 S, 1) with it.
  world.attempt passes feedback=bool(R18_FB), False on the base: skill attempts in the main world are failures
  without the answer.
- fact_update_stability (FACT_FIX, FACT_FIX_GROWTH, FACT_FIX_SHOWN 1 on the base): S x .5 without feedback; with
  feedback min(shown, win) where shown = S (1 + FACT_G_STUDY_FRAC (g0 - 1)) = S, since FACT_G_STUDY_FRAC is 0: a failed
  fact retrieval with the answer shown leaves S unchanged. patterns.FEEDBACK True: the fact paradigms show the answer
  (patterns._retrieve, sp1f, ldf, the known-answer fact designs, KA-C08's replica); p9_testing's tested arm does not.
- "Same day" at R401_SD 3: world._r401_same_day, the item's last GRADED review (r401_grev) on today's calendar day.

THE BUILD (the commit after this one). world.py gains R401_SDF, default 0 = off, the code before bit for bit, and
R401_SDF_SMIN = 0.001 (py-fsrs STABILITY_MIN). With R401_SDF > 0, in both item-memory updates (update_stability and
fact_update_stability), on the non-study branch, after the engine's failure rule and the existing R401_SD success rule,
and before any stamp is written: a FAILURE on an item with S > 0 for which _r401_same_day is true gets
S' = max(R401_SDF_SMIN, S e^(R401_SD_W17 (R401_SD_W18 - 2)) S^-R401_SD_W19) in place of the engine's failure result.
Two rival forms, because the engine has an event FSRS does not (a failure without the answer):
  1  ALL: every same-day graded failure, with or without feedback. Reading: the source's rule for a same-day failure,
     applied to every same-day failure; the engine's distinction by feedback is dropped on the same day.
  2  SHOWN: only same-day failures WITH feedback (the answer shown); a same-day failure without the answer keeps the
     engine's rule (S x .5). Reading: FSRS's Again is a failure followed by the answer, so the source's rule replaces
     the engine's only where the two describe the same event.
Refusals: R401_SDF outside {0, 1, 2} raises ValueError at build(); R401_SDF > 0 with R401_SD 0 raises ValueError (the
rule reads the same-day stamp and the w17-w19 of the success rule). No random draw is added; no stamp changes. The
build commit also carries record fixes (comments and constants.yaml source fields only; no behaviour).

PREDICTIONS (arithmetic from the code, registered; the direction gates (G) are verdict conditions below).
- (G1) F2 leaves P9_testing, P9_recall_tested and P9_recall_restudied exactly equal to REL on every seed (p9_testing's
  graded calls pass no feedback).
- (G2) F1 lowers P9_testing or leaves it equal (a tested fact failing in round 2 or 3 keeps .31-.36 S in place of .5 S;
  the restudied arm is untouched): a rise of the 6-seed paired mean by more than 2 paired SE is against it.
- (G3) the skill-item path in the main world: F2 changes nothing there (no feedback on skill attempts), so every
  statistic that reads only the component path is equal at F2 and REL; F1 lowers skill-item stability after a
  same-day failure. Not a gate: reported.
- KA-C08's ratio (gap 11 / gap 0 at RI 35): both forms cut S on same-day failures with the answer shown, in training
  and in the second retrieval of each pair; at gap 0 both retrievals are on the training day, so gap 0 loses more:
  the ratio is expected to RISE. Not a gate (its band is); reported with its sign.

SPECS (on top of world.py's defaults = the release base): REL = REL written; RELD = REL + R401_SDF 0 written; F1 =
REL + R401_SDF 1; F2 = REL + R401_SDF 2; BAD3 = REL + R401_SDF 3 (refusal); NOSD = REL + R401_SD 0 + R401_SDF 1
(refusal).

JOBS (each a fresh interpreter in a git worktree of the commit named; PRE = this commit, POST = the build commit;
per-job records in the scratch named by $R401SDF_SCRATCH, deleted at the end; aggregates only to diag/out/row401sdf/).
  FULL  patterns.py --seed s (N 1500, OVERRIDE = the spec, PORTABLE env as checks/fast_tier.py), every statistic.
        POST: REL, F1, F2 at seeds 0-5; RELD at seed 0. PRE: REL at seeds 0, 1.
  KA    the known-answer battery (lab/clone_lab.readout_ka, N 1500, diag/known_answers.SPECS), REL, F1, F2 at seeds
        0-5 on POST; REL seed 0 on PRE. Scored by clone_lab.ka_table and ka_compare.
  C08S  KA-C08 (row401sd3_testing's replica, unchanged): study, up to 10 same-day rounds with feedback until one
        success, gap 0, 1, 11 or 21 days, two retrievals with feedback, final at RI 35 (and 7). N 1500. Ratio = mean
        final at RI 35 gap 11 / gap 0. REL, F1, F2 at seeds 0-5 on POST; REL seed 0 on PRE. Plant variant: + .30
        logit on the gap-11 RI-35 final recall only, REL, F1, F2 at seeds 0-5.
  MECH  the exact rule check on both item-memory paths (N 400, seeds 0-3; build, 3 school days, branches): on the
        component path (update_stability, one skill item per learner) and the fact engine (fact_update_stability,
        patterns._facts's 20 facts), the sequence c1 study at day c, c2 and c3 graded at c, c4 study at c, c5 graded
        at c, c6 and c7 graded at c + 1 (p uniform [.3, .95] and outcomes from default_rng([seed, 4017]); the same in
        every mode), once with every graded call without feedback and once with it, under R401_SDF 0, 1 and 2
        (R401_SD 3), each call also against its OFF result (the same call at R401_SDF 0 on the same cells and state,
        restored). Plus the two refusals.

NULL (nothing below is read unless it passes). N1 the fast tier on POST passes with IDENTITY exact on every
statistic; E3's smoke check on POST passes. N2 FULL REL seeds 0, 1: POST digest = PRE digest; FULL RELD = FULL REL on
POST (seed 0). N3 KA REL seed 0 and C08S REL seed 0: POST = PRE by digest. Verdict "NULL: PASS (<n> of <n>)" or
"NULL: FAIL (<list>)".

FLOOR (nothing below is read unless it passes).
  F1 THE RULE, exactly (MECH, both paths, both feedback sequences, modes 1 and 2): on every rule cell S' =
     float32(max(.001, S e^(w17 (w18 - 2)) S^-w19)) to 2.5e-7 relative; every other cell equals OFF bit for bit (so
     the success rule and every engine rule are untouched); every stamp (rev_day, wd_rev, last_seen, wd_seen,
     r401_grev) equals OFF; the world generator's state is unchanged by any call.
  F2 WHERE THE RULE FIRES (MECH): rule cells = graded failures with S > 0 at a call whose cells had a graded review
     earlier the same day: at mode 1 at c3, c5, c7 in both sequences and nowhere else; at mode 2 the same calls in the
     feedback sequence and none in the other; mode 0 nowhere. Each path, seed and firing mode has >= 100 rule cells.
  F3 REFUSALS: BAD3 and NOSD raise ValueError at build().
  F4 PLANT (the KA-C08 readout sees a known effect): C08S ratio with the plant minus without, at REL, F1 and F2, > 0
     on every seed 0-5 and its mean > 3 paired SE. (P9's own instrument was floor-checked with a planted +.30 logit at
     R401_SD 3 in D0024: +.331, SE .005; it is read unchanged here.)
Verdict "FLOOR: PASS" or "FLOOR: FAIL (<checks>)".

READ (POST, seeds 0-5, paired by seed against REL; reported in full).
  - P9_testing per seed, mean and SD, against [.2, .9], and the plumbing string per seed; P6_support likewise.
  - EVERY BANDED TARGET (targets.current(), the registry read whole) that FULL reports: 6-seed mean at REL, F1, F2,
    band, the paired change and its SE, its SIGN, and IN/OUT. "Moved" = any seed differs from REL. Every moved
    target is printed; the count of unmoved ones is printed.
  - KA-C08 (C08S): ratio mean, SE, band label, every condition's mean, and the change's sign against REL.
  - The known-answer battery: g and sign verdict per contrast at REL, F1, F2; ka_compare REL -> F1, REL -> F2.

PASS RULE, per form s in {F1, F2} (registered):
  (a) NULL and FLOOR pass;
  (b) P9_testing inside [.2, .9] on every seed 0-5 with "PLUMBING OK" on every seed;
  (c) the KA-C08 ratio's 6-seed mean inside [1.2, 2.5];
  (d) no known-answer contrast's sign verdict at s moves against its expected sign relative to REL (becomes the
      opposite sign, or loses an agreeing sign; a null that was PASS becomes FAIL), as in D0024;
  (e) NO TARGET LEAVES ITS BAND: no banded target of targets.current() reported by FULL (P6_support and P9_testing
      among them) whose 6-seed mean is inside its band at REL is outside it at s;
  (f) the direction gates: G1 for F2, G2 for F1.
  A form passes when all of (a)-(f) hold; otherwise its reasons are listed.

RIVAL SCORING (D0003; reported for every form, REL included, and used to choose between passing forms). Over the
banded targets with finite bands that move at F1 or F2, plus KA-C08's ratio with its band [1.2, 2.5]: per form, the
log score -1/2 sum_t z_t^2 with z_t = |m - c| / sqrt(se^2 + (h/2)^2 + (h/4)^2) (m the 6-seed mean, se its SE, c and h
the band's centre and half-width; diag/row401_rivals.py's band term), probabilities over {REL, F1, F2} with equal
priors, and a seed bootstrap (2000 resamples, default_rng(4017)) for a 95% interval and the share of resamples in which
each form is best.

VERDICT (one line, exactly one of):
  "R401_SDF <s> PASSES: ADOPTED INTO THE RELEASE BASE" where <s> is the passing form with the higher probability
      (the only passing form, if one passes);
  "R401_SDF NOT ADOPTED (F1: <reasons>; F2: <reasons>)" when neither passes.
On adoption, in its own commit after the report: R401_SDF <s> in release_base.REL and as world.py's default (D0026),
the fast tier's reference and seed SDs and E3's smoke reference regenerated, a plant added to checks/plants.yaml, a
D-record and an EQUIVALENCE section; the fast tier must then pass (a near miss confirmed in band by FULL above, D0023).
Otherwise R401_SDF stays 0 and a D-record discloses what it did. No band, fast target or check is changed to make a
form pass; if one would have to be, the job stops and goes to the maintainer.

COMPUTE. Local, 4 cores, nice 10, at most 4 jobs at once. FULL about 5-8 min a job (21 jobs), KA 2-4 min (19), C08S,
MECH under 2 min each (about 41). About 1-1.5 h wall; peak about 4 x 1 GB. Launched detached with a tracked watcher;
per-job records are the checkpoint (a finished job is never re-run).

    python3 diag/row401sdf_failure.py setup <PRE commit> <POST commit>   # the two worktrees
    python3 diag/row401sdf_failure.py go                                # every job (resumable)
    python3 diag/row401sdf_failure.py report                            # NULL, FLOOR, READ, scoring, verdict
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
SCR = Path(os.environ["R401SDF_SCRATCH"]) if os.environ.get("R401SDF_SCRATCH") else None
OUT = HERE / "out" / "sameday-failure"  # the registered name was out/row401sdf; the maintainer asked for this one
SPENT = frozenset(range(32)) - {12}
SEEDS = [0, 1, 2, 3, 4, 5]
MECH_SEEDS = [0, 1, 2, 3]
N_FULL, N_KA, N_C08, N_MECH = 1500, 1500, 1500, 400
PLANT = 0.30
BAND_P9 = (0.2, 0.9)
BAND_C08 = (1.2, 2.5)
KA_CONDS = [(35, 0), (35, 1), (35, 11), (35, 21), (7, 0), (7, 1)]  # row 405's KA-C08
PORTABLE = {"NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR", "OPENBLAS_CORETYPE": "Haswell"}
IGNORED = {"seconds", "version"}
FORMS = ("F1", "F2")
NBOOT = 2000


def rel():
    sys.path.insert(0, str(MODEL))
    import release_base as RB
    sys.path.pop(0)
    return dict(RB.REL), dict(RB.HARNESS)


def spec_set(name: str) -> dict:
    """World constants of a spec (on top of world.py's defaults)."""
    R, _ = rel()
    return {"REL": R, "RELD": {**R, "R401_SDF": 0}, "F1": {**R, "R401_SDF": 1}, "F2": {**R, "R401_SDF": 2},
            "BAD3": {**R, "R401_SDF": 3}, "NOSD": {**R, "R401_SD": 0, "R401_SDF": 1}}[name]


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
    tag = f"r401sdf-{name}-{os.getpid()}"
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
    """Row 405's KA-C08 replica, as diag/row401sd3_testing.py ran it (C08S); per condition the per-learner mean final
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
        fires = mode == 1 or (mode == 2 and bool(feedback))
        rule = (fail & (S > 0) & same) if fires else np.zeros(len(idx), bool)
        Sf = S.astype(float)
        exp = np.maximum(W.R401_SDF_SMIN, Sf * fac_c * np.maximum(Sf, 1e-12) ** -W.R401_SD_W19).astype(np.float32)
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
    for mode in (0, 1, 2):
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
    for nm in ("BAD3", "NOSD"):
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
    elif kind == "mech":
        r = job_mech(tree, j["seed"])
    else:
        raise SystemExit(kind)
    r.update({k: j[k] for k in ("kind", "tree_name", "spec", "seed")}, plant=j.get("plant", 0.0),
             seconds=round(time.time() - t0, 1))
    out = Path(j["out"])
    tmp = out.with_suffix(".tmp")
    tmp.write_text(json.dumps(r, default=float) + "\n")
    tmp.replace(out)


# ------------------------------------------------------------------------------------------------ parent side
def trees() -> dict:
    return json.loads((SCR / "trees.json").read_text())


def rec_path(kind, tree_name, spec, seed, plant=0.0):
    tail = f"-plant{plant}" if plant else ""
    return SCR / "runs" / kind / tree_name / f"{spec}{tail}-seed{seed}.json"


def jobs():
    J = []

    def add(kind, tn, spec, seeds, **kw):
        for s in seeds:
            J.append({"kind": kind, "tree_name": tn, "spec": spec, "seed": s, **kw})
    for sp in ("REL", "F1", "F2"):
        add("full", "post", sp, SEEDS)
    add("full", "post", "RELD", [0])
    add("full", "pre", "REL", [0, 1])
    for sp in ("REL", "F1", "F2"):
        add("ka", "post", sp, SEEDS)
        add("c08s", "post", sp, SEEDS)
        add("c08s", "post", sp, SEEDS, plant=PLANT)
    add("ka", "pre", "REL", [0]); add("c08s", "pre", "REL", [0])
    add("mech", "post", "REL", MECH_SEEDS)
    order = {"full": 0, "ka": 1, "c08s": 2, "mech": 3}
    return sorted(J, key=lambda j: order[j["kind"]])


def run_one(j):
    out = rec_path(j["kind"], j["tree_name"], j["spec"], j["seed"], j.get("plant", 0.0))
    if out.exists():
        return "kept"
    out.parent.mkdir(parents=True, exist_ok=True)
    jp = SCR / "queue" / (out.stem + f"-{j['kind']}-{j['tree_name']}.json")
    jp.parent.mkdir(parents=True, exist_ok=True)
    jp.write_text(json.dumps({**j, "tree": str(Path(trees()[j["tree_name"]]) / "model"), "out": str(out)}))
    env = dict(os.environ, OMP_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1", **PORTABLE)
    t0 = time.time()
    p = subprocess.run(["nice", "-n", "10", sys.executable, str(Path(trees()["post"]) / "model" / "diag" /
                        Path(__file__).name), "job", str(jp)], env=env, capture_output=True, text=True)
    msg = f"{time.strftime('%H:%M:%S')} {j['kind']} {j['tree_name']} {j['spec']} s{j['seed']} " \
          f"plant={j.get('plant', 0.0)} rc={p.returncode} {time.time() - t0:.0f}s"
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


def go(workers: int = 4):
    J = jobs()
    with ThreadPoolExecutor(max_workers=workers) as ex:
        res = list(ex.map(run_one, J))
    bad = [j for j, r in zip(J, res) if r not in ("kept", 0)]
    print(f"done: {len(J) - len(bad)} of {len(J)}; failed {len(bad)}")
    (SCR / "go-done.json").write_text(json.dumps({"failed": bad}))


def load(kind, tn, spec, seeds, plant=0.0):
    out = []
    for s in seeds:
        p = rec_path(kind, tn, spec, s, plant)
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


def report():
    import numpy as np
    post = Path(trees()["post"]) / "model"
    sys.path[:0] = [str(post / "lab"), str(post)]
    os.chdir(post)
    import targets as T
    import clone_lab as CL
    bands = T.current()
    rep = {"trees": "PRE = the pre-registration commit, POST = the build commit (git worktrees)", "seeds": SEEDS}
    lines = []

    def say(s=""):
        lines.append(s)
        print(s)

    # NULL
    nl = []

    def eq(label, a, b):
        nl.append((label, a is not None and b is not None and a["digest"] == b["digest"]))
    for s in (0, 1):
        eq(f"FULL REL s{s} pre=post", load("full", "pre", "REL", [s])[0], load("full", "post", "REL", [s])[0])
    eq("FULL RELD=REL s0 post", load("full", "post", "RELD", [0])[0], load("full", "post", "REL", [0])[0])
    eq("KA REL s0 pre=post", load("ka", "pre", "REL", [0])[0], load("ka", "post", "REL", [0])[0])
    eq("C08S REL s0 pre=post", load("c08s", "pre", "REL", [0])[0], load("c08s", "post", "REL", [0])[0])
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
            for mode in (0, 1, 2):
                for fb in (0, 1):
                    log = m["stats"][f"{pname}_m{mode}_fb{fb}"]
                    for c in log:
                        f1 &= (c["rule_max_relerr"] <= 2.5e-7 and c["other_equal_off"] and c["stamps_equal_off"]
                               and c["rng_unchanged"])
                        if mode == 0:
                            f1 &= c["n_differ_off"] == 0
                    fires = mode == 1 or (mode == 2 and fb)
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
    fl["F3 refusals (BAD3, NOSD raise ValueError)"] = bool(ref) and all(
        str(r.get(k, "")).startswith("ValueError") for r in ref for k in ("BAD3", "NOSD"))
    f4 = {}
    for sp in ("REL",) + FORMS:
        a, b = load("c08s", "post", sp, SEEDS, plant=PLANT), load("c08s", "post", sp, SEEDS)
        f4[sp] = None if None in a or None in b else ms([x["stats"]["ratio"] - y["stats"]["ratio"]
                                                         for x, y in zip(a, b)])
    fl["F4 plant seen on KA-C08"] = all(v is not None and min(v["values"]) > 0 and v["mean"] > 3 * v["se"]
                                        for v in f4.values())
    floor_ok = all(fl.values())
    say(f"FLOOR: {'PASS' if floor_ok else 'FAIL'}" + ("" if floor_ok else " (" + "; ".join(
        k for k, v in fl.items() if not v) + ")"))
    for k, v in fl.items():
        say(f"  {k}: {'pass' if v else 'FAIL'}")
    say(f"  F2 rule cells: {f2n}")
    say("  F4 plant change in the ratio: " + ", ".join(f"{k} {v['mean']:+.3f} (SE {v['se']:.3f})"
                                                       for k, v in f4.items() if v))
    rep["floor"] = {"checks": fl, "f2_counts": f2n, "f4": f4, "refusals": ref[:1]}

    # READ
    say("")
    specs = ("REL",) + FORMS
    full = {sp: load("full", "post", sp, SEEDS) for sp in specs}
    fv = {sp: [flat(r["stats"]) if r else {} for r in full[sp]] for sp in specs}
    plumb = {sp: [r["stats"].get("plumbing") if r else None for r in full[sp]] for sp in specs}
    tab, moved, leave = {}, [], {f: [] for f in FORMS}
    for k, band in bands.items():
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
    for k in ("P9_testing", "P6_support"):
        say(f"READ, FULL (N 1500, seeds 0-5): {k}")
        for sp in specs:
            r = tab[k][sp]
            say(f"  {sp}: {r['mean']:+.3f} (SD {r['sd']:.3f}), per seed {', '.join(f'{v:+.3f}' for v in r['values'])};"
                f" {r['seeds_inside']} of 6 in [{tab[k]['band'][0]}, {tab[k]['band'][1]}]"
                + (f"; {plumb[sp]}" if k == "P9_testing" else ""))
    say(f"  banded targets reported: {len(tab)}; moved by F1 or F2: {len(moved)}; unmoved: {len(tab) - len(moved)}")
    say("  every moved target: mean REL | F1 | F2, band; F1 - REL and F2 - REL (SE, sign: ? = within 2 SE)")
    for k in moved:
        r = tab[k]
        flag = "".join(f" {f}-OUT" for f in FORMS if k in leave[f])
        say(f"    {k:22s} {r['REL']['mean']:+.4f} | {r['F1']['mean']:+.4f} | {r['F2']['mean']:+.4f}  "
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
    say("READ, known-answer battery (N 1500, seeds 0-5): g and sign verdict (REL | F1 | F2)")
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

    # direction gates
    p9 = {sp: tab["P9_testing"][sp]["values"] for sp in specs}
    g1 = all(fv["F2"][i].get(k) == fv["REL"][i].get(k) for i in range(len(SEEDS))
             for k in ("P9_testing", "P9_recall_tested", "P9_recall_restudied"))
    ch1 = tab["P9_testing"]["F1_minus_REL"]
    g2 = not (ch1["mean"] > 2 * ch1["se"])
    say(f"DIRECTION: G1 (F2 leaves P9 exactly equal) {'holds' if g1 else 'FAILS'}; G2 (F1 does not raise P9_testing) "
        f"{'holds' if g2 else 'FAILS'} (change {ch1['mean']:+.4f}, SE {ch1['se']:.4f})")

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
        if f == "F2" and not g1:
            rs.append("G1 failed (P9 changed at F2)")
        if f == "F1" and not g2:
            rs.append("G2 failed (P9_testing rose at F1)")
        reasons[f] = rs
    passing = [f for f in FORMS if not reasons[f]]
    if passing:
        win = max(passing, key=lambda f: P0[f])
        verdict = f"R401_SDF {win[1]} PASSES: ADOPTED INTO THE RELEASE BASE"
    else:
        verdict = "R401_SDF NOT ADOPTED (" + "; ".join(f"{f}: {', '.join(reasons[f])}" for f in FORMS) + ")"
    say("")
    for f in FORMS:
        say(f"{f}: {'PASSES' if not reasons[f] else 'FAILS (' + '; '.join(reasons[f]) + ')'}")
    say(verdict)
    rep.update({"read": {"targets": tab, "moved": moved, "leave": leave, "plumbing": plumb, "c08s": c08t,
                         "ka": {"tables": ka, "compare": {f: {k: cmps[f][k] for k in ("rows", "verdicts_changed")}
                                                          for f in FORMS}, "against": against}},
                "direction": {"G1": g1, "G2": g2, "P9_F1_minus_REL": ch1}, "scoring": {"use": use, "score": score},
                "reasons": reasons, "verdict": verdict})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    (OUT / "report.md").write_text("# Row 401, the same-day rule for a failed review (diag/row401sdf_failure.py)\n\n"
                                   "Development evidence on spent seeds. Generated by `report`.\n\n```\n"
                                   + "\n".join(lines) + "\n```\n")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd != "job" and SCR is None:
        raise SystemExit("set R401SDF_SCRATCH to the scratch folder")
    if cmd == "job":
        job_main(sys.argv[2])
    elif cmd == "setup":
        setup(sys.argv[2], sys.argv[3])
    elif cmd == "go":
        go(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
    elif cmd == "report":
        report()
    else:
        raise SystemExit(__doc__)
