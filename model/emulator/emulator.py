"""
Pilot parameter emulator for the holistic learning model (13 Nov 2026). A PROCESS TEST: it builds the emulation
pipeline end to end (frozen copy -> space-filling runs -> Gaussian-process emulator -> validation against seed noise ->
Sobol' indices -> history-matching plumbing) and finds its bugs. Its numbers go stale when the model changes after
flight 2; the maintainer accepts that. It changes no constant, no target, no pinned file and decides nothing about the
model. Written and committed before any simulator run of this script.

FROZEN COPY (hard rule). world.py, patterns.py and every file flight 2 pins are never edited or imported in place.
`freeze` writes the files below, as they are at the head of branch a working branch, into
$EMU_SIM (default: $EMU_SCRATCH/emulator-sim/, EMU_SCRATCH a working copy) with `git show <commit>:<path>`, and records the commit and
the SHA-256 of every copied file in out/freeze.json. Jobs import only the copy (each asserts world.__file__ lies in it).
`run` re-hashes every copied file before every job it launches and stops if one differs. The list is the import and
open closure of one patterns.py job and one evaluator job, traced with an audit hook on a full checkout before this
script was written; `trace` re-runs that check on the copy itself (every module loaded from the repository must be
from the copy, and no repository file outside it may be opened).

HELD-OUT RULE (hard rule). Outputs are only targets.yaml rows with role `tuned` (spent on fitting: a fit record names
them) whose statistic patterns.py returns as a finite scalar under the screen's harness, plus the screen's evaluator
design comparisons (design outputs, not targets). No `held-out` row's value is kept, read or printed: a patterns.py run
writes its whole output file, the job reads only the tuned keys from it in memory and deletes the file, with stdout
(which prints verdicts) sent to /dev/null. `diagnostic` rows are not spent on fitting and not held out: their status
for this purpose is unclear, so they are excluded and listed. Tuned rows that patterns.py does not compute under this
harness are excluded and listed. The band of a tuned row (already spent) is read for history matching only.
Seeds: spent development seeds only (holdout.yaml 0-31 spent; 12 avoided, as the screen did); every job asserts it.

INPUTS. The 20 constants judgement_screen.py detected (out/judgement-screen/screen.json, I >= 1), each over the
screen's pre-registered range, on the screen's scale: logit intercepts (Q0) +-1 logit, uniform; probabilities (PK0,
ANSWER_AI_P, G_UNANCHORED, HELP_PROP) odds x0.5..x2, uniform in the logit; every other constant x0.5..x2, uniform in
the log. So u = 0.5 on every axis is the default model, and the box is the screen's lo-hi box, all constants at once.

RUNS. A maximin Latin hypercube of 200 points in [0,1]^20 (10 per input; best of 400 random LHS by minimum pairwise
distance, then pairwise column swaps that raise it), plus an independent maximin LHS of 30 validation points that no
fit sees. Every design and validation point runs on ONE fixed spent seed, 0, as the screen did: common random numbers,
so the noise left in a point is the desynchronisation of the draw streams after a change (the screen's paired placebo:
about 60% of the unpaired SD for the held-out set, near 100% for the evaluator comparisons, which quitting desyncs at
once), not independent seed noise. The emulator's nugget absorbs it; it is not separable from seed-0-specific
structure. Centre replicates: the default (no override) on seeds 0-7, 8 runs; sigma_seed(k) = their SD (ddof 1), the
unpaired between-seed noise of output k. Centre seed 0 is also compared with the screen's own base seed-0 run (same
harness, repository files at the screen's commit) as a check that the copy reproduces the screen.
Per point: a patterns.py job (N_LEARNERS 500 with HARNESS_1101, HARNESS_1101B, HARNESS_IAFM, the screen's harness)
and an evaluator job (the five example designs at N 400, harness v1, the screen's in-process install). 238 points,
476 jobs, 3 workers at nice 10, OMP threads 1.

OUTPUTS. y_k: each tuned key's statistic (patterns.py), and the screen's 13 evaluator comparisons E1-E13. An output
not finite at every centre seed, or with SD 0 over the centre seeds or over the design, is dropped and listed; a point
where it is not finite is left out of that output's fit.

EMULATOR. One GP per output, on u in [0,1]^20: linear mean (1, u) with coefficients integrated out under a flat prior
(universal kriging), ARD squared-exponential kernel (20 length scales, signal variance) plus a nugget (noise variance),
hyperparameters by maximising the restricted marginal likelihood (L-BFGS-B, 4 starts). y standardised over the design.
numpy and scipy are available (scikit-learn and SALib are not), so it is written here. Reported per output: the
validation RMSE on the 30 held-back points, its ratio to sigma_seed, validation R^2 (1 - SSE / SS about the
validation mean), coverage of the 95% predictive interval (latent variance + nugget), and a linear-regression baseline
RMSE (the cheaper emulator). An output is EMULATED when RMSE_val < sigma_seed AND R^2_val >= 0.5 (the second clause
stops an output that never moves beyond noise passing by predicting a constant); TRIVIAL when its SD over the design
is below sigma_seed. An emulator no better than noise is a finding, not a failure to hide.

DETECTION FLOOR (first; a real index is not read unless it passes). The simulator replaced by a planted function on
the SAME 200 + 30 inputs, x = 2u - 1:
  f = 1.0 x0 + 0.8 x1 + 0.6 sin(pi x2) + 0.8 (x3^2 - 1/3) + 0.4 x4 + 0.2 x5 + 1.0 x1 x6,  x7..x19 inert,
with white noise of SD 0.3 sd(f) (noise 8% of the variance), and, deciding nothing, 0.6 sd(f) (26%). Its first-order
and total indices are exact (uniform inputs), the only interaction is (x1, x6). Pass rule at noise .3:
  F1 |S_hat_i - S_i| <= .05 and |T_hat_i - T_i| <= .05 for all 20 inputs;
  F2 the pair (x1, x6) has the largest S_hat_ij among the pairs computed, and |S_hat_16 - S_16| <= .05;
  F3 every inert input has T_hat <= .02;
  F4 history-matching plumbing: a target z = f(x*) at a random x*, sigma_band = .1 sd(f): x* is not ruled out, and the
     share of the box ruled out by the emulator is within .05 of the share the true f rules out (no noise term in the
     truth's implausibility, the emulator's own variance in its).
If F1-F4 do not all pass, the run stops and that is the report. Real outputs whose fitted nugget share exceeds the
largest share the floor tested (26%) are flagged as outside the floor.

ANALYSES.
(a) Global sensitivity, on each emulated output's posterior mean (the nugget is held apart, not decomposed):
    Saltelli (2010) first order S_i, Jansen total T_i, N = 8192 per matrix, 200 bootstrap resamples of the Monte Carlo
    rows for 90% intervals (Monte Carlo error only; the emulator's own uncertainty is not in them). Where interactions
    matter (1 - sum S_i > .10), closed second-order S_ij for all pairs of the 5 inputs with the largest T_i - S_i.
    Against the screen: per input, an absolute effect A_i = max over outputs of sqrt(T_ik Var_k) / sigma_seed(k)
    (total-effect SD in seed-noise units), ranked; Spearman rho against the screen's I ranking over the 20, and over
    the evaluator outputs alone against the screen's E score. Descriptive: the screen moved one constant at a time
    from the default on held-out statistics; this moves all 20 over the box on tuned statistics and the same E set.
    Sobol indices are reported only for emulated outputs; for the rest, the ARD length scales only.
(b) History-matching PLUMBING (the process, not a calibration). Targets: the tuned outputs only. z_k = band midpoint,
    sigma_band,k = band half-width / 2 (the band read as a 95% interval standing in for observation error plus model
    discrepancy). I_k(u) = |mu_k(u) - z_k| / sqrt(var_em,k(u) + sigma_seed,k^2 + sigma_band,k^2) on 100,000 uniform
    points; ruled out when max_k I_k > 3 (Pukelsheim), and, as a robustness reading, when the second largest I_k > 3.
    Reported: the share ruled out, each key's own share with I_k > 3, I_k at the default, and which inputs drive it
    (per input, the not-ruled-out share in each of 10 bins of that input: its max-min spread). A key with I_k > 3 over
    >= 99.9% of the box is "unreachable in this box": a secondary reading drops those keys. All tuned keys are used
    whether or not they are emulated; a non-emulated key's large var_em keeps it from ruling much out.

AMENDMENT 1 (14 Nov, after the first floor run, before any simulator output was read; the copy's trace was running).
The floor failed F4 as registered: at noise .3, F1-F3 passed (largest S and T error .022, pair (x1, x6) top with
S_16 .125 against .116, inert T at most .005), but the emulator ruled out 70% of the box against the truth's 84%. That
is the rule's error, not the pipeline's: the emulator's implausibility carries its own predictive variance and so must
rule out LESS than the noise-free truth; F4 asked it to match. The first run is kept in out/floor.json as
`F4_as_registered`. F4 is replaced by: x* is not ruled out; the share of the box the emulator rules out where the truth
does not (false exclusion) is <= .01; and the emulator rules out at least half the share the truth rules out (power).

AMENDMENT 2 (14 Nov, 00:55, with 45 of 200 design points on disk, 6 of 30 validation; the full report not yet run). A
dry run of `report` on the partial runs showed the free nugget at its lower bound (1e-6, standardised) for every
output and most length scales at the upper bound (50): the GP interpolates the seed noise with a few short length
scales. Added, deciding nothing: a secondary emulator B per output with the nugget bounded below by (0.5 sigma_seed)^2,
the smallest share of unpaired noise that pairing on one seed left in the screen's placebos (T .84 / 1.40 = .6, E near
1). Its validation metrics and EMULATED flag are reported beside the registered (free-nugget) emulator A; every
registered reading (verdict, Sobol, history matching) stays on A.

AMENDMENT 3 (14 Nov, 04:30, after the first full report). The first full report gave negative first-order indices
and negative interaction shares on several outputs (V8E_r_value_pre: RATE_B S .79 above its T .38, G_PRACTICE S -.22;
G2_share 1 - sum S = -.15). Cause: the Saltelli first-order and closed second-order estimators are not invariant to a
constant added to f, and the real outputs have means large against their spread; the planted floor function has mean
zero, so the floor could not see it. Fixed by centring f (subtracting its Monte Carlo mean) before estimation, which
changes no expectation; Jansen's total index was already shift-invariant and is unchanged. The floor now also records,
deciding nothing, the planted function plus 10 (about 10 sd(f)) with and without centring. The first report's
indices are kept in out/emulator-uncentred.json.

AMENDMENT 4 (14 Nov, after the final report): TARGET CONFLICT MAP. Exploratory, decides nothing, added at the
maintainer's request after the first report. It asks how much of the near-empty not-ruled-out set (.12% without the 5
unreachable keys) points to holes in the model rather than settings mis-set. No new simulator run: the tuned outputs'
GPs are refitted exactly as `report` fits them (deterministic; checked against I_k at the default in emulator.json) and
read on the same 100,000 points (rng 11) with the same implausibility and cutoff 3.
  Split (coordinator, after bug 6): PRIMARY = tuned keys with I_k <= 3 at the default (in reach of their band in this
  configuration); SECONDARY = the rest, labelled "likely configuration mismatch (bug 6), not evidence about the model".
  Every key also carries `switch_family` (a V8E/V8E2/V8F row, or fitted by a V8E2 constant: P2_self_concept), the rows
  whose fit ran with switches that are 0 here, and `emulated`.
  1 pairs: own share p_k (I_k <= 3) and joint share p_kl. CONFLICT: both p_k, p_l >= .01 and (p_kl < .001 or
    p_kl < .1 p_k p_l). Within the primary set, and separately for pairs touching the secondary set.
  2 drivers of a conflicting pair: per input, the 5-95% range of u_i over each key's not-ruled-out points and their
    overlap (share of the narrower range), and each key's push (mean u_i over its not-ruled-out points - .5); inputs
    ranked by |push_k - push_l| (opposite pushes on an important input are the candidates).
  3 the unreachable keys (I_k > 3 on >= 99.9% of the box): side missed (share of the box where mu_k > z_k), the point
    minimising I_k (best of the 100,000, then L-BFGS-B in [0,1]^20), its I_k, mu_k and z_k, and the inputs pinned
    within .01 of a bound there (a candidate for "range too narrow" before "structure missing").
  4 groups of 3 and 4 primary keys each with p_k >= .01 whose joint share is < .0001 while every sub-pair (and, for 4,
    every sub-triple) has joint share >= .001.
  4b (14 Nov, after the first conflict run, before any conflict output was committed): the GP's linear mean gives every
    input a small slope, so the minimiser in 3 drove 12-20 of 20 inputs to a bound, most of them inert. A pinned input
    is now reported as BINDING only if moving it back to the centre (u = .5), all else held, raises I_k by >= .25; the
    others are listed as pinned but not binding. Also reported at the nearest point: the mean-only implausibility
    |mu - z| / sqrt(sigma_seed^2 + sigma_band^2), since at a corner the emulator's own variance can lower I_k alone.
  A conflict is a pointer for where to look, not a diagnosis: spent targets, a frozen copy with known bugs (README),
  20 of 149 constants varied, ranges the screen's x0.5..x2. Output: out/conflict-map.json.

PIPELINE WORKS (pre-registered): the floor passes (F1-F4); >= 95% of the 476 jobs complete; the copy's hashes never
change; and at least half of the kept outputs are EMULATED. Otherwise the report says which part failed.

    python3 emulator.py freeze            # write the frozen copy and out/freeze.json
    python3 emulator.py trace             # closure check on the copy (two short jobs, N 500 / 400)
    python3 emulator.py plan              # out/design.json (no runs)
    python3 emulator.py floor             # planted-function floor -> out/floor.json
    python3 emulator.py run               # every job not yet on disk (WORKERS=3)
    python3 emulator.py job <pat|eva> <point> <seed>
    python3 emulator.py report            # -> out/runs.json, out/emulator.json
    python3 emulator.py conflict          # Amendment 4 -> out/conflict-map.json (no simulator run)

Raw job records in $EMU_RUNS (working copy; only spent keys and E comparisons). Reads no corpus and nothing under
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import contextlib  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
OUT = HERE / "out"
# EMU_SCRATCH is required (README bug 3). shared/paths.scratch_root() is where $SCRATCH *data* lives (falling back to
# ./external), not a per-session working directory, so it is the wrong default for frozen copies and run records.
if not os.environ.get("EMU_SCRATCH") and len(sys.argv) > 1 and sys.argv[1] not in ("plan",):
    raise SystemExit("set EMU_SCRATCH to this session's scratch directory (frozen copies and run records go there)")
SCRATCH = Path(os.environ.get("EMU_SCRATCH", "."))
SIM = Path(os.environ.get("EMU_SIM", SCRATCH / "emulator-sim"))
RUNS = Path(os.environ.get("EMU_RUNS", SCRATCH / "emulator-runs"))
BRANCH = layout.history('an earlier branch')
WMREL = layout.MODEL_REL
SIMWM = SIM / WMREL

FILES = [f"{WMREL}/{p}" for p in (
    "world.py", "patterns.py", "response.py", "open_tasks.py", "consolidate.py", "iafm.py", "targets.py",
    "evaluator/compile.py", "evaluator/evaluate.py", "evaluator/workarounds.py", "evaluator/levers.yaml",
    "evaluator/designs/a-spaced-retrieval.yaml", "evaluator/designs/b-worked-examples-fading.yaml",
    "evaluator/designs/c-third-grade-leaderboard.yaml", "evaluator/designs/d-catalogue-adult-italian.yaml",
    "evaluator/designs/e-single-pack-retrieval.yaml", "evaluator/levels.yaml", "principles/principles.yaml")]

BASE_OV = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_IAFM=1"
N_PAT, N_EVAL = 500, 400
SPENT_DEV = set(range(0, 32)) - {12}
CENTRE_SEEDS = list(range(8))
N_DESIGN, N_VALID = 200, 30
DESIGN_SEED = 20261113

# name, default, scale (screen's range rule): log x0.5..x2; logit odds x0.5..x2; add +-1 logit
INPUTS = [("G_STAB", 3.0, "log"), ("S0", 1.0, "log"), ("E_INNER", 3.0, "log"), ("G_PRACTICE", 0.04, "log"),
          ("NOTICE_K", 8.0, "log"), ("Q_RUN", 0.5, "log"), ("REFUTE", 0.2, "log"), ("SKIP_PAV", 0.6, "log"),
          ("IDIO_SD", 0.35, "log"), ("SSB", 0.5, "log"), ("Q0", -4.0, "add"), ("RATE_B", 0.3, "log"),
          ("MIS_K", 4.0, "log"), ("PK0", 0.10, "logit"), ("SC_MAX", 1.6, "log"), ("ANSWER_AI_P", 0.95, "logit"),
          ("G_UNANCHORED", 0.125, "logit"), ("G_LESSON", 0.35, "log"), ("HELP_PROP", 0.5, "logit"),
          ("PROF_RATE", 0.05, "log")]
D = len(INPUTS)

EVAL_KEYS = {  # judgement_screen.EVAL_KEYS, copied: id: (design, world, arm, reference arm or None, output, group)
    "E1": ("a-spaced-retrieval", "base", "spaced_retrieval", "massed_practice", "delayed_30", "subset"),
    "E2": ("a-spaced-retrieval", "no_quitting", "spaced_retrieval", "massed_practice", "delayed_30", "subset"),
    "E3": ("a-spaced-retrieval", "base", "massed_restudy", "massed_practice", "delayed_30", "subset"),
    "E4": ("a-spaced-retrieval", "base", "massed_practice", None, "completion", "subset"),
    "E5": ("a-spaced-retrieval", "base", "spaced_retrieval", None, "completion", "subset"),
    "E6": ("b-worked-examples-fading", "base", "worked_then_faded", "problem_solving", "immediate", "subset"),
    "E7": ("b-worked-examples-fading", "base", "worked_then_faded", "problem_solving", "immediate", "t3"),
    "E8": ("c-third-grade-leaderboard", "base", "leaderboard", "no_leaderboard", "curriculum_attempts", "subset"),
    "E9": ("c-third-grade-leaderboard", "base", "leaderboard", "no_leaderboard", "immediate", "subset"),
    "E10": ("d-catalogue-adult-italian", "base", "game_based_mastery", "one_session_drill", "delayed_30", "subset"),
    "E11": ("e-single-pack-retrieval", "base", "pack", None, "immediate", "subset"),
    "E12": ("e-single-pack-retrieval", "base", "pack", None, "delayed_30", "subset"),
    "E13": ("e-single-pack-retrieval", "base", "pack", None, "completion", "subset"),
}
RUNS_NEEDED = sorted({(v[0], v[1]) for v in EVAL_KEYS.values()})


# ------------------------------------------------------------------------------------------------ targets
def target_rows():
    """(tuned keys, their bands, excluded rows with reasons). Reads role and band only; never a held-out band."""
    import yaml
    reg = __import__("targets_files").load(WM)["entries"]
    tuned = {e["key"]: [float(b) for b in e["band"]] for e in reg if e.get("role") == "tuned"}
    diag = sorted(e["key"] for e in reg if e.get("role") == "diagnostic")
    return tuned, diag


def tuned_keys():
    return sorted(target_rows()[0])


# ------------------------------------------------------------------------------------------------ frozen copy
def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def freeze():
    commit = subprocess.check_output(["git", "rev-parse", BRANCH], cwd=REPO, text=True).strip()
    rec = {"branch": BRANCH, "commit": commit, "sim": str(SIM), "files": {}}
    for f in FILES:
        data = subprocess.check_output(["git", "show", f"{commit}:{f}"], cwd=REPO)
        p = SIM / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        rec["files"][f] = hashlib.sha256(data).hexdigest()
    (SIMWM / "out").mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    (OUT / "freeze.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"froze {len(FILES)} files at {commit} into {SIM}")


def check_hashes():
    rec = json.loads((OUT / "freeze.json").read_text())
    bad = [f for f, h in rec["files"].items() if not (SIM / f).exists() or sha(SIM / f) != h]
    if bad:
        raise SystemExit(f"FROZEN COPY CHANGED: {bad}; stopping")
    return rec


def _use_copy():
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.dont_write_bytecode = True
    for p in (str(WM), str(HERE)):
        while p in sys.path:
            sys.path.remove(p)
    sys.path.insert(0, str(SIMWM))
    sys.path.insert(0, str(SIMWM / "evaluator"))
    os.chdir(SIMWM)


def _assert_copy():
    for name, m in list(sys.modules.items()):
        f = getattr(m, "__file__", None) or ""
        # the whole-model tree is what must come from the copy; this script (__main__) and shared/paths.py are not in it
        if f.startswith(str(WM)) and not f.startswith(str(HERE)):
            raise AssertionError(f"module {name} loaded from the repository: {f}")


# ------------------------------------------------------------------------------------------------ design
def to_values(u):
    """Unit-cube point -> {constant: value} on the screen's scales."""
    out = {}
    for (n, v, sc), x in zip(INPUTS, u):
        if sc == "log":
            out[n] = float(v * 2.0 ** (2 * x - 1))
        elif sc == "add":
            out[n] = float(v + (2 * x - 1))
        else:
            lg = math.log(v / (1 - v)) + (2 * x - 1) * math.log(2)
            out[n] = float(1 / (1 + math.exp(-lg)))
    return out


