"""
Fix-queue row 196 (20 Nov 2026): the rival `load/extraneous-design` (rival_audit.yaml; switch EXT_ALL_ROUTES 1, "each
presentation carries its own extraneous elements, paid by every learner": the chunked route pays them too) was left
SIGNATURE UNRESOLVED by row 80 because no readout has a worse-versus-better presentation design. This script builds
(1) a presentation-format lever in the evaluator, (2) the proposed known answer SA1 (row 206) as a design read through
it, and (3) the rival's expressibility floor on SA1 and on SA1's discriminating clause, then, only if the rival is
expressible, its screen against the release base. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: a
floor and a screen, not a fit, a registration or a flight; no constant is adopted. It opens no corpus and reads nothing
unpublished. This docstring is the pre-registration; it is committed alone, before any run of this script that
computes a statistic.

WHAT IS PINNED AND WHAT IS STAGED (checked 20 Nov before writing). The evaluator (evaluator/compile.py, evaluate.py,
levers.yaml) is not in the pinned list (world.py, patterns.py, simulator-statistic files, flight2_*, score_flight2,
mechanisms.yaml, targets.yaml, target_registry.py) and its README marks only world.py, the rival_* files and flight 2's
files as untouched. diag/known_answers.py is not pinned either, but row 206 records "not written to known_answers.py
(H1's agent reads it)" and every lab job imports it from the repository (clone_lab.known_answers_module), so a change to
SPECS would change the battery under every running agent. Both are therefore staged, as rows 72-73 and 189 staged theirs:
  diag/row196_presentation.patch   evaluator: compile.PRESENTATION_LEVER (default False = HEAD byte for byte: a phase's
      `presentation` field is ignored, as every unknown phase field is today). On: a phase's presentation (integrated |
      split | split-1) is compiled onto its practice ops, levers.yaml gains `presentation` (status approximates), and
      principle `split-attention` stops being logged as a principle with no lever. evaluate.practice then sets the world's
      extraneous elements (item_ext) on every item of the target components for that block only, and restores them
      after it: integrated 0, split 2 (the top of the world's own 0/1/2 scale, "presentation, visual search"), split-1 1
      (a dial). The mapping is judgement: the world has no "two sources to integrate"; it has extraneous elements that
      add to the unautomated elements, so overload lowers the response (GAMMA_R) and the gain (GAMMA_L).
      "EXT_ALL_ROUTES on a design arm" (row 196's proposal) is read as: the lever acts through item_ext, the state the
      rival's switch gates; the rival itself stays a world switch (EXT_ALL_ROUTES 1 for the whole world).
  diag/row196_ka_sa1.patch   known_answers.py: SA1_SPEC, SA1_CONTRASTS and SA1_IN_BATTERY = False (off = the battery as
      it stands). Not applied here; this script builds the same design with known_answers' own builders (sa1_spec) and
      the patch is checked to give the same dict (report: ka_patch_equal).
Row 175 HAS LANDED (DONE 17 Nov: known_answers.PUBLISHED reads ontology/claims.yaml). SA1's size, spread and widening
are read from claims.yaml (the claim split-attention-high-interactivity-ginns-2006, used_by SA1: .78, .30, .25) and
SA1-residual's from the claim split-attention-low-interactivity-ginns-2006 (size .28, its CI's SE .156; widening .25,
judgement as B2's, for expertise coded by material rather than by the learner, SOURCE-CHECKS "Row 196"). Asserted.

WHAT THE CODE SAYS BEFORE ANY RUN (read from world.py at HEAD). In attempt(), n_un += item_ext unless the attempt takes
the chunked route (EXT_ALL_ROUTES 1: always). `route` is set only for composite (hyperedge) items, by a learner who has
discovered the hyperedge's chunk and draws it with probability pK (elements()); a short (single-component) item never
takes the route. The evaluator's practice is short items only. So on any evaluator design, SA1 included, the rival's
switch never acts on a design attempt: base and rival can differ only through the warm world's history (the
curriculum's composite tasks before the design starts). The expertise effect the base does have on short items
(automated components have no unautomated elements, so ext + .3 rarely exceeds capacity 3 + .8 b + growth) is the
rival's too. Both predict integrated > split for novices; what separates them is SA1's discriminating clause, the
residual for learners who have chunked the material, which only a composite design can read:
  SA1-R (a readout, not an evaluator design: the evaluator has no composite-task activity, a hole recorded in the
      report). On the warm world at SA1's start, the hyperedge e: the maths hyperedge whose components are all taught
      (max component <= the taught position) and below the targets, with the most learners who have discovered its
      chunk (w.disc), ties to the lower index. Chunked group: w.disc[:, e] at the start. Two branches: integrated
      (item_ext of e's 10 composite items 0) and split (2); in each, one session of R_ATT = 8 composite attempts per
      learner on e (W.attempt, hints on, session effort drawn once and minus .05 per slot as the evaluator does, no
      quitting), item_ext restored, then the check on e's components (workarounds.test_score_items, 40 items, the
      evaluator's form) immediately and 7 days later (W.decay_to). The rival's literature effect is Ginns's low element
      interactivity d .28 [-.03, .58], k 7 (Table 2, p. 32): the base predicts about zero for the route-takers (its
      residual comes only from chunked learners not drawing the route, 1 - pK), the rival a residual that stays.
  The rival's cost on the route is overload max(0, ext + .3 - capacity); at year 2 capacity is about 3.75 + .8 b, so
      it binds only for learners with b below about -1.8. PRIOR: the rival's residual change is near zero; the floor
      will likely say NOT YET EXPRESSIBLE.

THE BASE. The release base, as rows 89 (diag/row89_summer.py) and 189 (diag/row189_g9_levels.py) set it up:
REL = G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, with harness evaluate.R58_DESIGN_FIX on the evaluator jobs
(sa, ka); the targets readout carries the world constants only (TREL). QUIT_CURVE is world.py's default 0, as rows 89
and 189 used. Rows 72/73's flags are not in world.py and stay off. The rival: EXT = REL + EXT_ALL_ROUTES 1 (TEXT for the
targets).

THE CLONE. lab/clone_lab.py Lab.freeze() at the commit of this file (DEFAULT_FILES); edit/ = HEAD +
diag/row196_presentation.patch. Scratch shared.paths scratch_root()/row196; records kept in diag/out/row196/records/.
Spent seeds only (clone_lab asserts it). Three workers at nice 10, one BLAS thread each.

READOUT `sa` (sa_readout, this file; one warm world per job, N 1000, every arm on a branch). params: lever (sets
compile.PRESENTATION_LEVER; asserted to exist when True), plant (None | PL | IN).
  SA1 (the known answer; sa1_spec): known_answers' builders, population POP (ages 8-11: start year 2 day 181, targets
      maths components 5 and 6, novices on them), content element_interactivity "high" (recorded only). Arms:
      integrated (reference) and split, plus split-1 (dial): L0, then "Worked" = worked_example (assist_share 1.0), one
      session on day 0, 6 per skill, presentation set per arm. end_day 0; checks immediate, delayed_7, delayed_10.
      SA1 = integrated minus split at delayed_10 (Mwangi & Sweller 1998 Exp 2's delay, p. 181), all learners; per seed
      D = mean difference and g = D / sqrt((var_I + var_S) / 2), as known_answers does; mean and seed SE over seeds.
      Beside: delayed_7, immediate, the split-1 dial, practice accuracy, and the TRANSFER clause: the same check form
      read at item distance FAR_DIST .3 (the middle of the world's applied-item distance, uniform .1-.5; WA._score's
      dist argument, on the check's own discarded branch), expectation about 0 at ages 9-10 (Mwangi Exp 2 d .04).
  SA1-R as above. Per seed residual D_R = integrated minus split at delayed_7 in the chunked group, g_R likewise;
      immediate, practice accuracy and the other learners beside.

SIZES (from claims.yaml, asserted): SA1 (.78, .30, .25); SA1-R (.28, .156, .25). z = (g - size) /
sqrt(spread^2 + widening^2 + se_g^2), known_answers.unc's rule.

DETECTION FLOOR (nothing is read unless N0-N3 pass: "FLOOR FAIL: NOT READ", fixed by a dated amendment):
  N0  NULL: edit/ equals head/ by digest on seed 0 with the lever off, on `sa` (spec base) and on the KA battery
      (Readout.ka, spec base): the patch is inert while off.
  N1  REPRODUCTION: the KA battery under REL, seed 0, equals rows 72-73's kept REL record by digest
      (diag/out/row72-73/records/ka-n400/edit/REL/seed0.json): the base is the release base.
  N2  THE LEVER TAKES AND IS OFF WHEN OFF: under REL, seed 0, the plan carries each arm's presentation on its practice
      ops and SA1's three arm digests are pairwise distinct; on head/'s base run (lever off) integrated and split are
      identical per learner (the field is ignored).
  N3  CHUNKED LEARNERS EXIST: at least 30 learners in SA1-R's chunked group on every seed under REL and EXT; else SA1-R
      is BLIND on that spec.
  SA1-R's own floor (SA1-R readings are not read unless FP1, FP3 and RES pass; failing, SA1-R is BLIND):
  FP1 PLANT, sized like the rival's: on the split branch, after practice and before the checks, every chunked learner
      loses DELTA = .36 of the session's own gain on e's components (theta -= DELTA x max(0, theta - theta at the arm's
      start)). DELTA is the rival's residual as a share of the novice effect in its own source (.28 / .78, Ginns Table 2;
      judgement in the mapping from effect share to gain share). PL minus REL on D_R (delayed_7) must be "+" at 3
      paired SE (seeds 0-5).
  FP3 INERT, a change the readout truly cannot read: the same operation, size and branch, applied to the learners NOT in
      the chunked group. Row 189 found the check reads every component of a learner through the dense growth coupling
      (limit = k_tilde + theta M^T), so an inert on other components is not inert; here the inert changes other
      LEARNERS, and every quantity the check and decay_to read is per learner (no peer path inside a branch at check
      time; test_score's draws are fixed in number). IN minus REL on D_R (immediate and delayed_7) must not be named at
      3 SE; expected exactly 0 per seed (the largest absolute difference is reported).
  RES RESOLUTION AT THE RIVAL'S SIZE: 3 x the seed SE of (g_R under PL minus g_R under REL) must be at most .28.

READINGS (on spent seeds 0-5, N 1000; every sign read with its direction: integrated minus split, "+" = split costs).
  SA1 under REL (the known answer on the release base; it does not decide the rival: both predict "+"):
    "SA1 (REL): SIGN AND SIZE: g <g> (SE <se>), z <z>"      D "+" at 2 seed SE (the battery's sign rule) and |z| <= 3
    "SA1 (REL): SIGN, SIZE SHORT|SIZE OVER: g <g>, z <z>"    D "+" at 2 SE, z < -3 or > 3
    "SA1 (REL): WRONG SIGN: ..." (D "-" at 2 SE) / "SA1 (REL): NO CLEAR SIGN: ..." (otherwise)
    Beside: the transfer clause ("TRANSFER ABOUT 0" if |g_far| <= .2, else "TRANSFER NOT ABOUT 0"), the dial, and SA1
    under EXT (the rival's change on SA1, paired, at 3 SE: expected 0, history only).
  EXPRESSIBILITY (PLAYBOOK 12.2 step 2a; row 72's rule with the size clause), on SA1-R: change = D_R(EXT) - D_R(REL)
    paired by seed, at 3 SE; z_EXT of g_R(EXT) against SA1-R's size.
    "ROW 196: IS THE BASE ON SA1-R" if every SA1-R digest under EXT equals REL's;
    "ROW 196: EXPRESSIBLE: SA1-R g <g> (z <z>), change <D> (SE <se>)"             change "+" and |z_EXT| <= 3;
    "ROW 196: SIGN EXPRESSED, SIZE MISSED: SA1-R g <g> (z <z>), change ..."        change "+", |z_EXT| > 3;
    "ROW 196: NOT YET EXPRESSIBLE: SA1-R change <D> (SE <se>)[; WRONG DIRECTION]"   otherwise;
    "ROW 196: NOT YET EXPRESSIBLE (SA1-R BLIND: <which floor>)"                     when N3, FP1, FP3 or RES fails.
    On SA1 itself the rival cannot be expressible by construction (no design attempt takes the route); reported as
    "ROW 196 ON SA1: THE SWITCH DOES NOT REACH A SHORT ITEM; change <D> (SE <se>) is history only".
  SCREEN (only if EXPRESSIBLE or SIGN EXPRESSED, SIZE MISSED; else not run). Rows 72-73's rules and code
    (diag/row72_73_switches.tgt_read, ka_beside with no own contrast, verdict): 33 targets (Readout.targets, N 1500,
    seeds 0-3) TEXT against TREL; KA B1-B9 (seeds 0-5) EXT against REL. Floor first: targets base head = edit by digest
    (seed 0) and TREL = row 219's kept TVbcR by digest (seeds 0-3); failing, "FLOOR FAIL: NOT READ".
    "TESTED: DISFAVOURED: <what moved away, change, SE>"  any target or KA contrast AWAY at 3 paired SE;
    "TESTED: FAVOURED: SA1-R g <g> (z <z>) against the base's <g0> (z <z0>); nothing away"   none away, |z_EXT| <= 3 and
        |z_REL| > 3 on SA1-R (the rival meets the discriminating clause the base misses);
    "OPEN: NEEDS A JOINT FIT: leans to the rival on <toward>; to the base on <away 2-3 SE>"   none away, some target
        TOWARD at 3 SE;
    "OPEN: NEEDS A TARGET: nothing moves at 3 SE"   otherwise.
  STATE for the work queue: a rival NOT YET EXPRESSIBLE keeps that state with its next action (a composite-task lever or a
    capacity-bound reading); the screen's verdict otherwise. CAVEAT carried on every verdict: the rival is read at its
    own setting on a base whose dials were fitted without it.
  PRIORS (written before any run): SA1 under REL "+" and large (split adds 2 elements to novices already near capacity:
    overload about 2 more, so the gain falls by about exp(-1.2)); probably SIZE OVER at delayed_10. Transfer not about 0
    (the world's far items read the same theta). SA1-R: base residual small and positive (1 - pK of the chunked
    learners pay); the rival's change within 3 SE of 0: NOT YET EXPRESSIBLE (capacity), so no screen.

PLACEMENT (section 11; local only; the limit is the bash cgroup's 13,674 MB).
  | job | per unit (source) | peak memory | count | core-min |
  | sa, N 1000 | about 30-45 s (estimate: a warm world to year 2 day 181 at 2.5 x N 400; row 189's level readout ~10 s at N
  |   400 for 5 arms) | about .8 GB (2.5 x row 219's .37 GB) | 2 null + 6 REL + 6 PL + 6 IN + 6 EXT = 26 | about 20 |
  | KA, N 400 | 15-19 s (h1-memory, h4-ablation-arms) | .4 GB | 2 null + 1 N1 (+ 12 if screened) | 1 (5) |
  | targets, N 1500 | 77-125 s (h4-ablation-arms) | .4 GB | screen only: 2 + 4 + 4 = 10 | about 17 |
  At most about 45 core-minutes, about 15-20 minutes wall at 3 workers, under the one-hour line; 3 x .8 GB against
  13.7 GB. Launched detached at nice 10, a tracked watcher beside it; resumable (clone_lab skips finished records).

    LDA_SCRATCH_DIR=<scratch> python3 diag/row196_split_attention.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row196_split_attention.py go [hours]   # floor, reads, screen
    LDA_SCRATCH_DIR=<scratch> python3 diag/row196_split_attention.py report                  # diag/out/row196/report.json
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row196"
OUT = HERE / "out" / "row196"
KEEP = OUT / "records"
PATCH = HERE / "row196_presentation.patch"
KA_PATCH = HERE / "row196_ka_sa1.patch"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
SEEDS = [0, 1, 2, 3, 4, 5]
TGT_SEEDS = [0, 1, 2, 3]
N_SA = 1000
K3 = 3.0
R_ATT = 8
DELTA = 0.36
FAR_DIST = 0.3
MIN_CHUNKED = 30
FORM = 9101
DF = {"evaluate.R58_DESIGN_FIX": True}
REL = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
EXT = {**REL, "EXT_ALL_ROUTES": 1}
SPECS = {"REL": {"set": dict(REL), "harness": dict(DF)}, "EXT": {"set": dict(EXT), "harness": dict(DF)},
         "TREL": {"set": dict(REL)}, "TEXT": {"set": dict(EXT)}}
ROW72_KA = HERE / "out" / "row72-73" / "records" / "ka-n400" / "edit" / "REL"
ROW219_TR = HERE / "out" / "row219" / "records" / "targets-n1500" / "edit" / "TVbcR"
CHECKS = ("immediate", "delayed_7", "delayed_10")
SA1_ARMS = ("integrated", "split", "split-1")


def sizes():
    """SA1 and SA1-residual from ontology/claims.yaml (row 175's single source)."""
    import yaml
    Y = yaml.safe_load((WM / "ontology" / "claims.yaml").read_text())
    c = {x["id"]: x for x in Y["claims"]}
    hi = c["split-attention-high-interactivity-ginns-2006"]
    u = [x for x in hi["used_by"] if x.get("ref") == "SA1"][0]
    lo = c["split-attention-low-interactivity-ginns-2006"]
    assert any(x.get("ref") == "SA1-residual" for x in lo["used_by"])
    sa1 = (float(u["size"]), float(u["spread"]), float(u["widening"]), "claims.yaml " + hi["id"] + " used_by SA1")
    sar = (float(lo["size"]["value"]), float(lo["size"]["se"]), 0.25,
           "claims.yaml " + lo["id"] + " (size, CI's SE); widening .25 judgement (material-coded expertise)")
    assert sa1[:3] == (0.78, 0.30, 0.25) and sar[:3] == (0.28, 0.156, 0.25), (sa1, sar)
    return {"SA1": sa1, "SA1-R": sar}


def sa1_spec(KA):
    def arm(name, pres, ref=False):
        return KA._arm(name, [KA.L0, KA._ph("Worked", "worked_example", [0], 6, assist_share=1.0, presentation=pres)],
                       ref=ref)
    s = KA._spec("SA1-split-attention", [arm("integrated", "integrated", ref=True), arm("split", "split"),
                                         arm("split-1", "split-1")], 0, [7, 10])
    s["content"]["element_interactivity"] = "high"
    return s


def rd(name):
    return {"sa": Readout.custom("row196_split_attention:sa_readout", {"n": N_SA, "lever": True, "plant": None},
                                 name=f"sa-n{N_SA}"),
            "sa0": Readout.custom("row196_split_attention:sa_readout", {"n": N_SA, "lever": False, "plant": None},
                                  name=f"sa0-n{N_SA}"),
            "pl": Readout.custom("row196_split_attention:sa_readout", {"n": N_SA, "lever": True, "plant": "PL"},
                                 name=f"sa-pl-n{N_SA}"),
            "in": Readout.custom("row196_split_attention:sa_readout", {"n": N_SA, "lever": True, "plant": "IN"},
                                 name=f"sa-in-n{N_SA}"),
            "ka": Readout.ka(), "tgt": Readout.targets()}[name]


def lab():
    return Lab(SCR / "lab", keep=KEEP)


# ------------------------------------------------------------------------------------------------ job side
def _ms(v):
    import numpy as np
    v = np.asarray(v, float)
    return [float(np.nanmean(v)), float(np.nanvar(v))]


def sa_readout(root, spec, seed, params):
    import numpy as np
    import clone_lab as CLj
    KA = CLj.known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CLj._assert_tree(root)
    CLj._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W, "compile": C}, spec)
    n = int(params.get("n", N_SA))
    W.N_LEARNERS = n
    WA.install_hints_switch(W)
    if params.get("lever"):
        assert hasattr(C, "PRESENTATION_LEVER"), "lever asked on a tree without the row 196 patch"
        C.PRESENTATION_LEVER = True
    assert not WA.R30_CHECK_MEM
    plant = params.get("plant")
    assert plant in (None, "PL", "IN")
    plan = C.compile_design(sa1_spec(KA), C.load_levers())
    pres_ops = {a["name"]: sorted({str(op.get("presentation")) for s in a["sessions"] for op in s["ops"]
                                   if op["op"] == "practice"}) for a in plan["arms"]}
    w = W.build(seed)
    while w.day < plan["start"]["day"]:
        W.school_day(w)
    targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]

    # ---- SA1 through the evaluator, the far (transfer) form read on each check's own branch
    far = []
    orig = WA.test_score_items

    def far_score(W_, c, comps):
        pool = np.asarray(comps)
        f = np.random.default_rng(FORM)
        k1 = pool[f.integers(0, len(pool), size=40)]
        item = k1 * W_.ITEMS_PER_COMP + f.integers(0, W_.ITEMS_PER_COMP, size=40)
        k = np.broadcast_to(k1, (n, 40))
        delta = np.broadcast_to(c.delta_item[item], (n, 40))
        a_it = np.broadcast_to(c.item_a[item], (n, 40)) if W_.OBS_2PL else None
        return WA._score(W_, c, W_.MATHS, k, delta, a_it, FORM, "cr", FAR_DIST, True, False, 4, pool)

    def wrapped(W_, c, d, comps, *a, **kw):
        near = orig(W_, c, d, comps, *a, **kw)
        far.append(np.asarray(far_score(W_, c, comps), float))  # after the near check, on the same discarded branch
        return near

    WA.test_score_items = wrapped
    sa1 = {}
    try:
        for a in plan["arms"]:
            far.clear()
            o = E.run_arm(W, W.branch(w), a, plan, targets, seed)
            assert len(far) == len(CHECKS), len(far)
            o["far"] = {ck: x.tolist() for ck, x in zip(CHECKS, far)}
            sa1[a["name"]] = o
    finally:
        WA.test_score_items = orig

    # ---- SA1-R: composite practice on the most-chunked taught hyperedge below the targets
    q_now = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP)
    cand = [e for e, (dd, comps) in enumerate(w.hyper)
            if dd == W.MATHS and max(comps) <= W.comp(W.MATHS, q_now) and max(comps) < min(targets)]
    counts = {e: int(w.disc[:, e].sum()) for e in cand}
    e = max(cand, key=lambda x: (counts[x], -x))
    comps = list(w.hyper[e][1])
    grp = w.disc[:, e].copy()
    n_short = W.K * W.ITEMS_PER_COMP
    items = slice(n_short + e * W.COMPOSITE_ITEMS, n_short + (e + 1) * W.COMPOSITE_ITEMS)
    every = np.arange(n)
    sar = {}
    for arm, ext in (("integrated", 0), ("split", 2)):
        b = W.branch(w)
        ext0 = b.item_ext.copy()
        b.item_ext[items] = ext
        tau = W.effort(b, every, W.MATHS)
        th0 = b.theta[:, comps].copy()
        corr = np.zeros(n)
        for r in range(R_ATT):
            corr += W.attempt(b, every, W.MATHS, np.full(n, -1), np.full(n, e), tau=tau - 0.05 * r, log=True)
        b.item_ext[:] = ext0
        if plant and arm == "split":
            sel = np.flatnonzero(grp if plant == "PL" else ~grp)
            th = b.theta[np.ix_(sel, comps)]
            b.theta[np.ix_(sel, comps)] = th - DELTA * np.maximum(0.0, th - th0[sel])
        imm = WA.test_score_items(W, W.branch(b), W.MATHS, comps, n_items=40, form=FORM)
        c = W.branch(b)
        W.decay_to(c, W.calendar(b.day) + 7)
        d7 = WA.test_score_items(W, c, W.MATHS, comps, n_items=40, form=FORM)
        sar[arm] = {"immediate": np.asarray(imm, float).tolist(), "delayed_7": np.asarray(d7, float).tolist(),
                    "acc": (corr / R_ATT).tolist()}
    CLj._assert_tree(root)

    g = {"chunked": grp, "other": ~grp, "all": np.ones(n, bool)}
    s1 = {an: {**{f"{ck}": _ms(o[ck]) for ck in CHECKS}, **{f"far|{ck}": _ms(o["far"][ck]) for ck in CHECKS},
               "practice_accuracy": _ms(o["practice_accuracy"]), "digest": CLj.digest(o)} for an, o in sa1.items()}
    s2 = {an: {f"{x}|{gn}": _ms(np.asarray(o[x])[m]) for x in ("immediate", "delayed_7", "acc") for gn, m in g.items()}
          for an, o in sar.items()}
    return {"stats": {"SA1": s1, "SA1R": s2, "pres_ops": pres_ops,
                      "SA1R_meta": {"edge": e, "comps": comps, "candidates": counts, "n_chunked": int(grp.sum()),
                                    "pK_chunked_mean": float(w.pK[grp, e].mean()) if grp.any() else None}},
            "digest": CLj.digest({"sa1": sa1, "sar": sar}), "sa1_digest": CLj.digest(sa1),
            "sar_digest": CLj.digest(sar),
            "sar_chunked": {an: {x: np.asarray(o[x])[grp].tolist() for x in ("immediate", "delayed_7")}
                            for an, o in sar.items()}}


