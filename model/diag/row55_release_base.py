"""
Fix-queue row 55 on the release base (22 Nov 2026): worked examples (known answer B6) with R55_WE level 1 and level 2,
read on release_base.REL + HARNESS, and beside it at row 267's TOWARD storage settings S0, T2 and K2. A SCREEN, NOT A
FIX: no default changes, nothing is adopted, nothing is fitted. DEVELOPMENT EVIDENCE ON SPENT SEEDS. This
docstring is the read rule; it is committed alone (with its two scratch variables under not_data in
data/data-sources.json) before any build and before any run of this script.

BASE: the release base, imported from release_base.py (REL and HARNESS, never retyped; at this commit REL = G9 1,
G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1;
HARNESS = evaluate.R58_DESIGN_FIX True). Every cell below is REL plus its own keys, set in the spec from the world's
build; every job asserts REL on the REL keys (clone_lab and row267_session_carry.readout_carry do).

WHY. Row 55 (a working note not in this repository; diag/vbc_55_57.py, 16 Nov, on Vbc, an older base): B6 asks that worked
examples help the bottom prior third (Sweller & Cooper 1985, doi:10.1207/s1532690xci0201_3; sized from Kalyuga, Chandler,
Tuovinen & Sweller 2001, doi:10.1037/0022-0663.93.3.579, known_answers.PUBLISHED) and that the reversal contrast (top
third's difference minus the bottom's) be "-" because novices gain, not because experts are harmed. On Vbc, level 2 gave
novices -.04 (P .16) because under G9 a worked example studied is a study event that stores AS x (1 - R) where a recalled
success stores AR x (1 - R) (on REL: G9_R102_AS .5 against G9_R102_AR 159.6), so worked examples forget fast; level 1
gave novices +.17 but flipped the reversal. Row 267's storage screen (diag/row267_storage_shape.py) found the
opposite direction helps B1 and SA1: weaker study/failure storage (S0: AS 0), a faster labile clock (T2: G9_T1 / 2), or
both (K2). TENSION, pre-registered: if row 55's worked examples rely on study storage, row 267's settings should push
B6's novices DOWN at level 2 while they push B1 UP, i.e. the two rows pull the storage rule in opposite directions.

THE SWITCH (no patch). R55_WE and R55_GAIN are already in world.py at this commit (ported to main in an earlier commit,
"fixstage", default 0 = off; world.py:889-893 and attempt() around world.py:2513-2618). Read at this commit, the code
matches diag/vbc_55.patch hunk for hunk; the one textual difference is that level 2's studied gain reads
_part(RESTUDY_LEARN, FAIL_LEARN), which is FAIL_LEARN at RESTUDY_LEARN's default -1 (world.py:658-659), as the patch's
FAIL_LEARN. So the "rebase" is a no-op: the clone is the committed world.py, and no patch is applied for row 55.
  level 1: an assisted short attempt's gain is halved only on a component the learner has automated
    (theta / L > auto_at(ROLE_AUTO_LOAD)); REL halves it on every assisted short attempt.
  level 2: also a studied solution: gain multiplier FAIL_LEARN (no retrieval bonus), no spacing credit, item memory as a
    study, and under G9 a study event (kind 3, which F1 stores at G9_R102_AS like a failure or a lesson).
  R55_GAIN (default 1.0) multiplies an assisted short attempt's gain; used by the plant only.
The clone carries diag/row245_split_cost.patch (SA_C etc., default off), which SA1's readout needs, exactly as row 267's
two screens; R55 touches no line of it.

THE CELLS (storage X x level L; factors on AS0 = G9_R102_AS .5, T0 = G9_T1 3.4871095983843814, row 267's):
  X: rel (nothing more), S0 {G9_R102_AS 0}, T2 {G9_T1 T0 / 2}, K2 {G9_R102_AS 0, G9_T1 T0 / 2}
  L: 0 (R55_WE 0, the base), 1 (R55_WE 1), 2 (R55_WE 2)
  Named "<X>_<L>" (rel_0 is the release base). Twelve cells, none added after a result is read.
Not run, by design: S16, T4, K1 and the AR settings (row 267 found S16 TOWARD too, but it is S0's milder twin; the
dispatcher named S0, T2, K2), and P4_novice/P4_expert (row 55's held-out readout on Vbc; not asked here, so its absence
is a caveat, not a pass).

THE READOUTS (one lab; HARNESS on every KA and SA1 job):
  KA    clone_lab Readout.ka(400) (the full battery as known_answers.SPECS stands: B1, B2SRC_M, B2SRC_S, B4, B5, B6, B7,
        B8, B9; record name ka-n400, row 52's), seeds 0-9, scored by clone_lab.ka_table (known_answers' battery_table and
        unc): per contrast g, se_g, sign at 2 SE and verdict (the battery's own rule), P = p_expected, z against
        known_answers.PUBLISHED where sized. B6_novice is worked - problem_solving at delayed_7 in the bottom prior
        tercile (t1), B6_reversal the top tercile's (t3) difference minus t1's; B6 passes only if both pass.
        Beside them, per seed (contrast()'s own rule, checked against its mean to 1e-12): D and g of worked - problem in
        t1 and in t3, so the reversal's SOURCE can be read.
  SA1   row 267's readout, imported unchanged (row267_session_carry:readout_carry, design SA1, lever none, plant none,
        N 1000, record name carry-SA1-none), seeds 0-9: g of integrated minus split at delayed_10 at SA_C 6 (row 245's
        (b) grid point, NOT adopted; the guard), and at SA_C 0 (reported only), z against row245_split_attention.sizes()
        ["SA1"] (.78, .30, .25; Ginns 2006 via ontology/claims.yaml, not re-read here).
  TGT   clone_lab Readout.targets() (the 33 C2 targets, N 1500; record name targets-n1500), seeds 0-3: P13_summer_loss
        mean, seed SE and band [.05, .35]; the other targets reported as a count outside their bands. RULE (saves about
        an hour): level 0 runs seeds 0-3 at every X; levels 1 and 2 run seed 0 first, and if a level's seed-0 record
        digest equals level 0's at the same X, that level's TGT is level 0's (identical by digest; the school world
        never assists a short item, work queue row 55); otherwise seeds 1-3 are run for it too.
  Guards and the readings they come from: B1 (KA, delayed_7, sized), B2 (KA on B2SRC, sized), B3 (KA, null), B7 (KA,
  "+"), B8 (KA, "-or0"), SA1 at SA_C 6 (SA1, sized), P13 (TGT). B4, B5 and B9 are reported beside and decide nothing.

PAIRED CHANGES. Every change is per seed (the same seed's g in two cells), mean and seed SE, sign at 3 SE
(clone_lab.paired_sign k 3: many comparisons are read at once).

DETECTION FLOOR (nothing is read unless all pass: "ROW 55 REL: FLOOR FAIL: NOT READ (<which>)"; fixed only by a dated
amendment committed before results are read):
  N0  IDENTICAL WHEN OFF: a cell rel_off = REL + {R55_WE 0, R55_GAIN 1.0} written out: its KA, SA1 and TGT seed-0
      record digests equal rel_0's.
  N1  THE BASE IS REPRODUCED:
      (a) KA rel_0 seeds 0-9: every component design's summary (B1, B2SRC_M, B2SRC_S, B4, B5, B6, B7, B8) equals row 52's
          kept records (out/row52-component-testing/records/ka-n400/edit/rel/) to 1e-12 on every arm, key and both
          [mean, var] members. B9 is excluded: row 52's REL predates FACT_FIX_SHOWN, which the fact engine reads.
      (b) SA1 rel_0 seeds 0-9: every arm's digest equals row 267's kept records
          (diag/out/row267-session-carry/records/carry-SA1-none/edit/rel/).
      (c) Level 0 at S0, T2, K2 (and rel): KA's B1, B2SRC_M and B2SRC_S summaries equal row 267 storage's kept
          ka-b1b2src-n400 records to 1e-12, seeds 0-9; SA1 arm digests equal its carry-SA1-none records, seeds 0-9;
          P13 per seed equals its targets-n1500 records (Trel, TS0, TT2, TK2) to 1e-12, seeds 0-3
          (diag/out/row267-storage-shape/records/). World, evaluator, lab and the readouts' scripts are unchanged since
          that screen's in an earlier commit (git diff empty at the time of writing), so equality is expected.
  N2  EACH LEVEL TAKES: at every X, the KA seed-0 digest of X_1 and of X_2 differs from X_0's.
  FP1 THE ROW 55 PLANT IS SEEN (vbc_55_57's P55 on REL): PL55 = REL + {R55_WE 2, R55_GAIN 3.0}. B6_novice's paired
      change in g against rel_2 is "+" at 3 SE and at least 2 x rel_2's seed SE of B6_novice g (clone_lab.plant_visible).
  FP2 A STORAGE PLANT IS SEEN ON B6: PLS = REL + {R55_WE 2, G9_T1 .05, G9_R102_AS 0, G9_R102_AR 1e4} (row 267's FP1
      at level 2: study and failure gains vanish within a day, recalled ones last; a level-2 worked example stores
      nothing durable). B6_novice's paired change in g against rel_2 is "-" at 3 SE and at least 2 x rel_2's seed SE.
      This shows the instrument can see storage acting on B6 through the worked-example path the tension is about.
  RES 3 x rel_0's seed SE of g is at most .15 for B6_novice and .10 for B1 and SA1 (SA_C 6); rel_0's seed SE of P13 at
      most .03.
  Reported beside the floor, deciding nothing: rel_1's SA1 arm digests against row 267's kept carry-SA1-NOHALF records
  (that screen set R55_WE 1 after the warm-up; here it is set from the build, which is equal only if the warm-up never
  runs an assisted short attempt).

THE CLASSES (per cell, from seed means, fixed here):
  B6 (from ka_table): "B6 MET" if B6_novice and B6_reversal both PASS, else "B6 NOT MET: <part verdict>, ...". Beside it:
    B6_novice g, se_g, P, z; B6_reversal g, z.
  SOURCE of the reversal, from the per-seed g of worked - problem in t1 (novices) and t3 (top third), each signed at 3
    SE: "NOVICES GAIN" if t1 "+" and t3 not "-"; "BOTH" if t1 "+" and t3 "-"; "EXPERTS HARMED" if t3 "-" and t1 not
    "+"; "NEITHER" otherwise.
  ROW 55 AT X (cell X_L against X_0, L = 1, 2, paired): a guard is AWAY when
    B1, SA1 (SA_C 6), B2: the change in g is signed at 3 SE and |z| rises;
    B3: its verdict goes from PASS to anything else;
    B7: the change in g is "-" at 3 SE, or its verdict goes from PASS to FAIL;
    B8: the change in g is "+" at 3 SE, or its verdict goes from PASS to FAIL;
    P13: its class (IN BAND / ABOVE BAND / BELOW BAND) differs from X_0's.
  CELL VERDICT (X_L, L = 1, 2):
    "VALID CANDIDATE" if B6 MET, t1 is "+" at 3 SE (SOURCE NOVICES GAIN or BOTH), and no guard is AWAY;
    "B6 MET WITH HARM: <guards AWAY>" if B6 MET with t1 "+" and some guard AWAY;
    "B6 MET BY THE WRONG ROUTE (<SOURCE>)" if B6 MET and t1 not "+";
    "B6 NOT MET: <parts>" otherwise; each followed by " (novices g <g>, P <P>; reversal g <g>; <SOURCE>)".
  STORAGE PULL (X in S0, T2, K2 against rel at the same L, paired; L = 0, 1, 2):
    dB6n = g_B6novice(X_L) - g_B6novice(rel_L); dB1 = g_B1(X_L) - g_B1(rel_L); each signed at 3 SE.
    "OPPOSED" at X/L if dB1 "+" and dB6n "-"; "ALIGNED" if both "+"; otherwise "NO PULL ON B6" when dB6n is "0", else
    "OTHER (dB1 <s>, dB6n <s>)".
    INTERACTION I(X, L) = [B6n(X_L) - B6n(X_0)] - [B6n(rel_L) - B6n(rel_0)] per seed, 3 SE, reported for L 1, 2.

THE VERDICT (strings fixed here):
  "ROW 55 REL: L1 <cell verdict at rel_1>; L2 <cell verdict at rel_2>"
  "ROW 55 AT ROW 267 STORAGE: <X_L: cell verdict>, ..." for S0, T2, K2 at L 1 and 2.
  "ANSWER L<L>: OPPOSITE (row 267's settings lower B6's novices while raising B1 at <X, ...>)" if any X is OPPOSED at
    that L and none ALIGNED; "ANSWER L<L>: SAME DIRECTION (<X, ...>)" if any ALIGNED and none OPPOSED; "ANSWER L<L>:
    MIXED (opposed at <...>; aligned at <...>)" if both; "ANSWER L<L>: NO PULL ON B6 (<X: dB1 s, dB6n s>, ...)"
    otherwise. Read for L 1 and L 2 (the question); L 0 reported beside.
CAVEAT on every string: development evidence on spent seeds 0-9 (targets 0-3); SA1 at SA_C 6 is row 245's grid point,
not an adopted constant; G9_R102_AS is row 102's fit on spent seeds and S0, T2, K2 are unsourced settings from row
267's screen; R55's form has no fitted constant but B6's sizes are adult and same-session (Kalyuga et al. 2001; widenings
.50 and [sealed] by judgement, work queue row 213) while B6 checks ages 8-11 at 7 days; P4_novice and P4_expert not read here;
Sweller & Cooper 1985 and Kalyuga et al. 2001 not re-read in this session.

UNSOURCED VALUES (named): FAIL_LEARN .5 (judgement, v6a) as a studied worked example's gain; the halving factor 0.5 on
automated assisted attempts (world.py literal); ROLE_AUTO_LOAD's automation threshold (judgement); G9_R102_AS .5 and
G9_R102_AR 159.6 (row 102's fit on spent seeds); S0, T2, K2 (row 267's grid); R55_GAIN 3.0 and PLS's values (plants
only); RES's .15 for B6_novice (judgement: a third of B6_novice's widening).

PRIORS (written before any run). rel_1: novices "+" (no halving where unautomated) and the reversal near 0 or "+"
(as on Vbc: B6 NOT MET on the reversal). rel_2: novices "0" or "-" (Vbc -.04), reversal "-" through the top third
(EXPERTS HARMED or NEITHER): B6 NOT MET. Storage at L2: S0, T2 and K2 lower novices (OPPOSED); at L1 the worked arm still
stores as retrieval, so the pull is smaller (NO PULL or ALIGNED). Guards: at rel_1 SA1 "+" toward (row 267's NOHALF
+.073); B1, B2, B3, B7, B8 and P13 unchanged (identical, B1 was in row 267). Expected: "ANSWER L2: OPPOSITE".

PLACEMENT (section 11; local; this container: 4 cores, 15 GB, no cgroup memory
limit (memory.limit_in_bytes unlimited)):
  | job | per unit (source) | peak memory | count | core-min |
  | KA full battery, N 400 | 46.1 s (out/row52-component-testing/records/ka-n400/edit/rel/seed0.json) | about .5 GB |
  |   12 cells x 10 + PL55 10 + PLS 10 + rel_off 1 = 141 | about 108 |
  | SA1, N 1000 | 59.2 s (diag/out/row267-session-carry/records/carry-SA1-none/edit/rel/seed0.json; 33.3 s at S0 in
  |   diag/out/row267-storage-shape/) | about .8 GB | 12 x 10 + rel_off 1 = 121 | about 120 |
  | TGT, N 1500 | 156.9-196.8 s (diag/out/row243/records/targets-n1500/edit/TREL/seed0.json; storage-shape TS0) |
  |   about 1 GB | 4 x 4 + 8 seed-0 checks + rel_off 1 = 25 (up to 49 if a level moves the targets) | about 70-140 |
  About 5-6 core-hours; R55R_WORKERS (default 4, the cap) at nice 15: about 1.5-2.5 hours wall. Device: this container
  (peak about 4 GB with 4 workers, far under 15 GB). Launched detached, a tracked watcher beside it (restarted at its
  2-hour limit); resumable (clone_lab keeps every record; a rerun skips fresh ones).

Reads no corpus and nothing unpublished. Scratch: R55R_SCRATCH (the lab; deleted after the report). Workers:
R55R_WORKERS (default 4), nice 15. Kept aggregates: diag/out/row55-release/ (result.json, floor.json, and the per-seed
records of the readouts, which are aggregates). Rounded once, from unrounded values, where printed.

    R55R_SCRATCH=<dir> python3 diag/row55_release_base.py run      # resumable: floor inputs, cells, report
    R55R_SCRATCH=<dir> python3 diag/row55_release_base.py report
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
from release_base import REL, HARNESS  # noqa: E402

OUT = HERE / "out" / "row55-release"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
PATCH245 = HERE / "row245_split_cost.patch"
ROW52_KA = WM / "out" / "row52-component-testing" / "records" / "ka-n400" / "edit" / "rel"
ROW267_REC = HERE / "out" / "row267-session-carry" / "records"
ROW267S_REC = HERE / "out" / "row267-storage-shape" / "records"
SEEDS = tuple(range(10))
TSEEDS = (0, 1, 2, 3)
AS0, T0 = 0.5, 3.4871095983843814
STORE = {"rel": {}, "S0": {"G9_R102_AS": 0.0}, "T2": {"G9_T1": T0 / 2}, "K2": {"G9_R102_AS": 0.0, "G9_T1": T0 / 2}}
LEVELS = {0: {}, 1: {"R55_WE": 1}, 2: {"R55_WE": 2}}
CELLS = {f"{x}_{lv}": {**st, **LEVELS[lv]} for x, st in STORE.items() for lv in LEVELS}
PLANTS = {"PL55": {"R55_WE": 2, "R55_GAIN": 3.0},
          "PLS": {"R55_WE": 2, "G9_T1": 0.05, "G9_R102_AS": 0.0, "G9_R102_AR": 1e4},
          "rel_off": {"R55_WE": 0, "R55_GAIN": 1.0}}
COMPONENT_DESIGNS = ("B1", "B2SRC_M", "B2SRC_S", "B4", "B5", "B6", "B7", "B8")
RES_B6, RES_MAX, RES13_MAX = 0.15, 0.10, 0.03
CAVEAT = ("development evidence on spent seeds 0-9 (targets 0-3); SA1 at SA_C 6 is row 245's grid point, not an adopted "
          "constant; G9_R102_AS is row 102's fit on spent seeds and S0, T2, K2 are unsourced settings from row 267's "
          "screen; R55's form has no fitted constant but B6's sizes are adult and same-session (Kalyuga et al. 2001; "
          "widenings [sealed] and [sealed] by judgement) while B6 checks ages 8-11 at 7 days; P4_novice and P4_expert not read "
          "here; Sweller & Cooper 1985 and Kalyuga et al. 2001 not re-read in this session")


def _lab_mod():
    p = str(WM / "lab")
    if p not in sys.path:
        sys.path.insert(0, p)
    import clone_lab as CL
    return CL


def _ka():
    return _lab_mod().known_answers_module()


def _r267s():
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import row267_storage_shape as S
    return S


# ------------------------------------------------------------------------------------------------ the lab
def readouts():
    CL = _lab_mod()
    return {"KA": CL.Readout.ka(400),
            "SA1": CL.Readout.custom("row267_session_carry:readout_carry",
                                     {"design": "SA1", "n": 1000, "lever": "none", "plant": None},
                                     name="carry-SA1-none"),
            "TGT": CL.Readout.targets()}


def _specs():
    out = {}
    for nm, st in list(CELLS.items()) + list(PLANTS.items()):
        out[nm] = {"set": {**REL, **st}, "harness": dict(HARNESS)}
        out["T" + nm] = {"set": {**REL, **st}}  # the targets readout takes world-side variants only
    return out


def labs():
    CL = _lab_mod()
    scr = os.environ.get("R55R_SCRATCH")
    assert scr, "set R55R_SCRATCH"
    extra = [f"{WMREL}/diag/row55_release_base.py", f"{WMREL}/diag/row267_session_carry.py",
             f"{WMREL}/diag/row245_split_attention.py", f"{WMREL}/diag/row266_fact_growth.py", f"{WMREL}/release_base.py"]
    lab = CL.Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=extra)
        lab.apply_patch(PATCH245, label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
    for nm, s in _specs().items():
        lab.add_spec(nm, s)
    return lab


def _spec_name(kind, name):
    return ("T" + name) if kind == "TGT" else name


def _J(lab, kind, name, seeds):
    pp = [lab.dir / "edit" / WMREL / "diag"] if kind == "SA1" else []
    return [lab.job(readouts()[kind], "edit", _spec_name(kind, name), s, pythonpath=pp) for s in seeds]


def _recs(lab, kind, name, seeds):
    x = lab.load(readouts()[kind], "edit", _spec_name(kind, name), seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {kind} {name}: {[y['seed'] for y in x]}"
    return x


def _run(lab, jobs):
    r = lab.run(jobs, workers=int(os.environ.get("R55R_WORKERS", "4")), nice=15)
    print(r, flush=True)
    assert not r["failed"], r["failed"]


def tgt_source(lab, cell):
    """The registered TGT rule: a level's targets are level 0's when its seed-0 digest equals level 0's."""
    x, lv = cell.rsplit("_", 1)
    if lv == "0":
        return cell
    a, b = _recs(lab, "TGT", cell, (0,))[0], _recs(lab, "TGT", f"{x}_0", (0,))[0]
    return f"{x}_0" if a["digest"] == b["digest"] else cell


