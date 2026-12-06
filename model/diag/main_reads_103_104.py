"""
Fix-queue rows 104 and 103 (approved week-1 items, David): two readings of patterns.main on a CLONE of the simulator.
DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: nothing here is a flight result, a registration or a
calibration, and no constant is adopted. This docstring is the pre-registration; it was committed on its own before any
run (PLAYBOOK 12.0: every verdict below either settles with its evidence or names its next action and fix-queue row).

PINNED FILES ARE NOT EDITED. world.py, patterns.py, the simulator-statistic files and flight2_* are read only; the
clone's edits are the committed G9 / row 58 edits, each behind a flag that is off by default. Machinery:
lab/clone_lab.py. `setup` builds row 58's clone exactly as diag/vbc_55_57.py does without rows 55-57 (freeze at HEAD;
diag/known_answers_fix.patch; g9_memory.form_edits([1]); g9_f1_timescale.WORLD_EDITS and DF_EDITS; all flags off).
Scratch: shared/paths scratch_root()/main104. One worker at nice 10, one BLAS thread. Seeds:
spent only (0-3), asserted by clone_lab. Per-seed records kept (clone_lab KEEP) in diag/out/main-103-104/records/.

THE READOUT (MAIN, custom): patterns.main itself, the statistics' own home, at config C2 (emulator_v2.R5 + H, the c2
registration's configuration, as the 33-target readout and vbc_55_57's P4 readout use), N 1500, `--seed s`, with the
spec's world constants added to OVERRIDE. In the job's process the module attributes le_transfer, tf_tg,
il_interleaving, rf1_refutation, sp1_spacing and p4_assistance are wrapped (each returns exactly what it returned; its
dict is copied aside), so every key is attributed to the function that made it; patterns.score is wrapped to capture
the whole statistics dict. Records: per function its dict (lists kept as lists), and every numeric statistic; the
digest covers the whole captured dict. patterns.main writes its own out/patterns-<TAG>-seed<s>.json in the clone's
scratch tree, which the job deletes.

ROW 104: G9's report-only callers, F1 and Vbc against head (loop stage 2; row 40's caller search, lab/callers.py, lists
exactly these five for restudy() + case_lesson() and all five for g9_F1.patch). Configurations on the clone: head/base
(HEAD), edit/F1 = {G9: 1} (G9's F1 at its committed constants; out/g9), edit/Vbc = {G9: 1, G9_F1_SESS: 4,
G9_F1_RTRACE: True} (row 58's recommendation; world constants only: the evaluator flag R58_DESIGN_FIX is not read by
patterns.main). Seeds 0-3, paired by seed.
  Keys: every numeric key the five functions return (LE_d; TF_ratio, TF_compare, TF_separate, TG_routine, TG_ratio,
  TG_invent_far, TG_tell_far; IL1_*, IL3_*, IL3q_* and IL1_d30_minus_d1; RF1_d and its _cr / _mc4 forms where the
  instrument gives them; SP1_best_gap and SP1_means, the latter read element by element as SP1_means_g1, _g2, _g5,
  _g10, _g20 for the gaps 1, 2, 5, 10, 20 days).
  Per key and configuration: head mean, edit mean, change (mean of per-seed edit - head), its paired SE, the head seed
  SD, sign at k = 3 paired SE (clone_lab.paired_sign(k=3): about 20 keys x 2 configurations are judged at once, fix-queue
  row 37), "moved" (|change| > one head seed SD, stage 2's rule), and for a key with a band in the clone's
  patterns.BANDS, toward / away / inside (band distance as clone_lab.side_effects reads it). SP1_best_gap is discrete:
  reported per seed, not judged.
  Verdict per key: "MOVES +" / "MOVES -" (sign at 3 SE), else "NO CLEAR MOVE (resolution 3 SE = x)": a null is read
  only beside the smallest change the readout could have called. Per configuration: "STAGE 2 READ: <keys that move,
  with sign>; AWAY FROM BAND: <keys>" or "STAGE 2 READ: NO KEY MOVES AT 3 SE".
  Settled or next action (12.0): a key that moves away from its band (or leaves it) opens a fix-queue row carried with
  the fix (row 58 for Vbc, row 46 for F1), naming the key, its move and the re-tuning or mechanism question; every other
  outcome (a move toward or inside a band, a report-only key's move, no clear move) is SETTLED AS READ: recorded in the
  fix's stage-2 side-effect list (rows 46 and 58, and diag/README), which is the question row 104 asks.
  Also reported, not judged here: P4_novice and P4_expert under F1 and Vbc (their own readout is row 103's).

ROW 103: P4_expert reads [sealed] at HEAD on vbc_55_57's P4 readout (patterns.p4_assistance at day 270 on a trajectory
that copies emulator_v2.narrow's calls), outside its band [-.80, -.10]. Is the readout faithful to patterns.main, and
is the failure the base's?
  (a) Same tree, same config, same seeds: patterns.main's P4 keys (the MAIN readout above, head/base, seeds 0-3) against
      vbc_55_57.p4_readout run here on head/base, seeds 0-3, N 1500 (imported from diag/, unchanged). IDENTICAL if every
      per-seed P4_novice and P4_expert agrees to [sealed].
  (b) The registrations' own patterns.main runs, read from committed files (no simulation; no sealed or reserved data):
      out/patterns-v7k-ee-v8g-c2-seed52..56.json (the c2 registration's counted seeds, N 1500, its configuration) and
      out/patterns-v7k-ee-v8h-seed0..4.json and -base-v8h- (v8h's spent-seed GO pass). Per file P4_expert, and the mean
      with its seed SE.
  Verdicts (fixed here):
    "READOUT DEFECT" if (a) is not IDENTICAL and patterns.main's mean P4_expert on (a)'s seeds is inside its band, or
      differs from the readout's by more than 3 paired SE: the readout in diag/vbc_55_57.py is fixed (a diag file, not
      pinned) and row 55's held-out P4 reading is re-read with it; next action: that fix, its re-read, row 103 updated.
    "BASE FAILURE" if (a) is IDENTICAL (or within 3 paired SE) and patterns.main's P4_expert is above the band's top
      (-.10) by more than 3 seed SE on (a)'s seeds, and the registrations' committed runs (b) read above the band in
      every file: the world produces no expertise reversal at the registered config. Next action: a fix-queue row for
      the base failure (the mechanism question cogload_rig1 located: the redundancy cost on automated components cannot
      reverse the sign, traces/cogload_rig1/README.md; candidates already on the queue: row 55's level-1 code fix moved it
      toward, +.30 -> +.21), unless a row already carries it, in which case row 103 points there.
    "BASE FAILURE, READOUT DIFFERS" if both hold: both next actions.
    Otherwise "UNSETTLED: <what disagrees>", with the next action of running (a) on seeds 4-7.

    python3 diag/main_reads_103_104.py setup    # freeze the clone (row 58's, without rows 55-57)
    python3 diag/main_reads_103_104.py floor    # N0 (edit/base == head/base on MAIN, seed 0) and the inert check
    python3 diag/main_reads_103_104.py run      # MAIN on head/base, edit/F1, edit/Vbc; P4 readout on head/base
    python3 diag/main_reads_103_104.py report   # diag/out/main-103-104/report.json

FLOORS (nothing is read unless they pass):
  N0  edit/base reproduces head/base bit for bit on MAIN (clone_lab digest of the whole statistics dict), seed 0.
  I1  neither F1 nor Vbc is inert: each one's MAIN digest differs from head/base's on seed 0 (PLAYBOOK 12.2 2a: a
      switch whose readout digest equals the base's IS THE BASE, and its moves are not read).
  R1  the P4 readout on head/base reproduces vbc_55_57's committed head mean (out/vbc-55-57/report.json p4.head) to
      1e-9 for both keys (the clone's HEAD has not moved under the readout since).
  A failed floor: "FLOOR FAIL: NOT READ" for every verdict that depends on it.
"""
from __future__ import annotations

