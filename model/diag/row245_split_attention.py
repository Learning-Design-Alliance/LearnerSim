"""
Fix-queue row 245 (22 Nov 2026; decision -(3)): the release base barely shows split attention. SA1 (integrated
minus split worked examples, 10 days) read g +.012 (SE .005) in row 196 against Ginns 2006's .78 at high element
interactivity; SA1-R (the residual for chunked learners, a readout) read g +.003 against Ginns's low-interactivity .28.
This row decides between
  (a) the base's READING of split presentation is wrong: the presentation lever maps split to item_ext 2, the top of
      the world's 0/1/2 scale of extraneous elements; a split source may pose more extraneous elements than that, paid
      through the same capacity-gated overload; and
  (b) split attention needs a COST OF ITS OWN, not gated by spare capacity (a working-memory charge on the attempt),
then re-tests the rival `load/extraneous-design` (row 196) with a capacity-free form of its switch sized to SA1-R .28.
DEVELOPMENT EVIDENCE ON SPENT SEEDS. A fit to one known answer on spent seeds, not a registration or a flight.
No default changes; adoption is David's. This docstring is the pass rule; it is committed alone (with its two scratch
variables under not_data in data/data-sources.json) before any build and before any run of this script.

BASE: the release base, imported from release_base.py (REL and HARNESS, never retyped): at this commit REL = G9 1,
G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2; HARNESS =
evaluate.R58_DESIGN_FIX True. Row 196 read SA1 on an earlier base (QUIT_CURVE 0, no OCC_SD or FACT_FIX*); its numbers
are not reused: SA1 and SA1-R are read again here on this base. Every job asserts the imported world module carries the
release base (release_base.assert_module) after its spec is applied. The evaluator's presentation lever
(compile.PRESENTATION_LEVER, applied to HEAD from row 196, default off) is turned on inside the readout, as row 196 did.

THE SOURCE. Ginns, P. (2006). Integrating information: A meta-analysis of the spatial contiguity and temporal contiguity
effects. Learning and Instruction 16(6), 511-525, doi:10.1016/j.learninstruc.2006.10.001. NOT RE-READ IN THIS SESSION:
no copy is reachable here (not in the maintainer's dataset index; the publisher's text is paywalled; no repository copy found), so the
article is listed as needed. The numbers used are those recorded from the accepted manuscript on 17 Nov
(diag/SOURCE-CHECKS.md "Row 196"; manuscript pages) and carried in ontology/claims.yaml, which this script reads (row
175's single source, asserted): high element interactivity d .78 [.69, .87], k 43 (Table 2, p. 32); low .28 [-.03, .58],
k 7 (Table 2, p. 32; tests p. 16; about 10 per condition, p. 18). Marked "read 17 Nov by an earlier session (Table 2,
p. 32); not re-read by this one". SA1's spread .30 and widening .25 are claims.yaml's (row 206); SA1-R's spread .156 is
the CI's SE, its widening .25 judgement (row 196). No other number here comes from a source: every dial below is
judgement, and is labelled so.

WHAT THE CODE SAYS BEFORE ANY RUN (world.py at HEAD, read 22 Nov). In attempt(), n_un gains item_ext unless the attempt
takes the chunked route; overload = max(0, (n_un - 2 if assisted else n_un) + .3 n_auto - capacity), capacity =
3 + .8 b + .25 x days/180, about 3.75 + .8 b at SA1's start (year 2, day 181). It lowers the response by GAMMA_R .5 x
overload and the gain by exp(-GAMMA_L .6 x overload). A novice on a new component poses 1 + E_INNER 3 = 4 intrinsic
elements; SA1's arms are worked examples (assist share 1, minus 2). So integrated poses about 2 (no overload) and split
about 4 (overload about .25 - .8 b): only learners below about b 0 pay, and little. That is row 196's g +.012. Two
consequences, fixed here before any number:
  - (a) moves split's item_ext from 2 to X; at X the split worked example poses about 2 + X, overload about X - 1.75 -
    .8 b. Capacity-gated: it shrinks as capacity or expertise grows and is zero for automated components unless X >= 5.
  - (b) adds SA_C x item_sa to the overload after the capacity max (item_sa: 1 split, .5 split-1, 0 integrated; set by
    the lever on the target items for the block only), off the chunked route, not removed by the worked steps. It
    lowers the response and the gain at every capacity.
  - A "search time" form of (b) cannot reach SA1: the design's attempt count is fixed and has no time budget, so time
    costs no learning there. It is not built; stated as untested.
  - A world-wide re-weighting of item_ext (every curriculum item's extraneous elements) is not (a): (a) is about the
    lever's mapping of a split source onto the world's scale, and the world's own item_ext calibration is not in
    question. Not built.
  - Removing the worked steps from extraneous elements only (assist subtracts from intrinsic elements) changes nothing
    for a novice (max(0, 4 - 2) + 2 = max(0, 4 + 2 - 2)); not built.

THE BUILD (staged, applied only to the clone's edit/ tree; diag/row245_split_cost.patch; every flag default off =
HEAD, proved by digest, N0 below):
  world.py: SA_C = 0.0 ((b)) and SA_RIV_C = 0.0 (the rival's capacity-free form). With both 0 attempt() is HEAD's code
    path. SA_C > 0: an attempt off the chunked route on an item with w.item_sa > 0 adds SA_C x item_sa to the overload
    after the capacity max (response and gain alike). SA_RIV_C > 0: an attempt ON the chunked route adds SA_RIV_C x
    item_ext[item] to its overload after the capacity max: "each presentation's extraneous elements are paid by every
    learner", world-wide, whatever the spare capacity (row 196's queued fix; EXT_ALL_ROUTES stays 0).
  evaluator/evaluate.py: PRESENTATION_SPLIT_EXT = None ((a); None = the HEAD mapping, split 2); an integer X maps split
    to item_ext X. With W.SA_C or W.SA_RIV_C > 0, the lever also sets item_sa (1 split, .5 split-1, 0 integrated) on
    the target items for the block and removes it after, as it restores item_ext.
  The (a) and (b) changes act only where a design carries a presentation; the world's curriculum carries none, so a
  fix changes no target and no B1-B8 contrast by construction (checked below, not assumed). The rival acts world-wide.

THE READOUT `sa` (this file; one warm world per job, N 1000, every arm on a branch; lever on). On the release base plus
the spec's flags:
  SA1  row 196's design (known_answers' builders: L0, then one worked-example session of 6 per skill, presentation per
       arm; arms integrated (reference), split, split-1), via evaluate.run_arm, targets maths components 5 and 6
       (novices). SA1 = integrated minus split at delayed_10, all learners; per seed D (mean difference) and g = D /
       sqrt((var_I + var_S) / 2); mean and seed SE over seeds. Beside: immediate, delayed_7, practice accuracy, the
       split-1 dial, and g by tercile of capacity trait b (report only; no source speaks to it).
  SA1-LO  the same three arms on maths components 1 and 2 (taught a year earlier; low element interactivity in the
       world's terms: fewer intrinsic elements), read as SA1. The discriminating clause: Ginns's low interactivity .28.
       MANIPULATION CHECK MC: mean intrinsic elements per attempt at the start (1 + E_INNER x max(0, 1 - theta/L), 0 if
       automated) on SA1-LO's targets is at least 1 below SA1's, on every seed; else SA1-LO is "NOT LOW" and not read.
  SA1-R  row 196's readout: 8 composite attempts on the most-chunked taught hyperedge below the targets, item_ext 0
       (integrated) against X or 2 (split; X under (a)), item_sa 0 against 1, checked on its components at 7 days; the
       chunked group (learners who had discovered the chunk). D_R, g_R as SA1.
  Sizes (from claims.yaml, asserted): SA1 (.78, .30, .25); SA1-LO and SA1-R (.28, .156, .25).
  z = (g - size) / sqrt(spread^2 + widening^2 + se_g^2), known_answers.unc's rule. Size is judged by |z| <= 1 (  B1's rule; known_answers.SA1_Z_MAX, asserted 1.0) for SA1, SA1-LO and SA1-R alike.
  Plant hooks (readout params): PL (on the split arm, after each practice op, every learner loses DELTA_PL .5 of the
  op's own gain on the targets: theta -= .5 x max(0, theta - theta before the op)); CE (the same with DELTA 1.0: the
  split arm keeps none of its practice gain, the ceiling any gain-only mechanism can reach); IN (the PL cut applied to
  the split arm's branch after run_arm returns, when every check is read: a change the readout cannot see).

SPECS (all on edit/ unless named; seeds SA 0-5 unless named):
  rel     {"set": REL, "harness": HARNESS}
  A<X>    rel + harness evaluate.PRESENTATION_SPLIT_EXT X, X in {3, 4, 5, 6, 8}              (a); grid by judgement
  B<c>    rel + set SA_C c, c in {.5, 1, 2, 3, 6}                                         (b); grid by judgement
  F<r>    the chosen fix (below) + set SA_RIV_C r, r in {.25, .5, 1, 2, 4}                   the rival; by judgement
  The KA readout (clone_lab Readout.ka, the battery known_answers.SPECS, N 400, seeds 0-9) and DV2 (patterns.main at
  discrimination_v2.BASE_OV plus the spec's constants, N 1500, seeds 0-9; row266_fact_growth.readout_main_ov) take the
  same specs' world constants (DV2 takes "set" only; a harness-only spec IS rel on DV2).

DETECTION FLOOR (stage 0; nothing is read unless all pass: "ROW 245: FLOOR FAIL: NOT READ (<which>)"; fixed only by a
dated amendment committed before results are read):
  N0  NULL: the patch is inert while off. sa (rel) head/ = edit/ by digest, seed 0; KA (rel) head/ = edit/ by digest,
      seed 0.
  N1  THE BASE: KA rel on edit/ equals row 52's kept release-base records by digest
      (out/row52-component-testing/records/ka-n400/edit/rel/, seeds 0-9). A mismatch: "FLOOR FAIL: NOT READ (N1)".
  N2  THE FLAGS TAKE: on seed 0, A4's and B1's SA1 split-arm digests differ from rel's, and their integrated-arm digests
      equal rel's (the flag acts on split only); F<r> at r .5 changes the SA1-R digest.
  N3  CHUNKED LEARNERS: at least 30 in SA1-R's group on every seed under rel; else SA1-R is BLIND (read as missing).
  FP  THE PLANT IS SEEN: PL minus rel, paired by seed, on SA1's D (delayed_10) is "+" at 3 SE.
  FI  THE INERT IS NOT: IN minus rel on SA1's D is exactly 0 on every seed (largest per-learner difference reported).
  RES 3 x the seed SE of g(SA1, rel) is at most .15 (a third of the |z| <= 1 band's half-width at size .78, .39).
  CE  (reported; decides only the NEITHER string) the ceiling: g(SA1) under CE and its z.

STAGE 1, THE FIT (seeds 0-5). Every A<X> and B<c> read on SA1, SA1-LO, SA1-R. Per family the SELECTED point is the one
with the smallest |z(SA1)| among the points whose SA1 D is "+" at 2 seed SE (the battery's sign rule); ties to the
smaller dial. Then, at the selected point, every reading signed, integrated minus split, "+" = split costs:
  S  SA1 FITS: |z(SA1)| <= 1 and D "+" at 2 SE.
  R  RESIDUAL (SA1-R): D_R not "-" at 3 SE (direction), and |z(SA1-R)| <= 1. If SA1-R is BLIND: "R NOT READ".
  L  LOW INTERACTIVITY (SA1-LO; read only if MC passes): D_LO not "-" at 3 SE, |z(SA1-LO)| <= 1, and the ORDER: per
     seed g(SA1) - g(SA1-LO) "+" at 2 SE (Ginns: high > low, z 3.09). MC failing: "L NOT READ (NOT LOW)".
  A family PASSES when S, R and L pass (a "NOT READ" part does not pass, and is named).
  Confirmation (report only, decides nothing): each selected point and rel re-read on seeds 6-9; z(SA1) there.

STAGE 2, FLIPS OF THE FIX (each passing family's selected point; and the selected point of each family that fits S,
whether or not it passes): KA seeds 0-9 against rel (clone_lab.ka_compare): every B1-B8 verdict change, either way,
listed with g before and after. DV2: a (a) point is rel on DV2 by construction (no world constant); a (b) point's DV2 is
run on seeds 0-1 against rel and must be identical by digest (else every seed 0-9 is run and read as below). Targets:
every targets.yaml entry with role tuned or held-out and a band, DV2 seeds 0-9, row 262's verdict code
(row266_fact_fix._p3a, imported): IN -> OUT (EDGE labelled) or computable -> NOT COMPUTABLE is a harm; OUT -> IN
reported. A fix with a harm does not pass.

THE VERDICT (strings fixed here):
  "ROW 245: (a) THE READING IS WRONG: split = item_ext <X>; SA1 g <g> (SE <se>), z <z>; SA1-R g <g> (z <z>); SA1-LO g
     <g> (z <z>)"                                    family A passes (S, R, L, no flip) and family B does not;
  "ROW 245: (b) SPLIT ATTENTION NEEDS A COST OF ITS OWN: SA_C <c>; SA1 ...; SA1-R ...; SA1-LO ..."
                                                     family B passes and family A does not;
  "ROW 245: (a) THE READING IS WRONG: ... ; (b) ALSO FITS at SA_C <c>"
                                                     both pass (A is named: it adds no mechanism);
  "ROW 245: NEITHER FITS: (a) <failed parts at its selected point>; (b) <failed parts>[; SA1's CEILING IS SHORT: g <g>
     (z <z>)]"                                       neither passes (the ceiling clause when CE's |z| > 1 with z < 0).
  Every string carries the CAVEAT: development evidence on spent seeds; the fit is a grid point, not a calibrated
  constant; Ginns not re-read this session.

STAGE 3, THE RIVAL (load/extraneous-design), on the FIX: the passing family's selected point (A named first when both
pass); with NEITHER, on rel (stated). F<r> on seeds 0-5, read on SA1-R. Sized to SA1-R: the selected r is the smallest
|z(SA1-R)| among the r whose change (D_R(F<r>) - D_R(fix), paired) is "+" at 3 SE; none: the largest r.
  EXPRESSIBILITY (row 196's rule, PLAYBOOK 12.2 step 2a), change at 3 SE, z_F = z(SA1-R) at r:
    "ROW 245 RIVAL: IS THE BASE ON SA1-R"                                     every SA1-R digest equals the fix's;
    "ROW 245 RIVAL: EXPRESSIBLE: SA1-R g <g> (z <z>), change <D> (SE <se>), SA_RIV_C <r>"   change "+", |z_F| <= 3;
    "ROW 245 RIVAL: SIGN EXPRESSED, SIZE MISSED: ..."                          change "+", |z_F| > 3;
    "ROW 245 RIVAL: NOT YET EXPRESSIBLE: SA1-R change <D> (SE <se>)[; WRONG DIRECTION]"     otherwise;
    "ROW 245 RIVAL: NOT YET EXPRESSIBLE (SA1-R BLIND)"                         when N3 failed.
  SCREEN (only if EXPRESSIBLE or SIGN EXPRESSED, SIZE MISSED): DV2 seeds 0-9, F<r> against the fix's DV2 (rel's, by
  construction or by stage 2's identity), every tuned/held-out target by _p3a; KA seeds 0-9, F<r> against the fix,
  ka_compare. Verdict:
    "TESTED: DISFAVOURED: <each harm: target IN->OUT, or KA verdict PASS->not PASS, with change and SE>";
    "TESTED: FAVOURED: SA1-R g <g> (z <z>) against the fix's <g0> (z <z0>); nothing away"   no harm, |z_F| <= 1 and
        |z(SA1-R, fix)| > 1;
    "OPEN: NEEDS A JOINT FIT: OUT->IN <targets>"                              no harm, some target OUT -> IN;
    "OPEN: NEEDS A TARGET: nothing moves"                                     otherwise.
  CAVEAT on every rival verdict: the rival is read at its own setting on a base whose dials were fitted without it.

PRIORS (written before any run). The selected (a) point lies at X 5-6 and passes S; SA1-LO under (a) is near 0 (z about
-1, borderline) and SA1-R near 0 (z about -1, borderline). (b) passes S at SA_C 2-3 and its SA1-LO is smaller than SA1
mainly because a well-learned component has little gain left to lose. CE's ceiling clears .78. The verdict is likely
"(a) ...; (b) ALSO FITS", or a borderline R or L failure on one side. The rival is SIGN EXPRESSED, SIZE MISSED (8
composite attempts move levels little: row 196's plant of .36 of the session's gain moved g_R only .084) and its screen
moves D1_interactivity or nothing.

PLACEMENT (section 11; local only; no bash cgroup memory limit is set here
(memory.limit_in_bytes unlimited), so the limit is the machine's 15 GB less row 244's three workers, run beside this):
  | job | per unit (source) | peak memory | count | core-min |
  | sa, N 1000 | 24 s on row 196's base (diag/out/row196/records/sa-n1000/edit/REL/seed0.json) x 2 for SA1-LO and the
  |   new base, about 50 s | about .8 GB (row 196's estimate) | 4 floor + 24 plants + 60 grid + 8 confirm + 30 rival
  |   = 126 | about 105 |
  | KA, N 400 | 46 s (out/row52-component-testing/records/ka-n400/edit/rel/seed0.json) | .4 GB | 2 + 10 + 20 + 10 =
  |   42 | about 32 |
  | DV2, N 1500 | 885 s (out/row266-fact-shown/records/main-ov/edit/rels/seed0.json) | about .6 GB (estimate) |
  |   2 + 10 + 10 = 22 | about 325 |
  About 7.7 core-hours; at 3 workers on a 4-core machine shared with row 244, about 3-4 hours wall. Device: this
  container. 3 x .8 GB is well under the free memory. Launched detached at nice 15, a tracked watcher beside it
  (restarted at its 2-hour limit); resumable (clone_lab skips finished records).

AMENDMENT 1 (22 Nov 2026, before any job ran; the first launch stopped while building its job list). clone_lab runs
only the empty spec ("base", world defaults) on head/ (Lab.job asserts it), so N0 cannot compare `rel` there. N0 is
therefore: sa and KA under the empty spec, head/ = edit/ by digest, seed 0 (row 196's N0). The base assertion is
skipped for jobs whose spec sets nothing (only these two null pairs); every other job still asserts the release base.
N1 (KA rel on edit/ = row 52's release-base records) covers the base with the patch in place. Nothing else changes.

Reads no corpus and nothing unpublished. Scratch: R245_SCRATCH (the lab; deleted after the report). Workers:
R245_WORKERS (default 3), nice 15. Kept records (per-seed aggregates): out/row245-split-attention/records/. Result:
out/row245-split-attention/result.json. Rounded once, from unrounded values, where printed.

    R245_SCRATCH=<dir> python3 diag/row245_split_attention.py run      # resumable: floor, fit, flips, rival, report
    R245_SCRATCH=<dir> python3 diag/row245_split_attention.py report
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
import release_base  # noqa: E402
from release_base import REL, HARNESS  # noqa: E402

OUT = WM / "out" / "row245-split-attention"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
PATCH = HERE / "row245_split_cost.patch"
ROW52_KA = WM / "out" / "row52-component-testing" / "records" / "ka-n400" / "edit" / "rel"
N_SA = 1000
SEEDS = (0, 1, 2, 3, 4, 5)
CONFIRM = (6, 7, 8, 9)
KA_SEEDS = tuple(range(10))
DV_SEEDS = tuple(range(10))
CHECKS = ("immediate", "delayed_7", "delayed_10")
SA1_ARMS = ("integrated", "split", "split-1")
LO_POS = (1, 2)
R_ATT = 8
DELTAS = {"PL": 0.5, "CE": 1.0, "IN": 0.5}
MIN_CHUNKED = 30
FORM = 9101
A_GRID = (3, 4, 5, 6, 8)
B_GRID = (0.5, 1.0, 2.0, 3.0, 6.0)
R_GRID = (0.25, 0.5, 1.0, 2.0, 4.0)
RES_MAX = 0.15


def _nm(x):
    return str(x).replace(".", "p")


SPECS = {"rel": {"set": dict(REL), "harness": dict(HARNESS)}}
for _x in A_GRID:
    SPECS[f"A{_x}"] = {"set": dict(REL), "harness": {**HARNESS, "evaluate.PRESENTATION_SPLIT_EXT": _x}}
for _c in B_GRID:
    SPECS[f"B{_nm(_c)}"] = {"set": {**REL, "SA_C": _c}, "harness": dict(HARNESS)}
DV_SPECS = {"dv_rel": {"set": dict(REL)}}
for _c in B_GRID:
    DV_SPECS[f"dv_B{_nm(_c)}"] = {"set": {**REL, "SA_C": _c}}


def rival_specs(fix):
    """The rival on the fix (a SPECS name): F_<fix>_r<r> for the SA and KA readouts, dv_F_<fix>_r<r> for DV2."""
    base = SPECS[fix]
    out, dv = {}, {}
    for r in R_GRID:
        out[f"F_{fix}_r{_nm(r)}"] = {"set": {**base["set"], "SA_RIV_C": r}, "harness": dict(base["harness"])}
        dv[f"dv_F_{fix}_r{_nm(r)}"] = {"set": {**base["set"], "SA_RIV_C": r}}
    return out, dv


# ------------------------------------------------------------------------------------------------ job side
def _ms(v):
    import numpy as np
    v = np.asarray(v, float)
    return [float(np.nanmean(v)), float(np.nanvar(v))]


def sa1_spec(KA):
    def arm(name, pres, ref=False):
        return KA._arm(name, [KA.L0, KA._ph("Worked", "worked_example", [0], 6, assist_share=1.0, presentation=pres)],
                       ref=ref)
    s = KA._spec("SA1-split-attention", [arm("integrated", "integrated", ref=True), arm("split", "split"),
                                         arm("split-1", "split-1")], 0, [7, 10])
    s["content"]["element_interactivity"] = "high"
    return s


def readout_sa(root, spec, seed, params):
    """SA1, SA1-LO and SA1-R on one warm world (docstring), with the plant hooks."""
    import numpy as np
    import __main__ as CLj  # the job process runs lab/clone_lab.py as __main__
    KA = CLj.known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CLj._assert_tree(root)
    CLj._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W, "compile": C}, spec)
    import release_base as RB
    if spec.get("set"):  # Amendment 1: the empty spec (N0 only) is world defaults
        RB.assert_module(W)
    n = int(params.get("n", N_SA))
    W.N_LEARNERS = n
    WA.install_hints_switch(W)
    assert hasattr(C, "PRESENTATION_LEVER")
    C.PRESENTATION_LEVER = True
    assert not WA.R30_CHECK_MEM
    plant = params.get("plant")
    assert plant in (None, "PL", "CE", "IN")
    plan = C.compile_design(sa1_spec(KA), C.load_levers())
    pres_ops = {a["name"]: sorted({str(op.get("presentation")) for s in a["sessions"] for op in s["ops"]
                                   if op["op"] == "practice"}) for a in plan["arms"]}
    w = W.build(seed)
    while w.day < plan["start"]["day"]:
        W.school_day(w)
    hi_t = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
    lo_t = [W.comp(W.MATHS, q) for q in LO_POS]
    Lw = w.limit()

    def intrinsic(ks):
        frac = w.theta[:, ks] / Lw[:, ks]
        auto = frac > W.auto_at(W.ROLE_AUTO_LOAD)
        return float(np.where(auto, 0.0, 1 + W.E_INNER * np.maximum(0.0, 1 - frac)).mean())

    split_x = getattr(E, "PRESENTATION_SPLIT_EXT", None)
    mark = bool(getattr(W, "SA_C", 0) or getattr(W, "SA_RIV_C", 0))
    terc = np.digitize(w.b, np.quantile(w.b, [1 / 3, 2 / 3]))

    state = {"arm": None}
    orig = E.practice
    delta = DELTAS.get(plant, 0.0)

    def practice_w(W_, b, op, targets, *a, **kw):
        th0 = b.theta[:, targets].copy()
        r = orig(W_, b, op, targets, *a, **kw)
        if plant in ("PL", "CE") and state["arm"] == "split":
            th = b.theta[:, targets]
            b.theta[:, targets] = th - delta * np.maximum(0.0, th - th0)
        return r

    blocks = {}
    E.practice = practice_w
    try:
        for part, tg in (("SA1", hi_t), ("LO", lo_t)):
            res = {}
            for a in plan["arms"]:
                state["arm"] = a["name"]
                b = W.branch(w)
                th_start = b.theta[:, tg].copy()
                res[a["name"]] = E.run_arm(W, b, a, plan, tg, seed)
                if plant == "IN" and a["name"] == "split":  # after every check: nothing reads it
                    th = b.theta[:, tg]
                    b.theta[:, tg] = th - delta * np.maximum(0.0, th - th_start)
            blocks[part] = res
    finally:
        E.practice = orig
        state["arm"] = None
    CLj._assert_tree(root)

    # SA1-R: composite practice on the most-chunked taught hyperedge below the targets (row 196's readout)
    q_now = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP)
    cand = [e for e, (dd, comps) in enumerate(w.hyper)
            if dd == W.MATHS and max(comps) <= W.comp(W.MATHS, q_now) and max(comps) < min(hi_t)]
    counts = {e: int(w.disc[:, e].sum()) for e in cand}
    e = max(cand, key=lambda x: (counts[x], -x))
    comps = list(w.hyper[e][1])
    grp = w.disc[:, e].copy()
    n_short = W.K * W.ITEMS_PER_COMP
    items = slice(n_short + e * W.COMPOSITE_ITEMS, n_short + (e + 1) * W.COMPOSITE_ITEMS)
    every = np.arange(n)
    sar = {}
    for arm, ext, sa in (("integrated", 0, 0.0), ("split", split_x if split_x is not None else 2, 1.0)):
        b = W.branch(w)
        ext0 = b.item_ext.copy()
        b.item_ext[items] = ext
        if mark:
            b.item_sa = np.zeros(len(b.item_ext))
            b.item_sa[items] = sa
        tau = W.effort(b, every, W.MATHS)
        corr = np.zeros(n)
        for r in range(R_ATT):
            corr += W.attempt(b, every, W.MATHS, np.full(n, -1), np.full(n, e), tau=tau - 0.05 * r, log=True)
        b.item_ext[:] = ext0
        if mark:
            b.item_sa = None
        imm = WA.test_score_items(W, W.branch(b), W.MATHS, comps, n_items=40, form=FORM)
        c = W.branch(b)
        W.decay_to(c, W.calendar(b.day) + 7)
        d7 = WA.test_score_items(W, c, W.MATHS, comps, n_items=40, form=FORM)
        sar[arm] = {"immediate": np.asarray(imm, float).tolist(), "delayed_7": np.asarray(d7, float).tolist(),
                    "acc": (corr / R_ATT).tolist()}
    CLj._assert_tree(root)
    if spec.get("set"):  # Amendment 1: the empty spec (N0 only) is world defaults
        RB.assert_module(W)

    def summ(res):
        out = {}
        for an, o in res.items():
            s = {ck: _ms(o[ck]) for ck in CHECKS}
            s["practice_accuracy"] = _ms(o["practice_accuracy"])
            for t in range(3):
                s[f"delayed_10|t{t}"] = _ms(np.asarray(o["delayed_10"])[terc == t])
            s["digest"] = CLj.digest(o)
            out[an] = s
        return out

    g = {"chunked": grp, "other": ~grp}
    s2 = {an: {f"{x}|{gn}": _ms(np.asarray(o[x])[m]) for x in ("immediate", "delayed_7", "acc") for gn, m in g.items()}
          for an, o in sar.items()}
    return {"stats": {"SA1": summ(blocks["SA1"]), "LO": summ(blocks["LO"]), "SA1R": s2, "pres_ops": pres_ops,
                      "meta": {"edge": e, "n_chunked": int(grp.sum()), "intrinsic_hi": intrinsic(hi_t),
                               "intrinsic_lo": intrinsic(lo_t), "split_ext": split_x, "marked": mark,
                               "targets_hi": hi_t, "targets_lo": lo_t},
                      "split_d10": [round(x, 9) for x in blocks["SA1"]["split"]["delayed_10"]]},
            "digest": CLj.digest({"sa1": blocks, "sar": sar}), "sar_digest": CLj.digest(sar)}


def readout_ka_rel(root, spec, seed, params):
    """clone_lab's known-answer readout, then: the imported world carries the release base (row 52's readout)."""
    import __main__
    r = __main__.READOUTS["ka"](root, spec, seed, params)
    import release_base as RB
    if spec.get("set"):  # Amendment 1
        RB.assert_module(sys.modules["world"])
    return r


def readout_dv2_rel(root, spec, seed, params):
    """row266_fact_growth.readout_main_ov (patterns.main at BASE_OV + the spec's constants), then the base assertion."""
    import row266_fact_growth as G  # from the clone's diag (the job's pythonpath)
    r = G.readout_main_ov(root, spec, seed, params)
    import release_base as RB
    if spec.get("set"):  # Amendment 1
        RB.assert_module(sys.modules["world"])
    return r


# ------------------------------------------------------------------------------------------------ parent side
def _lab():
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import Lab, Readout, known_answers_module
    scr = os.environ.get("R245_SCRATCH")
    assert scr, "set R245_SCRATCH"
    lab = Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=[f"{WMREL}/diag/row245_split_attention.py", f"{WMREL}/diag/row266_fact_growth.py",
                                f"{WMREL}/release_base.py"])
        lab.apply_patch(PATCH, label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
    allspecs = {**SPECS, **DV_SPECS}
    for fx in [k for k in SPECS if k == "rel" or k.startswith(("A", "B"))]:
        a, b = rival_specs(fx)
        allspecs.update(a)
        allspecs.update(b)
    for name, spec in allspecs.items():
        lab.add_spec(name, spec)
    rd = {"sa": Readout.custom("row245_split_attention:readout_sa", {"n": N_SA, "plant": None}, name="sa-n1000")}
    for p in ("PL", "CE", "IN"):
        rd[p] = Readout.custom("row245_split_attention:readout_sa", {"n": N_SA, "plant": p}, name=f"sa-{p}-n1000")
    rd["ka"] = Readout.custom("row245_split_attention:readout_ka_rel", {"n": 400, "specs": known_answers_module().SPECS},
                              name="ka-n400")
    rd["dv"] = Readout.custom("row245_split_attention:readout_dv2_rel", {}, name="main-ov")
    return lab, rd


def _J(lab, r, spec, seeds, tree="edit"):
    return [lab.job(r, tree, spec, s, pythonpath=[lab.dir / tree / WMREL / "diag"]) for s in seeds]


def _run(lab, jobs):
    r = lab.run(jobs, workers=int(os.environ.get("R245_WORKERS", "3")), nice=15)
    print(r, flush=True)
    assert not r["failed"], r["failed"]
    return r


def _recs(lab, r, spec, seeds, tree="edit"):
    x = lab.load(r, tree, spec, seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {r.name} {tree} {spec}"
    return x


def _ps(v, k):
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import paired_sign
    return paired_sign(v, k=k)


def _contrast(stats, x, y, key):
    (mx, vx), (my, vy) = stats[x][key], stats[y][key]
    d = mx - my
    sd = math.sqrt((vx + vy) / 2)
    return d, (d / sd if sd > 0 else float("nan"))


def _series(recs, part, key, x="integrated", y="split"):
    v = [_contrast(q["stats"][part], x, y, key) for q in recs]
    return [a for a, _ in v], [b for _, b in v]


def sizes():
    """SA1 and the low-interactivity size from ontology/claims.yaml (row 175's single source), as row 196 reads them."""
    import yaml
    Y = yaml.safe_load((WM / "ontology" / "claims.yaml").read_text())
    c = {x["id"]: x for x in Y["claims"]}
    hi = c["split-attention-high-interactivity-ginns-2006"]
    u = [x for x in hi["used_by"] if x.get("ref") == "SA1"][0]
    lo = c["split-attention-low-interactivity-ginns-2006"]
    sa1 = (float(u["size"]), float(u["spread"]), float(u["widening"]))
    sal = (float(lo["size"]["value"]), float(lo["size"]["se"]), 0.25)
    assert sa1 == (0.78, 0.30, 0.25) and sal == (0.28, 0.156, 0.25), (sa1, sal)
    return {"SA1": sa1, "LO": sal, "SA1R": sal}


def _z(g, se, sz):
    return (g - sz[0]) / math.sqrt(sz[1] ** 2 + sz[2] ** 2 + se ** 2)


def read_point(lab, rd, spec, seeds=SEEDS, base=None):
    """SA1, SA1-LO and SA1-R at one spec: g, SE, z, D's sign; the S, R, L parts (docstring)."""
    SZ = sizes()
    recs = _recs(lab, rd["sa"], spec, seeds)
    out = {"spec": spec}
    gs = {}
    for part, key, k_d in (("SA1", "delayed_10", 2.0), ("LO", "delayed_10", 3.0), ("SA1R", "delayed_7|chunked", 3.0)):
        d, g = _series(recs, part, key)
        gs[part] = g
        pg = _ps(g, 2.0)
        out[part] = {"D": _ps(d, k_d), "g": pg["mean"], "se_g": pg["se"], "z": _z(pg["mean"], pg["se"], SZ[part]),
                     "D_list": d}
    side = {}
    for key in ("immediate", "delayed_7", "practice_accuracy", "delayed_10|t0", "delayed_10|t1", "delayed_10|t2"):
        side[key] = _ps(_series(recs, "SA1", key)[1], 2.0)
    side["dial_split-1"] = _ps(_series(recs, "SA1", "delayed_10", y="split-1")[1], 2.0)
    side["LO_practice_accuracy"] = _ps(_series(recs, "LO", "practice_accuracy")[1], 2.0)
    for key in ("acc|chunked", "delayed_7|other", "acc|other"):
        side["SA1R_" + key] = _ps(_series(recs, "SA1R", key)[1], 3.0)
    out["beside"] = side
    m = [q["stats"]["meta"] for q in recs]
    out["meta"] = {"intrinsic_hi": [x["intrinsic_hi"] for x in m], "intrinsic_lo": [x["intrinsic_lo"] for x in m],
                   "n_chunked": [x["n_chunked"] for x in m], "edge": [x["edge"] for x in m]}
    out["order"] = _ps([a - b for a, b in zip(gs["SA1"], gs["LO"])], 2.0)
    mc = all(lo <= hi - 1 for hi, lo in zip(out["meta"]["intrinsic_hi"], out["meta"]["intrinsic_lo"]))
    blind = min(out["meta"]["n_chunked"]) < MIN_CHUNKED
    S = out["SA1"]["D"]["sign"] == "+" and abs(out["SA1"]["z"]) <= 1
    R = None if blind else (out["SA1R"]["D"]["sign"] != "-" and abs(out["SA1R"]["z"]) <= 1)
    L = None if not mc else (out["LO"]["D"]["sign"] != "-" and abs(out["LO"]["z"]) <= 1 and out["order"]["sign"] == "+")
    out["parts"] = {"S": S, "R": R, "L": L, "MC": mc, "SA1R_blind": blind}
    fails = []
    if not S:
        fails.append(f"S (SA1 g {out['SA1']['g']:+.3f}, z {out['SA1']['z']:+.2f}, D {out['SA1']['D']['sign']})")
    if R is None:
        fails.append("R NOT READ (SA1-R BLIND)")
    elif not R:
        fails.append(f"R (SA1-R g {out['SA1R']['g']:+.4f}, z {out['SA1R']['z']:+.2f}, D {out['SA1R']['D']['sign']})")
    if L is None:
        fails.append("L NOT READ (NOT LOW)")
    elif not L:
        fails.append(f"L (SA1-LO g {out['LO']['g']:+.3f}, z {out['LO']['z']:+.2f}, D {out['LO']['D']['sign']}, "
                     f"order {out['order']['sign']})")
    out["fails"] = fails
    for p in ("SA1", "LO", "SA1R"):
        out[p].pop("D_list")
    return out


def floor(lab, rd):
    e = _recs(lab, rd["sa"], "rel", [0])[0]
    ke = _recs(lab, rd["ka"], "rel", KA_SEEDS)
    n0 = {"sa_base_head_eq_edit": _recs(lab, rd["sa"], "base", [0], "head")[0]["digest"] ==
          _recs(lab, rd["sa"], "base", [0])[0]["digest"],
          "ka_base_head_eq_edit": _recs(lab, rd["ka"], "base", [0], "head")[0]["digest"] ==
          _recs(lab, rd["ka"], "base", [0])[0]["digest"]}
    kept = {s: json.loads((ROW52_KA / f"seed{s}.json").read_text())["digest"] for s in KA_SEEDS}
    n1 = {s: ke[i]["digest"] == kept[s] for i, s in enumerate(KA_SEEDS)}
    a4 = _recs(lab, rd["sa"], "A4", [0])[0]["stats"]["SA1"]
    b1 = _recs(lab, rd["sa"], "B1p0", [0])[0]["stats"]["SA1"]
    r0 = e["stats"]["SA1"]
    n2 = {"ops_carry_presentation": e["stats"]["pres_ops"] == {a: [a] for a in SA1_ARMS},
          "A4_split_differs": a4["split"]["digest"] != r0["split"]["digest"],
          "A4_integrated_same": a4["integrated"]["digest"] == r0["integrated"]["digest"],
          "B1_split_differs": b1["split"]["digest"] != r0["split"]["digest"],
          "B1_integrated_same": b1["integrated"]["digest"] == r0["integrated"]["digest"]}
    rel = _recs(lab, rd["sa"], "rel", SEEDS)
    n3 = [q["stats"]["meta"]["n_chunked"] for q in rel]
    dR, gR = _series(rel, "SA1", "delayed_10")
    out = {"N0": n0, "N1_row52_ka_digest": n1, "N2": n2, "N3_n_chunked": n3}
    for p in ("PL", "CE", "IN"):
        rp = _recs(lab, rd[p], "rel", SEEDS)
        dP, gP = _series(rp, "SA1", "delayed_10")
        out[p] = {"change_D": _ps([a - b for a, b in zip(dP, dR)], 3.0),
                  "change_g": _ps([a - b for a, b in zip(gP, gR)], 3.0), "g": _ps(gP, 2.0)}
        if p == "IN":
            out[p]["exact_zero_per_seed"] = all(a == b for a, b in zip(dP, dR))
            out[p]["max_abs_per_learner"] = max(abs(x - y) for q1, q2 in zip(rp, rel)
                                                for x, y in zip(q1["stats"]["split_d10"], q2["stats"]["split_d10"]))
    ce = out["CE"]["g"]
    out["CE"]["z"] = _z(ce["mean"], ce["se"], sizes()["SA1"])
    se_rel = _ps(gR, 2.0)["se"]
    out["RES"] = {"three_se_g": 3 * se_rel, "pass": 3 * se_rel <= RES_MAX}
    checks = {"N0": all(n0.values()), "N1": all(n1.values()), "N2": all(n2.values()),
              "FP": out["PL"]["change_D"]["sign"] == "+", "FI": out["IN"]["exact_zero_per_seed"],
              "RES": out["RES"]["pass"]}
    out["checks"] = checks
    out["N3_pass"] = min(n3) >= MIN_CHUNKED
    out["pass"] = all(checks.values())
    out["verdict"] = "FLOOR PASS" if out["pass"] else \
        "ROW 245: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in checks.items() if not v) + ")"
    return out


def select(lab, rd, names):
    pts = {nm: read_point(lab, rd, nm) for nm in names}
    ok = [nm for nm in names if pts[nm]["SA1"]["D"]["sign"] == "+"]
    sel = min(ok, key=lambda nm: (abs(pts[nm]["SA1"]["z"]), names.index(nm))) if ok else None
    return sel, pts


def _ka_tab(lab, rd, spec):
    from clone_lab import ka_table
    return ka_table(_recs(lab, rd["ka"], spec, KA_SEEDS))


def ka_flips(lab, rd, base, spec):
    from clone_lab import ka_compare
    c = ka_compare(_ka_tab(lab, rd, base), _ka_tab(lab, rd, spec))
    rows = {cid: {k: r.get(k) for k in ("head_g", "edit_g", "head_verdict", "edit_verdict", "change_D", "identical")}
            for cid, r in c["rows"].items()}
    harms = [cid for cid, r in rows.items() if r["head_verdict"] == "PASS" and r["edit_verdict"] != "PASS"]
    return {"base": base, "spec": spec, "rows": rows, "verdicts_changed": c["verdicts_changed"],
            "identical": c["identical"], "harms": harms}


def dv_flips(lab, rd, base, spec, seeds=DV_SEEDS):
    sys.path.insert(0, str(HERE))
    import row266_fact_fix as F
    B = {q["seed"]: q["stats"] for q in _recs(lab, rd["dv"], base, seeds)}
    A = {q["seed"]: q["stats"] for q in _recs(lab, rd["dv"], spec, seeds)}
    p = F._p3a(B, A)
    return {"base": base, "spec": spec, "harms": p["harms"], "edge_harms": p["edge_harms"], "out_to_in": p["out_to_in"],
            "n_identical": p["n_identical"], "n_checked": p["n_checked"], "moved_3sd": p["moved_3sd"],
            "verdicts": p["verdicts"]}


def _pt_str(p):
    return (f"SA1 g {p['SA1']['g']:+.3f} (SE {p['SA1']['se_g']:.3f}), z {p['SA1']['z']:+.2f}; SA1-R g "
            f"{p['SA1R']['g']:+.4f} (z {p['SA1R']['z']:+.2f}); SA1-LO g {p['LO']['g']:+.3f} (z {p['LO']['z']:+.2f})")


def stage1(lab, rd):
    names_a = [f"A{x}" for x in A_GRID]
    names_b = [f"B{_nm(c)}" for c in B_GRID]
    sa, pa = select(lab, rd, names_a)
    sb, pb = select(lab, rd, names_b)
    return {"A": {"selected": sa, "points": pa}, "B": {"selected": sb, "points": pb}}


def run():
    lab, rd = _lab()
    OUT.mkdir(parents=True, exist_ok=True)
    # stage 0: floor
    _run(lab, _J(lab, rd["sa"], "base", [0], "head") + _J(lab, rd["ka"], "base", [0], "head") +
         _J(lab, rd["sa"], "base", [0]) + _J(lab, rd["ka"], "base", [0]) +
         _J(lab, rd["sa"], "rel", SEEDS) + _J(lab, rd["ka"], "rel", KA_SEEDS) + _J(lab, rd["sa"], "A4", [0]) +
         _J(lab, rd["sa"], "B1p0", [0]) + [j for p in ("PL", "CE", "IN") for j in _J(lab, rd[p], "rel", SEEDS)])
    f = floor(lab, rd)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], flush=True)
    if not f["pass"]:
        return report()
    # stage 1: the fit
    _run(lab, [j for nm in [f"A{x}" for x in A_GRID] + [f"B{_nm(c)}" for c in B_GRID]
               for j in _J(lab, rd["sa"], nm, SEEDS)])
    s1 = stage1(lab, rd)
    sel = [s1[k]["selected"] for k in ("A", "B") if s1[k]["selected"]]
    _run(lab, [j for nm in ["rel"] + sel for j in _J(lab, rd["sa"], nm, CONFIRM)])
    # stage 2: flips of each selected point that fits S
    fit_s = [s1[k]["selected"] for k in ("A", "B")
             if s1[k]["selected"] and s1[k]["points"][s1[k]["selected"]]["parts"]["S"]]
    jobs = [j for nm in fit_s for j in _J(lab, rd["ka"], nm, KA_SEEDS)] + _J(lab, rd["dv"], "dv_rel", (0, 1))
    jobs += [j for nm in fit_s if nm.startswith("B") for j in _J(lab, rd["dv"], "dv_" + nm, (0, 1))]
    _run(lab, jobs)
    for nm in fit_s:
        if nm.startswith("B") and not _dv_same(lab, rd, nm, (0, 1)):
            _run(lab, _J(lab, rd["dv"], "dv_rel", DV_SEEDS) + _J(lab, rd["dv"], "dv_" + nm, DV_SEEDS))
    dec = decide(lab, rd, f, s1)
    # stage 3: the rival on the fix
    fix = dec["fix"]
    rs, _ = rival_specs(fix)
    _run(lab, [j for nm in rs for j in _J(lab, rd["sa"], nm, SEEDS)] +
         ([] if fix == "rel" else _J(lab, rd["sa"], fix, SEEDS)))
    riv = rival(lab, rd, fix, f)
    if riv["state"] in ("EXPRESSIBLE", "SIGN EXPRESSED, SIZE MISSED"):
        sel_r = riv["selected"]
        kb = "rel" if fix == "rel" else fix
        _run(lab, _J(lab, rd["dv"], "dv_rel", DV_SEEDS) + _J(lab, rd["dv"], "dv_" + sel_r, DV_SEEDS) +
             _J(lab, rd["ka"], sel_r, KA_SEEDS) + _J(lab, rd["ka"], kb, KA_SEEDS))
    return report()