def _mindist(X):
    from scipy.spatial.distance import pdist
    return pdist(X).min()


def maximin_lhs(n, d, rng, starts=400, swaps=4000):
    def lhs():
        return (np.argsort(rng.random((n, d)), axis=0) + rng.random((n, d))) / n
    best = max((lhs() for _ in range(starts)), key=_mindist)
    cur = _mindist(best)
    for _ in range(swaps):
        j = rng.integers(d)
        a, b = rng.choice(n, 2, replace=False)
        X = best.copy()
        X[[a, b], j] = X[[b, a], j]
        m = _mindist(X)
        if m > cur:
            best, cur = X, m
    return best, float(cur)


def plan():
    rng = np.random.default_rng(DESIGN_SEED)
    Xd, md = maximin_lhs(N_DESIGN, D, rng)
    Xv, mv = maximin_lhs(N_VALID, D, rng)
    pts = {f"d{i:03d}": list(map(float, x)) for i, x in enumerate(Xd)}
    pts.update({f"v{i:03d}": list(map(float, x)) for i, x in enumerate(Xv)})
    rec = {"inputs": [{"name": n, "default": v, "scale": s, "lo": to_values([0.0] * D)[n], "hi": to_values([1.0] * D)[n]}
                      for n, v, s in INPUTS],
           "design_seed": DESIGN_SEED, "min_dist_design": md, "min_dist_valid": mv, "points": pts}
    OUT.mkdir(exist_ok=True)
    (OUT / "design.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"design {N_DESIGN} (min dist {md:.3f}), validation {N_VALID} (min dist {mv:.3f})")


def points():
    return json.loads((OUT / "design.json").read_text())["points"]


def setting(point):
    return None if point == "centre" else to_values(points()[point])


def all_jobs():
    P = points()
    rng = np.random.default_rng(1)
    order = [p for p in P]
    rng.shuffle(order)  # design and validation interleaved, so a short run still has both
    jobs = [(k, "centre", s) for s in CENTRE_SEEDS for k in ("pat", "eva")]
    jobs += [(k, p, 0) for p in order for k in ("pat", "eva")]
    return jobs


def run_path(kind, point, seed):
    return RUNS / kind / f"{point}-seed{seed}.json"


# ------------------------------------------------------------------------------------------------ jobs
def job_pat(point, seed):
    st = setting(point)
    ov = [f"N_LEARNERS={N_PAT}", BASE_OV] + ([f"{k}={v!r}" for k, v in st.items()] if st else [])
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"emu-{point}-s{seed}"
    keys = tuned_keys()  # read before the copy takes over sys.path (targets.yaml is the repository's registry)
    _use_copy()
    import world as W
    assert Path(W.__file__).resolve().is_relative_to(SIMWM), W.__file__
    for k, v in (st or {}).items():
        assert getattr(W, k) == v, f"{k} did not take"
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = SIMWM / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    stats = json.loads(f.read_text())["stats"]
    f.unlink()
    _assert_copy()
    return {"override": os.environ["OVERRIDE"], "stats": {k: stats.get(k) for k in keys}}


def job_eva(point, seed):
    """judgement_screen.job_eva, with all 20 constants set at once and the copy imported."""
    os.environ.pop("OVERRIDE", None)
    _use_copy()
    import compile as C
    import evaluate as E
    import workarounds as WA
    import world as W
    assert Path(W.__file__).resolve().is_relative_to(SIMWM), W.__file__
    st = setting(point)
    levers = C.load_levers()
    defaults = {}

    def install(world_name, n, levers_, product_safe=False, seed_=None):
        ws = levers_["worlds"][world_name]
        assert not ws.get("coupling_switch") and not ws.get("switch") and not product_safe, world_name
        sets = dict(st or {})
        sets.update(ws.get("set") or {})  # the world's own settings win (no_quitting: Q0 -50)
        for k in sets:
            defaults.setdefault(k, getattr(W, k))
        for k, v in sets.items():
            setattr(W, k, type(getattr(W, k))(v))
            assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
        W.N_LEARNERS = int(n)
        WA.install_hints_switch(W)
        return W

    E.install = install
    out = {}
    for design, world_name in RUNS_NEEDED:
        plan_ = C.compile_design(C.load_spec(SIMWM / "evaluator" / "designs" / f"{design}.yaml"), levers)
        r = (E.run_facts if plan_["engine"] == "facts" else E.run_component)(plan_, world_name, seed, levers)
        out[f"{design}|{world_name}"] = _summarise(r)
        for k, v in defaults.items():
            setattr(W, k, v)
    _assert_copy()
    return {"setting": st, "E": _eval_vector(out)}


def _summarise(r) -> dict:
    import evaluate as E
    res = {}
    for a, outs in r["arms"].items():
        practised = ~np.isnan(np.asarray(outs["practice_accuracy"], float)) if "practice_accuracy" in outs else True
        for o, vals in outs.items():
            for g, m in r["masks"].items():
                m = np.asarray(m, bool)
                if o in E.NOT_SIMULATED_WITHOUT_ATTEMPTS:
                    m = m & practised
                res[f"{a}|{o}|{g}"] = E._mean(vals, m)
    return res


def _eval_vector(ev) -> dict:
    out = {}
    for j, (design, world_name, arm, ref, o, g) in EVAL_KEYS.items():
        s = ev[f"{design}|{world_name}"]
        x = s.get(f"{arm}|{o}|{g}", np.nan)
        out[j] = float(x - s.get(f"{ref}|{o}|{g}", np.nan)) if ref else float(x)
    return out


def job(kind, point, seed):
    seed = int(seed)
    assert seed in SPENT_DEV, seed
    assert point == "centre" or seed == 0, (point, seed)
    t0 = time.time()
    try:
        rec = (job_pat if kind == "pat" else job_eva)(point, seed)
        rec["ok"] = True
    except Exception as e:
        rec = {"ok": False, "error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-2000:]}
    rec.update({"kind": kind, "point": point, "seed": seed, "seconds": round(time.time() - t0, 1)})
    p = run_path(kind, point, seed)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, default=float))
    tmp.replace(p)


