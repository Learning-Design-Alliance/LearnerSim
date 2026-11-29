"""
Pilot parameter emulator, run 3 (14 Nov 2026): run 2's pipeline with each tuned row's own fitted constants added to the
inputs, at the registration's N, so the conflict map can speak to holes in the model rather than to inputs the targets
do not respond to. David approved it after run 2. A process test on spent targets: it changes no constant, target or
pinned file and decides nothing about the model. Written and committed before any simulator run of this script.

CONFIGURATION AND BANDS (read from emulator/fit-config.json, committed before this script; built by `build-config`
from out/v2/target-config.json, out/v8g-c2-RESULT.json and constants.yaml). Every kept tuned row runs in its fitted
configuration C2 (the v8g c2 stack, R5; patterns.py statistics with HARNESS_1101, 1101B, 1104). Each row carries two
bands: the registry's (targets.yaml) and its last registration's (the band out/v8g-c2-RESULT.json scored it on,
restatements included; for the targets.current rows c2 scored, the registry band). Every analysis is scored on the
LAST-REGISTRATION band; the registry band's own-share is reported beside it. Excluded as in run 2: DC2_far, DC2_gap,
DC3_far_ratio, DC3_near_ratio (configuration not established).

INPUTS (38). The pilot's 20 judgement constants on their screen ranges and scales (emulator.INPUTS), plus 18 fitted
constants of the kept rows, each uniform on the grid its fit record searched (constants.yaml `fit.grid`, or the
re-fit's own grid), never wider:
  GOAL_SCALE .15-.80 (out/audit/goal-refit.txt, the c2 re-fit grid; constants.yaml records none)
  V8E2_PHI .05-.60, V8E2_SIGMA .50-3.00, V8E2_TAU 12-72, V8E2_LAM .20-.80, V8E2_A .05-.60, V8E2_PSI 0-.50,
  V8E4_ES 0-1.0, V8F_BV 0-.65, V8F_AV .15-.60, V8F_PHI_S .70-.98, V8F_WC 0-.40, V8F_CA 0-.50, V8F_CP 0-.50,
  V8F_WT 0-.92, V8F_CS 0-.70, V8F_HS .20-.90 (constants.yaml fit.grid), V8F_BI .15-.60 (the grid searched,
  {.15, .25, .40, .60}; its declared range 0-1.0 is wider and not used).
  Not varied, with reasons (in fit-config.json): constants the c2 stack does not read (constant-provenance configs
  exclude v8g-c1: V8E4_AV, V8E2_WPC, V8E_WB, V8E2_WB, V8E_WP, V8E2_WPU, V8E_PHI_I, V8E2_PHI_I, V8E2_AS, V8F_CA95, US_RATE,
  US_G); no fit grid recorded (KC_HALF, V8F_H: "TO BE SET"); a fit for another configuration whose grid excludes C2's
  value (GAME_BASE: -5.75 to -6.25 on the flight stack; C2 runs -5.5).
  The default point is C2 itself: u = .5 on the 20, and each fitted constant at its C2 value (R5's V8F_BV 0, V8F_BI .40,
  V8E2_PSI 0, V8F_CA .30; world.py's value otherwise). Known structural edge: T uses sqrt(max(0, 1 - V8F_WT^2 -
  V8F_WC^2)), which clips at the high corner of (WT, WC); left as the fit grids give it.

N AND SEEDS. N_LEARNERS 1500, world.py's default and the N the c2 registration ran. Estimate before this file (from run
2's sigma_seed at N 500 and the band half-widths): sigma_seed / half-width is below 1 on 30 of 33 keys at N 500 and,
scaling by 1/sqrt 3, on all 33 at N 1500 (worst .94, V8E_ach_to_value). For equal cost N 1500 on one seed and three
seeds at N 500 cut noise alike, but N 1500 also matches the registration, so finite-N bias matches the bands: N 1500.
Cost estimate: 3.3 x N 500 (c2's full patterns.py at N 1500 took 305 s against 93 s at N 500), about 180 s per run.
Design points: one spent seed each, cycling a shuffled list of 0-31 less 12 (a seed recurs every 31 points, at
different inputs; stated, not hidden). Validation points: two seeds each (as run 2). Centre: C2 on seeds 0-7.

COMPUTE AND SIZING (fixed here). At most 2 workers, nice 10 (a second agent runs on this machine). Budget 8 hours:
B = 57,600 worker-seconds. `check` runs, on C2 seed 0, the full patterns.py, the narrow entry point and the self-concept
job, and requires 23/23 bit-identical keys. With c = t_narrow + t_sc from it and a 1.15 safety factor for the shared
machine: n = min(380, the largest multiple of 10 with 1.15 (t_full + 8c + 48c + n c) <= B). 380 is 10 per input; if n
is below 380 the design is CUT to n and the README says so; if n < 190 (5 per input) the run stops.
Design: maximin LHS in [0,1]^38 (rng 20261115); validation an independent maximin LHS of 24.

EMULATOR. One GP per key (emulator.GP's model: universal kriging, linear mean, ARD squared-exponential, free nugget,
restricted likelihood) with the analytic gradient (38 length scales; checked against finite differences in the floor).
EMULATED needs RMSE (against each validation point's two-seed mean) < sigma_seed, R^2 >= .5, and NONTRIVIAL:
sqrt(max(0, Var(design values) - sigma_seed^2)) > sigma_seed (the design's spread net of seed noise exceeds it).

FLOOR (first; the run stops unless F1-F5 pass at noise .3). The planted function plus 10 on inputs 0-6 of this design,
the other 31 inert; single noise draw per design point, two per validation point. F1-F4 as run 2; F5 fitted nugget SD
within x1.5 of the planted; F6 analytic gradient within 1e-3 relative of finite differences.

ANALYSES (as run 2, on the last-registration bands). (a) Sobol per EMULATED key, centred, T - S for every input, pairs
when max(T - S) > .05; plus GROUP indices (first-order and total) for the 20 judgement constants and the 18 fitted ones.
(b) History matching (plumbing): I_k = |mu - z| / sqrt(var_em + sigma_seed^2 + sigma_band^2), z the band midpoint,
sigma_band half-width / 2, cutoff 3, 100,000 points (rng 11); max and second-max; unreachable at >= 99.9%.
(c) Conflict map, run 2's rules, PRIMARY = keys with I_k <= 3 at the C2 default point; conflicts, drivers (ranges,
overlap, pushes), unreachable keys' nearest point and BINDING pinned inputs (+.25), groups of 3-4. A conflict is a
pointer, not a diagnosis. (d) Against run 2: per key EMULATED, own share, sigma_seed; NROY; conflicts.

AMENDMENT 1 (14 Nov, after 256 of 850 jobs; a deviation after outputs existed). 88 jobs on 41 points failed in
world.build with "V8F shares exceed 1": world.py requires V8F_HS + V8F_CS^2 + V8F_CP^2 + V8F_CA^2 <= 1 (V8F_AF is 0 in
C2) and V8F_WT^2 + V8F_WC^2 <= 1, and the box sampled those six independently. The box is now CONSTRAINED, by a
one-to-one conditional map from the unit cube onto the feasible set (no rejection, so the hypercube stays space-filling
in u): HS = .20 + .70 u; CS = u x min(.70, sqrt(1 - HS)); CP = u x min(.50, sqrt(1 - HS - CS^2)); CA = u x min(.50,
sqrt(1 - HS - CS^2 - CP^2)); WT = .92 u; WC = u x min(.40, sqrt(1 - WT^2)). Each constant keeps its fit-record bound;
the caps only remove infeasible values. The order HS, CS, CP, CA is a choice: later shares are squeezed more near the
boundary, and Sobol indices for these six are with respect to their conditional coordinates u, not the raw constants.
Every design and validation point keeps its seeds. A point whose original values were feasible keeps its VALUES (its u
is re-expressed through the inverse map), so its finished runs stand. A point whose original values were infeasible is
re-mapped through the new map and runs under a new id (<id>m). Its failed runs are DROPPED, not imputed: they
produced no output, and the values they asked for are outside the model's domain. design.json now stores each point's
values, and jobs read them. Checked before resuming, in the copy: world.py and patterns.py raise on no other varied
constant (grep); W.build at the all-0 and all-1 corners, at each input's two bounds with the rest at C2, and at 500
random points; and a narrow job at N 300 at both corners. The pre-amendment design is kept as out/v3/design-original.json.

PIPELINE WORKS (pre-registered): floor passes; narrow bit-identical at N 1500; >= 95% of jobs complete; hashes never
change; at least half the kept keys EMULATED.

    EMU_SCRATCH=<scratch> python3 emulator_v3.py build-config | freeze | check | plan | floor | run | report
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emulator as V1  # noqa: E402
import emulator_v2 as V2  # noqa: E402

sys.path.remove(str(HERE))
WM, REPO, WMREL = V1.WM, V1.REPO, V1.WMREL
OUT = HERE / "out" / "v3"
CONFIG = HERE / "fit-config.json"
SIM = Path(os.environ.get("EMU_SIM_V3", V1.SCRATCH / "emulator-sim-v3"))
RUNS = Path(os.environ.get("EMU_RUNS_V3", V1.SCRATCH / "emulator-runs-v3"))
SIMWM = SIM / WMREL
N = 1500
WORKERS = 2
BUDGET = 8 * 3600 * WORKERS
SAFETY = 1.15
N_MAX, N_STOP, N_VALID = 380, 190, 24
DESIGN_SEED = 20261115
CENTRE_SEEDS = list(range(8))
SPENT = V2.SPENT

FITTED = [  # name, lo, hi, source of the bound
    ("GOAL_SCALE", .15, .80, "out/audit/goal-refit.txt: the c2 re-fit grid {.15, .30, .50, .80}"),
    ("V8E2_PHI", .05, .60, "constants.yaml fit.grid"), ("V8E2_SIGMA", .50, 3.00, "constants.yaml fit.grid"),
    ("V8E2_TAU", 12.0, 72.0, "constants.yaml fit.grid"), ("V8E2_LAM", .20, .80, "constants.yaml fit.grid"),
    ("V8E2_A", .05, .60, "constants.yaml fit.grid"), ("V8E2_PSI", 0.0, .50, "constants.yaml fit.grid"),
    ("V8E4_ES", 0.0, 1.0, "constants.yaml fit.grid"), ("V8F_BV", 0.0, .65, "constants.yaml fit.grid"),
    ("V8F_AV", .15, .60, "constants.yaml fit.grid (amendment 1)"), ("V8F_PHI_S", .70, .98, "constants.yaml fit.grid"),
    ("V8F_WC", 0.0, .40, "constants.yaml fit.grid"), ("V8F_CA", 0.0, .50, "constants.yaml fit.grid"),
    ("V8F_CP", 0.0, .50, "constants.yaml fit.grid"), ("V8F_WT", 0.0, .92, "constants.yaml fit.grid"),
    ("V8F_CS", 0.0, .70, "constants.yaml fit.grid"), ("V8F_HS", .20, .90, "constants.yaml fit.grid"),
    ("V8F_BI", .15, .60, "constants.yaml fit.grid: the values searched {.15, .25, .40, .60}; declared range 0-1.0 not used")]
NOT_VARIED = {
    **{c: "not read in the c2 stack (constant-provenance configs exclude v8g-c1)" for c in
       ("V8E4_AV", "V8E2_WPC", "V8E_WB", "V8E2_WB", "V8E_WP", "V8E2_WPU", "V8E_PHI_I", "V8E2_PHI_I", "V8E2_AS", "V8F_CA95",
        "US_RATE", "US_G")},
    "KC_HALF": "no fit grid recorded (constants.yaml: TO BE SET)", "V8F_H": "no fit grid recorded (constants.yaml: TO BE SET)",
    "GAME_BASE": "fit record is the flight stack's re-fit (-5.75 to -6.25); its grid excludes C2's value -5.5"}
R5_VALUES = {"V8F_BV": 0.0, "V8F_BI": 0.40, "V8E2_PSI": 0.0, "V8F_CA": 0.30}
NAMES = [n for n, _, _ in V1.INPUTS] + [n for n, *_ in FITTED]
D = len(NAMES)
NJ = len(V1.INPUTS)


# ------------------------------------------------------------------------------------------------ fit-config
def build_config():
    import yaml
    t2 = json.loads((HERE / "out" / "v2" / "target-config.json").read_text())
    res = json.loads((WM / "out" / "v8g-c2-RESULT.json").read_text())["calibration"]
    prov = {r["name"]: r for r in json.loads((WM / "out" / "audit" / "constant-provenance.json").read_text())["records"]
            if r["kind"] == "world.py module constant"}
    rows = {}
    for k, r in t2["rows"].items():
        if r.get("config") is None:
            rows[k] = {"config": None, "excluded": r["excluded"], "fitted_by": r["fitted_by"]}
            continue
        last = res[k]["band"] if k in res else r["band_registry"]
        rows[k] = {"config": "C2", "overrides": r["overrides"], "source": r["source"], "readout": r["readout"],
                   "band_registry": r["band_registry"], "band_last_registration": [float(x) for x in last],
                   "band_last_registration_from": ("out/v8g-c2-RESULT.json calibration (scored band)" if k in res
                                                   else "targets.current, scored by the c2 standing scorer (= registry)"),
                   "bands_differ": [float(x) for x in last] != [float(x) for x in r["band_registry"]],
                   "fitted_by": r["fitted_by"], "evidence": r["evidence"]}
    fitted = {n: {"lo": lo, "hi": hi, "bound_from": src, "c2_value": R5_VALUES.get(n, prov[n]["value"]),
                  "configs": prov[n]["configs"]} for n, lo, hi, src in FITTED}
    for n, f in fitted.items():
        assert f["lo"] <= float(f["c2_value"]) <= f["hi"], (n, f)
    out = {"about": "Each tuned row's fitting configuration and bands, read by emulator_v3.py. Draft for the registry's "
                    "fit_config field (a working note not in this repository section 0, rows 32-33); targets.yaml is not edited.",
           "configs": t2["configs"], "rows": rows, "fitted_constants": fitted, "not_varied": NOT_VARIED}
    CONFIG.write_text(json.dumps(out, indent=1) + "\n")
    print(f"{sum(1 for r in rows.values() if r.get('config'))} rows in C2; "
          f"{sum(1 for r in rows.values() if r.get('bands_differ'))} with differing bands; {len(fitted)} fitted inputs")


def config():
    return json.loads(CONFIG.read_text())


def keys():
    return [k for k, r in config()["rows"].items() if r.get("config") == "C2"]


def default_u():
    f = config()["fitted_constants"]
    v = V1.to_values([.5] * NJ)
    v.update({n: float(f[n]["c2_value"]) for n, *_ in FITTED})
    return to_u(v)


def to_values_linear(u):
    """The pre-amendment map (independent, linear): kept to re-express the original design."""
    u = np.asarray(u, float)
    v = V1.to_values(u[:NJ])
    for (n, lo, hi, _), x in zip(FITTED, u[NJ:]):
        v[n] = float(lo + x * (hi - lo))
    return v


SHARE_CHAINS = (("V8F_HS", "V8F_CS", "V8F_CP", "V8F_CA"), ("V8F_WT", "V8F_WC"))  # Amendment 1


def _bounds():
    return {n: (lo, hi) for n, lo, hi, _ in FITTED}


def to_values(u):
    """Amendment 1: the conditional map onto world.py's feasible set for the V8F shares."""
    u = np.asarray(u, float)
    v = to_values_linear(u)
    b, ix = _bounds(), {n: i for i, n in enumerate(NAMES)}
    hs = v["V8F_HS"]
    room = 1.0 - hs
    for n in ("V8F_CS", "V8F_CP", "V8F_CA"):
        v[n] = float(u[ix[n]] * min(b[n][1], math.sqrt(max(room, 0.0))))
        room -= v[n] ** 2
    v["V8F_WC"] = float(u[ix["V8F_WC"]] * min(b["V8F_WC"][1], math.sqrt(max(1.0 - v["V8F_WT"] ** 2, 0.0))))
    return v


