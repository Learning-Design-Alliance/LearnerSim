"""
Row 401's same-day switch reverses the built-in testing-effect check: diagnosis, and a corrected setting R401_SD 3.
DEVELOPMENT EVIDENCE ON SPENT SEEDS (0-3; the fast tier's 16 SD seeds 0-16 less 12). A diagnosis and a switch setting:
release_base.py is not changed (a proposal only); no corpus is opened. This docstring is the pre-registration: the
file is committed alone, before the build and before any run of it. A failure is fixed only by a dated amendment
committed before the read it affects. Written 24 Nov 2026.

BASE: the release base (release_base.REL + HARNESS) in every spec except DEF (world defaults, a refusal/size check).

THE FINDING (D0021, D0023). With R401_SD 1 on the release base (N 1500, seeds 0-3) P9_testing reads -.294 (SD .057)
against +.795 (SD .033) with it off, out of its band [.2, .9], and patterns.score() prints "PLUMBING FAILED" on every
seed; the fast world .754 -> -.300. Row 401's build read no known-answer change because its battery has no P9.

CODE TRACED BEFORE WRITING THIS (world.py and patterns.py at the parent of this commit).
- patterns.p9_testing: 20 new facts per learner on a branch; ONE STUDY of every fact at calendar day c
  (fact_update_stability(study=True)), then three rounds on the same day c: the tested half gets a graded retrieval
  (fact_update_stability with the outcome y, feedback False), the restudied half a study (study=True); the final test
  after 5 school days. d_between(tested, restudied).
- fact_update_stability on the release base (FACT_FIX 1, FACT_FIX_GROWTH 1, FACT_FIX_SHOWN 1): a first study sets S =
  FACT_G_S_STUDY 6.75; a later study gives S (1 + FACT_G_STUDY_FRAC (grow - 1)) with FACT_G_STUDY_FRAC 0, so A RESTUDY
  ADDS NOTHING; a success S x grow (FACT_G_STAB 15); a failure without feedback S x FAIL_FRAC .5. Every call, study or
  not, writes rev_day = cal and (WD_CLOCK, on in REL) wd_rev = the clock now.
- _r401_sd / _r401_same_day (R401_SD 1): on the non-study branch only, a SUCCESS with S > 0 whose stamp (floor(wd_rev)
  with the clock, else rev_day) is today gets S max(1, 1.0507 S^-.0658) in place of S x grow. The stamp is the one every
  study also writes.
- So under R401_SD 1 the first study stamps the facts, all three tested rounds are "same day", and since S >= 6.75 >
  2.12 days the factor is clamped at 1: a tested success adds nothing, while a tested failure still halves S. The
  restudied arm stays at 6.75. Expected order: tested below restudied, which is the reversal.
- The four candidates of the row, read from the code: (a) a study counted as a success: no, the rule is on the
  non-study branch only (checked below: rule cells on study calls must be 0); (b) the restudy arm's repeats get a
  multiplier: no, a restudy changes S by FACT_G_STUDY_FRAC 0 under every setting (checked: S unchanged on every
  restudy call); (c) compounding over many same-day repeats: no, the factor is 1 on the fact engine at S >= 2.12
  (checked: the count of rule cells with factor > 1 is reported per call, expected 0 on P9); (d) the same-day stamp is
  one a study also sets: yes, by code reading; this is the candidate the corrected setting tests.

WHAT FSRS-6 SAYS (primary source, read 24 Nov 2026, files fetched to the scratch with the MD5s recorded in
diag/SOURCE-CHECKS.md "Row 401 same-day rule": py-fsrs v6.3.3 fsrs/scheduler.py 7c0372334bb52abff8c3760cb4d83a86,
awesome-fsrs wiki "The Algorithm" ba5ae96f1aa1306da009f7e060bd8b58; both MD5s match those records).
- Every event FSRS updates is a graded review: Scheduler.review_card(card, rating, review_datetime) takes a Rating
  (Again 1, Hard 2, Good 3, Easy 4; wiki, notation "G: Grade/Rating"), and it is the only place that writes
  card.last_review (scheduler.py l. 508, `card.last_review = review_datetime`). There is no ungraded study or
  re-exposure event in FSRS at all.
- "Same day" is read from that stamp: days_since_last_review = (review_datetime - card.last_review).days
  (l. 269-271), and the short-term rule applies when it is < 1 (l. 284, 370, 420), for any grade.
- A card's first graded review sets the initial stability from its grade, never the same-day rule (l. 278-282:
  `if card.stability is None ... _initial_stability(rating)`).
- The rule: S' = S e^(w17 (G - 3 + w18)) S^-w19 (wiki, FSRS-6, "The formula of stability after a same-day review is
  changed in this update"), with SInc clamped at >= 1 for G >= 2 (wiki "we should ensure that SInc >= 1 when G >= 2";
  scheduler.py _short_term_stability l. 697-714, `if rating in (Rating.Hard, Rating.Good, Rating.Easy)`).
READING: an ungraded study has no FSRS counterpart, so it can neither take the rule nor write the stamp the rule reads;
the first graded review after a study is FSRS's first review of the day for that card. R401_SD 1's same-day test reads
a stamp that a study writes, which FSRS's last_review never is. FSRS makes no claim about a tested-versus-restudied
contrast (it has no restudy), so it cannot supply the testing effect's size; the correction only removes an asymmetry
FSRS does not have.

THE BUILD (build commit, after this one). world.R401_SD gains setting 3: setting 1's rule (a graded SUCCESS, S > 0,
the same learning day, S' = S max(1, e^(w17 w18) S^-w19)), with "last reviewed" read from a new stamp,
World.r401_grev, the calendar day of the item's last GRADED review (an attempt, success or failure, with or without
feedback), written by update_stability and fact_update_stability on their non-study branch only, after the rule has
read it. A study neither stamps it nor takes the rule (as at setting 1). r401_grev exists only at setting 3 (built in
build(), reset in new_cycle with rev_day). Settings 0, 1, 2 unchanged; 0 bit for bit. Refusal: any value outside
0-3. Works with or without WD_CLOCK (the learning day is the calendar day either way). No draw is added.

JOBS (each a fresh interpreter in a git worktree of the commit named; PRE = this commit, POST = the build commit;
results to the scratch named by $R401SD3_SCRATCH; aggregates only to
diag/out/row401sd3/). Specs: REL; RELD = REL with R401_SD 0 written; SD1 = REL + R401_SD 1; SD3 = REL + R401_SD 3;
DEF = world defaults; DEF3 = DEF + R401_SD 3.
  FULL  patterns.py --seed s as README.md runs it (N 1500, OVERRIDE = the spec, PORTABLE env as checks/fast_tier.py);
        every statistic. POST: REL, SD1, SD3 at seeds 0-3; RELD and DEF at seed 0. PRE: REL at seeds 0, 1; DEF seed 0.
  KA    the known-answer battery (lab/clone_lab.readout_ka, N 1500, diag/known_answers.SPECS) with spec REL/SD1/SD3 at
        seeds 0-3 on POST; REL seed 0 on PRE. Scored by clone_lab.ka_table and ka_compare (REL -> SD3, REL -> SD1).
  C08S  KA-C08, Cepeda et al. 2008's design on the fact engine (row 405's replica with stamp_seen, as row 401's build
        read it as C08S): study, up to 10 same-day rounds with feedback until one success, a gap of 0, 1, 11 or 21
        days, two retrievals, final test at RI 35 (and 7). N 1500. Ratio = mean final at RI 35 gap 11 / gap 0 per seed,
        then the mean over seeds; band [1.2, 2.5], source 1.59. POST REL/SD1/SD3 seeds 0-3; PRE REL seed 0.
  P9X   patterns.p9_testing called unchanged on a fresh world (W.build(s), N 1500, day 0) with W.fact_update_stability
        wrapped, by attribute, to record each call: kind (study / graded), arm (tested / restudied / both), cells,
        successes, the rule's cells (as the wrapper reads the mode: success, S > 0, same day by the mode's stamp
        BEFORE the call), the cells whose result differs from the same call with R401_SD 0 (run first on the same
        cells, restored: the function draws nothing), how many rule cells have a factor > 1, mean S and mean log S
        before, OFF and after; and the final d and per-arm recall. Plant variant: + .30 logit on the tested arm's
        final recall only (wrapping fact_recall_p at the final call). POST: SD0 (= REL), SD1, SD3, SD3+plant, SD0+plant
        at seeds 0-3; DEF3 seed 0; PRE: REL seed 0.
  MECH  the exact rule check on both item-memory paths (N 400, seeds 0-3; build, 3 school days, deep copies): on the
        component path (update_stability, one skill item per learner) and the fact engine (fact_update_stability,
        patterns._facts's 20 facts), the sequence c1 study at day c, c2 and c3 graded at c, c4 study at c, c5 graded at
        c, c6 and c7 graded at c + 1 (outcomes and p from a fixed generator, p in [.3, .95]; the same in every mode),
        under R401_SD 0, 1 and 3, each call also against its OFF result (the same call at R401_SD 0 on a copy of the
        state just before it). Plus refusals.

NULL (identity at 0; nothing below is read unless it passes). N1 the fast tier on POST passes (IDENTITY exact on all
statistics). N2 FULL REL seeds 0, 1 and DEF seed 0: POST digest = PRE digest; FULL RELD = FULL REL on POST (seed 0).
N3 KA REL seed 0, C08S REL seed 0, P9X REL seed 0: POST = PRE by digest. Verdict "NULL: PASS (<n> of <n>)" or
"NULL: FAIL (<list>)".

FLOOR (nothing below is read unless it passes).
  F1 THE RULE, exactly (MECH, both paths, modes 1 and 3): on every rule cell S' = float32(S max(1, e^(w17 w18)
     S^-w19)) to 2.5e-7 relative; every other cell equals OFF bit for bit; rev_day, wd_rev, last_seen equal OFF; the
     world generator's state is unchanged by any call; at mode 3, r401_grev = c on every graded call's cells and
     unchanged on study calls.
  F2 WHICH CALLS ARE SAME DAY (MECH): mode 1 has rule cells at c2, c3, c5, c7 and none at c1, c4, c6; mode 3 at c3,
     c5, c7 and none at c1, c2, c4, c6; mode 0 nowhere. Each path and seed has at least 100 rule cells with a factor
     > 1 (component path) or, on the fact engine, at least 100 where the clamp binds (S' = S below OFF).
  F3 THE WRAPPER IS CALL-THROUGH (P9X): at SD0, SD1 and SD3, P9X's d equals patterns.p9_testing's d on an unwrapped
     copy of the same world exactly (seed 0); and on P9 the rule cells sit where F2 says: SD1 in rounds 1-3, SD3 in
     rounds 2-3 only, never on a study call; at SD0 no cell differs from OFF.
  F4 REFUSALS AND SCOPE: R401_SD 4 raises ValueError at build(); R401_SD 3 builds and runs without WD_CLOCK (DEF3).
  F5 PLANT (the instrument reading P9 sees a known effect): P9X d with the plant minus without, at SD3 and at SD0,
     is > 0 on every seed 0-3 and its mean > 3 paired SE.
Verdict "FLOOR: PASS" or "FLOOR: FAIL (<checks>)".

DIAGNOSIS (question 1; P9X, seeds 0-3, reported per arm and round). Registered reading: "CAUSE: THE SAME-DAY STAMP A
STUDY WRITES" if (i) at SD1 the first tested round has rule cells and the clamp removes growth on them (OFF > S'),
(ii) at SD3 the first tested round has none, (iii) no rule cell on any study call and no change of S on any restudy
call under any setting, (iv) no rule cell with a factor > 1 on P9, and (v) P9X d at SD3 minus SD1 > 3 paired SE.
Otherwise "CAUSE NOT ESTABLISHED (<which failed>)". Priors (arithmetic, typical fact): in-session p is about .9
(R clipped at .95, the fast term), so a first tested success multiplies S by about 1.9 at 6.75; SD1 freezes it.

READ (question 3; POST; reported in full, paired by seed against REL).
  FULL at N 1500, seeds 0-3, REL, SD1, SD3: P9_testing per seed, mean and SD, against [.2, .9]; P6_support; the
  plumbing string per seed; every fast target (checks/fast-targets.yaml at this commit, 41) per seed and mean with its
  band (targets.current()), paired change SD3 - REL with SE, and "OUT" where the 4-seed mean is outside the band.
  C08S ratio (mean, SE, band label) and every condition's mean. KA: per contrast g, sign verdict and z for REL, SD1,
  SD3; ka_compare REL -> SD3 and REL -> SD1, verdicts changed.
CORRECTION RULE (registered): "R401_SD 3 IS THE CORRECTED FORM: PROPOSED IN PLACE OF SETTING 1" if NULL and FLOOR
pass, P9_testing at SD3 is inside [.2, .9] on every seed 0-3 with "PLUMBING OK" on every seed, the C08S ratio's mean at
SD3 is inside [1.2, 2.5], no KA contrast's sign verdict at SD3 moves against its expected sign relative to REL (a
verdict that becomes the opposite sign or loses an agreeing sign), and no fast target's 4-seed mean at SD3 is outside
its band where REL's is inside; otherwise "R401_SD 3 NOT PROPOSED (<reasons>)". Either way release_base.py is not
changed here.

FAST TIER (question 4; run after the build, on POST). P9_testing and P6_support (patterns.BUILT_IN's two plumbing
checks, P9 and P6) are added to checks/fast-targets.yaml and the seed SDs remeasured by `fast_tier.py --measure-sd`
(N 500, the 16 SD seeds). Pass rule: every one of the 41 existing entries in fast-targets-sd.json is unchanged (sd,
mean, values equal); the two new SDs are finite from 16 values; the fast tier passes on the release base; `--with
R401_SD=1` FAILS with P9_testing among the targets outside by more than 2 seed SDs; `--with R401_SD=3` is reported.
Nothing removed or widened.

COMPUTE. Local, 4 cores, nice 10, at most 4 jobs at once. Estimates: FULL about 5-8 min a job (row 239's records:
patterns main 308 s at N 1500), 17 jobs; KA at N 1500 about 2-4 min, 13 jobs; C08S, P9X and MECH under 2 min each,
about 40 jobs; --measure-sd about 10 min. About 1-1.5 h wall in all; peak about 4 x 1 GB against a 15 GB machine.
Launched detached with a tracked watcher. Per-job records in the scratch, deleted at the end; aggregates committed.

AMENDMENT 1 (24 Nov 2026, a report-step fix, committed before the READ section was printed). The first report printed
NULL, FLOOR and DIAGNOSIS and then stopped with a KeyError: its flat() gave nested statistics dotted names
("all.P9_testing"), so no fast target was found in the FULL records. flat() is replaced by checks/fast_tier.py's
(each scalar under its own key), the reading the fast targets are defined on. No job is re-run and nothing else
changes. Already printed, and kept as registered: NULL PASS (8 of 8); FLOOR PASS; DIAGNOSIS "CAUSE NOT ESTABLISHED
((iv) no factor > 1 on P9)": condition (iv) failed on 280 cells of the last tested round (S halved twice to 1.69,
below 2.12, so FSRS-6's factor is above 1, at most about x1.05); conditions (i), (ii), (iii) and (v) held.

    python3 diag/row401sd3_testing.py setup <PRE commit> <POST commit>   # the two worktrees
    python3 diag/row401sd3_testing.py go                                # every job (resumable)
    python3 diag/row401sd3_testing.py report                            # NULL, FLOOR, DIAGNOSIS, READ, verdicts
"""
from __future__ import annotations

