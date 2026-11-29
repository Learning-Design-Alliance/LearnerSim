"""
Fix-queue row 239 (21 Nov 2026): OCC_SD at its source's value on the release base. Does the source's occasion SD put
OCC_retest_drop inside band [.03, .08] without pushing any of the 33 C2 targets out of its band? Then either
OCC_SD's value is settled, or the target that setting it costs is named. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT
TARGETS: not a flight result, a registration or an adoption. It opens no corpus and reads nothing unpublished;
ASSISTments 2012 stays reserved. No pinned file is edited: OCC_SD is a world constant (world.py l. 685-689, default 0,
read at l. 3342 only, `if OCC_SD:`), set per job on a clone (lab/clone_lab.py, Lab.freeze() at HEAD, no edits), as
earlier rows set switches. No patch is needed: OCC_SD is already a default-off switch, so adopting a value is a spec
setting on the release base, as G9_R102 is. This docstring is the pre-registration; it is committed alone, before any
run of this script (no smoke run was made).

WHY. Row 238 (diag/row238_occ_st3.py; diag/README.md "Row 238"; diag/out/row238/) read OCC_retest_drop +.008 on Vbc and
-.003 under G9_R102, both below band, because OCC_SD is 0 at HEAD; its plant OCC_SD .3 (on Vbc) read .062.
V1 triage marked the row DISCLOSE; this run decides whether a fix is possible instead.

THE SOURCE (reviews/2026-11-05-occ-sd-source.md). Occasion share of the systematic variance f about .06 (.03-.08),
mapped to OCC_SD = sigma_P sqrt(f / (1 - f)) with sigma_P = 1.28: 0.32 (0.22-0.37), graded soft; the review's own
criterion is the score-scale check, (r_same - r_week) / r_same .06, acceptable .03-.08 (= OCC_retest_drop, patterns
HARNESS_OCCRT), and it says to tune OCC_SD to that check rather than to the table. PRIMARY SOURCES RE-READ FOR THIS ROW
(21 Nov, the publishers' PDFs, in a working copy only):
  Al-araida & Alshraifin 2022, J. Educational Sciences (King Saud Univ.) 34(2), 193-218, Table 2 (journal p. 209): P .495
    (24.9%), P x O .04 (2%), P x T x O .44 (22.1%), residual .28 (14.1%); 243 grade-5 students, retest after two weeks
    (English abstract). f = .04 / (.495 + .04) = .075. Matches the review.
  Anderson, Alonzo & Tindal 2013, BRT Technical Report 1312 (Univ. of Oregon), total-score G-studies (printed pp.
    105-110): Student / Student*Day gr 6 .382 / .034, gr 7 .374 / .000, gr 8 .378 / .032 (f .082, .000, .078); one-week
    retest (p. 4). Matches the review. (The 15 per-form item-level G-studies were not re-read line by line.)
  NWEA MAP Growth Technical Report 2024-25: Table 7.7 (p. 71) maths marginal reliability gr 3-6 .95-.97; Table 7.10 (p. 76)
    winter/spring test-retest gr 3 .89, gr 4 .90, gr 5 .92, gr 6 .91. Matches the review (an upper bound on f).
  The adult lines (Schmidt, Le & Ilies 2003 via Huysamen 2006; Reeve et al. 2005, abstract only) were not re-read; the
    review uses them as corroboration only, and the band [.03, .08] stands on the three child sources above.
  So the band and the range are verified against their primaries; the logit mapping (sigma_P 1.28) is the review's
  algebra, not a source number, which is why the score-scale check, not 0.32 itself, is the criterion.

PRE-REGISTERED POINTS (the source's range and centre, review section 3): OCC_SD = 0.22, 0.32, 0.37. Nothing else is run
as a candidate; if none settles, the result is that, not a search.

BASE (REL, the release base): Vbc + G9_R102 at HEAD = {G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1}, as rows
241/242/248 set it, with HEAD's defaults (QUIT_CURVE 0; ELIM_NO_CORRECT 1 since, 21 Nov). evaluate.R58_DESIGN_FIX,
which the release base carries on evaluator jobs, is an evaluator harness flag; both readouts here are world-side and
refuse any harness (clone_lab.readout_targets and main_reads_103_104.main_readout assert it), so it cannot be set on
them and nothing they compute reads it (row 219: "a harness flag that neither readout reads"; row 242 likewise).

READOUTS (clone_lab, the ones rows 219 and 238 used):
  MAIN238  Readout.custom("row238_occ_st3:readout", n 1500, name "main238-c2-n1500"): row 238's function itself (patterns
           .main at C2 with HARNESS_OCCRT and HARNESS_ST3 on); OCC_retest_drop, OCC_rt_same, OCC_rt_week, the ST3 keys,
           and the digest of every other statistic.
  TGT      Readout.targets() (targets-n1500): the 33 C2 rows. Bands: clone_lab.fit_config_bands on the clone's head (32
           banded; V8E_r_value_pre's band is read on its _gc4 readout, which TGT does not compute, so it has none).
  Seeds 0-3 (spent; rows 219, 238), N 1500, paired by seed.

SPECS. REL; P22, P32, P37 = REL + OCC_SD 0.22 / 0.32 / 0.37; M32 = REL + OCC_SD -0.32 (the inert control below);
  REL0 = REL + OCC_SD 0.0 (explicit); RELE0 = REL + ELIM_NO_CORRECT 0 (row 238's tree state); TVbcOE0 = Vbc + OCC_SD 0.3
  + ELIM_NO_CORRECT 0 (row 238's plant on row 238's tree state).
JOBS. MAIN238: REL, P22, P32, P37, M32, TVbcOE0 on seeds 0-3, REL0 and RELE0 on seed 0 (26). TGT: REL, P22, P32, P37, M32
  on seeds 0-3, REL0 and RELE0 on seed 0 (22). 48 jobs.

CONTROL CENTRES, COMPUTED BEFORE REGISTRATION:
  REL0 minus REL: exactly 0 by digest (world.py l. 3342 draws nothing when OCC_SD is 0).
  M32 minus P32: 0 in expectation for every statistic. z is N(0, 1) from its own stream [seed, 9971, day, d], symmetric
    and independent of every other draw, so -0.32 z and +0.32 z have the same joint law with the rest of the world: the
    mirror perturbs exactly as much as the treatment (CLAUDE.md, a control the size of the thing) and moves nothing in
    distribution. Not 0 per seed (different draws), so it is judged with its paired SE.
  TVbcOE0 minus row 238's kept TVbc: +0.054127588118729586 (SE 0.002235517649201477), row 238's report.json F1, if the
    tree reproduces row 238's records (FL3).
  Row 238's records: OCC_retest_drop TVbc .008100883319728044, TVbcR -.003268348472859364 (change -.011369231792587408,
    SE .002348880866723187), plant +.054127588118729586 (SE .002235517649201477), recomputed in FL1.

FLOOR (all must pass, else "ROW 239: FLOOR FAIL: NOT READ (<checks>)"; a failure is fixed only by a dated amendment
committed before the read it affects):
  FL0 OFF = BASE: REL0 seed 0 digest equals REL seed 0 digest on MAIN238 and on TGT.
  FL1 RECORDS REPRODUCTION: h1_memory._paired on row 238's kept records (diag/out/row238/records/main238-c2-n1500/edit/
      TVbc, TVbcR, TVbcO) gives the before / after / change / SE above, each within 1e-12 of row 238's report.json.
  FL2 TREE TIE: RELE0 seed 0 MAIN238 digest equals row 238's kept TVbcR seed 0 digest, and its TGT digest equals row
      219's kept TVbcR seed 0 (diag/out/row219/records/targets-n1500/edit/TVbcR): today's tree, with switch
      off, is the tree those records came from.
  FL3 PLANT: TVbcOE0 seeds 0-3 MAIN238 digests equal row 238's kept TVbcO, and OCC_retest_drop TVbcOE0 minus kept TVbc,
      paired, is +.0541276 (within 1e-12) and "+" at 3 SE: the instrument sees a planted OCC_SD .3.
  FL4 INERT (MIRROR): M32 minus P32, paired: OCC_retest_drop |change| < 3 paired SE; and at most 4 of the 32 banded
      targets change by >= 3 paired SE (with 4 seeds, P(|t_3| >= 3) = .0577, so 33 independent nulls give 5 or more
      with probability .039). Its centre is 0 (above).
  Resolution (reported, not gating): the paired SE of OCC_retest_drop at each point beside the band's half-width .025.

READ, per point p in {0.22, 0.32, 0.37}, against REL, paired by seed:
  OCC_retest_drop: the point's seed mean, "IN BAND", "BELOW" or "ABOVE" [.03, .08]; "AT EDGE" added where the mean is
    within 3 paired SE of an edge. Beside: OCC_rt_same, OCC_rt_week and the ST3 keys (h1_memory._paired at 3 SE).
  TARGETS (row 242's tgt_rows rule): a target is PUSHED OUT when REL's seed mean is inside its band, the point's is
    outside, and the change is >= 3 paired SE. Disclosed beside, deciding nothing: OUT BUT NOT CLEAR (outside, change
    < 3 SE), and AWAY (already outside at REL, moving away at 3 SE).
  Per point verdict: "ROW 239 OCC_SD <p>: OCC_retest_drop <v> (change <c>, SE <se>) <IN BAND|BELOW|ABOVE>[, AT EDGE];
    TARGETS PUSHED OUT: <NONE|keys>"

VERDICT (one of, in this order):
  "ROW 239: OCC_SD 0.32 SETTLES ('S SOURCE VALUE): OCC_retest_drop <v> IN [.03, .08], NO TARGET PUSHED OUT"
      if P32 is IN BAND and pushes no target out.
  "ROW 239: OCC_SD 0.32 <BELOW|ABOVE|COSTS <keys>>; OCC_SD <p> SETTLES WITHIN THE SOURCE RANGE: OCC_retest_drop <v> IN
      [.03, .08], NO TARGET PUSHED OUT" if another registered point qualifies (the one whose mean is nearest .06).
  "ROW 239: OCC_SD IN BAND COSTS <keys> (at OCC_SD <p>)" if some point is IN BAND but every in-band point pushes a
      target out (named at the in-band point nearest .06).
  "ROW 239: NOT SETTLED: NO REGISTERED POINT PUTS OCC_retest_drop IN [.03, .08] (0.22 <v>, 0.32 <v>, 0.37 <v>)".
  Beside: "MIRROR AGREES" if M32 pushes the same targets out as P32 and lands in the same OCC class, else "MIRROR
  DIFFERS (<what>): THE 0.32 READ IS WITHIN NOISE THERE" (disclosed; it does not change the verdict).
  Recommendation (to David; adoption is his): set OCC_SD to the settling value on the release base, or keep it 0 and
  disclose the named cost, or carry OCC_retest_drop as a disclosed miss.

PRIORS (before any run). OCC_retest_drop grows about as OCC_SD^2 (an added shared variance): from REL's about -.003 and
  row 238's +.054 at .3 on Vbc, about .02-.03 at 0.22 (BELOW or AT EDGE), .05-.06 at 0.32 (IN), .07-.08 at 0.37 (IN, AT
  EDGE). An occasion error lowers every test-score correlation a little, so the correlational targets near a lower edge
  are the likely cost: V8E_ach_to_value (.095 at REL in [.09, .14]), V8E5_effort_on_value_given_sc (.272, [.25, .45]),
  V8E_r_effort_pre (.282, [.25, .35]). Flight 1's candidate f1occ ran OCC_SD .32. FL0-FL3 pass exactly;
  FL4 passes. Most likely verdict: 0.32 settles, or costs V8E_ach_to_value.

PLACEMENT (local only). Measured per job: MAIN238 279-336 s (row 238's kept records,
  `seconds`); TGT 139-146 s (row 219's kept TVbcR). Peak memory about .4 GB a worker (row 219). 26 x 330 + 22 x 145 =
  about 11,800 core-seconds; 4 workers (nproc 4, nice 10, one BLAS thread each): about 55 min wall, under the bash
  cgroup's 14,338,744,320 bytes by far. Launched detached with a tracked watcher (CLAUDE.md). Scratch under
  shared.paths.scratch_root()/row239 (LDA_SCRATCH_DIR, a working copy), deleted at the end; records kept in
  diag/out/row239/records/.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row239_occ_sd.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row239_occ_sd.py runs     # the 48 jobs
    LDA_SCRATCH_DIR=<scratch> python3 diag/row239_occ_sd.py report              # floor, then the reads

AMENDMENT 1 (21 Nov, 01:35, operational only; committed before any record was read; nothing in the design, controls,
  floor or verdicts changes). The first launch failed every job at import: emulator/emulator.py refuses to load without
  EMU_SCRATCH, and the job process does not inherit the readouts' setdefault in time. No record was made (failed jobs
  are never kept). The runs are launched with EMU_SCRATCH=<scratch>/row239/emu as well:
    LDA_SCRATCH_DIR=<scratch> EMU_SCRATCH=<scratch>/row239/emu nice -n 10 python3 diag/row239_occ_sd.py runs

AMENDMENT 2 (21 Nov, 02:25, after the first report and before any point was read; no read rule, threshold or verdict
  string changes). The first report printed "ROW 239: FLOOR FAIL: NOT READ (FL2, FL3)": FL0, FL1 and FL4 passed, FL2's
  TGT tie passed, and FL2's and FL3's MAIN238 whole-readout digests differed from row 238's kept records on every
  record. Cause, found by reading the records and the diff, not assumed: every harness statistic (OCC_rt_same,
  OCC_rt_week, OCC_retest_drop, the seven ST3 keys) is bit-identical to row 238's kept TVbcR (RELE0 seed 0) and TVbcO
  (TVbcOE0 seeds 0-3), and FL3's plant change reproduces +.054127588118729586 exactly; only `rest_digest` differs. The
  rest is patterns.main's other statistics, whose definitions changed after row 238 (/ row 251: C4t
  and C4m now count miserr & ~miserr_elim, and the C4S keys are computed beside them;: row 184/186
  hooks, off by default). Those are readout definitions, not world changes: the TGT tie (world draws through the whole
  run) is exact. The registration's FL2/FL3 used the whole digest where the design's intent was the tree's identity on
  what this row reads. So FL2 (MAIN238) and FL3's digest check now compare the harness statistics exactly (`stats`,
  the dict row 238's readout keeps), and FL2's TGT digest tie stays as registered. DISCLOSED: the failed report also
  printed FL4's paired OCC_retest_drop for P32 (.0570) and M32 (.0581), so P32's OCC value was seen before this
  amendment; this amendment changes no rule that reads it.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(WM / "lab"))
import clone_lab as CL  # noqa: E402
from clone_lab import Lab, Readout, fit_config_bands, WMREL  # noqa: E402
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402

SCR = _paths.scratch_root() / "row239"
OUT = HERE / "out" / "row239"
KEEP = OUT / "records"
R238 = HERE / "out" / "row238"
R238REC = R238 / "records" / "main238-c2-n1500" / "edit"
R219TGT = HERE / "out" / "row219" / "records" / "targets-n1500" / "edit"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = [0, 1, 2, 3]
K3 = 3.0
BAND = (0.03, 0.08)
CENTRE = 0.06
VBC = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True}
REL = {**VBC, "G9_R102": 1}
POINTS = {"P22": 0.22, "P32": 0.32, "P37": 0.37}
SPECS = {"REL": {"set": dict(REL)},
         **{k: {"set": {**REL, "OCC_SD": v}} for k, v in POINTS.items()},
         "M32": {"set": {**REL, "OCC_SD": -0.32}},
         "REL0": {"set": {**REL, "OCC_SD": 0.0}},
         "RELE0": {"set": {**REL, "ELIM_NO_CORRECT": 0}},
         "TVbcOE0": {"set": {**VBC, "OCC_SD": 0.3, "ELIM_NO_CORRECT": 0}}}
RD_MAIN = Readout.custom("row238_occ_st3:readout", {"n": 1500}, name="main238-c2-n1500")
RD_TGT = Readout.targets()
PLANT = {"change": 0.054127588118729586, "se": 0.002235517649201477}
R238_READS = {"TVbc": 0.008100883319728044, "TVbcR": -0.0032683484728593636, "change": -0.011369231792587408,
              "se": 0.002348880866723187}
MIRROR_MAX_CLEAR = 4


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha)


def _jobs(L):
    js = []
    for sp in ("REL", "P22", "P32", "P37", "M32", "TVbcOE0"):
        js += [L.job(RD_MAIN, "edit", sp, s, pythonpath=PYPATH) for s in SEEDS]
    js += [L.job(RD_MAIN, "edit", sp, 0, pythonpath=PYPATH) for sp in ("REL0", "RELE0")]
    for sp in ("REL", "P22", "P32", "P37", "M32"):
        js += [L.job(RD_TGT, "edit", sp, s, pythonpath=PYPATH) for s in SEEDS]
    js += [L.job(RD_TGT, "edit", sp, 0, pythonpath=PYPATH) for sp in ("REL0", "RELE0")]
    return js


def runs():
    L = lab()
    js = _jobs(L)
    assert len(js) == 48, len(js)
    r = L.run(js, workers=int(os.environ.get("WORKERS", "4")))
    print(json.dumps({k: v for k, v in r.items() if k != "done"}, default=str)[:2000])


def _recs(L, rd, spec, seeds=SEEDS):
    return L.load(rd, "edit", spec, seeds, strict=True)


def _kept(path_dir, spec, seed):
    return json.loads((path_dir / spec / f"seed{seed}.json").read_text())


def _band_class(x):
    return "IN BAND" if BAND[0] <= x <= BAND[1] else ("BELOW" if x < BAND[0] else "ABOVE")


def tgt_rows(ref, arm, bands):
    """Row 242's tgt_rows rule on two {seed: stats} dicts."""
    se_ = CL.side_effects(ref, arm, bands=bands)
    rows = {}
    for k, r in se_["rows"].items():
        if r["identical"]:
            rows[k] = {"identical": True}
            continue
        clear = abs(r["change"]) >= K3 * r["paired_se"] if r["paired_se"] > 0 else r["change"] != 0
        row = {**{x: r[x] for x in ("head", "edit", "change", "paired_se")}, "clear_3se": bool(clear)}
        if k in bands:
            bd = bands[k]

            def dist(x, bd=bd):
                return max(bd[0] - x, 0.0, x - bd[1])
            dh, de = dist(r["head"]), dist(r["edit"])
            row.update({"band": list(bd), "ref_in_band": dh == 0, "edit_in_band": de == 0,
                        "band_move": "toward" if de < dh else ("away" if de > dh else "inside")})
            row["pushed_out"] = bool(row["ref_in_band"] and not row["edit_in_band"] and clear)
            row["out_not_clear"] = bool(row["ref_in_band"] and not row["edit_in_band"] and not clear)
            row["away_already_out"] = bool(not row["ref_in_band"] and row["band_move"] == "away" and clear)
        rows[k] = row
    return rows


