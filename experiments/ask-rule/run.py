#!/usr/bin/env python3
"""ask-rule: a fix to the help-ask rule that leaves D0064's practice accuracy alone (preregistration.md fixes the arms,
seeds and verdict strings).

    python3 experiments/ask-rule/run.py floor              # the floors, no simulation (seconds)
    python3 experiments/ask-rule/run.py define             # release, seed 0, uncounted: the two accuracies only
    python3 experiments/ask-rule/run.py run 1 [--jobs 2]   # stage 1: the fast world, five arms, eight seeds (resumes)
    python3 experiments/ask-rule/run.py run 2 [--jobs 2]   # stage 2: full size; only arms stage 1 did not fail
    python3 experiments/ask-rule/run.py read 1|2           # the registered reading, to out/stage<N>.json

Design. Each run is `patterns.main()` unchanged in its own process, as experiments/isolates-cause/run.py runs it, whose
counting (`summarise`), held-out refusal (`sealed_equivalent`) and t statistics are imported, not copied. The registry
targets are judged by experiments/code-corrections/study.py's `judge`, the method known-reference/run.py uses. Each run is
saved as it ends (out/runs/) and is not repeated.

What a run stores: the registry targets that are not held out; M4N_isolates and the mean named at threshold 7; peer
requests a learner in year 2; the share of year-2 attempts with a request; practice accuracy and first-attempt accuracy
(section 6's definitions); the two settings of the ask rule as the process read them; a digest of the help events.

Held-out statistics. No key that checks/sealed-keys.json lists is stored (`sealed_keys.is_sealed`), nor a count of distinct
asker-helper pairs under any name, nor anything at threshold 1: no sweep over thresholds is kept at all. The record is
refused before it is saved and again when it is read.

Not covered: see preregistration.md section 8.

What went wrong: the first launch of stage 1 stopped after one run (release, seed 2, kept): the two launching threads loaded
isolates-cause/run.py at the same moment and one saw a half-made module. It is now loaded once before the threads start. No
result had been read.
"""
from __future__ import annotations

import importlib.util
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MODEL = ROOT / "model"
OUT, RUNS = HERE / "out", HERE / "out" / "runs"

ARMS = {"release": [], "a": ["ASK_NO_ETA0=1", "ASK_DT=0.0"], "b29": ["ASK_DT=0.29"], "b40": ["ASK_DT=0.40"],
        "b46": ["ASK_DT=0.46"]}
CANDS = [a for a in ARMS if a != "release"]
WANT = {"release": (0, 0.220698), "a": (1, 0.0), "b29": (0, 0.29), "b40": (0, 0.40), "b46": (0, 0.46)}
STAGE = {1: dict(n=500, seeds=[2, 3, 4, 5, 6, 8, 9, 10], least=4),  # amendment 1: at least 4 complete seeds (was 6)
         2: dict(n=1500, seeds=[13, 14, 15, 16], least=4)}
TC = {4: 3.182, 5: 2.776, 6: 2.571, 7: 2.447, 8: 2.365}  # two-sided .05 critical values of t at n - 1 degrees of freedom
BAND = (0.02, 0.10)            # M4N_isolates; checked against targets.current() in the reading
NAMED = (2.0, 3.0)             # the 31 Oct harness review's flag range for the mean named
PRAC = (0.742, 0.870)          # D0064's range for practice accuracy
D0064 = {"practice_acc": 0.789, "first_acc": 0.576}  # the candidate's values in D0064's record
DEF_TOL, MARGIN = 0.03, 0.01


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def IC():
    return sys.modules.get("isolates_cause_run") or load_module("isolates_cause_run", ROOT / "experiments" / "isolates-cause" / "run.py")


def ST():
    return sys.modules.get("code_corrections_study") or load_module("code_corrections_study", ROOT / "experiments" / "code-corrections" / "study.py")


# ---------------------------------------------------------------------------------------------------------------
# Verdict rules (preregistration.md section 7). Every quantity is signed.

def mean_se(x):
    x = np.asarray(x, float)
    return float(x.mean()), float(x.std(ddof=1) / math.sqrt(len(x)))


def tstat(x):
    x = np.asarray(x, float)
    m, sd = x.mean(), x.std(ddof=1)
    if sd == 0:
        return 0.0 if m == 0 else math.copysign(math.inf, m)
    return float(m / (sd / math.sqrt(len(x))))