import copy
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
SCR = Path(os.environ["R401SD3_SCRATCH"]) if os.environ.get("R401SD3_SCRATCH") else None  # required by every command
OUT = HERE / "out" / "row401sd3"
SPENT = frozenset(range(32)) - {12}
SEEDS = [0, 1, 2, 3]
N_FULL, N_KA, N_C08, N_P9X, N_MECH = 1500, 1500, 1500, 1500, 400
PLANT = 0.30
BAND_P9 = (0.2, 0.9)
BAND_C08 = (1.2, 2.5)
KA_CONDS = [(35, 0), (35, 1), (35, 11), (35, 21), (7, 0), (7, 1)]  # row 405's KA-C08
PORTABLE = {"NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR", "OPENBLAS_CORETYPE": "Haswell"}
IGNORED = {"seconds", "version"}


def rel():
    sys.path.insert(0, str(MODEL))
    import release_base as RB
    sys.path.pop(0)
    return dict(RB.REL), dict(RB.HARNESS)


def spec_set(name: str) -> dict:
    """World constants of a spec (on top of world.py's defaults)."""
    R, _ = rel()
    return {"REL": R, "RELD": {**R, "R401_SD": 0}, "SD0": R, "SD1": {**R, "R401_SD": 1}, "SD3": {**R, "R401_SD": 3},
            "DEF": {}, "DEF3": {"R401_SD": 3}, "DEF4": {"R401_SD": 4}}[name]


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