def floor(L):
    import h1_memory as H
    f = {}
    # FL0
    m = {sp: _recs(L, RD_MAIN, sp, [0])[0]["digest"] for sp in ("REL", "REL0")}
    t = {sp: _recs(L, RD_TGT, sp, [0])[0]["digest"] for sp in ("REL", "REL0")}
    f["FL0_off_equals_base"] = {"main": m["REL"] == m["REL0"], "tgt": t["REL"] == t["REL0"]}
    # FL1
    kept = {sp: [_kept(R238REC, sp, s) for s in SEEDS] for sp in ("TVbc", "TVbcR", "TVbcO")}
    rr = H._paired(kept["TVbc"], kept["TVbcR"])["OCC_retest_drop"]
    pl = H._paired(kept["TVbc"], kept["TVbcO"])["OCC_retest_drop"]
    rep238 = json.loads((R238 / "report.json").read_text())
    got = {"TVbc": rr["before"], "TVbcR": rr["after"], "change": rr["change"], "se": rr["se"],
           "plant_change": pl["change"], "plant_se": pl["se"]}
    want = {**R238_READS, "plant_change": PLANT["change"], "plant_se": PLANT["se"]}
    rep_ok = (abs(rep238["reads"]["OCC_retest_drop"]["change"] - rr["change"]) < 1e-12
              and abs(rep238["F1_plant_OCC_SD_0.3"]["change"] - pl["change"]) < 1e-12)
    f["FL1_records"] = {"got": got, "pass": all(abs(got[k] - want[k]) < 1e-12 for k in want) and rep_ok}
    # FL2
    # Amendment 2: MAIN238 is tied on its harness statistics (bit-identical), not the whole-readout digest
    f["FL2_tree_tie"] = {"main": _recs(L, RD_MAIN, "RELE0", [0])[0]["stats"] == _kept(R238REC, "TVbcR", 0)["stats"],
                         "tgt": _recs(L, RD_TGT, "RELE0", [0])[0]["digest"] == _kept(R219TGT, "TVbcR", 0)["digest"]}
    # FL3
    mine = _recs(L, RD_MAIN, "TVbcOE0")
    dig = {r["seed"]: r["stats"] == _kept(R238REC, "TVbcO", r["seed"])["stats"] for r in mine}  # Amendment 2
    p3 = H._paired(kept["TVbc"], mine)["OCC_retest_drop"]
    f["FL3_plant"] = {"digests": dig, "change": p3["change"], "se": p3["se"], "sign": p3["sign"],
                      "pass": all(dig.values()) and abs(p3["change"] - PLANT["change"]) < 1e-12 and p3["sign"] == "+"}
    # FL4
    a, b = _recs(L, RD_MAIN, "P32"), _recs(L, RD_MAIN, "M32")
    occ = H._paired(a, b, k=K3)["OCC_retest_drop"]
    bands = fit_config_bands(L.dir / "head" / WMREL)
    ta = {r["seed"]: r["stats"] for r in _recs(L, RD_TGT, "P32")}
    tb = {r["seed"]: r["stats"] for r in _recs(L, RD_TGT, "M32")}
    tr = tgt_rows(ta, tb, bands)
    clear = sorted(k for k, r in tr.items() if k in bands and r.get("clear_3se"))
    f["FL4_mirror"] = {"OCC_retest_drop": occ, "occ_pass": not occ.get("moves_3se", False),
                       "targets_clear_3se": clear, "n_clear": len(clear), "max_clear": MIRROR_MAX_CLEAR,
                       "pass": (not occ.get("moves_3se", False)) and len(clear) <= MIRROR_MAX_CLEAR}
    fails = [k for k, ok in (("FL0", all(f["FL0_off_equals_base"].values())), ("FL1", f["FL1_records"]["pass"]),
                             ("FL2", all(f["FL2_tree_tie"].values())), ("FL3", f["FL3_plant"]["pass"]),
                             ("FL4", f["FL4_mirror"]["pass"])) if not ok]
    f["verdict"] = "ROW 239 FLOOR PASS" if not fails else f"ROW 239: FLOOR FAIL: NOT READ ({', '.join(fails)})"
    return f, bands