def to_u(v):
    """Inverse of to_values (Amendment 1) for a feasible set of values."""
    u = np.empty(D)
    b = _bounds()
    for i, (n, val, sc) in enumerate(V1.INPUTS):
        x = float(v[n])
        if sc == "log":
            u[i] = (math.log2(x / val) + 1) / 2
        elif sc == "add":
            u[i] = (x - val + 1) / 2
        else:
            u[i] = ((math.log(x / (1 - x)) - math.log(val / (1 - val))) / math.log(2) + 1) / 2
    for j, (n, lo, hi, _) in enumerate(FITTED):
        u[NJ + j] = (float(v[n]) - lo) / (hi - lo)
    ix = {n: i for i, n in enumerate(NAMES)}
    room = 1.0 - float(v["V8F_HS"])
    for n in ("V8F_CS", "V8F_CP", "V8F_CA"):
        cap = min(b[n][1], math.sqrt(max(room, 0.0)))
        u[ix[n]] = float(v[n]) / cap if cap > 0 else 0.0
        room -= float(v[n]) ** 2
    cap = min(b["V8F_WC"][1], math.sqrt(max(1.0 - float(v["V8F_WT"]) ** 2, 0.0)))
    u[ix["V8F_WC"]] = float(v["V8F_WC"]) / cap if cap > 0 else 0.0
    return u


