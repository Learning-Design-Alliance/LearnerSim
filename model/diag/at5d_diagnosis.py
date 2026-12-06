#!/usr/bin/env python3
"""AT5_d near miss on the release base: diagnosis only; no setting, band or check changes.

AT5_d is the growth-mindset branch effect: at day 200 a branch of the world gives half of each class +1 SD of latent
mindset (patterns.at5_mindset), runs to the end of the school year, and reads the standardised maths post-test
difference treated minus control. Band [[sealed], [sealed]] (model/targets.py; a floor, "AT5_d >= [sealed]", report-only
pattern AT5; the Sisk 2018 MA2 band [.02, .14] is staged, not applied).

Context: the fast tier reports AT5_d as a near miss ([sealed], [sealed] seed SDs). Question: is the base's mean below [sealed], or is seed 0 (-0.0221) within noise of the edge?
Design: R5 off = the fast tier's own run (R5_OFF over the release base; values read from checks/fast-targets-sd.json,
16 spent seeds 0-16 except 12, N 500; seed 0 re-run here as a reproduction check). R5 on = the release base as it is
(no R5_OFF), the same 16 seeds, run here. Spent seeds only. Paired by seed. Nothing is tuned.
Verdict strings, written before the run: SEED NOISE if the R5-off mean's 95% interval (mean +- 1.96 SE) contains -0.02;
REAL BASE MISS if it lies wholly below; R5-ON the same rule on the R5-on mean (the fast tier reads R5 off; the release
base has R5 on).
Run: python3 model/diag/at5d_diagnosis.py [--run]   (--run launches the R5-on runs; else aggregates)
"""
import json, math, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "model"
OUT = MODEL / "diag" / "out" / "at5d-diagnosis"
SEEDS = [s for s in range(0, 17) if s != 12]
sys.path.insert(0, str(ROOT / "checks"))
import fast_tier as FT  # R5_OFF, PORTABLE, N


def run(tag, extra, seed):
    env = dict(os.environ, OMP_NUM_THREADS=1, TAG=f"at5d-{tag}", **FT.PORTABLE,
               OVERRIDE=",".join([f"N_LEARNERS={FT.N}"] + extra))
    env["OMP_NUM_THREADS"] = "1"
    out = MODEL / "out" / f"patterns-v7k-ee-at5d-{tag}-seed{seed}.json"
    out.unlink(missing_ok=True)
    subprocess.run([sys.executable, "patterns.py", "--seed", str(seed)], cwd=MODEL, env=env, capture_output=True, check=True)
    r = FT.flat(json.loads(out.read_text()))
    out.unlink()
    return {k: r[k] for k in ("AT5_d", "AT5_bottom", "AT5_top")}


def stats(v):
    n = len(v); m = sum(v) / n
    sd = (sum((x - m) ** 2 for x in v) / (n - 1)) ** .5
    return {"n": n, "mean": m, "sd": sd, "se": sd / n ** .5, "lo95": m - 1.96 * sd / n ** .5, "hi95": m + 1.96 * sd / n ** .5,
            "below_-0.02": sum(x < -0.02 for x in v)}


if __name__ == "__main__":
    cache = OUT / "runs.json"
    if "--run" in sys.argv:
        jobs = [("on", [], s) for s in SEEDS] + [("off", FT.R5_OFF, 0)]
        with ThreadPoolExecutor(4) as ex:
            res = list(ex.map(lambda j: run(*j), jobs))
        cache.write_text(json.dumps({f"{j[0]}-{j[2]}": r for j, r in zip(jobs, res)}, indent=1))
    runs = json.loads(cache.read_text())
    sd = json.loads(FT.FAST_SD.read_text())["targets"]
    off = dict(zip(SEEDS, [sd[k]["values"] for k in ["AT5_d"]][0]))
    on = {s: runs[f"on-{s}"]["AT5_d"] for s in SEEDS}
    res = {"AT5_d_R5_off": stats(list(off.values())), "AT5_d_R5_on": stats(list(on.values())),
           "paired_on_minus_off": stats([on[s] - off[s] for s in SEEDS]),
           "seed0_reproduction": {"stored": off[0], "rerun_R5_off": runs["off-0"]["AT5_d"]},
           "bottom_third_R5_off_mean": None, "per_seed": {s: {"off": off[s], "on": on[s]} for s in SEEDS},
           "R5_on_bottom_top": {k: stats([runs[f"on-{s}"][k] for s in SEEDS]) for k in ("AT5_bottom", "AT5_top")},
           "band": [-0.02, 0.15], "seeds": SEEDS, "N": FT.N, "base_digest_R5_off": FT.read_digest()}
    del res["bottom_third_R5_off_mean"]
    for k in ("AT5_d_R5_off", "AT5_d_R5_on"):
        s = res[k]; res[k]["verdict"] = ("SEED NOISE" if s["lo95"] <= -0.02 <= s["hi95"] else
                                          "REAL BASE MISS" if s["hi95"] < -0.02 else "IN BAND (clear)")
    (OUT / "at5d_diagnosis.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: v for k, v in res.items() if k != "per_seed"}, indent=1))
