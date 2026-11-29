"""
Fix-queue rows 72 and 73 (20 Nov 2026): the two spacing rivals the rival screen's Amendment 3 left NOT YET EXPRESSIBLE,
with their switches carried onto G9 F1's labile level, then re-screened. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT
TARGETS: an expressibility floor and a screen, not a fit, a registration or a flight. This docstring is the
pre-registration; it is committed alone, before any run of this script. No pinned file is edited (world.py, patterns.py,
mechanisms.yaml, targets.yaml, target_registry.py, the flight2 files are untouched); the switches live in
diag/row72_73_lab.patch, applied only to the clone's edit/ tree. Nothing is adopted.

WHY THE SWITCHES MISSED (read from world.py at HEAD before writing this; nothing below re-runs Amendment 3).
  Both switches act only in space(), on the component half-life w.half (KC_HALF about 195 days). A week's forgetting at
  that half-life is (1 + 7/195)^-1, about 3.5% of the gain, so doubling a half-life is invisible at a 7-day check (rows
  52-53). Since row 58 a week's forgetting lives on G9 F1's labile level (theta holds G x ret, ret = exp(-dt / (G9_T1
  (1 + ss))), G9_T1 3.49 days); the release base is Vbc with G9_R102 on: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True,
  G9_R102 1 (storage per event: AR 159.6 x (1 - R) for a success, AS .5 x (1 - R) for a failure, lesson or restudy pass;
  R = .75 ret on the trace, 0 at its first event). Two further reasons, one per rival:
  - v7f (row 72): under AR 159.6 any one successful retrieval adds at least .25 x 159.6 = 40 to ss, so the labile time
    constant passes 140 days and nothing practised is forgotten within a week, massed or spaced. B2 (spaced 2 + 2 against
    massed 4, check a week after the last session) cannot open on the labile level while the base's retrieval storage
    saturates, and v7f's own rule never reaches that level.
  - m1f (row 73): space() acts only on a new-day retrieval of a component retrieved before (last_prac >= 0, gap >= 1).
    B7's pretest is the component's first contact, so M1F is inert on B7 by construction, not merely too small. On the
    labile level the base already treats a failure as a study (rate AS), so "failure as study" is the base there; what
    M1F adds is its weight, EPS_F of a success (out/audit/memory.md section 7), which never reaches G9.

THE FIX (diag/row72_73_lab.patch, world.py; default off, every flag 0 = HEAD byte for byte; read only with G9 1, F1).
  Each rival's own coefficient is carried over as a ratio to the base's success credit on the half-life (SP_G2 2.0),
  times the labile success rate AR (G9_R102_AR under G9_R102): no new free constant at the switch's own setting.
  R72_V7F_LAB 1, with SPACE_RULE v7f (SP_G .15, SP_T 10, v7f's own values): v7f's rule moves to the labile storage,
    kind-blind as v7f is: a new-day retrieval of a component retrieved before adds (SP_G / SP_G2) x AR x (1 - exp(-gap /
    SP_T)) = 11.97 x (1 - exp(-gap / 10)) to ss (gap in days since its last retrieval); every other retrieval event adds
    none (a same-day repeat is a massed repetition, processed deficiently; the first retrieval has no repetition to
    space, as in v7f's half-life rule). Lessons and restudy passes keep F1's storage. The half-life part of v7f stays on.
  R73_M1F_LAB 1, with M1F 1 (EPS_F .15, fixed by its own rule): a failed retrieval that encoded something (gain > 0),
    the answer then shown, adds EPS_F x AR x (1 - R) = 23.94 x (1 - R) to ss instead of AS x (1 - R) (kind 5). The
    half-life part of M1F stays on.
  R72_SCALE and R73_SCALE (default 1, the rival's own ratio) are a dial line only, read beside and deciding nothing.

THE RIVALS' OWN SIZES (step 3; primary sources):
  row 72, B2: Rohrer & Taylor 2007 Exp 1, p. 489: d .62 (SE about .32), already in diag/SOURCE-CHECKS.md and in
    known_answers.PUBLISHED["B2"] (.62, spread .32, widening .25); read from the module.
  row 73, B7: Richland, Kornell & Kao 2009, J Exp Psych: Applied 15(3), 243-257, doi:10.1037/a0016496, Experiment 4
    (one-week delay, the design B7 runs: pretest then study against extended study, equal time), p. 249 and Fig. 4:
    tested-and-bolded 55% (SE 2.0) against bolded-only extended study 45% (SE 3.0), t(156) = 2.8, d = 0.45, n 79 + 79.
    Read from the publisher PDF on 20 Nov 2026 and added to diag/SOURCE-CHECKS.md in the same commit as this file.
    SE of d = sqrt(158 / (79 x 79) + .45^2 / 316) = .1611. Widening .25 (undergraduates reading a prose passage against
    maths at 8-11; the judgement B2 carries). So z_B7 = (g - .45) / sqrt(.1611^2 + .25^2 + se_g^2). The same paper
    (p. 250) reports the Exp 4 effect "comparable" in size to the immediate Exp 3 one and says unsuccessful tests "may not
    slow the rate of forgetting": read beside as D_B7(7 d) - D_B7(immediate) under each spec (a labile-storage form of
    m1f predicts a delay-grown effect; the source does not show one). Reported, deciding nothing.

CLONE. lab/clone_lab.py Lab.freeze() at HEAD with DEFAULT_FILES plus diag/row108_advice.py (the E readout's module is
  imported from diag/ via pythonpath); edit/ = HEAD + diag/row72_73_lab.patch. Scratch shared.paths
  scratch_root()/row72-73; records kept in diag/out/row72-73/records/. Spent seeds only (clone_lab asserts it). Three
  worker processes at nice 10, one BLAS thread each.
SPECS (DF = harness evaluate.R58_DESIGN_FIX, which KA and E jobs carry, as Vbc's KA and row 108's RB did; the T-twin
  carries the world constants only, for the targets readout):
  REL / TREL   the release base: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1 (row 108's RB)
  V0           REL + SPACE_RULE v7f, SP_G .15, SP_T 10 (the screen's v7f switch, as built, on the release base)
  V7F / TV7F   V0 + R72_V7F_LAB 1 (row 72's fixed switch)
  M0           REL + M1F 1, EPS_F .15 (the screen's m1f switch, as built)
  M1F / TM1F   M0 + R73_M1F_LAB 1 (row 73's fixed switch)
  V7Fx, M1Fx   dial line, KA only: R72_SCALE / R73_SCALE x in {q: .25, h: .5, d: 2, f: 4} for V7F and {a: 1/32, b: 1/8,
               h: .5, d: 2} for M1F
  RP55         REL + R55_WE 2 (the E readout's plant, row 108's F2)
READOUTS. KA: Readout.ka() (the battery B1-B9 at known_answers.SPECS, N 400), seeds 0-5. TGT: Readout.targets() (the 33
  C2 rows, N 1500), seeds 0-3. EVS: row108_advice.eva_readout (E1-E13 with learner SDs, N 400; name evs-n400), the 16
  spent seeds 0-16 less 12. Per-seed contrast D and g from each KA record as known_answers does (arm mean difference;
  g = D / sqrt((var_x + var_y) / 2)); the battery's labels and z by clone_lab.ka_table.

FLOOR OF THE INSTRUMENTS (nothing in READS is read unless F0-F3 pass; else "FLOOR FAIL: NOT READ", fixed by a dated
  amendment):
  F0 NULL: edit/ base equals head/ base by digest on KA, TGT and EVS, seed 0 (every flag off is HEAD byte for byte).
  F1 REPRODUCTION: EVS REL seeds 0 and 1 equal row 108's kept RB records (diag/out/row108-advice/records/evs-n400/edit/
     RB) by digest; TGT TREL seeds 0-3 equal row 219's kept TVbcR records (diag/out/row219/records/targets-n1500/edit/
     TVbcR) by digest. (KA under REL is compared with row 102's chosen point beside, deciding nothing: the B5 design
     has changed since, Source Amendment 3.)
  F2 PLANT ON THE E READOUT: RP55 against REL, seeds 0-7: E6's paired change > 0 at 3 paired SE (row 108 F2's plant).
  F3 THE SWITCHES TAKE: on KA seed 0, V7F's digest differs from V0's and M1F's from M0's.

EXPRESSIBILITY FLOOR (step 4; per row; Amendment 3's rule with the size clause):
  The rival's own answer, paired by seed 0-5 against REL: change in D (spec minus REL) with its paired SE, and the
  spec's g with z against the size above. EXPRESSIBLE when the change is > 0 at 3 paired SE AND |z| <= 3. Labels:
    "ROW 72: EXPRESSIBLE: B2 g <g> (z <z>), change <D> (SE <se>)"           / likewise "ROW 73: EXPRESSIBLE: B7 ..."
    "ROW 72: SIGN EXPRESSED, SIZE MISSED: B2 g <g> (z <z>)"                  (change clear, |z| > 3)
    "ROW 72: STILL NOT EXPRESSIBLE: change <D> (SE <se>)"                    (change not clear at 3 SE, or negative)
  Beside: V0 and M0 against REL (the as-built switches on the release base: expected unmoved, the reason above), and the
  dial line (g and z per scale), which says what size the form can reach; neither decides.
  OFF IS BYTE-IDENTICAL: F0 (every flag off equals HEAD on all three readouts).

RE-SCREEN (step 5; read only for a rival whose floor is EXPRESSIBLE or SIGN EXPRESSED, SIZE MISSED; else its screen is
  not run and the row stays NOT YET EXPRESSIBLE with the switch's diagnosis). Rival spec against REL, paired by seed:
  33 targets (seeds 0-3): per key change, paired SE, band move (clone_lab.side_effects with fit-config bands). A key
    moves AWAY when it moves away from its band (or out of it) with |change| >= 3 paired SE; TOWARD likewise.
  E1-E13 (16 seeds): per comparison change and paired SE; a SIGN FLIP when REL's and the rival's E each have a sign
    clear at 3 SE (one-sample over seeds) and the signs differ; a MOVE when the change is clear at 3 paired SE.
  KA B1-B9 beside (seeds 0-5): toward/away from each contrast's expectation at 3 paired SE (h1_memory's rule at k 3),
    the rival's own contrast excepted.
  VERDICT per rival (Amendment 3's vocabulary; thresholds report, they do not discard):
    "TESTED: DISFAVOURED: <keys away, change, SE>"   any target or KA contrast AWAY at 3 paired SE
    "CANNOT TELL: <leans>"                            none away; leans listed: targets TOWARD at 3 SE ("lean to the
                                                      rival") and keys away at 2-3 SE ("lean to the base")
  CAVEAT carried on every verdict: the rival is read at its own constants on a base whose G9 dials (AR, AS, P13's
  calibration) were fitted with the base's storage rule; a rival refitted on those dials could read differently
  (a joint fit is row 31's ensemble, not this). If the floor's size was missed, the screen reads the sign-expressed form
  and says so.
  PRIORS (written before any run): row 72: B2 opens (the massed arm keeps only the lesson's storage, ss .5, about 26% of
    its labile gain at a week; the spaced arm about 60-75%), so EXPRESSIBLE or SIZE OVER; with the base's retrieval
    storage gone the labile level forgets over the summer, so P13_summer_loss moves away and B1 falls: likely
    DISFAVOURED. Row 73: B7 rises (a pretest's failures store about 24 against .5), likely SIZE OVER at scale 1
    (expressible at a smaller scale on the dial line); failures are rare in school-year practice at the release base,
    so the targets move little: likely CANNOT TELL; the delay read beside likely shows a delay-grown effect the source
    does not.

PLACEMENT (section 11; local only, no rented compute). Measured per job on this
  container from kept records: KA about 15-19 s (diag/out/h1-memory/records/ka-n400, h4-ablation-arms), TGT 77-125 s
  (h4-ablation-arms, h1-memory TVbc), EVS about 57-58 s (h1-memory evals); peak about 370 MB per job (row 219). Limit:
  the bash cgroup's 13,674 MB; 3 workers x about .4 GB. Jobs: KA 5 x 6 + 8 x 6 + 2 = 80 (about 25 min of one core),
  TGT 3 x 4 + 2 = 14 (about 29 min), EVS 3 x 16 + 8 + 2 = 58 (about 56 min): about 110 core-minutes, about 40 minutes
  wall at 3 workers, under the one-hour line. Launched detached at nice 10, a tracked watcher beside it.

AMENDMENT 1 (20 Nov 2026, 03:10 Denver, written after the expressibility reads of KA and before any run below; the
  screen of M1F was running and none of its target or E records had been read). WHAT WAS SEEN: row 72's fixed switch
  leaves B2 unmoved at every scale (change -.0056, SE .0021 at scale 1; z about -1.5 throughout the dial line .25-4),
  so by the rule above row 72 reads STILL NOT EXPRESSIBLE, and that label stands. An exploratory look at the B2 arms
  (one seed, N 400, outside the lab, not a result: scratch diag72b.py) found why: all three arms end with the same
  labile storage (ss 6.53) because the lesson sets last_prac, so the massed arm's day-7 session is itself a new-day
  repetition a week after the lesson and earns v7f's full week credit, exactly as the spaced arm's day-7 session does;
  v7f's half-life rule gives every arm the same credit for the same reason (half 177 in each). Under v7f's own rule the
  battery's B2 design is symmetric, so it cannot show this rival.
  THE SOURCE'S DESIGN IS NOT THE BATTERY'S. Rohrer & Taylor 2007 Exp 1 (pp. 486-487, Fig. 2a; read from the PDF 20 Nov
  2026 and added to diag/SOURCE-CHECKS.md with this amendment): every student saw the tutorial at the start of session 1
  and did the first practice set immediately; Massers did both sets in session 1, right after the tutorial, and were
  tested in session 2 (one week later); Spacers did set 1 in session 1 and set 2 in session 2, and were tested in
  session 3 (one week after their last problem). known_answers.SPECS["B2"] instead puts the massed set on day 7, a week
  after the lesson, and checks both arms on day 14. That is a known-answer design question for David (a source
  amendment like Source Amendment 3 for B5), not decided here; known_answers.py is not edited.
  THE AMENDED READ (beside the registered one, deciding row 72's expressibility on the source's design only as a
  labelled amendment): B2RT, two component designs run per seed on the same warm world, known_answers' arms and phase
  builders: B2RT-massed (lesson, then "Massed 4" retrieval on day 0; end_day 0; check delayed_7) and B2RT-spaced
  (lesson, then "Spaced 2+2" retrieval on days 0 and 7; end_day 7; check delayed_7). D = spaced minus massed at
  delayed_7, g = D / sqrt((var_s + var_m) / 2) per seed, as for every contrast here. Readout Readout.ka(specs=B2RT,
  name "ka-b2rt-n400"), seeds 0-5, specs REL, V0, V7F and the four V7F dial points. Size clause: B2's published (.62,
  .32, .25) from the module, which is R&T's own design. Labels as above, prefixed "ROW 72 (AMENDMENT 1, SOURCE DESIGN):".
  If that label is EXPRESSIBLE or SIGN EXPRESSED, SIZE MISSED, V7F is screened as registered above (33 targets seeds
  0-3, E1-E13 on the 16 seeds, KA B1-B9 beside), with the verdict rule above; its own contrast for the beside KA is
  B2. Priors: REL B2RT about +.05 to +.15 (the massed arm's labile gain fades in a week, the spaced arm's is refreshed
  on day 7 under F1's credit), V7F larger; the screen as the registered prior for row 72 (B1 already reads -.16 under
  V7F on the battery, a KA-AWAY, so DISFAVOURED is likely).

    LDA_SCRATCH_DIR=<scratch> python3 diag/row72_73_switches.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row72_73_switches.py go [hours]   # floor, then reads; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/row72_73_switches.py report                  # diag/out/row72-73/report.json
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row72_73_switches.py go_a1 [hours] # Amendment 1; resumable
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, DEFAULT_FILES, WMREL, side_effects, fit_config_bands, ka_table  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row72-73"
OUT = HERE / "out" / "row72-73"
KEEP = OUT / "records"
PATCH = HERE / "row72_73_lab.patch"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
KA_SEEDS = [0, 1, 2, 3, 4, 5]
TGT_SEEDS = [0, 1, 2, 3]
EVS_SEEDS = [s for s in range(17) if s != 12]
PLANT_SEEDS = list(range(8))
K3 = 3.0
DF = {"evaluate.R58_DESIGN_FIX": True}
REL = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
V0 = {**REL, "SPACE_RULE": "v7f", "SP_G": 0.15, "SP_T": 10.0}
M0 = {**REL, "M1F": 1, "EPS_F": 0.15}
WORLDS = {"REL": REL, "V0": V0, "V7F": {**V0, "R72_V7F_LAB": 1}, "M0": M0, "M1F": {**M0, "R73_M1F_LAB": 1},
          "RP55": {**REL, "R55_WE": 2}}
V_DIAL = {"q": .25, "h": .5, "d": 2.0, "f": 4.0}
M_DIAL = {"a": 1 / 32, "b": 1 / 8, "h": .5, "d": 2.0}
WORLDS.update({f"V7F{k}": {**WORLDS["V7F"], "R72_SCALE": v} for k, v in V_DIAL.items()})
WORLDS.update({f"M1F{k}": {**WORLDS["M1F"], "R73_SCALE": v} for k, v in M_DIAL.items()})
SPECS = {k: {"set": dict(v), "harness": dict(DF)} for k, v in WORLDS.items()}
for _k in ("REL", "V7F", "M1F"):  # the targets readout passes set as OVERRIDE (repr), so a string goes by override
    _w = dict(WORLDS[_k])
    _o = [f"SPACE_RULE={_w.pop('SPACE_RULE')}"] if "SPACE_RULE" in _w else []
    SPECS["T" + _k] = {"set": _w, **({"override": _o} if _o else {})}
RIVALS = {"spacing/v7f-deficient-processing": ("V7F", "V0", "B2", 72), "spacing/m1f-failure-as-study": ("M1F", "M0", "B7", 73)}
B7_PUB = (0.45, 0.1611, 0.25, "Richland, Kornell & Kao 2009 Exp 4 (1-week delay), p. 249, Fig. 4: d .45; SE of d .1611; "
                               "widening .25 judgement (undergraduate prose against maths at 8-11)")
KA_DESIGN = {"B1": ("B1", "retrieval", "restudy", "delayed_7"), "B2": ("B2", "spaced", "heavy_massed", "delayed_7"),
             "B3": ("B2", "heavy_massed", "light_massed", "delayed_7"), "B7": ("B7", "pretest", "extended_study", "delayed_7"),
             "B7_0d": ("B7", "pretest", "extended_study", "immediate")}
ROW108_RB = HERE / "out" / "row108-advice" / "records" / "evs-n400" / "edit" / "RB"
ROW219_TR = HERE / "out" / "row219" / "records" / "targets-n1500" / "edit" / "TVbcR"
ROW102_KA = HERE / "out" / "row102-g9fit" / "records" / "ka-n400" / "edit" / "ar+3_as-1_s4_r75"

_RD = {}


def rd(name):
    if not _RD:
        KA = CL.known_answers_module()
        b2rt = {"B2RT-massed": KA._spec("B2RT-massed", [KA._arm("massed", [KA.L0, KA._ph("Massed 4", "retrieval", [0], 4)],
                                                                  ref=True)], 0, [7]),
                "B2RT-spaced": KA._spec("B2RT-spaced", [KA._arm("spaced", [KA.L0, KA._ph("Spaced 2+2", "retrieval", [0, 7], 2)],
                                                                  ref=True)], 7, [7])}
        _RD.update({"ka": Readout.ka(), "tgt": Readout.targets(),
                    "evs": Readout.custom("row108_advice:eva_readout", {}, name="evs-n400"),
                    "b2rt": Readout.ka(specs=b2rt, name="ka-b2rt-n400")})
    return _RD[name]


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze(extra_files=[f"{WMREL}/diag/row108_advice.py"])
    L.apply_patch(PATCH, "row72_73_lab.patch")
    L.add_spec("base", {})
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def J(L, r, spec, seeds, tree="edit"):
    return [L.job(rd(r), tree, spec, s, pythonpath=PYPATH) for s in seeds]


def floor_jobs(L):
    jobs = []
    for r in ("ka", "tgt", "evs"):
        jobs += J(L, r, "base", [0], "head") + J(L, r, "base", [0])
    jobs += J(L, "evs", "REL", [0, 1]) + J(L, "tgt", "TREL", TGT_SEEDS)
    jobs += J(L, "evs", "REL", PLANT_SEEDS) + J(L, "evs", "RP55", PLANT_SEEDS)
    jobs += J(L, "ka", "V0", [0]) + J(L, "ka", "V7F", [0]) + J(L, "ka", "M0", [0]) + J(L, "ka", "M1F", [0])
    return jobs


def expr_jobs(L):
    sp = ["REL", "V0", "V7F", "M0", "M1F"] + [f"V7F{k}" for k in V_DIAL] + [f"M1F{k}" for k in M_DIAL]
    return [j for s in sp for j in J(L, "ka", s, KA_SEEDS)]


def screen_jobs(L, which):
    jobs = J(L, "tgt", "TREL", TGT_SEEDS) + J(L, "evs", "REL", EVS_SEEDS)
    for spec in which:
        jobs += J(L, "tgt", "T" + spec, TGT_SEEDS) + J(L, "evs", spec, EVS_SEEDS)
    return jobs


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


def _ps(vals, k=K3):
    return CL.paired_sign(vals, k=k)


def floor_report(L):
    f0 = {r: _recs(L, r, "base", [0], "head")[0]["digest"] == _recs(L, r, "base", [0])[0]["digest"]
          for r in ("ka", "tgt", "evs")}
    f1 = {}
    for s in (0, 1):
        f1[f"evs|REL|s{s}"] = _recs(L, "evs", "REL", [s])[0]["digest"] == json.loads(
            (ROW108_RB / f"seed{s}.json").read_text())["digest"]
    for s in TGT_SEEDS:
        f1[f"tgt|TREL|s{s}"] = _recs(L, "tgt", "TREL", [s])[0]["digest"] == json.loads(
            (ROW219_TR / f"seed{s}.json").read_text())["digest"]
    a = {r["seed"]: r["stats"]["E"]["E6"] for r in _recs(L, "evs", "REL", PLANT_SEEDS)}
    b = {r["seed"]: r["stats"]["E"]["E6"] for r in _recs(L, "evs", "RP55", PLANT_SEEDS)}
    p = _ps([b[s] - a[s] for s in PLANT_SEEDS])
    f2 = {"E6_change": p["mean"], "paired_se": p["se"], "pass": p["sign"] == "+"}
    d = {sp: _recs(L, "ka", sp, [0])[0]["digest"] for sp in ("V0", "V7F", "M0", "M1F")}
    f3 = {"V7F_differs_from_V0": d["V7F"] != d["V0"], "M1F_differs_from_M0": d["M1F"] != d["M0"]}
    ok = all(f0.values()) and all(f1.values()) and f2["pass"] and all(f3.values())
    return {"F0_null": f0, "F1_reproduction": f1, "F2_plant": f2, "F3_switches_take": f3, "pass": ok,
            "verdict": "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"}


# ------------------------------------------------------------------------------------------------ known answers
def _contrast(rec, cid):
    des, x, y, chk = KA_DESIGN[cid]
    s = rec["stats"]["summary"][des]
    a, b = s[x][f"{chk}|all"], s[y][f"{chk}|all"]
    return a[0] - b[0], (a[0] - b[0]) / math.sqrt((a[1] + b[1]) / 2)


def ka_read(L, spec, ref="REL"):
    """The rival's own contrast and the beside reads, per seed, paired against ref."""
    import numpy as np
    KA = CL.known_answers_module()
    ra, rb = _recs(L, "ka", ref, KA_SEEDS), _recs(L, "ka", spec, KA_SEEDS)
    out = {}
    for cid in KA_DESIGN:
        da = np.array([_contrast(r, cid) for r in ra])
        db = np.array([_contrast(r, cid) for r in rb])
        ch = _ps(db[:, 0] - da[:, 0])
        g, se_g = float(db[:, 1].mean()), float(db[:, 1].std(ddof=1) / math.sqrt(len(db)))
        pub = KA.PUBLISHED.get("B2") if cid == "B2" else (B7_PUB if cid == "B7" else None)
        z = (g - pub[0]) / math.sqrt(pub[1] ** 2 + pub[2] ** 2 + se_g ** 2) if pub else None
        out[cid] = {"D": float(db[:, 0].mean()), "g": g, "se_g": se_g, "g_ref": float(da[:, 1].mean()),
                    "change_D": ch["mean"], "se": ch["se"], "sign_3se": ch["sign"], "z": z,
                    "published": list(pub[:3]) if pub else None, "g_per_seed": db[:, 1].tolist()}
    d7 = np.array([_contrast(r, "B7")[0] - _contrast(r, "B7_0d")[0] for r in rb])
    out["B7_delay_growth"] = {"D7_minus_D0": float(d7.mean()), "se": float(d7.std(ddof=1) / math.sqrt(len(d7)))}
    return out