def feasible(v):
    return (v["V8F_HS"] + v["V8F_CS"] ** 2 + v["V8F_CP"] ** 2 + v["V8F_CA"] ** 2 <= 1 + 1e-9
            and v["V8F_WT"] ** 2 + v["V8F_WC"] ** 2 <= 1 + 1e-9)


# ------------------------------------------------------------------------------------------------ frozen copy
def freeze():
    commit = subprocess.check_output(["git", "rev-parse", V1.BRANCH], cwd=REPO, text=True).strip()
    rec = {"branch": V1.BRANCH, "commit": commit, "sim": str(SIM), "files": {}}
    for f in V2.FILES:
        data = subprocess.check_output(["git", "show", f"{commit}:{f}"], cwd=REPO)
        p = SIM / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        rec["files"][f] = V1.hashlib.sha256(data).hexdigest()
    (SIMWM / "out").mkdir(exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "freeze.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"froze {len(V2.FILES)} files at {commit} into {SIM}")


def check_hashes():
    rec = json.loads((OUT / "freeze.json").read_text())
    bad = [f for f, h in rec["files"].items() if not (SIM / f).exists() or V1.sha(SIM / f) != h]
    if bad:
        raise SystemExit(f"FROZEN COPY CHANGED: {bad}; stopping")


# ------------------------------------------------------------------------------------------------ jobs
def points():
    return json.loads((OUT / "design.json").read_text())["points"]


def setting(point):
    if point == "centre":
        return None
    p = points()[point]
    return p["values"] if "values" in p else to_values(p["u"])  # Amendment 1: stored values


def _env(point, seed, kind):
    st = setting(point)
    ov = [V2.R5] + ([V2.H] if kind in ("pat", "full") else []) + ([f"{k}={v!r}" for k, v in st.items()] if st else [])
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"emu3-{kind}-{point}-s{seed}"
    os.environ["SEED"] = str(seed)
    return st


def _copy_paths():
    """Point run 2's job helpers at this run's copy, so they import only it."""
    V2.SIM, V2.SIMWM = SIM, SIMWM


def job_pat(point, seed):
    st = _env(point, seed, "pat")
    _copy_paths()
    V2._use_copy()
    import world as W
    import patterns as P
    assert Path(W.__file__).resolve().is_relative_to(SIMWM) and Path(P.__file__).resolve().is_relative_to(SIMWM)
    assert W.N_LEARNERS == N, W.N_LEARNERS
    for k, v in (st or {}).items():
        assert getattr(W, k) == v, f"{k} did not take"
    out = V2.narrow(P, W, seed)
    V2._assert_copy()
    return {"override": os.environ["OVERRIDE"], "stats": out}


def _full(point, seed):
    import contextlib
    V2._use_copy()
    import world as W
    import patterns as P
    assert W.N_LEARNERS == N
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = SIMWM / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    stats = json.loads(f.read_text())["stats"]
    f.unlink()
    V2._assert_copy()
    return {"override": os.environ["OVERRIDE"], "stats": {k: stats.get(k) for k in V2.PAT_KEYS}}


def job_sc(point, seed):
    st = _env(point, seed, "sc")
    _copy_paths()
    V2._use_copy()
    import world as W
    assert W.N_LEARNERS == N
    for k, v in (st or {}).items():
        assert getattr(W, k) == v, f"{k} did not take"
    import contextlib
    import explore_selfconcept as X
    assert Path(X.__file__).resolve().is_relative_to(SIMWM)
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        X.main()
    f = SIMWM / "out" / f"explore-selfconcept-{os.environ['TAG']}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    out = {}
    for k, path in V2.SC_PATHS.items():
        x = d
        for p in path:
            x = x[p]
        out[k] = float(x[k] if isinstance(x, dict) else x)
    V2._assert_copy()
    return {"override": os.environ["OVERRIDE"], "stats": out}


def run_path(kind, point, seed):
    return RUNS / kind / f"{point}-seed{seed}.json"


def job(kind, point, seed):
    seed = int(seed)
    assert seed in SPENT, seed
    t0 = time.time()
    try:
        rec = {"pat": job_pat, "sc": job_sc, "full": _full_job}[kind](point, seed)
        rec["ok"] = True
    except Exception as e:
        rec = {"ok": False, "error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-2000:]}
    rec.update({"kind": kind, "point": point, "seed": seed, "seconds": round(time.time() - t0, 1)})
    p = run_path(kind, point, seed)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, default=float))
    tmp.replace(p)