def _dv_same(lab, rd, nm, seeds):
    a = _recs(lab, rd["dv"], "dv_rel", seeds)
    b = _recs(lab, rd["dv"], "dv_" + nm, seeds)
    return all(x["digest"] == y["digest"] for x, y in zip(a, b))


def decide(lab, rd, f, s1):
    fam = {}
    for k in ("A", "B"):
        nm = s1[k]["selected"]
        if nm is None:
            fam[k] = {"selected": None, "pass": False, "fails": ["no point with SA1 D '+' at 2 SE"]}
            continue
        p = s1[k]["points"][nm]
        fails = list(p["fails"])
        flips = None
        if p["parts"]["S"]:
            kf = ka_flips(lab, rd, "rel", nm)
            if nm.startswith("B"):
                if _dv_same(lab, rd, nm, (0, 1)):
                    tf = {"by": "identical to rel by digest on DV2 seeds 0-1; SA_C reads item_sa, which only the lever "
                                "sets", "harms": [], "out_to_in": []}
                else:
                    tf = dv_flips(lab, rd, "dv_rel", "dv_" + nm)
            else:
                tf = {"by": "construction: (a) sets no world constant, so its DV2 spec is rel's", "harms": [],
                      "out_to_in": []}
            flips = {"ka": kf, "targets": tf}
            for h in tf["harms"]:
                fails.append(f"target {h} IN->OUT")
            for h in kf["harms"]:
                fails.append(f"KA {h} PASS->{kf['rows'][h]['edit_verdict']}")
        fam[k] = {"selected": nm, "pass": not fails, "fails": fails, "flips": flips, "point": p}
    pa, pb = fam["A"]["pass"], fam["B"]["pass"]
    cav = "; CAVEAT: development evidence on spent seeds; the fit is a grid point; Ginns not re-read this session"
    if pa:
        x = SPECS[fam["A"]["selected"]]["harness"]["evaluate.PRESENTATION_SPLIT_EXT"]
        v = f"ROW 245: (a) THE READING IS WRONG: split = item_ext {x}; " + _pt_str(fam["A"]["point"])
        if pb:
            v += f"; (b) ALSO FITS at SA_C {SPECS[fam['B']['selected']]['set']['SA_C']}"
        fix = fam["A"]["selected"]
    elif pb:
        c = SPECS[fam["B"]["selected"]]["set"]["SA_C"]
        v = f"ROW 245: (b) SPLIT ATTENTION NEEDS A COST OF ITS OWN: SA_C {c}; " + _pt_str(fam["B"]["point"])
        fix = fam["B"]["selected"]
    else:
        v = ("ROW 245: NEITHER FITS: (a) " + "; ".join(fam["A"]["fails"]) + "; (b) " + "; ".join(fam["B"]["fails"]))
        ce = f["CE"]
        if ce["z"] < -1:
            v += f"; SA1's CEILING IS SHORT: g {ce['g']['mean']:+.3f} (z {ce['z']:+.2f})"
        fix = "rel"
    return {"families": fam, "verdict": v + cav, "fix": fix}