def expr_label(row, cid, r):
    if r["sign_3se"] != "+":
        return f"ROW {row}: STILL NOT EXPRESSIBLE: change {r['change_D']:+.4f} (SE {r['se']:.4f})"
    if abs(r["z"]) <= 3:
        return (f"ROW {row}: EXPRESSIBLE: {cid} g {r['g']:+.3f} (z {r['z']:+.2f}), change {r['change_D']:+.4f} "
                f"(SE {r['se']:.4f})")
    return f"ROW {row}: SIGN EXPRESSED, SIZE MISSED: {cid} g {r['g']:+.3f} (z {r['z']:+.2f})"


EXPECT = {"B1": "+", "B2": "+", "B3": "null", "B4": "null", "B5": "+", "B6_novice": "+", "B6_reversal": "-", "B7": "+",
          "B8": "-0", "B9": "-"}


def ka_beside(L, spec, own):
    """Every battery contrast: toward/away at 3 paired SE (h1_memory._dir's rule at k 3), the rival's own excepted."""
    import numpy as np
    ta = ka_table(_recs(L, "ka", "REL", KA_SEEDS))
    tb = ka_table(_recs(L, "ka", spec, KA_SEEDS))
    cmp = CL.ka_compare(ta, tb, k=K3)
    rows = {}
    for cid, e in EXPECT.items():
        u, u0 = tb["contrasts"].get(cid), ta["contrasts"].get(cid)
        if not u or u.get("verdict") == "NOT EXPRESSIBLE" or "g" not in u:
            continue
        chd = cmp["rows"].get(cid, {}).get("change_D")
        if not isinstance(chd, dict):
            continue
        ch, se = chd["mean"], chd["se"]
        if abs(ch) < K3 * se:
            dr = "no clear move"
        elif e == "null":
            dr = "toward" if abs(u["g"]) < abs(u0["g"]) else "away"
        elif e == "-0":
            dr = "toward" if ch < 0 else "away"
        else:
            dr = "toward" if (1 if e == "+" else -1) * ch > 0 else "away"
        rows[cid] = {"g_ref": u0["g"], "g": u["g"], "change_D": ch, "se": se, "direction": dr,
                     "z": u.get("z_from_published"), "own": cid == own}
    return rows