def v_isolates(c, iso):
    tc = TC[len(iso)]
    m, se = mean_se(iso)
    if m < BAND[0]:
        return f"{c} ISOLATES BELOW THE BAND"
    if m + tc * se <= BAND[1]:
        return f"{c} ISOLATES IN BAND (expected where requests rise; not support for the mechanism)"
    if m - tc * se > BAND[1]:
        return f"{c} ISOLATES STILL ABOVE"
    return f"{c} ISOLATES NOT SETTLED"


def v_requests(c, req, req_rel):
    t, tc = tstat(np.asarray(req, float) - np.asarray(req_rel, float)), TC[len(req)]
    if t >= tc:
        return f"{c} RAISES PEER REQUESTS"
    if t <= -tc:
        return f"{c} LOWERS PEER REQUESTS"
    return f"{c} PEER REQUESTS NOT SHOWN TO MOVE"


def v_calibration(c, named):
    return f"{c} ON CALIBRATION" if NAMED[0] <= float(np.mean(named)) <= NAMED[1] else f"{c} OFF CALIBRATION"


def inside_prac(x):
    m, se = mean_se(x)
    tc = TC[len(x)]
    return m - tc * se >= PRAC[0] and m + tc * se <= PRAC[1]


def v_practice(c, prac, first, prac_rel, first_rel, reproduced=True):
    """The first form when the definition was reproduced and the release itself is inside D0064's range; else the paired
    fall-back on both accuracies."""
    tc = TC[len(prac)]
    d1, s1 = mean_se(np.asarray(first, float) - np.asarray(first_rel, float))
    if reproduced and inside_prac(prac_rel):
        m, se = mean_se(prac)
        if inside_prac(prac) and d1 - tc * s1 >= -MARGIN:
            return f"{c} KEEPS PRACTICE ACCURACY"
        if m + tc * se < PRAC[0] or m - tc * se > PRAC[1] or d1 + tc * s1 < -MARGIN:
            return f"{c} MOVES PRACTICE ACCURACY"
        return f"{c} PRACTICE ACCURACY NOT SETTLED"
    d0, s0 = mean_se(np.asarray(prac, float) - np.asarray(prac_rel, float))
    if abs(d0) + tc * s0 <= MARGIN and abs(d1) + tc * s1 <= MARGIN:
        return f"{c} KEEPS PRACTICE ACCURACY (paired, this study's definition)"
    if abs(d0) - tc * s0 > MARGIN or abs(d1) - tc * s1 > MARGIN:
        return f"{c} MOVES PRACTICE ACCURACY (paired, this study's definition)"
    return f"{c} PRACTICE ACCURACY NOT SETTLED"


FAIL_TAILS = ("ISOLATES STILL ABOVE", "ISOLATES BELOW THE BAND", "LOWERS PEER REQUESTS", "OFF CALIBRATION",
              "MOVES PRACTICE ACCURACY", "TAKES TARGETS OUT OF BAND")


def v_final(c, strings):
    """strings: the candidate's five verdicts (isolates, requests, calibration, practice, registry)."""
    tails = [s[len(c) + 1:] for s in strings]
    bad = [f for f in FAIL_TAILS if any(t.startswith(f) for t in tails)]
    if bad:
        return f"{c} FAILS: {'; '.join(bad)}"
    need = ("ISOLATES IN BAND", "RAISES PEER REQUESTS", "ON CALIBRATION", "KEEPS PRACTICE ACCURACY", "KEEPS THE BAND SET")
    if all(any(t.startswith(n) for t in tails) for n in need):
        return f"{c} PASSES"
    return f"{c} NOT SETTLED"


def v_overall(finals):
    """finals: {candidate: its final string}."""
    ok = {c: f.endswith("PASSES") for c, f in finals.items()}
    b = any(v for c, v in ok.items() if c != "a")
    if ok["a"] and not b:
        return "ONLY THE RULE WITHOUT ATT_ETA0 PASSES"
    if ok["a"] and b:
        return "BOTH PASS: these outcomes do not tell the rule without ATT_ETA0 from a larger ASK_DT"
    if b:
        return "ONLY A LARGER ASK_DT PASSES: a refit with no source"
    if all(" FAILS: " in f for f in finals.values()):
        return "NO CANDIDATE PASSES"
    return "NOT SETTLED"