# ------------------------------------------------------------------------------------------------ per-seed readings
def _ps(v, k=3.0):
    return _lab_mod().paired_sign(v, k=k)


def _arm_ms(s, d, arm, key):
    KA = _ka()
    ss = s[d] if d in s else {a: v for dd in KA.MERGED_DESIGNS[d] for a, v in s[dd].items()}
    return ss[arm][key]


def per_seed_contrast(recs, d, x, y, key, grp):
    """Per seed D and g by known_answers.contrast's rule (grp 'all', 't1', 't3' or 't3-t1')."""
    rows = []
    for r in recs:
        s = r["stats"]["summary"]

        def dd(g):
            return _arm_ms(s, d, x, f"{key}|{g}")[0] - _arm_ms(s, d, y, f"{key}|{g}")[0]

        def sd(g):
            return math.sqrt((_arm_ms(s, d, x, f"{key}|{g}")[1] + _arm_ms(s, d, y, f"{key}|{g}")[1]) / 2)
        if grp == "t3-t1":
            v, sdv = dd("t3") - dd("t1"), (sd("t3") + sd("t1")) / 2
        else:
            v, sdv = dd(grp), sd(grp)
        rows.append({"D": v, "g": v / sdv if sdv > 0 else 0.0})
    return rows


KA_READ = {  # name: (contrast id or None, design, x, y, key, group)
    "B1": ("B1", "B1", "retrieval", "restudy", "delayed_7", "all"),
    "B2": ("B2", "B2SRC", "spaced", "heavy_massed", "delayed_7", "all"),
    "B3": ("B3", "B2SRC", "heavy_massed", "light_massed", "delayed_7", "all"),
    "B6n": ("B6_novice", "B6", "worked", "problem_solving", "delayed_7", "t1"),
    "B6r": ("B6_reversal", "B6", "worked", "problem_solving", "delayed_7", "t3-t1"),
    "B6t3": (None, "B6", "worked", "problem_solving", "delayed_7", "t3"),
    "B7": ("B7", "B7", "pretest", "extended_study", "delayed_7", "all"),
    "B8": ("B8", "B8", "PS_I", "I_PS", "delayed_7", "all"),
}


