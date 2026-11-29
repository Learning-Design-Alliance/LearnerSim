"""
Fix-queue row 219, the remaining part (David approved 19 Nov): row 102's setting G9_R102 read on what it was
never read on: patterns.main's report-only keys (row 104's callers: LE_d, tf_tg, il_interleaving with IL1's delay
clause, rf1_refutation, sp1_spacing) and the 33 targets, with LESSON_ONE_PATH (row 11) and the restudy-item path (row
10) on top, against Vbc, paired by seed, as diag/h1_memory.py reads a flag. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND
SPENT TARGETS: nothing here is a flight result, a registration or an adoption. This docstring is the
pre-registration; it was committed alone, before any run. Pinned files (world.py, patterns.py, the simulator-statistic
files, flight2_*, score_flight2 and what flight 2's re-pin lists), mechanisms.yaml, targets.yaml and target_registry.py
are not edited; the one edit below is on the clone's edit/ tree only.

WHY. "G9_R102 stays 0 until patterns.main's report-only keys (row 104's callers, IL1's delay clause) and
LESSON_ONE_PATH on top of it are read against Vbc paired by seed". Row 108 read the evaluator part (E1-E13) on 18 Nov;
row 102 read KA, row 30, P13 and the 33 targets against HEAD, not against Vbc with the other flags on.

CLONE. lab/clone_lab.py, Lab.freeze() at HEAD with DEFAULT_FILES: head/ untouched, edit/ = HEAD + EDITS_R10 (below).
Scratch shared/paths scratch_root()/row219. Driver launched with `nice -n 10`; one worker (clone_lab runs each job at
nice 10, one BLAS thread). Spent seeds only. Every per-seed record kept in diag/out/row219/records/.

ROW 10 HAS NO WORLD SWITCH ON MAIN (h1_memory Amendment 1): restudy(item_memory=True) is a call keyword, and
the direct callers in patterns.main (LE_d's) restudy without it. So the row-10 arm is a CLONE-ONLY switch, EDITS_R10:
R10_RESTUDY_ITEM 0 = HEAD; on (1), every restudy() call (any caller, after every wrapper: R56, G9) also studies one
practice item per learner on k (short_item, update_stability(study=True), last_seen) unless the caller already passed
item_memory=True; and evaluator/workarounds.restudy defers to W.restudy under the flag, so no item is studied twice.
This is H1's _r10_wrap (h1_memory EDITS_10) on main's names: the evaluator workaround's labelled APPROXIMATION (which
item, one per restudy), not a sourced rule. It is exported as diag/row219_r10_switch.patch for the main session.

READOUTS (world side only; the evaluator's design fix R58_DESIGN_FIX is a harness flag that neither readout reads, so
Vbc here is h1_memory's TVbc):
  TGT   the 33 C2 targets (h1_memory.RD_TGT: Readout.targets, N 1500).
  MAIN  patterns.main at C2, N 1500 (h1_memory.RD_MAIN: main_reads_103_104.main_readout, unchanged): every statistic
        patterns.main computes, with the six callers' dicts (le_transfer, tf_tg, il_interleaving, rf1_refutation,
        sp1_spacing, p4_assistance).
  Seeds 0-3 for both, paired by seed. WHY THESE (the cheapest that pass the floor): the reference (Vbc) and the row-11
  arm exist as h1-memory-v2's kept records only at N 1500 and seeds 0-3, and the floor compares digests, which needs
  the same N; two seeds leave a paired SE on one degree of freedom, so four is the least that gives h1's paired
  reading. Measured cost (h1-memory-v2 kept records, `seconds`): a TGT job 190-380 s, a MAIN job 510-830 s.
  REUSE (to spend no compute twice): the clone's head/ files are hash-identical to h1-memory-v2's edit/ (lab.json, 23
  of 23 files equal, checked 19 Nov before this file). Given the floor (F0, F1), Vbc's seeds 1-3 and the whole row-11
  arm (h1's TVbc11 = Vbc + LESSON_ONE_PATH 1) are read from h1-memory-v2's kept records (clone_lab.load_kept, readout
  definition checked) instead of being re-run; seed 0 of Vbc is re-run here and must equal the kept record.

SPECS (world constants by "set"):
  base   every flag off.
  TVbc   Vbc: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True.
  TVbcR  (a) Vbc + G9_R102 1.
  TVbcL  (b) Vbc + LESSON_ONE_PATH 1: h1-memory-v2's kept TVbc11 records (not re-run).
  TVbcI  (c) Vbc + R10_RESTUDY_ITEM 1 (the clone-only switch).
  TVbcRLI (d) Vbc + G9_R102 1 + LESSON_ONE_PATH 1 + R10_RESTUDY_ITEM 1.

PREFLIGHT. Lab.side_effects_preflight for TVbcR, TVbcI and TVbcRLI (lab/callers.py: every statistic, target, readout
and known-answer design calling a changed function or reading a changed or set constant, G9_R102's AR/AS included),
saved as preflight-<spec>.json. A caller it names that neither TGT nor MAIN covers is listed as "UNREAD BY THIS STUDY"
with its readout as the next action (E1-E13 were read by row 108; KA and row 30 by row 102).

FLOOR (nothing below is read unless every check passes; else "FLOOR FAIL: NOT READ" and the failing check names the
defect, fixed as a dated amendment before anything is read):
  F0  Flags off = HEAD: edit/ base seed 0 on TGT and MAIN equals h1-memory-v2's kept base seed-0 record digest (made
      on files hash-identical to this clone's head/, i.e. HEAD's model), and head/'s file hashes equal that lab's.
  F1  Vbc reproduces h1_memory: edit/ TVbc seed 0 on TGT and MAIN equals h1-memory-v2's kept TVbc seed-0 digest.
  F2  Each new arm takes: TVbcR, TVbcI and TVbcRLI each differ from Vbc in digest on TGT or MAIN on some seed (clone_lab
      already asserts each constant took in the job's process). An arm identical to Vbc on both reads
      "<ARM>: INERT ON TGT AND MAIN" (not a floor failure for the others; next action: read its call chain).
  Resolution: every "no move" is printed beside its 3 paired SE (MAIN) or the reference seed SD (TGT): a null says only
  that no move larger than that occurred. The paired instrument's power to see a known move was shown by row 104 and
  h1 (F1 and Vbc against head: IL1_d30 -.20, SE .03; SP1_means -.16, SE .005); it is not re-planted here.

READS (each arm against Vbc, paired by seed 0-3; and (d) against (a), i.e. LESSON_ONE_PATH and R10 on top of G9_R102,
the reading names):
  TGT   clone_lab.side_effects(Vbc, arm, bands=fit-config bands): every key moved beyond one Vbc seed SD, with sign,
        size, paired SE and band direction; "moved_away_from_band" as clone_lab reads it.
  MAIN  h1_memory._paired at 3 SE on every numeric statistic patterns.main returns (h1_memory._flatten_main). Banded
        keys (h1_memory.MAIN_BANDS: LE_d, TF_ratio, TG_routine, TG_ratio, IL1_d1, RF1_d) away from their band at 3 SE
        as h1_memory._summary reads it. REPORT-ONLY KEYS (row 104's callers' keys: LE_*, TF_*, TG_*, IL1_*, IL3_*,
        RF1_*, SP1_*) each reported with sign, size and SE, moving or not. IL1's delay clause (the interleaving
        advantage at 30 d exceeds the one at 1 d; row 190): IL1_d30_minus_d1's change at 3 SE, read "TOWARD THE
        CLAUSE" (+), "AWAY FROM THE CLAUSE" (-) or "NO CLEAR MOVE"; a move away is reported against row 190 (sourced,
        not established: a disclosure, next action row 231), not as a failure.
  Per comparison: "<ARM> ON VBC: NO BANDED KEY AWAY" if no TGT key is away from its band beyond one reference seed SD
  and no MAIN banded key is away at 3 SE; else "<ARM> ON VBC: AWAY (<keys>)", OPEN, next action: read the moved key
  against its source and carry it into Vbc's joint fit (a fix-queue row). Sizes of every moved key are listed either way.

THE RULE NEEDS (whether G9_R102 may be turned on):
  "MET: G9_R102 CLEARED TO TURN ON" if the floor passes and (a) vs Vbc, (d) vs Vbc and (d) vs (a) all read NO
  BANDED KEY AWAY. condition is the reading itself; this rule is what the reading must show before the flag is
  turned on. Turning it on is a calibration on spent seeds, so the verdict carries "(adoption is David's: row
  209)" and the report-only keys' moves as disclosures. Otherwise "READ, NOT CLEARED: G9_R102 STAYS OFF (<which
  comparison: keys>)", OPEN, next action: the moved key's source read and the joint fit, a fix-queue row. Attribution
  inside (d) (LESSON_ONE_PATH or R10) is read from (b) and (c) alone; additivity is reported, not tested.
  Row 10: "R10 ON VBC: NO BANDED KEY AWAY: SWITCH PATCH READY (diag/row219_r10_switch.patch)" (next action: the main
  session applies the switch, off by default) or "R10 ON VBC: AWAY (<keys>)" (next action: read LE_d's source, Pan &
  Rickard 2018, before the switch is applied). Row 11: (b) restates h1-memory-v2's read; (d) vs (a) is LESSON_ONE_PATH
  with R10 on top of G9_R102.

    nice -n 10 python3 diag/row219_r102_reads.py setup | floor | reads | report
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
import h1_memory as H  # noqa: E402  (its readouts, Vbc, MAIN_BANDS, _paired, _flatten_main; unchanged)
from clone_lab import Lab, side_effects, fit_config_bands, load_kept, sha_bytes, WMREL  # noqa: E402
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402

SCR = _paths.scratch_root() / "row219"
OUT = HERE / "out" / "row219"
KEEP = OUT / "records"
H1KEEP = H.KEEP  # diag/out/h1-memory-v2/records
assert H1KEEP.name == "records" and "h1-memory-v2" in str(H1KEEP), H1KEEP
PYPATH = H.PYPATH
SEEDS = [0, 1, 2, 3]
RD_TGT, RD_MAIN = H.RD_TGT, H.RD_MAIN
RDS = (RD_TGT, RD_MAIN)
VBC = dict(H.VBC_W)
SPECS = {"TVbc": {"set": dict(VBC)},
         "TVbcR": {"set": {**VBC, "G9_R102": 1}},
         "TVbcI": {"set": {**VBC, "R10_RESTUDY_ITEM": 1}},
         "TVbcRLI": {"set": {**VBC, "G9_R102": 1, "LESSON_ONE_PATH": 1, "R10_RESTUDY_ITEM": 1}}}
NEW = ["TVbcR", "TVbcI", "TVbcRLI"]
KEPT_L = "TVbc11"  # h1-memory-v2's Vbc + LESSON_ONE_PATH 1 (arm b)
REPORT_ONLY_PREFIX = ("LE_", "TF_", "TG_", "IL1_", "IL3_", "RF1_", "SP1_")

# ------------------------------------------------------------------------------------------------ the row-10 switch
EDITS_R10 = [
    ("world.py", "LESSON_ONE_PATH = 0\n",
     "LESSON_ONE_PATH = 0\n"
     "# Fix-queue row 10's world switch (diag/row219_r102_reads.py; NOT REGISTERED; 0 = HEAD bit for bit). On (1): every\n"
     "# restudy() call also studies one practice item per learner (see _r10_wrap), as evaluator/workarounds.restudy does.\n"
     "R10_RESTUDY_ITEM = 0\n"),
    ("world.py",
     "lessons, case_lesson, restudy = _g9_wrap(lessons), _g9_wrap(case_lesson), _g9_wrap(restudy, 3)  # noqa: F811 (3: a restudy pass)\n",
     "lessons, case_lesson, restudy = _g9_wrap(lessons), _g9_wrap(case_lesson), _g9_wrap(restudy, 3)  # noqa: F811 (3: a restudy pass)\n"
     "\n"
     "\n"
     "def _r10_wrap(fn):\n"
     "    \"\"\"Row 10 (R10_RESTUDY_ITEM): after the restudy and every wrapper above, one practice item per learner on k is\n"
     "    studied (short_item, as practice draws it): study stability and last_seen; returns the items. Which item, and one\n"
     "    item per restudy, are the evaluator workaround's APPROXIMATION, not a sourced rule. A caller that already passed\n"
     "    item_memory=True is left as it is.\"\"\"\n"
     "    def wrapped(w: World, idx, k, *a, **kw):\n"
     "        r = fn(w, idx, k, *a, **kw)\n"
     "        if not R10_RESTUDY_ITEM or kw.get(\"item_memory\") or (len(a) > 0 and a[0]):\n"
     "            return r\n"
     "        idx = np.asarray(idx)\n"
     "        cal = calendar(w.day)\n"
     "        item = short_item(w, np.full(len(idx), k))\n"
     "        update_stability(w, idx, item, None, np.zeros(len(idx)), cal, study=True)\n"
     "        w.last_seen[idx, item] = cal\n"
     "        return item\n"
     "    wrapped.__name__, wrapped.__doc__ = fn.__name__, fn.__doc__\n"
     "    return wrapped\n"
     "\n"
     "\n"
     "restudy = _r10_wrap(restudy)  # noqa: F811 (outermost: the workaround ran after W.restudy and its wrappers)\n"),
    ("evaluator/workarounds.py",
     "    \"\"\"W.restudy on component k, plus study stability on one practice item per learner (APPROXIMATION).\"\"\"\n"
     "    idx = np.asarray(idx)\n",
     "    \"\"\"W.restudy on component k, plus study stability on one practice item per learner (APPROXIMATION). Under\n"
     "    world.py's R10_RESTUDY_ITEM (fix-queue row 10) W.restudy does both itself.\"\"\"\n"
     "    idx = np.asarray(idx)\n"
     "    if getattr(W, \"R10_RESTUDY_ITEM\", 0):\n"
     "        return W.restudy(w, idx, k) if scale is None else W.restudy(w, idx, k, scale=scale)\n"),
]


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    L.apply_edits(EDITS_R10, label="row 10 world switch R10_RESTUDY_ITEM (clone only, off = HEAD)")
    L.add_spec("base", {})
    for k, v in SPECS.items():
        L.add_spec(k, v)
    # head/ is hash-identical to h1-memory-v2's edit/ (the precondition for reusing its kept records)
    h1 = json.loads((H1KEEP / "lab.json").read_text())["hashes"]["edit"]
    hd = L.meta["hashes"]["head"]
    same = {f: hd.get(f) == h for f, h in h1.items()}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "setup.json").write_text(json.dumps({"commit": sha, "head_equals_h1v2_edit": same,
                                                "all_equal": all(same.values()) and set(hd) == set(h1)}, indent=1) + "\n")
    print("clone at", sha, "head == h1-memory-v2 edit:", all(same.values()) and set(hd) == set(h1))


def _run(L, jobs):
    r = L.run(jobs, workers=1)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"


def _rec(L, rd, tree, spec, seed):
    r = L.load(rd, tree, spec, [seed], strict=True)
    assert r, f"missing {rd.name} {tree} {spec} s{seed}"
    return r[0]


def _kept(rd, spec, seed):
    r = load_kept(H1KEEP, rd, "edit", spec, [seed])
    assert r, f"no kept h1-memory-v2 record {rd.name} {spec} s{seed}"
    return r[0]


def floor():
    L = lab()
    for s in NEW:
        p = OUT / f"preflight-{s}.json"
        if not p.exists():
            p.write_text(json.dumps(L.side_effects_preflight(s), indent=1, default=str) + "\n")
    _run(L, [L.job(rd, "edit", sp, 0, pythonpath=PYPATH) for sp in ("base", "TVbc") for rd in RDS])
    st = json.loads((OUT / "setup.json").read_text())
    F0 = {rd.name: _rec(L, rd, "edit", "base", 0)["digest"] == _kept(rd, "base", 0)["digest"] for rd in RDS}
    F1 = {rd.name: _rec(L, rd, "edit", "TVbc", 0)["digest"] == _kept(rd, "TVbc", 0)["digest"] for rd in RDS}
    ok = st["all_equal"] and all(F0.values()) and all(F1.values())
    rep = {"head_files_equal_h1v2": st["all_equal"], "F0_flags_off_equals_HEAD": F0, "F1_Vbc_reproduces_h1": F1,
           "verdict": "FLOOR PASS (F0, F1; F2 at report)" if ok else "FLOOR FAIL: NOT READ"}
    (OUT / "floor.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep, indent=1))


def _floor_ok():
    f = json.loads((OUT / "floor.json").read_text())
    assert f["verdict"].startswith("FLOOR PASS"), f["verdict"]


def reads():
    _floor_ok()
    L = lab()
    # one seed of every arm first (each readout), then the rest: an early failure costs one job
    js = [L.job(rd, "edit", sp, s, pythonpath=PYPATH) for s in SEEDS for sp in NEW for rd in RDS]
    _run(L, js)


def recs(L, rd, spec):
    """Per-seed records 0-3: Vbc seed 0 is this clone's (F1), Vbc seeds 1-3 and arm (b) are h1-memory-v2's kept."""
    if spec == "TVbcL":
        return [_kept(rd, KEPT_L, s) for s in SEEDS]
    if spec == "TVbc":
        return [_rec(L, rd, "edit", "TVbc", 0)] + [_kept(rd, "TVbc", s) for s in SEEDS[1:]]
    return [_rec(L, rd, "edit", spec, s) for s in SEEDS]


def compare(L, ref, arm, bands):
    ta = {r["seed"]: r["stats"] for r in recs(L, RD_TGT, ref)}
    tb = {r["seed"]: r["stats"] for r in recs(L, RD_TGT, arm)}
    tgt = side_effects(ta, tb, bands=bands)
    ma, mb = recs(L, RD_MAIN, ref), recs(L, RD_MAIN, arm)
    keys = H._paired(H._flatten_main(ma), H._flatten_main(mb))
    main_moving = {k: v for k, v in keys.items() if not v.get("identical") and v.get("moves_3se")}
    rep = {"TGT": {"identical_digests": all(a["digest"] == b["digest"] for a, b in zip(recs(L, RD_TGT, ref), recs(L, RD_TGT, arm))),
                   "moved_beyond_seed_sd": tgt["moved_beyond_seed_sd"], "moved_away_from_band": tgt["moved_away_from_band"],
                   "rows_moved": {k: r for k, r in tgt["rows"].items() if r["moved"]}},
           "MAIN": {"identical_digests": all(a["digest"] == b["digest"] for a, b in zip(ma, mb)),
                    "n_keys": len(keys), "n_identical": sum(1 for v in keys.values() if v.get("identical")),
                    "moving_3se": main_moving,
                    "report_only": {k: v for k, v in keys.items() if k.startswith(REPORT_ONLY_PREFIX) and "[" not in k}
                    | {k: v for k, v in keys.items() if k.startswith("SP1_means")}}}
    s = H._summary("x", {"KA": {"contrasts": {}}, "TGT": tgt, "MAIN": {"keys": keys}}, H.MAIN_BANDS)
    away = list(tgt["moved_away_from_band"]) + list(s["main_banded_away"])
    rep["main_banded_away"] = s["main_banded_away"]
    rep["away"] = away
    il = keys.get("IL1_d30_minus_d1", {})
    rep["IL1_delay_clause"] = {**il, "read": ("NO CHANGE" if il.get("identical") else
                                             "TOWARD THE CLAUSE" if il.get("sign") == "+" else
                                             "AWAY FROM THE CLAUSE" if il.get("sign") == "-" else "NO CLEAR MOVE")}
    return rep


NAMES = {"TVbcR": "G9_R102 (a)", "TVbcL": "LESSON_ONE_PATH (b)", "TVbcI": "R10 (c)", "TVbcRLI": "ALL THREE (d)"}


def report():
    _floor_ok()
    L = lab()
    bands = fit_config_bands(L.dir / "head" / WMREL)
    rep = {"floor": json.loads((OUT / "floor.json").read_text()), "comparisons": {}}
    for arm in ("TVbcR", "TVbcL", "TVbcI", "TVbcRLI"):
        rep["comparisons"][f"{arm}-vs-TVbc"] = compare(L, "TVbc", arm, bands)
    rep["comparisons"]["TVbcRLI-vs-TVbcR"] = compare(L, "TVbcR", "TVbcRLI", bands)
    inert = [a for a in NEW if rep["comparisons"][f"{a}-vs-TVbc"]["TGT"]["identical_digests"]
             and rep["comparisons"][f"{a}-vs-TVbc"]["MAIN"]["identical_digests"]]
    rep["F2_inert"] = [f"{NAMES[a]}: INERT ON TGT AND MAIN" for a in inert]
    for c, r in rep["comparisons"].items():
        arm = c.split("-vs-")[0]
        name = NAMES[arm] + (" ON G9_R102" if c.endswith("TVbcR") else " ON VBC")
        r["verdict"] = f"{name}: NO BANDED KEY AWAY" if not r["away"] else f"{name}: AWAY ({', '.join(r['away'])})"
    need = ("TVbcR-vs-TVbc", "TVbcRLI-vs-TVbc", "TVbcRLI-vs-TVbcR")
    bad = [f"{c}: {', '.join(rep['comparisons'][c]['away'])}" for c in need if rep["comparisons"][c]["away"]]
    rep["verdict_g9_r102"] = ("MET: G9_R102 CLEARED TO TURN ON (adoption is David's: row 209)" if not bad and not
                    any("R (a)" in x or "ALL" in x for x in rep["F2_inert"]) else
                    f"READ, NOT CLEARED: G9_R102 STAYS OFF ({'; '.join(bad) or 'an arm is inert'})")
    c10 = rep["comparisons"]["TVbcI-vs-TVbc"]
    rep["R10"] = ("R10 ON VBC: NO BANDED KEY AWAY: SWITCH PATCH READY (diag/row219_r10_switch.patch)" if not c10["away"]
                  else f"R10 ON VBC: AWAY ({', '.join(c10['away'])})")
    rep["patch"] = L.export_patch(HERE / "row219_r10_switch.patch")
    mkeys = set(H._flatten_main(recs(L, RD_MAIN, "TVbc"))[0]["stats"]) | set(recs(L, RD_TGT, "TVbc")[0]["stats"])
    pre = {}
    for s in NEW:
        p = json.loads((OUT / f"preflight-{s}.json").read_text())
        stats = [x for v in (p.get("statistics") or {}).values() if isinstance(v, list) for x in v if isinstance(x, dict)]
        unread = []
        for x in stats:
            ks = [k.rstrip("*") for k in x.get("keys", [])]
            if not any(m == k or m.startswith(k) or m.split(".")[-1].startswith(k) for k in ks for m in mkeys):
                unread.append(x["statistic"])
        pre[s] = {"statistics_named": sorted({x["statistic"] for x in stats}),
                  "UNREAD BY THIS STUDY": sorted(set(unread)),
                  "evaluator_and_known_answers": "read by row 108 (E1-E13) and row 102 (KA, row 30); not re-read here"}
    rep["preflight"] = pre
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
    for c, r in rep["comparisons"].items():
        print(f"== {c}: {r['verdict']}")
        for k, v in r["TGT"]["rows_moved"].items():
            print(f"   TGT {k}: {v['head']:+.4f} -> {v['edit']:+.4f} ({v['change']:+.4f}, SE {v['paired_se']:.4f}, "
                  f"ref SD {v['head_seed_sd']:.4f}) {v.get('band_move', '')}")
        for k, v in sorted(r["MAIN"]["report_only"].items()):
            if v.get("identical"):
                print(f"   MAIN {k}: identical")
            else:
                print(f"   MAIN {k}: {v['before']:+.4f} -> {v['after']:+.4f} ({v['change']:+.4f}, SE {v['se']:.4f}) "
                      f"{'MOVES ' + v['sign'] if v['moves_3se'] else 'no clear move'}")
        oth = [k for k in r["MAIN"]["moving_3se"] if k not in r["MAIN"]["report_only"]]
        print(f"   MAIN other keys moving at 3 SE: {len(oth)} of {r['MAIN']['n_keys']}")
        print(f"   IL1 delay clause: {r['IL1_delay_clause']['read']}")
    print(rep["F2_inert"], "\n", rep["verdict_g9_r102"], "\n", rep["R10"])


def beyond():
    """NOT PRE-REGISTERED (written after report, 19 Nov; as row 104 opened row 190 beyond its rule): every MAIN key with a
    live band in targets.bands() (the registered bands, corrections applied), not only h1's six MAIN_BANDS, read with
    the TGT rule (moved beyond one Vbc seed SD; band direction). Reported as disclosures; it does not change a verdict."""
    import numpy as np
    sys.path.insert(0, str(WM))
    import targets as T
    B = T.bands()
    L = lab()
    out = {}
    for c in ("TVbcR-vs-TVbc", "TVbcRLI-vs-TVbc", "TVbcRLI-vs-TVbcR"):
        ref, arm = c.split("-vs-")[1], c.split("-vs-")[0]
        a = H._flatten_main(recs(L, RD_MAIN, ref))
        b = H._flatten_main(recs(L, RD_MAIN, arm))
        rows = {}
        for k in sorted(a[0]["stats"]):
            kk = k.split("[")[0]
            if kk not in B or not isinstance(B[kk], (list, tuple)):
                continue
            va = np.array([r["stats"][k] for r in a]); vb = np.array([r["stats"][k] for r in b])
            ch, sd = float(vb.mean() - va.mean()), float(va.std(ddof=1))
            if abs(ch) <= sd:
                continue
            lo, hi = B[kk]
            d = lambda x: max(lo - x, 0.0, x - hi)  # noqa: E731
            dm = "away" if d(vb.mean()) > d(va.mean()) else ("toward" if d(vb.mean()) < d(va.mean()) else "inside")
            rows[k] = {"band": [lo, hi], "ref": float(va.mean()), "arm": float(vb.mean()), "change": ch, "ref_seed_sd": sd,
                       "paired_se": float((vb - va).std(ddof=1) / 2), "band_move": dm}
        out[c] = {"moved_beyond_seed_sd": rows, "away": [k for k, r in rows.items() if r["band_move"] == "away"]}
    (OUT / "beyond-rule.json").write_text(json.dumps(out, indent=1) + "\n")
    for c, r in out.items():
        print(c, "away:", r["away"])
        for k, v in r["moved_beyond_seed_sd"].items():
            print(f"   {k} {v['band']}: {v['ref']:+.3f} -> {v['arm']:+.3f} ({v['change']:+.3f}, SE {v['paired_se']:.3f}, SD {v['ref_seed_sd']:.3f}) {v['band_move']}")


if __name__ == "__main__":
    {"setup": setup, "floor": floor, "reads": reads, "report": report, "beyond": beyond}[sys.argv[1]]()