def run(workers=3):
    check_hashes()
    todo = [j for j in all_jobs() if not run_path(*j).exists()]
    print(f"{len(todo)} jobs to run", flush=True)
    live = []
    logs = RUNS / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    while todo or live:
        while todo and len(live) < workers:
            check_hashes()  # before every launch: stop if the copy changed
            k, pt, s = todo.pop(0)
            log = open(logs / f"{k}-{pt}-seed{s}.log", "w")
            p = subprocess.Popen(["nice", "-n", "10", sys.executable, str(Path(__file__).resolve()), "job", k, pt, str(s)],
                                 cwd=SCRATCH, stdout=log, stderr=subprocess.STDOUT)
            live.append((p, k, pt, s))
        time.sleep(2)
        for p, k, pt, s in list(live):
            if p.poll() is not None:
                live.remove((p, k, pt, s))
                ok = run_path(k, pt, s).exists() and json.loads(run_path(k, pt, s).read_text()).get("ok")
                print(f"done {k} {pt} {s} rc={p.returncode} ok={ok}", flush=True)
    check_hashes()


def trace():
    """Closure check on the copy: run one short patterns.py and one evaluator job in-process under an audit hook."""
    check_hashes()
    opened = set()
    sys.addaudithook(lambda ev, a: opened.add(os.path.abspath(a[0])) if ev == "open" and isinstance(a[0], str) else None)
    r1 = job_pat("centre", 0)
    r2 = job_eva("centre", 0)
    repo_files = sorted(f for f in opened if f.startswith(str(WM)) and not f.startswith(str(HERE)) and f not in {str(t) for t in __import__("targets_files").parts(WM)})
    mods = sorted({getattr(m, "__file__", "") for m in sys.modules.values() if (getattr(m, "__file__", "") or "").startswith(str(SIM))})
    res = {"repo_files_opened": repo_files, "copy_modules": [m.replace(str(SIM) + "/", "") for m in mods],
           "copy_files_opened": sorted(f.replace(str(SIM) + "/", "") for f in opened if f.startswith(str(SIM))),
           "pat_keys_finite": sum(isinstance(v, (int, float)) and math.isfinite(v) for v in r1["stats"].values()),
           "eva": r2["E"]}
    print(json.dumps(res, indent=1))
    return not repo_files


