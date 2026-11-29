"""
Fix-queue row 267, second screen (22 Nov 2026; after): does any SHAPE of G9 F1's storage rule move B1 (the testing
effect) and SA1 (split attention) toward their published sizes TOGETHER, without breaking B2 (spacing) or
P13_summer_loss, the two readouts row 102 fitted AR and AS to beside B1? A SCREEN, NOT A FIX: no default changes, nothing
is adopted, nothing is fitted. DEVELOPMENT EVIDENCE ON SPENT SEEDS. This docstring is the read rule; it is
committed alone (with its two scratch variables under not_data in data/data-sources.json) before any build and before any
run of this script.

BASE: the release base, imported from release_base.py (REL and HARNESS, never retyped; at this commit REL = G9 1,
G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1;
HARNESS = evaluate.R58_DESIGN_FIX True), exactly as row 267's first screen (diag/row267_session_carry.py). Every
setting below is REL plus its own keys, set in the spec (from the world's build: a storage shape is a property of the
world, as row 102's fit set it, not a lever switched on at the session); every job asserts REL on the REL keys.

WHY. Row 267's first screen (diag/README.md "Row 267", diag/out/row267-session-carry/): B1 g +.246 (z -1.72)
against Rowland 2014's .69, SA1 at row 245's SA_C 6 point g +.271 (z -1.30) against Ginns 2006's .78. Neither is lost in
carry: both are MADE during the 10-day delay by the G9 store's differential decay (weakly stored gains forget faster
than strongly stored ones), and every forgetting lever moved both AWAY. It left two leads in the F1 storage rule
(world.py:3791-3799 at this commit): ss += wt x (G9_R102_AR 159.6 on a recalled success, else G9_R102_AS .5) x (1 - R);
ret = exp(-t / (G9_T1 (1 + ss))), G9_T1 3.487 days.
  LEAD 1, SATURATION. In a session R = RBAR .75 x ret with ret about 1, so each counted success adds about AR x .25
    = 40 storage units: one success gives a time constant of about 3.49 x 41 = 143 days (ret .93 at 10 days), four give
    about 560 days (.98). Past the first success, more successes protect almost nothing more at a 10-day check, which
    caps both contrasts (the split arm and the retrieval arm's weaker learners keep nearly the full protection with one
    success). Lowering AR moves storage into the range where the count of successes matters (ss of order 1-10 at
    t / T1 about 3); a convex per-success curve (below) makes the n-th success add more than the first.
  LEAD 2, WEAK STORAGE TOO STRONG. Study and failure events store AS .5 x (1 - R) each, and G9_T1 sets how fast a weakly
    stored gain goes: lowering AS or G9_T1 makes the weakly stored arm (restudy; split) forget more by day 7-10.
  The direction is signed in advance: B1 = retrieval minus restudy at 7 days, SA1 = integrated minus split at 10 days,
  both published "+" and both base readings BELOW their sizes, so "+" is toward and |z| must fall (an overshoot past the
  size is not toward).

THE SETTINGS (each REL plus the keys named; factors on the release values AR0 = G9_R102_AR 159.62183336038407, AS0 =
G9_R102_AS .5, T0 = G9_T1 3.4871095983843814):
  rel   nothing more.
  Lead 1 (saturation):
    A2    G9_R102_AR AR0 / 2 (79.81)
    A8    G9_R102_AR AR0 / 8 (19.95: the rule's own G9_AR; row 102 fitted x8)
    A32   G9_R102_AR AR0 / 32 (4.99)
    C8    A8 + R267_SAT_P 1 (the convex curve, below)
    C32   A32 + R267_SAT_P 1
  Lead 2 (weak storage):
    S16   G9_R102_AS AS0 / 8 (.0625: row 242's refitted base best, out/row242)
    S0    G9_R102_AS 0 (study and failure store nothing)
    T2    G9_T1 T0 / 2 (1.74 days)
    T4    G9_T1 T0 / 4 (.87 days)
  Both leads together (beside the leads; each is a setting like the others for the verdict):
    K1    A8 + S0
    K2    S0 + T2
  Not run, by design: the upward moves (AS x2, T1 x2, AR x2). Each is the mirror of a downward move on a monotone rule;
  their direction is predicted "-" for both designs and is not needed to answer the question.
THE CURVE (clone-only patch diag/row267_storage_shape.patch, default R267_SAT_P 0.0 = off = HEAD; it touches
_g9_f1_event only, nowhere near R56_POT): on, a counted SUCCESS's storage is multiplied by m ** R267_SAT_P, m = 1, 2, ...
its rank among this learner's counted successes on this component this day (wt > 0, so within G9_F1_SESS); repeated
pairs in one call share a rank. P 1: four counted successes store 1 + 2 + 3 + 4 = 10 units of AR x (1 - R), not 4,
so storage grows faster than linearly in the count of successes (a less saturating curve). Study and failure events are
unchanged. The default path is refactored only so the increment is computed once; N0 proves it bit-identical.

THE READOUTS (one lab; spec = REL + setting; HARNESS on every KA and SA1 job):
  KA    clone_lab Readout.ka(n 400, specs {B1, B2SRC_M, B2SRC_S}) (known_answers.SPECS' entries, B2 on Rohrer & Taylor
        2007's own design), seeds 0-9, scored by clone_lab.ka_table (known_answers' battery_table and unc): B1
        g at delayed_7, B2 g, each with its seed SE and z = (g - published) / sqrt(spread^2 + widening^2 + se_g^2)
        against known_answers.PUBLISHED (B1 .69 Rowland 2014 Table 1 p. 13; B2 d .617 Rohrer & Taylor 2007 Exp 1 p. 489
        Fig. 2); B3 reported beside.
  SA1   row 267's readout, imported unchanged (row267_session_carry:readout_carry, design SA1, lever none, plant none,
        N 1000), seeds 0-9: g of integrated minus split at delayed_10 at SA_C 6 (row 245's (b) grid point, the primary
        SA1 reading, NOT adopted) and at SA_C 0 (the release base itself, reported, decides nothing), z against
        row245_split_attention.sizes()["SA1"] (.78, .30, .25; Ginns 2006 via ontology/claims.yaml, not re-read here).
  TGT   clone_lab Readout.targets() (the 33 C2 targets, N 1500), seeds 0-3 (clone_lab.TARGET_SEEDS): P13_summer_loss,
        its mean, seed SE and band [.05, .35] (targets.yaml), and row 102's implausibility I13 = |P13 - .20| /
        sqrt(sd^2 / 4 + (hw / 2)^2 + (.25 hw)^2), hw .15. The other 32 targets are reported beside (how many are outside
        their bands at the setting and at rel); they decide nothing here.
  Changes against rel are paired by seed (clone_lab.paired_sign, k 3: eleven settings are read at once).

DETECTION FLOOR (nothing is read unless all pass: "ROW 267 STORAGE: FLOOR FAIL: NOT READ (<which>)"; fixed only by a
dated amendment committed before results are read):
  N0  NULL (identical when off): the lab's edit/ (row 245's patch + this patch, both off) equals a second lab of the same
      commit with row 245's patch alone, at rel seed 0, on KA, SA1 and TGT, by record digest.
  N1  THE BASE: KA rel seeds 0-9: the B1, B2SRC_M and B2SRC_S summary entries equal row 52's kept KA records
      (out/row52-component-testing/records/ka-n400/edit/rel/) to 1e-12 on every key and both [mean, var] members; SA1 rel
      seeds 0-9: every arm's run_arm digest equals row 267's kept records (diag/out/row267-session-carry/records/
      carry-SA1-none/edit/rel/). No TGT record on this REL is kept anywhere (FACT_FIX_SHOWN joined REL on 22 Nov); TGT
      rel is reported, not checked.
  N2  EACH SETTING TAKES: its KA and SA1 seed-0 digests differ from rel's.
  FP  THE PLANTS ARE SEEN:
      FP1 storage plant, row 102's PLANT_B1 at the release rates: G9_T1 .05, G9_R102_AS 0, G9_R102_AR 1e4 (study and
          failure gains vanish within a day; recalled ones last). B1 and SA1 (SA_C 6) change "+" at 3 SE, paired by
          seed, each at least 2 x rel's seed SE of g (clone_lab.plant_visible).
      FP2 P13 plant, row 102's TPLANT_P13: G9_T1 1e6 (the labile level never forgets): P13 changes "-" at 3 SE, seeds
          0-3, and at least 2 x rel's seed SE of P13.
  FI  THE INERT IS NOT SEEN: R267_SAT_P 1e-300, the curve's code path on with its factor exactly 1 (m ** 1e-300 is 1.0
      in floating point for every m): KA and SA1 digests equal rel's on seeds 0-2, TGT on seed 0.
  RES 3 x rel's seed SE of g is at most .10 for B1 and for SA1 (SA_C 6); rel's seed SE of P13 at most .03.
  B2 has no plant of its own here: its detection is the battery's (row 241); it is a guard, read for its verdict.

THE CLASSES (per setting, from seed means, fixed here):
  B1, SA1: dX = g(setting) - g(rel), paired by seed, sign at 3 SE; |z| at the setting against |z| at rel.
  B2 class (row 102's): "SIGN NOT REACHED" if g's 95% interval (g +/- 1.96 se_g) reaches 0; else "SIZE REACHED"
    (|z| <= 1), "SIZE SHORT" (z < -1), "SIZE OVER" (z > 1). rel's class is expected to be SIZE SHORT (row 241: g +.027,
    z -1.44). B2 KEEPS its verdict when its class equals rel's, or is SIZE REACHED.
  P13 class: "IN BAND" if its seed-0-3 mean lies in [.05, .35], else "ABOVE BAND" / "BELOW BAND". P13 KEEPS its verdict
    when the class equals rel's (expected IN BAND).
  A setting is TOWARD when dB1 is "+" at 3 SE and |zB1| falls, dSA1 (SA_C 6) is "+" at 3 SE and |zSA1| falls, and B2
    and P13 both keep their verdicts. It is REACHED when TOWARD and |zB1| <= 1 and |zSA1| <= 1.
  It MOVES BOTH (but breaks a guard) when the two "+" conditions hold and B2 or P13 does not keep its verdict.
  It is OPPOSED when one of dB1, dSA1 is "+" at 3 SE and the other "-".

THE VERDICT (strings fixed here; the eleven settings above, none added after a result is read):
  "ROW 267 STORAGE: TOWARD AT <S (dB1 <x>, SE <se>; dSA1 <y>, SE <se>), ...>; REACHED: <S, ...|none>"
                                                             some setting is TOWARD;
  "ROW 267 STORAGE: MOVES BOTH ONLY BY BREAKING A GUARD: <S: <B2 class|P13 class>, ...>"
                                                             none is TOWARD, some MOVES BOTH;
  "ROW 267 STORAGE: NO SHAPE MOVES BOTH TOWARD"              otherwise.
  Each is followed by "; OPPOSED: <S: dB1 <sign>, dSA1 <sign>, ...>" or "none".
  Per lead (from the same table; decides only itself):
  "LEAD 1 (SATURATION: A2, A8, A32, C8, C32): SUPPORTED AT <S, ...>" if any of those is TOWARD; "LEAD 1: MOVES BOTH ONLY
    BY BREAKING A GUARD AT <S>"; else "LEAD 1: NOT SUPPORTED (<the signs of dB1, dSA1 per setting>)".
  "LEAD 2 (WEAK STORAGE: S16, S0, T2, T4): ..." the same three forms.
  K1 and K2 are named in the verdict when they qualify and in neither lead.
  Beside the verdict, deciding nothing: SA1 at the release base (SA_C 0) per setting; B3; the count of the other 32
  targets outside their bands.
CAVEAT on every string: development evidence on spent seeds; SA1 at SA_C 6 is row 245's grid point, not an adopted
constant; G9_R102_AR and G9_R102_AS are row 102's fit on spent seeds and every setting here is unsourced; a TOWARD
setting is NOT a fix: a fix is a calibration and needs a source for how storage grows with each successful test (a
number-of-tests moderator, or a dose-response of retention on successful retrievals), named in the report with a DOI
checked against Crossref; Ginns 2006 and Mwangi & Sweller 1998 not re-read in this session.

PRIORS (written before any run). AR down (A2, A8, A32): retrieval's protection weakens, B1 "-"; SA1 "0" or "+" (the
count of successes starts to matter): OPPOSED or "-". C8, C32: SA1 "+" beside A8, A32; B1 still at or below rel.
AS down (S16, S0): restudy's and split's weakly stored gains go faster: B1 "+", SA1 "+"; P13 rises (lessons store by AS
too) but stays IN BAND at S16 (row 242: .275); S0 uncertain. T1 down (T2, T4): both "+", P13 rises, likely ABOVE BAND at
T4. B2 class unchanged at most settings (B2 moves little: SE of g about .006). Expected verdict: "TOWARD AT S16, S0
(and perhaps T2, K2)", LEAD 2 SUPPORTED, LEAD 1 NOT SUPPORTED (OPPOSED); no setting REACHED.

PLACEMENT (section 11; local; this container: 4 cores, 15 GB, no bash cgroup
memory limit set (memory.max unlimited); another study's 3 workers share the cores):
  | job | per unit (source) | peak memory | count | core-min |
  | KA {B1, B2SRC}, N 400 | about 25 s: row 52's full battery 46.1 s (out/row52-component-testing/records/ka-n400/edit/
  |   rel/seed0.json), 3 of its 9 designs | about .4 GB | 12 settings x 10 + FP1 10 + FI 3 + null 1 = 134 | about 56 |
  | SA1, N 1000 | 59.2 s (diag/out/row267-session-carry/records/carry-SA1-none/edit/rel/seed0.json) | about .8 GB |
  |   134 | about 132 |
  | TGT, N 1500 | 156.9 s (diag/out/row243/records/targets-n1500/edit/TREL/seed0.json) | about 1 GB | 12 x 4 + FP2 4 + FI 1
  |   + null 1 = 54 | about 141 |
  About 5.5 core-hours; R267S_WORKERS (default 2) at nice 15 beside the other study: about 3.5-4.5 hours wall. Device:
  this container (peak about 2 GB with 2 workers, far under 15 GB). Launched detached, a tracked watcher beside it
  (restarted at its 2-hour limit); resumable (clone_lab keeps every record; a rerun skips fresh ones).

Reads no corpus and nothing unpublished. Scratch: R267S_SCRATCH (the labs; deleted after the report). Workers:
R267S_WORKERS (default 2), nice 15. Kept aggregates: diag/out/row267-storage-shape/ (result.json, floor.json, and the
per-seed records of the readouts, which are aggregates). Rounded once, from unrounded values, where printed.

    R267S_SCRATCH=<dir> python3 diag/row267_storage_shape.py run      # resumable: floor inputs, settings, report
    R267S_SCRATCH=<dir> python3 diag/row267_storage_shape.py report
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

OUT = HERE / "out" / "row267-storage-shape"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
PATCHES = (HERE / "row245_split_cost.patch", HERE / "row267_storage_shape.patch")
ROW52_KA = WM / "out" / "row52-component-testing" / "records" / "ka-n400" / "edit" / "rel"
ROW267_SA = HERE / "out" / "row267-session-carry" / "records" / "carry-SA1-none" / "edit" / "rel"
SEEDS = tuple(range(10))
TSEEDS = (0, 1, 2, 3)
INERT_SEEDS = (0, 1, 2)
AR0, AS0, T0 = 159.62183336038407, 0.5, 3.4871095983843814
KA_DESIGNS = ("B1", "B2SRC_M", "B2SRC_S")
SETTINGS = {
    "rel": {},
    "A2": {"G9_R102_AR": AR0 / 2}, "A8": {"G9_R102_AR": AR0 / 8}, "A32": {"G9_R102_AR": AR0 / 32},
    "C8": {"G9_R102_AR": AR0 / 8, "R267_SAT_P": 1.0}, "C32": {"G9_R102_AR": AR0 / 32, "R267_SAT_P": 1.0},
    "S16": {"G9_R102_AS": AS0 / 8}, "S0": {"G9_R102_AS": 0.0}, "T2": {"G9_T1": T0 / 2}, "T4": {"G9_T1": T0 / 4},
    "K1": {"G9_R102_AR": AR0 / 8, "G9_R102_AS": 0.0}, "K2": {"G9_R102_AS": 0.0, "G9_T1": T0 / 2}}
LEAD1 = ("A2", "A8", "A32", "C8", "C32")
LEAD2 = ("S16", "S0", "T2", "T4")
GRID = LEAD1 + LEAD2 + ("K1", "K2")
PLANTS = {"FP1": {"G9_T1": 0.05, "G9_R102_AS": 0.0, "G9_R102_AR": 1e4}, "FP2": {"G9_T1": 1e6},
          "FI": {"R267_SAT_P": 1e-300}}
BAND13 = (0.05, 0.35)
HW13 = (BAND13[1] - BAND13[0]) / 2
C13 = (BAND13[0] + BAND13[1]) / 2
RES_MAX, RES13_MAX = 0.10, 0.03
CAVEAT = ("development evidence on spent seeds; SA1 at SA_C 6 is row 245's grid point, not an adopted constant; "
          "G9_R102_AR and G9_R102_AS are row 102's fit on spent seeds and every setting here is unsourced; a TOWARD "
          "setting is NOT a fix: a fix is a calibration and needs a source for how storage grows with each successful "
          "test; Ginns 2006 and Mwangi & Sweller 1998 not re-read in this session")


def _lab_mod():
    p = str(WM / "lab")
    if p not in sys.path:
        sys.path.insert(0, p)
    import clone_lab as CL
    return CL


def _ka():
    return _lab_mod().known_answers_module()


def _r267():
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import row267_session_carry as R
    return R


# ------------------------------------------------------------------------------------------------ the lab
def readouts():
    CL = _lab_mod()
    KA = _ka()
    specs = {k: KA.SPECS[k] for k in KA_DESIGNS}
    return {"KA": CL.Readout.ka(400, specs=specs, name="ka-b1b2src-n400"),
            "SA1": CL.Readout.custom("row267_session_carry:readout_carry",
                                     {"design": "SA1", "n": 1000, "lever": "none", "plant": None},
                                     name="carry-SA1-none"),
            "TGT": CL.Readout.targets()}


def _specs():
    out = {}
    for nm, st in list(SETTINGS.items()) + list(PLANTS.items()):
        out[nm] = {"set": {**REL, **st}, "harness": dict(HARNESS)}
        out["T" + nm] = {"set": {**REL, **st}}  # the targets readout takes world-side variants only
    return out


def labs():
    CL = _lab_mod()
    scr = os.environ.get("R267S_SCRATCH")
    assert scr, "set R267S_SCRATCH"
    extra = [f"{WMREL}/diag/row267_storage_shape.py", f"{WMREL}/diag/row267_session_carry.py",
             f"{WMREL}/diag/row245_split_attention.py", f"{WMREL}/diag/row266_fact_growth.py", f"{WMREL}/release_base.py"]
    lab = CL.Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=extra)
        lab.apply_patch(PATCHES[0], label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
        lab.apply_patch(PATCHES[1], label="row 267 storage shape: R267_SAT_P (default 0.0)")
    lab0 = CL.Lab(Path(scr) / "lab0", keep=OUT / "records-null")
    if not lab0.meta_path.exists():
        lab0.freeze(commit=lab.meta["commit"], extra_files=extra)
        lab0.apply_patch(PATCHES[0], label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
    sp = _specs()
    for nm, s in sp.items():
        lab.add_spec(nm, s)
    for nm in ("rel", "Trel"):
        lab0.add_spec(nm, sp[nm])
    return lab, lab0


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
    r = lab.run(jobs, workers=int(os.environ.get("R267S_WORKERS", "2")), nice=15)
    print(r, flush=True)
    assert not r["failed"], r["failed"]


# ------------------------------------------------------------------------------------------------ per-seed readings
def _ps(v, k=3.0):
    return _lab_mod().paired_sign(v, k=k)


def ka_rows(recs):
    """Per seed: g and D of B1, B2, B3 by known_answers' own contrast rule (checked against known_answers.contrast)."""
    KA = _ka()
    cs = {c[0]: c for c in KA.CONTRASTS if c[0] in ("B1", "B2", "B3")}
    rows = [{} for _ in recs]
    for cid, c in cs.items():
        _, d, x, y, key, grp, exp, band = c
        assert grp == "all", c
        for row, r in zip(rows, recs):
            s = r["stats"]["summary"]
            ss = s[d] if d in s else {a: v for dd in KA.MERGED_DESIGNS[d] for a, v in s[dd].items()}
            (mx, vx), (my, vy) = ss[x][f"{key}|{grp}"], ss[y][f"{key}|{grp}"]
            sd = math.sqrt((vx + vy) / 2)
            row[cid] = {"D": mx - my, "g": (mx - my) / sd if sd > 0 else 0.0}
        ref = KA.contrast([{"summary": r["stats"]["summary"]} for r in recs], c)
        assert abs(ref["g"] - sum(rw[cid]["g"] for rw in rows) / len(rows)) < 1e-12, cid
    return rows


