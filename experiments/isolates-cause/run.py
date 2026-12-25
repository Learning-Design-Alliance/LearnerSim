#!/usr/bin/env python3
"""isolates-cause: why M4N_isolates reads above its band (preregistration.md fixes the question, arms and verdicts).

BASE: the release base as world.py ships it, in the fast world (N_LEARNERS 500), plus each arm's settings.

    python3 experiments/isolates-cause/run.py floor            # the three floors, no simulation (seconds)
    python3 experiments/isolates-cause/run.py smoke            # one small uncounted run: the run checks only
    python3 experiments/isolates-cause/run.py run --phase 1    # floors, 25 runs (saved one by one), the reading
    python3 experiments/isolates-cause/run.py run --phase 2    # 24 runs, only if Q1 "accounts": the single reversals
    python3 experiments/isolates-cause/run.py run --phase 3    # 12 runs, only if Q3 is SHAPE TOO: the WHO_KNOWS arms
    python3 experiments/isolates-cause/run.py read             # the reading from the saved runs

Design. Each run is `patterns.main()` unchanged, in its own process (settings are read at import). The process wraps
two functions to read, never to write: `world.build` (keeps the main world and a copy of its friend lists) and
`patterns.m4_nominations` (when patterns calls it on the main world, the year-2 help events, friend lists and the
log's year-2 help requests are summarised). Only counts leave the process: no per-learner row is written.

What a run stores: the 13 gated fast targets; for thresholds 2 to 40 the mean named and the isolate share; the share
rule's isolate share; the decomposition of the isolates at the registered threshold; peer requests per learner; a
digest of the event counts (the control compares it between arms).

Held-out statistics (amendment 1). M4_density is held out, and in the fast world it is a fixed multiple of the number
of distinct (helper, asker) pairs, hence of the mean named at threshold 1. So the pair count is never stored and
nothing is computed, stored or printed at threshold 1; `sealed_equivalent` refuses a record that holds a held-out
key, a pair count under any of its names, or a sweep that starts below threshold 2 (floor 4 plants each).

Amendment 1 governs: three phases (phase 2 only if Q1 accounts, phase 3 only if Q3 is SHAPE TOO), one verdict per
constant in Q2, and a final verdict that rests on whether requests fell and whether the reverted base is on
calibration, not on Q3 (matching the number named absorbs any fall in volume, so VOLUME ONLY is expected).

Controls. Floor 1: a hand-built class with literal wanted counts, the same counts from the real
`patterns.m4_nominations`, and four planted faults that must each give a wrong count. Floor 2: the refit on pairs with
known counts. Floor 3: every verdict string on a synthetic table with a planted answer, including a reversal that
raises isolates and a share of exactly one half. Run checks on every run: this file's isolate share at the registered
threshold equals patterns' own M4N_isolates; the friend lists are those `build` drew; no isolate falls outside the
three categories unless WHO_KNOWS is on. Control: reverting C4_ETA0 (draw-free) leaves the event counts identical.
Floor 4: the refusal of a record from which a held-out statistic could be worked out.

Not covered: full size (1,500 learners); any base but this commit's; which of two opposed constants "caused" a net
change (the single reversals need not add up); whether 7 events is the right meaning of a nomination (the source has
no event count). No held-out statistic is read: every stored key is checked against checks/sealed_keys.

What went wrong: (filled in after the run)
"""
from __future__ import annotations

import argparse
import hashlib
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
OUT = HERE / "out"
RUNS = OUT / "runs"

N_FAST = 500
C_REG = 7          # patterns.M4_C as registered; checked against the module in every run
C_FIRST = 2        # the lowest threshold computed: threshold 1 would give a held-out statistic (amendment 1)
C_MAX = 40         # the highest threshold stored per run
C_SHOWN = 12       # the highest threshold in the reading
DENY = {"pairs", "M4_ties", "ties", "edges", "density"}  # names a pair count or the density could be stored under
SOURCE_NAMED = 2.47             # the source's mean named (2026-10-31 harness review)
NAMED_FLAG = (2.0, 3.0)         # that review's flag range for M4N_named_mean
BAND = (0.02, 0.10)             # M4N_isolates's band; checked against targets.current() in the reading
T12, T6 = 2.201, 2.571          # two-sided .05 critical values of t at 11 and 5 degrees of freedom
MIN_ISOLATES = 30

S12 = list(range(20, 32))
S6 = S12[:6]
S1 = S12[:1]
PRACTICE_OFF = ["ATT_ETA0=0.0", "C4S_DIAG=0", "C4_ETA0=0.0", "ASK_DT=0.0", "G_LESSON=0.35", "G_PRACTICE=0.04",
                "G9_M1_S1=30.0"]  # checked against fast_tier.PRACTICE_OFF in the reading
SINGLES = {"ATT_ETA0": "revert_ATT_ETA0", "ASK_DT": "revert_ASK_DT", "G_LESSON": "revert_G_LESSON",
           "G_PRACTICE+G9_M1_S1": "revert_G_PRACTICE_G9_M1_S1"}  # constant(s) -> arm (amendment 1 pools the last two)
ARMS = {
    "release": ([], S12),
    "revert_all": (PRACTICE_OFF, S12),
    "revert_ATT_ETA0": (["ATT_ETA0=0.0"], S6),
    "revert_ASK_DT": (["ASK_DT=0.0"], S6),
    "revert_G_LESSON": (["G_LESSON=0.35"], S6),
    "revert_G_PRACTICE_G9_M1_S1": (["G_PRACTICE=0.04", "G9_M1_S1=30.0"], S6),
    "revert_C4_ETA0": (["C4S_DIAG=0", "C4_ETA0=0.0"], S1),
    "who_tie": (["WHO_KNOWS=0.2"], S6),
    "who_ask": (["WHO_KNOWS=0.2", "WHO_FORM=ask"], S6),
}
PHASES = {1: ["release", "revert_all", "revert_C4_ETA0"], 2: list(SINGLES.values()), 3: ["who_tie", "who_ask"]}
PORTABLE = {"NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR", "OPENBLAS_CORETYPE": "Haswell"}


# ---------------------------------------------------------------------------------------------------------------
# Counting: written here from the definition, and compared with patterns.m4_nominations in floor 1 and in every run.

def pair_counts(ev):
    """(helper, asker) pairs and how many events each has; an event of a learner with themself is dropped."""
    ev = np.asarray(ev, int).reshape(-1, 2)
    ev = ev[ev[:, 0] != ev[:, 1]]
    if not len(ev):
        return np.empty((0, 2), int), np.empty(0, int)
    return np.unique(ev, axis=0, return_counts=True)


def tied_at(pairs, counts, n, c, fault=None):
    """Who is tied at threshold c: names at least one helper (out) or is named by at least one asker (in).
    `fault` plants one error for floor 1; None is the definition."""
    keep = counts > c if fault == "strict" else counts >= c
    nom = pairs[keep]
    helper, asker = nom[:, 0], nom[:, 1]
    names = np.bincount(asker, minlength=n)       # how many helpers each asker names
    named = np.bincount(helper, minlength=n)      # by how many askers each helper is named
    tied = names > 0 if fault == "out_only" else (names > 0) | (named > 0)
    return tied, names, named