import contextlib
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
import g9_memory as GM  # noqa: E402
import g9_f1_timescale as T  # noqa: E402
from clone_lab import Lab, Readout, WMREL, paired_sign  # noqa: E402
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = _paths.scratch_root() / "main104"
OUT = HERE / "out" / "main-103-104"
KEEP = OUT / "records"
SEEDS = [0, 1, 2, 3]
WORKERS = 1
K = 3.0
PYPATH = [str(HERE), str(WM / "lab")]
FUNCS = ("le_transfer", "tf_tg", "il_interleaving", "rf1_refutation", "sp1_spacing")
GAPS = (1, 2, 5, 10, 20)  # patterns.sp1_spacing's gaps, in its order
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
P4_BANDS = _SB.restore("model/diag/main_reads_103_104.py:P4_BANDS", {})  # patterns.BANDS (read only)
VBC = {"G9": 1, **T.VARS["Vbc"]}
SPECS = {"F1": {"set": {"G9": 1}}, "Vbc": {"set": dict(VBC)}}
CFGS = ["F1", "Vbc"]
RD_MAIN = Readout.custom("main_reads_103_104:main_readout", {"n": 1500}, name="main-c2-n1500")
RD_P4 = Readout.custom("vbc_55_57:p4_readout", {"n": 1500}, name="p4-n1500")
REG_FILES = {"v8g-c2 (c2 registration, counted seeds)": ("v7k-ee-v8g-c2", (52, 53, 54, 55, 56)),
             "v8h (GO pass, spent seeds)": ("v7k-ee-v8h", (0, 1, 2, 3, 4)),
             "base-v8h (GO pass, spent seeds)": ("v7k-ee-base-v8h", (0, 1, 2, 3, 4))}