def job_full(tree_model: Path, name: str, seed: int) -> dict:
    tag = f"r401sd3-{name}-{os.getpid()}"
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
    R, H = rel()
    spec = {"set": spec_set(name), "harness": H} if name != "DEF" else {}
    CL._use(tree_model)
    KA = CL.known_answers_module()
    r = CL.readout_ka(tree_model, spec, seed, {"n": N_KA, "specs": KA.SPECS})
    return {"stats": r["stats"], "digest": r["digest"]}


def _c08s(W, P, seed):
    """Row 405's KA-C08 replica (diag/row405_e10_diagnosis.py _ka_c08), stamping through W.stamp_seen (C08S, as row
    401's build read it); per condition the per-learner mean final recall."""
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
        res[f"ri{ri}_g{gap}"] = recall_p(cal2 + ri).reshape(n, -1).mean(1)
    return res


def job_c08s(tree_model: Path, name: str, seed: int) -> dict:
    W = _world(tree_model, name, N_C08)
    import patterns as P
    res = _c08s(W, P, seed)
    stats = {k: float(v.mean()) for k, v in res.items()}
    stats["ratio"] = stats["ri35_g11"] / stats["ri35_g0"]
    return {"stats": stats, "digest": dig({k: v.tolist() for k, v in res.items()})}