def sa_rows(recs):
    R = _r267()
    a, b = R.per_seed(recs, "SA1"), R.per_seed(recs, "SA1rel")
    return [{"SA1": {"g": x["g"], "D": x["D"]}, "SA1rel": {"g": y["g"], "D": y["D"]}} for x, y in zip(a, b)]


def p13_rows(recs):
    return [r["stats"]["P13_summer_loss"] for r in recs]


def _pub():
    KA = _ka()
    sz = _r267().sizes()
    return {"B1": tuple(KA.PUBLISHED["B1"][:3]), "B2": tuple(KA.PUBLISHED["B2"][:3]), "SA1": sz["SA1"],
            "SA1rel": sz["SA1"]}


def _z(g, se, sz):
    return (g - sz[0]) / math.sqrt(sz[1] ** 2 + sz[2] ** 2 + se ** 2)


def b2_class(g, se_g, z, n):
    from scipy import stats
    q = float(stats.t.ppf(0.975, n - 1))  # known_answers.unc's 95% interval
    if g - q * se_g <= 0 <= g + q * se_g:
        return "SIGN NOT REACHED"
    return "SIZE REACHED" if abs(z) <= 1 else ("SIZE SHORT" if z < -1 else "SIZE OVER")


def p13_class(m):
    return "IN BAND" if BAND13[0] <= m <= BAND13[1] else ("ABOVE BAND" if m > BAND13[1] else "BELOW BAND")


