"""
Discriminating designs for the three clean switches (16 Nov 2026; fix-queue rows 28, 37 and 38). Run 4 found that the
33 spent targets cannot separate no_item_memory, no_lesson_attachment and no_chunks: all 8 configurations survive and
the switches carry at most .04 of any target's variance. This script asks which MEASUREMENTS would separate them: which
practice schedules and pack designs, read through which summary statistics, give expected values that differ between
switch configurations by more than seed noise AND by more than the spread the varied constants produce over run 4's
surviving region. SIMULATOR ONLY: it reads no corpus and nothing unpublished. Development evidence only:
nothing here is a flight result, and nothing here changes a constant, target, registry or pinned file. Written and
committed before any run of this script that computes a statistic (the timing check below reads none).

FROZEN COPY. flight 2 runs elsewhere and reads the pinned files, so the jobs never import the repository's copies.
`freeze` writes, with `git show` at the branch head, run 4's file list (emulator_v4.FILES: world.py, patterns.py,
response.py, the evaluator, clean_switches.py, ...) into $EMU_SCRATCH/row28/sim (EMU_SCRATCH the session
working copy, required); out/discriminate-v1/freeze.json records the commit and each SHA-256; every launch re-hashes
and stops on a change; every job asserts world, clean_switches and workarounds came from the copy. Nothing in the copy is edited: the
hooks below (pool control, the planted switch) are installed in the job's own process, as the evaluator installs its
workarounds.

WORLDS. A world is (configuration, theta). Configurations: the 8 of run 4, c<item><lesson><chunks>, 1 = switch applied
(clean_switches.install on the copy's freshly imported world module, after OVERRIDE). theta: (i) the centre, run 4's
C2 (OVERRIDE = emulator_v2.R5 only), and (ii) run 4's surviving region, its 4 step-6 worlds per configuration
(out/v4/worlds.json: farthest-point picks among each configuration's NROY sample), OVERRIDE = R5 plus the world's 26
values. N_LEARNERS 400 (the evaluator's). Spent development seeds only (0-31 less 12), asserted in every job.

THE DESIGN ENGINE (one job = configuration, theta, seed; every design runs on branches of one warm world).
  Warm-up: W.build(seed), W.school_day to year 2 school day 181 (just after the summer break: components 0-4 taught,
  anchors cold). Targets: maths components 5 and 6 (ahead of the curriculum, as the evaluator's older start); anchors:
  the taught maths components 0-4 (world.py's M is uniform within a domain, so each is an anchor of each target);
  composite practice on the taught hyperedges (0,1), (1,2,3), (3,4).
  Each design runs two ARMS on branches of the warm world, sharing learners:
    noprime: a lesson on the targets (workarounds.lesson: the curriculum's attachment path) on day 181;
    prime:   n_prime attempts on each anchor (cued, logged) immediately before the same lesson.
  Then S practice sessions, the first on the lesson day, g school days apart (W.school_day runs the curriculum in
  between). A session: per learner, A attempts on each target from the learner's own POOL of P items (a per-learner
  random subset of the component's practice items, so practised and unpractised items are counterbalanced over
  learners), plus c composite attempts on the taught hyperedges, in one order shuffled by the harness's own stream;
  session effort drawn once (W.effort) and lowered .05 per slot, the world's quit rule after each failure (as the
  evaluator's practice). Pool control is a wrapper on the module's short_item set only for the design's own target
  attempts (it draws the same stream as short_item) and restored after each call.
  Checks: at the end of the last session (end) and after L more school days of the curriculum (lag): the evaluator's
  40-item check on the targets (workarounds.test_score_items, form 9101); at lag also PROBES, attempt(learn=False,
  log=False, support NONE) on every pool item and on up to P unpractised items of each target (item memory enters
  the response logit only through attempt; test_score has no item term).
  DESIGN SPACE (7 parameters): P pool size 1-8; A attempts per target per session 2-16; S sessions 1-4; g school days
  between sessions 0-10; n_prime attempts per anchor 0-6; c composite attempts per session 0-12; L lag in school days
  0-20 (at most 20, so the curriculum never reaches the targets before the probe).

CANDIDATE STATISTICS (fixed here; arm noprime unless stated; mean over learners unless stated):
  S1 old_new    probe accuracy on practised items minus unpractised items at lag (per learner, then mean)   [P1, #29]
  S2 rep_first  practice accuracy on a target item already met in the same session minus a first meeting, matched
                by slot (per slot difference, weighted by the smaller count)                                 [T1, #31]
  S3 prime_end  check at end, prime minus noprime (per learner)
  S4 prime_lag  check at lag, prime minus noprime
  S5 prime_ret  (check at lag - check at end), prime minus noprime: retention by anchoring
  S6 check_lag  check at lag
  S7 prac_acc   practice accuracy on the targets
  S8 check_sd   between-learner SD of the check at end
  S9 comp_fast  share of composite design attempts (not a guess, no help) faster than the arm's median such short
                attempt                                                                                      (chunk route)
  S10 comp_acc  composite design-attempt accuracy
  S11 comp_rt   median composite RT over median short RT (design attempts, not a guess, no help)
  Observational, from the warm-up log (the ordinary curriculum, year 1 to day 181, maths; one value per job, reported
  as design "obs"):
  O1 t2b        row 35's item-teaching-value statistic in raw form: c = r_next - mean r of the next row's item, on
                pairs (item j, the learner's next row on the same component, a different item); per item j the mean c
                in each half of the learners (a fixed random split); T2b = Pearson correlation of the halves' item
                means over items with >= 30 follow-ups in each half (PREREG check 2, without a fitted residual model:
                the simulator's own item means stand in for the readout model)
  O2 cur_fast   as S9 on the curriculum's maths rows in the last 45 school days of the warm-up
  O3 cur_rt     as S11 there
  O4 cur_rep    accuracy on a maths row whose item the learner already met that day minus the other rows
  A guess, help and route are read from the world's log; a real analysis would filter rapid guesses by time.

DISCRIMINATION SCORE (per switch j, design d, statistic s). Centre runs: 3 seeds per configuration. Region runs: the
4 worlds of each configuration, one seed each in the search, two in confirmation. Pairs: the 4 pairs of configurations
that differ only in switch j.
  D_c   = mean over j's on-configurations minus off-configurations of the centre seed means; SE_c from the pooled
          within-configuration seed SD (df 16): z_seed = D_c / SE_c.
  D_r   = the same over the region (configuration means of its world values); sd_r = pooled within-configuration SD of
          the world values (worlds and seeds together: the spread the varied constants produce); r_world = D_r / sd_r.
  DISCRIMINATING when |z_seed| >= 4, |r_world| >= 2, sign(D_c) = sign(D_r), and every one of the 4 pairs has the same
          sign in the region. HOLDS ACROSS THE SURVIVING REGION when, in addition, in every pair the on- and
          off-configuration's world values do not overlap (all 4 of one beyond all 4 of the other, in the sign's
          direction). The threshold 4 (not 2) is for the multiplicity of designs x statistics x switches searched.
  Rank: by |r_world| among the discriminating, then |z_seed|. SPECIFIC to j when the same (d, s) has |r_world| < 1
  for both other switches. Per-pair differences are reported (an interaction shows as pairs of different size).
  Direction is reported as on-minus-off (switch applied, mechanism removed, minus the current model) and compared
  with the sign the mechanism predicts (stated beside each statistic in the report: S1, S2 positive with item memory,
  so on-minus-off negative for no_item_memory; S3, S4 positive with attachment, so negative for
  no_lesson_attachment; S9 positive with chunks, so negative for no_chunks; S11 below 1 with chunks, so positive).
  A discriminating result whose sign contradicts the mechanism's prediction is reported as SIGN CONTRADICTS, not used.
  Learners needed: for the top (d, s) per switch, the per-learner SD of s (sd_l) and n = (3 sd_l / |D_r|)^2, the
  learners a real study needs for the two configurations' predicted values to sit 3 SE apart (indicative only).

SEARCH (gradient-free, modest; Myung, Cavagnaro & Pitt 2013 in spirit, no utility model).
  Harness draws (item pools, slot order) come from streams of their own, seeded by the world seed and the design.
  Stage 1: a maximin Latin hypercube of 32 designs over the 7 parameters (rng 20261116, integer-rounded) plus three
    hand designs: H1 the same item versus a new item (#29: P 5, A 5, S 1, g 0, n_prime 0, c 0, L 1); H2 prerequisite
    review before the lesson (P 8, A 4, S 1, g 0, n_prime 4, c 0, L 10); H3 composite-heavy practice (P 8, A 4, S 3,
    g 2, n_prime 0, c 12, L 5). Runs: 8 configurations x (3 centre seeds 0, 1, 2 + 4 worlds x their run-4 first
    seed) = 56 jobs.
  Stage 2 (refinement): for each switch, its two best designs by the rank above (or by |r_world| if none is
    discriminating), and every coordinate neighbour of each (one step up and down per parameter, steps P 2, A 4,
    S 1, g 3, n_prime 2, c 4, L 6, clipped), deduplicated against stages 1-2, at most 40 designs; the same 56 jobs'
    worlds and seeds.
  Stage 3 (confirmation, the only stage verdicts are read from): per switch, the three best designs of stages 1-2 by
    the rank above (any statistic), plus H1-H3, run on FRESH seeds: centre seeds 3, 4, 5 and per world two spent
    seeds not used for it before (rng 3000). Selection in stages 1-2 inflates their scores (winner's curse); stage 3
    re-estimates on independent draws.
  Budget: at most 2 workers at nice 10 (the machine budget is shared), one thread each; `check` times one job of 35
    designs at c000 seed 0; if a stage-1 job would exceed 600 s, the LHS shrinks to the largest of 32, 24, 16 that
    fits, and the README says so. Jobs are resumable; raw records go to $EMU_SCRATCH/row28/runs and are deleted after the
    aggregate is written.

DETECTION FLOOR (first; nothing real is read unless it passes). A PLANTED SWITCH with a design-dependent effect,
installed in the job's process (no file edited): during the design's own target practice only, an attempt on a target
whose last practice was >= 7 calendar days earlier gains 3 x its own learning gain more (a spacing-gated learning
boost). It can act only when S >= 2 and g >= 5 school days (5 school days always span >= 7 calendar days; 4 may not).
An INERT switch: one extra draw from the world's stream at the start of each arm, no other change (decorrelates the
run from the base, as a real switch does, with no systematic effect). Runs: stage 1's designs at configuration c000
for base (the c000 stage-1 jobs themselves), plant and inert, each at 3 centre seeds and the 4 c000 worlds; scored
with the same rule, with one pair (base, plant) or (base, inert). FLOOR PASS when:
  FL1 the plant is DISCRIMINATING through at least one (design, statistic);
  FL2 every (design, statistic) naming the plant has S >= 2 and g >= 5, and its best one is on a check or practice
      statistic (S6 or S7) with the sign of the boost (positive);
  FL3 the inert switch is named by no (design, statistic) (zero false separations over the whole stage-1 grid).
FLOOR FAIL means NOT READ: no real score is printed or committed.
AMENDMENT 2 (16 Nov, after stage 1 was scored and stage 2 had started; its few records were deleted unread). The
stage-2 cap of 40 designs was filled in switch order, so the 28 neighbours of no_item_memory's two designs and 12 of
no_lesson_attachment's took every place and no_chunks got none. Changed: the cap is filled round-robin over the three
switches (13-14 each). The neighbours, the rank and the stages are unchanged.
AMENDMENT 1 (16 Nov, after the floor's first run FAILED on FL1, before any real score was read: the stage-1 jobs of the
other 7 configurations were running, none was scored). FL3 passed (inert: no false separation in 360 cells, largest
|z_seed| 2.7, largest |r_world| 1.6), FL1 failed: the plant was never named. Its effect was too small to be seen at
all, not missed by the search: 3 x a practice attempt's own gain is about +.02 to +.05 on the check, against a spread
over the four c000 worlds of about .03 to .04 (|r_world| at most .94). That is a plant smaller than the instrument's
stated resolution, so the floor tested nothing. Changed, the plant only: a qualifying attempt (same rule: design target
practice, last practice >= 7 calendar days before) moves the learner's component 10% of the way to its limit
(theta += .10 (limit - theta)), a boost of the size a separating mechanism must have. The rules FL1-FL3, the threshold
and the inert switch are unchanged; the first run is kept as out/discriminate-v1/floor-first-run-failed.json.

ROW 37 (the step-6 sign classifier). Run 4's classifier calls a configuration's sign clear at |mean| >= 2 SE, and a
null comparison "DEPENDS ON THE WORLD" 13% of the time over 8 configurations (FL7, 200 draws). Pre-registered fix:
clear at |mean| >= 3 SE (about a Bonferroni over 8 configurations), as emulator_v4.per_config_sign(k=3), the rule for
the next ensemble run (emulator_v4.SIGN_K_NEXT; run 4's own rule, k = 2, is unchanged and is still the default). Checked
on run 4's FL7 draws (8 configurations x 4 worlds x 2 seeds; world SD .1, seed SD .3 of the effect), 1,000 null draws
and 200 of each planted comparison: PASS when the null's false DEPENDS rate is <= .05, the planted sign flip is named
no_lesson_attachment in >= 95% of draws, and the planted positive reads ROBUST (+) in >= 95%. If 3 SE fails, the
fallback (fixed here) is the t quantile with n - 1 df at 1 - .05 / 16, reported beside it.

VERDICT STRINGS (fixed here): "FLOOR PASS" | "FLOOR FAIL: NOT READ"; per switch "SEPARATED: <design> / <statistic>
(holds across the surviving region)" | "SEPARATED AT THE CENTRE AND ON AVERAGE OVER THE REGION, NOT IN EVERY WORLD:
<design> / <statistic>" | "NOT SEPARATED BY ANY DESIGN SEARCHED"; row 37 "CLASSIFIER FIX PASS (k = 3)" | "CLASSIFIER FIX
FAIL". Every reading carries "SIMULATOR ONLY, DEVELOPMENT EVIDENCE".

ROW 39 (16 Nov, after every result above was read; process tooling, no number changes). The frozen copy, the hash
check, the job runner and the record store are now lab/clone_lab.py's. `freeze` is Lab.freeze of the same file list
into $EMU_SCRATCH/row28/lab (head/ and edit/ identical: nothing is edited; jobs run on edit/), and still writes
out/discriminate-v1/freeze.json. A world (configuration, theta) is a clone_lab spec named after its point
({"override": [R5, theta...], "switch": [...]}); the measurement (variant, the stage's designs) is a custom readout,
discriminate_v1:lab_readout, so a record is reused or scored only against the designs and world it was made with.
`run` is Lab.run (resumable, nice 10, --workers, default 2, --hours as the deadline); `score`, `floor` and `report`
read the records in the old per-file order. Every committed output that the moved script recomputed came out bit for
bit except the fields that record a path, a commit or a time (lab/out/row39-repro.json).

    EMU_SCRATCH=<scratch> python3 discriminate_v1.py freeze | check | plan1 | run <stage> [--hours=h] [--floor-first] |
        floor | score <stage> | plan2 | plan3 | report | classifier      [--workers=n] [--out=<dir>] [--commit=<rev>]
    python3 discriminate_v1.py job <stage> <variant> <point> <seed> [--dry]
Stages: 1, 2, 3, and f (the floor's plant and inert jobs). Reads no corpus and nothing unpublished;
is not touched.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import ast  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from itertools import product  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
WMREL = layout.MODEL_REL
BRANCH = layout.history('an earlier branch')
OUT = HERE / "out" / "discriminate-v1"
if not os.environ.get("EMU_SCRATCH") and len(sys.argv) > 1 and sys.argv[1] not in ("classifier",):
    raise SystemExit("set EMU_SCRATCH to this session's scratch directory (bug 3; the copy and records go to row28/)")
SCR = Path(os.environ.get("EMU_SCRATCH", ".")) / "row28"
OPTS = {a.split("=")[0][2:]: (a.split("=", 1)[1] if "=" in a else "1") for a in sys.argv if a.startswith("--")}
sys.argv = [a for a in sys.argv if not a.startswith("--")]
if OPTS.get("out"):  # reproduction or a dry rehearsal: outputs (and the design and score files read back) elsewhere
    OUT = Path(OPTS["out"]).resolve()
LAB = SCR / "lab"  # clone_lab: head/ and edit/ (identical: nothing is edited), lab.json, runs/
WORKERS = int(OPTS.get("workers", 2))
N_L = 400
SPENT = sorted(set(range(32)) - {12})
R5 = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8E2_PSI=0.0,V8F_CA=0.30"  # emulator_v2.R5
SW = ["no_item_memory", "no_lesson_attachment", "no_chunks"]  # clean_switches order = configuration bit order
CONFIGS = ["c" + "".join(map(str, b)) for b in product((0, 1), repeat=3)]
START_DAY, TARGETS, ANCHORS, HEDGES = 181, (5, 6), (0, 1, 2, 3, 4), (0, 1, 2)  # hyperedge indices (0,1),(1,2,3),(3,4)
FORM = 9101
CENTRE_SEEDS = {"1": [0, 1, 2], "2": [0, 1, 2], "f": [0, 1, 2], "3": [3, 4, 5]}
PARAMS = [("P", 1, 8, 2), ("A", 2, 16, 4), ("S", 1, 4, 1), ("g", 0, 10, 3), ("n_prime", 0, 6, 2), ("c", 0, 12, 4),
          ("L", 0, 20, 6)]
HAND = {"H1": dict(P=5, A=5, S=1, g=0, n_prime=0, c=0, L=1), "H2": dict(P=8, A=4, S=1, g=0, n_prime=4, c=0, L=10),
        "H3": dict(P=8, A=4, S=3, g=2, n_prime=0, c=12, L=5)}
STATS = ["S1_old_new", "S2_rep_first", "S3_prime_end", "S4_prime_lag", "S5_prime_ret", "S6_check_lag", "S7_prac_acc",
         "S8_check_sd", "S9_comp_fast", "S10_comp_acc", "S11_comp_rt"]
OBS = ["O1_t2b", "O2_cur_fast", "O3_cur_rt", "O4_cur_rep"]
# the sign each mechanism predicts for on-minus-off (switch applied minus current model); None: no stated prediction
PREDICTED = {("no_item_memory", "S1_old_new"): -1, ("no_item_memory", "S2_rep_first"): -1,
             ("no_item_memory", "O4_cur_rep"): -1,
             ("no_lesson_attachment", "S3_prime_end"): -1, ("no_lesson_attachment", "S4_prime_lag"): -1,
             ("no_chunks", "S9_comp_fast"): -1, ("no_chunks", "O2_cur_fast"): -1,
             ("no_chunks", "S11_comp_rt"): 1, ("no_chunks", "O3_cur_rt"): 1}
Z_SEED, R_WORLD = 4.0, 2.0
PLANT_PULL, PLANT_GAP = 0.10, 7  # Amendment 1 (the first run's plant: 3 x the attempt's own gain)
PER_LEARNER = ("S1_old_new", "S3_prime_end", "S4_prime_lag", "S6_check_lag", "S7_prac_acc")


def _v4():
    os.environ.setdefault("EMU_SCRATCH", str(SCR.parent))  # emulator.py requires it (bug 3); nothing of run 4 is written
    sys.path.insert(0, str(HERE))
    import emulator_v4 as V4
    sys.path.remove(str(HERE))
    return V4


def files():
    return list(_v4().FILES)


def _cl():
    sys.path.insert(0, str(WM))
    try:
        from lab import clone_lab as CL
    finally:
        sys.path.remove(str(WM))
    return CL


def lab():
    return _cl().Lab(LAB)


# ------------------------------------------------------------------------------------------------ frozen copy (clone_lab)
def freeze():
    """clone_lab.Lab.freeze of run 4's file list at the branch head; freeze.json keeps its old layout for the record."""
    L = lab()
    commit = L.freeze(commit=OPTS.get("commit", BRANCH), files=files())
    m = L.meta
    rec = {"branch": BRANCH, "commit": commit, "sim": str(L.dir / "edit"), "files": m["hashes"]["edit"]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "freeze.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"froze {len(rec['files'])} files at {commit} into {L.dir}")


def check_hashes():
    lab().check_hashes()


# ------------------------------------------------------------------------------------------------ designs
def v4_worlds():
    return json.loads((HERE / "out" / "v4" / "worlds.json").read_text())["worlds"]


def lhs_designs(n, seed=20261116, tries=400):
    rng = np.random.default_rng(seed)
    best, bd = None, -1
    for _ in range(tries):
        u = (np.argsort(rng.random((len(PARAMS), n)), 1).T + rng.random((n, len(PARAMS)))) / n
        d = min(np.linalg.norm(u[i] - u[j]) for i in range(n) for j in range(i))
        if d > bd:
            best, bd = u, d
    out = {}
    for i, row in enumerate(best):
        out[f"L{i:02d}"] = {p: int(round(lo + x * (hi - lo))) for (p, lo, hi, _), x in zip(PARAMS, row)}
    return out


def designs(stage):
    return json.loads((OUT / f"designs-{stage}.json").read_text())["designs"]


def points(stage):
    """(variant, point, seed) of every job in a stage. Points: z<cfg> centre, w<cfg>-<i> a run-4 world."""
    W4 = v4_worlds()
    jobs = []
    if stage == "f":
        for var in ("plant", "inert"):
            jobs += [(var, "zc000", s) for s in CENTRE_SEEDS["f"]]
            jobs += [(var, k, W4[k]["seeds"][0]) for k in sorted(W4) if W4[k]["config"] == "c000"]
        return jobs
    for c in CONFIGS:
        jobs += [("base", f"z{c}", s) for s in CENTRE_SEEDS[stage]]
        for k in sorted(W4):
            if W4[k]["config"] != c:
                continue
            if stage in ("1", "2"):
                jobs.append(("base", k, W4[k]["seeds"][0]))
            else:
                rng = np.random.default_rng(3000 + sorted(W4).index(k))
                fresh = rng.choice([s for s in SPENT if s != W4[k]["seeds"][0]], 2, replace=False)
                jobs += [("base", k, int(s)) for s in fresh]
    return jobs


def point_info(point):
    if point.startswith("z"):
        return point[1:], None
    w = v4_worlds()[point]
    return w["config"], w["values"]


def world_spec(point):
    """A point (configuration, theta) as a clone_lab spec: OVERRIDE = R5 plus the world's values, and the switches
    applied (in clean_switches order, after the override, as before)."""
    cfg, values = point_info(point)
    return {"override": [R5] + ([f"{k}={v!r}" for k, v in values.items()] if values else []),
            "switch": [name for name, b in zip(SW, cfg[1:]) if b == "1"]}


def readout(stage, variant, prefix="disc"):
    """The measurement: every design of the stage (the floor's runs use stage 1's) under the variant's in-process hook.
    The designs travel in the readout, so a record is reused or read only against the designs it was made with."""
    return _cl().Readout.custom("discriminate_v1:lab_readout",
                                {"variant": variant, "designs": designs(stage if stage != "f" else "1")},
                                name=f"{prefix}-{stage}-{variant}")


# ------------------------------------------------------------------------------------------------ one job
def _world(spec, variant, root):
    """In a clone_lab job process (already pointed at `root`): OVERRIDE, a fresh world module, the switches."""
    os.environ["OVERRIDE"] = ",".join(spec["override"])
    values = {k: ast.literal_eval(v) for k, v in (o.split("=", 1) for o in spec["override"][1:])}
    import world as W
    import clean_switches as CS
    import workarounds as WA
    for m in (W, CS, WA):
        assert Path(m.__file__).resolve().is_relative_to(root), m.__file__
    for k, v in (values or {}).items():
        assert getattr(W, k) == v, f"{k} did not take"
    assert list(CS.SWITCHES) == SW, "switch list changed"
    sw_consts = {c for s in CS.SWITCHES.values() for c in s["set"]}
    assert not sw_consts & set(values or {}), "a varied constant is a switch constant"
    assert [n for n in SW if n in spec["switch"]] == spec["switch"], spec["switch"]
    for name in spec["switch"]:
        CS.install(name, W)
    W.N_LEARNERS = N_L
    plant = {"on": False}
    if variant == "plant":
        inner = W.attempt

        def attempt(w, idx, d, k_short, e_comp, *a, **k):
            ks = np.asarray(k_short)
            if not plant["on"] or not k.get("learn", True) or (ks < 0).any():
                return inner(w, idx, d, k_short, e_comp, *a, **k)
            lp = w.last_prac[idx, ks]
            q = (lp >= 0) & (W.calendar(w.day) - lp >= PLANT_GAP)
            y = inner(w, idx, d, k_short, e_comp, *a, **k)
            iq, kq = idx[q], ks[q]
            w.theta[iq, kq] += PLANT_PULL * (w.limit()[iq, kq] - w.theta[iq, kq])  # Amendment 1
            return y
        W.attempt = attempt
    return W, WA, plant


class Pool:
    """Per-learner item pools for the design's target attempts: short_item replaced only inside `use`."""

    def __init__(self, W, w, hr, P):
        self.W, self.P, self.items, self.n_new = W, P, {}, {}
        n = W.N_LEARNERS
        for k in TARGETS:
            kk = W.comp(W.MATHS, k)
            avail = w.practice_items[kk, :w.practice_n[kk]]
            perm = np.argsort(hr.random((n, len(avail))), 1)
            self.items[kk] = avail[perm]
            self.n_new[kk] = int(min(P, len(avail) - P))
            assert P < len(avail), (P, len(avail))

    def use(self, kk, idx):
        W, orig = self.W, self.W.short_item
        pool = self.items[kk][idx, :self.P]

        def short_item(w, k):
            j = (w.rng.random(len(k)) * self.P).astype(int)
            return pool[np.arange(len(k)), j]
        W.short_item = short_item
        return orig

    def restore(self, orig):
        self.W.short_item = orig


def warm(W, seed):
    w = W.build(seed)
    while w.day < START_DAY:
        W.school_day(w)
    return w


def _log_tail(b, n0):
    keys = ("learner", "item", "comp", "hyper", "correct", "rt", "help", "guess", "day")
    return {k: np.concatenate(b.log[k][n0:]) if len(b.log[k]) > n0 else np.array([]) for k in keys}


def observational(W, w):
    """O1-O4 from the warm-up log (maths rows)."""
    lg = _log_tail(w, 0)
    dom = lg["comp"] // W.PER_DOMAIN
    m = (lg["comp"] >= 0) & (dom == W.MATHS)
    out = {}
    L_, C_, I_, Y_, D_ = (lg[k][m].astype(np.int64) for k in ("learner", "comp", "item", "correct", "day"))
    order = np.argsort(L_ * 1000 + C_, kind="stable")
    L_, C_, I_, Y_, D_ = L_[order], C_[order], I_[order], Y_[order], D_[order]
    same = (L_[1:] == L_[:-1]) & (C_[1:] == C_[:-1]) & (I_[1:] != I_[:-1])
    j, nx, rn, ln = I_[:-1][same], I_[1:][same], Y_[1:][same].astype(float), L_[1:][same]
    nitem = int(I_.max()) + 1
    item_mean = np.bincount(I_, Y_, nitem) / np.maximum(np.bincount(I_, minlength=nitem), 1)
    cres = rn - item_mean[nx]
    half = np.random.default_rng(0).random(W.N_LEARNERS) < .5
    hs = half[ln]
    m1, m2 = [], []
    for h in (True, False):
        s = hs == h
        cnt = np.bincount(j[s], minlength=nitem)
        mean = np.bincount(j[s], cres[s], nitem) / np.maximum(cnt, 1)
        (m1 if h else m2).append((cnt, mean))
    (c1, a1), (c2, a2) = m1[0], m2[0]
    q = (c1 >= 30) & (c2 >= 30)
    out["O1_t2b"] = float(np.corrcoef(a1[q], a2[q])[0, 1]) if q.sum() >= 20 else None
    out["O1_n_items"] = int(q.sum())
    # O4: same-day repeats of an item
    o2 = np.lexsort((D_, I_, L_))
    l2, i2, d2, y2 = L_[o2], I_[o2], D_[o2], Y_[o2]
    rep = np.zeros(len(l2), bool)
    rep[1:] = (l2[1:] == l2[:-1]) & (i2[1:] == i2[:-1]) & (d2[1:] == d2[:-1])
    out["O4_cur_rep"] = float(y2[rep].mean() - y2[~rep].mean()) if rep.any() else None
    # O2, O3: the last 45 school days
    late = lg["day"] >= START_DAY - 45
    clean = late & (lg["help"] == 0) & ~lg["guess"].astype(bool)
    short = clean & m
    compo = clean & (lg["comp"] < 0) & (lg["hyper"] >= 0)
    if compo.sum() >= 30 and short.sum() >= 30:
        med = np.median(lg["rt"][short])
        out["O2_cur_fast"] = float((lg["rt"][compo] < med).mean())
        out["O3_cur_rt"] = float(np.median(lg["rt"][compo]) / med)
    else:
        out["O2_cur_fast"] = out["O3_cur_rt"] = None
    return out


def run_arm(W, WA, w, d, prime, hr, plant, variant):
    n = W.N_LEARNERS
    every = np.arange(n)
    b = W.branch(w)
    if variant == "inert":
        b.rng.random(1)
    hi = max(TARGETS)
    tg = [W.comp(W.MATHS, k) for k in TARGETS]
    if prime and d["n_prime"]:
        tau = W.effort(b, every, W.MATHS)
        for r in range(d["n_prime"]):
            for a in ANCHORS:
                W.attempt(b, every, W.MATHS, np.full(n, W.comp(W.MATHS, a)), np.full(n, -1), tau=tau,
                          cued=np.ones(n, bool), sel_hi=hi, log=True)
    WA.lesson(W, b, every, tg)
    pool = Pool(W, b, np.random.default_rng([int(b.seed), 4402]), d["P"])
    att = {k: np.zeros(n) for k in ("n", "y")}
    rows = {k: [] for k in ("slot", "rep", "y", "kind", "rt", "clean")}
    for s in range(d["S"]):
        if s:
            for _ in range(d["g"]):
                W.school_day(b)
        tau = W.effort(b, every, W.MATHS)
        stopped = np.zeros(n, bool)
        seen = {kk: np.zeros((n, d["P"]), bool) for kk in tg}
        seq = [("t", kk) for _ in range(d["A"]) for kk in tg] + [("c", e) for e in range(d["c"])]
        seq = [seq[i] for i in hr.permutation(len(seq))]
        for slot, (kind, x) in enumerate(seq):
            idx = np.flatnonzero(~stopped)
            if not len(idx):
                break
            if kind == "t":
                orig = pool.use(x, idx)
                plant["on"] = True
                try:
                    y = W.attempt(b, idx, W.MATHS, np.full(len(idx), x), np.full(len(idx), -1), tau=tau[idx] - .05 * slot,
                                  cued=np.ones(len(idx), bool), sel_hi=hi, log=True)
                finally:
                    plant["on"] = False
                    pool.restore(orig)
                item = b.log["item"][-1].astype(int)
                pos = np.argmax(pool.items[x][idx, :d["P"]] == item[:, None], 1)
                rep = seen[x][idx, pos].copy()
                seen[x][idx, pos] = True
                att["n"][idx] += 1
                att["y"][idx] += y
            else:
                e = HEDGES[x % len(HEDGES)]
                y = W.attempt(b, idx, W.MATHS, np.full(len(idx), -1), np.full(len(idx), e), tau=tau[idx] - .05 * slot,
                              sel_hi=hi, log=True)
                rep = np.zeros(len(idx), bool)
            cl = (b.log["help"][-1] == 0) & ~b.log["guess"][-1].astype(bool)
            for k_, v in (("slot", np.full(len(idx), slot)), ("rep", rep), ("y", y), ("kind", np.full(len(idx), kind == "t")),
                          ("rt", b.log["rt"][-1]), ("clean", cl)):
                rows[k_].append(np.asarray(v))
            failed = idx[~y]
            if len(failed):
                stopped[failed[b.rng.random(len(failed)) < W.quit_chance(b, failed, W.MATHS)]] = True
    rows = {k: np.concatenate(v) if v else np.array([]) for k, v in rows.items()}
    end = WA.test_score_items(W, W.branch(b), W.MATHS, tg, n_items=40, form=FORM)
    c = W.branch(b)
    for _ in range(d["L"]):
        W.school_day(c)
    lag = WA.test_score_items(W, W.branch(c), W.MATHS, tg, n_items=40, form=FORM)
    old, new = np.zeros(n), np.zeros(n)
    no, nn = 0, 0
    for kk in tg:
        for j in range(d["P"] + pool.n_new[kk]):
            it = pool.items[kk][:, j]
            o = W.short_item
            W.short_item = (lambda w_, k_, it=it: (w_.rng.random(len(k_)), it)[1])
            try:
                y = W.attempt(c, every, W.MATHS, np.full(n, kk), np.full(n, -1), learn=False, log=False,
                              support=np.full(n, W.NONE), cued=np.ones(n, bool), sel_hi=hi)
            finally:
                W.short_item = o
            if j < d["P"]:
                old += y
                no += 1
            else:
                new += y
                nn += 1
    return {"end": end, "lag": lag, "old": old / no, "new": (new / nn) if nn else None, "rows": rows,
            "prac": np.where(att["n"] > 0, att["y"] / np.maximum(att["n"], 1), np.nan)}


def design_stats(W, WA, w, d, hr, plant, variant):
    a0 = run_arm(W, WA, w, d, False, hr, plant, variant)
    a1 = run_arm(W, WA, w, d, True, hr, plant, variant) if d["n_prime"] else a0
    out, sdl = {}, {}

    def put(k, v):
        v = np.asarray(v, float)
        out[k] = float(np.nanmean(v)) if v.size and np.isfinite(v).any() else None
        if k in PER_LEARNER and v.size > 1:
            sdl[k] = float(np.nanstd(v, ddof=1))
    put("S1_old_new", a0["old"] - a0["new"] if a0["new"] is not None else [])
    r = a0["rows"]
    t = r["kind"].astype(bool) if r["kind"].size else np.array([], bool)
    diffs, wts = [], []
    for s in np.unique(r["slot"][t]) if t.size else []:
        m = t & (r["slot"] == s)
        a, b_ = m & r["rep"].astype(bool), m & ~r["rep"].astype(bool)
        if a.sum() >= 5 and b_.sum() >= 5:
            diffs.append(r["y"][a].mean() - r["y"][b_].mean())
            wts.append(min(a.sum(), b_.sum()))
    out["S2_rep_first"] = float(np.average(diffs, weights=wts)) if diffs else None
    put("S3_prime_end", a1["end"] - a0["end"])
    put("S4_prime_lag", a1["lag"] - a0["lag"])
    put("S5_prime_ret", (a1["lag"] - a1["end"]) - (a0["lag"] - a0["end"]))
    put("S6_check_lag", a0["lag"])
    put("S7_prac_acc", a0["prac"])
    out["S8_check_sd"] = float(np.std(a0["end"], ddof=1))
    cl = r["clean"].astype(bool) if r["clean"].size else np.array([], bool)
    cs, cc = cl & t, cl & ~t if t.size else np.array([], bool)
    if t.size and cc.sum() >= 30 and cs.sum() >= 30:
        med = np.median(r["rt"][cs])
        out["S9_comp_fast"] = float((r["rt"][cc] < med).mean())
        out["S11_comp_rt"] = float(np.median(r["rt"][cc]) / med)
    else:
        out["S9_comp_fast"] = out["S11_comp_rt"] = None
    out["S10_comp_acc"] = float(r["y"][~t].mean()) if t.size and (~t).sum() >= 30 else None
    if d["n_prime"] == 0:
        for k in ("S3_prime_end", "S4_prime_lag", "S5_prime_ret"):
            out[k] = None
            sdl.pop(k, None)
    return out, sdl


def lab_readout(root, spec, seed, params):
    """clone_lab custom readout: one job (configuration and theta = spec, variant and designs = params, one seed)."""
    W, WA, plant = _world(spec, params["variant"], root)
    w = warm(W, seed)
    rec = {"obs": observational(W, w), "designs": {}, "sd_learner": {}}
    for name, d in params["designs"].items():
        hr = np.random.default_rng([seed, 4401, int(hashlib.md5(name.encode()).hexdigest()[:8], 16)])
        rec["designs"][name], rec["sd_learner"][name] = design_stats(W, WA, w, d, hr, plant, params["variant"])
    return {"stats": rec, "digest": _cl().digest(rec)}


def stage_jobs(L, stage, variants=None, prefix="disc"):
    """clone_lab jobs for a stage's points, on edit/ (no edit: identical to head/), each point's spec bound by name."""
    jobs = []
    for v, pt, s in points(stage):
        if variants is None or v in variants:
            L.add_spec(pt, world_spec(pt))
            jobs.append(L.job(readout(stage, v, prefix), "edit", pt, s, pythonpath=[HERE]))
    return jobs


def job(stage, variant, point, seed, dry=False):
    """One job through clone_lab (resumable); --dry deletes its record unread (the timing check)."""
    seed = int(seed)
    L = lab()
    L.add_spec(point, world_spec(point))
    rd = readout(stage, variant, "dry" if dry else "disc")
    res = L.run([L.job(rd, "edit", point, seed, pythonpath=[HERE])], workers=1)
    p = L.record_path(rd, "edit", point, seed)
    r = json.loads(p.read_text()) if p.exists() else {"ok": False, "error": res["failed"]}
    print(json.dumps({k: r.get(k) for k in ("ok", "error", "seconds")}))
    if dry:
        p.unlink(missing_ok=True)
    return r


def run(stage, workers=WORKERS, hours=None):
    L = lab()
    L.check_hashes()
    jobs = stage_jobs(L, stage)
    if stage == "1" and OPTS.get("floor-first"):
        jobs.sort(key=lambda j: 0 if j["spec_name"] in ("zc000",) or j["spec_name"].startswith("wc000") else 1)
    print(f"stage {stage}: {len(jobs)} jobs ({workers} workers)", flush=True)
    res = L.run(jobs, workers=workers, deadline=time.time() + hours * 3600 if hours else None)
    print(f"stage {stage}: {res['done']} run, {res['left']} left, failed {res['failed']}", flush=True)


# ------------------------------------------------------------------------------------------------ scoring
def load(stage, variants=("base",)):
    """Finished records in the old layout ({point, seed, config, variant, designs, obs, sd_learner, seconds}), ordered
    as the old per-record files sorted by name (the order fixes every pooled sum's rounding); clone_lab's strict read
    refuses a record made under other designs, another world spec or another clone."""
    L = lab()
    recs = []
    for v, pt, s in points(stage):
        if v not in variants:
            continue
        for r in L.load(readout(stage, v), "edit", pt, [s], strict=True):
            recs.append({"ok": True, **r["stats"], "stage": stage, "variant": v, "point": pt,
                         "config": point_info(pt)[0], "seed": s, "seconds": r["seconds"]})
    recs.sort(key=lambda r: f"{r['variant']}-{r['point']}-s{r['seed']}.json")
    return recs


def table(recs, key):
    """{(config label, point kind, point, seed): {design: {stat: value}}} with the observational stats as design obs."""
    out = {}
    for r in recs:
        lab = r[key]
        out.setdefault(lab, []).append((r["point"], r["seed"], {**r["designs"], "obs": r["obs"]}))
    return out


def score_pairs(groups, pairs, dnames, stats):
    """groups: {label: [(point, seed, {design: {stat: v}})]}; pairs: [(off label, on label)].
    Returns {(design, stat): score dict}."""
    res = {}
    for dn in dnames:
        for s in stats:
            def vals(lab, centre):
                v = {}
                for pt, sd, rec in groups[lab]:
                    if pt.startswith("z") == centre:
                        x = (rec.get(dn) or {}).get(s)
                        if x is not None and np.isfinite(x):
                            v.setdefault(pt, []).append(x)
                return v
            labs = sorted({lab for pr in pairs for lab in pr})
            cen = {lab: [x for xs in vals(lab, True).values() for x in xs] for lab in labs}
            reg = {lab: {pt: float(np.mean(xs)) for pt, xs in vals(lab, False).items()} for lab in labs}
            regraw = {lab: vals(lab, False) for lab in labs}
            if any(len(cen[lab]) < 2 or len(reg[lab]) < 2 for lab in labs):
                continue
            on = [p[1] for p in pairs]
            off = [p[0] for p in pairs]
            dc = np.mean([np.mean(cen[lab]) for lab in on]) - np.mean([np.mean(cen[lab]) for lab in off])
            sdw = math.sqrt(sum(np.var(cen[lab], ddof=1) * (len(cen[lab]) - 1) for lab in labs)
                            / sum(len(cen[lab]) - 1 for lab in labs))
            nc = np.mean([len(cen[lab]) for lab in labs])
            se_c = sdw * math.sqrt(1 / (len(on) * nc) + 1 / (len(off) * nc))
            # region spread: world values (one seed each, or two-seed means) pooled within configuration; plus the
            # within-world seed SD where a world has two seeds (reported)
            rv = {lab: np.array(list(reg[lab].values())) for lab in labs}
            dr = np.mean([rv[lab].mean() for lab in on]) - np.mean([rv[lab].mean() for lab in off])
            sdr = math.sqrt(sum(np.var(rv[lab], ddof=1) * (len(rv[lab]) - 1) for lab in labs)
                            / sum(len(rv[lab]) - 1 for lab in labs))
            within = [np.var(xs, ddof=1) for lab in labs for xs in regraw[lab].values() if len(xs) >= 2]
            pr = []
            for a, b in pairs:
                diff = rv[b].mean() - rv[a].mean()
                disjoint = bool(rv[b].min() > rv[a].max()) if dr > 0 else bool(rv[b].max() < rv[a].min())
                pr.append({"pair": [a, b], "diff": float(diff), "disjoint": disjoint})
            z = dc / se_c if se_c > 0 else (0.0 if dc == 0 else math.copysign(1e9, dc))
            r = dr / sdr if sdr > 0 else (0.0 if dr == 0 else math.copysign(1e9, dr))
            same = all(np.sign(p["diff"]) == np.sign(dr) and p["diff"] != 0 for p in pr)
            disc = abs(z) >= Z_SEED and abs(r) >= R_WORLD and np.sign(dc) == np.sign(dr) and same
            res[(dn, s)] = {"d_centre": float(dc), "se_centre": float(se_c), "z_seed": float(z), "d_region": float(dr),
                            "sd_region": float(sdr), "r_world": float(r),
                            "seed_sd_within_world": float(math.sqrt(np.mean(within))) if within else None,
                            "pairs": pr, "same_sign_all_pairs": bool(same), "discriminating": bool(disc),
                            "holds_across_region": bool(disc and all(p["disjoint"] for p in pr))}
    return res


def switch_pairs(j):
    return [(c, c[:1 + j] + "1" + c[2 + j:]) for c in CONFIGS if c[1 + j] == "0"]


def score(stage, write=True):
    recs = load(stage)
    groups = table(recs, "config")
    dn = list(designs(stage)) + ["obs"]
    res = {}
    for j, name in enumerate(SW):
        sc = score_pairs(groups, switch_pairs(j), dn, STATS + OBS)
        res[name] = {f"{d}|{s}": v for (d, s), v in sc.items()}
    sdl = {}
    for r in recs:
        for d, v in r["sd_learner"].items():
            for s, x in v.items():
                sdl.setdefault(f"{d}|{s}", []).append(x)
    out = {"stage": stage, "jobs": len(recs), "scores": res,
           "sd_learner": {k: float(np.mean(v)) for k, v in sdl.items()},
           "seconds_median": float(np.median([r["seconds"] for r in recs])) if recs else None}
    if write:
        (OUT / f"scores-{stage}.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    return out


def ranked(sc_switch, designs_ok=None):
    items = [(k, v) for k, v in sc_switch.items() if designs_ok is None or k.split("|")[0] in designs_ok]
    disc = sorted([x for x in items if x[1]["discriminating"]],
                  key=lambda x: (-abs(x[1]["r_world"]), -abs(x[1]["z_seed"])))
    rest = sorted([x for x in items if not x[1]["discriminating"]], key=lambda x: -abs(x[1]["r_world"]))
    return disc, rest


# ------------------------------------------------------------------------------------------------ plans
def plan1():
    ds = {**lhs_designs(int(OPTS.get("lhs", 32))), **HAND}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "designs-1.json").write_text(json.dumps({"rule": "docstring SEARCH, stage 1", "designs": ds}, indent=1) + "\n")
    print(f"{len(ds)} stage-1 designs")


def _best_designs(scores, n):
    best = []
    for d, _ in sum(ranked(scores), [])[:200]:
        d0 = d.split("|")[0]
        if d0 != "obs" and d0 not in best:
            best.append(d0)
        if len(best) == n:
            break
    return best


def plan2():
    s1 = json.loads((OUT / "scores-1.json").read_text())["scores"]
    ds1 = designs("1")
    seen = {tuple(sorted(v.items())) for v in ds1.values()}
    cand = {}
    for name in SW:
        lst = cand.setdefault(name, [])
        for b in _best_designs(s1[name], 2):
            base = ds1[b]
            for p, lo, hi, step in PARAMS:
                for sgn in (-1, 1):
                    v = dict(base)
                    v[p] = int(min(hi, max(lo, v[p] + sgn * step)))
                    key = tuple(sorted(v.items()))
                    if key in seen:
                        continue
                    seen.add(key)
                    lst.append((b, v))
    new = {}  # Amendment 2: the cap of 40 is filled round-robin over the switches, not in switch order
    while len(new) < 40 and any(cand.values()):
        for name in SW:
            if cand[name] and len(new) < 40:
                b, v = cand[name].pop(0)
                new[f"R{len(new):02d}_{b}"] = v
    (OUT / "designs-2.json").write_text(json.dumps({"rule": "docstring SEARCH, stage 2", "designs": new}, indent=1) + "\n")
    print(f"{len(new)} stage-2 designs")


def plan3():
    s1 = json.loads((OUT / "scores-1.json").read_text())["scores"]
    s2 = json.loads((OUT / "scores-2.json").read_text())["scores"]
    allds = {**designs("1"), **designs("2")}
    chosen = {}
    for name in SW:
        merged = {**s1[name], **{k: v for k, v in s2[name].items() if not k.startswith("obs|")}}
        for b in _best_designs(merged, 3):
            chosen[b] = allds[b]
    chosen.update(HAND)
    (OUT / "designs-3.json").write_text(json.dumps({"rule": "docstring SEARCH, stage 3", "designs": chosen}, indent=1) + "\n")
    print(f"{len(chosen)} stage-3 designs: {sorted(chosen)}")


# ------------------------------------------------------------------------------------------------ floor
def floor():
    recs = load("1", ("base",)) + load("f", ("plant", "inert"))
    recs = [r for r in recs if r["config"] == "c000"]
    groups = table(recs, "variant")
    dn = list(designs("1"))
    ds = designs("1")
    sp = score_pairs(groups, [("base", "plant")], dn, STATS)
    si = score_pairs(groups, [("base", "inert")], dn, STATS)
    named = [(k, v) for k, v in sp.items() if v["discriminating"]]
    named.sort(key=lambda x: (-abs(x[1]["r_world"]), -abs(x[1]["z_seed"])))
    fl1 = bool(named)
    gated = [ds[d]["S"] >= 2 and ds[d]["g"] >= 5 for (d, s), _ in named]
    best = named[0] if named else None
    fl2 = bool(named) and all(gated) and best[0][1] in ("S6_check_lag", "S7_prac_acc") and best[1]["d_centre"] > 0
    false_inert = [f"{d}|{s}" for (d, s), v in si.items() if v["discriminating"]]
    fl3 = not false_inert
    can_act = [d for d in dn if ds[d]["S"] >= 2 and ds[d]["g"] >= 5]
    res = {"rule": "docstring DETECTION FLOOR", "FL1": fl1, "FL2": fl2, "FL3": fl3, "pass": fl1 and fl2 and fl3,
           "designs_where_plant_can_act": can_act,
           "plant_named": [{"design": d, "stat": s, "params": ds[d], **{k: v[k] for k in ("d_centre", "z_seed", "r_world",
                                                                                         "holds_across_region")}}
                           for (d, s), v in named],
           "inert_false_separations": false_inert,
           "inert_max_abs_z": max(abs(v["z_seed"]) for v in si.values()),
           "inert_max_abs_r": max(abs(v["r_world"]) for v in si.values()),
           "inert_count_z_ge_2": int(sum(abs(v["z_seed"]) >= 2 for v in si.values())), "inert_cells": len(si)}
    (OUT / "floor.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(json.dumps({k: res[k] for k in ("FL1", "FL2", "FL3", "inert_false_separations", "inert_max_abs_z",
                                           "inert_max_abs_r", "inert_count_z_ge_2", "inert_cells")}, indent=1))
    print("named (top 8):", [(x["design"], x["stat"], round(x["r_world"], 1)) for x in res["plant_named"][:8]])
    print("FLOOR PASS" if res["pass"] else "FLOOR FAIL: NOT READ")
    return res["pass"]