# ---------------------------------------------------------------------------------------------------------------
# Floors

def floor1():
    """Every string of section 7 on a table with a planted answer; seed effects shared within a seed (SD .022)."""
    rng = np.random.default_rng(20261225)
    rows = []

    def check(name, got, want):
        rows.append({"check": name, "ok": got == want, "detail": str(got)})
    e = rng.normal(0, 0.022, 8)

    def arm(level, noise=0.006):
        return level + e + rng.normal(0, noise, 8)
    check("isolates plant: .05", v_isolates("x", arm(0.05)), "x ISOLATES IN BAND (expected where requests rise; not support for the mechanism)")
    check("isolates plant: .16", v_isolates("x", arm(0.16)), "x ISOLATES STILL ABOVE")
    check("isolates plant: .01", v_isolates("x", arm(0.01, 0.001) - e), "x ISOLATES BELOW THE BAND")
    check("isolates plant: mean exactly .10", v_isolates("x", np.tile([0.08, 0.12], 4)), "x ISOLATES NOT SETTLED")
    check("isolates plant: mean .095, interval over the edge", v_isolates("x", np.tile([0.08, 0.11], 4)), "x ISOLATES NOT SETTLED")
    check("isolates plant: six seeds use t at 5 degrees of freedom", v_isolates("x", np.array([0.06, 0.09] * 3)),
          "x ISOLATES IN BAND (expected where requests rise; not support for the mechanism)")
    req = 38 + 200 * e
    check("requests plant: 24 more", v_requests("x", req + 24 + rng.normal(0, 2, 8), req), "x RAISES PEER REQUESTS")
    check("requests plant: 24 fewer (an unsigned rule would call it a rise)", v_requests("x", req - 24 + rng.normal(0, 2, 8), req),
          "x LOWERS PEER REQUESTS")
    check("requests plant: the same", v_requests("x", req + np.tile([1.0, -1.0], 4), req), "x PEER REQUESTS NOT SHOWN TO MOVE")
    check("calibration plant: 2.5 named", v_calibration("x", np.full(8, 2.5)), "x ON CALIBRATION")
    check("calibration plant: 1.5 named", v_calibration("x", np.full(8, 1.5)), "x OFF CALIBRATION")
    check("calibration plant: 3.6 named", v_calibration("x", np.full(8, 3.6)), "x OFF CALIBRATION")
    p0, f0 = 0.79 + 0.3 * e, 0.58 + 0.3 * e
    tiny = rng.normal(0, 0.001, 8)
    check("practice plant: unchanged", v_practice("x", p0 + tiny, f0 + tiny, p0, f0), "x KEEPS PRACTICE ACCURACY")
    check("practice plant: practice accuracy .70", v_practice("x", p0 - 0.09 + tiny, f0 + tiny, p0, f0), "x MOVES PRACTICE ACCURACY")
    check("practice plant: practice accuracy .91", v_practice("x", p0 + 0.12 + tiny, f0 + tiny, p0, f0), "x MOVES PRACTICE ACCURACY")
    check("practice plant: first attempts .04 lower", v_practice("x", p0 + tiny, f0 - 0.04 + tiny, p0, f0), "x MOVES PRACTICE ACCURACY")
    check("practice plant: first attempts .04 higher is kept (the margin is one-sided)",
          v_practice("x", p0 + tiny, f0 + 0.04 + tiny, p0, f0), "x KEEPS PRACTICE ACCURACY")
    check("practice plant: first attempts exactly .01 lower", v_practice("x", p0 + tiny, f0 - 0.01 + np.tile([0.002, -0.002], 4), p0, f0),
          "x PRACTICE ACCURACY NOT SETTLED")
    check("practice plant: practice accuracy at the range's edge", v_practice("x", p0 - 0.045 + tiny, f0 + tiny, p0, f0),
          "x PRACTICE ACCURACY NOT SETTLED")
    low = 0.60 + 0.3 * e  # a release outside D0064's range: the paired fall-back
    check("fall-back plant: release outside the range, candidate unchanged", v_practice("x", low + tiny, f0 + tiny, low, f0),
          "x KEEPS PRACTICE ACCURACY (paired, this study's definition)")
    check("fall-back plant: definition not reproduced, practice .03 higher", v_practice("x", p0 + 0.03 + tiny, f0 + tiny, p0, f0, False),
          "x MOVES PRACTICE ACCURACY (paired, this study's definition)")
    check("fall-back plant: first attempts .03 lower", v_practice("x", low + tiny, f0 - 0.03 + tiny, low, f0),
          "x MOVES PRACTICE ACCURACY (paired, this study's definition)")
    check("fall-back plant: exactly .01", v_practice("x", low + 0.01 + np.tile([0.002, -0.002], 4), f0 + tiny, low, f0),
          "x PRACTICE ACCURACY NOT SETTLED")
    good = ["x ISOLATES IN BAND (expected where requests rise; not support for the mechanism)", "x RAISES PEER REQUESTS",
            "x ON CALIBRATION", "x KEEPS PRACTICE ACCURACY", "x KEEPS THE BAND SET: no registry target leaves its band"]
    check("final plant: all five hold", v_final("x", good), "x PASSES")
    check("final plant: the paired practice form also passes",
          v_final("x", good[:3] + ["x KEEPS PRACTICE ACCURACY (paired, this study's definition)"] + good[4:]), "x PASSES")
    check("final plant: off calibration and a target out", v_final("x", good[:2] + ["x OFF CALIBRATION", good[3],
          "x TAKES TARGETS OUT OF BAND: refit the settings they depend on"]), "x FAILS: OFF CALIBRATION; TAKES TARGETS OUT OF BAND")
    check("final plant: isolates still above", v_final("x", ["x ISOLATES STILL ABOVE"] + good[1:]), "x FAILS: ISOLATES STILL ABOVE")
    check("final plant: below the band", v_final("x", ["x ISOLATES BELOW THE BAND"] + good[1:]), "x FAILS: ISOLATES BELOW THE BAND")
    check("final plant: requests fall", v_final("x", [good[0], "x LOWERS PEER REQUESTS"] + good[2:]), "x FAILS: LOWERS PEER REQUESTS")
    check("final plant: practice moves", v_final("x", good[:3] + ["x MOVES PRACTICE ACCURACY"] + good[4:]), "x FAILS: MOVES PRACTICE ACCURACY")
    check("final plant: isolates open", v_final("x", ["x ISOLATES NOT SETTLED"] + good[1:]), "x NOT SETTLED")
    check("final plant: requests not shown to move", v_final("x", [good[0], "x PEER REQUESTS NOT SHOWN TO MOVE"] + good[2:]), "x NOT SETTLED")
    check("final plant: a target lost", v_final("x", good[:4] + ["x NOT SETTLED: a target could not be read"]), "x NOT SETTLED")
    P, F, N_ = "{} PASSES", "{} FAILS: OFF CALIBRATION", "{} NOT SETTLED"

    def fin(a, b29, b40, b46):
        return {c: s.format(c) for c, s in zip(CANDS, (a, b29, b40, b46))}
    check("overall plant: only a", v_overall(fin(P, F, F, N_)), "ONLY THE RULE WITHOUT ATT_ETA0 PASSES")
    check("overall plant: a and a b", v_overall(fin(P, F, P, F)),
          "BOTH PASS: these outcomes do not tell the rule without ATT_ETA0 from a larger ASK_DT")
    check("overall plant: only a b", v_overall(fin(F, F, P, F)), "ONLY A LARGER ASK_DT PASSES: a refit with no source")
    check("overall plant: a open, a b passes", v_overall(fin(N_, F, F, P)), "ONLY A LARGER ASK_DT PASSES: a refit with no source")
    check("overall plant: all fail", v_overall(fin(F, F, F, F)), "NO CANDIDATE PASSES")
    check("overall plant: one open, none passes", v_overall(fin(F, N_, F, F)), "NOT SETTLED")
    return rows


