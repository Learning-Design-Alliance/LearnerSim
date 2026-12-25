"""The membership trial: does extra practice in one subject move the skills of another subject that the coupling
matrix M ties to it, and does that reading tell the coupled world from a common cause matched to it?

    cd model && OMP_NUM_THREADS=1 python3 ../experiments/coupling-membership-trial/trial.py selfcheck
    ... trial.py match                      # the matched arm's multiplier c (seeds 14, 15): out/match-stage1.json
    ... trial.py match2                     # amendment 1: the multiplier r on RATE_B at c = 1: out/match.json
    ... trial.py run --seeds 0 1            # every arm on these seeds, two processes; a restart skips finished runs
    ... trial.py report --seeds 0 1 ... 11  # out/result.json: reads, intervals, the fixed verdict strings
    ... trial.py job ARM SEED               # one world (used by run; ARM may be COMMON@1.25 for the matching runs)

Plan, arms, thresholds and verdict strings: preregistration.md, committed before any run of this file on a study seed.
The arithmetic is in stats.py (tested on toy arrays by test_stats.py). Simulation only; aggregates only are written.

Design. One world per arm and seed, N 1,500, the release base plus the arm's switches. Learners are split at random
into two groups (stream [seed, 5610]). On each of the first 135 school days, after the day's own events, group 0 makes
8 extra attempts in maths and group 1 makes 8 in verbal, one on each of the subject's eight skills (stream
[seed, 5611], swapped in for the calls as near_transfer.py does). At the start of school day 135 (before skill q3 is
taught) and of day 180 a copy of the world sits fixed forms; the copy is thrown away, so sittings change nothing.

  day 135   60 items each: science q0-2 (members of maths in Omega), history q0-2 (members of verbal), maths q0-2,
            verbal q0-2; 40 items in each taught subject on q0-2 (for the matching correlation R)
  day 180   60 items each: science q0-2 and history q0-2 again; science q3 and history q3 (not members; taught on
            school days 135-179, after the extra practice ended)

  Y     = share right on the science members - share right on the history members        (per learner)
  T     = mean Y in group 0 - mean Y in group 1                                            (the trial statistic)
  D     = share right on maths q0-2 - share right on verbal q0-2                           (per learner, day 135)
  B     = slope of Y on D, each centred within its group                                   (the profile statistic)
  T_non, B_non: the same with Y read on science q3 - history q3 at day 180
  R     = mean of the six correlations among the four subjects' 40-item scores, within group, groups averaged

The planted link (arms PLANT1, PLANT4): in the matched common-cause world, limit() is replaced by
k_tilde + theta P^T, where P holds only the member links at mult times their excess over a non-member's link:
science q0-2 with every maths skill at mult (M[sci q0, maths q0] - M[sci q3, maths q0]), history q0-2 with every
verbal skill likewise, symmetric as M is. ABL_GROWTH_COUP 1 makes below_limit() read limit(), so the patch is the
whole ceiling. world.py is not edited; the method is replaced in this process only.

What went wrong: see README.md.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent.parent / "model"
OUT = HERE / "out"
RUNS = OUT / "runs"
sys.path.insert(0, str(HERE))

COMMON = "ABL_GROWTH_COUP=1,ABL_ANCHOR=1"
ARMS = {  # name: (OVERRIDE, planted multiplier, takes the matched c)
    "COUPLED": ("", 0, False),
    "ANCHOR_ONLY": ("ABL_GROWTH_COUP=1", 0, False),
    "GROWTH_ONLY": ("ABL_ANCHOR=1", 0, False),
    "COMMON": (COMMON, 0, False),
    "MATCHED": (COMMON, 0, True),
    "PLANT1": (COMMON, 1, True),
    "PLANT4": (COMMON, 4, True),
}
CEIL_B, CEIL_H, RATE_B = 0.25, 0.15, 0.3   # world.py's values, pinned (job() asserts them)
N, PRACTICE_DAYS, DAY_A, DAY_B, PER_DAY = 1500, 135, 135, 180, 8
MATCH_SEEDS, MATCH_GRID, MATCH_TOL, C_BOX = (14, 15), (1.0, 1.25, 1.5), 0.01, (0.5, 2.0)
R_GRID, R_BOX = (1.5, 2.0, 3.0), (1.0, 4.0)  # amendment 1: multipliers on RATE_B, at c = 1
MANIP_MIN = 0.5               # the practised subject's summed theta must lead by this much (section 5)
FORM = 880100
VERDICT_SEEDS = list(range(10))  # the verdict is read once, on these together (section 4)


def override(arm, c, r=1.0):
    ov, mult, takes_c = ARMS[arm]
    if takes_c:
        ov += f",CEIL_B={CEIL_B * c!r},CEIL_H={CEIL_H * c!r}"
        if r != 1.0:  # amendment 1: the second lever, capacity's loading on the learning rate
            ov += f",RATE_B={RATE_B * r!r}"
    return ov, mult


def link_matrix(W, M, mult):
    """P: the member links only, at mult times their excess over a non-member's link."""
    import numpy as np
    P = np.zeros_like(M)
    for recv, src in ((W.SCIENCE, W.MATHS), (W.HISTORY, W.VERBAL)):
        size = mult * (M[W.comp(recv, 0), W.comp(src, 0)] - M[W.comp(recv, 3), W.comp(src, 0)])
        for q in (0, 1, 2):
            for j in range(W.PER_DOMAIN):
                P[W.comp(recv, q), W.comp(src, j)] = P[W.comp(src, j), W.comp(recv, q)] = size
    return P