def rival(lab, rd, fix, f):
    rs, _ = rival_specs(fix)
    base = _recs(lab, rd["sa"], fix, SEEDS)
    dB, gB = _series(base, "SA1R", "delayed_7|chunked")
    SZ = sizes()["SA1R"]
    pts = {}
    for nm in rs:
        rr = _recs(lab, rd["sa"], nm, SEEDS)
        d, g = _series(rr, "SA1R", "delayed_7|chunked")
        pg = _ps(g, 2.0)
        pts[nm] = {"r": rs[nm]["set"]["SA_RIV_C"], "g": pg["mean"], "se_g": pg["se"], "z": _z(pg["mean"], pg["se"], SZ),
                   "change": _ps([a - b for a, b in zip(d, dB)], 3.0),
                   "same": all(a["sar_digest"] == b["sar_digest"] for a, b in zip(rr, base)),
                   "SA1_change": _ps([a - b for a, b in zip(_series(rr, "SA1", "delayed_10")[0],
                                                           _series(base, "SA1", "delayed_10")[0])], 3.0)}
    names = list(rs)
    up = [nm for nm in names if pts[nm]["change"]["sign"] == "+"]
    sel = min(up, key=lambda nm: (abs(pts[nm]["z"]), names.index(nm))) if up else names[-1]
    p = pts[sel]
    pg0 = _ps(gB, 2.0)
    z0 = _z(pg0["mean"], pg0["se"], SZ)
    n2 = not pts[f"F_{fix}_r0p5"]["same"]
    if not f["N3_pass"]:
        lab_, st = "ROW 245 RIVAL: NOT YET EXPRESSIBLE (SA1-R BLIND)", "NOT YET EXPRESSIBLE"
    elif p["same"]:
        lab_, st = "ROW 245 RIVAL: IS THE BASE ON SA1-R", "IS THE BASE"
    elif p["change"]["sign"] == "+":
        tail = (f"SA1-R g {p['g']:+.4f} (z {p['z']:+.2f}), change {p['change']['mean']:+.4f} "
                f"(SE {p['change']['se']:.4f}), SA_RIV_C {p['r']}")
        if abs(p["z"]) <= 3:
            lab_, st = "ROW 245 RIVAL: EXPRESSIBLE: " + tail, "EXPRESSIBLE"
        else:
            lab_, st = "ROW 245 RIVAL: SIGN EXPRESSED, SIZE MISSED: " + tail, "SIGN EXPRESSED, SIZE MISSED"
    else:
        lab_ = (f"ROW 245 RIVAL: NOT YET EXPRESSIBLE: SA1-R change {p['change']['mean']:+.4f} "
                f"(SE {p['change']['se']:.4f})" + ("; WRONG DIRECTION" if p["change"]["sign"] == "-" else ""))
        st = "NOT YET EXPRESSIBLE"
    return {"fix": fix, "fix_SA1R": {"g": pg0["mean"], "se_g": pg0["se"], "z": z0}, "points": pts, "selected": sel,
            "N2_rival_takes": n2, "label": lab_, "state": st}