def lab():
    return Lab(SCR / "lab", keep=KEEP)


# ------------------------------------------------------------------------------------------------ job side
def _num(v):
    import numpy as np
    if isinstance(v, (bool, np.bool_)):
        return None
    if isinstance(v, (int, float, np.integer, np.floating)):
        return float(v)
    if isinstance(v, (list, tuple, np.ndarray)) and all(isinstance(x, (int, float, np.integer, np.floating))
                                                        and not isinstance(x, (bool, np.bool_)) for x in v):
        return [float(x) for x in v]
    return None


def main_readout(root, spec, seed, params):
    """patterns.main at C2, N params['n'], with the spec's world constants; the five callers' and P4's dicts captured."""
    import clone_lab as CL
    assert not (spec.get("harness") or spec.get("plan") or spec.get("switch") or spec.get("override")), "world-side only"
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"main104-{os.getpid()}-s{seed}"
    import world as W
    import patterns as P
    assert W.N_LEARNERS == n, W.N_LEARNERS
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    CL._assert_tree(root)
    by_fn, cap = {}, {}

    def wrap(name):
        f = getattr(P, name)

        def g(*a, **kw):
            r = f(*a, **kw)
            by_fn[name] = {k: _num(v) for k, v in r.items()}
            return r
        return g
    for name in FUNCS + ("p4_assistance",):
        setattr(P, name, wrap(name))
    o_score = P.score

    def score(r):
        cap.update(r)
        return o_score(r)
    P.score = score
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    for f in (Path(root) / "out").glob(f"patterns-*{os.environ['TAG']}*"):
        f.unlink()
    CL._assert_tree(root)
    assert set(by_fn) == set(FUNCS) | {"p4_assistance"}, sorted(by_fn)
    allst = {k: v for k, v in ((k, _num(v)) for k, v in cap.items()) if v is not None}
    return {"stats": {"by_fn": by_fn, "all": allst}, "digest": CL.digest(allst)}