# ------------------------------------------------------------------------------------------------ the GP
class GP:
    """Universal kriging: y = h(u)'b + f(u) + e; h = (1, u); f ~ GP(0, s2 * ARD-SE); e ~ N(0, n2); b flat prior."""

    def __init__(self, X, y, starts=4, seed=0, nug_min=None):
        self.X = np.asarray(X, float)
        self.ym, self.ys = float(np.mean(y)), float(np.std(y)) or 1.0
        self.y = (np.asarray(y, float) - self.ym) / self.ys
        self.H = np.hstack([np.ones((len(X), 1)), self.X])
        rng = np.random.default_rng(seed)
        from scipy.optimize import minimize
        best = None
        d = self.X.shape[1]
        for s in range(starts):
            th0 = np.r_[np.log(rng.uniform(0.3, 2.0, d)) if s else np.zeros(d), np.log(0.5), np.log(0.1)]
            if nug_min:
                th0[-1] = min(math.log(4.9), max(th0[-1], math.log(1.01 * nug_min / float(np.std(y)) ** 2)))
            bounds = [(math.log(0.05), math.log(50.0))] * d + [(math.log(1e-3), math.log(20.0)), (min(math.log(4.9), math.log(max(1e-6, nug_min / float(np.std(y)) ** 2))) if nug_min else math.log(1e-6),
                                                                                      math.log(5.0))]
            r = minimize(self._nll, th0, method="L-BFGS-B", bounds=bounds)
            if best is None or r.fun < best.fun:
                best = r
        self.theta = best.x
        self.nll = float(best.fun)
        self._cache()

    def _k(self, A, B, ell, s2):
        A, B = A / ell, B / ell
        d2 = np.maximum((A * A).sum(1)[:, None] + (B * B).sum(1)[None, :] - 2 * A @ B.T, 0.0)
        return s2 * np.exp(-0.5 * d2)

    def _parts(self, th):
        d = self.X.shape[1]
        ell, s2, n2 = np.exp(th[:d]), math.exp(th[d]), math.exp(th[d + 1])
        K = self._k(self.X, self.X, ell, s2) + (n2 + 1e-8) * np.eye(len(self.X))
        return ell, s2, n2, K

    def _nll(self, th):
        from scipy.linalg import cho_factor, cho_solve
        _, _, _, K = self._parts(th)
        try:
            c = cho_factor(K, lower=True)
        except np.linalg.LinAlgError:
            return 1e10
        Kiy, KiH = cho_solve(c, self.y), cho_solve(c, self.H)
        A = self.H.T @ KiH
        try:
            ca = cho_factor(A, lower=True)
        except np.linalg.LinAlgError:
            return 1e10
        b = cho_solve(ca, self.H.T @ Kiy)
        r = self.y - self.H @ b
        return float(0.5 * r @ cho_solve(c, r) + np.log(np.diag(c[0])).sum() + np.log(np.diag(ca[0])).sum())

    def _cache(self):
        from scipy.linalg import cho_factor, cho_solve
        self.ell, self.s2, self.n2, K = self._parts(self.theta)
        self.c = cho_factor(K, lower=True)
        KiH = cho_solve(self.c, self.H)
        self.A = self.H.T @ KiH
        self.ca = cho_factor(self.A, lower=True)
        self.b = cho_solve(self.ca, self.H.T @ cho_solve(self.c, self.y))
        self.alpha = cho_solve(self.c, self.y - self.H @ self.b)
        self.KiH = KiH

    def predict(self, Xs, var=False, chunk=20000):
        """Latent mean (and variance, without the nugget) on the original scale."""
        from scipy.linalg import cho_solve
        mus, vs = [], []
        for i in range(0, len(Xs), chunk):
            Z = np.asarray(Xs[i:i + chunk], float)
            ks = self._k(Z, self.X, self.ell, self.s2)
            Hs = np.hstack([np.ones((len(Z), 1)), Z])
            mus.append(Hs @ self.b + ks @ self.alpha)
            if var:
                Kik = cho_solve(self.c, ks.T)
                R = Hs.T - self.KiH.T @ ks.T
                v = self.s2 - np.einsum("ij,ji->i", ks, Kik) + np.einsum("ji,ji->i", R, cho_solve(self.ca, R))
                vs.append(np.maximum(v, 1e-12))
        mu = np.concatenate(mus) * self.ys + self.ym
        return (mu, np.concatenate(vs) * self.ys ** 2) if var else mu

    @property
    def nugget_var(self):
        return self.n2 * self.ys ** 2

    @property
    def nugget_share(self):
        return self.n2 / (self.n2 + self.s2)