def floor2():
    """The leave rule: study.py's own plants, and one at 8 seeds with at least 6 paired."""
    st = ST()
    rows = [{"check": "code-corrections study.py floor()", "ok": bool(st.floor()), "detail": ""}]
    import random
    key = "P9_testing"
    lo, hi = st.BANDS[key]
    sd = json.loads(st.FT.FAST_SD.read_text())["targets"][key]["sd"]
    rng = random.Random(1)
    noise = [rng.gauss(0, sd) for _ in range(8)]
    c = sum(noise) / 8
    inside = [(lo + hi) / 2 + v - c for v in noise]
    outside = [hi + 4 * sd / 8 ** .5 + v - c + rng.gauss(0, sd / 10) for v in noise]
    same, leave, enter = (st.judge(a, b, lo, hi, 6) for a, b in ((inside, inside), (inside, outside), (outside, inside)))
    gone = st.judge(inside, [None] * 3 + inside[3:], lo, hi, 6)
    ok = (not same["leaves"] and leave["leaves"] and not leave["enters"] and enter["enters"] and not enter["leaves"]
          and gone["lost"] and not gone["leaves"]
          and st.verdict("x", {key: leave}).startswith("x TAKES TARGETS OUT OF BAND")
          and st.verdict("x", {key: gone}) == "x NOT SETTLED: a target could not be read"
          and st.verdict("x", {key: same}) == "x KEEPS THE BAND SET: no registry target leaves its band")
    rows.append({"check": "the leave rule at 8 seeds, at least 6: same, leaves, enters, lost", "ok": bool(ok), "detail": ""})
    i4, o4 = inside[:4], outside[:4]  # amendment 1: four seeds, all four needed
    ok4 = (st.judge(i4, o4, lo, hi, 4)["leaves"] and not st.judge(i4, i4, lo, hi, 4)["leaves"] and st.judge(o4, i4, lo, hi, 4)["enters"]
           and st.judge(i4, [None] + i4[1:], lo, hi, 4)["lost"])
    rows.append({"check": "the leave rule at 4 seeds, at least 4: same, leaves, enters, lost", "ok": bool(ok4), "detail": ""})
    return rows