# ------------------------------------------------------------------------------------------------ driver
def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(PATCH, label="row 196: presentation lever (compile.PRESENTATION_LEVER, default off)")
    L.add_spec("base", {})
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def J(L, r, spec, seeds, tree="edit"):
    return [L.job(rd(r), tree, spec, s, pythonpath=PYPATH) for s in seeds]


def _run(L, jobs, deadline=None):
    r = L.run(jobs, workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _recs(L, r, spec, seeds, tree="edit"):
    x = L.load(rd(r), tree, spec, seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {r} {tree} {spec}"
    return x


def floor_jobs(L):
    jobs = J(L, "sa0", "base", [0], "head") + J(L, "sa0", "base", [0]) + J(L, "ka", "base", [0], "head") + \
        J(L, "ka", "base", [0]) + J(L, "ka", "REL", [0])
    for r in ("sa", "pl", "in"):
        jobs += J(L, r, "REL", SEEDS)
    return jobs + J(L, "sa", "EXT", SEEDS)


def _contrast(rec, part, x, y, key):
    import numpy as np
    s = rec["stats"][part]
    (mx, vx), (my, vy) = s[x][key], s[y][key]
    d = mx - my
    sd = np.sqrt((vx + vy) / 2)
    return d, (d / sd if sd > 0 else float("nan"))


def _series(L, r, spec, part, x, y, key):
    recs = _recs(L, r, spec, SEEDS)
    v = [_contrast(q, part, x, y, key) for q in recs]
    return [a for a, _ in v], [b for _, b in v]


def _z(g, se, sz):
    return (g - sz[0]) / (sz[1] ** 2 + sz[2] ** 2 + se ** 2) ** 0.5


def _gsum(gs, sz):
    p = CL.paired_sign(gs, k=2.0)
    return {"g": p["mean"], "se_g": p["se"], "z": _z(p["mean"], p["se"], sz)}


def floor_report(L):
    f0 = {"sa0": _recs(L, "sa0", "base", [0], "head")[0]["digest"] == _recs(L, "sa0", "base", [0])[0]["digest"],
          "ka": _recs(L, "ka", "base", [0], "head")[0]["digest"] == _recs(L, "ka", "base", [0])[0]["digest"]}
    kept = json.loads((ROW72_KA / "seed0.json").read_text())["digest"]
    f1 = {"ka_REL_seed0_equals_row72": _recs(L, "ka", "REL", [0])[0]["digest"] == kept}
    r0 = _recs(L, "sa", "REL", [0])[0]
    h0 = _recs(L, "sa0", "base", [0], "head")[0]
    dg = {a: r0["stats"]["SA1"][a]["digest"] for a in SA1_ARMS}
    f2 = {"ops_carry_presentation": r0["stats"]["pres_ops"] == {a: [a] for a in SA1_ARMS},
          "arms_distinct": len(set(dg.values())) == 3,
          "off_identical": h0["stats"]["SA1"]["integrated"]["digest"] == h0["stats"]["SA1"]["split"]["digest"],
          "pres_ops": r0["stats"]["pres_ops"]}
    n3 = {sp: [q["stats"]["SA1R_meta"]["n_chunked"] for q in _recs(L, "sa", sp, SEEDS)] for sp in ("REL", "EXT")}
    f3 = {"n_chunked": n3, "edges": {sp: [q["stats"]["SA1R_meta"]["edge"] for q in _recs(L, "sa", sp, SEEDS)]
                                     for sp in ("REL", "EXT")},
          "pass": {sp: min(v) >= MIN_CHUNKED for sp, v in n3.items()}}
    base_ok = all(f0.values()) and all(f1.values()) and f2["ops_carry_presentation"] and f2["arms_distinct"] \
        and f2["off_identical"]
    # SA1-R's own floor
    dR, gR = _series(L, "sa", "REL", "SA1R", "integrated", "split", "delayed_7|chunked")
    dP, gP = _series(L, "pl", "REL", "SA1R", "integrated", "split", "delayed_7|chunked")
    fp1 = CL.paired_sign([p - r for p, r in zip(dP, dR)], k=K3)
    fp3 = {}
    worst = 0.0
    for ck in ("immediate", "delayed_7"):
        a, _ = _series(L, "sa", "REL", "SA1R", "integrated", "split", f"{ck}|chunked")
        b, _ = _series(L, "in", "REL", "SA1R", "integrated", "split", f"{ck}|chunked")
        fp3[ck] = CL.paired_sign([x - y for x, y in zip(b, a)], k=K3)
    for s in SEEDS:
        a = _recs(L, "sa", "REL", [s])[0]["sar_chunked"]
        b = _recs(L, "in", "REL", [s])[0]["sar_chunked"]
        for arm in a:
            for ck in a[arm]:
                worst = max([worst] + [abs(x - y) for x, y in zip(a[arm][ck], b[arm][ck])])
    gse = CL.paired_sign([p - r for p, r in zip(gP, gR)], k=K3)
    res = {"plant_g_change": gse, "three_se": 3 * gse["se"], "pass": 3 * gse["se"] <= 0.28}
    sar_ok = fp1["sign"] == "+" and all(v["sign"] == "0" for v in fp3.values()) and res["pass"]
    blind = [x for x, ok in (("N3 REL", f3["pass"]["REL"]), ("N3 EXT", f3["pass"]["EXT"]), ("FP1", fp1["sign"] == "+"),
                             ("FP3", all(v["sign"] == "0" for v in fp3.values())), ("RES", res["pass"])) if not ok]
    return {"N0_null": f0, "N1_reproduction": f1, "N2_lever": f2, "N3_chunked": f3,
            "FP1_plant": {"change_D_R": fp1, "delta": DELTA},
            "FP3_inert": {**fp3, "max_abs_per_learner_diff": worst}, "RES": res,
            "pass": base_ok, "sa1r_pass": base_ok and not blind, "sa1r_blind": blind,
            "verdict": "FLOOR PASS" if base_ok else "FLOOR FAIL: NOT READ"}


def reads(L, fl):
    import numpy as np
    SZ = sizes()
    out = {}
    # SA1 under REL and EXT
    for sp in ("REL", "EXT"):
        d, g = _series(L, "sa", sp, "SA1", "integrated", "split", "delayed_10")
        ps = CL.paired_sign(d, k=2.0)
        gs = _gsum(g, SZ["SA1"])
        side = {}
        for key in ("immediate", "delayed_7", "far|delayed_10", "far|delayed_7", "practice_accuracy"):
            _, gg = _series(L, "sa", sp, "SA1", "integrated", "split", key)
            side[key] = CL.paired_sign(gg, k=2.0)
        _, g1 = _series(L, "sa", sp, "SA1", "integrated", "split-1", "delayed_10")
        side["dial_split-1_delayed_10"] = CL.paired_sign(g1, k=2.0)
        out[f"SA1_{sp}"] = {"D": ps, **gs, "beside": side}
    r = out["SA1_REL"]
    if r["D"]["sign"] == "+":
        lab_ = ("SIGN AND SIZE" if abs(r["z"]) <= 3 else ("SIGN, SIZE SHORT" if r["z"] < -3 else "SIGN, SIZE OVER"))
    else:
        lab_ = "WRONG SIGN" if r["D"]["sign"] == "-" else "NO CLEAR SIGN"
    out["SA1_label"] = f"SA1 (REL): {lab_}: g {r['g']:+.3f} (SE {r['se_g']:.3f}), z {r['z']:+.2f}"
    gf = r["beside"]["far|delayed_10"]["mean"]
    out["SA1_transfer_label"] = ("TRANSFER ABOUT 0" if abs(gf) <= 0.2 else "TRANSFER NOT ABOUT 0") + f": g_far {gf:+.3f}"
    dE, _ = _series(L, "sa", "EXT", "SA1", "integrated", "split", "delayed_10")
    dR_, _ = _series(L, "sa", "REL", "SA1", "integrated", "split", "delayed_10")
    ch = CL.paired_sign([a - b for a, b in zip(dE, dR_)], k=K3)
    out["SA1_rival_change"] = ch
    out["SA1_rival_label"] = (f"ROW 196 ON SA1: THE SWITCH DOES NOT REACH A SHORT ITEM; change {ch['mean']:+.4f} "
                              f"(SE {ch['se']:.4f}) is history only")
    # SA1-R
    sar = {}
    for sp in ("REL", "EXT"):
        d, g = _series(L, "sa", sp, "SA1R", "integrated", "split", "delayed_7|chunked")
        sar[sp] = {"D": CL.paired_sign(d, k=K3), **_gsum(g, SZ["SA1-R"]), "D_list": d}
        side = {}
        for key in ("immediate|chunked", "acc|chunked", "delayed_7|other", "acc|other", "delayed_7|all"):
            _, gg = _series(L, "sa", sp, "SA1R", "integrated", "split", key)
            side[key] = CL.paired_sign(gg, k=K3)
        sar[sp]["beside"] = side
    out["SA1R"] = sar
    same = all(a["sar_digest"] == b["sar_digest"] for a, b in zip(_recs(L, "sa", "REL", SEEDS), _recs(L, "sa", "EXT", SEEDS)))
    chR = CL.paired_sign([a - b for a, b in zip(sar["EXT"]["D_list"], sar["REL"]["D_list"])], k=K3)
    out["SA1R_change"] = chR
    zE = sar["EXT"]["z"]
    if not fl["sa1r_pass"]:
        lab_ = f"ROW 196: NOT YET EXPRESSIBLE (SA1-R BLIND: {', '.join(fl['sa1r_blind'])})"
        state = "NOT YET EXPRESSIBLE"
    elif same:
        lab_, state = "ROW 196: IS THE BASE ON SA1-R", "IS THE BASE"
    elif chR["sign"] == "+":
        if abs(zE) <= 3:
            lab_, state = (f"ROW 196: EXPRESSIBLE: SA1-R g {sar['EXT']['g']:+.3f} (z {zE:+.2f}), change {chR['mean']:+.4f} "
                           f"(SE {chR['se']:.4f})"), "EXPRESSIBLE"
        else:
            lab_, state = (f"ROW 196: SIGN EXPRESSED, SIZE MISSED: SA1-R g {sar['EXT']['g']:+.3f} (z {zE:+.2f}), change "
                           f"{chR['mean']:+.4f} (SE {chR['se']:.4f})"), "SIGN EXPRESSED, SIZE MISSED"
    else:
        lab_ = f"ROW 196: NOT YET EXPRESSIBLE: SA1-R change {chR['mean']:+.4f} (SE {chR['se']:.4f})" + \
            ("; WRONG DIRECTION" if chR["sign"] == "-" else "")
        state = "NOT YET EXPRESSIBLE"
    out["expressibility"], out["expr_state"] = lab_, state
    for sp in sar:
        sar[sp].pop("D_list")
    return out


def screen_jobs(L):
    return J(L, "tgt", "base", [0], "head") + J(L, "tgt", "base", [0]) + J(L, "tgt", "TREL", TGT_SEEDS) + \
        J(L, "tgt", "TEXT", TGT_SEEDS) + J(L, "ka", "REL", SEEDS) + J(L, "ka", "EXT", SEEDS)


def screen(L, rd_):
    import row72_73_switches as R72
    f = {"N0_targets": _recs(L, "tgt", "base", [0], "head")[0]["digest"] == _recs(L, "tgt", "base", [0])[0]["digest"],
         "N1_TREL_vs_row219": {s: _recs(L, "tgt", "TREL", [s])[0]["digest"] ==
                               json.loads((ROW219_TR / f"seed{s}.json").read_text())["digest"] for s in TGT_SEEDS}}
    f["pass"] = f["N0_targets"] and all(f["N1_TREL_vs_row219"].values())
    if not f["pass"]:
        return {"floor": f, "verdict": "FLOOR FAIL: NOT READ"}
    tg = R72.tgt_read(L, "EXT")
    kb = R72.ka_beside(L, "EXT", None)
    v, leans = R72.verdict(tg, kb)
    sar = rd_["SA1R"]
    if not v.startswith("TESTED: DISFAVOURED"):
        if abs(sar["EXT"]["z"]) <= 3 and abs(sar["REL"]["z"]) > 3:
            v = (f"TESTED: FAVOURED: SA1-R g {sar['EXT']['g']:+.3f} (z {sar['EXT']['z']:+.2f}) against the base's "
                 f"{sar['REL']['g']:+.3f} (z {sar['REL']['z']:+.2f}); nothing away")
        elif leans["toward"]:
            v = ("OPEN: NEEDS A JOINT FIT: leans to the rival on " + ", ".join(leans["toward"]) + "; to the base on " +
                 (", ".join(leans["away_2_3se"]) or "none"))
        else:
            v = "OPEN: NEEDS A TARGET: nothing moves at 3 SE"
    return {"floor": f, "targets": tg, "KA_beside": kb, "verdict": v}


def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    if not _run(L, floor_jobs(L), deadline):
        return print("chunk ended (floor and reads); run go again")
    f = floor_report(L)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], "; SA1-R blind on:", f["sa1r_blind"], flush=True)
    if not f["pass"]:
        return
    r = reads(L, f)
    print(r["expressibility"], flush=True)
    if r["expr_state"] in ("EXPRESSIBLE", "SIGN EXPRESSED, SIZE MISSED"):
        print("screen" if _run(L, screen_jobs(L), deadline) else "chunk ended (screen); run go again", flush=True)