def reading(lab, name, tgt=True, sa=True):
    """One cell: the ka_table, per-seed g of every KA_READ entry, SA1 (SA_C 6 and 0), P13 by the TGT rule."""
    CL, KA, S = _lab_mod(), _ka(), _r267s()
    recs = _recs(lab, "KA", name, SEEDS)
    tab = CL.ka_table(recs)
    cs = {c[0]: c for c in KA.CONTRASTS}
    per = {}
    for nm, (cid, d, x, y, key, grp) in KA_READ.items():
        rows = per_seed_contrast(recs, d, x, y, key, grp)
        if cid is not None:
            assert cs[cid][1:6] == (d, x, y, key, grp), (cid, cs[cid])
            ref = KA.contrast([{"summary": r["stats"]["summary"]} for r in recs], cs[cid])
            assert abs(ref["g"] - sum(rw["g"] for rw in rows) / len(rows)) < 1e-12, nm
        per[nm] = [rw["g"] for rw in rows]
    out = {"ka_table": tab["contrasts"], "per_seed_g": per, "summary": {}}
    if sa:
        sr = S.sa_rows(_recs(lab, "SA1", name, SEEDS))
        per["SA1"] = [r["SA1"]["g"] for r in sr]
        per["SA1rel"] = [r["SA1rel"]["g"] for r in sr]
    pub = S._pub()
    for c, v in per.items():
        p = _ps(v)
        s_ = {"g": p["mean"], "se": p["se"], "sign3": p["sign"]}
        if c in pub:
            s_["z"] = S._z(p["mean"], p["se"], pub[c])
        out["summary"][c] = s_
    t = tab["contrasts"]
    for c, cid in (("B6n", "B6_novice"), ("B6r", "B6_reversal"), ("B3", "B3"), ("B7", "B7"), ("B8", "B8"),
                   ("B2", "B2"), ("B1", "B1")):
        out["summary"][c].update({"verdict": t[cid]["verdict"], "P": t[cid].get("p_expected"),
                                  "z_battery": t[cid].get("z_from_published"), "g_battery": t[cid]["g"]})
    out["summary"]["B2"]["class"] = S.b2_class(t["B2"]["g"], t["B2"]["se_g"], t["B2"]["z_from_published"], len(SEEDS))
    out["B6"] = t["B6"]["verdict"]
    out["reported"] = {c: {k: t[c].get(k) for k in ("g", "verdict", "p_expected", "z_from_published")}
                       for c in ("B4", "B5", "B9") if c in t}
    if tgt:
        src = tgt_source(lab, name) if name in CELLS else name
        tr = _recs(lab, "TGT", src, TSEEDS)
        v = S.p13_rows(tr)
        p = _ps(v)
        out["tgt_from"] = src
        out["per_seed_p13"] = v
        out["summary"]["P13"] = {"mean": p["mean"], "se": p["se"], "class": S.p13_class(p["mean"])}
        out["targets_out_of_band"] = S._out_of_band(tr)
    return out


