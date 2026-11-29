"""
Item-memory alone: rig-1 isolation harness on the merged node B41 + B51, on the testing-effect target P9_testing
(traces/item_memory_rig1/README.md holds the rules, verdict strings and priors, committed before any run).

Block: item-memory's two units as split in out/ledger/subsystems-phase.json: B41 (P3 attempt: response;
retrievability() and the fast trace) and B51 (P4 attempt: learning; update_stability()). Neither block alone holds all
of item-memory's units, so the phase ledger lists no target judgeable on either (targets_judgeable_alone: []); the
merge holds both, and P9_testing's only reader is item-memory (out/ledger/subsystems.json: statistics_basis "harness
reads", no ablation mover), so P9_testing is judgeable on the merge (PLAYBOOK 5e; flight.yaml's "the way out is ... a
block merge").

Boundary inputs, held (subsystems-phase.json boundary_inputs of B41 and B51):
- ret:calendar / retrievability:t: a fixed schedule, world.py's own calendar(): one study and three practice rounds
  on school day 330 (calendar day 546, as patterns.py runs P9), the final test on school day 335 (calendar 553, 7 days).
- w.last_seen / w.stab / w.rev_day: planted as new facts (never seen: last_seen -999, stab 0, rev_day 0), as
  world.py's build() initialises them (world.py 2378-2380).
- bus: attempt outcome / update_stability:success / update_stability:p: drawn from the block's own recall probability,
  as patterns.p9_testing draws them (a Bernoulli of p per practice attempt).
- bus: state gaming: held at none (no guess, no harvest: P9's practice has no gaming path).
- Everything else in the world (knowledge, effort, beliefs, the five school days between practice and test) is not
  run: the five school days are replaced by advancing the day counter only. That is the isolation: the whole-model
  P9 runs W.school_day five times on its branch, which can practise or re-expose the same 20 facts (comp TYPING 0) and
  starts from whatever stability those facts already carry at day 330.

Statistic: patterns.p9_testing's: d (pooled SD of per-learner arm means, patterns.d_between) of 7-day recall,
retrieved facts minus restudied facts, 20 facts per learner counterbalanced by learner parity, N = 1,500.

Calls world.py's update_stability() and retrievability() themselves (not copies); the recall formula and the schedule
mirror patterns.p9_testing line for line, and --floor checks that patterns.p9_testing itself, run in-process on the
same planted block (W.branch and W.school_day stubbed), returns identical numbers. Reads no corpus and no real data.
Simulator seeds: spent only (0-31). Changes world.py's module constants and two of its functions only inside this
process; no pinned file is edited.

    python3 traces/item_memory_rig1/item_memory_rig1.py --smoke     # mechanics only (timing, shapes), no statistic
    python3 traces/item_memory_rig1/item_memory_rig1.py --floor     # identity, enumeration, planted-effect floor
    python3 traces/item_memory_rig1/item_memory_rig1.py --rig1      # the rig-1 worlds and the pre-stated verdict
"""
from __future__ import annotations

import argparse
import copy
import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent.parent
sys.path.insert(0, str(MODEL))
import world as W  # noqa: E402

OUT = HERE
SPENT = set(range(0, 32))
SEEDS = list(range(10))
DAY = 330                   # patterns.py runs p9_testing at school day 330
N_FACTS = 20
SIZE_BAND = (0.2, 0.9)      # P9_testing size clause (report-only)
PLANT_K = 2.0               # floor: planted stability multiplier on one arm after practice
NULL = {"MEM_FAST": 0.0, "MEM_DUR": 0.0}  # mechanisms.yaml item-memory null_model, literally
MIRROR_ANCHORS = {
    "patterns.py": [
        "retrieval = (np.arange(20)[None, :] % 2 == np.arange(n)[:, None] % 2).ravel()",
        "diff = b.rng.normal(2.0, 0.7, size=20)[np.tile(np.arange(20), n)]",
        "R = np.clip(W.retrievability(b.stab[every, items], cal - b.rev_day[every, items]), 0.02, 0.95)",
        "boost = W.MEM_FAST * np.exp(-(cal - b.last_seen[every, items]) / W.MEM_FAST_DAYS)",
        "return 1 / (1 + np.exp(-(np.log(R / (1 - R)) + boost - diff)))",
        "W.update_stability(b, every, items, None, np.zeros(len(items)), cal, study=True)  # one study of every fact",
        "W.update_stability(b, every[r], items[r], y[r], p[r], cal)",
        "W.update_stability(b, every[~r], items[~r], None, p[~r], cal, study=True)",
        "y = b.rng.random(len(items)) < recall_p(W.calendar(b.day))",
    ],
    "world.py": [
        "grow = 1 + G_STAB * np.maximum(S, 1e-6) ** -S_EXP * (np.exp(R_EFF * (1 - p)) - 1)",
        "new = np.where(S > 0, S * (1 + STUDY_FRAC * (grow - 1)), STUDY_FRAC * S0)",
        "new = np.where(success, np.where(S > 0, S * grow, S0), S * FAIL_FRAC)",
        "return np.where(S > 0, (1 + FSRS_F * np.maximum(t, 0) / np.maximum(S, 1e-6)) ** -FSRS_C, 0.0)",
        "w.last_seen[:] = -999",
        "w.stab[:] = 0",
        "w.rev_day[:] = 0",
    ],
}


