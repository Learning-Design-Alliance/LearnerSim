"""
Grey-box removal batch (item 3). One registered batch, written with its
rule and priors (out/ledger/prior-greybox-removal.json) before any run.

keeps each simulator term the grey-box study (a separate study, S3) found NOT JUSTIFIED and gives it a
rival whose test is the term's removal. This batch runs those removals: full model (world defaults, the flight-1 harness
flags, which change no learner), full size (N 1,500), spent seeds 0-4, against a base re-run on the same seeds.

Arms (switches set from outside world.py through world.apply_overrides, the OVERRIDE names world.py already reads):
  base            no change
  r_intrinsic0    R_INTRINSIC 0: the general level does not grow on its own (school_day's R_INTRINSIC theta (1 - theta/L))
  rate_common1    RATE_COMMON 1: rate() returns its population mean for every learner (removes RATE_B, RATE_V spread)
  item_memory0    MEM_FAST 0, MEM_DUR 0: the item-memory null of mechanisms.yaml (item-memory certainty.null_model);
                  answers no longer read the fast trace or the FSRS stability (stability is still written; patterns.py's
                  P9 testing harness keeps its own copy of the formula, so P9 is not a removal there: P9 is diagnostic)
  drift_sd0       DRIFT_SD 0: NOT RUN. The rate drift enters world.py only when the RIVAL environment variable contains
                  "C" (build(): w.drift; school_day(): the AR update); no base job sets RIVAL, and v7a's rival C was
                  never adopted (PREREGISTRATION v7a; README v7a-v7a2). The drift is not in the current base, so there is
                  no term to remove. The quick effect check (--effect) runs it once (seed 0, N 500), to show the world is unchanged.
v7p5 item memory (the persistent recall state, STATUS "Not adopted") is not in world.py and is not what item_memory0
removes; item_memory0 removes the in-world item memory (fast trace + stability) that S3's M2 verdict bears on.

The rule (registration, before any run). A term is SURPLUS when its arm keeps every held-out, graded target the base
carries within band under the standing harm rule:
  - the deciding set D: every targets.yaml row with role held-out whose evidence grade counts it as a real test
    (target_grades.counts_as_test, graded scoring), under flight 1's staged overlay (score_flight1: the last
    registration's targets, bands and registry), not in targets.STAT_IN_DOUBT, with a band, that this batch's base
    carries: in band on >= 3 of 5 seeds (score.CARRIED_MIN) and pooled mean in band;
  - a row in D is harmed by an arm when (edge rule, score.gate_rule) the arm's paired shift toward a finite
    edge exceeds GATE_K 1.5 SDs and its pooled mean ends within GATE_NEAR_SD 1 reference SD of that edge or past it,
    or (margin and count) the arm's pooled mean leaves the band or the arm is in band on <= 2 of 5 seeds (COUNT_MAX).
    Reference SD: the f1 harm reference's SD where it holds the row, else this batch's base between-seed SD (ddof 1);
    SD for the shift: max(reference SD, paired-difference SD), as gate_rule;
  - SURPLUS: no row in D harmed. NOT SURPLUS: at least one harmed. NOT RUN: the arm's switch has no term to remove
    in the base, or it cannot be set without editing world.py.
Stops (brief): the batch stops and reports, with no arm read, if this batch's base does not carry a row the base-f1 runs
carried in D (the base itself fails), or if a run arm's switch leaves the world unchanged on the quick check.
Report-only, never deciding (registered here so they are not chosen after the outcome):
  (a) the wide set W: every held-out row with a band the base carries, whatever its grade, under the same row rule;
  (b) the standing gated harm table (score.judge mode "gated", harm-reference-f1.json) on every carried pattern, with
      the no-veto set marked, as flight 1 read it;
  (c) the base re-run against the 5 Nov base-f1 runs (same seeds, same switches): identical or not.
Caveat registered with the rule: D is thin. On the base-f1 runs it holds two rows of one harness (iAFM C1, C2), both far
from their edges; so SURPLUS here means that no held-out graded test can see the term, not that the term does nothing.

Outputs: runs in $GREYBOX_SCRATCH/out (patterns-v7k-ee-gbx-<arm>-seed<s>.json; never in this folder's out/), the
aggregate out/greybox-removal-2026-11-10.json, the note out/audit/greybox-removal-2026-11-10.md. Reads no corpus.

    GREYBOX_SCRATCH=<dir> python3 greybox_removal.py --run <arm> <seed> [--n N]   # one run (OMP_NUM_THREADS=1, nice 19)
    GREYBOX_SCRATCH=<dir> python3 greybox_removal.py --effect                       # did each switch change the world?
    GREYBOX_SCRATCH=<dir> python3 greybox_removal.py --score                        # the registered verdicts
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEEDS = [0, 1, 2, 3, 4]  # spent (score.IL1_SPENT_SEEDS); never a counted seed
H = ("patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1,patterns.HARNESS_P8REL=1,"
     "patterns.HARNESS_IAFM=1,patterns.HARNESS_OCCRT=1")  # flight 1's base harness flags (a working note not in this repository); no learner
ARMS = {"base": "", "r_intrinsic0": "R_INTRINSIC=0.0", "rate_common1": "RATE_COMMON=1",
        "item_memory0": "MEM_FAST=0.0,MEM_DUR=0.0", "drift_sd0": "DRIFT_SD=0.0"}
RUN_ARMS = ["r_intrinsic0", "rate_common1", "item_memory0"]
NOT_RUN = {"drift_sd0": "the rate drift is not in the current base: world.py draws and updates w.drift only when the RIVAL "
                        "environment variable contains 'C' (build, school_day); no base job sets RIVAL and v7a's rival C was "
                        "never adopted, so DRIFT_SD 0 removes nothing"}
LABEL = {"r_intrinsic0": "R_INTRINSIC", "rate_common1": "RATE_COMMON", "drift_sd0": "DRIFT_SD", "item_memory0": "ITEM_MEMORY"}
WATCH = {"r_intrinsic0": ["R_INTRINSIC"], "rate_common1": ["RATE_COMMON"], "item_memory0": ["MEM_FAST", "MEM_DUR"],
         "drift_sd0": ["DRIFT_SD", "RIVAL"], "base": ["R_INTRINSIC", "RATE_COMMON", "MEM_FAST", "MEM_DUR", "DRIFT_SD", "RIVAL"]}
AGG = HERE / "out" / "greybox-removal-2026-11-10.json"


def scratch() -> Path:
    p = os.environ.get("GREYBOX_SCRATCH")
    if not p:
        raise SystemExit("set GREYBOX_SCRATCH to the scratch directory for run outputs (never this folder's out/)")
    d = Path(p) / "out"
    d.mkdir(parents=True, exist_ok=True)
    return d


def tag(arm, n=None):
    return f"gbx-{arm}" + (f"-n{n}" if n else "")


def run(arm, seed, n=None):
    if arm not in ARMS:
        raise SystemExit(f"unknown arm {arm}")
    out = scratch()
    ov = ",".join(x for x in ([f"N_LEARNERS={n}"] if n else []) + [ARMS[arm], H] if x)
    os.environ["OVERRIDE"] = ov  # read by world.apply_overrides and patterns at import
    os.environ["TAG"] = tag(arm, n)
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    sys.path.insert(0, str(HERE))
    import world as W  # noqa: E402
    import patterns as P  # noqa: E402
    rec = {k: getattr(W, k) for k in WATCH[arm]}
    rec.update({"N_LEARNERS": W.N_LEARNERS, "arm": arm, "seed": seed})
    (out / f"switches-{tag(arm, n)}-seed{seed}.json").write_text(json.dumps(rec, indent=1) + "\n")
    print("switches read by world:", json.dumps(rec))
    P.__file__ = str(out.parent / "patterns.py")  # patterns.main writes Path(__file__).with_name("out")/...: scratch
    sys.argv = ["patterns.py", "--seed", str(seed)]
    P.main()


def path(tg, s):
    return scratch() / f"patterns-v7k-ee-{tg}-seed{s}.json"


def effect(n=500, seed=0):  # N >= 400: p5_p6_rich samples 400 learners
    """Quick check (seed 0, N n): each arm's run against the base's at the same N. Changed = any statistic differs."""
    b = json.loads(path(tag("base", n), seed).read_text())["stats"]
    res = {}
    for arm in RUN_ARMS + list(NOT_RUN):
        p = path(tag(arm, n), seed)
        if not p.exists():
            res[arm] = None
            continue
        a = json.loads(p.read_text())["stats"]
        diff = [k for k in b if k in a and isinstance(b[k], (int, float)) and a[k] != b[k]]
        res[arm] = {"stats_compared": len(b), "stats_changed": len(diff)}
    print(json.dumps(res, indent=1))
    return res


def score():
    import numpy as np
    import consolidate as C
    import score_flight1 as F  # the last registration's overlay: staged bands, registry, harm reference (f1)
    C.out_path = lambda tg, s: path(tg, s)  # after F's import (its harm reference reads out/); score.stats reads it
    import score as SC
    import target_grades as TG
    import target_registry as TR
    import targets as T
    ref = SC.load_harm_reference(F.HARM_REF)
    ents = TR.entries(TR.load())
    cur = dict(T.current())
    cur.update({k: tuple(v) for k, v in T.STAGED_HELDOUT_1.items()})
    cur["P8_pre_post_dis"] = F.P8_BLIND_BAND
    base = SC.load(tag("base"), SEEDS)
    arms = {a: SC.load(tag(a), SEEDS) for a in RUN_ARMS}
    ref_sd = {k: st["sd"] for p in ref["patterns"].values() for k, st in (p.get("stats") or {}).items()}

    def vals(run, k):
        v = [run[s][0].get(k) for s in SEEDS]
        return None if any(x is None for x in v) else np.array(v, float)

    def carried_row(k):
        b, band = vals(base, k), cur.get(k)
        if b is None or band is None:
            return False
        lo, hi = band
        return int(((lo <= b) & (b <= hi)).sum()) >= SC.CARRIED_MIN and lo <= b.mean() <= hi

    held = sorted(k for k, e in ents.items() if e.get("role") == "held-out" and k not in T.STAT_IN_DOUBT and k in cur)
    D = [k for k in held if TG.counts_as_test(ents[k]) and carried_row(k)]
    W_ = [k for k in held if carried_row(k)]

    def judge_row(k, arm):
        b, c, band = vals(base, k), vals(arms[arm], k), cur[k]
        sd_ref = ref_sd.get(k, float(b.std(ddof=1)))
        gates = SC.gate_rule(b, c, band, sd_ref)
        lo, hi = band
        n_in = int(((lo <= c) & (c <= hi)).sum())
        out_band = not (lo <= c.mean() <= hi)
        fired = [g for g in gates if g[3]]
        d = c - b
        se = float(d.std(ddof=1) / np.sqrt(len(d)))
        return {"key": k, "band": [lo, hi], "base_mean": float(b.mean()), "base_sd": float(b.std(ddof=1)),
                "arm_mean": float(c.mean()), "arm_sd": float(c.std(ddof=1)), "shift": float(d.mean()), "shift_se": se,
                "shift_ci95": [float(d.mean() - 2.776 * se), float(d.mean() + 2.776 * se)], "ref_sd": float(sd_ref),
                "ref_sd_from": "harm-reference-f1" if k in ref_sd else "this base (ddof 1)",
                "arm_in_band": f"{n_in}/{len(SEEDS)}",
                "gates": [{"edge": g[0], "shift_sd": g[1], "distance_sd": g[2], "fires": g[3]} for g in gates],
                "harmed": bool(fired or out_band or n_in <= SC.COUNT_MAX),
                "why": "+".join(w for w, f in (("edge", bool(fired)), ("out of band", out_band),
                                               ("count", n_in <= SC.COUNT_MAX)) if f)}

    # base re-run against base-f1 (report-only (c))
    same = {}
    for s in SEEDS:
        p_old = HERE / "out" / f"patterns-v7k-ee-base-f1-seed{s}.json"
        if p_old.exists():
            o, n_ = json.loads(p_old.read_text())["stats"], base[s][0]
            same[s] = sum(1 for k in o if k in n_ and o[k] != n_[k])
    out = {"date": "2026-11-10", "registration": "greybox_removal.py docstring; out/ledger/prior-greybox-removal.json",
           "seeds": SEEDS, "harness_flags": H, "deciding_set": D, "wide_set": W_,
           "base_vs_base_f1_stats_differing": same, "arms": {}, "not_run": NOT_RUN}
    nv = SC.no_veto_set(True)
    for arm in RUN_ARMS:
        rows = [judge_row(k, arm) for k in D]
        wide = [judge_row(k, arm) for k in W_]
        gated = SC.judge(base, arms[arm], sorted(base[SEEDS[0]][1]), SEEDS, mode="gated", ref=ref)
        g_harm = sorted(p for p, r in gated.items() if r["carried"] and r["harmed"])
        verdict = "NOT SURPLUS" if any(r["harmed"] for r in rows) else "SURPLUS"
        out["arms"][arm] = {"overrides": ARMS[arm], "verdict": verdict, "deciding": rows,
                            "wide_harmed": [r for r in wide if r["harmed"]], "wide": wide,
                            "gated_harm_all_carried": g_harm, "gated_harm_vetoing": [p for p in g_harm if p not in nv]}
    order = ["r_intrinsic0", "rate_common1", "drift_sd0", "item_memory0"]
    out["batch"] = "REMOVAL BATCH: " + ", ".join(
        f"{LABEL[a]}={out['arms'][a]['verdict'] if a in out['arms'] else 'NOT RUN'}" for a in order)
    if not D:
        out["batch"] += " (deciding set empty: no verdict readable)"
    AGG.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({a: {"verdict": v["verdict"], "deciding": [(r["key"], round(r["base_mean"], 4), round(r["arm_mean"], 4), r["why"]) for r in v["deciding"]],
                          "wide_harmed": [(r["key"], round(r["base_mean"], 4), round(r["arm_mean"], 4), r["why"]) for r in v["wide_harmed"]],
                          "gated_vetoing": v["gated_harm_vetoing"], "gated_all": v["gated_harm_all_carried"]}
                      for a, v in out["arms"].items()}, indent=1))
    print("deciding set:", D)
    print("base vs base-f1 (stats differing per seed):", same)
    print(out["batch"])
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--run"]:
        run(a[1], int(a[2]), int(a[a.index("--n") + 1]) if "--n" in a else None)
    elif a[:1] == ["--effect"]:
        effect()
    elif a[:1] == ["--score"]:
        score()
    else:
        print(__doc__)