def _out_of_band(recs):
    """The C2 target keys whose seed mean sits outside its live band (targets.bands()), P13 included."""
    import targets as T
    bands = T.bands()
    out = []
    for k in recs[0]["stats"]:
        if k in bands:
            vals = [r["stats"][k] for r in recs if r["stats"].get(k) is not None]
            if vals and not (bands[k][0] <= sum(vals) / len(vals) <= bands[k][1]):
                out.append(k)
    return sorted(out)


def reading(lab, name, tgt=True):
    """One setting: per-seed g of B1, B2, B3, SA1 (SA_C 6) and SA1rel (SA_C 0); P13 on the target seeds."""
    PUB = _pub()
    ka = ka_rows(_recs(lab, "KA", name, SEEDS))
    sa = sa_rows(_recs(lab, "SA1", name, SEEDS))
    per = {c: [r[c]["g"] for r in ka] for c in ("B1", "B2", "B3")}
    per.update({c: [r[c]["g"] for r in sa] for c in ("SA1", "SA1rel")})
    out = {"per_seed_g": per, "summary": {}}
    for c, v in per.items():
        p = _ps(v)
        s = {"g": p["mean"], "se": p["se"]}
        if c in PUB:
            s["z"] = _z(p["mean"], p["se"], PUB[c])
        out["summary"][c] = s
    b2 = out["summary"]["B2"]
    b2["class"] = b2_class(b2["g"], b2["se"], b2["z"], len(SEEDS))
    if tgt:
        tr = _recs(lab, "TGT", name, TSEEDS)
        v = p13_rows(tr)
        p = _ps(v)
        sd = p["se"] * math.sqrt(len(v))
        out["per_seed_p13"] = v
        out["summary"]["P13"] = {"mean": p["mean"], "se": p["se"], "class": p13_class(p["mean"]),
                                 "I13": abs(p["mean"] - C13) / math.sqrt(sd ** 2 / 4 + (HW13 / 2) ** 2
                                                                         + (0.25 * HW13) ** 2)}
        out["targets_out_of_band"] = _out_of_band(tr)
    return out