def d_between(a, b):  # patterns.d_between
    return float((a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))


class Block:
    """The planted block: the three item-memory stores for n learners x the 820 item slots P9 indexes, as build()
    initialises them, the day counter and one random stream. Nothing else of the world exists here."""

    def __init__(self, seed, n=None):
        assert seed in SPENT, f"seed {seed} is not a spent seed"
        n = n or W.N_LEARNERS
        width = W.comp(W.TYPING, 0) * W.ITEMS_PER_COMP + N_FACTS
        self.stab = np.zeros((n, width))
        self.rev_day = np.zeros((n, width), dtype=np.int64)
        self.last_seen = np.full((n, width), -999, dtype=np.int64)
        self.day = DAY
        self.rng = np.random.default_rng([seed, DAY])


class consts:
    def __init__(self, values):
        self.values = values or {}

    def __enter__(self):
        self.saved = {k: getattr(W, k) for k in self.values}
        for k, v in self.values.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.saved.items():
            setattr(W, k, v)


def run_world(seed, variant="C0", n=None):
    """One block run. Variants (README): C0 the adopted form; N1_null no item memory (stability never written,
    MEM_FAST 0); N1b_coded the null's switches applied literally (MEM_FAST = MEM_DUR = 0, stability rules kept);
    N2_retr_as_study the retrieved arm updated as a restudy; F0/F1/F2 the floor plants (both arms restudied; then
    PLANT_K x stability on the retrieved arm, F1, or on the restudied arm, F2)."""
    cv = {"N1_null": {"MEM_FAST": 0.0}, "N1b_coded": NULL}.get(variant, {})
    no_memory = variant == "N1_null"
    retr_as_study = variant in ("N2_retr_as_study", "F0", "F1", "F2")
    with consts(cv):
        b = Block(seed, n)
        n = b.stab.shape[0]
        every = np.repeat(np.arange(n), N_FACTS)
        items = np.tile(W.comp(W.TYPING, 0) * W.ITEMS_PER_COMP + np.arange(N_FACTS), n)
        retrieval = (np.arange(N_FACTS)[None, :] % 2 == np.arange(n)[:, None] % 2).ravel()
        fact_diff = b.rng.normal(2.0, 0.7, size=N_FACTS)
        diff = fact_diff[np.tile(np.arange(N_FACTS), n)]

        def upd(idx, it, success, p, cal, study=False):
            if not no_memory:
                W.update_stability(b, idx, it, success, p, cal, study=study)

        def recall_p(cal):
            R = np.clip(W.retrievability(b.stab[every, items], cal - b.rev_day[every, items]), 0.02, 0.95)
            boost = W.MEM_FAST * np.exp(-(cal - b.last_seen[every, items]) / W.MEM_FAST_DAYS)
            return 1 / (1 + np.exp(-(np.log(R / (1 - R)) + boost - diff)))

        cal = W.calendar(b.day)
        upd(every, items, None, np.zeros(len(items)), cal, study=True)
        b.last_seen[every, items] = cal
        practice_p = []
        for _ in range(3):
            p = recall_p(cal)
            practice_p.append(float(p.mean()))
            y = b.rng.random(len(p)) < p
            r = retrieval
            if retr_as_study:
                upd(every[r], items[r], None, p[r], cal, study=True)
            else:
                upd(every[r], items[r], y[r], p[r], cal)
            upd(every[~r], items[~r], None, p[~r], cal, study=True)
            b.last_seen[every, items] = cal
        if variant in ("F1", "F2"):
            arm = retrieval if variant == "F1" else ~retrieval
            b.stab[every[arm], items[arm]] *= PLANT_K
        b.day += 5   # the five school days, with nothing else of the world run
        q = recall_p(W.calendar(b.day))
        y = b.rng.random(len(items)) < q
        score = y.reshape(n, N_FACTS)
        ret = retrieval.reshape(n, N_FACTS)
        tested, restudied = score[ret].reshape(n, 10).mean(1), score[~ret].reshape(n, 10).mean(1)
        qm = q.reshape(n, N_FACTS)
        hard = fact_diff >= np.median(fact_diff)
        out = {"seed": seed, "variant": variant,
               "P9_testing": d_between(tested, restudied),
               "P9_recall_tested": float(tested.mean()), "P9_recall_restudied": float(restudied.mean()),
               "practice_p": practice_p,
               "q_tested_easy": float(qm[ret & ~hard[None, :]].mean()), "q_tested_hard": float(qm[ret & hard[None, :]].mean()),
               "q_restudied_easy": float(qm[~ret & ~hard[None, :]].mean()),
               "q_restudied_hard": float(qm[~ret & hard[None, :]].mean()),
               "fact_diff": fact_diff.tolist()}
    return out