def linear_baseline(X, y, Xv):
    H = np.hstack([np.ones((len(X), 1)), X])
    b = np.linalg.lstsq(H, y, rcond=None)[0]
    return np.hstack([np.ones((len(Xv), 1)), Xv]) @ b


# ------------------------------------------------------------------------------------------------ Sobol
def sobol(f, d, N=8192, seed=0, boot=200, pair_inputs=None, centre=True):
    """centre: subtract the mean of f over A and B first (Amendment 3). Saltelli's first-order and the closed
    second-order estimators are not shift-invariant; on an output whose mean is large against its spread they
    return negative or inflated S. Jansen's total is shift-invariant."""
    rng = np.random.default_rng(seed)
    A, B = rng.random((N, d)), rng.random((N, d))
    fA, fB = f(A), f(B)
    m0 = float(np.mean(np.r_[fA, fB])) if centre else 0.0
    f0 = f
    f = (lambda Z: f0(Z) - m0) if centre else f0
    fA, fB = fA - m0, fB - m0
    fAB = np.empty((d, N))
    for i in range(d):
        M = A.copy()
        M[:, i] = B[:, i]
        fAB[i] = f(M)
    V = np.var(np.r_[fA, fB])

    def est(idx):
        a, b_, ab = fA[idx], fB[idx], fAB[:, idx]
        v = np.var(np.r_[a, b_])
        S = (b_ * (ab - a)).mean(1) / v
        T = 0.5 * ((a - ab) ** 2).mean(1) / v
        return S, T
    S, T = est(np.arange(N))
    res = {"V": float(V), "S": S.tolist(), "T": T.tolist()}
    if boot:
        bs = [est(rng.integers(0, N, N)) for _ in range(boot)]
        Sb, Tb = np.array([b[0] for b in bs]), np.array([b[1] for b in bs])
        res["S_ci"] = np.quantile(Sb, [.05, .95], axis=0).T.tolist()
        res["T_ci"] = np.quantile(Tb, [.05, .95], axis=0).T.tolist()
    if pair_inputs:
        pairs = {}
        for x, i in enumerate(pair_inputs):
            for j in pair_inputs[x + 1:]:
                M = A.copy()
                M[:, [i, j]] = B[:, [i, j]]
                Sc = float((fB * (f(M) - fA)).mean() / V)
                pairs[f"{i},{j}"] = Sc - S[i] - S[j]
        res["S2"] = pairs
    return res


# ------------------------------------------------------------------------------------------------ floor
def planted(U):
    x = 2 * np.asarray(U) - 1
    return (1.0 * x[:, 0] + 0.8 * x[:, 1] + 0.6 * np.sin(np.pi * x[:, 2]) + 0.8 * (x[:, 3] ** 2 - 1 / 3)
            + 0.4 * x[:, 4] + 0.2 * x[:, 5] + 1.0 * x[:, 1] * x[:, 6])


def planted_truth():
    V = {0: 1 / 3, 1: 0.64 / 3, 2: 0.36 * 0.5, 3: 0.64 * 4 / 45, 4: 0.16 / 3, 5: 0.04 / 3}
    V16 = 1 / 9
    Vt = sum(V.values()) + V16
    S = np.zeros(D)
    for i, v in V.items():
        S[i] = v / Vt
    T = S.copy()
    T[1] += V16 / Vt
    T[6] += V16 / Vt
    return S, T, V16 / Vt, Vt


def floor_one(noise_frac, seed=7):
    P = points()
    Xd = np.array([P[f"d{i:03d}"] for i in range(N_DESIGN)])
    Xv = np.array([P[f"v{i:03d}"] for i in range(N_VALID)])
    S0, T0, S16, Vt = planted_truth()
    rng = np.random.default_rng(seed)
    sd = math.sqrt(Vt) * noise_frac
    yd = planted(Xd) + rng.normal(0, sd, N_DESIGN)
    yv = planted(Xv) + rng.normal(0, sd, N_VALID)
    gp = GP(Xd, yd)
    pv = gp.predict(Xv)
    rmse = float(np.sqrt(np.mean((pv - yv) ** 2)))
    S1 = sobol(gp.predict, D, N=8192, boot=50)
    gap = np.array(S1["T"]) - np.array(S1["S"])
    top = [int(i) for i in np.argsort(-gap)[:5]]
    so = sobol(gp.predict, D, N=8192, boot=0, pair_inputs=sorted(top))
    pairs = so["S2"]
    best_pair = max(pairs, key=pairs.get)
    S_hat, T_hat = np.array(S1["S"]), np.array(S1["T"])
    inert = list(range(7, D))
    # F4: history-matching plumbing on the planted function
    xs = rng.random(D)
    z = float(planted(xs[None])[0])
    sb = 0.1 * math.sqrt(Vt)
    U = rng.random((100000, D))
    truth_out = np.abs(planted(U) - z) / sb > 3
    mu, var = gp.predict(U, var=True)
    em_out = np.abs(mu - z) / np.sqrt(var + sb ** 2) > 3
    mu_s, var_s = gp.predict(xs[None], var=True)
    xs_out = bool(abs(mu_s[0] - z) / math.sqrt(var_s[0] + sb ** 2) > 3)
    p16 = pairs.get("1,6", float("nan"))
    res = {"noise_frac": noise_frac, "noise_share_of_variance": noise_frac ** 2 / (1 + noise_frac ** 2),
           "fitted_nugget_share": float(gp.nugget_share), "valid_rmse": rmse, "noise_sd": sd,
           "S_true": S0.tolist(), "T_true": T0.tolist(), "S_hat": S_hat.tolist(), "T_hat": T_hat.tolist(),
           "S_ci": S1["S_ci"], "T_ci": S1["T_ci"],
           "max_abs_err_S": float(np.max(np.abs(S_hat - S0))), "max_abs_err_T": float(np.max(np.abs(T_hat - T0))),
           "pair_inputs": top, "S2": pairs, "best_pair": best_pair, "S16_true": S16, "S16_hat": p16,
           "max_inert_T": float(np.max(T_hat[inert])),
           "hm": {"truth_ruled_out": float(truth_out.mean()), "emulator_ruled_out": float(em_out.mean()),
                  "x_star_ruled_out": xs_out}}
    res["F1"] = res["max_abs_err_S"] <= .05 and res["max_abs_err_T"] <= .05
    res["F2"] = best_pair == "1,6" and abs(p16 - S16) <= .05
    res["F3"] = res["max_inert_T"] <= .02
    res["hm"]["false_exclusion"] = float((em_out & ~truth_out).mean())
    res["F4_as_registered"] = (not xs_out) and abs(res["hm"]["truth_ruled_out"] - res["hm"]["emulator_ruled_out"]) <= .05
    res["F4"] = ((not xs_out) and res["hm"]["false_exclusion"] <= .01
                 and res["hm"]["emulator_ruled_out"] >= 0.5 * res["hm"]["truth_ruled_out"])  # Amendment 1
    res["pass"] = bool(res["F1"] and res["F2"] and res["F3"] and res["F4"])
    return res