def change(base, other, key):
    return _ps([b - a for a, b in zip(base["per_seed_g"][key], other["per_seed_g"][key])])


def source(r):
    t1, t3 = r["summary"]["B6n"]["sign3"], r["summary"]["B6t3"]["sign3"]
    if t1 == "+":
        return "BOTH" if t3 == "-" else "NOVICES GAIN"
    return "EXPERTS HARMED" if t3 == "-" else "NEITHER"


# ------------------------------------------------------------------------------------------------ floor
def _max_diff(a, b, designs):
    worst = 0.0
    for d in designs:
        assert set(a[d]) == set(b[d]), d
        for arm in a[d]:
            assert set(a[d][arm]) == set(b[d][arm]), (d, arm)
            for key in a[d][arm]:
                for j in (0, 1):
                    worst = max(worst, abs(a[d][arm][key][j] - b[d][arm][key][j]))
    return worst


def _kept(path, s):
    return json.loads((path / f"seed{s}.json").read_text())


def _arms_equal(a, b):
    return set(a) == set(b) and all(a[k]["digest"] == b[k]["digest"] for k in a)


def floor(lab):
    CL = _lab_mod()
    S = _r267s()
    res, ok = {}, {}
    n0 = {kind: _recs(lab, kind, "rel_off", (0,))[0]["digest"] == _recs(lab, kind, "rel_0", (0,))[0]["digest"]
          for kind in ("KA", "SA1", "TGT")}
    res["N0"], ok["N0"] = n0, all(n0.values())
    n1 = {"a_KA_row52_max_abs": {}, "b_SA1_row267": {}, "c": {}}
    for s in SEEDS:
        mine = _recs(lab, "KA", "rel_0", (s,))[0]["stats"]["summary"]
        n1["a_KA_row52_max_abs"][s] = _max_diff(mine, _kept(ROW52_KA, s)["stats"]["summary"], COMPONENT_DESIGNS)
        n1["b_SA1_row267"][s] = _arms_equal(_recs(lab, "SA1", "rel_0", (s,))[0]["stats"]["arms"],
                                            _kept(ROW267_REC / "carry-SA1-none" / "edit" / "rel", s)["stats"]["arms"])
    for x in STORE:
        c = f"{x}_0"
        kab, sab = [], []
        for s in SEEDS:
            mine = _recs(lab, "KA", c, (s,))[0]["stats"]["summary"]
            kab.append(_max_diff(mine, _kept(ROW267S_REC / "ka-b1b2src-n400" / "edit" / x, s)["stats"]["summary"],
                                 ("B1", "B2SRC_M", "B2SRC_S")))
            sab.append(_arms_equal(_recs(lab, "SA1", c, (s,))[0]["stats"]["arms"],
                                   _kept(ROW267S_REC / "carry-SA1-none" / "edit" / x, s)["stats"]["arms"]))
        kept13 = [_kept(ROW267S_REC / "targets-n1500" / "edit" / f"T{x}", s)["stats"]["P13_summer_loss"] for s in TSEEDS]
        p13 = [abs(a - b) for a, b in zip(S.p13_rows(_recs(lab, "TGT", c, TSEEDS)), kept13)]
        n1["c"][x] = {"KA_max_abs": max(kab), "SA1_digests_equal": all(sab), "P13_max_abs": max(p13)}
    res["N1"] = n1
    ok["N1"] = (max(n1["a_KA_row52_max_abs"].values()) <= 1e-12 and all(n1["b_SA1_row267"].values())
                and all(v["KA_max_abs"] <= 1e-12 and v["SA1_digests_equal"] and v["P13_max_abs"] <= 1e-12
                        for v in n1["c"].values()))
    n2 = {f"{x}_{lv}": _recs(lab, "KA", f"{x}_{lv}", (0,))[0]["digest"] != _recs(lab, "KA", f"{x}_0", (0,))[0]["digest"]
          for x in STORE for lv in (1, 2)}
    res["N2"], ok["N2"] = n2, all(n2.values())
    r2 = reading(lab, "rel_2", tgt=False, sa=False)
    se2 = r2["summary"]["B6n"]["se"]
    fp = {}
    for nm, want in (("PL55", "+"), ("PLS", "-")):
        ch = change(r2, reading(lab, nm, tgt=False, sa=False), "B6n")
        fp[nm] = {"change_g_B6_novice": ch, "rel_2_se_g": se2, "want": want,
                  "pass": ch["sign"] == want and CL.plant_visible(ch["mean"], se2)}
    res["FP"], ok["FP"] = fp, all(v["pass"] for v in fp.values())
    base = reading(lab, "rel_0")
    rs = {"B6n_3se": 3 * base["summary"]["B6n"]["se"], "B1_3se": 3 * base["summary"]["B1"]["se"],
          "SA1_3se": 3 * base["summary"]["SA1"]["se"], "P13_se": base["summary"]["P13"]["se"]}
    res["RES"] = rs
    ok["RES"] = (rs["B6n_3se"] <= RES_B6 and rs["B1_3se"] <= RES_MAX and rs["SA1_3se"] <= RES_MAX
                 and rs["P13_se"] <= RES13_MAX)
    nh = ROW267_REC / "carry-SA1-NOHALF" / "edit" / "rel"
    res["reported_rel_1_vs_row267_NOHALF_SA1_digests_equal"] = {
        s: _arms_equal(_recs(lab, "SA1", "rel_1", (s,))[0]["stats"]["arms"], _kept(nh, s)["stats"]["arms"])
        for s in SEEDS}
    res["ok"] = ok
    res["verdict"] = "FLOOR PASS" if all(ok.values()) else \
        "ROW 55 REL: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