def record_ok(rec):
    """Why a record may not be kept (empty when it may): isolates-cause's refusal, and no sweep of thresholds at all."""
    sys.path.insert(0, str(ROOT / "checks"))
    import sealed_keys as SK
    why = IC().sealed_equivalent(rec, SK.is_sealed)

    def walk(x, path):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ("sweep", "share_rule", "decomposition", "named_mean_1"):
                    why.append(f"{path}/{k}")
                walk(v, f"{path}/{k}")
    walk(rec, "")
    return why


def floor3():
    sys.path.insert(0, str(ROOT / "checks"))
    import sealed_keys as SK
    held = "M4_" + "density"  # the held-out name, planted with no value beside it
    assert SK.is_sealed(held)
    clean = {"arm": "release", "targets": {"P9_testing": 0.4}, "M4N_isolates": 0.1, "named_mean_7": 2.0, "requests_mean": 30.0}
    rows = []

    def check(name, ok):
        rows.append({"check": name, "ok": bool(ok), "detail": ""})
    check("the clean record passes", record_ok(clean) == [])
    check("planted: a pair count is refused", record_ok({**clean, "pairs": 3}) == ["/pairs"])
    check("planted: the same count under the patterns key is refused", record_ok({**clean, "targets": {"M4_ties": 3}}) == ["/targets/M4_ties"])
    check("planted: a held-out key among the targets is refused", record_ok({**clean, "targets": {held: None}}) == [f"/targets/{held}"])
    check("planted: a sweep over thresholds is refused", "/sweep" in record_ok({**clean, "sweep": {"first_threshold": 2}}))
    check("no held-out key among the registry targets stored", not any(SK.is_sealed(k) or k in IC().DENY for k in ST().BANDS))
    return rows


def run_floors():
    res = {"floor 1 (verdict rules)": floor1(), "floor 2 (leave rule)": floor2(), "floor 3 (held-out refusal)": floor3()}
    failed = [f"{name}: {r['check']} ({r['detail']})" for name, rows in res.items() for r in rows if not r["ok"]]
    n = sum(len(rows) for rows in res.values())
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps({"checks": n, "failed": failed, "floors": res}, indent=1) + "\n")
    print(f"FLOORS: {n - len(failed)} of {n} checks pass")
    for f in failed:
        print("  FAILED", f)
    return failed


# ---------------------------------------------------------------------------------------------------------------
# One run (in its own process: settings are read when world.py is imported)

def accuracies(lg, n_learners):
    """Practice accuracy: the mean of `correct` over every logged attempt. First-attempt accuracy: the same over each
    learner's first logged attempt at each logged item."""
    who, item, y = (np.concatenate(lg[k]) for k in ("learner", "item", "correct"))
    key = who.astype(np.int64) * (int(item.max()) + 1) + item.astype(np.int64)
    _, first = np.unique(key, return_index=True)  # the first occurrence of each (learner, item), in log order
    return float(y.mean()), float(y[first].mean()), int(len(y)), int(len(first))