def change(base, other, key):
    return _ps([b - a for a, b in zip(base["per_seed_g"][key], other["per_seed_g"][key])])


# ------------------------------------------------------------------------------------------------ floor
def floor(lab, lab0):
    CL = _lab_mod()
    res, ok = {}, {}
    n0 = {kind: _recs(lab, kind, "rel", (0,))[0]["digest"] == _recs(lab0, kind, "rel", (0,))[0]["digest"]
          for kind in ("KA", "SA1", "TGT")}
    res["N0"], ok["N0"] = n0, all(n0.values())
    n1ka, n1sa = {}, {}
    for s in SEEDS:
        mine = _recs(lab, "KA", "rel", (s,))[0]["stats"]["summary"]
        r52 = json.loads((ROW52_KA / f"seed{s}.json").read_text())["stats"]["summary"]
        worst = 0.0
        for d in KA_DESIGNS:
            assert set(mine[d]) == set(r52[d]), d
            for arm in mine[d]:
                assert set(mine[d][arm]) == set(r52[d][arm]), (d, arm)
                for key in mine[d][arm]:
                    for j in (0, 1):
                        worst = max(worst, abs(mine[d][arm][key][j] - r52[d][arm][key][j]))
        n1ka[s] = worst
        sa = _recs(lab, "SA1", "rel", (s,))[0]["stats"]["arms"]
        r67 = json.loads((ROW267_SA / f"seed{s}.json").read_text())["stats"]["arms"]
        n1sa[s] = set(sa) == set(r67) and all(sa[k]["digest"] == r67[k]["digest"] for k in sa)
    res["N1_KA_max_abs_diff"], res["N1_SA1_digests_equal"] = n1ka, n1sa
    ok["N1"] = max(n1ka.values()) <= 1e-12 and all(n1sa.values())
    n2 = {f"{nm}:{kind}": _recs(lab, kind, nm, (0,))[0]["digest"] != _recs(lab, kind, "rel", (0,))[0]["digest"]
          for nm in GRID for kind in ("KA", "SA1")}
    res["N2"], ok["N2"] = n2, all(n2.values())
    base = reading(lab, "rel")
    fp1 = reading(lab, "FP1", tgt=False)
    fp = {}
    for c in ("B1", "SA1"):
        ch = change(base, fp1, c)
        se_rel = base["summary"][c]["se"]
        fp[f"FP1:{c}"] = {"change_g": ch, "rel_se_g": se_rel,
                          "pass": ch["sign"] == "+" and CL.plant_visible(ch["mean"], se_rel)}
    b13, f13 = p13_rows(_recs(lab, "TGT", "rel", TSEEDS)), p13_rows(_recs(lab, "TGT", "FP2", TSEEDS))
    ch = _ps([b - a for a, b in zip(b13, f13)])
    se13 = _ps(b13)["se"]
    fp["FP2:P13"] = {"change": ch, "rel_se": se13, "pass": ch["sign"] == "-" and CL.plant_visible(ch["mean"], se13)}
    res["FP"], ok["FP"] = fp, all(v["pass"] for v in fp.values())
    fi = {}
    for kind, seeds in (("KA", INERT_SEEDS), ("SA1", INERT_SEEDS), ("TGT", (0,))):
        for s in seeds:
            fi[f"{kind}:s{s}"] = _recs(lab, kind, "FI", (s,))[0]["digest"] == _recs(lab, kind, "rel", (s,))[0]["digest"]
    res["FI"], ok["FI"] = fi, all(fi.values())
    rs = {"B1_3se": 3 * base["summary"]["B1"]["se"], "SA1_3se": 3 * base["summary"]["SA1"]["se"],
          "P13_se": base["summary"]["P13"]["se"]}
    res["RES"] = rs
    ok["RES"] = rs["B1_3se"] <= RES_MAX and rs["SA1_3se"] <= RES_MAX and rs["P13_se"] <= RES13_MAX
    res["ok"] = ok
    res["verdict"] = "FLOOR PASS" if all(ok.values()) else \
        "ROW 267 STORAGE: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