def class_mean(x, cls):
    """The mean of x within each class, averaged over classes (as patterns reads the isolate share)."""
    return float(np.mean([np.mean(x[cls == c]) for c in np.unique(cls)]))


def decompose(friends, cls, pairs, counts, asked_any, c, fault=None):
    """The isolates at threshold c, split (exclusive, in this order):
    A friendless and in no event; B has friends, made no peer request (B1 asked nobody at all, B2 asked only the
    teacher or system); C has friends, made a peer request, under c with every helper (C1 under c in all, C2 c or more
    in all); other (a friendless learner in an event: possible only with WHO_KNOWS)."""
    n = len(cls)
    if fault == "swap":  # planted: the asker read as the helper
        pairs = pairs[:, ::-1]
    tied, _, _ = tied_at(pairs, counts, n, c, fault)
    iso = ~tied
    has_friends = (np.asarray(friends) >= 0).any(1)
    made = np.bincount(pairs[:, 1], weights=counts, minlength=n)     # peer requests made (as asker)
    took = np.bincount(pairs[:, 0], weights=counts, minlength=n)     # peer requests received (as helper)
    if fault == "no_friend_gate":
        has_friends = np.ones(n, bool)
    a = iso & ~has_friends & (made == 0) & (took == 0)
    b = iso & has_friends & (made == 0)
    cc = iso & has_friends & (made > 0)
    other = iso & ~(a | b | cc)
    return {"isolates": int(iso.sum()), "A": int(a.sum()), "B": int(b.sum()), "B1": int((b & ~asked_any).sum()),
            "B2": int((b & asked_any).sum()), "C": int(cc.sum()), "C1": int((cc & (made < c)).sum()),
            "C2": int((cc & (made >= c)).sum()), "other": int(other.sum()),
            "isolates_asked_by_a_friend": int((iso & (took > 0)).sum()),
            "isolate_share": class_mean(iso, cls)}


def at(c):
    """Where threshold c sits in a per-threshold list (the lists start at C_FIRST)."""
    assert C_FIRST <= c, f"threshold {c} is below {C_FIRST}: not computed (amendment 1)"
    return c - C_FIRST


def sweep(cls, pairs, counts, c_max=C_MAX):
    """For thresholds C_FIRST..c_max: mean named per learner, the share naming nobody, never named, and the isolate
    share. Threshold 1 is never computed (the mean named there gives a held-out statistic)."""
    n = len(cls)
    out = {"first_threshold": C_FIRST, "named_mean": [], "named_none": [], "never_named": [], "isolates": []}
    for c in range(C_FIRST, c_max + 1):
        tied, names, named = tied_at(pairs, counts, n, c)
        out["named_mean"].append(float(names.mean()))
        out["named_none"].append(float(np.mean(names == 0)))
        out["never_named"].append(float(np.mean(named == 0)))
        out["isolates"].append(class_mean(~tied, cls))
    return out


def share_rule(cls, pairs, counts, target=SOURCE_NAMED):
    """The isolate share under the share rule (j named when j gave at least a share q of the asker's events), q
    bisected to `target` named on average, as patterns' M4N_share_* does."""
    n = len(cls)
    total = np.bincount(pairs[:, 1], weights=counts, minlength=n)
    share = counts / total[pairs[:, 1]]
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if np.sum(share >= mid) / n > target else (lo, mid)
    nom = pairs[share >= hi]
    tied = np.zeros(n, bool)
    tied[nom[:, 0]] = True
    tied[nom[:, 1]] = True
    return {"q": float(hi), "named_mean": float(len(nom) / n), "isolates": class_mean(~tied, cls)}


def at_threshold(values, c):
    """A per-threshold list (it starts at threshold C_FIRST) read at a real threshold c, linear between whole
    thresholds, held at the ends."""
    c = min(max(float(c), float(C_FIRST)), float(C_FIRST + len(values) - 1))
    lo = int(math.floor(c))
    hi = min(lo + 1, C_FIRST + len(values) - 1)
    return values[lo - C_FIRST] + (values[hi - C_FIRST] - values[lo - C_FIRST]) * (c - lo)


def refit(named_mean, isolates, target=SOURCE_NAMED):
    """The isolate share at the threshold where the mean named equals `target`: linear between the two whole
    thresholds that bracket it. The lists start at threshold C_FIRST and named_mean falls as the threshold rises.
    Returns (isolate share, real threshold, flag): flag "unreachable" when even threshold C_FIRST names fewer (the
    value there is returned), "beyond" when the last stored threshold still names more."""
    if named_mean[0] < target:
        return isolates[0], float(C_FIRST), "unreachable"
    k = max(i for i, m in enumerate(named_mean) if m >= target)
    if k == len(named_mean) - 1:
        return isolates[k], float(k + C_FIRST), "beyond"
    m0, m1 = named_mean[k], named_mean[k + 1]
    f = (m0 - target) / (m0 - m1) if m0 > m1 else 0.0
    return isolates[k] + (isolates[k + 1] - isolates[k]) * f, k + C_FIRST + f, "ok"