def worker(arm: str, seed: int, out: Path, define: bool) -> None:
    sys.path.insert(0, str(MODEL))
    sys.path.insert(0, str(ROOT / "checks"))
    ic, st = IC(), ST()
    os.chdir(MODEL)
    import patterns as P
    import world as W
    assert P.M4_C == ic.C_REG
    held = {}
    build0, m40 = W.build, P.m4_nominations

    def build(seed_):
        w = build0(seed_)
        if "w" not in held:  # the first world built is the main one
            held.update(w=w, friends0=w.friends.copy(), cls0=w.cls.copy())
        return w

    def m4(w, q=None):
        res = m40(w, q)
        if w is held.get("w") and "acc" not in held:
            held["acc"] = accuracies(w.log, W.N_LEARNERS)
            if define:
                return res
            day, ask = np.concatenate(w.log["day"]), np.concatenate(w.log["ask"])
            y2 = day >= W.SUMMER_AT
            asked = np.zeros(W.N_LEARNERS, bool)
            asked[np.concatenate(w.log["learner"])[y2 & (ask > 0)].astype(int)] = True
            ev = (np.concatenate([e for e in w.help_edges if len(e)]) if any(len(e) for e in w.help_edges)
                  else np.empty((0, 2), int))
            s = ic.summarise(w.friends, w.cls, ev, asked)
            held.update(s=s, iso=res["M4N_isolates"], named=res["M4N_named_mean"],
                        ask_share=float(np.mean(ask[y2] > 0)), peer_share=float(np.mean(ask[y2] == 2)),
                        same=bool(np.array_equal(w.friends, held["friends0"]) and np.array_equal(w.cls, held["cls0"])))
        return res
    W.build, P.m4_nominations = build, m4
    sys.argv = ["patterns.py", "--seed", str(seed)]
    stdout = sys.stdout
    sys.stdout = open(os.devnull, "w")  # patterns prints every statistic; none is wanted on the terminal
    try:
        P.main()
    finally:
        sys.stdout.close()
        sys.stdout = stdout
        W.build, P.m4_nominations = build0, m40
    pfile = MODEL / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    flat = st.FT.flat(json.loads(pfile.read_text()))
    pfile.unlink()
    pa, fa, n_att, n_first = held["acc"]
    out.parent.mkdir(parents=True, exist_ok=True)
    if define:  # the two accuracies and nothing else
        out.write_text(json.dumps({"arm": arm, "seed": seed, "n_learners": W.N_LEARNERS, "practice_acc": pa, "first_acc": fa,
                                   "attempts": n_att, "first_attempts": n_first}, indent=1) + "\n")
        return
    s = held["s"]
    mine = s["sweep"]["isolates"][ic.at(ic.C_REG)]
    checks = {"isolate share equals patterns' M4N_isolates": mine == held["iso"],
              "mean named equals patterns' M4N_named_mean": s["sweep"]["named_mean"][ic.at(ic.C_REG)] == held["named"],
              "friend lists and classes are those build drew": held["same"],
              "the ask rule's settings are the arm's": (W.ASK_NO_ETA0, W.ASK_DT) == WANT[arm]}
    rec = {"arm": arm, "seed": seed, "n_learners": W.N_LEARNERS, "override": os.environ.get("OVERRIDE", ""),
           "ASK_NO_ETA0": W.ASK_NO_ETA0, "ASK_DT": W.ASK_DT, "seconds": flat.get("seconds"), "run_checks": checks,
           "M4N_isolates": held["iso"], "named_mean_7": held["named"],
           "requests_mean": s["requests_mean"], "requests_none": s["requests_none"], "events": s["events"],
           "event_digest": s["event_digest"], "friendless_share": s["friendless_share"],
           "ask_share_y2": held["ask_share"], "peer_ask_share_y2": held["peer_share"],
           "practice_acc": pa, "first_acc": fa, "attempts": n_att, "first_attempts": n_first,
           "targets": {k: flat.get(k) for k in st.BANDS}}
    why = record_ok(rec)
    if why:  # nothing is written: a held-out statistic could be worked out from the record
        raise SystemExit(f"refused, not saved: {'; '.join(why)}")
    out.write_text(json.dumps(rec, indent=1) + "\n")