def exact(fact_diff, variant="C0", n=None):
    """Expected d with no sampling: each fact's marginal 7-day recall under each arm, by enumerating the 2^3 success
    paths of the three practice rounds with world.py's own update_stability() (deterministic success arrays), then the
    d those marginals imply for per-learner means of 10 independent Bernoulli answers, two counterbalanced groups."""
    n = n or W.N_LEARNERS
    paths = np.array(list(itertools.product([True, False], repeat=3)))          # 8 x 3
    cal0, cal1 = W.calendar(DAY), W.calendar(DAY + 5)

    class S:
        pass

    def arm_q(retrieve, plant):
        s = S()
        rows = len(paths) * N_FACTS
        s.stab, s.rev_day = np.zeros((rows, 1)), np.zeros((rows, 1), dtype=np.int64)
        idx, it = np.arange(rows), np.zeros(rows, dtype=int)
        d = np.tile(fact_diff, len(paths))
        succ = np.repeat(paths, N_FACTS, axis=0)                               # rows x 3
        W.update_stability(s, idx, it, None, np.zeros(rows), cal0, study=True)
        weight = np.ones(rows)
        for k in range(3):
            R = np.clip(W.retrievability(s.stab[idx, it], cal0 - s.rev_day[idx, it]), 0.02, 0.95)
            p = 1 / (1 + np.exp(-(np.log(R / (1 - R)) + W.MEM_FAST - d)))   # lag 0: boost = MEM_FAST
            if retrieve:
                weight *= np.where(succ[:, k], p, 1 - p)
                W.update_stability(s, idx, it, succ[:, k], p, cal0)
            else:
                W.update_stability(s, idx, it, None, p, cal0, study=True)
        if plant:
            s.stab[idx, it] *= PLANT_K
        R = np.clip(W.retrievability(s.stab[idx, it], cal1 - s.rev_day[idx, it]), 0.02, 0.95)
        qf = 1 / (1 + np.exp(-(np.log(R / (1 - R)) + W.MEM_FAST * np.exp(-(cal1 - cal0) / W.MEM_FAST_DAYS) - d)))
        if not retrieve:
            return qf[:N_FACTS]                                                  # every path identical
        return (weight * qf).reshape(len(paths), N_FACTS).sum(0)

    q_ret = arm_q(variant == "C0", variant == "F1")   # the retrieved arm (restudied in F0, F1, F2)
    q_std = arm_q(False, variant == "F2")

    def arm_moments(q, parity_of_tested):
        means, within = [], []
        for g in (0, 1):
            facts = [j for j in range(N_FACTS) if (j % 2 == g) == parity_of_tested]
            means.append(q[facts].mean())
            within.append((q[facts] * (1 - q[facts])).sum() / len(facts) ** 2)
        m = np.mean(means)
        return m, np.mean(within) + ((means[0] - means[1]) / 2) ** 2

    mt, vt = arm_moments(q_ret, True)
    mr, vr = arm_moments(q_std, False)
    return {"d": float((mt - mr) / np.sqrt((vt + vr) / 2)), "recall_tested": float(mt), "recall_restudied": float(mr)}