def ka_patch_equal():
    """The staged known_answers patch's SA1_SPEC (its added lines, run with known_answers' builders) equals sa1_spec."""
    KA = CL.known_answers_module()
    lines = [x[1:] for x in KA_PATCH.read_text().splitlines() if x.startswith("+") and not x.startswith("+++")]
    i = next(j for j, x in enumerate(lines) if x.startswith("SA1_SPEC = "))
    k = next(j for j, x in enumerate(lines) if x.startswith("SA1_CONTRASTS = "))
    ns = {"_spec": KA._spec, "_arm": KA._arm, "_ph": KA._ph, "L0": KA.L0}
    exec("\n".join(lines[i:k + 1]), ns)
    return ns["SA1_SPEC"] == sa1_spec(KA)


def report():
    L = lab()
    f = floor_report(L)
    assert ka_patch_equal(), "the staged known_answers patch's SA1 differs from sa1_spec"
    rep = {"what": "row 196 (diag/row196_split_attention.py): a presentation lever (staged patch), the known answer SA1 "
                   "and its discriminating residual SA1-R, and the rival load/extraneous-design's expressibility floor on "
                   "them, on the release base; development evidence on spent seeds and targets",
           "clone_commit": L.meta["commit"], "quit_curve": 0, "sizes": sizes(), "ka_patch_equal": True,
           "floor": f}
    if f["pass"]:
        r = reads(L, f)
        rep["reads"] = r
        rep["screen"] = screen(L, r) if r["expr_state"] in ("EXPRESSIBLE", "SIGN EXPRESSED, SIZE MISSED") else None
        st = rep["screen"]["verdict"] if rep["screen"] else (
            "IS THE BASE" if r["expr_state"] == "IS THE BASE" else
            "NOT YET EXPRESSIBLE (" + r["expressibility"].split(": ", 1)[1] + ")")
        rep["state"] = st
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(json.dumps({k: rep.get("reads", {}).get(k) for k in ("SA1_label", "SA1_transfer_label", "SA1_rival_label",
                                                                 "expressibility")} | {"floor": f["verdict"],
                                                                                       "state": rep.get("state")},
                     indent=1))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "go":
        return go(sys.argv[2] if len(sys.argv) > 2 else None)
    {"setup": setup, "report": report}.get(cmd, lambda: (_ for _ in ()).throw(SystemExit(__doc__)))()


if __name__ == "__main__":
    main()