def floor_passed():
    p = OUT / "floor.json"
    return p.exists() and json.loads(p.read_text())["pass"]


# ------------------------------------------------------------------------------------------------ report
STUDY_N = (100, 400, 2000)


def graded(v, sdl):
    """PLAYBOOK 12.5 (graded, reported beside the verdict; added after the pre-registration, decides nothing).
    separation: D_region with a 95% interval from the configuration means (SE = sd_region sqrt(1/n_on + 1/n_off) over
    the 16 world values per side). p_tell_apart[N]: the probability that one study of N learners, run in a world drawn
    from either configuration's surviving region, lands nearer its own configuration's mean than the other's:
    Phi((|D| / 2) / sqrt(sd_region^2 + sd_learner^2 / N)); .5 is a coin toss. Equal configuration weights."""
    from math import erf
    se = v["sd_region"] * math.sqrt(2 / 16)
    out = {"separation": v["d_region"], "separation_ci95": [v["d_region"] - 1.96 * se, v["d_region"] + 1.96 * se]}
    if sdl:
        out["p_tell_apart"] = {str(n): 0.5 * (1 + erf(abs(v["d_region"]) / 2
                                                      / math.sqrt(v["sd_region"] ** 2 + sdl ** 2 / n) / math.sqrt(2)))
                               for n in STUDY_N}
    else:  # no per-learner SD (a statistic pooled over learners): the region spread alone
        out["p_tell_apart"] = {"any_N_upper_bound": 0.5 * (1 + erf(abs(v["d_region"]) / 2 / max(v["sd_region"], 1e-12)
                                                                  / math.sqrt(2)))}
    return out