def path(stage, arm, seed):
    return RUNS / f"s{stage}-{arm}-seed{seed}.json"


def launch(stage, arm, seed, out=None, define=False):
    out = out or path(stage, arm, seed)
    if out.exists():
        return out
    n = STAGE[stage]["n"]
    env = dict(os.environ, OMP_NUM_THREADS="1", TAG=f"ask-rule-s{stage}-{arm}", **IC().PORTABLE,
               OVERRIDE=",".join([f"N_LEARNERS={n}"] + ARMS[arm]))
    p = subprocess.run([sys.executable, str(Path(__file__).resolve()), "worker", arm, str(seed), str(out)] + (["define"] if define else []),
                       env=env, capture_output=True, text=True)
    if p.returncode != 0 or not out.exists():
        sys.stderr.write(p.stdout[-2000:] + p.stderr[-4000:])
        raise SystemExit(f"run {arm} seed {seed} failed (exit {p.returncode})")
    return out


def stage_arms(stage):
    if stage == 1:
        return list(ARMS)
    f = OUT / "stage1.json"
    if not f.exists():
        raise SystemExit("stage 2 needs stage 1's reading")
    fin = json.loads(f.read_text()).get("finals", {})
    return ["release"] + [c for c in CANDS if c in fin and " FAILS: " not in fin[c]]


def run(stage, jobs):
    IC()  # loaded here, once: two threads loading it at the same moment see a half-made module
    todo = [(a, s) for s in STAGE[stage]["seeds"] for a in stage_arms(stage)]  # a seed's arms before the next seed
    print(f"stage {stage}: {len(todo)} runs, {sum(path(stage, a, s).exists() for a, s in todo)} already saved", flush=True)
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        for i, _ in enumerate(ex.map(lambda t: launch(stage, *t), todo), 1):
            print(f"  run {i} of {len(todo)} saved", flush=True)


# ---------------------------------------------------------------------------------------------------------------
# The reading