# ------------------------------------------------------------------------------------------------ the read
def read(lab):
    base = reading(lab, "rel")
    sb = base["summary"]
    rows = {}
    for nm in GRID:
        r = reading(lab, nm)
        s = r["summary"]
        row = {"summary": s, "targets_out_of_band": r["targets_out_of_band"]}
        for c in ("B1", "SA1", "SA1rel", "B2", "B3"):
            row[f"d{c}"] = change(base, r, c)
        row["dP13"] = _ps([b - a for a, b in zip(base["per_seed_p13"], r["per_seed_p13"])])
        up = {c: row[f"d{c}"]["sign"] == "+" and abs(s[c]["z"]) < abs(sb[c]["z"]) for c in ("B1", "SA1")}
        row["guards"] = {"B2": s["B2"]["class"] == sb["B2"]["class"] or s["B2"]["class"] == "SIZE REACHED",
                         "P13": s["P13"]["class"] == sb["P13"]["class"]}
        row["moves_both"] = up["B1"] and up["SA1"]
        row["toward"] = row["moves_both"] and row["guards"]["B2"] and row["guards"]["P13"]
        row["reached"] = row["toward"] and abs(s["B1"]["z"]) <= 1 and abs(s["SA1"]["z"]) <= 1
        row["opposed"] = {row["dB1"]["sign"], row["dSA1"]["sign"]} == {"+", "-"}
        rows[nm] = row

    def _cb(nm):
        r = rows[nm]
        return (f"{nm} (dB1 {r['dB1']['mean']:+.3f}, SE {r['dB1']['se']:.3f}; dSA1 {r['dSA1']['mean']:+.3f}, "
                f"SE {r['dSA1']['se']:.3f})")

    def _guard(nm):
        r, s = rows[nm], rows[nm]["summary"]
        bad = ([f"B2 {s['B2']['class']}"] if not r["guards"]["B2"] else []) + \
              ([f"P13 {s['P13']['class']} ({s['P13']['mean']:.3f})"] if not r["guards"]["P13"] else [])
        return f"{nm}: {', '.join(bad)}"
    tw = [n for n in GRID if rows[n]["toward"]]
    mb = [n for n in GRID if rows[n]["moves_both"] and not rows[n]["toward"]]
    if tw:
        v = ("ROW 267 STORAGE: TOWARD AT " + ", ".join(_cb(n) for n in tw) + "; REACHED: "
             + (", ".join(n for n in tw if rows[n]["reached"]) or "none"))
    elif mb:
        v = "ROW 267 STORAGE: MOVES BOTH ONLY BY BREAKING A GUARD: " + ", ".join(_guard(n) for n in mb)
    else:
        v = "ROW 267 STORAGE: NO SHAPE MOVES BOTH TOWARD"
    opp = [n for n in GRID if rows[n]["opposed"]]
    v += "; OPPOSED: " + (", ".join(f"{n}: dB1 {rows[n]['dB1']['sign']}, dSA1 {rows[n]['dSA1']['sign']}" for n in opp)
                          or "none")
    leads = {}
    for lead, members in (("LEAD 1 (SATURATION: A2, A8, A32, C8, C32)", LEAD1),
                          ("LEAD 2 (WEAK STORAGE: S16, S0, T2, T4)", LEAD2)):
        t_ = [n for n in members if rows[n]["toward"]]
        m_ = [n for n in members if rows[n]["moves_both"] and not rows[n]["toward"]]
        if t_:
            leads[lead] = f"{lead}: SUPPORTED AT {', '.join(t_)}"
        elif m_:
            leads[lead] = f"{lead}: MOVES BOTH ONLY BY BREAKING A GUARD AT {', '.join(m_)}"
        else:
            leads[lead] = f"{lead}: NOT SUPPORTED (" + ", ".join(
                f"{n} dB1 {rows[n]['dB1']['sign']} dSA1 {rows[n]['dSA1']['sign']}" for n in members) + ")"
    return {"base": {"summary": sb, "targets_out_of_band": base["targets_out_of_band"]}, "settings": rows,
            "verdict": v, "leads": leads, "caveat": CAVEAT}