# ------------------------------------------------------------------------------------------------ driver
def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(HERE / "known_answers_fix.patch", label="known_answers_fix.patch (flags off)")
    L.apply_edits(GM.form_edits([1]), label="g9 shared + F1 (as committed)")
    L.apply_edits(T.WORLD_EDITS, label="row 58 F1 variants (flags off)")
    L.apply_edits(T.DF_EDITS, label="row 58 design fix (flag off)")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _job(L, rd, tree, cfg, s):
    return L.job(rd, tree, cfg, s, pythonpath=PYPATH)


def _run(L, jobs):
    res = L.run(jobs, workers=WORKERS)
    for f in res["failed"]:
        print("FAILED:", f, flush=True)
    assert not res["failed"], "jobs failed"


def floor():
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    _run(L, [_job(L, RD_MAIN, t, "base", 0) for t in ("head", "edit")] + [_job(L, RD_MAIN, "edit", c, 0) for c in CFGS])
    dg = {("head", "base"): None, ("edit", "base"): None, ("edit", "F1"): None, ("edit", "Vbc"): None}
    for t, c in dg:
        r = L.load(RD_MAIN, t, c, [0], strict=True)
        dg[(t, c)] = r[0]["digest"]
    out = {"N0": {"head": dg[("head", "base")], "edit": dg[("edit", "base")],
                  "identical": dg[("head", "base")] == dg[("edit", "base")]},
           "I1": {c: {"digest": dg[("edit", c)], "differs_from_base": dg[("edit", c)] != dg[("head", "base")]} for c in CFGS}}
    _run(L, [_job(L, RD_P4, "head", "base", s) for s in SEEDS])
    p4 = [r["stats"] for r in L.load(RD_P4, "head", "base", SEEDS, strict=True)]
    com = json.loads((HERE / "out" / "vbc-55-57" / "report.json").read_text())["p4"]["head"]
    mine = {k: sum(x[k] for x in p4) / len(p4) for k in P4_BANDS}
    out["R1"] = {"committed": {k: com[k] for k in P4_BANDS}, "here": mine,
                 "reproduces": all(abs(mine[k] - com[k]) <= 1e-9 for k in P4_BANDS)}
    ok = out["N0"]["identical"] and all(v["differs_from_base"] for v in out["I1"].values())
    out["verdict_104"] = "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"
    out["verdict_103"] = "FLOOR PASS" if (out["N0"]["identical"] and out["R1"]["reproduces"]) else "FLOOR FAIL: NOT READ"
    (OUT / "floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def run():
    L = lab()
    f = json.loads((OUT / "floor.json").read_text())
    assert "FLOOR PASS" in (f["verdict_104"], f["verdict_103"]), "no floor passed: nothing is run"
    _run(L, [_job(L, RD_MAIN, "head", "base", s) for s in SEEDS]
         + [_job(L, RD_MAIN, "edit", c, s) for c in CFGS for s in SEEDS])
    print("MAIN jobs done")


def _flat(fn_dict):
    out = {}
    for k, v in fn_dict.items():
        if v is None:
            continue
        if k == "SP1_means":
            for g, x in zip(GAPS, v):
                out[f"SP1_means_g{g}"] = x
        elif isinstance(v, list):
            for j, x in enumerate(v):
                out[f"{k}_{j}"] = x
        else:
            out[k] = v
    return out


def _band_move(h, e, b):
    dist = lambda x: max(b[0] - x, 0.0, x - b[1])  # noqa: E731
    dh, de = dist(h), dist(e)
    return "toward" if de < dh else ("away" if de > dh else "inside")


def report():
    import math
    import numpy as np
    L = lab()
    fl = json.loads((OUT / "floor.json").read_text())
    rep = {"label": "development evidence on spent seeds and targets; rows 104 and 103", "floor": fl,
           "commit": L.meta["commit"], "seeds": SEEDS, "k": K, "config": "C2 (emulator_v2.R5 + H), N 1500"}
    main = {c: {r["seed"]: r["stats"] for r in L.load(RD_MAIN, "edit" if c != "base" else "head", c, SEEDS, strict=True)}
            for c in ["base"] + CFGS}
    bands = {}
    sys.path[:0] = [str(L.dir / "head" / WMREL)]
    try:
        src = (L.dir / "head" / WMREL / "patterns.py").read_text()
        import ast
        tree = ast.parse(src)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "BANDS" for t in node.targets):
                for kn, vn in zip(node.value.keys, node.value.values):
                    try:
                        bands[ast.literal_eval(kn)] = tuple(float(eval(compile(ast.Expression(e), "b", "eval"),
                                                                            {"np": np})) for e in vn.elts)
                    except Exception:
                        pass
    finally:
        sys.path.pop(0)
    # ---- row 104
    r104 = {}
    if fl["verdict_104"] == "FLOOR PASS":
        for c in CFGS:
            rows, moves, away = {}, [], []
            for fn in FUNCS:
                hk = {s: _flat(main["base"][s]["by_fn"][fn]) for s in SEEDS}
                ek = {s: _flat(main[c][s]["by_fn"][fn]) for s in SEEDS}
                for key in hk[SEEDS[0]]:
                    h = np.array([hk[s].get(key, np.nan) for s in SEEDS], float)
                    e = np.array([ek[s].get(key, np.nan) for s in SEEDS], float)
                    if key == "SP1_best_gap":
                        rows[key] = {"fn": fn, "head_per_seed": h.tolist(), "edit_per_seed": e.tolist(),
                                     "verdict": "discrete: reported, not judged"}
                        continue
                    ok = np.isfinite(h) & np.isfinite(e)
                    if ok.sum() < 2:
                        rows[key] = {"fn": fn, "verdict": "NOT COMPUTABLE (fewer than two finite seeds)"}
                        continue
                    ps = paired_sign((e - h)[ok], k=K)
                    sd = float(np.std(h[ok], ddof=1))
                    row = {"fn": fn, "head": float(h[ok].mean()), "edit": float(e[ok].mean()), "change": ps["mean"],
                           "paired_se": ps["se"], "head_seed_sd": sd, "sign_k3": ps["sign"], "n_seeds": int(ok.sum()),
                           "moved_beyond_seed_sd": bool(abs(ps["mean"]) > sd),
                           "identical": bool(np.array_equal(h, e, equal_nan=True))}
                    if ps["sign"] != "0":
                        row["verdict"] = f"MOVES {ps['sign']}"
                        moves.append(f"{key} {ps['sign']}")
                    else:
                        row["verdict"] = f"NO CLEAR MOVE (resolution 3 SE = {K * ps['se']:.4f})"
                    if key in bands:
                        row["band"] = list(bands[key])
                        row["band_move"] = _band_move(row["head"], row["edit"], bands[key])
                        if ps["sign"] != "0" and row["band_move"] == "away":
                            away.append(key)
                    rows[key] = row
            p4 = {}
            for k in P4_BANDS:
                h = np.array([main["base"][s]["by_fn"]["p4_assistance"][k] for s in SEEDS])
                e = np.array([main[c][s]["by_fn"]["p4_assistance"][k] for s in SEEDS])
                p4[k] = {**paired_sign(e - h, k=K), "head": float(h.mean()), "edit": float(e.mean())}
            verdict = (f"STAGE 2 READ: {'; '.join(moves)}" if moves else "STAGE 2 READ: NO KEY MOVES AT 3 SE") + \
                (f"; AWAY FROM BAND: {', '.join(away)}" if away else "")
            r104[c] = {"rows": rows, "verdict": verdict, "moves": moves, "away_from_band": away,
                       "p4_reported_not_judged": p4,
                       "next_action": ([f"fix-queue row for {k} (moves away from its band under {c})" for k in away]
                                       or ["SETTLED AS READ: side effects recorded with the fix (rows 46 and 58)"])}
    else:
        r104 = {"verdict": "FLOOR FAIL: NOT READ"}
    rep["row104"] = r104
    # ---- row 103
    r103 = {}
    if fl["verdict_103"] == "FLOOR PASS":
        p4r = {r["seed"]: r["stats"] for r in L.load(RD_P4, "head", "base", SEEDS, strict=True)}
        cmp_ = {}
        for k in P4_BANDS:
            m = np.array([main["base"][s]["by_fn"]["p4_assistance"][k] for s in SEEDS])
            r = np.array([p4r[s][k] for s in SEEDS])
            cmp_[k] = {"main_per_seed": m.tolist(), "readout_per_seed": r.tolist(), "max_abs_diff": float(np.abs(m - r).max()),
                       "main_mean": float(m.mean()), "main_seed_se": float(m.std(ddof=1) / math.sqrt(len(m))),
                       "readout_mean": float(r.mean()), "diff": paired_sign(r - m, k=K)}
        ident = all(v["max_abs_diff"] <= 1e-12 for v in cmp_.values())
        within = all(v["diff"]["sign"] == "0" for v in cmp_.values())
        reg = {}
        for lab_, (tag, seeds) in REG_FILES.items():
            vals = {}
            for s in seeds:
                p = WM / "out" / f"patterns-{tag}-seed{s}.json"
                d = json.loads(p.read_text())
                st = d.get("stats", d)
                vals[s] = {k: st[k] for k in P4_BANDS}
            x = np.array([vals[s]["P4_expert"] for s in seeds])
            reg[lab_] = {"files": [f"out/patterns-{tag}-seed{s}.json" for s in seeds], "per_seed": vals,
                         "P4_expert_mean": float(x.mean()), "P4_expert_seed_se": float(x.std(ddof=1) / math.sqrt(len(x))),
                         "all_above_band": bool((x > P4_BANDS["P4_expert"][1]).all())}
        e = cmp_["P4_expert"]
        top = P4_BANDS["P4_expert"][1]
        base_fail = (e["main_mean"] - top > K * e["main_seed_se"]) and all(v["all_above_band"] for v in reg.values())
        inside = P4_BANDS["P4_expert"][0] <= e["main_mean"] <= top
        defect = (not ident) and (inside or not within)
        if base_fail and (ident or within) and not defect:
            v = "BASE FAILURE"
        elif base_fail and defect:
            v = "BASE FAILURE, READOUT DIFFERS"
        elif defect:
            v = "READOUT DEFECT"
        else:
            v = "UNSETTLED: " + ", ".join(x for x, c_ in (("main not above band at 3 SE", not base_fail),
                                                          ("readout differs within 3 SE", not ident and within)) if c_)
        r103 = {"compare_main_vs_readout": cmp_, "identical": ident, "within_3se": within, "registrations": reg,
                "verdict": v}
    else:
        r103 = {"verdict": "FLOOR FAIL: NOT READ"}
    rep["row103"] = r103
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    for c, x in r104.items() if isinstance(r104, dict) and "verdict" not in r104 else []:
        print(f"--- row 104 {c}: {x['verdict']}")
        for k, r in x["rows"].items():
            if "change" in r:
                b = f" band {r['band']} {r['band_move']}" if "band" in r else ""
                print(f"  {k:22s} {r['head']:+.4f} -> {r['edit']:+.4f}  change {r['change']:+.4f} (SE {r['paired_se']:.4f}, "
                      f"seed SD {r['head_seed_sd']:.4f}) {r['verdict']}{b}")
            else:
                print(f"  {k:22s} {r['verdict']} {r.get('head_per_seed', '')} -> {r.get('edit_per_seed', '')}")
        print("  P4 (reported):", {k: (round(v["head"], 3), round(v["edit"], 3), round(v["mean"], 3), round(v["se"], 3))
                                   for k, v in x["p4_reported_not_judged"].items()})
    print("--- row 103:", json.dumps(r103, indent=1, default=float)[:4000])


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    {"setup": setup, "floor": floor, "run": run, "report": report}.get(
        cmd, lambda: (_ for _ in ()).throw(SystemExit(__doc__)))()


if __name__ == "__main__":
    main()