def screen(lab, rd, riv):
    sel, fix = riv["selected"], riv["fix"]
    tf = dv_flips(lab, rd, "dv_rel", "dv_" + sel)
    kf = ka_flips(lab, rd, fix, sel)
    harms = [f"target {h} IN->OUT" for h in tf["harms"]] + \
        [f"KA {h} PASS->{kf['rows'][h]['edit_verdict']} (change D {kf['rows'][h]['change_D']['mean']:+.4f}, SE "
         f"{kf['rows'][h]['change_D']['se']:.4f})" for h in kf["harms"]]
    p = riv["points"][sel]
    if harms:
        v = "TESTED: DISFAVOURED: " + "; ".join(harms)
    elif abs(p["z"]) <= 1 and abs(riv["fix_SA1R"]["z"]) > 1:
        v = (f"TESTED: FAVOURED: SA1-R g {p['g']:+.4f} (z {p['z']:+.2f}) against the fix's {riv['fix_SA1R']['g']:+.4f} "
             f"(z {riv['fix_SA1R']['z']:+.2f}); nothing away")
    elif tf["out_to_in"]:
        v = "OPEN: NEEDS A JOINT FIT: OUT->IN " + ", ".join(tf["out_to_in"])
    else:
        v = "OPEN: NEEDS A TARGET: nothing moves"
    return {"targets": tf, "ka": kf, "verdict": v + "; CAVEAT: the rival is read at its own setting on a base whose "
            "dials were fitted without it"}