def _full_job(point, seed):
    _env(point, seed, "full")
    _copy_paths()
    return _full(point, seed)


def run_jobs(todo, workers=WORKERS):
    live = []
    logs = RUNS / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    while todo or live:
        while todo and len(live) < workers:
            check_hashes()
            k, pt, s = todo.pop(0)
            log = open(logs / f"{k}-{pt}-seed{s}.log", "w")
            live.append((subprocess.Popen(["nice", "-n", "10", sys.executable, str(Path(__file__).resolve()), "job", k, pt, str(s)],
                                          cwd=V1.SCRATCH, stdout=log, stderr=subprocess.STDOUT), k, pt, s))
        time.sleep(2)
        for p, k, pt, s in list(live):
            if p.poll() is not None:
                live.remove((p, k, pt, s))
                ok = run_path(k, pt, s).exists() and json.loads(run_path(k, pt, s).read_text()).get("ok")
                print(f"done {k} {pt} {s} rc={p.returncode} ok={ok}", flush=True)
    check_hashes()


def check():
    run_jobs([j for j in (("full", "centre", 0), ("pat", "centre", 0), ("sc", "centre", 0)) if not run_path(*j).exists()])
    full, nar, sc = (json.loads(run_path(k, "centre", 0).read_text()) for k in ("full", "pat", "sc"))
    assert full["ok"] and nar["ok"] and sc["ok"], (full.get("error"), nar.get("error"), sc.get("error"))
    same = [k for k in V2.PAT_KEYS if full["stats"][k] == nar["stats"][k]]
    rec = {"N": N, "bit_identical": len(same) == len(V2.PAT_KEYS), "identical": f"{len(same)}/{len(V2.PAT_KEYS)}",
           "differ": {k: [full["stats"][k], nar["stats"][k]] for k in V2.PAT_KEYS if k not in same},
           "seconds": {"full": full["seconds"], "narrow": nar["seconds"], "sc": sc["seconds"]}}
    (OUT / "check.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))
    return rec["bit_identical"]


# ------------------------------------------------------------------------------------------------ design
def plan():
    chk = json.loads((OUT / "check.json").read_text())
    assert chk["bit_identical"], "narrow entry point not bit-identical: stop"
    c = chk["seconds"]["narrow"] + chk["seconds"]["sc"]
    fixed = chk["seconds"]["full"] + 8 * c + 2 * N_VALID * c
    n = min(N_MAX, int((BUDGET / SAFETY - fixed) / c) // 10 * 10)
    if n < N_STOP:
        raise SystemExit(f"budget allows {n} design points (< {N_STOP}); stop")
    rng = np.random.default_rng(DESIGN_SEED)
    Xd, md = V1.maximin_lhs(n, D, rng, starts=200, swaps=3000)
    Xv, mv = V1.maximin_lhs(N_VALID, D, rng)
    cyc = []
    pts = {}
    for i, x in enumerate(Xd):
        if not cyc:
            cyc = list(rng.permutation(SPENT))
        pts[f"d{i:03d}"] = {"u": list(map(float, x)), "seeds": [int(cyc.pop())]}
    for i, x in enumerate(Xv):
        s = rng.choice(SPENT, 2, replace=False)
        pts[f"v{i:03d}"] = {"u": list(map(float, x)), "seeds": [int(s[0]), int(s[1])]}
    planned = SAFETY * (fixed + n * c)
    rec = {"n_design": n, "per_input": n / D, "cut": n < N_MAX, "n_valid": N_VALID, "seconds_per_run": c,
           "planned_hours_at_2_workers": planned / WORKERS / 3600, "budget_hours": BUDGET / WORKERS / 3600,
           "min_dist_design": md, "min_dist_valid": mv, "design_seed": DESIGN_SEED, "points": pts}
    (OUT / "design.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"design {n} ({n / D:.1f} per input{', CUT from 380' if n < N_MAX else ''}), validation {N_VALID} x 2; "
          f"{c:.0f} s per run; planned {rec['planned_hours_at_2_workers']:.1f} h at {WORKERS} workers")


def all_jobs():
    P = points()
    order = list(P)
    np.random.default_rng(1).shuffle(order)
    jobs = [(k, "centre", s) for s in CENTRE_SEEDS for k in ("pat", "sc")]
    jobs += [(k, p, s) for p in order for s in P[p]["seeds"] for k in ("pat", "sc")]
    return jobs


def run():
    check_hashes()
    todo = [j for j in all_jobs() if not run_path(*j).exists()]
    print(f"{len(todo)} jobs to run", flush=True)
    run_jobs(todo)


# ------------------------------------------------------------------------------------------------ GP with gradient
class GPG(V1.GP):
    """emulator.GP's model with the analytic gradient of the restricted likelihood."""

    def __init__(self, X, y, starts=4, seed=0):
        from scipy.optimize import minimize
        self.X = np.asarray(X, float)
        self.ym, self.ys = float(np.mean(y)), float(np.std(y)) or 1.0
        self.y = (np.asarray(y, float) - self.ym) / self.ys
        self.H = np.hstack([np.ones((len(self.X), 1)), self.X])
        self.Dd = (self.X[:, None, :] - self.X[None, :, :]) ** 2  # (n, n, d)
        rng = np.random.default_rng(seed)
        d = self.X.shape[1]
        bounds = [(math.log(0.05), math.log(50.0))] * d + [(math.log(1e-3), math.log(20.0)), (math.log(1e-6), math.log(5.0))]
        best = None
        for s in range(starts):
            th0 = np.r_[np.log(rng.uniform(0.3, 2.0, d)) if s else np.zeros(d), np.log(0.5), np.log(0.1)]
            r = minimize(self._fg, th0, jac=True, method="L-BFGS-B", bounds=bounds)
            if best is None or r.fun < best.fun:
                best = r
        self.theta, self.nll = best.x, float(best.fun)
        self._cache()

    def _fg(self, th):
        from scipy.linalg import cho_factor, cho_solve
        d = self.X.shape[1]
        ell, s2, n2 = np.exp(th[:d]), math.exp(th[d]), math.exp(th[d + 1])
        E = np.exp(-0.5 * (self.Dd / ell ** 2).sum(2))
        K = s2 * E + (n2 + 1e-8) * np.eye(len(self.X))
        try:
            c = cho_factor(K, lower=True)
            Ki = cho_solve(c, np.eye(len(K)))
            KiH = Ki @ self.H
            A = self.H.T @ KiH
            ca = cho_factor(A, lower=True)
        except np.linalg.LinAlgError:
            return 1e10, np.zeros_like(th)
        P = Ki - KiH @ cho_solve(ca, KiH.T)
        a = P @ self.y
        f = float(0.5 * self.y @ a + np.log(np.diag(c[0])).sum() + np.log(np.diag(ca[0])).sum())
        W = P - np.outer(a, a)  # grad_j = 0.5 sum(W * dK_j)
        G = s2 * E
        WG = W * G
        g = np.empty_like(th)
        g[:d] = 0.5 * np.einsum("ij,ijk->k", WG, self.Dd) / ell ** 2
        g[d] = 0.5 * WG.sum()
        g[d + 1] = 0.5 * n2 * np.trace(W)
        return f, g


def grad_check(gp, eps=1e-5):
    th = gp.theta.copy()
    f0, g = gp._fg(th)
    num = np.array([(gp._fg(th + eps * e)[0] - gp._fg(th - eps * e)[0]) / (2 * eps) for e in np.eye(len(th))])
    return float(np.max(np.abs(num - g)) / max(1e-9, np.max(np.abs(num))))


# ------------------------------------------------------------------------------------------------ floor
def floor_one(noise_frac, seed=7):
    P = points()
    dk, vk = sorted(k for k in P if k[0] == "d"), sorted(k for k in P if k[0] == "v")
    Xd, Xv = np.array([P[k]["u"] for k in dk]), np.array([P[k]["u"] for k in vk])
    S0 = np.zeros(D)
    T0 = np.zeros(D)
    s7, t7, S16, Vt = V1.planted_truth()
    S0[:7], T0[:7] = s7[:7], t7[:7]
    rng = np.random.default_rng(seed)
    sd = math.sqrt(Vt) * noise_frac
    f = lambda U: V1.planted(np.asarray(U)[:, :20]) + 10.0
    yd = f(Xd) + rng.normal(0, sd, len(Xd))
    yv = f(Xv) + (rng.normal(0, sd, len(Xv)) + rng.normal(0, sd, len(Xv))) / 2
    gp = GPG(Xd, yd)
    gerr = grad_check(gp)
    s1 = V1.sobol(gp.predict, D, boot=50)
    gap = np.array(s1["T"]) - np.array(s1["S"])
    top = sorted(int(i) for i in np.argsort(-gap)[:5])
    pairs = V1.sobol(gp.predict, D, boot=0, pair_inputs=top)["S2"]
    best = max(pairs, key=pairs.get)
    Sh, Th = np.array(s1["S"]), np.array(s1["T"])
    xs = rng.random(D)
    z = float(f(xs[None])[0])
    sb = 0.1 * math.sqrt(Vt)
    U = rng.random((100000, D))
    truth_out = np.abs(f(U) - z) / sb > 3
    mu, var = gp.predict(U, var=True)
    em_out = np.abs(mu - z) / np.sqrt(var + sb ** 2) > 3
    ms, vs = gp.predict(xs[None], var=True)
    xs_out = bool(abs(ms[0] - z) / math.sqrt(vs[0] + sb ** 2) > 3)
    p16 = pairs.get("1,6", float("nan"))
    nug = math.sqrt(gp.nugget_var)
    res = {"noise_frac": noise_frac, "noise_sd": sd, "fitted_nugget_sd": nug, "grad_rel_err": gerr,
           "valid_rmse": float(np.sqrt(np.mean((gp.predict(Xv) - yv) ** 2))),
           "max_abs_err_S": float(np.max(np.abs(Sh - S0))), "max_abs_err_T": float(np.max(np.abs(Th - T0))),
           "S_hat": Sh.tolist(), "T_hat": Th.tolist(), "S2": pairs, "best_pair": best, "S16_true": S16, "S16_hat": p16,
           "max_inert_T": float(np.max(Th[7:])),
           "hm": {"truth_ruled_out": float(truth_out.mean()), "emulator_ruled_out": float(em_out.mean()),
                  "false_exclusion": float((em_out & ~truth_out).mean()), "x_star_ruled_out": xs_out}}
    res["F1"] = res["max_abs_err_S"] <= .05 and res["max_abs_err_T"] <= .05
    res["F2"] = bool(best == "1,6" and abs(p16 - S16) <= .05)
    res["F3"] = res["max_inert_T"] <= .02
    res["F4"] = (not xs_out) and res["hm"]["false_exclusion"] <= .01 and res["hm"]["emulator_ruled_out"] >= .5 * res["hm"]["truth_ruled_out"]
    res["F5"] = 1 / 1.5 <= nug / sd <= 1.5
    res["F6"] = gerr <= 1e-3
    res["pass"] = bool(res["F1"] and res["F2"] and res["F3"] and res["F4"] and res["F5"] and res["F6"])
    return res


def floor():
    res = {"rule": "docstring FLOOR; pass decided at noise .3", "levels": [floor_one(0.3), floor_one(0.6)]}
    res["pass"] = res["levels"][0]["pass"]
    (OUT / "floor.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    for lv in res["levels"]:
        print({k: lv[k] for k in ("noise_frac", "F1", "F2", "F3", "F4", "F5", "F6", "max_abs_err_S", "max_abs_err_T", "best_pair",
                                  "S16_hat", "max_inert_T", "fitted_nugget_sd", "noise_sd", "grad_rel_err")}, lv["hm"])
    print("FLOOR", "PASS" if res["pass"] else "FAIL")
    return res["pass"]


# ------------------------------------------------------------------------------------------------ report
def collect():
    P = points()
    rows, fails, missing = {}, {}, []
    for k, pt, s in all_jobs():
        p = run_path(k, pt, s)
        if not p.exists():
            missing.append(f"{k}/{pt}/{s}")
            continue
        r = json.loads(p.read_text())
        if not r["ok"]:
            fails[f"{k}/{pt}/{s}"] = r["error"]
            continue
        row = rows.setdefault(f"{pt}|{s}", {"point": pt, "seed": s, "u": P[pt]["u"] if pt in P else None, "y": {}, "seconds": {}})
        row["y"].update(r["stats"])
        row["seconds"][k] = r["seconds"]
    rec = {"jobs": len(all_jobs()), "done": len(all_jobs()) - len(missing) - len(fails), "failed": fails, "missing": missing,
           "rows": list(rows.values())}
    (OUT / "runs.json").write_text(json.dumps(rec, default=float) + "\n")
    return rec


def group_sobol(f, groups, N_=8192, seed=3):
    rng = np.random.default_rng(seed)
    A, B = rng.random((N_, D)), rng.random((N_, D))
    fA, fB = f(A), f(B)
    m = np.mean(np.r_[fA, fB])
    fA, fB = fA - m, fB - m
    V = np.var(np.r_[fA, fB])
    out = {}
    for g, cols in groups.items():
        M = A.copy()
        M[:, cols] = B[:, cols]
        fM = f(M) - m
        out[g] = {"S": float(np.mean(fB * (fM - fA)) / V), "T": float(0.5 * np.mean((fA - fM) ** 2) / V)}
    return out


def fit_all():
    cfg = config()["rows"]
    rows = json.loads((OUT / "runs.json").read_text())["rows"]
    cen = [r for r in rows if r["point"] == "centre"]
    des = [r for r in rows if r["point"].startswith("d")]
    val = [r for r in rows if r["point"].startswith("v")]
    models, rep, dropped = {}, {}, {}
    for k in keys():
        cv = [r["y"].get(k) for r in cen]
        if len(cv) < len(CENTRE_SEEDS) or not all(V1._fin(v) for v in cv) or np.std(cv) == 0:
            dropped[k] = "not finite at every centre seed, or SD 0"
            continue
        sig = float(np.std(cv, ddof=1))
        Dd = [(r["u"], r["y"][k]) for r in des if V1._fin(r["y"].get(k))]
        Xd, yd = np.array([u for u, _ in Dd]), np.array([y for _, y in Dd])
        vm = {}
        for r in val:
            if V1._fin(r["y"].get(k)):
                vm.setdefault(r["point"], (r["u"], []))[1].append(r["y"][k])
        vm = {p: (u, float(np.mean(v))) for p, (u, v) in vm.items() if len(v) == 2}
        Xv, yv = np.array([u for u, _ in vm.values()]), np.array([y for _, y in vm.values()])
        gp = GPG(Xd, yd)
        mu, var = gp.predict(Xv, var=True)
        pv = var + gp.nugget_var / 2
        rmse = float(np.sqrt(np.mean((mu - yv) ** 2)))
        r2 = float(1 - np.sum((mu - yv) ** 2) / np.sum((yv - yv.mean()) ** 2))
        net = math.sqrt(max(0.0, float(np.var(yd, ddof=1)) - sig ** 2))
        o = {"n_design": len(yd), "n_valid_points": len(yv), "sigma_seed": sig, "centre_mean": float(np.mean(cv)),
             "spread_net_of_noise": net, "nontrivial": net > sig, "valid_rmse": rmse, "rmse_over_sigma_seed": rmse / sig,
             "valid_r2": r2, "coverage95": float(np.mean(np.abs(mu - yv) <= 1.96 * np.sqrt(pv))),
             "z_sd": float(np.std((mu - yv) / np.sqrt(pv))), "nugget_sd_over_sigma_seed": float(math.sqrt(gp.nugget_var) / sig),
             "linear_rmse": float(np.sqrt(np.mean((V1.linear_baseline(Xd, yd, Xv) - yv) ** 2))),
             "length_scales": dict(zip(NAMES, map(float, gp.ell))),
             "band": cfg[k]["band_last_registration"], "band_registry": cfg[k]["band_registry"]}
        if cfg[k].get("readout_key", k) != k:  # run 3 reads the plain key only
            raise SystemExit(f"{k}: its band is read on {cfg[k]['readout_key']}, which run 3 does not record")
        o["emulated"] = bool(rmse < sig and r2 >= .5 and o["nontrivial"])
        models[k], rep[k] = gp, o
        print(f"{k:30s} rmse/sig {rmse / sig:5.2f} r2 {r2:5.2f} net/sig {net / sig:5.2f} nug/sig {o['nugget_sd_over_sigma_seed']:4.2f} "
              f"cov {o['coverage95']:.2f} {'EMULATED' if o['emulated'] else ''}", flush=True)
    return models, rep, dropped


def history_and_conflict(models, rep, band_key="band"):
    """Run 2's rules (emulator_v2.history_and_conflict), with this run's inputs and the C2 default point."""
    saved = (V2.D, V2.NAMES, V2.to_values)
    V2.D, V2.NAMES, V2.to_values = D, NAMES, to_values
    try:
        return V2.history_and_conflict(models, {k: dict(o, band=o[band_key]) for k, o in rep.items()}, u0=default_u())
    finally:
        V2.D, V2.NAMES, V2.to_values = saved


def report():
    fl = json.loads((OUT / "floor.json").read_text())
    if not fl["pass"]:
        raise SystemExit("the floor did not pass: no real index is read")
    rec = collect()
    models, rep, dropped = fit_all()
    v2 = json.loads((HERE / "out" / "v2" / "emulator.json").read_text())
    v2c = json.loads((HERE / "out" / "v2" / "conflict-map.json").read_text())
    groups = {"judgement_20": list(range(NJ)), "fitted_18": list(range(NJ, D))}
    for k, o in rep.items():
        if o["emulated"]:
            s = V1.sobol(models[k].predict, D)
            S, T = dict(zip(NAMES, s["S"])), dict(zip(NAMES, s["T"]))
            o["sobol"] = {"S": S, "T": T, "T_minus_S": {n: T[n] - S[n] for n in NAMES}, "V": s["V"],
                          "S_ci": dict(zip(NAMES, s["S_ci"])), "T_ci": dict(zip(NAMES, s["T_ci"])),
                          "interaction_share": float(1 - sum(s["S"])), "groups": group_sobol(models[k].predict, groups)}
            gap = np.array(s["T"]) - np.array(s["S"])
            if gap.max() > .05:
                top = sorted(int(i) for i in np.argsort(-gap)[:5])
                s2 = V1.sobol(models[k].predict, D, boot=0, pair_inputs=top)["S2"]
                o["sobol"]["S2"] = {f"{NAMES[int(p.split(',')[0])]}x{NAMES[int(p.split(',')[1])]}": v
                                    for p, v in sorted(s2.items(), key=lambda kv: -kv[1])}
            o["top3"] = sorted(T, key=lambda n: -T[n])[:3]
        o["run2"] = ({"emulated": v2["keys"][k]["emulated"], "sigma_seed_n500": v2["keys"][k]["sigma_seed"]}
                     if k in v2["keys"] else None)
    hm, cm = history_and_conflict(models, rep)
    hm_reg, _ = history_and_conflict(models, rep, "band_registry")
    for k in rep:
        hm["per_key"][k]["own_share_registry_band"] = hm_reg["per_key"][k]["own_share"]
        hm["per_key"][k]["run2_own_share"] = v2["history_matching"]["per_key"].get(k, {}).get("own_share")
    em = sum(o["emulated"] for o in rep.values())
    hashes_ok = True
    try:
        check_hashes()
    except SystemExit:
        hashes_ok = False
    chk = json.loads((OUT / "check.json").read_text())
    verdict = {"floor_pass": fl["pass"], "narrow_bit_identical": chk["bit_identical"], "jobs_completed_share": rec["done"] / rec["jobs"],
               "hashes_unchanged": hashes_ok, "keys_kept": len(rep), "keys_emulated": em, "emulated_share": em / max(len(rep), 1)}
    verdict["pipeline_works"] = bool(fl["pass"] and chk["bit_identical"] and verdict["jobs_completed_share"] >= .95 and hashes_ok
                                     and verdict["emulated_share"] >= .5)
    comp = {"run2_emulated": sum(o["emulated"] for o in v2["keys"].values()), "run3_emulated": em,
            "run2_nroy": v2["history_matching"]["all"]["nroy_share"], "run3_nroy": hm["all"]["nroy_share"],
            "run2_conflicts": sum(r["conflict"] for r in v2c["pairs_primary"] + v2c["pairs_touching_secondary"]),
            "run3_conflicts": sum(r["conflict"] for r in cm["pairs_primary"] + cm["pairs_touching_secondary"]),
            "run3_nroy_registry_bands": hm_reg["all"]["nroy_share"]}
    full = {"design": "emulator_v3.py docstring", "freeze": json.loads((OUT / "freeze.json").read_text()), "check": chk,
            "plan": {k: v for k, v in json.loads((OUT / "design.json").read_text()).items() if k != "points"},
            "verdict": verdict, "dropped": dropped, "runs": {k: rec[k] for k in ("jobs", "done", "failed", "missing")},
            "seconds": {kk: float(np.median([r["seconds"][kk] for r in rec["rows"] if kk in r["seconds"]])) for kk in ("pat", "sc")},
            "keys": rep, "history_matching": hm, "history_matching_registry_bands": {k: v for k, v in hm_reg.items() if k != "per_key"},
            "against_run2": comp, "inputs": NAMES, "default_u": default_u().tolist()}
    (OUT / "emulator.json").write_text(json.dumps(full, indent=1, default=float) + "\n")
    cm["band"] = "last registration"
    (OUT / "conflict-map.json").write_text(json.dumps(cm, indent=1, default=float) + "\n")
    print(json.dumps(verdict, indent=1))
    print(json.dumps(comp, indent=1))


def amend():
    """Amendment 1: re-express the design on the constrained map (see the docstring)."""
    orig = OUT / "design-original.json"
    if not orig.exists():
        orig.write_text((OUT / "design.json").read_text())
    rec = json.loads(orig.read_text())
    new, kept, remapped = {}, 0, []
    for pid, p in rec["points"].items():
        v = to_values_linear(p["u"])
        if feasible(v):
            u = to_u(v)
            assert all(abs(to_values(u)[k] - v[k]) <= 1e-12 * max(1, abs(v[k])) for k in v), pid
            new[pid] = {"u": u.tolist(), "seeds": p["seeds"], "values": v}
            kept += 1
        else:
            v2 = to_values(p["u"])
            assert feasible(v2), pid
            new[pid + "m"] = {"u": list(p["u"]), "seeds": p["seeds"], "values": v2, "remapped_from": pid}
            remapped.append(pid)
    rec["points"] = new
    rec["amendment_1"] = {"kept_values": kept, "remapped": remapped, "map": "emulator_v3.to_values (conditional caps)"}
    (OUT / "design.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"{kept} points keep their values; {len(remapped)} re-mapped: {remapped[:8]}...")


def corners():
    """Amendment 1 checks, in the copy: W.build at corners, bounds and random points; narrow N 300 at both corners."""
    code = r'''
import json, os, sys, numpy as np
sys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[1])
os.environ["OVERRIDE"] = sys.argv[2]
import world as W
W.N_LEARNERS = 100
W.build(0)
print("ok")
'''
    du = default_u()
    tests = {"all0": np.zeros(D), "all1": np.ones(D)}
    for i, n in enumerate(NAMES):
        for e in (0.0, 1.0):
            u = du.copy()
            u[i] = e
            tests[f"{n}@{int(e)}"] = u
    rng = np.random.default_rng(99)
    for j in range(500):
        tests[f"rand{j}"] = rng.random(D)
    bad = {}
    for name, u in tests.items():
        v = to_values(u)
        assert feasible(v), name
        ov = ",".join([V2.R5] + [f"{k}={x!r}" for k, x in v.items()])
        r = subprocess.run([sys.executable, "-c", code, str(SIMWM), ov], capture_output=True, text=True)
        if r.returncode or "ok" not in r.stdout:
            bad[name] = r.stderr[-300:]
    nar = r'''
import os, sys, json
sys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[1]); sys.path.insert(0, sys.argv[3])
os.environ["OVERRIDE"] = sys.argv[2]
import world as W, patterns as P, emulator_v2 as V2
out = V2.narrow(P, W, 0)
print(json.dumps({"finite": sum(isinstance(x, float) and x == x for x in out.values()), "n": len(out)}))
'''
    runs = {}
    for name in ("all0", "all1"):
        v = to_values(tests[name])
        ov = ",".join(["N_LEARNERS=300", V2.R5, V2.H] + [f"{k}={x!r}" for k, x in v.items()])
        r = subprocess.run([sys.executable, "-c", nar, str(SIMWM), ov, str(HERE)], capture_output=True, text=True,
                           env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        runs[name] = r.stdout.strip()[-200:] if r.returncode == 0 else ("FAILED " + r.stderr[-400:])
        if r.returncode:
            bad["narrow-" + name] = r.stderr[-300:]
    res = {"builds": len(tests), "failed": bad, "narrow_N300": runs}
    print(runs)
    print(json.dumps({"builds": len(tests), "failed": len(bad)}))
    (OUT / "corners.json").write_text(json.dumps(res, indent=1) + "\n")
    return not bad


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "plan"
    {"build-config": build_config, "amend": amend, "corners": lambda: sys.exit(0 if corners() else 1), "freeze": freeze, "plan": plan, "run": run, "report": report,
     "check": lambda: sys.exit(0 if check() else 1), "floor": lambda: sys.exit(0 if floor() else 1),
     "job": lambda: job(sys.argv[2], sys.argv[3], sys.argv[4])}[cmd]()