def plant(W, w, mult):
    assert W.ABL_GROWTH_COUP == 1, "the planted link replaces the ceiling of a world with growth coupling off"
    w.P = link_matrix(W, w.M, mult)
    W.World.limit = lambda self: self.k_tilde + self.theta @ self.P.T


def job(arm, seed, n=N, stop=DAY_B, c=1.0, r=1.0, write=True):
    name = arm
    if "@" in arm:  # a matching run: COMMON at a given c (and, amendment 1, a given r: COMMON@c@r)
        part = arm.split("@")
        arm, c, r = "MATCHED", float(part[1]), float(part[2]) if len(part) > 2 else 1.0
    ov, mult = override(arm, c, r)
    os.environ["OVERRIDE"] = ov
    os.chdir(MODEL)
    sys.path.insert(0, str(MODEL))
    import numpy as np
    import world as W
    import stats as S
    assert (CEIL_B, CEIL_H) == (0.25, 0.15) and (W.C_COUPLING, W.M0, W.DAYS_PER_COMP) == (0.80, 0.08, 45)
    if not ARMS[arm][2]:
        assert (W.CEIL_B, W.CEIL_H, W.RATE_B) == (CEIL_B, CEIL_H, RATE_B)
    t0 = time.time()
    W.N_LEARNERS = n
    w = W.build(seed)
    if mult:
        plant(W, w, mult)
    g = np.random.default_rng([seed, 5610]).permutation(n) % 2
    own = np.random.default_rng([seed, 5611])
    who = [np.flatnonzero(g == 0), np.flatnonzero(g == 1)]
    subj = (W.MATHS, W.VERBAL)
    done = [0]

    def practise(x):
        done[0] += 1
        if done[0] > PRACTICE_DAYS:
            return
        main, x.rng = x.rng, own
        for idx, d in zip(who, subj):
            for q in range(PER_DAY):
                W.attempt(x, idx, d, np.full(len(idx), W.comp(d, q)), np.full(len(idx), -1), log=False)
        x.rng = main

    mem = {d: [W.comp(d, q) for q in (0, 1, 2)] for d in W.TAUGHT}
    non = {d: [W.comp(d, 3)] for d in (W.SCIENCE, W.HISTORY)}

    def sit(day):
        b = W.branch(w)
        b.rng = np.random.default_rng([seed, 5612, day])
        W.new_sitting(b)
        s = {"sm": W.test_score(b, W.SCIENCE, 60, comps=mem[W.SCIENCE], form=FORM + 1),
             "hm": W.test_score(b, W.HISTORY, 60, comps=mem[W.HISTORY], form=FORM + 2)}
        if day == DAY_A:
            s["ma"] = W.test_score(b, W.MATHS, 60, comps=mem[W.MATHS], form=FORM + 3)
            s["ve"] = W.test_score(b, W.VERBAL, 60, comps=mem[W.VERBAL], form=FORM + 4)
            s["dom"] = np.column_stack([W.test_score(b, d, 40, comps=mem[d], form=FORM + 10 + d) for d in W.TAUGHT])
        else:
            s["sn"] = W.test_score(b, W.SCIENCE, 60, comps=non[W.SCIENCE], form=FORM + 5)
            s["hn"] = W.test_score(b, W.HISTORY, 60, comps=non[W.HISTORY], form=FORM + 6)
        return s

    def pair(fn, *a):
        v, se = fn(*a)
        return {"value": v, "se": se}

    def gmean(x):
        return [float(x[g == 0].mean()), float(x[g == 1].mean())]

    out = {"arm": name, "seed": seed, "n": n, "override": ov, "plant": mult, "c": c, "r": r}
    for day in range(stop + 1):
        if day == DAY_A:
            a = sit(day)
            y, dprof = a["sm"] - a["hm"], a["ma"] - a["ve"]
            out["T"], out["B"] = pair(S.arm_gap, y, g), pair(S.profile_slope, dprof, y, g)
            out["sd_member"] = float(np.mean([a[k][g == v].std(ddof=1) for k in ("sm", "hm") for v in (0, 1)]))
            out["sd_Y"] = float(np.mean([y[g == v].std(ddof=1) for v in (0, 1)]))
            out["sd_D"] = float(np.mean([dprof[g == v].std(ddof=1) for v in (0, 1)]))
            out["R"] = float(np.mean([np.corrcoef(a["dom"][g == v].T)[np.triu_indices(4, 1)].mean() for v in (0, 1)]))
            out["means_135"] = {k: gmean(a[k]) for k in ("sm", "hm", "ma", "ve")}
            L, th = w.limit(), w.theta
            ks, kh = mem[W.SCIENCE], mem[W.HISTORY]
            tot = {d: th[:, W.comp(d, 0):W.comp(d, 0) + W.PER_DOMAIN].sum(1) for d in subj}
            out["latent_135"] = {
                "sum_theta_maths": gmean(tot[W.MATHS]), "sum_theta_verbal": gmean(tot[W.VERBAL]),
                "T_log_theta": pair(S.arm_gap, np.log(th[:, ks]).mean(1) - np.log(th[:, kh]).mean(1), g),
                "T_theta_over_L": pair(S.arm_gap, (th[:, ks] / L[:, ks]).mean(1) - (th[:, kh] / L[:, kh]).mean(1), g),
                "T_log_L": pair(S.arm_gap, np.log(L[:, ks]).mean(1) - np.log(L[:, kh]).mean(1), g),
                "mean_theta_members": float(th[:, ks + kh].mean()), "mean_L_members": float(L[:, ks + kh].mean())}
            out["manip_ok"] = bool(out["latent_135"]["sum_theta_maths"][0] - out["latent_135"]["sum_theta_maths"][1]
                                   >= MANIP_MIN and out["latent_135"]["sum_theta_verbal"][1]
                                   - out["latent_135"]["sum_theta_verbal"][0] >= MANIP_MIN)
        if day == DAY_B:
            z = sit(day)
            yn = z["sn"] - z["hn"]
            out["T_180"], out["T_non"] = pair(S.arm_gap, z["sm"] - z["hm"], g), pair(S.arm_gap, yn, g)
            out["B_non"] = pair(S.profile_slope, dprof, yn, g)
            out["means_180"] = {k: gmean(z[k]) for k in ("sm", "hm", "sn", "hn")}
        if day == stop:
            break
        W.school_day(w, extra=practise)
    out["seconds"] = round(time.time() - t0, 1)
    if write:
        RUNS.mkdir(parents=True, exist_ok=True)
        (RUNS / f"{name}-s{seed}.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def selfcheck():
    """The planted link on a small built world, against hand arithmetic; nothing is run forward."""
    os.environ["OVERRIDE"] = COMMON
    os.chdir(MODEL)
    sys.path.insert(0, str(MODEL))
    import numpy as np
    import world as W
    W.N_LEARNERS = 50
    w = W.build(16)
    assert np.array_equal(w.limit(), w.k_tilde), "growth coupling off: the ceiling is k_tilde"
    m_mem, m_non = w.M[W.comp(W.SCIENCE, 0), W.comp(W.MATHS, 0)], w.M[W.comp(W.SCIENCE, 3), W.comp(W.MATHS, 0)]
    # Omega: science q0 is .5 in maths, so its raw link to a maths skill is .5 + M0 = .58 against M0 = .08 for q3
    assert abs(m_mem / m_non - 0.58 / 0.08) < 1e-9, (m_mem, m_non)
    h_mem, h_non = w.M[W.comp(W.HISTORY, 0), W.comp(W.VERBAL, 0)], w.M[W.comp(W.HISTORY, 3), W.comp(W.VERBAL, 0)]
    assert abs(h_mem / h_non - 0.68 / 0.08) < 1e-9
    plant(W, w, 4)
    L, i = w.limit(), 7
    want = w.k_tilde[i, W.comp(W.SCIENCE, 1)] + 4 * (m_mem - m_non) * w.theta[i, 0:8].sum()  # maths is skills 0-7
    assert abs(L[i, W.comp(W.SCIENCE, 1)] - want) < 1e-12
    want = w.k_tilde[i, W.comp(W.MATHS, 5)] + 4 * (m_mem - m_non) * w.theta[i, 8:11].sum()   # science q0-2 are 8-10
    assert abs(L[i, W.comp(W.MATHS, 5)] - want) < 1e-12
    for k in (W.comp(W.SCIENCE, 3), W.comp(W.HISTORY, 5), W.comp(W.CHESS, 0)):
        assert L[i, k] == w.k_tilde[i, k], "a skill with no member link keeps its own ceiling"
    assert np.allclose(w.P, w.P.T) and (w.P >= 0).all() and np.count_nonzero(w.P) == 2 * 2 * 3 * 8
    # planted faults: a link written one way only, and the multiplier dropped, are both told from the plant
    one_way = np.triu(w.P)
    assert not np.allclose(w.theta @ one_way.T, w.theta @ w.P.T)
    assert not np.allclose(link_matrix(W, w.M, 1), w.P)
    assert (W.comp(W.MATHS, 0), W.comp(W.SCIENCE, 0), W.comp(W.VERBAL, 0), W.comp(W.HISTORY, 0)) == (0, 8, 16, 24)
    print("selfcheck ok")


def read_c():
    m = json.loads((OUT / "match.json").read_text())
    return m["c"], m.get("r", 1.0)


def spawn(arm, seed, extra=()):
    f = RUNS / f"{arm}-s{seed}.json"
    if f.exists():
        return
    env = {**os.environ, "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"}
    r = subprocess.run([sys.executable, str(Path(__file__).resolve()), "job", arm, str(seed), *extra],
                       env=env, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"{arm} seed {seed} failed:\n{r.stderr[-2000:]}")


def run_many(jobs, procs=2, extra=()):
    with ThreadPoolExecutor(procs) as ex:
        list(ex.map(lambda j: spawn(*j, extra=extra), jobs))


def load(arm, seed):
    return json.loads((RUNS / f"{arm}-s{seed}.json").read_text())


def match():
    """Section 4's rule for the matched arm's c. Runs stop at day 135."""
    import numpy as np
    stop = ("--stop", str(DAY_A))
    names = ["COUPLED"] + [f"COMMON@{c}" for c in MATCH_GRID]
    run_many([(a, s) for a in names for s in MATCH_SEEDS], extra=stop)
    r = {a: float(np.mean([load(a, s)["R"] for s in MATCH_SEEDS])) for a in names}
    target, grid = r["COUPLED"], [r[f"COMMON@{c}"] for c in MATCH_GRID]
    slope, icpt = np.polyfit(MATCH_GRID, grid, 1)
    c = float(np.clip((target - icpt) / slope, *C_BOX)) if slope != 0 else 1.0
    c = round(c, 3)
    tries = [c]
    for _ in range(2):  # the check run, and one secant step if it misses  # settles: "matched" in the output records it
        name = f"COMMON@{c}"
        run_many([(name, s) for s in MATCH_SEEDS], extra=stop)
        r[name] = float(np.mean([load(name, s)["R"] for s in MATCH_SEEDS]))
        if abs(r[name] - target) <= MATCH_TOL:
            break
        c = round(float(np.clip(c + (target - r[name]) / slope, *C_BOX)), 3)
        tries.append(c)
    name = f"COMMON@{c}"
    if name not in r:
        run_many([(name, s) for s in MATCH_SEEDS], extra=stop)
        r[name] = float(np.mean([load(name, s)["R"] for s in MATCH_SEEDS]))
    res = {"c": c, "R_coupled": target, "R_matched": r[name], "matched": bool(abs(r[name] - target) <= MATCH_TOL),
           "R": r, "tries": tries, "seeds": list(MATCH_SEEDS), "tolerance": MATCH_TOL,
           "fit": {"slope": float(slope), "intercept": float(icpt)},
           "means_135": {a: [load(a, s)["means_135"] for s in MATCH_SEEDS] for a in ("COUPLED", name)}}
    (OUT / "match-stage1.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("c", "R_coupled", "R_matched", "matched", "R")}, indent=1))


def match2():
    """Amendment 1's rule: c stays 1; r multiplies RATE_B. Runs stop at day 135. Stage 1's file is kept beside it."""
    import numpy as np
    stop = ("--stop", str(DAY_A))
    stage1 = json.loads((OUT / "match-stage1.json").read_text())
    target = stage1["R_coupled"]
    r_of = {1.0: stage1["R"]["COMMON@1.0"]}

    def read(r):
        name = f"COMMON@1.0@{r}"
        run_many([(name, s) for s in MATCH_SEEDS], extra=stop)
        r_of[r] = float(np.mean([load(name, s)["R"] for s in MATCH_SEEDS]))

    for r in R_GRID:
        read(r)
    grid = sorted(r_of)
    above = [r for r in grid if r_of[r] >= target]
    lo, hi = (max(r for r in grid if r < above[0]), above[0]) if above and above[0] > 1.0 else (grid[-2], grid[-1])
    if above and above[0] == 1.0:
        r = 1.0
    else:
        slope = (r_of[hi] - r_of[lo]) / (hi - lo)
        r = round(float(np.clip(lo + (target - r_of[lo]) / slope, *R_BOX)), 3) if slope > 0 else grid[int(
            np.argmin([abs(r_of[x] - target) for x in grid]))]
        tries = [r]
        for _ in range(2):  # the check run, and one secant step if it misses  # settles: "matched" in the output records it
            if r not in r_of:
                read(r)
            if abs(r_of[r] - target) <= MATCH_TOL or not slope > 0:
                break
            r = round(float(np.clip(r + (target - r_of[r]) / slope, *R_BOX)), 3)
            tries.append(r)
        if r not in r_of:
            read(r)
    name = f"COMMON@1.0@{r}"
    res = {"c": 1.0, "r": r, "R_coupled": target, "R_matched": r_of[r], "matched": bool(abs(r_of[r] - target) <= MATCH_TOL),
           "R_by_r": {str(k): v for k, v in sorted(r_of.items())}, "seeds": list(MATCH_SEEDS), "tolerance": MATCH_TOL,
           "stage1_R_by_c": stage1["R"],
           "means_135": {a: [load(a, s)["means_135"] for s in MATCH_SEEDS] for a in ("COUPLED", name) if r != 1.0 or a == "COUPLED"}}
    (OUT / "match.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("c", "r", "R_coupled", "R_matched", "matched", "R_by_r")}, indent=1))


def run(seeds, procs):
    c, r = read_c()
    for s in seeds:
        assert s not in MATCH_SEEDS and s != 16 and s != 12 and 0 <= s <= 15
    run_many([(a, s) for s in seeds for a in ARMS], procs=procs, extra=("--c", repr(c), "--r", repr(r)))


def report(seeds, name):
    import numpy as np
    import stats as S
    runs = {a: [load(a, s) for s in seeds] for a in ARMS}
    stats_ = ("T", "B", "T_non", "B_non", "T_180")
    res = {"seeds": list(seeds), "n_per_world": N, "c_r": list(read_c()), "arms": {}, "contrasts": {}, "verdict": {}}
    for a, rs in runs.items():
        assert all(r["n"] == N for r in rs)
        res["arms"][a] = {k: S.pool([r[k]["value"] for r in rs], [r[k]["se"] for r in rs]) for k in stats_}
        for k in ("T_log_theta", "T_theta_over_L", "T_log_L"):
            res["arms"][a][k] = S.pool([r["latent_135"][k]["value"] for r in rs], [r["latent_135"][k]["se"] for r in rs])
        for k in ("R", "sd_member", "sd_Y", "sd_D"):
            res["arms"][a][k] = float(np.mean([r[k] for r in rs]))
        res["arms"][a]["means_135"] = {k: np.mean([r["means_135"][k] for r in rs], 0).tolist() for k in rs[0]["means_135"]}
        res["arms"][a]["means_180"] = {k: np.mean([r["means_180"][k] for r in rs], 0).tolist() for k in rs[0]["means_180"]}
        res["arms"][a]["lead_practised"] = float(np.mean(
            [(r["latent_135"]["sum_theta_maths"][0] - r["latent_135"]["sum_theta_maths"][1]
              + r["latent_135"]["sum_theta_verbal"][1] - r["latent_135"]["sum_theta_verbal"][0]) / 2 for r in rs]))
        res["arms"][a]["T_in_sd"] = res["arms"][a]["T"]["value"] / res["arms"][a]["sd_member"]
        se1 = float(np.sqrt(np.mean([r["T"]["se"] ** 2 for r in rs])))
        res["arms"][a]["n80_T"] = S.n80(res["arms"][a]["T"]["value"], se1, N)
    if len(seeds) > 1:
        def con(x, y, k):
            return S.paired([r[k]["value"] for r in runs[x]], [r[k]["value"] for r in runs[y]])
        for k in stats_:
            res["contrasts"][k] = {f"{x}-{y}": con(x, y, k) for x, y in (
                ("COUPLED", "MATCHED"), ("COUPLED", "COMMON"), ("COUPLED", "ANCHOR_ONLY"), ("GROWTH_ONLY", "MATCHED"),
                ("ANCHOR_ONLY", "MATCHED"), ("PLANT1", "MATCHED"), ("PLANT4", "MATCHED"), ("COMMON", "MATCHED"))}
        manip = all(r["manip_ok"] for r in runs["COUPLED"])
        res["manip_ok"] = manip
        for k, kn, trial in ((("T", "T_non", True), ("B", "B_non", False)) if list(seeds) == VERDICT_SEEDS else ()):
            A, C = res["arms"], res["contrasts"][k]
            res["verdict"][k] = S.verdicts(
                coupled=A["COUPLED"][k], matched=A["MATCHED"][k], common=A["COMMON"][k],
                plant4_minus_matched=C["PLANT4-MATCHED"], coupled_minus_matched=C["COUPLED-MATCHED"],
                coupled_minus_anchor=C["COUPLED-ANCHOR_ONLY"], nonmember_coupled=A["COUPLED"][kn],
                n80_coupled=A["COUPLED"]["n80_T"], manip_ok=manip, trial=trial)
    res["seconds_total"] = float(sum(r["seconds"] for rs in runs.values() for r in rs))
    (OUT / name).write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res["verdict"].items():
        print(k, "|", " | ".join(v))
    for a in ARMS:
        print(f"{a:12s}", " ".join(f"{k} {res['arms'][a][k]['value']:+.4f} [{res['arms'][a][k]['lo']:+.4f}, "
                                   f"{res['arms'][a][k]['hi']:+.4f}]" for k in stats_[:4]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("selfcheck", "match", "match2", "run", "report", "job"))
    ap.add_argument("args", nargs="*")
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1])
    ap.add_argument("--procs", type=int, default=2)
    ap.add_argument("--n", type=int, default=N)
    ap.add_argument("--stop", type=int, default=DAY_B)
    ap.add_argument("--c", type=float, default=1.0)
    ap.add_argument("--r", type=float, default=1.0)
    ap.add_argument("--name", default="result.json")
    ap.add_argument("--nowrite", action="store_true")
    a = ap.parse_args()
    if a.cmd == "selfcheck":
        selfcheck()
    elif a.cmd == "match":
        match()
    elif a.cmd == "match2":
        match2()
    elif a.cmd == "run":
        run(a.seeds, a.procs)
    elif a.cmd == "report":
        report(a.seeds, a.name)
    else:
        out = job(a.args[0], int(a.args[1]), n=a.n, stop=a.stop, c=a.c, r=a.r, write=not a.nowrite)
        if a.nowrite:  # a smoke run: the keys and whether every number is finite, never the numbers
            import numpy as np
            flat = json.dumps(out)
            print("smoke ok", sorted(out), "finite", "NaN" not in flat and "Infinity" not in flat)


if __name__ == "__main__":
    main()