def sealed_equivalent(rec, is_sealed):
    """Why a run's record may not be saved: a held-out key or a name a pair count could hide under, at any depth, or
    a sweep that starts below threshold C_FIRST. Empty when the record is clean."""
    why = []

    def walk(x, path):
        if isinstance(x, dict):
            for k, v in x.items():
                if is_sealed(k) or k in DENY:
                    why.append(f"{path}/{k}")
                if k == "sweep" and isinstance(v, dict):
                    lists = [v[q] for q in ("named_mean", "named_none", "never_named", "isolates") if q in v]
                    if v.get("first_threshold") != C_FIRST or any(len(q) != C_MAX - C_FIRST + 1 for q in lists):
                        why.append(f"{path}/{k}: does not start at threshold {C_FIRST}")
                walk(v, f"{path}/{k}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, f"{path}[{i}]")
    walk(rec, "")
    return why


def summarise(friends, cls, ev, asked_any, c=C_REG):
    cls = np.asarray(cls)
    n = len(cls)
    pairs, counts = pair_counts(ev)
    made = np.bincount(pairs[:, 1], weights=counts, minlength=n)
    has_friends = (np.asarray(friends) >= 0).any(1)
    digest = hashlib.sha256(np.ascontiguousarray(np.column_stack([pairs, counts]).astype(np.int64)).tobytes())
    return {"n": int(n), "classes": int(len(np.unique(cls))), "events": int(counts.sum()),
            "event_digest": digest.hexdigest()[:16],
            "friendless_share": float(np.mean(~has_friends)),
            "friends_mean": float((np.asarray(friends) >= 0).sum(1).mean()),
            "requests_mean": float(made.mean()), "requests_median": float(np.median(made)),
            "requests_none": float(np.mean(made == 0)),
            "requests_mean_with_friends": float(made[has_friends].mean()) if has_friends.any() else float("nan"),
            "asked_anyone_y2": float(np.mean(asked_any)),
            "sweep": sweep(cls, pairs, counts), "share_rule": share_rule(cls, pairs, counts) if len(pairs) else None,
            "decomposition": decompose(friends, cls, pairs, counts, np.asarray(asked_any, bool), c)}


# ---------------------------------------------------------------------------------------------------------------
# Verdict rules (preregistration.md section 7). Every quantity is signed.

def tstat(x):
    x = np.asarray(x, float)
    m, sd = x.mean(), x.std(ddof=1)
    if sd == 0:
        return 0.0 if m == 0 else math.copysign(math.inf, m)
    return float(m / (sd / math.sqrt(len(x))))


def mean_se(x):
    x = np.asarray(x, float)
    return float(x.mean()), (float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else float("nan"))


def v_reproduced(i_rel, tc=T12):
    m, se = mean_se(i_rel)
    return None if m - tc * se > BAND[1] else "NOT REPRODUCED: M4N_isolates is not above its band on these seeds"


def v_q1(i_rel, i_rev, tc=T12):
    i_rel, i_rev = np.asarray(i_rel, float), np.asarray(i_rev, float)
    t = tstat((i_rel - i_rev) - 0.5 * (i_rel - BAND[1]))
    if t >= tc:
        m, se = mean_se(i_rev)
        return ("Q1 D0064 ACCOUNTS FOR THE EXCESS: reverted whole, M4N_isolates is at or below .10"
                if m + tc * se <= BAND[1] else "Q1 D0064 ACCOUNTS FOR MOST OF THE EXCESS; NOT SHOWN TO CLEAR IT")
    if t <= -tc:
        return "Q1 D0064 DOES NOT ACCOUNT FOR MOST OF THE EXCESS"
    return "Q1 NOT SETTLED: D0064's share of the excess"


def q1_accounts(q1):
    return q1.startswith("Q1 D0064 ACCOUNTS")


def v_q2(q1, i_rel, i_rev, singles, tc=T6):
    """One string per constant. singles: {constant: its arm's isolate share per seed}, on the seeds of i_rel, i_rev."""
    if not q1_accounts(q1):
        return ["Q2 NOT ASKED: D0064 does not account for most of the excess"]
    i_rel, i_rev = np.asarray(i_rel, float), np.asarray(i_rev, float)
    out = []
    for k, v in singles.items():
        v = np.asarray(v, float)
        t = tstat((i_rel - v) - 0.5 * (i_rel - i_rev))
        s = (f"Q2 {k} UNDOES MOST OF D0064'S EFFECT ALONE" if t >= tc else
             f"Q2 {k} DOES NOT UNDO HALF OF IT ALONE" if t <= -tc else f"Q2 {k} NOT SETTLED")
        out.append(s + ("; RAISES ISOLATES" if tstat(v - i_rel) >= tc else ""))
    return out


def v_q3(named_mean, j, unreachable, tc=T12):
    """(note or None, J's verdict). The note says the release's mean named at the registered threshold is inside the
    review's range; it is reported beside J's verdict and decides nothing (amendment 1)."""
    m = float(np.mean(named_mean))
    note = ("Q3 ON CALIBRATION: the count rule names the source's number on the release"
            if NAMED_FLAG[0] <= m <= NAMED_FLAG[1] else None)
    if 2 * int(np.sum(unreachable)) >= len(unreachable):
        return note, "Q3 UNREACHABLE: no threshold from 2 up names 2.47 on the release"
    mj, se = mean_se(j)
    if mj + tc * se <= BAND[1]:
        return note, ("Q3 VOLUME ONLY: at the source's mean named the isolate share is at or below .10 (expected; "
                      "does not show the measure is at fault)")
    if mj - tc * se > BAND[1]:
        return note, "Q3 SHAPE TOO: above .10 even at the source's mean named"
    return note, "Q3 NOT SETTLED: the isolate share at the source's mean named"


def v_requests(req_rel, req_rev, tc=T12):
    """Signed: peer requests per learner on the release minus those with D0064 reverted, paired by seed."""
    t = tstat(np.asarray(req_rel, float) - np.asarray(req_rev, float))
    return "REQUESTS FELL UNDER D0064" if t <= -tc else "REQUESTS NOT SHOWN TO FALL UNDER D0064"


def v_reverted_base(named_mean_rev):
    m = float(np.mean(named_mean_rev))
    return "REVERTED BASE ON CALIBRATION" if NAMED_FLAG[0] <= m <= NAMED_FLAG[1] else "REVERTED BASE OFF CALIBRATION"


D_NAMES = {"A": "A friendless", "B": "B have friends, no peer request", "C": "C asked a friend, under the threshold"}


def v_d(decs):
    """decs: one decomposition per seed."""
    tot = sum(d["isolates"] for d in decs)
    if tot < MIN_ISOLATES:
        return "UNANSWERABLE: too few isolates to decompose"
    need = math.ceil(len(decs) * 10 / 12)
    for k in "ABC":
        pooled = sum(d[k] for d in decs) / tot
        seeds = sum(1 for d in decs if d["isolates"] and d[k] / d["isolates"] >= 0.5)
        if pooled >= 0.5 and seeds >= need:
            return f"D MOST ISOLATES: {D_NAMES[k]}"
    return "D NO CATEGORY HOLDS HALF"


def v_who(form, i, tc=T6):
    m, se = mean_se(i)
    if m < BAND[0]:
        return f"WHO_KNOWS {form} TAKES IT BELOW"
    if m + tc * se <= BAND[1]:
        return f"WHO_KNOWS {form} BRINGS M4N_isolates INTO ITS BAND"
    if m - tc * se > BAND[1]:
        return f"WHO_KNOWS {form} LEAVES IT ABOVE"
    return f"WHO_KNOWS {form} NOT SETTLED"


def v_final(q1, requests, reverted, j):
    """Amendment 1's table. Where Q1 accounts, J does not enter: matching the number named absorbs any fall in
    volume, so VOLUME ONLY cannot tell the asking rule from the measure."""
    if "NOT SETTLED" in q1:
        return "NOT SETTLED"
    if q1_accounts(q1):
        if requests != "REQUESTS FELL UNDER D0064":
            return "NOT SETTLED: the reversal clears the excess but requests are not shown to fall"
        if reverted == "REVERTED BASE ON CALIBRATION":
            return ("THE ASKING RULE: D0064 lowered peer requests, and with it reverted the threshold names the "
                    "source's number")
        return "BOTH: D0064 lowered peer requests, and the threshold misses the source's number even with it reverted"
    if j.startswith("Q3 VOLUME ONLY"):
        return "THRESHOLD OFF FOR TODAY'S VOLUME, NOT THROUGH D0064"
    if j.startswith("Q3 SHAPE TOO"):
        return "NEITHER: the shape of the help network"
    return "NOT SETTLED"


# ---------------------------------------------------------------------------------------------------------------
# Floors

def floor_world(n):
    """One hand-built class (learners 0-24); everyone else is friendless and in no event.
    Friends: 0-1, 0-2, 2-3, 5-6, 7-8, 9-10. Events (helper, asker): 1 helps 0 seven times; 0 helps 2 four times and
    3 helps 2 four times; 2 helps 3 six times; 8 helps 7 nine times; 10 helps 9 seven times. 5 asked the teacher only;
    6 asked nobody."""
    cls = np.repeat(np.arange(n // 25), 25)
    fl = {0: [1, 2], 1: [0], 2: [0, 3], 3: [2], 5: [6], 6: [5], 7: [8], 8: [7], 9: [10], 10: [9]}
    friends = np.full((n, 12), -1)
    for i, f in fl.items():
        friends[i, :len(f)] = f
    ev = np.array([[1, 0]] * 7 + [[0, 2]] * 4 + [[3, 2]] * 4 + [[2, 3]] * 6 + [[8, 7]] * 9 + [[10, 9]] * 7)
    asked = np.zeros(n, bool)
    asked[[0, 2, 3, 5, 7, 9]] = True
    return friends, cls, ev, asked


def floor1():
    """The decomposition and the thresholds against hand counts, the real function, and four planted faults."""
    import types
    sys.path.insert(0, str(MODEL))
    import patterns as P
    import world as W
    n = W.N_LEARNERS
    n_cls = n // 25
    friends, cls, ev, asked = floor_world(n)
    pairs, counts = pair_counts(ev)
    rows = []

    def check(name, ok, detail=""):
        rows.append({"check": name, "ok": bool(ok), "detail": detail})

    # By hand, class 0 at threshold 7: 0 names 1 (7), 7 names 8 (9), 9 names 10 (7): six tied, 19 isolates.
    # 4 and 11-24 are friendless (15, A); 6 asked nobody (B1); 5 asked the teacher (B2); 3 made 6 requests (C1);
    # 2 made 8, four to each of two helpers (C2). Every other class: 25 friendless isolates.
    d = decompose(friends, cls, pairs, counts, asked, 7)
    rest = (n_cls - 1) * 25
    want = {"isolates": 19 + rest, "A": 15 + rest, "B": 2, "B1": 1, "B2": 1, "C": 2, "C1": 1, "C2": 1, "other": 0,
            "isolates_asked_by_a_friend": 2}
    check("decomposition at 7 equals the hand counts", all(d[k] == v for k, v in want.items()),
          str({k: d[k] for k in want}))
    # Class 0's isolates at each threshold, by hand: 4 and 6 tie 2 with 3 (17); 7 gives 19; 8 unties 0-1 and 9-10
    # (23); 10 unties 7-8 (25).
    hand = {4: 17, 6: 17, 7: 19, 8: 23, 10: 25}
    old = P.M4_C
    try:
        for c, k in hand.items():
            w_share = (k / 25 + (n_cls - 1) * 1.0) / n_cls
            mine = class_mean(~tied_at(pairs, counts, n, c)[0], cls)
            P.M4_C = c
            real = P.m4_nominations(types.SimpleNamespace(help_edges=[ev], cls=cls, friends=friends))["M4N_isolates"]
            check(f"threshold {c}: {k} of 25 isolates in the built class, here and in patterns.m4_nominations",
                  abs(mine - w_share) < 1e-12 and abs(real - w_share) < 1e-12, f"here {mine!r} patterns {real!r}")
    finally:
        P.M4_C = old
    sw = sweep(cls, pairs, counts)
    check("mean named at 7 is 3 names over all learners", abs(sw["named_mean"][at(7)] - 3 / n) < 1e-15)
    check("the sweep starts at threshold 2", sw["first_threshold"] == 2 and len(sw["isolates"]) == C_MAX - 1)
    # Planted faults: each must move a hand count.
    caught = {}
    for fault, key, hand_v in (("strict", "isolates", 19 + rest), ("out_only", "isolates", 19 + rest),
                               ("swap", "C1", 1), ("no_friend_gate", "A", 15 + rest)):
        got = decompose(friends, cls, pairs, counts, asked, 7, fault)[key]
        caught[fault] = got != hand_v
        check(f"planted fault '{fault}' gives a wrong {key}", got != hand_v, f"{got} against {hand_v}")
    return rows


def floor2():
    """The refit on fifty pairs who ask each other 2, 4, 6, 8 or 10 times (ten pairs each), in four classes of 25."""
    n = 100
    cls = np.repeat(np.arange(4), 25)
    ev = []
    for p in range(50):
        v = (2, 4, 6, 8, 10)[p // 10]
        ev += [[2 * p, 2 * p + 1]] * v + [[2 * p + 1, 2 * p]] * v
    pairs, counts = pair_counts(np.array(ev))
    sw = sweep(cls, pairs, counts, 12)
    rows = []

    def check(name, ok, detail=""):
        rows.append({"check": name, "ok": bool(ok), "detail": detail})
    # By hand: at threshold c the pairs with v >= c name each other, so mean named is their share and the isolate
    # share is the rest. Pooled over the four equal classes the class average equals the pooled share.
    hand_named = [1.0, 0.8, 0.8, 0.6, 0.6, 0.4, 0.4, 0.2, 0.2, 0.0, 0.0]
    check("mean named at thresholds 2-12 equals the hand values",
          all(abs(a - b) < 1e-12 for a, b in zip(sw["named_mean"], hand_named)), str(sw["named_mean"]))
    check("isolate share at thresholds 2-12 is one minus it",
          all(abs(a - (1 - b)) < 1e-12 for a, b in zip(sw["isolates"], hand_named)), str(sw["isolates"]))
    # Refit to .5: thresholds 6 (named .6, isolates .4) and 7 (.4, .6) bracket it; halfway gives .5 at 6.5.
    j, c, flag = refit(sw["named_mean"], sw["isolates"], 0.5)
    check("refit to a mean of .5 gives an isolate share of .5 at threshold 6.5",
          abs(j - 0.5) < 1e-12 and abs(c - 6.5) < 1e-12 and flag == "ok", f"{j} {c} {flag}")
    j, c, flag = refit(sw["named_mean"], sw["isolates"], SOURCE_NAMED)
    check("a target above the reachable mean is flagged unreachable", flag == "unreachable" and j == 0.0)
    check("a real threshold reads between whole ones (2.5 -> .1)", abs(at_threshold(sw["isolates"], 2.5) - 0.1) < 1e-12)
    check("a real threshold under 2 is held at 2", at_threshold(sw["isolates"], 0.7) == sw["isolates"][0] == 0.0)
    # Sixty of 100 name someone at 5 (pairs asking 6, 8 or 10 times); a target of .7 lies between thresholds 4 and 5.
    j, c, flag = refit(sw["named_mean"], sw["isolates"], 0.7)
    check("refit to a mean of .7 gives an isolate share of .3 at threshold 4.5",
          abs(j - 0.3) < 1e-12 and abs(c - 4.5) < 1e-12 and flag == "ok", f"{j} {c} {flag}")
    return rows


def floor3():
    """Every verdict string on a table with a planted answer. Seed effects are shared by the arms of a seed (SD .022),
    with independent noise of .006 on each arm."""
    rng = np.random.default_rng(20261225)
    rows = []

    def check(name, got, want):
        rows.append({"check": name, "ok": got == want, "detail": str(got)})

    def arm(level, n, e):
        return level + e[:n] + rng.normal(0, 0.006, n)
    e = rng.normal(0, 0.022, 12)
    rel = arm(0.20, 12, e)
    check("release above the band is read as reproduced", v_reproduced(rel), None)
    check("release at the band's edge is not reproduced", v_reproduced(np.tile([0.08, 0.12], 6)),
          "NOT REPRODUCED: M4N_isolates is not above its band on these seeds")
    q1_all = v_q1(rel, arm(0.04, 12, e))
    check("Q1 plant: the reversal clears the excess", q1_all,
          "Q1 D0064 ACCOUNTS FOR THE EXCESS: reverted whole, M4N_isolates is at or below .10")
    q1_most = v_q1(rel, arm(0.125, 12, e))
    check("Q1 plant: three quarters of the excess", q1_most,
          "Q1 D0064 ACCOUNTS FOR MOST OF THE EXCESS; NOT SHOWN TO CLEAR IT")
    # mean .095 with SE .0045: the mean is under .10 and the mean plus 2.201 SE (.105) is not
    check("Q1 plant: the mean is under .10 and its interval is not", v_q1(rel, np.tile([0.08, 0.11], 6)),
          "Q1 D0064 ACCOUNTS FOR MOST OF THE EXCESS; NOT SHOWN TO CLEAR IT")
    q1_no = v_q1(rel, arm(0.20, 12, e))
    check("Q1 plant: no effect", q1_no, "Q1 D0064 DOES NOT ACCOUNT FOR MOST OF THE EXCESS")
    check("Q1 plant: the reversal raises isolates (an unsigned rule would call it an effect)",
          v_q1(rel, arm(0.30, 12, e)), "Q1 D0064 DOES NOT ACCOUNT FOR MOST OF THE EXCESS")
    q1_open = v_q1(rel, 0.5 * (rel + BAND[1]))
    check("Q1 plant: exactly half the excess", q1_open, "Q1 NOT SETTLED: D0064's share of the excess")

    r6, v6 = rel[:6], arm(0.04, 6, e)
    ks = list(SINGLES)
    plant = {ks[0]: arm(0.01, 6, e), ks[1]: arm(0.32, 6, e), ks[2]: r6 - 0.5 * (r6 - v6), ks[3]: arm(0.20, 6, e)}
    check("Q2 is not asked when Q1 does not account", v_q2(q1_no, r6, v6, plant),
          ["Q2 NOT ASKED: D0064 does not account for most of the excess"])
    check("Q2 plant: one carries it, one raises, one at exactly half, one flat: a verdict each",
          v_q2(q1_all, r6, v6, plant),
          ["Q2 ATT_ETA0 UNDOES MOST OF D0064'S EFFECT ALONE", "Q2 ASK_DT DOES NOT UNDO HALF OF IT ALONE; RAISES ISOLATES",
           "Q2 G_LESSON NOT SETTLED", "Q2 G_PRACTICE+G9_M1_S1 DOES NOT UNDO HALF OF IT ALONE"])
    check("Q2 plant: two constants each carry more than half",
          v_q2(q1_most, r6, v6, {ks[0]: arm(0.09, 6, e), ks[2]: arm(0.09, 6, e)}),
          ["Q2 ATT_ETA0 UNDOES MOST OF D0064'S EFFECT ALONE", "Q2 G_LESSON UNDOES MOST OF D0064'S EFFECT ALONE"])

    low = np.full(12, 1.57)
    ok = np.zeros(12, bool)
    vol = "Q3 VOLUME ONLY: at the source's mean named the isolate share is at or below .10 (expected; does not show " \
          "the measure is at fault)"
    shape = "Q3 SHAPE TOO: above .10 even at the source's mean named"
    cal = "Q3 ON CALIBRATION: the count rule names the source's number on the release"
    check("Q3 plant: in band at the source's mean named", v_q3(low, arm(0.05, 12, e), ok), (None, vol))
    check("Q3 plant: above band at the source's mean named", v_q3(low, arm(0.20, 12, e), ok), (None, shape))
    q3_open = v_q3(low, np.tile([0.08, 0.12], 6), ok)
    check("Q3 plant: straddles the edge", q3_open,
          (None, "Q3 NOT SETTLED: the isolate share at the source's mean named"))
    check("Q3 plant: mean named inside 2.0-3.0 is a note beside J's verdict, not SHAPE TOO",
          v_q3(np.full(12, 2.4), arm(0.05, 12, e), ok), (cal, vol))
    check("Q3 plant: on calibration and above band", v_q3(np.full(12, 2.4), arm(0.20, 12, e), ok), (cal, shape))
    q3_un = v_q3(low, arm(0.05, 12, e), np.arange(12) < 6)
    check("Q3 plant: unreachable on half the seeds", q3_un,
          (None, "Q3 UNREACHABLE: no threshold from 2 up names 2.47 on the release"))

    fell, not_fell = "REQUESTS FELL UNDER D0064", "REQUESTS NOT SHOWN TO FALL UNDER D0064"
    req = 6 + 20 * e
    check("requests plant: fewer on the release", v_requests(req, req + 8 + rng.normal(0, 0.5, 12)), fell)
    check("requests plant: the same", v_requests(req, req + np.tile([0.5, -0.5], 6)), not_fell)
    check("requests plant: more on the release (an unsigned rule would call it a fall)",
          v_requests(req + 8 + rng.normal(0, 0.5, 12), req), not_fell)
    on, off = "REVERTED BASE ON CALIBRATION", "REVERTED BASE OFF CALIBRATION"
    check("reverted base plant: names 2.4", v_reverted_base(np.full(12, 2.4)), on)
    check("reverted base plant: names 1.6", v_reverted_base(np.full(12, 1.6)), off)
    check("reverted base plant: names 3.4", v_reverted_base(np.full(12, 3.4)), off)

    def dec(a, b, c, other=0):
        return {"isolates": a + b + c + other, "A": a, "B": b, "C": c, "other": other}
    check("D plant: most asked a friend", v_d([dec(3, 2, 10)] * 12), "D MOST ISOLATES: C asked a friend, under the threshold")
    check("D plant: most friendless", v_d([dec(10, 2, 3)] * 12), "D MOST ISOLATES: A friendless")
    check("D plant: most made no peer request", v_d([dec(2, 10, 3)] * 12),
          "D MOST ISOLATES: B have friends, no peer request")
    check("D plant: pooled half but only 6 of 12 seeds", v_d([dec(1, 1, 20)] * 6 + [dec(5, 5, 4)] * 6),
          "D NO CATEGORY HOLDS HALF")
    check("D plant: thirds", v_d([dec(5, 5, 5)] * 12), "D NO CATEGORY HOLDS HALF")
    check("D plant: too few", v_d([dec(1, 0, 1)] * 12), "UNANSWERABLE: too few isolates to decompose")

    check("WHO plant: into the band", v_who("tie", arm(0.05, 6, e)), "WHO_KNOWS tie BRINGS M4N_isolates INTO ITS BAND")
    check("WHO plant: above", v_who("tie", arm(0.20, 6, e)), "WHO_KNOWS tie LEAVES IT ABOVE")
    check("WHO plant: below", v_who("ask", arm(0.005, 6, np.zeros(12))), "WHO_KNOWS ask TAKES IT BELOW")
    check("WHO plant: straddles", v_who("ask", np.tile([0.08, 0.12], 3)), "WHO_KNOWS ask NOT SETTLED")

    asking = "THE ASKING RULE: D0064 lowered peer requests, and with it reverted the threshold names the source's number"
    both = "BOTH: D0064 lowered peer requests, and the threshold misses the source's number even with it reverted"
    open_req = "NOT SETTLED: the reversal clears the excess but requests are not shown to fall"
    for name, q1, rq, rv, j, want in (
            ("accounts, requests fell, reverted base on calibration", q1_all, fell, on, vol, asking),
            ("most, requests fell, on calibration", q1_most, fell, on, vol, asking),
            ("accounts, fell, on calibration, J above band (J does not enter)", q1_all, fell, on, shape, asking),
            ("accounts, fell, on calibration, J unreachable (J does not enter)", q1_all, fell, on, q3_un[1], asking),
            ("accounts, requests fell, reverted base off calibration", q1_all, fell, off, vol, both),
            ("accounts, requests not shown to fall", q1_all, not_fell, on, vol, open_req),
            ("accounts, requests not shown to fall, off calibration", q1_all, not_fell, off, vol, open_req),
            ("does not, volume only", q1_no, fell, on, vol, "THRESHOLD OFF FOR TODAY'S VOLUME, NOT THROUGH D0064"),
            ("does not, shape too", q1_no, not_fell, off, shape, "NEITHER: the shape of the help network"),
            ("does not, unreachable (not read as SHAPE TOO)", q1_no, fell, on, q3_un[1], "NOT SETTLED"),
            ("does not, J open", q1_no, fell, on, q3_open[1], "NOT SETTLED"),
            ("Q1 open", q1_open, fell, on, vol, "NOT SETTLED")):
        check(f"final plant: {name}", v_final(q1, rq, rv, j), want)
    return rows


def floor4():
    """A record from which a held-out statistic could be worked out is refused; the clean record is not."""
    sys.path.insert(0, str(ROOT / "checks"))
    import sealed_keys as SK
    friends, cls, ev, asked = floor_world(100)
    clean = {"arm": "release", "fast_targets": {"P9_testing": 0.4}, **summarise(friends, cls, ev, asked)}
    rows = []
    held_out = "M4_" + "density"  # the held-out name, planted with no value beside it
    assert SK.is_sealed(held_out)

    def check(name, ok, detail=""):
        rows.append({"check": name, "ok": bool(ok), "detail": str(detail)})
    check("the clean record passes", sealed_equivalent(clean, SK.is_sealed) == [], sealed_equivalent(clean, SK.is_sealed))
    check("no pair count and no threshold 1 in the clean record",
          "pairs" not in clean and clean["sweep"]["first_threshold"] == 2 and len(clean["sweep"]["named_mean"]) == 39)
    check("planted: a pair count is refused", sealed_equivalent({**clean, "pairs": 3}, SK.is_sealed) == ["/pairs"])
    check("planted: the same count under the patterns key is refused",
          sealed_equivalent({**clean, "extra": {"M4_ties": 3}}, SK.is_sealed) == ["/extra/M4_ties"])
    check("planted: a held-out key nested in the fast targets is refused",
          sealed_equivalent({**clean, "fast_targets": {"P9_testing": 0.4, held_out: None}}, SK.is_sealed)
          == [f"/fast_targets/{held_out}"])
    from_one = {k: ([0.0] + v if isinstance(v, list) else 1) for k, v in clean["sweep"].items()}
    check("planted: a sweep that starts at threshold 1 is refused",
          len(sealed_equivalent({**clean, "sweep": from_one}, SK.is_sealed)) == 1)
    try:
        at(1)
        check("threshold 1 cannot be read", False)
    except AssertionError:
        check("threshold 1 cannot be read", True)
    return rows


def run_floors(write=True):
    res = {"floor 1 (decomposition, thresholds, planted faults)": floor1(),
           "floor 2 (refit)": floor2(), "floor 3 (verdict rules)": floor3(),
           "floor 4 (held-out refusal)": floor4()}
    failed = [f"{name}: {r['check']} ({r['detail']})" for name, rows in res.items() for r in rows if not r["ok"]]
    n = sum(len(rows) for rows in res.values())
    if write:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "floor.json").write_text(json.dumps({"checks": n, "failed": failed, "floors": res}, indent=1) + "\n")
    print(f"FLOORS: {n - len(failed)} of {n} checks pass")
    for f in failed:
        print("  FAILED", f)
    return failed


# ---------------------------------------------------------------------------------------------------------------
# One run (in its own process: settings are read when world.py is imported)

def worker(arm: str, seed: int, out: Path) -> None:
    sys.path.insert(0, str(MODEL))
    sys.path.insert(0, str(ROOT / "checks"))
    os.chdir(MODEL)
    import patterns as P
    import world as W
    import sealed_keys as SK
    import fast_tier as FT
    assert P.M4_C == C_REG, f"patterns.M4_C is {P.M4_C}, the study is written for {C_REG}"
    held = {}
    build0, m40 = W.build, P.m4_nominations

    def build(seed_):
        w = build0(seed_)
        if "w" not in held:  # the first world built is the main one
            held.update(w=w, friends0=w.friends.copy(), cls0=w.cls.copy())
        return w

    def m4(w, q=None):
        res = m40(w, q)
        if w is held.get("w") and "summary" not in held:
            n = W.N_LEARNERS
            asked = np.zeros(n, bool)
            for who, day, ask in zip(w.log["learner"], w.log["day"], w.log["ask"]):
                m = (np.asarray(day) >= W.SUMMER_AT) & (np.asarray(ask) > 0)
                asked[np.asarray(who)[m].astype(int)] = True
            ev = (np.concatenate([e for e in w.help_edges if len(e)]) if any(len(e) for e in w.help_edges)
                  else np.empty((0, 2), int))
            held["summary"] = summarise(w.friends, w.cls, ev, asked)
            held["patterns_isolates"] = res["M4N_isolates"]
            held["patterns_named_mean"] = res["M4N_named_mean"]
            held["friends_same"] = bool(np.array_equal(w.friends, held["friends0"]) and np.array_equal(w.cls, held["cls0"]))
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
    flat = FT.flat(json.loads(pfile.read_text()))
    pfile.unlink()
    s = held["summary"]
    mine = s["sweep"]["isolates"][at(C_REG)]
    checks = {"isolate share equals patterns' M4N_isolates": mine == held["patterns_isolates"],
              "mean named equals patterns' M4N_named_mean": s["sweep"]["named_mean"][at(C_REG)] == held["patterns_named_mean"],
              "decomposition's isolate share equals the sweep's": s["decomposition"]["isolate_share"] == mine,
              "friend lists and classes are those build drew": held["friends_same"],
              "no isolate outside A, B, C (without WHO_KNOWS)": bool(W.WHO_KNOWS) or s["decomposition"]["other"] == 0}
    keys, _ = FT.fast_keys()
    rec = {"arm": arm, "seed": seed, "n_learners": W.N_LEARNERS, "override": os.environ.get("OVERRIDE", ""),
           "seconds": flat.get("seconds"), "run_checks": checks, "fast_targets": {k: flat.get(k) for k in keys},
           "M4N_isolates": held["patterns_isolates"], **s}
    why = sealed_equivalent(rec, SK.is_sealed)
    if why:  # nothing is written: a held-out statistic could be worked out from the record
        raise SystemExit(f"refused, not saved: {'; '.join(why)}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rec, indent=1) + "\n")


def launch(arm: str, seed: int, n: int = N_FAST, out: Path | None = None) -> Path:
    out = out or RUNS / f"{arm}-seed{seed}.json"
    if out.exists():
        return out
    env = dict(os.environ, OMP_NUM_THREADS="1", TAG=f"isolates-cause-{arm}-n{n}", **PORTABLE,
               OVERRIDE=",".join([f"N_LEARNERS={n}"] + ARMS[arm][0]))
    p = subprocess.run([sys.executable, str(Path(__file__).resolve()), "worker", "--arm", arm, "--seed", str(seed),
                        "--out", str(out)], env=env, capture_output=True, text=True)
    if p.returncode != 0 or not out.exists():
        sys.stderr.write(p.stdout[-2000:] + p.stderr[-4000:])
        raise SystemExit(f"run {arm} seed {seed} failed (exit {p.returncode})")
    return out


def have(arms) -> bool:
    return all((RUNS / f"{a}-seed{s}.json").exists() for a in arms for s in ARMS[a][1])


def phase_allowed(phase: int) -> str | None:
    """None when the phase may run; otherwise why not (amendment 1: phases 2 and 3 depend on phase 1's reading)."""
    if phase == 1:
        return None
    f = OUT / "reading.json"
    if not f.exists():
        return "no phase-1 reading (run --phase 1 first)"
    v = json.loads(f.read_text())["verdicts"]
    if phase == 2:
        return None if any(q1_accounts(x) for x in v) else "Q1 is not one of its two 'accounts' strings: Q2 NOT ASKED"
    return None if any(x.startswith("Q3 SHAPE TOO") for x in v) else "Q3 is not SHAPE TOO: the WHO_KNOWS arms are not run"


def run_phase(phase: int, jobs: int) -> None:
    todo = [(a, s) for a in PHASES[phase] for s in ARMS[a][1]]
    print(f"phase {phase}: {len(todo)} runs, {sum((RUNS / f'{a}-seed{s}.json').exists() for a, s in todo)} already saved")
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        for i, _ in enumerate(ex.map(lambda t: launch(*t), todo), 1):
            print(f"  run {i} of {len(todo)} saved", flush=True)


# ---------------------------------------------------------------------------------------------------------------
# The reading

def load(arm, seed):
    return json.loads((RUNS / f"{arm}-seed{seed}.json").read_text())


def read() -> int:
    """The reading from the saved runs: phase 1's always, phase 2's and 3's when their runs are there. Stops after a
    gate (floor, run check, not reproduced): nothing below a gate is printed or written."""
    sys.path.insert(0, str(MODEL))
    sys.path.insert(0, str(ROOT / "checks"))
    import fast_tier as FT
    import sealed_keys as SK
    import targets as T
    assert FT.PRACTICE_OFF == PRACTICE_OFF, "fast_tier.PRACTICE_OFF has changed: revert_all is no longer D0064 reverted"
    bands = T.current()
    assert tuple(bands["M4N_isolates"]) == BAND, f"M4N_isolates's band is {bands['M4N_isolates']}, not {BAND}"
    OUT.mkdir(parents=True, exist_ok=True)

    def stop(verdict, **more):
        (OUT / "reading.json").write_text(json.dumps({"study": "isolates-cause", "verdicts": [verdict], **more},
                                                     indent=1) + "\n")
        print("VERDICT", verdict)
        return 1

    failed = run_floors()
    if failed:
        return stop(f"FLOOR FAIL: {failed[0]}", floors_failed=failed)
    present = [a for a in ARMS if have([a])]
    if not have(PHASES[1]):
        raise SystemExit("phase 1's runs are not all saved")
    runs = {a: {s: load(a, s) for s in ARMS[a][1]} for a in present}
    bad = [f"{a} seed {s}: {k}" for a, d in runs.items() for s, r in d.items()
           for k, ok in r["run_checks"].items() if not ok]
    bad += [f"{a} seed {s}: N_LEARNERS {r['n_learners']}" for a, d in runs.items() for s, r in d.items()
            if r["n_learners"] != N_FAST]
    bad += [f"{a} seed {s}: {w}" for a, d in runs.items() for s, r in d.items()
            for w in sealed_equivalent(r, SK.is_sealed)]
    bad += [f"control: revert_C4_ETA0's events differ from release's on seed {s}" for s in S1
            if runs["revert_C4_ETA0"][s]["event_digest"] != runs["release"][s]["event_digest"]]
    if bad:
        return stop(f"RUN CHECK FAIL: {'; '.join(bad)}", run_checks_failed=bad)

    def iso(arm, seeds):
        return np.array([runs[arm][s]["M4N_isolates"] for s in seeds])

    def col(arm, seeds, key):
        return np.array([runs[arm][s][key] for s in seeds])

    def named7(arm, seeds):
        return np.array([runs[arm][s]["sweep"]["named_mean"][at(C_REG)] for s in seeds])

    def stat(x, seeds):
        m, se = mean_se(x)
        return {"value": m, "se": se, "n": len(x), "seeds": list(seeds), "per_seed": [float(v) for v in x]}

    def variants(arm, s):
        r = runs[arm][s]
        sw = r["sweep"]
        j, c_fit, flag = refit(sw["named_mean"], sw["isolates"])
        scale = C_REG * r["requests_mean"] / runs["revert_all"][s]["requests_mean"]
        return {"refit": j, "refit_threshold": c_fit, "refit_flag": flag, "scaled_threshold": scale,
                "scaled": at_threshold(sw["isolates"], scale), "scaled_held_at_2": scale < C_FIRST,
                "share_rule": r["share_rule"]["isolates"] if r["share_rule"] else float("nan")}

    rel12 = iso("release", S12)
    rep = v_reproduced(rel12)
    if rep:
        return stop(rep, release=stat(rel12, S12))

    arms = {}
    sds = {k: v["sd"] for k, v in json.loads(FT.FAST_SD.read_text())["targets"].items()}
    keys, _ = FT.fast_keys()
    for a in present:
        override, seeds = ARMS[a]
        d = runs[a]
        var = [variants(a, s) for s in seeds]
        entry = {"override": override, "M4N_isolates": stat(iso(a, seeds), seeds),
                 "thresholds_2_to_12": {k: [float(np.mean([d[s]["sweep"][k][at(c)] for s in seeds]))
                                            for c in range(C_FIRST, C_SHOWN + 1)]
                                        for k in ("isolates", "named_mean", "named_none", "never_named")},
                 "refit_to_2.47": stat(np.array([v["refit"] for v in var]), seeds),
                 "refit_threshold_mean": float(np.mean([v["refit_threshold"] for v in var])),
                 "refit_unreachable_seeds": [s for s, v in zip(seeds, var) if v["refit_flag"] != "ok"],
                 "scaled_to_requests": stat(np.array([v["scaled"] for v in var]), seeds),
                 "scaled_threshold_mean": float(np.mean([v["scaled_threshold"] for v in var])),
                 "scaled_held_at_2_seeds": [s for s, v in zip(seeds, var) if v["scaled_held_at_2"]],
                 "share_rule": stat(np.array([v["share_rule"] for v in var]), seeds)}
        for k in ("requests_mean", "requests_median", "requests_none", "requests_mean_with_friends", "asked_anyone_y2",
                  "friendless_share", "friends_mean"):
            entry[k] = float(np.mean([d[s][k] for s in seeds]))
        dec = {k: sum(d[s]["decomposition"][k] for s in seeds) for k in
               ("isolates", "A", "B", "B1", "B2", "C", "C1", "C2", "other", "isolates_asked_by_a_friend")}
        entry["decomposition_pooled"] = dec
        entry["decomposition_shares"] = {k: (v / dec["isolates"] if dec["isolates"] else float("nan"))
                                         for k, v in dec.items() if k != "isolates"}
        side = {}
        for k in keys:  # the 13 gated fast targets: this arm against release on the same seeds
            lo, hi = bands[k]
            se = (sds.get(k) or 0) / math.sqrt(len(seeds))
            m_arm = float(np.mean([d[s]["fast_targets"][k] for s in seeds]))
            m_rel = float(np.mean([runs["release"][s]["fast_targets"][k] for s in seeds]))
            c_arm, c_rel = FT.classify(m_arm, lo, hi, se)[0], FT.classify(m_rel, lo, hi, se)[0]
            side[k] = {"band": [lo, hi], "release": m_rel, "arm": m_arm, "shift": m_arm - m_rel, "se": se,
                       "release_class": c_rel, "arm_class": c_arm,
                       "in_band_seeds": int(sum(lo <= d[s]["fast_targets"][k] <= hi for s in seeds)),
                       "leaves": c_rel != "fail" and c_arm == "fail", "enters": c_rel == "fail" and c_arm != "fail"}
        entry["fast_targets"] = side
        entry["fast_targets_leaving"] = sorted(k for k, v in side.items() if v["leaves"])
        entry["fast_targets_entering"] = sorted(k for k, v in side.items() if v["enters"])
        arms[a] = entry

    rev12 = iso("revert_all", S12)
    decs = [runs["release"][s]["decomposition"] for s in S12]
    var12 = [variants("release", s) for s in S12]
    q1 = v_q1(rel12, rev12)
    req_rel, req_rev = col("release", S12, "requests_mean"), col("revert_all", S12, "requests_mean")
    requests, reverted = v_requests(req_rel, req_rev), v_reverted_base(named7("revert_all", S12))
    note, j = v_q3(named7("release", S12), [v["refit"] for v in var12],
                   [v["refit_flag"] == "unreachable" for v in var12])
    verdicts = [q1, requests, reverted] + ([note] if note else []) + [j, v_d(decs)]
    notes = []
    q2_detail = None
    if not q1_accounts(q1):
        verdicts += v_q2(q1, None, None, {})
    elif have(PHASES[2]):
        rel6, rev6 = iso("release", S6), iso("revert_all", S6)
        singles = {k: iso(a, S6) for k, a in SINGLES.items()}
        if not rel6.mean() - rev6.mean() > 0:
            verdicts.append("UNANSWERABLE: release minus revert_all is not above 0 on Q2's seeds")
        else:
            verdicts += v_q2(q1, rel6, rev6, singles)
            q2_detail = {k: {"t_zk": tstat((rel6 - v) - 0.5 * (rel6 - rev6)), "t_raises": tstat(v - rel6),
                             "critical": T6, "share_of_d0064_effect": float((rel6 - v).mean() / (rel6 - rev6).mean())}
                         for k, v in singles.items()}
    else:
        notes.append("Q2 waits for phase 2 (run --phase 2)")
    if have(PHASES[3]):
        verdicts += [v_who("tie", iso("who_tie", S6)), v_who("ask", iso("who_ask", S6))]
    elif j.startswith("Q3 SHAPE TOO"):
        notes.append("the WHO_KNOWS arms wait for phase 3 (run --phase 3)")
    verdicts.append(v_final(q1, requests, reverted, j))
    reading = {
        "study": "isolates-cause", "world": f"N_LEARNERS {N_FAST}", "band": list(BAND), "arms_read": present,
        "run_seconds_total": sum(r.get("seconds") or 0 for d in runs.values() for r in d.values()),
        "q1": {"release": stat(rel12, S12), "revert_all": stat(rev12, S12),
               "t_z1": tstat((rel12 - rev12) - 0.5 * (rel12 - BAND[1])), "critical": T12,
               "share_of_excess_removed": float((rel12 - rev12).mean() / (rel12.mean() - BAND[1]))},
        "requests": {"release": stat(req_rel, S12), "revert_all": stat(req_rev, S12),
                     "t_release_minus_revert_all": tstat(req_rel - req_rev), "critical": -T12},
        "named_mean_at_7": {"release": stat(named7("release", S12), S12),
                            "revert_all": stat(named7("revert_all", S12), S12), "flag_range": list(NAMED_FLAG)},
        "q2": q2_detail,
        "q3": {"isolates_at_refit": arms["release"]["refit_to_2.47"]},
        "decomposition_release_per_seed": {s: {k: d[k] for k in ("isolates", "A", "B", "B1", "B2", "C", "C1", "C2", "other")}
                                           for s, d in zip(S12, decs)},
        "arms": arms, "notes": notes, "verdicts": verdicts}
    (OUT / "reading.json").write_text(json.dumps(reading, indent=1) + "\n")
    for v in verdicts:
        print("VERDICT", v)
    for x in notes:
        print("NOTE", x)
    for a, e in arms.items():
        print(f"  {a:28s} isolates {e['M4N_isolates']['value']:.3f} (SE {e['M4N_isolates']['se']:.3f}, n "
              f"{e['M4N_isolates']['n']})  fast targets leaving: {', '.join(e['fast_targets_leaving']) or 'none'}")
    return 0


def smoke(n: int, seed: int) -> int:
    """One small release run that is not saved with the study's runs: prints the run checks and nothing else."""
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        out = launch("release", seed, n, Path(tmp) / "smoke.json")
        r = json.loads(out.read_text())
    for k, ok in r["run_checks"].items():
        print("ok  " if ok else "FAIL", k)
    d = r["decomposition"]
    parts = d["A"] + d["B"] + d["C"] + d["other"] == d["isolates"] and d["B1"] + d["B2"] == d["B"] and d["C1"] + d["C2"] == d["C"]
    print("ok  " if parts else "FAIL", "the categories add up to the isolates")
    print(f"smoke: N {r['n_learners']}, seed {seed}, {r['seconds']} s, {len(r['fast_targets'])} fast targets read")
    return 0 if parts and all(r["run_checks"].values()) else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("floor")
    sm = sub.add_parser("smoke")
    sm.add_argument("--n", type=int, default=400)  # patterns needs at least 400 learners
    sm.add_argument("--seed", type=int, default=0)
    rn = sub.add_parser("run")
    rn.add_argument("--phase", type=int, choices=(1, 2, 3), required=True)
    rn.add_argument("--jobs", type=int, default=1)
    sub.add_parser("read")
    wk = sub.add_parser("worker")
    wk.add_argument("--arm", required=True)
    wk.add_argument("--seed", type=int, required=True)
    wk.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    if a.cmd == "floor":
        return 1 if run_floors() else 0
    if a.cmd == "smoke":
        return smoke(a.n, a.seed)
    if a.cmd == "worker":
        worker(a.arm, a.seed, a.out)
        return 0
    if a.cmd == "run":
        if run_floors():
            print("VERDICT FLOOR FAIL: no run was made")
            return 1
        why = phase_allowed(a.phase)
        if why:
            print(f"phase {a.phase} is not run: {why}")
            return 1
        run_phase(a.phase, a.jobs)
    return read()


if __name__ == "__main__":
    sys.exit(main())