STAMPS = ("rev_day", "wd_rev", "last_seen", "wd_seen", "r401_grev")


def _same_day(W, w, idx, item, cal, mode):
    import numpy as np
    if mode == 3:
        return w.r401_grev[idx, item] == cal
    if mode in (1, 2):
        if mode == 2:
            s = w.wd_rev[idx, item]
            return W._wd_now(w, idx, cal, s) - s < 1.0
        return (np.floor(w.wd_rev[idx, item]) == cal) if W.WD_CLOCK else (w.rev_day[idx, item] == cal)
    return np.zeros(len(idx), bool)


def _instrument(W, fn_name, log, arm_of=None):
    """Wrap W.<fn_name> (an item-memory update; it draws nothing): each call is first made at R401_SD 0 on the same
    cells (the OFF result), the cells restored, then made as configured; the record compares the two."""
    import numpy as np
    orig = getattr(W, fn_name)
    fac_c = math.exp(W.R401_SD_W17 * W.R401_SD_W18)

    def wrapped(w, idx, item, success, p, cal, study=False, feedback=False):
        idx, item = np.asarray(idx), np.asarray(item)
        mode = W.R401_SD
        assert len(set(zip(idx.tolist(), item.tolist()))) == len(idx), "a call names a cell twice"
        names = [a for a in STAMPS if hasattr(w, a)]
        keep = {a: getattr(w, a)[idx, item].copy() for a in names}
        S = w.stab[idx, item].copy()
        rng0 = canon(w.rng.bit_generator.state)
        same = np.asarray(_same_day(W, w, idx, item, cal, mode), bool)
        W.R401_SD = 0
        try:
            orig(w, idx, item, success, p, cal, study=study, feedback=feedback)
        finally:
            W.R401_SD = mode
        off = w.stab[idx, item].copy()
        off_st = {a: getattr(w, a)[idx, item].copy() for a in names if a != "r401_grev"}
        for a, v in keep.items():
            getattr(w, a)[idx, item] = v
        w.stab[idx, item] = S
        orig(w, idx, item, success, p, cal, study=study, feedback=feedback)
        new = w.stab[idx, item].copy()
        succ = np.zeros(len(idx), bool) if study else np.asarray(success, bool)
        rule = (succ & (S > 0) & same) if mode else np.zeros(len(idx), bool)
        Sf = S.astype(float)
        fac = np.maximum(1.0, fac_c * np.maximum(Sf, 1e-12) ** -W.R401_SD_W19)
        exp = (Sf * fac).astype(np.float32)
        relerr = np.abs(new.astype(float) - exp.astype(float)) / np.maximum(np.abs(exp.astype(float)), 1e-30)
        rec = {"fn": fn_name, "cal": int(cal), "study": bool(study), "feedback": bool(feedback), "mode": int(mode),
               "cells": int(len(idx)), "success": int(succ.sum()), "rule": int(rule.sum()),
               "rule_fac_gt1": int((rule & (fac > 1)).sum()), "rule_clamped": int((rule & (fac == 1) & (off > S)).sum()),
               "rule_max_relerr": float(relerr[rule].max()) if rule.any() else 0.0,
               "other_equal_off": bool(np.array_equal(new[~rule], off[~rule])),
               "n_differ_off": int((new != off).sum()),
               "stamps_equal_off": all(np.array_equal(getattr(w, a)[idx, item], v) for a, v in off_st.items()),
               "rng_unchanged": canon(w.rng.bit_generator.state) == rng0,
               "S_before": float(Sf.mean()), "S_off": float(off.mean()), "S_after": float(new.mean()),
               "logS_after": float(np.log(np.maximum(new.astype(float), 1e-12)).mean())}
        if hasattr(w, "r401_grev"):
            g = w.r401_grev[idx, item]
            rec["grev_ok"] = bool(np.array_equal(g, keep["r401_grev"])) if study else bool((g == cal).all())
        if arm_of is not None:
            rec["arm"] = arm_of(idx, item)
        log.append(rec)
    setattr(W, fn_name, wrapped)
    return orig