def offset_check(offset=10.0, noise_frac=0.3, seed=7):
    """Amendment 3, decides nothing: the planted function plus a constant, indices with and without centring."""
    P = points()
    Xd = np.array([P[f"d{i:03d}"] for i in range(N_DESIGN)])
    S0, T0, _, Vt = planted_truth()
    rng = np.random.default_rng(seed)
    gp = GP(Xd, planted(Xd) + offset + rng.normal(0, math.sqrt(Vt) * noise_frac, N_DESIGN))
    out = {"offset": offset, "offset_over_sd": offset / math.sqrt(Vt)}
    for c in (False, True):
        r = sobol(gp.predict, D, boot=0, centre=c)
        out["centred" if c else "uncentred"] = {"max_abs_err_S": float(np.max(np.abs(np.array(r["S"]) - S0))),
                                                "max_abs_err_T": float(np.max(np.abs(np.array(r["T"]) - T0))),
                                                "min_S": float(min(r["S"]))}
    return out


def floor():
    res = {"rule": "docstring DETECTION FLOOR; pass decided at noise .3", "levels": [floor_one(0.3), floor_one(0.6)],
           "offset_check_amendment3": offset_check()}
    print("offset check:", res["offset_check_amendment3"])
    res["pass"] = res["levels"][0]["pass"]
    (OUT / "floor.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    for lv in res["levels"]:
        print(f"noise {lv['noise_frac']}: F1 {lv['F1']} (S err {lv['max_abs_err_S']:.3f}, T err {lv['max_abs_err_T']:.3f}) "
              f"F2 {lv['F2']} (best {lv['best_pair']}, S16 {lv['S16_hat']:.3f} vs {lv['S16_true']:.3f}) "
              f"F3 {lv['F3']} (inert T max {lv['max_inert_T']:.3f}) F4 {lv['F4']} {lv['hm']} rmse {lv['valid_rmse']:.3f}/{lv['noise_sd']:.3f}")
    print("FLOOR", "PASS" if res["pass"] else "FAIL")
    return res["pass"]


# ------------------------------------------------------------------------------------------------ report
def _fin(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def collect():
    """Per-run outputs (spent keys and E comparisons only) -> out/runs.json."""
    P = points()
    tuned, _ = target_rows()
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
        row = rows.setdefault(f"{pt}|{s}", {"point": pt, "seed": s, "u": P.get(pt), "y": {}, "seconds": {}})
        row["y"].update(r["stats"] if k == "pat" else r["E"])
        row["seconds"][k] = r["seconds"]
    rec = {"jobs": len(all_jobs()), "done": len(all_jobs()) - len(missing) - len(fails), "failed": fails,
           "missing": missing, "rows": list(rows.values())}
    (OUT / "runs.json").write_text(json.dumps(rec, default=float) + "\n")
    return rec


def screen_comparison():
    """Centre seed 0 of the copy against the screen's base seed-0 run (repository files, the screen's commit)."""
    sp = WM / "out" / "judgement-screen" / "runs"
    out = {}
    if not (sp / "pat" / "base-seed0.json").exists():
        return {"available": False}
    mine_p = json.loads(run_path("pat", "centre", 0).read_text())
    mine_e = json.loads(run_path("eva", "centre", 0).read_text())
    theirs = json.loads((sp / "pat" / "base-seed0.json").read_text())["stats"]
    keys = list(mine_p["stats"])
    same = [k for k in keys if mine_p["stats"][k] == theirs.get(k)]
    out["pat_identical"] = f"{len(same)}/{len(keys)}"
    out["pat_differ"] = sorted(set(keys) - set(same))
    te = json.loads((sp / "eva" / "base-seed0.json").read_text())["eval"]
    ev = {}
    for j, (design, world_name, arm, ref, o, g) in EVAL_KEYS.items():
        s = te[f"{design}|{world_name}"]
        x = s.get(f"{arm}|{o}|{g}", np.nan)
        ev[j] = float(x - s.get(f"{ref}|{o}|{g}", np.nan)) if ref else float(x)
    same_e = [j for j in EVAL_KEYS if mine_e["E"][j] == ev[j] or (np.isnan(ev[j]) and np.isnan(mine_e["E"][j]))]
    out["eva_identical"] = f"{len(same_e)}/{len(EVAL_KEYS)}"
    out["eva_differ"] = sorted(set(EVAL_KEYS) - set(same_e))
    out["available"] = True
    return out


def report():
    fl = json.loads((OUT / "floor.json").read_text())
    if not fl["pass"]:
        raise SystemExit("the floor did not pass: no real index is read")
    rec = collect()
    tuned, diag = target_rows()
    rows = rec["rows"]
    cen = [r for r in rows if r["point"] == "centre"]
    des = [r for r in rows if r["point"].startswith("d")]
    val = [r for r in rows if r["point"].startswith("v")]
    keys_all = sorted(tuned) + list(EVAL_KEYS)
    dropped, kept = {}, []
    for k in keys_all:
        cv = [r["y"].get(k) for r in cen]
        if len(cen) < len(CENTRE_SEEDS) or not all(_fin(v) for v in cv):
            dropped[k] = "not a finite scalar at every centre seed (not computed under this harness)" if k in tuned else "not finite at every centre seed"
            continue
        if np.std(cv) == 0:
            dropped[k] = "SD 0 over centre seeds"
            continue
        dv = [r["y"].get(k) for r in des if _fin(r["y"].get(k))]
        if len(dv) < 20 or np.std(dv) == 0:
            dropped[k] = "fewer than 20 finite design runs or SD 0 over the design"
            continue
        kept.append(k)
    S_true = None
    res_out = {}
    names = [n for n, _, _ in INPUTS]
    for k in kept:
        sig = float(np.std([r["y"][k] for r in cen], ddof=1))
        Xd = np.array([r["u"] for r in des if _fin(r["y"].get(k))])
        yd = np.array([r["y"][k] for r in des if _fin(r["y"].get(k))])
        Xv = np.array([r["u"] for r in val if _fin(r["y"].get(k))])
        yv = np.array([r["y"][k] for r in val if _fin(r["y"].get(k))])
        gp = GP(Xd, yd)
        mu, var = gp.predict(Xv, var=True)
        pv = var + gp.nugget_var
        rmse = float(np.sqrt(np.mean((mu - yv) ** 2)))
        r2 = float(1 - np.sum((mu - yv) ** 2) / np.sum((yv - yv.mean()) ** 2))
        lin = float(np.sqrt(np.mean((linear_baseline(Xd, yd, Xv) - yv) ** 2)))
        o = {"kind": "tuned target" if k in tuned else "evaluator comparison", "n_design": len(yd), "n_valid": len(yv),
             "sigma_seed": sig, "centre_mean": float(np.mean([r["y"][k] for r in cen])),
             "design_sd": float(np.std(yd, ddof=1)), "valid_rmse": rmse, "rmse_over_sigma_seed": rmse / sig,
             "valid_r2": r2, "linear_rmse": lin,
             "coverage95": float(np.mean(np.abs(mu - yv) <= 1.96 * np.sqrt(pv))),
             "z_sd": float(np.std((mu - yv) / np.sqrt(pv))),
             "nugget_sd": float(math.sqrt(gp.nugget_var)), "nugget_share": float(gp.nugget_share),
             "length_scales": dict(zip(names, map(float, gp.ell)))}
        gb = GP(Xd, yd, nug_min=(0.5 * sig) ** 2)  # Amendment 2: secondary emulator B, decides nothing
        mb, vb = gb.predict(Xv, var=True)
        pb = vb + gb.nugget_var
        rb = float(np.sqrt(np.mean((mb - yv) ** 2)))
        r2b = float(1 - np.sum((mb - yv) ** 2) / np.sum((yv - yv.mean()) ** 2))
        o["B"] = {"valid_rmse": rb, "rmse_over_sigma_seed": rb / sig, "valid_r2": r2b,
                  "coverage95": float(np.mean(np.abs(mb - yv) <= 1.96 * np.sqrt(pb))),
                  "z_sd": float(np.std((mb - yv) / np.sqrt(pb))), "nugget_share": float(gb.nugget_share),
                  "emulated": bool(rb < sig and r2b >= 0.5)}
        o["trivial"] = o["design_sd"] < sig
        o["emulated"] = bool(rmse < sig and r2 >= 0.5)
        o["outside_floor"] = o["nugget_share"] > max(lv["noise_share_of_variance"] for lv in fl["levels"])
        if o["emulated"]:
            s1 = sobol(gp.predict, D)
            o["sobol"] = {"S": dict(zip(names, s1["S"])), "T": dict(zip(names, s1["T"])),
                          "S_ci": dict(zip(names, s1["S_ci"])), "T_ci": dict(zip(names, s1["T_ci"])),
                          "V": s1["V"], "interaction_share": float(1 - sum(s1["S"]))}
            if o["sobol"]["interaction_share"] > 0.10:
                gap = np.array(s1["T"]) - np.array(s1["S"])
                top = sorted(int(i) for i in np.argsort(-gap)[:5])
                s2 = sobol(gp.predict, D, boot=0, pair_inputs=top)["S2"]
                o["sobol"]["S2"] = {f"{names[int(a)]}x{names[int(b)]}": v for a, b, v in
                                    ((*p.split(","), v) for p, v in sorted(s2.items(), key=lambda kv: -kv[1]))}
        o["_gp"] = gp
        res_out[k] = o
        print(f"{k:32s} rmse/sig {rmse / sig:5.2f} r2 {r2:5.2f} lin/sig {lin / sig:5.2f} cov {o['coverage95']:.2f} "
              f"nug {o['nugget_share']:.2f} | B rmse/sig {o['B']['rmse_over_sigma_seed']:5.2f} r2 {o['B']['valid_r2']:5.2f} cov {o['B']['coverage95']:.2f} {'EMULATED' if o['emulated'] else ''}{' trivial' if o['trivial'] else ''}", flush=True)

    # (a) against the screen
    scr = json.loads((WM / "out" / "judgement-screen" / "screen.json").read_text())
    srank = {r["name"]: r for r in scr["ranking"]}

    def absolute(subset):
        A = {}
        for n in names:
            vals = [math.sqrt(max(o["sobol"]["T"][n], 0) * o["sobol"]["V"]) / o["sigma_seed"]
                    for k, o in res_out.items() if o["emulated"] and k in subset]
            A[n] = max(vals) if vals else float("nan")
        return A
    from scipy.stats import spearmanr
    A_all = absolute(set(res_out))
    A_E = absolute(set(EVAL_KEYS))
    comp = {"A_all": A_all, "A_E": A_E,
            "screen_I": {n: srank[n]["I"] for n in names}, "screen_E": {n: srank[n]["E"] for n in names},
            "rank_emulator_all": sorted(names, key=lambda n: -np.nan_to_num(A_all[n], nan=-1)),
            "rank_screen_I": sorted(names, key=lambda n: -srank[n]["I"])}
    ok = [n for n in names if np.isfinite(A_all[n])]
    if len(ok) > 2:
        comp["spearman_all_vs_I"] = float(spearmanr([A_all[n] for n in ok], [srank[n]["I"] for n in ok])[0])
    ok = [n for n in names if np.isfinite(A_E[n])]
    if len(ok) > 2:
        comp["spearman_E_vs_screenE"] = float(spearmanr([A_E[n] for n in ok], [srank[n]["E"] for n in ok])[0])

    # (b) history-matching plumbing
    rng = np.random.default_rng(11)
    U = rng.random((100000, D))
    hk = [k for k in res_out if k in tuned]
    Ik, Icen = {}, {}
    for k in hk:
        o, (lo, hi) = res_out[k], tuned[k]
        z, sb = (lo + hi) / 2, (hi - lo) / 4
        mu, var = o["_gp"].predict(U, var=True)
        Ik[k] = np.abs(mu - z) / np.sqrt(var + o["sigma_seed"] ** 2 + sb ** 2)
        mc, vc = o["_gp"].predict(np.full((1, D), 0.5), var=True)
        Icen[k] = float(abs(mc[0] - z) / math.sqrt(vc[0] + o["sigma_seed"] ** 2 + sb ** 2))

    def hm(keys):
        if not keys:
            return None
        M = np.vstack([Ik[k] for k in keys])
        srt = np.sort(M, axis=0)
        out_max = srt[-1] > 3
        out_2nd = (srt[-2] > 3) if len(keys) > 1 else out_max
        keep = ~out_max
        drivers = {}
        for i, n in enumerate(names):
            b = np.minimum((U[:, i] * 10).astype(int), 9)
            fr = [float(keep[b == j].mean()) for j in range(10)]
            drivers[n] = {"nroy_by_decile": fr, "spread": max(fr) - min(fr)}
        return {"keys": keys, "ruled_out_max": float(out_max.mean()), "ruled_out_second": float(out_2nd.mean()),
                "nroy_share": float(keep.mean()),
                "drivers": dict(sorted(drivers.items(), key=lambda kv: -kv[1]["spread"]))}
    per_key = {k: {"band": tuned[k], "share_I_gt_3": float((Ik[k] > 3).mean()), "I_at_default": Icen[k],
                   "emulated": res_out[k]["emulated"],
                   "top_input": (max(res_out[k]["sobol"]["T"], key=res_out[k]["sobol"]["T"].get)
                                 if res_out[k]["emulated"] else None)} for k in hk}
    unreach = [k for k in hk if per_key[k]["share_I_gt_3"] >= 0.999]
    HM = {"label": "PROCESS, NOT A CALIBRATION: bands of spent (tuned) rows; sigma_band = half-width / 2",
          "per_key": per_key, "all": hm(hk), "unreachable_in_box": unreach,
          "without_unreachable": hm([k for k in hk if k not in unreach])}

    for o in res_out.values():
        o.pop("_gp")
    em = [k for k, o in res_out.items() if o["emulated"]]
    jobs_ok = rec["done"] / rec["jobs"]
    hashes_ok = True
    try:
        check_hashes()
    except SystemExit:
        hashes_ok = False
    verdict = {"floor_pass": fl["pass"], "jobs_completed_share": jobs_ok, "hashes_unchanged": hashes_ok,
               "outputs_kept": len(res_out), "outputs_emulated": len(em),
               "outputs_emulated_B_secondary": sum(o["B"]["emulated"] for o in res_out.values()), "emulated_share": len(em) / max(len(res_out), 1)}
    verdict["pipeline_works"] = bool(fl["pass"] and jobs_ok >= .95 and hashes_ok and verdict["emulated_share"] >= .5)
    full = {"design": "emulator.py docstring", "freeze": json.loads((OUT / "freeze.json").read_text()),
            "copy_vs_screen_seed0": screen_comparison(), "verdict": verdict,
            "excluded": {"dropped_outputs": dropped, "diagnostic_rows_excluded_status_unclear": diag},
            "runs": {k: rec[k] for k in ("jobs", "done", "failed", "missing")},
            "seconds": {kk: float(np.median([r["seconds"][kk] for r in rows if kk in r["seconds"]])) for kk in ("pat", "eva")},
            "outputs": res_out, "screen_comparison": comp, "history_matching": HM}
    (OUT / "emulator.json").write_text(json.dumps(full, indent=1, default=float) + "\n")
    print(json.dumps(verdict, indent=1))
    print("emulator rank:", comp["rank_emulator_all"])
    print("screen rank:  ", comp["rank_screen_I"])
    print({k: v for k, v in comp.items() if k.startswith("spearman")})
    print("HM:", {k: (v if not isinstance(v, dict) else {kk: vv for kk, vv in v.items() if kk != "drivers"}) for k, v in HM.items() if k != "per_key"})


def conflict():
    """Amendment 4: target conflict map from the tuned outputs' emulators (exploratory, decides nothing)."""
    from itertools import combinations
    from scipy.optimize import minimize
    em = json.loads((OUT / "emulator.json").read_text())
    rows = json.loads((OUT / "runs.json").read_text())["rows"]
    tuned, _ = target_rows()
    names = [n for n, _, _ in INPUTS]
    des = [r for r in rows if r["point"].startswith("d")]
    keys = [k for k in em["outputs"] if k in tuned]
    rng = np.random.default_rng(11)
    U = rng.random((100000, D))
    gps, I, MU, Z, SD, ok, check = {}, {}, {}, {}, {}, {}, {}
    for k in keys:
        o = em["outputs"][k]
        Xd = np.array([r["u"] for r in des if _fin(r["y"].get(k))])
        yd = np.array([r["y"][k] for r in des if _fin(r["y"].get(k))])
        gp = GP(Xd, yd)
        lo, hi = tuned[k]
        Z[k], sb = (lo + hi) / 2, (hi - lo) / 4
        mu, var = gp.predict(U, var=True)
        I[k] = np.abs(mu - Z[k]) / np.sqrt(var + o["sigma_seed"] ** 2 + sb ** 2)
        MU[k] = mu
        gps[k], SD[k] = gp, (o["sigma_seed"], sb)
        ok[k] = I[k] <= 3
        mc, vc = gp.predict(np.full((1, D), 0.5), var=True)
        icen = float(abs(mc[0] - Z[k]) / math.sqrt(vc[0] + o["sigma_seed"] ** 2 + sb ** 2))
        check[k] = (icen, em["history_matching"]["per_key"][k]["I_at_default"])
    refit_ok = all(abs(a - b) < 1e-6 for a, b in check.values())
    fam = lambda k: k.startswith(("V8E", "V8F")) or k == "P2_self_concept"
    info = {k: {"band": tuned[k], "I_at_default": check[k][1], "own_share": float(ok[k].mean()),
                "switch_family": fam(k), "emulated": em["outputs"][k]["emulated"],
                "trivial": em["outputs"][k]["trivial"]} for k in keys}
    primary = [k for k in keys if info[k]["I_at_default"] <= 3]
    secondary = [k for k in keys if k not in primary]

    def drivers(a, b):
        out = []
        for i, n in enumerate(names):
            ra = np.quantile(U[ok[a], i], [.05, .95]) if ok[a].sum() > 20 else [np.nan, np.nan]
            rb = np.quantile(U[ok[b], i], [.05, .95]) if ok[b].sum() > 20 else [np.nan, np.nan]
            ov = max(0.0, min(ra[1], rb[1]) - max(ra[0], rb[0])) / max(1e-9, min(ra[1] - ra[0], rb[1] - rb[0]))
            pa, pb = float(U[ok[a], i].mean() - .5), float(U[ok[b], i].mean() - .5)
            out.append({"input": n, "range_a": [float(x) for x in ra], "range_b": [float(x) for x in rb],
                        "overlap": float(ov), "push_a": pa, "push_b": pb, "push_gap": abs(pa - pb)})
        return sorted(out, key=lambda d: -d["push_gap"])[:5]

    def pairs(ks, among):
        res = []
        for a, b in combinations(ks, 2):
            if among == "touching_secondary" and a in primary and b in primary:
                continue
            pa, pb = ok[a].mean(), ok[b].mean()
            pj = float((ok[a] & ok[b]).mean())
            flag = bool(pa >= .01 and pb >= .01 and (pj < .001 or pj < .1 * pa * pb))
            r = {"a": a, "b": b, "p_a": float(pa), "p_b": float(pb), "joint": pj,
                 "joint_over_product": float(pj / (pa * pb)) if pa * pb > 0 else None, "conflict": flag}
            if flag:
                r["drivers"] = drivers(a, b)
            res.append(r)
        return res
    P1 = pairs(primary, "primary")
    P2 = pairs(keys, "touching_secondary")

    unreach = []
    for k in keys:
        if (~ok[k]).mean() < .999:
            continue
        gp, (sig, sb) = gps[k], SD[k]

        def Ik(u):
            m, v = gp.predict(np.clip(u, 0, 1)[None], var=True)
            return float(abs(m[0] - Z[k]) / math.sqrt(v[0] + sig ** 2 + sb ** 2))
        u0 = U[int(np.argmin(I[k]))]
        r = minimize(Ik, u0, method="L-BFGS-B", bounds=[(0, 1)] * D)
        u = np.clip(r.x, 0, 1)
        m = float(gp.predict(u[None])[0])
        i0 = Ik(u)
        pinned = []
        for i in range(D):
            if u[i] <= .01 or u[i] >= .99:
                uc = u.copy()
                uc[i] = .5
                gain = Ik(uc) - i0
                pinned.append({"input": names[i], "at": "upper" if u[i] >= .99 else "lower", "I_gain_if_centred": gain,
                               "binding": bool(gain >= .25)})
        pinned.sort(key=lambda d: -d["I_gain_if_centred"])
        unreach.append({"key": k, "switch_family": fam(k), "band": tuned[k], "z": Z[k],
                        "share_box_mu_above_z": float((MU[k] > Z[k]).mean()),
                        "misses": "too high" if (MU[k] > Z[k]).mean() > .5 else "too low",
                        "min_I": float(min(r.fun, I[k].min())), "mu_at_nearest": m,
                        "min_I_box_sample": float(I[k].min()),
                        "mean_only_I_at_nearest": float(abs(m - Z[k]) / math.sqrt(sig ** 2 + sb ** 2)),
                        "binding": [d["input"] + "@" + d["at"] for d in pinned if d["binding"]], "nearest_u": u.tolist(),
                        "nearest_values": to_values(u), "pinned": pinned,
                        "reading": ("configuration mismatch first (switch-dependent row, bug 6), structural question second"
                                    if fam(k) else "not a switch-family row: range or structure")})

    groups = []
    cand = [k for k in primary if ok[k].mean() >= .01]
    pj = {frozenset(c): (ok[c[0]] & ok[c[1]]).mean() for c in combinations(cand, 2)}
    tri = {}
    for c in combinations(cand, 3):
        j = float((ok[c[0]] & ok[c[1]] & ok[c[2]]).mean())
        tri[frozenset(c)] = j
        if j < 1e-4 and all(pj[frozenset(p)] >= .001 for p in combinations(c, 2)):
            groups.append({"keys": list(c), "joint": j})
    for c in combinations(cand, 4):
        j = float((ok[c[0]] & ok[c[1]] & ok[c[2]] & ok[c[3]]).mean())
        if j < 1e-4 and all(pj[frozenset(p)] >= .001 for p in combinations(c, 2)) and all(tri[frozenset(t)] >= .001 for t in combinations(c, 3)):
            groups.append({"keys": list(c), "joint": j})
    res = {"label": "exploratory, decides nothing, added at the maintainer's request after the first report (Amendment 4)",
           "caveat": "a conflict is a pointer for where to look, not a diagnosis: spent targets, a frozen copy with known "
                     "bugs, 20 of 149 constants varied over the screen's ranges",
           "refit_reproduces_report": refit_ok, "mc_points": len(U),
           "primary_keys": primary, "secondary_keys": secondary,
           "secondary_label": "likely configuration mismatch (bug 6), not evidence about the model",
           "targets": info,
           "joint_all_primary": float(np.all([ok[k] for k in primary], axis=0).mean()),
           "joint_all_with_own_share_ge_01": float(np.all([ok[k] for k in keys if ok[k].mean() >= .01], axis=0).mean()),
           "pairs_primary": P1, "pairs_touching_secondary": P2, "unreachable": unreach, "groups_primary": groups}
    (OUT / "conflict-map.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print("refit reproduces:", refit_ok, "| joint share, all primary:", res["joint_all_primary"],
          "| all keys with own share >= .01:", res["joint_all_with_own_share_ge_01"])
    for k in primary:
        print(f"  P {k:30s} own {info[k]['own_share']:.3f} I0 {info[k]['I_at_default']:.1f} fam {info[k]['switch_family']} em {info[k]['emulated']} triv {info[k]['trivial']}")
    for k in secondary:
        print(f"  S {k:30s} own {info[k]['own_share']:.3f} I0 {info[k]['I_at_default']:.1f} fam {info[k]['switch_family']} em {info[k]['emulated']}")
    for tag, P in (("primary", P1), ("secondary", P2)):
        for r in P:
            if r["conflict"]:
                print(f"CONFLICT {tag}: {r['a']} x {r['b']} p {r['p_a']:.3f} {r['p_b']:.3f} joint {r['joint']:.4f}",
                      [(d["input"], round(d["push_a"], 2), round(d["push_b"], 2), round(d["overlap"], 2)) for d in r["drivers"][:3]])
    for u in unreach:
        print(f"UNREACH {u['key']} fam {u['switch_family']} {u['misses']} minI {u['min_I']:.1f} (sample {u['min_I_box_sample']:.1f}, mean-only {u['mean_only_I_at_nearest']:.1f}) mu {u['mu_at_nearest']:.3f} z {u['z']:.3f} band {u['band']} binding {[(d['input'], d['at'], round(d['I_gain_if_centred'], 2)) for d in u['pinned'] if d['binding']]} pinned {len(u['pinned'])}")
    print("groups:", groups)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if cmd == "freeze":
        freeze()
    elif cmd == "trace":
        sys.exit(0 if trace() else 1)
    elif cmd == "plan":
        plan()
    elif cmd == "floor":
        sys.exit(0 if floor() else 1)
    elif cmd == "run":
        run(int(os.environ.get("WORKERS", "3")))
    elif cmd == "job":
        job(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "report":
        report()
    elif cmd == "conflict":
        conflict()