def read(stage):
    sys.path.insert(0, str(MODEL))
    import targets as T
    st = ST()
    assert tuple(T.current()["M4N_isolates"]) == BAND
    OUT.mkdir(parents=True, exist_ok=True)
    res_file = OUT / f"stage{stage}.json"

    def stop(verdict, **more):
        res_file.write_text(json.dumps({"study": "ask-rule", "stage": stage, "overall": verdict, **more}, indent=1) + "\n")
        print("VERDICT", verdict)
        return 1
    failed = run_floors()
    if failed:
        return stop(f"FLOOR FAIL: {failed[0]}", floors_failed=failed)
    arms = stage_arms(stage)
    seeds = [s for s in STAGE[stage]["seeds"] if all(path(stage, a, s).exists() for a in arms)]
    if len(seeds) < STAGE[stage]["least"]:
        return stop("NOT RUN TO THE REGISTERED MINIMUM", seeds=seeds)
    runs = {a: [json.loads(path(stage, a, s).read_text()) for s in seeds] for a in arms}
    bad = [f"{a} seed {r['seed']}: {k}" for a, d in runs.items() for r in d for k, ok in r["run_checks"].items() if not ok]
    bad += [f"{a} seed {r['seed']}: N_LEARNERS {r['n_learners']}" for a, d in runs.items() for r in d if r["n_learners"] != STAGE[stage]["n"]]
    bad += [f"{a} seed {r['seed']}: {w}" for a, d in runs.items() for r in d for w in record_ok(r)]
    if "a" in runs:
        bad += [f"control: arm a's help events equal release's on seed {x['seed']}" for x, y in zip(runs["a"], runs["release"])
                if x["event_digest"] == y["event_digest"]]
    if bad:
        return stop(f"RUN CHECK FAIL: {'; '.join(bad)}", run_checks_failed=bad)

    def col(a, k):
        return np.array([r[k] for r in runs[a]], float)
    dfile = OUT / "definition.json"
    d = json.loads(dfile.read_text()) if dfile.exists() else None
    reproduced = bool(d) and all(abs(d[k] - v) <= DEF_TOL for k, v in D0064.items())
    keys, _ = st.FT.fast_keys()
    table, strings, finals, registry = {}, {}, {}, {}
    for a in arms:
        row = {k: dict(zip(("mean", "se"), mean_se(col(a, k)))) for k in
               ("M4N_isolates", "named_mean_7", "requests_mean", "requests_none", "ask_share_y2", "peer_ask_share_y2", "practice_acc", "first_acc")}
        for k in ("H1_bottom", "H1_top"):
            v = [r["targets"].get(k) for r in runs[a]]
            row[k] = {"mean": float(np.mean(v))} if all(st.ok(x) for x in v) else None
        fast = {k: float(np.mean([r["targets"][k] for r in runs[a]])) for k in keys if all(st.ok(r["targets"].get(k)) for r in runs[a])}
        row["fast_targets_mean_outside_band"] = sorted(k for k, v in fast.items() if not st.BANDS[k][0] <= v <= st.BANDS[k][1])
        row["fast_targets_read"] = len(fast)
        table[a] = row
    for c in arms[1:]:
        rows = {k: st.judge([r["targets"][k] for r in runs["release"]], [r["targets"][k] for r in runs[c]], lo, hi, min(6, len(seeds)))  # amendment 1
                for k, (lo, hi) in st.BANDS.items()}
        registry[c] = {g: sorted(k for k, r in rows.items() if r[g]) for g in ("leaves", "enters", "moved", "lost")}
        registry[c]["rows"] = {k: rows[k] for k in sorted(set(sum((registry[c][g] for g in ("leaves", "enters", "moved", "lost")), [])))}
        strings[c] = [v_isolates(c, col(c, "M4N_isolates")), v_requests(c, col(c, "requests_mean"), col("release", "requests_mean")),
                      v_calibration(c, col(c, "named_mean_7")),
                      v_practice(c, col(c, "practice_acc"), col(c, "first_acc"), col("release", "practice_acc"), col("release", "first_acc"), reproduced),
                      st.verdict(c, rows)]
        for k in ("practice_acc", "first_acc", "requests_mean", "M4N_isolates"):
            table[c][k]["paired_d"], table[c][k]["paired_se"] = mean_se(col(c, k) - col("release", k))
        finals[c] = v_final(c, strings[c])
    overall = v_overall(finals) if stage == 1 else "STAGE 2: " + "; ".join(finals.values())
    if len(seeds) < len(STAGE[stage]["seeds"]):  # amendment 1
        overall = f"INTERIM ({len(seeds)} of {len(STAGE[stage]['seeds'])} seeds): {overall}"
    res_file.write_text(json.dumps({"study": "ask-rule", "stage": stage, "n_learners": STAGE[stage]["n"], "seeds": seeds,
                                    "arms": {a: ARMS[a] for a in arms}, "definition": d, "definition_reproduced": reproduced,
                                    "release_inside_practice_range": bool(inside_prac(col("release", "practice_acc"))),
                                    "overall": overall, "finals": finals, "strings": strings, "table": table, "registry": registry},
                                   indent=1) + "\n")
    print(f"stage {stage}, seeds {seeds}; definition reproduced: {reproduced}")
    for a in arms:
        t = table[a]
        print(f"{a:8s} isolates {t['M4N_isolates']['mean']:.3f} ({t['M4N_isolates']['se']:.3f})  named {t['named_mean_7']['mean']:.2f}  "
              f"requests {t['requests_mean']['mean']:.1f}  ask share {t['ask_share_y2']['mean']:.3f}  practice {t['practice_acc']['mean']:.3f}  "
              f"first {t['first_acc']['mean']:.3f}  H1 {t['H1_bottom']} {t['H1_top']}  fast out: {t['fast_targets_mean_outside_band']}")
    for c in arms[1:]:
        for s in strings[c]:
            print("  ", s)
        print("   leaves", registry[c]["leaves"], "enters", registry[c]["enters"], "moved", registry[c]["moved"], "lost", registry[c]["lost"])
        print("  ", finals[c])
    print("VERDICT", overall)
    return 0


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "worker":
        worker(sys.argv[2], int(sys.argv[3]), Path(sys.argv[4]), len(sys.argv) > 5)
    elif what == "floor":
        sys.exit(1 if run_floors() else 0)
    elif what == "define":
        f = OUT / "definition.json"
        launch(1, "release", 0, f, define=True)
        print(f.read_text())
    elif what == "run":
        run(int(sys.argv[2]), int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 2)
    else:
        sys.exit(read(int(sys.argv[2])))