# ------------------------------------------------------------------------------------------------ the screen
def tgt_read(L, spec):
    import numpy as np
    a = {r["seed"]: r["stats"] for r in _recs(L, "tgt", "TREL", TGT_SEEDS)}
    b = {r["seed"]: r["stats"] for r in _recs(L, "tgt", "T" + spec, TGT_SEEDS)}
    bands = fit_config_bands(L.dir / "head" / WMREL)
    se_ = side_effects(a, b, bands=bands)
    rows = {}
    for k, r in se_["rows"].items():
        if r["identical"]:
            continue
        clear = abs(r["change"]) >= K3 * r["paired_se"] if r["paired_se"] > 0 else r["change"] != 0
        mv = None
        if k in bands:
            def dist(x, bd=bands[k]):
                return max(bd[0] - x, 0.0, x - bd[1])
            dh, de = dist(r["head"]), dist(r["edit"])
            mv = "toward" if de < dh else ("away" if de > dh else "inside")
        rows[k] = {**{x: r[x] for x in ("head", "edit", "change", "paired_se", "head_seed_sd")}, "band": bands.get(k),
                   "band_move": mv, "clear_3se": bool(clear),
                   "z_paired": r["change"] / r["paired_se"] if r["paired_se"] > 0 else float(np.inf)}
    return {"n_keys": se_["n_keys"], "identical_keys": se_["identical_keys"], "rows": rows}