# ------------------------------------------------------------------------------------------------ the read
def _f(x, nd=3):
    return f"{x:+.{nd}f}"


def guards_away(b, c):
    """Guards AWAY for cell c against its level-0 reading b (the registered rule)."""
    away, detail = [], {}
    for g_ in ("B1", "SA1", "B2"):
        ch = change(b, c, g_)
        up = abs(c["summary"][g_]["z"]) > abs(b["summary"][g_]["z"])
        detail[g_] = {"change": ch, "abs_z_before": abs(b["summary"][g_]["z"]), "abs_z_after": abs(c["summary"][g_]["z"])}
        if ch["sign"] != "0" and up:
            away.append(g_)
    vb, vc = b["summary"]["B3"]["verdict"], c["summary"]["B3"]["verdict"]
    detail["B3"] = {"change": change(b, c, "B3"), "verdict": [vb, vc]}
    if vb == "PASS" and vc != "PASS":
        away.append("B3")
    for g_, bad in (("B7", "-"), ("B8", "+")):
        ch = change(b, c, g_)
        vb, vc = b["summary"][g_]["verdict"], c["summary"][g_]["verdict"]
        detail[g_] = {"change": ch, "verdict": [vb, vc]}
        if ch["sign"] == bad or (vb == "PASS" and vc.startswith("FAIL")):
            away.append(g_)
    pb, pc = b["summary"]["P13"]["class"], c["summary"]["P13"]["class"]
    detail["P13"] = {"class": [pb, pc], "mean": [b["summary"]["P13"]["mean"], c["summary"]["P13"]["mean"]]}
    if pb != pc:
        away.append("P13")
    return away, detail


