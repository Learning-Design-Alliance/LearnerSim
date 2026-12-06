"""D0066: noise decomposition for BF1_context and LD_high_paired at the release base. Usage (from model/):
    OMP_NUM_THREADS=1 OVERRIDE=N_LEARNERS=<n> python3 traces/precision_noise_d0066.py <seed> <out.json>
    python3 traces/precision_noise_d0066.py --aggregate <dir>    # the table in traces/precision_noise_d0066.json
Run on spent seeds 0-11 at 500 and 1,500 learners and 0-7 at 3,000.
World as explore_selfconcept.main runs it. At SUMMER_AT: BF1_context (year 1, observed) as the registered statistic
computes it, and R re-draws of its within-world noise (fresh test stream and observation noise). At day 300: LD_high_paired
on the world's stream (as registered) and R fresh branch streams. Writes per-seed values and timings to <out.json>;
prints nothing but a done line."""
import glob, json, os, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
if sys.argv[1] == "--aggregate":
    rows = {}
    for f in glob.glob(os.path.join(sys.argv[2], "*.json")):
        d = json.load(open(f)); rows.setdefault(d["N"], []).append(d)
    agg = {}
    for N in sorted(rows):
        R = rows[N]
        for st in ("BF1", "LD"):
            vt = float(np.var([r[f"{st}_default"] for r in R], ddof=1))
            vw = float(np.mean([np.var(r[f"{st}_reps"] + [r[f"{st}_default"]], ddof=1) for r in R]))
            agg[f"{st} N{N}"] = {"seeds": len(R), "var_over_seeds": vt, "var_within_world": vw}
    print(json.dumps(agg, indent=1)); sys.exit(0)
import world as W
import explore_selfconcept as SC
import patterns as P
R = 4
seed, outp = int(sys.argv[1]), sys.argv[2]
t0 = time.time()
w = W.build(seed)
res = {"seed": seed, "N": W.N_LEARNERS, "t_build": time.time() - t0}
T = SC.T
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:
        res["t_to_wave"] = time.time() - t0
        tests, sc, cls = SC.wave(w)
        res["BF1_default"] = SC.stats(tests, SC.observed(sc, np.random.default_rng(9910 + seed)), cls)["BF1_context"]
        reps = []
        for r in range(R):
            b = W.branch(w); b.rng = np.random.default_rng([seed, 77, r])
            tr = SC.z(np.column_stack([W.test_score(b, d) for d in T]))
            reps.append(SC.stats(tr, SC.observed(sc, np.random.default_rng([seed, 78, r])), cls)["BF1_context"])
        res["BF1_reps"] = reps
        res["t_wave"] = time.time() - t0 - res["t_to_wave"]
        W.decay_to(w, W.calendar(day))
    if day == 300:
        t1 = time.time()
        res["LD_default"] = P.ld_paired(w)["LD_high_paired"]
        res["t_ld_one"] = time.time() - t1
        res["LD_reps"] = [P.ld_paired(w, stream=[seed, 6104, r])["LD_high_paired"] for r in range(R)]
    W.school_day(w)
res["t_total"] = time.time() - t0
json.dump(res, open(outp, "w"))
print("done", seed, W.N_LEARNERS, round(res["t_total"], 1))