def evs_read(L, spec):
    import numpy as np
    a = {r["seed"]: r["stats"]["E"] for r in _recs(L, "evs", "REL", EVS_SEEDS)}
    b = {r["seed"]: r["stats"]["E"] for r in _recs(L, "evs", spec, EVS_SEEDS)}
    out = {}
    for k in sorted(a[EVS_SEEDS[0]], key=lambda x: int(x[1:])):
        va = np.array([a[s][k] for s in EVS_SEEDS], float)
        vb = np.array([b[s][k] for s in EVS_SEEDS], float)
        if np.array_equal(va, vb, equal_nan=True):
            out[k] = {"identical": True, "ref": float(np.nanmean(va))}
            continue
        ch, sa, sb = _ps(vb - va), _ps(va), _ps(vb)
        out[k] = {"ref": sa["mean"], "ref_se": sa["se"], "rival": sb["mean"], "rival_se": sb["se"],
                  "change": ch["mean"], "se": ch["se"], "move_3se": ch["sign"] in "+-" and ch["sign"] != "0",
                  "sign_flip": sa["sign"] in ("+", "-") and sb["sign"] in ("+", "-") and sa["sign"] != sb["sign"]}
    return out


def verdict(tg, kb):
    away = [f"{k} {r['head']:.3f} -> {r['edit']:.3f} ({r['change']:+.4f}, SE {r['paired_se']:.4f}; band {r['band']})"
            for k, r in tg["rows"].items() if r["band_move"] == "away" and r["clear_3se"]]
    away += [f"KA {c} g {r['g_ref']:+.3f} -> {r['g']:+.3f} (D {r['change_D']:+.4f}, SE {r['se']:.4f})"
             for c, r in kb.items() if r["direction"] == "away" and not r["own"]]
    toward = [f"{k} ({r['change']:+.4f}, SE {r['paired_se']:.4f})" for k, r in tg["rows"].items()
              if r["band_move"] == "toward" and r["clear_3se"]]
    soft = [f"{k} ({r['change']:+.4f}, SE {r['paired_se']:.4f})" for k, r in tg["rows"].items()
            if r["band_move"] == "away" and not r["clear_3se"] and abs(r["z_paired"]) >= 2]
    if away:
        return "TESTED: DISFAVOURED: " + "; ".join(away), {"toward": toward, "away_2_3se": soft}
    return ("CANNOT TELL: leans to the rival on " + (", ".join(toward) or "none") + "; to the base on " +
            (", ".join(soft) or "none")), {"toward": toward, "away_2_3se": soft}