def cell_verdict(b, c):
    away, detail = guards_away(b, c)
    s = c["summary"]
    src = source(c)
    met = c["B6"] == "PASS"
    t1 = s["B6n"]["sign3"] == "+"
    if met and t1 and not away:
        v = "VALID CANDIDATE"
    elif met and t1:
        v = "B6 MET WITH HARM: " + ", ".join(away)
    elif met:
        v = f"B6 MET BY THE WRONG ROUTE ({src})"
    else:
        parts = [f"{p} {s[k]['verdict']}" for p, k in (("B6_novice", "B6n"), ("B6_reversal", "B6r"))
                 if s[k]["verdict"] != "PASS"]
        v = "B6 NOT MET: " + ", ".join(parts)
    v += (f" (novices g {_f(s['B6n']['g_battery'])}, P {s['B6n']['P']:.2f}; reversal g {_f(s['B6r']['g_battery'])}; "
          f"{src})")
    return v, away, detail


def read(lab):
    R = {nm: reading(lab, nm) for nm in CELLS}
    cells = {}
    for nm, r in R.items():
        x, lv = nm.rsplit("_", 1)
        row = {"summary": r["summary"], "B6": r["B6"], "source": source(r), "tgt_from": r["tgt_from"],
               "targets_out_of_band": r["targets_out_of_band"], "reported": r["reported"],
               "per_seed_g": r["per_seed_g"], "per_seed_p13": r["per_seed_p13"]}
        if lv != "0":
            row["verdict"], row["away"], row["guards"] = cell_verdict(R[f"{x}_0"], r)
            for k in ("B6n", "B6r", "B6t3"):
                row[f"d{k}_vs_level0"] = change(R[f"{x}_0"], r, k)
        cells[nm] = row
    pull, answers = {}, {}
    for lv in (0, 1, 2):
        rel = R[f"rel_{lv}"]
        op, al = [], []
        for x in ("S0", "T2", "K2"):
            c = R[f"{x}_{lv}"]
            db1, db6 = change(rel, c, "B1"), change(rel, c, "B6n")
            e = {"dB1": db1, "dB6n": db6, "dB6r": change(rel, c, "B6r"), "dSA1": change(rel, c, "SA1")}
            if lv:
                e["I_B6n"] = _ps([(c6 - c0) - (r6 - r0) for c6, c0, r6, r0 in zip(
                    c["per_seed_g"]["B6n"], R[f"{x}_0"]["per_seed_g"]["B6n"], rel["per_seed_g"]["B6n"],
                    R["rel_0"]["per_seed_g"]["B6n"])])
            if db1["sign"] == "+" and db6["sign"] == "-":
                e["pull"] = "OPPOSED"
                op.append(x)
            elif db1["sign"] == "+" and db6["sign"] == "+":
                e["pull"] = "ALIGNED"
                al.append(x)
            elif db6["sign"] == "0":
                e["pull"] = "NO PULL ON B6"
            else:
                e["pull"] = f"OTHER (dB1 {db1['sign']}, dB6n {db6['sign']})"
            pull[f"{x}_{lv}"] = e
        if op and not al:
            a = f"ANSWER L{lv}: OPPOSITE (row 267's settings lower B6's novices while raising B1 at {', '.join(op)})"
        elif al and not op:
            a = f"ANSWER L{lv}: SAME DIRECTION ({', '.join(al)})"
        elif op and al:
            a = f"ANSWER L{lv}: MIXED (opposed at {', '.join(op)}; aligned at {', '.join(al)})"
        else:
            a = f"ANSWER L{lv}: NO PULL ON B6 (" + ", ".join(
                f"{x}: dB1 {pull[f'{x}_{lv}']['dB1']['sign']}, dB6n {pull[f'{x}_{lv}']['dB6n']['sign']}"
                for x in ("S0", "T2", "K2")) + ")"
        answers[f"L{lv}"] = a
    v_rel = f"ROW 55 REL: L1 {cells['rel_1']['verdict']}; L2 {cells['rel_2']['verdict']}"
    v_st = "ROW 55 AT ROW 267 STORAGE: " + "; ".join(f"{x}_{lv}: {cells[f'{x}_{lv}']['verdict']}"
                                                      for lv in (1, 2) for x in ("S0", "T2", "K2"))
    return {"cells": cells, "storage_pull": pull, "verdict": v_rel, "verdict_storage": v_st, "answers": answers,
            "caveat": CAVEAT}