def read_point(L, sp, bands):
    import h1_memory as H
    base, arm = _recs(L, RD_MAIN, "REL"), _recs(L, RD_MAIN, sp)
    keys = H._paired(base, arm, k=K3)
    o = keys["OCC_retest_drop"]
    cls = _band_class(o["after"])
    edge = min(abs(o["after"] - BAND[0]), abs(o["after"] - BAND[1])) < K3 * o["se"]
    ta = {r["seed"]: r["stats"] for r in _recs(L, RD_TGT, "REL")}
    tb = {r["seed"]: r["stats"] for r in _recs(L, RD_TGT, sp)}
    tr = tgt_rows(ta, tb, bands)
    pushed = sorted(k for k, r in tr.items() if r.get("pushed_out"))
    v = (f"ROW 239 OCC_SD {SPECS[sp]['set']['OCC_SD']}: OCC_retest_drop {o['after']:+.4f} (change {o['change']:+.4f}, "
         f"SE {o['se']:.4f}) {cls}{', AT EDGE' if edge else ''}; TARGETS PUSHED OUT: {', '.join(pushed) or 'NONE'}")
    return {"occ": o, "class": cls, "at_edge": bool(edge), "harness_keys": keys, "targets": tr, "pushed_out": pushed,
            "out_not_clear": sorted(k for k, r in tr.items() if r.get("out_not_clear")),
            "away_already_out": sorted(k for k, r in tr.items() if r.get("away_already_out")),
            "clear_moves": sorted(k for k, r in tr.items() if r.get("clear_3se")), "verdict": v}