def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    if not _run(L, floor_jobs(L), deadline):
        return print("chunk ended (floor); run go again")
    f = floor_report(L)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1) + "\n")
    print(f["verdict"], flush=True)
    if not f["pass"]:
        return
    if not _run(L, expr_jobs(L), deadline):
        return print("chunk ended (expressibility); run go again")
    which = [sp for _, (sp, _, cid, row) in RIVALS.items()
             if ka_read(L, sp)[cid]["sign_3se"] == "+"]
    print("screening", which, flush=True)
    print("reads done" if _run(L, screen_jobs(L, which), deadline) else "chunk ended (screen); run go again", flush=True)


def b2rt_read(L, spec, ref="REL"):
    """Amendment 1: B2 on Rohrer & Taylor's own design, per seed, paired against ref."""
    import numpy as np
    KA = CL.known_answers_module()

    def gd(rec):
        s_ = rec["stats"]["summary"]
        a, b = s_["B2RT-spaced"]["spaced"]["delayed_7|all"], s_["B2RT-massed"]["massed"]["delayed_7|all"]
        return a[0] - b[0], (a[0] - b[0]) / math.sqrt((a[1] + b[1]) / 2)
    da = np.array([gd(r) for r in _recs(L, "b2rt", ref, KA_SEEDS)])
    db = np.array([gd(r) for r in _recs(L, "b2rt", spec, KA_SEEDS)])
    ch = _ps(db[:, 0] - da[:, 0])
    g, se_g = float(db[:, 1].mean()), float(db[:, 1].std(ddof=1) / math.sqrt(len(db)))
    pub = KA.PUBLISHED["B2"]
    return {"D": float(db[:, 0].mean()), "g": g, "se_g": se_g, "g_ref": float(da[:, 1].mean()), "change_D": ch["mean"],
            "se": ch["se"], "sign_3se": ch["sign"], "z": (g - pub[0]) / math.sqrt(pub[1] ** 2 + pub[2] ** 2 + se_g ** 2),
            "g_per_seed": db[:, 1].tolist()}