def run():
    lab = labs()
    first = []
    for x in STORE:
        first += _J(lab, "KA", f"{x}_0", SEEDS) + _J(lab, "SA1", f"{x}_0", SEEDS) + _J(lab, "TGT", f"{x}_0", TSEEDS)
    first += _J(lab, "KA", "rel_off", (0,)) + _J(lab, "SA1", "rel_off", (0,)) + _J(lab, "TGT", "rel_off", (0,))
    _run(lab, first)
    jobs = _J(lab, "KA", "PL55", SEEDS) + _J(lab, "KA", "PLS", SEEDS)
    for x in STORE:
        for lv in (1, 2):
            jobs += (_J(lab, "KA", f"{x}_{lv}", SEEDS) + _J(lab, "SA1", f"{x}_{lv}", SEEDS)
                     + _J(lab, "TGT", f"{x}_{lv}", (0,)))
    _run(lab, jobs)
    more = []
    for x in STORE:
        for lv in (1, 2):
            if tgt_source(lab, f"{x}_{lv}") != f"{x}_0":
                more += _J(lab, "TGT", f"{x}_{lv}", TSEEDS[1:])
    if more:
        _run(lab, more)
    return report()


def report():
    lab = labs()
    f = floor(lab)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], json.dumps(f["ok"]))
    res = {"design": "diag/row55_release_base.py docstring (read rule committed alone before any build or run, "
                     "an earlier commit)",
           "label": "development evidence on spent seeds; nothing adopted, no default changed",
           "commit": lab.meta["commit"], "release_base": {"REL": REL, "HARNESS": HARNESS}, "seeds": list(SEEDS),
           "target_seeds": list(TSEEDS), "cells": CELLS, "plants": PLANTS, "floor": f["verdict"]}
    if f["verdict"] == "FLOOR PASS":
        res.update(read(lab))
        print(res["verdict"])
        print(res["verdict_storage"])
        for v in res["answers"].values():
            print(v)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