def run():
    lab, lab0 = labs()
    _run(lab0, _J(lab0, "KA", "rel", (0,)) + _J(lab0, "SA1", "rel", (0,)) + _J(lab0, "TGT", "rel", (0,)))
    _run(lab, _J(lab, "KA", "rel", SEEDS) + _J(lab, "SA1", "rel", SEEDS) + _J(lab, "TGT", "rel", TSEEDS))
    _run(lab, _J(lab, "KA", "FI", INERT_SEEDS) + _J(lab, "SA1", "FI", INERT_SEEDS) + _J(lab, "TGT", "FI", (0,))
         + _J(lab, "KA", "FP1", SEEDS) + _J(lab, "SA1", "FP1", SEEDS) + _J(lab, "TGT", "FP2", TSEEDS))
    jobs = []
    for nm in GRID:
        jobs += _J(lab, "KA", nm, SEEDS) + _J(lab, "SA1", nm, SEEDS) + _J(lab, "TGT", nm, TSEEDS)
    _run(lab, jobs)
    return report()


def report():
    lab, lab0 = labs()
    f = floor(lab, lab0)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], json.dumps(f["ok"]))
    res = {"design": "diag/row267_storage_shape.py docstring (read rule committed alone before any build or run)",
           "label": "development evidence on spent seeds; nothing adopted, no default changed",
           "commit": lab.meta["commit"], "release_base": {"REL": REL, "HARNESS": HARNESS}, "seeds": list(SEEDS),
           "target_seeds": list(TSEEDS), "settings": SETTINGS, "plants": PLANTS, "floor": f["verdict"]}
    if f["verdict"] == "FLOOR PASS":
        res.update(read(lab))
        print(res["verdict"])
        for v in res["leads"].values():
            print(v)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