def go_a1(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L = lab()
    assert floor_report(L)["pass"], "floor"
    sp = ["REL", "V0", "V7F"] + [f"V7F{k}" for k in V_DIAL]
    if not _run(L, [j for s in sp for j in J(L, "b2rt", s, KA_SEEDS)], deadline):
        return print("chunk ended (A1 expressibility); run go_a1 again")
    r = b2rt_read(L, "V7F")
    print("A1 B2RT V7F", round(r["g"], 3), round(r["change_D"], 4), round(r["se"], 4), r["sign_3se"], flush=True)
    if r["sign_3se"] == "+":
        print("A1 reads done" if _run(L, screen_jobs(L, ["V7F"]), deadline) else "chunk ended (A1 screen)", flush=True)


def report():
    L = lab()
    f = floor_report(L)
    rep = {"what": "rows 72 and 73 (diag/row72_73_switches.py): the spacing rivals' switches on G9 F1's labile level, "
                   "expressibility floor and re-screen; development evidence on spent seeds and targets",
           "clone_commit": L.meta["commit"], "floor": f}
    if not f["pass"]:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
        return rep
    try:  # beside, deciding nothing: REL against row 102's chosen point, every contrast but B5 (its design changed)
        old = [json.loads((ROW102_KA / f"seed{s}.json").read_text()) for s in KA_SEEDS]
        new = _recs(L, "ka", "REL", KA_SEEDS)
        rep["ka_rel_vs_row102"] = {c: max(abs(_contrast(a, c)[1] - _contrast(b, c)[1]) for a, b in zip(old, new))
                                   for c in KA_DESIGN}
    except Exception as e:  # noqa: BLE001
        rep["ka_rel_vs_row102"] = f"not compared: {type(e).__name__}: {e}"
    rows = {}
    for rival, (sp, sp0, cid, row) in RIVALS.items():
        own = ka_read(L, sp)
        r = {"own_contrast": cid, "fixed": own, "as_built": ka_read(L, sp0), "label": expr_label(row, cid, own[cid])}
        dial = {}
        for k, v in (V_DIAL if row == 72 else M_DIAL).items():
            q = ka_read(L, f"{sp}{k}")[cid]
            dial[str(v)] = {"g": q["g"], "z": q["z"], "change_D": q["change_D"], "se": q["se"]}
        dial["1.0"] = {"g": own[cid]["g"], "z": own[cid]["z"], "change_D": own[cid]["change_D"], "se": own[cid]["se"]}
        r["dial_line"] = dict(sorted(dial.items(), key=lambda x: float(x[0])))
        if own[cid]["sign_3se"] == "+":
            tg, kb = tgt_read(L, sp), ka_beside(L, sp, cid)
            v, leans = verdict(tg, kb)
            r.update({"targets": tg, "E": evs_read(L, sp), "KA_beside": kb, "verdict": v, "leans": leans,
                      "caveat": "read at the rival's own constants on a base whose G9 dials were fitted with the base's "
                                "storage rule (docstring)" + ("" if "EXPRESSIBLE:" in r["label"] else
                                                              "; the size was missed, so this is the sign-expressed form")})
        else:
            r["verdict"] = f"NOT YET EXPRESSIBLE (switch as fixed): {r['label']}"
        rows[rival] = r
    try:
        a1 = {sp: b2rt_read(L, sp) for sp in ["REL", "V0", "V7F"] + [f"V7F{k}" for k in V_DIAL]}
        lab_ = expr_label(72, "B2 (source design)", a1["V7F"]).replace("ROW 72:", "ROW 72 (AMENDMENT 1, SOURCE DESIGN):")
        a1r = {"reads": a1, "label": lab_, "dial_line": {str(v): {x: a1[f"V7F{k}"][x] for x in ("g", "z", "change_D", "se")}
                                                          for k, v in V_DIAL.items()}}
        if a1["V7F"]["sign_3se"] == "+":
            tg, kb = tgt_read(L, "V7F"), ka_beside(L, "V7F", "B2")
            v, leans = verdict(tg, kb)
            a1r.update({"targets": tg, "E": evs_read(L, "V7F"), "KA_beside": kb, "verdict": v, "leans": leans,
                        "caveat": "read at the rival's own constants on a base whose G9 dials were fitted with the base's "
                                  "storage rule; B2's design is the source's, by Amendment 1, not the battery's"})
        else:
            a1r["verdict"] = f"NOT YET EXPRESSIBLE ON THE SOURCE DESIGN EITHER: {lab_}"
        rows["spacing/v7f-deficient-processing"]["amendment_1"] = a1r
    except AssertionError as e:
        rows["spacing/v7f-deficient-processing"]["amendment_1"] = f"not run: {e}"
    rep["rivals"] = rows
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    return rep


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "go_a1":
        go_a1(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "report":
        r = report()
        print(r["floor"]["verdict"])
        for k, v in (r.get("rivals") or {}).items():
            print(k, "|", v["label"], "|", v["verdict"])
