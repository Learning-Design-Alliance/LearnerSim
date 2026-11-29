"""
Fix-queue row 8 (heavy batch 1, group H2): split attempt()'s help_ok, which turns off asking for help AND rapid
guessing, goal-driven behaviours (gaming, careless, harvest, protest) and attribution (and with attribution the error
run and so the quit rule's run term), into a hints switch and a disengagement switch, behind a default-off flag, on a
CLONE. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS. This docstring is the pre-registration; it was
committed alone, before any run. Pinned files are not edited: the patch is exported for the main session.

WHAT IS WRONG. world.py attempt(help_ok=False) is the only per-call way to turn hints off, and the same flag gates the
rapid-guessing draw, the goal-driven behaviours and attribute(). The evaluator worked around it
(evaluator/workarounds.install_hints_switch,: HELP_PROP 0 for the call, help_ok True), tested in
evaluator/test_workarounds.py. Five patterns.py statistics still call help_ok=False (ld_practice, le_transfer, tf_tg,
il_interleaving, sp1_spacing; keys LD_*, LE_d, TF_*, TG_*, IL1_*, IL3_*, SP1_*; IL1_d1 has role acceptance in
targets.yaml, LD_high, LD_low, LE_d, TF_ratio, TG_ratio and TG_routine report-only), so their learners never disengage.

THE PATCH (EDITS below; exported as diag/h2_help_ok.patch, world.py only, applying to HEAD alone).
  HELP_SPLIT = 0 (module constant, beside HELP_PROP) and a new keyword attempt(..., disengage=True).
    ask block runs if   help_ok or (HELP_SPLIT and disengage), with rate HELP_PROP if help_ok else 0;
    rapid guessing, goal behaviours and attribution run if   disengage and (help_ok or HELP_SPLIT).
  HELP_SPLIT 0 with the default disengage: both conditions reduce to help_ok, the rate to HELP_PROP: HEAD, bit for bit.
  HELP_SPLIT 1: help_ok=False turns off asking only. The ask block still runs at rate 0, so its draws are made exactly
  as the workaround makes them (HELP_PROP 0, help_ok True): attempt(help_ok=False) under the flag is the evaluator's
  attempt(hints=False), bit for bit, and the evaluator could drop the workaround with no change to any advice already
  computed. A caller that wants HEAD's meaning (no hints and no disengagement) passes help_ok=False, disengage=False,
  which skips the ask block and is HEAD's help_ok=False bit for bit. Draw cost of that choice: on a domain outside
  TAUGHT (il_interleaving's and sp1_spacing's chess and typing) the flag changes nothing but the ask block's two draws,
  so those statistics move by stream noise only (read at 3 SE). patterns.py is NOT edited: whether each of the five
  statistics meant "no hints" or "no hints and no disengagement" is a decision for the main session (below).

SPECS. base (flag off); HS1 {HELP_SPLIT 1}. Clone: lab/clone_lab.py at HEAD, scratch shared/paths
scratch_root()/help-ok-split; one worker, nice 10; records kept in diag/out/help-ok-split/records/.

FLOOR (nothing below is read unless all pass; else "FLOOR FAIL: NOT READ"):
  H0  Flag off: edit/ reproduces head/ bit for bit (digest) on the 33 targets, the evaluator comparisons
      (diag/quit_curve.evals_readout), FIVE (below) and UNIT (below), seed 0.
  H1  UNIT (custom readout: the seed-0 world at N 200 advanced to day 60, the workaround test's warm(60); 8 attempts on
      the second maths component, as test_workarounds.practise), each variant from a fresh branch, digest over the
      returned answers, the log rows written, and the state the test compares (theta, half, fam, fam_peak, span, prim,
      last_prac, stab, last_seen, helpless, beta, goal_state, last_attr, err_run, gaming, rng state):
      (a) edit HS1, help_ok=False  ==  head, hints=False (the workaround): the evaluator's tested behaviour, bit for bit;
      (b) edit HS1, help_ok=False, disengage=False  ==  head, help_ok=False: HEAD's meaning kept, bit for bit;
      (c) edit HS1, default call  ==  head, default call;
      (d) the workaround test's own assertions, with help_ok=False under HS1 in place of hints=False: nobody helped
          (gaming's help code excepted), goal behaviours > 0, rapid guesses more than HEAD's help_ok=False gives, and
          helplessness, beta, goals and last attribution all moved;
      (e) evaluator/test_workarounds.py, run unchanged on the edit tree with the flag off: every test passes.
  The evaluator readout under HS1 must equal base at seed 0 (the evaluator never passes help_ok=False); listed as H1(f).

READOUTS (after the floor):
  FIVE  custom readout: the world at N 1500 (defaults) run by school_day to day 300, the day patterns.main computes
        them, then ld_practice, le_transfer, tf_tg, il_interleaving and sp1_spacing (each on its own branch), seeds 0-3;
        head base against edit HS1, paired: per key the change, its seed SE and sign at 3 SE (clone_lab.paired_sign).
  TGT   the 33 C2 targets, HS1 against head base (clone_lab.target_side_effects, preflight first, seeds 0-3).

VERDICTS (fixed here; PLAYBOOK §12.0):
  Floor: "FLOOR PASS" / "FLOOR FAIL: NOT READ" (next: the failing check names the defect in the patch; fix as a dated
    amendment and rerun; row 8 stays OPEN with it named).
  Evaluator: "EVALUATOR ADVICE UNCHANGED (BIT-IDENTICAL)" (part of the floor; settled: the patch changes no E1-E13).
  Five statistics: "THE FIVE STATISTICS: NO KEY MOVES AT 3 SE" or "THE FIVE STATISTICS: <n> KEYS MOVE AT 3 SE (<list>)".
    Next action either way, for the main session (a decision, not an automatic one): for each of the five, choose
    "hints off only" (HS1 as is) or "HEAD's meaning" (add disengage=False at its call sites), re-read IL1_d1 against its
    acceptance band and the report-only keys, and record the choice in the fix-queue row.
  Targets: "TARGETS: BIT-IDENTICAL" (expected: none of the 33 passes help_ok=False) or "TARGETS: <n> MOVED" (next: the
    preflight's call chain names why; re-read in the main session).
  Patch: "PATCH READY FOR MAIN SESSION" if the floor passes and the patch applies to HEAD alone, and together with
    diag/h2_quit_curve.patch in either order; else "PATCH NOT READY: <reason>".

HARNESS FIXES AFTER THE FIRST FLOOR RUN (17 Nov 2026; the registered rules unchanged, nothing below the floor run or
read): (1) H0 on UNIT compares the variants both trees run (default, help_ok=False, hints=False) by their own digests:
the edit tree also runs help_ok=False, disengage=False, which HEAD's attempt has no keyword for, so the readout-level
digest could never match; (2) H1(e) runs evaluator/test_workarounds.py (which the clone does not freeze) from a scratch
copy of the edit tree with the file taken from the frozen commit; (3) the unit readout detects the keyword by
HELP_SPLIT's presence (attempt is wrapped at import, so its signature reads *a, **k; readout renamed unit-n200-v2, the
first records kept). The first run's floor.json (FLOOR FAIL on (1) and (2) alone, every H1(a)-(d), (f) passing) is
kept as floor-run1.json.

    python3 diag/help_ok_split.py setup | floor | five | targets | report | patch
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
WMREL = layout.MODEL_REL
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, paired_sign, WMREL as _W  # noqa: E402
import clone_lab as CL  # noqa: E402  (applied_on_head, main_base: the pre-applied route)
sys.path.remove(str(WM / "lab"))
assert _W == WMREL
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = _paths.scratch_root() / "help-ok-split"
OUT = HERE / "out" / "help-ok-split"
KEEP = OUT / "records"
WORKERS = 1
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = [0, 1, 2, 3]
K = 3.0

# ------------------------------------------------------------------------------------------------ the patch
C_OLD = "HELP_PROP, HINT_GEN, HINT_REMOVES, HINT_BOOST = 0.5, 0.8, 2, 1.0\n"
C_NEW = C_OLD + (
    "# Fix-queue row 8 (heavy batch H2): HELP_SPLIT 1 makes attempt(help_ok=False) turn off asking for help only (the ask\n"
    "# runs at rate 0, so its draws match evaluator/workarounds.install_hints_switch); rapid guessing, goal behaviours and\n"
    "# attribution then run unless the caller also passes disengage=False (HEAD's help_ok=False). 0: help_ok gates all.\n"
    "HELP_SPLIT = 0\n")
SIG_OLD = "            help_ok=True, cued=None, fmt=None, sel_hi=None):\n"
SIG_NEW = "            help_ok=True, cued=None, fmt=None, sel_hi=None, disengage=True):\n"
DOC_OLD = "    position in the domain a learner may confuse it with (default: taught so far). Returns correctness.\"\"\"\n"
DOC_NEW = ("    position in the domain a learner may confuse it with (default: taught so far). disengage: whether rapid guessing,\n"
           "    goal behaviours and attribution may run; help_ok also gates them unless HELP_SPLIT (row 8). Returns correctness.\"\"\"\n")
ASK_OLD = ("    if help_ok and self_help.any():\n"
           "        g0 = goals(w, idx, d)\n"
           "        ph = judged(w, idx, d, p0)\n"
           "        prop = HELP_PROP * np.exp(")
ASK_NEW = ("    ask_ok = help_ok or bool(HELP_SPLIT and disengage)  # row 8: under HELP_SPLIT help_ok=False zeroes the ask's rate\n"
           "    beh_ok = disengage and (help_ok or bool(HELP_SPLIT))  # and leaves guessing, goal behaviours and attribution on\n"
           "    if ask_ok and self_help.any():\n"
           "        g0 = goals(w, idx, d)\n"
           "        ph = judged(w, idx, d, p0)\n"
           "        prop = (HELP_PROP if help_ok else 0.0) * np.exp(")
RG_OLD = "    if help_ok and d in TAUGHT:\n        e_rg ="
RG_NEW = "    if beh_ok and d in TAUGHT:\n        e_rg ="
GB_OLD = "    if help_ok and d in TAUGHT:\n        g = goals(w, idx, d)\n"
GB_NEW = "    if beh_ok and d in TAUGHT:\n        g = goals(w, idx, d)\n"
EDITS = [("world.py", C_OLD, C_NEW), ("world.py", SIG_OLD, SIG_NEW), ("world.py", DOC_OLD, DOC_NEW),
         ("world.py", ASK_OLD, ASK_NEW), ("world.py", RG_OLD, RG_NEW), ("world.py", GB_OLD, GB_NEW)]
SPECS = {"HS1": {"set": {"HELP_SPLIT": 1}}}

# ------------------------------------------------------------------------------------------------ readouts
FIVE_FUNCS = ("ld_practice", "le_transfer", "tf_tg", "il_interleaving", "sp1_spacing")
RD_UNIT = Readout.custom("help_ok_split:unit_readout", {"n": 200, "day": 60, "reps": 8}, name="unit-n200-v2")  # v2: the keyword test fixed (v1's records kept)
RD_FIVE = Readout.custom("help_ok_split:five_readout", {"n": 1500, "day": 300}, name="five-n1500")
RD_EVALS = Readout.custom("quit_curve:evals_readout", {}, name="evals-e1-e13")
RD_TGT = Readout.targets()
STATE = ("theta", "half", "fam", "fam_peak", "span", "prim", "last_prac", "stab", "last_seen", "helpless", "beta",
         "goal_state", "last_attr", "err_run", "gaming")


def _set(W, spec):
    assert set(spec) <= {"set"}, spec
    for k, v in spec.get("set", {}).items():
        assert hasattr(W, k), f"{k} is not a world constant"
        setattr(W, k, type(getattr(W, k))(v))
        assert getattr(W, k) == type(getattr(W, k))(v)


def unit_readout(root, spec, seed, params):
    """H1's variants on one tree. Variants a keyword does not exist for on that tree are not run there."""
    import numpy as np
    import clone_lab as CL
    import world as W
    import workarounds as WA
    CL._assert_tree(root)
    _set(W, spec)
    W.N_LEARNERS = n = int(params["n"])
    WA.install_hints_switch(W)
    w0 = W.build(seed)
    while w0.day < int(params["day"]):
        W.school_day(w0)
    has_dis = hasattr(W, "HELP_SPLIT")  # the tree with the keyword (attempt is wrapped at import, so its signature is *a, **k)
    variants = {"default": {}, "help_off": {"help_ok": False}, "hints_off": {"hints": False}}
    if has_dis:
        variants["help_off_dis_off"] = {"help_ok": False, "disengage": False}
    idx, k = np.arange(n), W.comp(W.MATHS, 1)
    stats, digests = {}, {}
    for name, kw in variants.items():
        w = W.branch(w0)
        log0 = len(w.log["learner"])
        st0 = {a: getattr(w, a).copy() for a in ("helpless", "beta", "goal_state", "last_attr")}
        ys = [W.attempt(w, idx, W.MATHS, np.full(n, k), np.full(n, -1), log=True, **kw) for _ in range(int(params["reps"]))]
        L = {key: np.concatenate(v[log0:]) for key, v in w.log.items()}
        stats[name] = {"helped": int(((L["help"] > 0) & (L["behav"] != 1)).sum()), "behav": int((L["behav"] > 0).sum()),
                       "guess": int(L["guess"].sum()),
                       "moved": {a: bool(not np.array_equal(st0[a], getattr(w, a))) for a in st0}}
        digests[name] = CL.digest({"y": ys, "log": L, "state": {a: getattr(w, a) for a in STATE},
                                   "rng": repr(w.rng.bit_generator.state)})
    CL._assert_tree(root)
    return {"stats": {"variants": stats, "digests": digests}, "digest": CL.digest(digests)}