def job_p9x(tree_model: Path, name: str, seed: int, plant: float = 0.0, check_unwrapped: bool = False) -> dict:
    import numpy as np
    W = _world(tree_model, name, N_P9X)
    import patterns as P
    w = W.build(seed)
    w_copy = W.branch(w) if check_unwrapped else None
    base_item = W.comp(W.TYPING, 0) * W.ITEMS_PER_COMP

    def arm_of(idx, item):
        t = ((item - base_item) % 2) == (idx % 2)
        return "tested" if t.all() else "restudied" if (~t).all() else "both"
    log = []
    orig_upd = _instrument(W, "fact_update_stability", log, arm_of)
    orig_rp = W.fact_recall_p
    finals = {}

    def recall(b, every, items, diff, cal, who=None):
        p = orig_rp(b, every, items, diff, cal, who)
        if log and cal > log[0]["cal"] and who is None:  # the final test (after the five school days)
            t = ((items - base_item) % 2) == (every % 2)
            finals["tested"] = float(p[t].mean())
            finals["restudied"] = float(p[~t].mean())
            if plant:
                p = np.where(t, 1 / (1 + np.exp(-(np.log(p / (1 - p)) + plant))), p)
        return p
    W.fact_recall_p = recall
    try:
        r = P.p9_testing(w)
    finally:
        W.fact_update_stability, W.fact_recall_p = orig_upd, orig_rp
    stats = {"d": float(r["P9_testing"]), "recall_tested": r["P9_recall_tested"],
             "recall_restudied": r["P9_recall_restudied"], "p_final": finals, "calls": log}
    if check_unwrapped:
        stats["d_unwrapped"] = float(P.p9_testing(w_copy)["P9_testing"])
    return {"stats": stats, "digest": dig({"d": stats["d"], "calls": log, "r": r})}


def job_mech(tree_model: Path, seed: int) -> dict:
    import numpy as np
    out = {}
    for mode in (0, 1, 3):
        W = _world(tree_model, "REL", N_MECH)
        import patterns as P
        W.R401_SD = mode
        w = W.build(seed)
        for _ in range(3):
            W.school_day(w)
        c = W.calendar(w.day)
        n = W.N_LEARNERS
        paths = {}
        k = W.comp(W.MATHS, 0)
        paths["component"] = ("update_stability", np.arange(n), np.full(n, k * W.ITEMS_PER_COMP + 3))
        ev, it, _, _ = P._facts(W.branch(w), W.comp(W.TYPING, 3), 2.0, 7701)
        paths["fact"] = ("fact_update_stability", ev, it)
        for pname, (fn, idx, item) in paths.items():
            b = W.branch(w)
            log = []
            orig = _instrument(W, fn, log)
            g = np.random.default_rng([seed, 4013])
            try:
                for step, (study, day) in enumerate([(True, c), (False, c), (False, c), (True, c), (False, c),
                                                     (False, c + 1), (False, c + 1)], start=1):
                    p = g.uniform(0.3, 0.95, len(idx))
                    y = g.random(len(idx)) < p
                    getattr(W, fn)(b, idx, item, None if study else y, np.zeros(len(idx)) if study else p, day,
                                   study=study)
                    log[-1]["step"] = f"c{step}"
            finally:
                setattr(W, fn, orig)
            out[f"{pname}_m{mode}"] = log
        for m in list(sys.modules):
            if m in ("world", "patterns", "response", "open_tasks", "consolidate", "iafm", "targets"):
                sys.modules.pop(m)
    refusal = {}
    for nm in ("DEF4",):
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
        r = job_c08s(tree, j["spec"], j["seed"])
    elif kind == "p9x":
        r = job_p9x(tree, j["spec"], j["seed"], j.get("plant", 0.0), j.get("check", False))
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


def rec_path(kind, tree_name, spec, seed, plant=0.0, check=False):
    tail = (f"-plant{plant}" if plant else "") + ("-check" if check else "")
    return SCR / "runs" / kind / tree_name / f"{spec}{tail}-seed{seed}.json"


def jobs():
    J = []

    def add(kind, tn, spec, seeds, **kw):
        for s in seeds:
            J.append({"kind": kind, "tree_name": tn, "spec": spec, "seed": s, **kw})
    for sp in ("REL", "SD1", "SD3"):
        add("full", "post", sp, SEEDS)
    add("full", "post", "RELD", [0]); add("full", "post", "DEF", [0])
    add("full", "pre", "REL", [0, 1]); add("full", "pre", "DEF", [0])
    for sp in ("REL", "SD1", "SD3"):
        add("ka", "post", sp, SEEDS)
        add("c08s", "post", sp, SEEDS)
    add("ka", "pre", "REL", [0]); add("c08s", "pre", "REL", [0])
    for sp in ("SD0", "SD1", "SD3"):
        add("p9x", "post", sp, SEEDS)
        add("p9x", "post", sp, [0], check=True)
    add("p9x", "post", "SD3", SEEDS, plant=PLANT); add("p9x", "post", "SD0", SEEDS, plant=PLANT)
    add("p9x", "post", "DEF3", [0]); add("p9x", "pre", "REL", [0])
    add("mech", "post", "REL", SEEDS)
    order = {"full": 0, "ka": 1, "c08s": 2, "p9x": 3, "mech": 4}
    return sorted(J, key=lambda j: order[j["kind"]])