def report():
    L = lab()
    fl, bands = floor(L)
    rep = {"floor": fl, "label": "development evidence on spent seeds and targets"}
    if fl["verdict"] == "ROW 239 FLOOR PASS":
        pts = {sp: read_point(L, sp, bands) for sp in ("P22", "P32", "P37", "M32")}
        rep["points"] = pts
        ok = [sp for sp in POINTS if pts[sp]["class"] == "IN BAND" and not pts[sp]["pushed_out"]]
        inb = [sp for sp in POINTS if pts[sp]["class"] == "IN BAND"]
        near = lambda xs: min(xs, key=lambda s: abs(pts[s]["occ"]["after"] - CENTRE))  # noqa: E731
        p32 = pts["P32"]
        if "P32" in ok:
            v = (f"ROW 239: OCC_SD 0.32 SETTLES ('S SOURCE VALUE): OCC_retest_drop {p32['occ']['after']:+.4f} IN "
                 "[.03, .08], NO TARGET PUSHED OUT")
        elif ok:
            s = near(ok)
            why = p32["class"] if p32["class"] != "IN BAND" else "COSTS " + ", ".join(p32["pushed_out"])
            v = (f"ROW 239: OCC_SD 0.32 {why}; OCC_SD {POINTS[s]} SETTLES WITHIN THE SOURCE RANGE: OCC_retest_drop "
                 f"{pts[s]['occ']['after']:+.4f} IN [.03, .08], NO TARGET PUSHED OUT")
        elif inb:
            s = near(inb)
            v = f"ROW 239: OCC_SD IN BAND COSTS {', '.join(pts[s]['pushed_out'])} (at OCC_SD {POINTS[s]})"
        else:
            v = ("ROW 239: NOT SETTLED: NO REGISTERED POINT PUTS OCC_retest_drop IN [.03, .08] (" + ", ".join(
                f"{POINTS[s]} {pts[s]['occ']['after']:+.4f}" for s in POINTS) + ")")
        rep["verdict"] = v
        m = pts["M32"]
        same = m["class"] == p32["class"] and m["pushed_out"] == p32["pushed_out"]
        rep["mirror"] = "MIRROR AGREES" if same else (
            f"MIRROR DIFFERS (M32 {m['class']}, pushed {m['pushed_out']}; P32 {p32['class']}, pushed "
            f"{p32['pushed_out']}): THE 0.32 READ IS WITHIN NOISE THERE")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(json.dumps(fl, indent=1, default=float))
    for sp, p in rep.get("points", {}).items():
        print(p["verdict"])
        print("   out not clear:", p["out_not_clear"], " away (already out):", p["away_already_out"])
        for k in p["clear_moves"]:
            r = p["targets"][k]
            print(f"   TGT {k}: {r['head']:+.4f} -> {r['edit']:+.4f} ({r['change']:+.4f}, SE {r['paired_se']:.4f}) "
                  f"{r.get('band', '')} {r.get('band_move', '')}")
        for k, r in sorted(p["harness_keys"].items()):
            if not r.get("identical"):
                print(f"   {k}: {r['before']:+.4f} -> {r['after']:+.4f} ({r['change']:+.4f}, SE {r['se']:.4f})")
    print(rep.get("verdict"), "|", rep.get("mirror"))


if __name__ == "__main__":
    {"setup": setup, "runs": runs, "report": report}[sys.argv[1]]()