def five_readout(root, spec, seed, params):
    import numpy as np
    import clone_lab as CL
    import world as W
    CL._assert_tree(root)
    _set(W, spec)
    W.N_LEARNERS = int(params["n"])
    import patterns as P
    CL._assert_tree(root)
    w = W.build(seed)
    while w.day < int(params["day"]):
        W.school_day(w)
    out = {}
    for f in FIVE_FUNCS:
        out.update(getattr(P, f)(w))
    CL._assert_tree(root)
    flat = {}
    for k, v in out.items():
        if isinstance(v, list):
            for i, x in enumerate(v):
                flat[f"{k}[{i}]"] = float(x)
        else:
            flat[k] = float(v)
    return {"stats": flat, "digest": CL.digest({k: np.asarray(v) for k, v in out.items()})}


# ------------------------------------------------------------------------------------------------ driver
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    # 18 Nov 2026: superseded on main by HELP_OK_SPLIT and hints=; this patch was not ported.
    if CL.applied_on_head("HELP_OK_SPLIT"):
        raise SystemExit("help_ok_split: superseded by main's HELP_OK_SPLIT; not ported, nothing to clone")
    L = lab()
    sha = L.freeze()
    L.apply_edits(EDITS, label="row 8 help_ok split (HELP_SPLIT 0)")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _rec(L, rd, tree, spec, seed=0):
    r = L.load(rd, tree, spec, [seed], strict=True)
    assert r, f"missing {rd.name} {tree} {spec} s{seed}"
    return r[0]