def identity(seed):
    """patterns.p9_testing itself, unedited, run in-process on a planted block: W.branch returns a copy of the block and
    W.school_day only advances its day counter. Must equal run_world(seed, 'C0') exactly."""
    import patterns as P
    saved = W.branch, W.school_day
    try:
        W.branch = lambda w: copy.deepcopy(w)

        def day_only(w):
            w.day += 1
        W.school_day = day_only
        ref = P.p9_testing(Block(seed))
    finally:
        W.branch, W.school_day = saved
    mine = run_world(seed, "C0")
    keys = ("P9_testing", "P9_recall_tested", "P9_recall_restudied")
    return {"seed": seed, "patterns": {k: ref[k] for k in keys}, "harness": {k: mine[k] for k in keys},
            "identical": all(ref[k] == mine[k] for k in keys)}


def anchors():
    missing = []
    for fname, lines in MIRROR_ANCHORS.items():
        src = (MODEL / fname).read_text()
        missing += [f"{fname}: {ln}" for ln in lines if ln not in src]
    return missing


def seed_summary(rows):
    d = np.array([r["P9_testing"] for r in rows])
    return {"mean": float(d.mean()), "sd": float(d.std(ddof=1)), "se": float(d.std(ddof=1) / np.sqrt(len(d))),
            "lo95": float(d.mean() - 1.96 * d.std(ddof=1) / np.sqrt(len(d))),
            "hi95": float(d.mean() + 1.96 * d.std(ddof=1) / np.sqrt(len(d))),
            "n_pos": int((d > 0).sum()), "per_seed": d.round(4).tolist(),
            "recall_tested": float(np.mean([r["P9_recall_tested"] for r in rows])),
            "recall_restudied": float(np.mean([r["P9_recall_restudied"] for r in rows]))}


def dir_pass(s):
    return s["mean"] > 0 and s["lo95"] > 0 and s["n_pos"] >= 8