def report():
    assert floor_passed(), "FLOOR FAIL: NOT READ"
    s3 = score("3")
    ds = designs("3")
    out = {"label": "SIMULATOR ONLY, DEVELOPMENT EVIDENCE", "floor": json.loads((OUT / "floor.json").read_text()),
           "designs": ds, "per_switch": {}}
    for name in SW:
        disc, rest = ranked(s3["scores"][name])
        rows = []
        for k, v in disc:
            d, s = k.split("|")
            pred = PREDICTED.get((name, s))
            sign = int(np.sign(v["d_region"]))
            other = {o: round(s3["scores"][o].get(k, {}).get("r_world", float("nan")), 2) for o in SW if o != name}
            sdl = s3["sd_learner"].get(k)
            rows.append({"design": d, "stat": s, "params": ds.get(d), "on_minus_off_centre": v["d_centre"],
                         "z_seed": v["z_seed"], "on_minus_off_region": v["d_region"], "r_world": v["r_world"],
                         "holds_across_region": v["holds_across_region"], "pairs": v["pairs"],
                         "predicted_sign": pred, "sign_check": None if pred is None else ("AGREES" if pred == sign else
                                                                                          "SIGN CONTRADICTS"),
                         "r_world_other_switches": other,
                         "specific": all(abs(x) < 1 for x in other.values() if np.isfinite(x)),
                         "sd_learner": sdl, "learners_needed_3se": (3 * sdl / abs(v["d_region"])) ** 2 if sdl else None,
                         **graded(v, sdl)})
        usable = [r_ for r_ in rows if r_["sign_check"] != "SIGN CONTRADICTS"]
        top = next((r_ for r_ in usable if r_["holds_across_region"]), None)
        if top:
            verdict = f"SEPARATED: {top['design']} / {top['stat']} (holds across the surviving region)"
        elif usable:
            verdict = ("SEPARATED AT THE CENTRE AND ON AVERAGE OVER THE REGION, NOT IN EVERY WORLD: "
                       f"{usable[0]['design']} / {usable[0]['stat']}")
        else:
            verdict = "NOT SEPARATED BY ANY DESIGN SEARCHED"
        out["per_switch"][name] = {"verdict": verdict, "discriminating": rows,
                                   "best_not_discriminating": [{"key": k, **{x: v[x] for x in ("z_seed", "r_world",
                                                                                               "d_region")}}
                                                               for k, v in rest[:5]]}
    out["stage_scores"] = {"1": "scores-1.json", "2": "scores-2.json", "3": "scores-3.json"}
    (OUT / "result.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    for name in SW:
        print(name, "->", out["per_switch"][name]["verdict"])
        for r_ in out["per_switch"][name]["discriminating"][:6]:
            print("   ", r_["design"], r_["stat"], f"D {r_['on_minus_off_region']:+.4f} r {r_['r_world']:+.1f} "
                  f"z {r_['z_seed']:+.1f} holds {r_['holds_across_region']} {r_['sign_check']} specific {r_['specific']} "
                  f"n {r_['learners_needed_3se']}")


# ------------------------------------------------------------------------------------------------ row 37
def classifier(reps=1000, reps_planted=200):
    V4 = _v4()
    from scipy import stats as st
    rng = np.random.default_rng(23)

    def draw(effect, k):
        return {c: V4.per_config_sign(effect(c) + rng.normal(0, .1, (V4.K_WORLDS, 1))
                                      + rng.normal(0, .3, (V4.K_WORLDS, 2)), k=k) for c in V4.CONFIGS}
    res = {"rule": "docstring ROW 37"}
    t_k = float(st.t.ppf(1 - .05 / 16, V4.K_WORLDS * 2 - 1))
    for label, k in (("k2_run4", 2.0), ("k3", 3.0), ("t_bonferroni", t_k)):
        dep = np.mean([V4.classify(draw(lambda c: 0.0, k), V4.CONFIGS)["verdict"].startswith("DEPENDS")
                       for _ in range(reps)])
        rob0 = np.mean([V4.classify(draw(lambda c: 0.0, k), V4.CONFIGS)["verdict"].startswith("ROBUST")
                        for _ in range(reps)])
        flip = np.mean([V4.classify(draw(lambda c: 1.0 if V4.bits(c)[1] else -1.0, k), V4.CONFIGS)["verdict"]
                        == "DEPENDS ON THE WORLD (switch: no_lesson_attachment)" for _ in range(reps_planted)])
        pos = np.mean([V4.classify(draw(lambda c: 1.0, k), V4.CONFIGS)["verdict"] == "ROBUST (+)"
                       for _ in range(reps_planted)])
        res[label] = {"k": k, "null_false_depends": float(dep), "null_false_robust": float(rob0),
                      "planted_flip_named": float(flip), "planted_positive_robust": float(pos)}
    # graded reporting (PLAYBOOK 12.5, added after the pre-registration; decides nothing): the probability of a
    # positive sign over the equally weighted ensemble, mean over draws, beside each label
    for label, eff in (("null", lambda c: 0.0), ("flip", lambda c: 1.0 if V4.bits(c)[1] else -1.0),
                       ("positive", lambda c: 1.0)):
        ps = [V4.sign_probability(draw(eff, 3.0))["p_positive"] for _ in range(200)]
        res.setdefault("graded_p_positive", {})[label] = {"mean": float(np.mean(ps)),
                                                          "p05_p95": [float(np.quantile(ps, .05)), float(np.quantile(ps, .95))]}
    r3 = res["k3"]
    res["pass_k3"] = r3["null_false_depends"] <= .05 and r3["planted_flip_named"] >= .95 and r3["planted_positive_robust"] >= .95
    res["verdict"] = "CLASSIFIER FIX PASS (k = 3)" if res["pass_k3"] else "CLASSIFIER FIX FAIL"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "classifier.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


def check():
    """Time one stage-1 job at c000 seed 0 (reads no statistic: the record is deleted unread)."""
    check_hashes()
    t0 = time.time()
    job("1", "base", "zc000", 0, dry=True)
    print(f"one stage-1 job: {time.time() - t0:.0f} s for {len(designs('1'))} designs")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "freeze":
        freeze()
    elif cmd == "check":
        check()
    elif cmd == "plan1":
        plan1()
    elif cmd == "job":
        job(*sys.argv[2:6], dry=bool(OPTS.get("dry")))
    elif cmd == "run":
        run(sys.argv[2], workers=WORKERS, hours=float(OPTS["hours"]) if OPTS.get("hours") else None)
    elif cmd == "score":
        assert floor_passed(), "FLOOR FAIL: NOT READ"
        score(sys.argv[2])
        print("written")
    elif cmd == "floor":
        floor()
    elif cmd == "plan2":
        assert floor_passed()
        plan2()
    elif cmd == "plan3":
        assert floor_passed()
        plan3()
    elif cmd == "report":
        report()
    elif cmd == "classifier":
        classifier()