def run_one(j):
    out = rec_path(j["kind"], j["tree_name"], j["spec"], j["seed"], j.get("plant", 0.0), j.get("check", False))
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


def load(kind, tn, spec, seeds, plant=0.0, check=False):
    out = []
    for s in seeds:
        p = rec_path(kind, tn, spec, s, plant, check)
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
    """Every scalar statistic of a run by its own key, wherever the run nests it (checks/fast_tier.py's flat;
    Amendment 1)."""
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


def report():
    import yaml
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
        ok = a is not None and b is not None and a["digest"] == b["digest"]
        nl.append((label, ok))
    for s in (0, 1):
        eq(f"FULL REL s{s} pre=post", load("full", "pre", "REL", [s])[0], load("full", "post", "REL", [s])[0])
    eq("FULL DEF s0 pre=post", load("full", "pre", "DEF", [0])[0], load("full", "post", "DEF", [0])[0])
    eq("FULL RELD=REL s0 post", load("full", "post", "RELD", [0])[0], load("full", "post", "REL", [0])[0])
    eq("KA REL s0 pre=post", load("ka", "pre", "REL", [0])[0], load("ka", "post", "REL", [0])[0])
    eq("C08S REL s0 pre=post", load("c08s", "pre", "REL", [0])[0], load("c08s", "post", "REL", [0])[0])
    eq("P9X REL s0 pre=post", load("p9x", "pre", "REL", [0])[0], load("p9x", "post", "SD0", [0])[0])
    ft = SCR / "fasttier-post.txt"
    nl.append(("fast tier on POST (IDENTITY exact)", ft.exists() and "FAST TIER PASSED" in ft.read_text()
               and "IDENTITY  PASS" in ft.read_text()))
    null_ok = all(ok for _, ok in nl)
    say(f"NULL: {'PASS' if null_ok else 'FAIL'} ({sum(ok for _, ok in nl)} of {len(nl)})"
        + ("" if null_ok else " " + ", ".join(lb for lb, ok in nl if not ok)))
    rep["null"] = dict(nl)

    # FLOOR
    fl = {}
    mech = load("mech", "post", "REL", SEEDS)
    exp_calls = {0: set(), 1: {"c2", "c3", "c5", "c7"}, 3: {"c3", "c5", "c7"}}
    f1, f2, f2n = True, True, {}
    for s, m in zip(SEEDS, mech):
        if m is None:
            f1 = f2 = False
            continue
        for pname in ("component", "fact"):
            for mode in (0, 1, 3):
                log = m["stats"][f"{pname}_m{mode}"]
                for c in log:
                    ok = (c["rule_max_relerr"] <= 2.5e-7 and c["other_equal_off"] and c["stamps_equal_off"]
                          and c["rng_unchanged"] and c.get("grev_ok", True))
                    f1 &= ok
                got = {c["step"] for c in log if c["rule"] > 0}
                f2 &= got == exp_calls[mode]
                if mode:
                    key = "rule_fac_gt1" if pname == "component" else "rule_clamped"
                    cnt = sum(c[key] for c in log)
                    f2n[f"{pname} m{mode} s{s} {key}"] = cnt
                    f2 &= cnt >= 100
        f1 &= m["stats"]["refusal"]["DEF4"].startswith("ValueError")
    fl["F1 the rule, exactly"] = f1
    fl["F2 which calls are same day"] = f2
    f3 = True
    p9 = {sp: load("p9x", "post", sp, SEEDS) for sp in ("SD0", "SD1", "SD3")}
    for sp in ("SD0", "SD1", "SD3"):
        c = load("p9x", "post", sp, [0], check=True)[0]
        f3 &= c is not None and c["stats"]["d"] == c["stats"]["d_unwrapped"]
        for r in p9[sp]:
            if r is None:
                f3 = False
                continue
            calls = r["stats"]["calls"]
            graded = [c for c in calls if not c["study"]]
            f3 &= all(c["rule"] == 0 for c in calls if c["study"])
            f3 &= all(c["rule_max_relerr"] <= 2.5e-7 and c["other_equal_off"] and c["stamps_equal_off"]
                      and c["rng_unchanged"] for c in calls)
            if sp == "SD0":
                f3 &= all(c["n_differ_off"] == 0 for c in calls)
            if sp == "SD1":
                f3 &= all(c["rule"] > 0 for c in graded)
            if sp == "SD3":
                f3 &= graded[0]["rule"] == 0 and all(c["rule"] > 0 for c in graded[1:])
    fl["F3 the wrapper is call-through; rule cells where expected on P9"] = f3
    d3 = load("p9x", "post", "DEF3", [0])[0]
    fl["F4 refusals and scope (R401_SD 4 refused; 3 runs without WD_CLOCK)"] = (
        d3 is not None and math.isfinite(d3["stats"]["d"]) and f1)
    f5 = {}
    for sp in ("SD3", "SD0"):
        a = load("p9x", "post", sp, SEEDS, plant=PLANT)
        b = p9[sp]
        if None in a or None in b:
            f5[sp] = None
            continue
        ch = [x["stats"]["d"] - y["stats"]["d"] for x, y in zip(a, b)]
        f5[sp] = ms(ch)
    fl["F5 plant seen"] = all(v is not None and min(v["values"]) > 0 and v["mean"] > 3 * v["se"] for v in f5.values())
    floor_ok = all(fl.values())
    say(f"FLOOR: {'PASS' if floor_ok else 'FAIL'}" + ("" if floor_ok else " (" + "; ".join(k for k, v in fl.items()
                                                                                             if not v) + ")"))
    for k, v in fl.items():
        say(f"  {k}: {'pass' if v else 'FAIL'}")
    say(f"  F2 counts: {f2n}")
    say(f"  F5 plant change in d: " + ", ".join(f"{k} {v['mean']:+.3f} (SE {v['se']:.3f})" for k, v in f5.items() if v))
    rep["floor"] = {"checks": fl, "f2_counts": f2n, "f5": f5}

    # DIAGNOSIS
    say("")
    say("DIAGNOSIS (P9X, N 1500, day 0, seeds 0-3): per call, mean S before -> OFF -> after; rule cells")
    diag = {}
    for sp in ("SD0", "SD1", "SD3"):
        rows = []
        for r in p9[sp]:
            rows.append([(c["arm"], c["study"], c["rule"], c["rule_clamped"], c["rule_fac_gt1"], c["S_before"],
                          c["S_off"], c["S_after"], c["n_differ_off"]) for c in r["stats"]["calls"]])
        diag[sp] = {"d": ms([r["stats"]["d"] for r in p9[sp]]),
                    "recall_tested": ms([r["stats"]["recall_tested"] for r in p9[sp]]),
                    "recall_restudied": ms([r["stats"]["recall_restudied"] for r in p9[sp]]), "calls_seed0": rows[0]}
        say(f"  {sp}: d {diag[sp]['d']['mean']:+.3f} (SD {diag[sp]['d']['sd']:.3f}); recall tested "
            f"{diag[sp]['recall_tested']['mean']:.3f}, restudied {diag[sp]['recall_restudied']['mean']:.3f}")
        for i, c in enumerate(rows[0]):
            say(f"    call {i}: {c[0]:9s} {'study ' if c[1] else 'graded'} rule {c[2]:6d} clamped {c[3]:6d} "
                f"fac>1 {c[4]:3d}  S {c[5]:.3f} -> off {c[6]:.3f} -> {c[7]:.3f}  differ {c[8]}")
    c1 = [r["stats"]["calls"] for r in p9["SD1"]]
    c3 = [r["stats"]["calls"] for r in p9["SD3"]]
    allc = [c for sp in p9 for r in p9[sp] for c in r["stats"]["calls"]]
    i_ = all(cs[1]["rule"] > 0 and cs[1]["rule_clamped"] > 0 for cs in c1)  # calls: 0 study, 1 tested r1, 2 restudy r1
    ii = all(cs[1]["rule"] == 0 for cs in c3)
    iii = all(c["rule"] == 0 for c in allc if c["study"]) and all(
        abs(c["S_after"] - c["S_before"]) == 0 for c in allc if c["study"] and c["arm"] == "restudied")
    iv = all(c["rule_fac_gt1"] == 0 for c in allc)
    dd = ms([a["stats"]["d"] - b["stats"]["d"] for a, b in zip(p9["SD3"], p9["SD1"])])
    v = dd["mean"] > 3 * dd["se"]
    cause = {"(i) SD1 first tested round clamped": i_, "(ii) SD3 first tested round has no rule cells": ii,
             "(iii) no rule on a study, no change on a restudy": iii, "(iv) no factor > 1 on P9": iv,
             "(v) d SD3 - SD1 > 3 SE": v, "d_SD3_minus_SD1": dd}
    ok = all(x for k, x in cause.items() if k.startswith("("))
    say("  " + ("CAUSE: THE SAME-DAY STAMP A STUDY WRITES" if ok else "CAUSE NOT ESTABLISHED ("
                + "; ".join(k for k, x in cause.items() if k.startswith("(") and not x) + ")"))
    say(f"  d SD3 - SD1: {dd['mean']:+.3f} (SE {dd['se']:.3f})")
    rep["diagnosis"] = {"per_spec": diag, "cause": cause, "verdict_ok": ok}

    # READ
    say("")
    fast = yaml.safe_load((post.parent / "checks" / "fast-targets.yaml").read_text())["targets"]
    keys = list(dict.fromkeys(["P9_testing", "P6_support"] + fast))
    full = {sp: load("full", "post", sp, SEEDS) for sp in ("REL", "SD1", "SD3")}
    fv = {sp: [flat(r["stats"]) if r else {} for r in full[sp]] for sp in full}
    tab = {}
    out_sd3 = []
    for k in keys:
        lo, hi = bands[k]
        row = {"band": [lo, hi]}
        for sp in full:
            vals = [x.get(k) for x in fv[sp]]
            if any(v is None or not math.isfinite(v) for v in vals):
                row[sp] = {"values": vals}
                continue
            m = ms(vals)
            m["inside"] = lo <= m["mean"] <= hi
            m["seeds_inside"] = sum(lo <= v <= hi for v in vals)
            row[sp] = m
        if "mean" in row.get("REL", {}) and "mean" in row.get("SD3", {}):
            row["SD3_minus_REL"] = ms([b - a for a, b in zip(row["REL"]["values"], row["SD3"]["values"])])
            if row["REL"]["inside"] and not row["SD3"]["inside"]:
                out_sd3.append(k)
        tab[k] = row
    plumb = {sp: [r["stats"].get("plumbing") if r else None for r in full[sp]] for sp in full}
    say("READ, FULL (N 1500, seeds 0-3): P9_testing")
    for sp in full:
        r = tab["P9_testing"][sp]
        say(f"  {sp}: {r['mean']:+.3f} (SD {r['sd']:.3f}), per seed {', '.join(f'{v:+.3f}' for v in r['values'])}; "
            f"{r['seeds_inside']} of 4 in [.2, .9]; {plumb[sp]}")
    say("  every fast target, mean (REL | SD1 | SD3), band, SD3 - REL (SE):")
    for k in keys:
        r = tab[k]
        f = lambda sp: f"{r[sp]['mean']:+.4f}" if "mean" in r[sp] else "n/a"  # noqa: E731
        ch = r.get("SD3_minus_REL")
        flag = " OUT" if k in out_sd3 else ""
        say(f"    {k:18s} {f('REL')} | {f('SD1')} | {f('SD3')}  [{r['band'][0]}, {r['band'][1]}]  "
            + (f"{ch['mean']:+.4f} ({ch['se']:.4f})" if ch else "") + flag)
    c08 = {sp: load("c08s", "post", sp, SEEDS) for sp in ("REL", "SD1", "SD3")}
    c08t = {}
    say("READ, KA-C08 (C08S, N 1500, seeds 0-3): ratio gap 11 / gap 0 at RI 35; conditions")
    for sp, rs in c08.items():
        m = ms([r["stats"]["ratio"] for r in rs])
        m["label"] = c08_label(m["mean"])
        m["conditions"] = {k: sum(r["stats"][k] for r in rs) / len(rs) for k in rs[0]["stats"] if k.startswith("ri")}
        c08t[sp] = m
        say(f"  {sp}: {m['mean']:.3f} (SE {m['se']:.3f}) {m['label']}; "
            + ", ".join(f"{k} {v:.3f}" for k, v in m["conditions"].items()))
    ka = {sp: CL.ka_table([r for r in load("ka", "post", sp, SEEDS)]) for sp in ("REL", "SD1", "SD3")}
    cmp3, cmp1 = CL.ka_compare(ka["REL"], ka["SD3"]), CL.ka_compare(ka["REL"], ka["SD1"])
    say("READ, known-answer battery (N 1500, seeds 0-3): g and sign verdict (REL | SD1 | SD3)")
    against = []
    for cid, r in ka["REL"]["contrasts"].items():
        if "g" not in r:
            continue
        g1, g3 = ka["SD1"]["contrasts"].get(cid, {}), ka["SD3"]["contrasts"].get(cid, {})
        say(f"  {cid:12s} {r['g']:+.3f} {r['verdict']:28s} | {g1.get('g', float('nan')):+.3f} {g1.get('verdict')} | "
            f"{g3.get('g', float('nan')):+.3f} {g3.get('verdict')}")
        exp, s0, s3 = r.get("expected"), r.get("sign"), g3.get("sign")
        if exp in ("+", "-"):  # becomes the opposite sign, or loses an agreeing sign
            opp = "-" if exp == "+" else "+"
            bad = s3 == opp and s0 != opp or (s0 == exp and s3 != exp)
        elif exp == "-or0":
            bad = s3 == "+" and s0 != "+"
        else:  # a null: a PASS that becomes a FAIL
            bad = r["verdict"] == "PASS" and str(g3.get("verdict")).startswith("FAIL")
        if bad:
            against.append(cid)
    say(f"  verdicts changed REL -> SD3: {cmp3['verdicts_changed']}; REL -> SD1: {cmp1['verdicts_changed']}; "
        f"against the expected sign at SD3: {against}")
    rep["read"] = {"targets": tab, "plumbing": plumb, "out_of_band_at_SD3": out_sd3, "c08s": c08t,
                   "ka": {"tables": ka, "rel_to_sd3": {k: cmp3[k] for k in ("rows", "verdicts_changed")},
                          "rel_to_sd1": {k: cmp1[k] for k in ("rows", "verdicts_changed")}, "against_sd3": against}}

    # CORRECTION RULE
    p9r = tab["P9_testing"]["SD3"]
    reasons = []
    if not null_ok:
        reasons.append("NULL failed")
    if not floor_ok:
        reasons.append("FLOOR failed")
    if p9r.get("seeds_inside") != 4:
        reasons.append(f"P9_testing in band on {p9r.get('seeds_inside')} of 4 seeds")
    if any(p != "PLUMBING OK" for p in plumb["SD3"]):
        reasons.append(f"plumbing {plumb['SD3']}")
    if not (BAND_C08[0] <= c08t["SD3"]["mean"] <= BAND_C08[1]):
        reasons.append(f"KA-C08 {c08t['SD3']['mean']:.3f} {c08t['SD3']['label']}")
    if against:
        reasons.append(f"KA against expected sign: {against}")
    if out_sd3:
        reasons.append(f"fast targets out of band at SD3: {out_sd3}")
    verdict = ("R401_SD 3 IS THE CORRECTED FORM: PROPOSED IN PLACE OF SETTING 1" if not reasons
               else f"R401_SD 3 NOT PROPOSED ({'; '.join(reasons)})")
    say("")
    say(verdict)
    rep["verdict"] = verdict
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    (OUT / "report.md").write_text("# Row 401 same-day rule and P9_testing (diag/row401sd3_testing.py)\n\n"
                                   "Development evidence on spent seeds. Generated by `report`.\n\n```\n"
                                   + "\n".join(lines) + "\n```\n")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd != "job" and SCR is None:
        raise SystemExit("set R401SD3_SCRATCH to the scratch folder")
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