def floor():
    t0 = time.time()
    res = {"rule": "traces/item_memory_rig1/README.md, floor", "seeds": SEEDS}
    res["anchors_missing"] = anchors()
    res["identity"] = [identity(s) for s in (0, 1, 2)]
    checks = {"anchors": not res["anchors_missing"], "identity": all(x["identical"] for x in res["identity"])}
    worlds = {}
    for v in ("C0", "F0", "F1", "F2"):
        rows = [run_world(s, v) for s in SEEDS]
        ex = [exact(np.array(r["fact_diff"]), v) for r in rows]
        diffs = np.array([r["P9_testing"] - e["d"] for r, e in zip(rows, ex)])
        rt = np.array([r["P9_recall_tested"] - e["recall_tested"] for r, e in zip(rows, ex)])
        rr = np.array([r["P9_recall_restudied"] - e["recall_restudied"] for r, e in zip(rows, ex)])
        worlds[v] = {"sim": seed_summary(rows), "exact_d_mean": float(np.mean([e["d"] for e in ex])),
                     "exact_d_per_seed": [round(e["d"], 4) for e in ex],
                     "d_minus_exact_mean": float(diffs.mean()), "d_minus_exact_se": float(diffs.std(ddof=1) / np.sqrt(len(diffs))),
                     "recall_tested_minus_exact": float(rt.mean()), "recall_restudied_minus_exact": float(rr.mean())}
    c0 = worlds["C0"]
    checks["enumeration_C0"] = (abs(c0["d_minus_exact_mean"]) < 0.03
                                and abs(c0["d_minus_exact_mean"]) <= 3 * c0["d_minus_exact_se"] + 1e-12
                                and abs(c0["recall_tested_minus_exact"]) < 0.005
                                and abs(c0["recall_restudied_minus_exact"]) < 0.005)
    f0, f1, f2 = worlds["F0"], worlds["F1"], worlds["F2"]
    checks["zero_plant"] = abs(f0["exact_d_mean"]) < 0.01 and abs(f0["sim"]["mean"]) < 0.05
    checks["plant_size"] = f1["exact_d_mean"] >= 0.2
    checks["plant_seen"] = (abs(f1["sim"]["mean"] - f1["exact_d_mean"]) < 0.05 and f1["sim"]["n_pos"] >= 9
                            and f1["sim"]["lo95"] > 0)
    checks["sign"] = (f2["sim"]["mean"] < 0 and f2["exact_d_mean"] < 0
                      and abs(f2["sim"]["mean"] - f2["exact_d_mean"]) < 0.05)
    res["worlds"], res["checks"] = worlds, checks
    inst = [k for k in ("anchors", "identity", "enumeration_C0") if not checks[k]]
    flo = [k for k in ("zero_plant", "plant_size", "plant_seen", "sign") if not checks[k]]
    if inst:
        res["verdict"] = f"INSTRUMENT FAILED ({', '.join(inst)})"
    elif flo:
        res["verdict"] = f"FLOOR FAILED ({', '.join(flo)}): the harness cannot see a planted testing effect of known size and sign"
    else:
        res["verdict"] = "FLOOR PASS"
    res["seconds"] = round(time.time() - t0, 1)
    (OUT / "floor.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({"verdict": res["verdict"], "checks": checks}, indent=1))
    return res


WHOLE_MODEL = {  # recorded whole-model readings of P9_testing (spent seeds; descriptive, for the isolation contrast)
    "file": "out/patterns-v7k-ee-utn-base6nov-seed{0,1}.json",
    "P9_testing": {"0": 0.2535, "1": 0.1527},
}


def rig1():
    fl = json.loads((OUT / "floor.json").read_text()) if (OUT / "floor.json").exists() else {}
    assert fl.get("verdict") == "FLOOR PASS", "rig 1 refuses to run until floor.json names FLOOR PASS"
    t0 = time.time()
    res = {"rule": "traces/item_memory_rig1/README.md, rig 1", "seeds": SEEDS, "worlds": {}}
    for v in ("C0", "N1_null", "N1b_coded", "N2_retr_as_study"):
        rows = [run_world(s, v) for s in SEEDS]
        s = seed_summary(rows)
        s["dir_pass"] = dir_pass(s)
        s["size_inside_report_only"] = SIZE_BAND[0] <= s["mean"] <= SIZE_BAND[1]
        s["practice_p_mean"] = float(np.mean([r["practice_p"] for r in rows]))
        s["q_by_difficulty"] = {k: float(np.mean([r[k] for r in rows]))
                                for k in ("q_tested_easy", "q_tested_hard", "q_restudied_easy", "q_restudied_hard")}
        res["worlds"][v] = s
    c0, n1 = res["worlds"]["C0"], res["worlds"]["N1_null"]
    if not c0["dir_pass"]:
        res["verdict"] = ("FAIL (item-memory alone does not reproduce retrieval > restudy at 7 days on P9_testing.dir): "
                          "to triage")
    elif n1["dir_pass"]:
        res["verdict"] = ("NO DISCRIMINATION: the null also passes P9_testing.dir; no isolated test possible on this "
                          "target, item-memory flies flagged (untested-item-memory)")
    else:
        res["verdict"] = ("PASS (P9_testing.dir reproduced by item-memory alone on B41+B51, null fails): "
                          "evidence for an isolated rung, proposed to the main session")
    res["whole_model"] = WHOLE_MODEL
    res["seconds"] = round(time.time() - t0, 1)
    (OUT / "rig1.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({"verdict": res["verdict"],
                      "C0": {k: c0[k] for k in ("mean", "lo95", "hi95", "n_pos")},
                      "N1_null": {k: n1[k] for k in ("mean", "lo95", "hi95", "n_pos")}}, indent=1))
    return res


def smoke():
    t0 = time.time()
    for v in ("C0", "N1_null", "N1b_coded", "N2_retr_as_study", "F0", "F1", "F2"):
        r = run_world(0, v, n=40)
        assert set(r) >= {"P9_testing", "P9_recall_tested", "P9_recall_restudied"}
    e = exact(np.array(run_world(0, "C0", n=40)["fact_diff"]), "C0")
    assert set(e) == {"d", "recall_tested", "recall_restudied"}
    print(json.dumps({"smoke": "ok (no statistic read)", "anchors_missing": anchors(), "seconds": round(time.time() - t0, 2)}))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--rig1", action="store_true")
    a = ap.parse_args()
    if a.smoke:
        smoke()
    if a.floor:
        floor()
    if a.rig1:
        rig1()