def report():
    lab, rd = _lab()
    f = floor(lab, rd)
    sys.path.insert(0, str(WM / "diag"))
    import known_answers as KAm
    assert KAm.SA1_Z_MAX == 1.0
    res = {"design": "diag/row245_split_attention.py docstring (pass rule committed alone before any build or run)",
           "label": "development evidence on spent seeds; nothing adopted", "commit": lab.meta["commit"],
           "edits": lab.meta["edits"], "release_base": {"REL": REL, "HARNESS": HARNESS}, "sizes": sizes(),
           "source": "Ginns 2006 Table 2 p. 32 as read 17 Nov (diag/SOURCE-CHECKS.md 'Row 196'); not re-read this "
                     "session", "floor": f}
    if f["pass"]:
        s1 = stage1(lab, rd)
        res["stage1"] = {k: {"selected": v["selected"], "points": v["points"]} for k, v in s1.items()}
        conf = {}
        for nm in ["rel"] + [s1[k]["selected"] for k in ("A", "B") if s1[k]["selected"]]:
            try:
                p = read_point(lab, rd, nm, seeds=CONFIRM)
                conf[nm] = {"SA1": p["SA1"], "SA1R": p["SA1R"], "LO": p["LO"]}
            except AssertionError as e:
                conf[nm] = f"not run: {e}"
        res["confirm_seeds_6_9"] = conf
        res["rel_point"] = read_point(lab, rd, "rel")
        dec = decide(lab, rd, f, s1)
        res["decision"] = {k: v for k, v in dec.items() if k != "families"}
        res["families"] = {k: {kk: vv for kk, vv in v.items() if kk != "point"} for k, v in dec["families"].items()}
        riv = rival(lab, rd, dec["fix"], f)
        res["rival"] = riv
        if riv["state"] in ("EXPRESSIBLE", "SIGN EXPRESSED, SIZE MISSED"):
            res["rival_screen"] = screen(lab, rd, riv)
            res["rival_verdict"] = res["rival_screen"]["verdict"]
        else:
            res["rival_verdict"] = riv["label"] + " (screen not run)"
        res["verdict"] = dec["verdict"]
    else:
        res["verdict"] = f["verdict"]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(res["verdict"])
    print(res.get("rival_verdict"))
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