def floor():
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    rds = (RD_TGT, RD_EVALS, RD_FIVE, RD_UNIT)
    L.run([L.job(rd, t, "base", 0, pythonpath=PYPATH) for rd in rds for t in ("head", "edit")]
          + [L.job(rd, "edit", "HS1", 0, pythonpath=PYPATH) for rd in (RD_UNIT, RD_EVALS)], workers=WORKERS)
    H0 = {rd.name: _rec(L, rd, "head", "base")["digest"] == _rec(L, rd, "edit", "base")["digest"] for rd in rds
          if rd is not RD_UNIT}
    hu, eu = _rec(L, RD_UNIT, "head", "base")["stats"], _rec(L, RD_UNIT, "edit", "HS1")["stats"]
    eb = _rec(L, RD_UNIT, "edit", "base")["stats"]
    H0[RD_UNIT.name] = all(eb["digests"][v] == hu["digests"][v] for v in hu["digests"])  # the variants both trees run
    hv, ev = hu["variants"], eu["variants"]
    H1 = {"a_help_off_HS1_eq_workaround": eu["digests"]["help_off"] == hu["digests"]["hints_off"],
          "b_dis_off_HS1_eq_head_help_off": eu["digests"]["help_off_dis_off"] == hu["digests"]["help_off"],
          "c_default_HS1_eq_head": eu["digests"]["default"] == hu["digests"]["default"],
          "d_nobody_helped": ev["help_off"]["helped"] == 0,
          "d_behaviours_run": ev["help_off"]["behav"] > 0,
          "d_more_rapid_guessing": ev["help_off"]["guess"] > hv["help_off"]["guess"],
          "d_attribution_moves": all(ev["help_off"]["moved"].values()),
          "f_evaluator_unchanged": _rec(L, RD_EVALS, "edit", "HS1")["digest"] == _rec(L, RD_EVALS, "head", "base")["digest"]}
    import shutil
    import tempfile
    with tempfile.TemporaryDirectory() as td:  # a scratch copy of the edit tree, plus the test file from the commit
        cp = Path(td) / "wm"
        shutil.copytree(L.dir / "edit" / WMREL, cp)
        (cp / "evaluator" / "test_workarounds.py").write_bytes(subprocess.check_output(
            ["git", "show", f"{L.meta['commit']}:{WMREL}/evaluator/test_workarounds.py"], cwd=REPO))
        t = subprocess.run([sys.executable, "-m", "unittest", "test_workarounds"], cwd=cp / "evaluator",
                           capture_output=True, text=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    H1["e_workaround_tests_pass_flag_off"] = t.returncode == 0
    ok = all(H0.values()) and all(H1.values())
    out = {"H0": H0, "H1": H1, "unit": {"head": hv, "edit_HS1": ev}, "workaround_tests": t.stderr[-1500:],
           "verdict": "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ",
           "evaluator": "EVALUATOR ADVICE UNCHANGED (BIT-IDENTICAL)" if H1["f_evaluator_unchanged"] else
           "EVALUATOR CHANGED: FLOOR FAIL", "label": "development evidence on spent seeds"}
    (OUT / "floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("H0", "H1", "verdict", "evaluator")}, indent=1))


def _floor_ok():
    f = json.loads((OUT / "floor.json").read_text())
    if f["verdict"] != "FLOOR PASS":
        raise SystemExit(f"{f['verdict']}: readouts are not read")


def five():
    _floor_ok()
    L = lab()
    print(L.run([L.job(RD_FIVE, "head", "base", s, pythonpath=PYPATH) for s in SEEDS]
                + [L.job(RD_FIVE, "edit", "HS1", s, pythonpath=PYPATH) for s in SEEDS], workers=WORKERS))


def targets():
    _floor_ok()
    L = lab()
    rep = L.target_side_effects("HS1", workers=WORKERS)
    (OUT / "targets-HS1.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
    print(rep["moved_beyond_seed_sd"], rep["identical_keys"], "/", rep["n_keys"])


def report():
    import numpy as np
    _floor_ok()
    L = lab()
    h = {r["seed"]: r["stats"] for r in L.load(RD_FIVE, "head", "base", SEEDS, strict=True)}
    e = {r["seed"]: r["stats"] for r in L.load(RD_FIVE, "edit", "HS1", SEEDS, strict=True)}
    assert len(h) == len(e) == len(SEEDS)
    rows = {}
    for k in sorted(h[SEEDS[0]]):
        d = [e[s][k] - h[s][k] for s in SEEDS]
        if all(x == 0 for x in d):
            rows[k] = {"head": float(np.mean([h[s][k] for s in SEEDS])), "change": 0.0, "sign": "0", "identical": True}
            continue
        ps = paired_sign(d, k=K)
        rows[k] = {"head": float(np.mean([h[s][k] for s in SEEDS])), "edit": float(np.mean([e[s][k] for s in SEEDS])),
                   "change": ps["mean"], "se": ps["se"], "sign": ps["sign"], "identical": False}
    moved = [k for k, r in rows.items() if r["sign"] != "0"]
    five_v = ("THE FIVE STATISTICS: NO KEY MOVES AT 3 SE" if not moved else
              f"THE FIVE STATISTICS: {len(moved)} KEYS MOVE AT 3 SE ({', '.join(moved)})")
    tp = OUT / "targets-HS1.json"
    tv = None
    if tp.exists():
        t = json.loads(tp.read_text())
        tv = ("TARGETS: BIT-IDENTICAL" if t["identical_keys"] == t["n_keys"] else
              f"TARGETS: {len(t['moved_beyond_seed_sd'])} MOVED")
    rep = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "floor": json.loads((OUT / "floor.json").read_text())["verdict"], "seeds": SEEDS, "k": K,
           "verdicts": {"five": five_v, "targets": tv}, "five": rows}
    (OUT / "report.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep["verdicts"], indent=1))
    for k, r in rows.items():
        if not r["identical"]:
            print(f"{k:24s} head {r['head']:+.4f} change {r['change']:+.4f} se {r['se']:.4f} {r['sign']}")


def patch():
    L = lab()
    out = HERE / "h2_help_ok.patch"
    r = L.export_patch(out)
    h = subprocess.run(["git", "apply", "--check", str(out)], cwd=REPO, capture_output=True, text=True)
    r["applies_to_repo_head"] = h.returncode == 0
    qc = HERE / "h2_quit_curve.patch"
    if qc.exists():  # together, in either order, on a scratch copy of HEAD's world.py and evaluate.py
        import tempfile
        both = {}
        for order in ((qc, out), (out, qc)):
            with tempfile.TemporaryDirectory() as td:
                for f in (f"{WMREL}/world.py", f"{WMREL}/evaluator/evaluate.py"):
                    p = Path(td) / f
                    p.parent.mkdir(parents=True, exist_ok=True)
                    p.write_bytes(subprocess.check_output(["git", "show", f"HEAD:{f}"], cwd=REPO))
                ok = True
                for pf in order:
                    ok &= subprocess.run(["git", "apply", str(pf)], cwd=td, capture_output=True).returncode == 0
                both[" then ".join(x.name for x in order)] = ok
        r["applies_with_quit_curve"] = both
    (OUT / "patch.json").write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps(r, indent=1))


if __name__ == "__main__":
    {"setup": setup, "floor": floor, "five": five, "targets": targets, "report": report,
     "patch": patch}[sys.argv[1]]()
