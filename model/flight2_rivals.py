"""Flight 2 Amendment 5 (the rival sweep, reviews/2026-11-07-flight2-rival-sweep.md) and Amendment 6 (VERSION 2): the rival explanations of the primary retention result.

VERSION 2 (spent half A only, before any half-B outcome existed), after v1's floors (2 of 9 passed):
  - SECONDARY, six rivals. SETTLING IN, R1 and R5 by their contrast readout and its floor. R1 v2 counts a return as
    new-section when it falls within the pair's first 3 rows in a section the pair reached from another section (v1
    used the previous answer's section only, so the 2nd and 3rd rows leaked into F). The sizing search cap for these
    rival worlds is 6 logits (v1's 3 was a computing limit).
  - EXCLUDED BY SIZE (R4, R6, R7): the rival's world at the cap (a = 3 logits) on half A, and again on half B's
    STRUCTURE-ONLY cache before RUN-OPEN, brings Best-LR's plain T to no more than 1/3 of the reference deficit (.075,
    half A's real Best-LR T, fixed) in magnitude. Otherwise `NOT READ (size)`. Their contrasts (R4's day-matched T,
    R7's dose within weekday) are tertiary.
  - TERTIARY with reasons: R2 and R3 (outcome-based strata bias the nulls), R8 (time and intervening rows collinear).
    With R9-R11 they are the rivals this flight cannot test; the suffix names them as UNTESTED.
VERSION 3 (once only): R1 drops the new-section rows from the same rows on both sides; the size worlds' Best-LR
fits run to max_iter 5,000 and must converge on every fold, else the readout reads NOT READ (convergence).
AMENDMENT 9: R6 moves to UNTESTED (M2: its per-combination world is absorbed by Best-LR's one-hots at any size);
R7's exclusion names its planted form, "(Monday main effect)"; R4's and R7's size readings are design determinations
settled before RUN-OPEN; the suffix head is "RIVALS NOT EXCLUDED AS THE WHOLE DROP" (M3: FORGETTING SIDE excludes a
rival only as the whole drop: the review's mixing bound is about .70 of the drop for SETTLING IN and .74 for R5). The
readouts run on all rows (the primary is judged on U and on all rows).
The text below is v1's description of the readouts; where v2 or v3 differs, the lines above govern. Each rival has ONE discriminating readout (SECONDARY, a prediction registered before
RUN-OPEN) and, where cheap, other readouts (TERTIARY, exploratory).

WHAT A READOUT IS. Every discriminating readout is computed on Best-LR's residual (y - P), because Best-LR sees nothing
that changes at a return except counts (the sweep's fact 1): what it misses at a return is "the drop", and the rivals
are rival accounts of that drop. E3's residual gets the same readouts, tertiary. Each readout has two sides:
  F  the statistic that is below 0 when the drop is forgetting (decay over the gap);
  R  the statistic that is below 0 when the drop is the rival's.
Reading (learner bootstrap, 2,000 draws, seed 0, 95% percentile CI):
  FORGETTING SIDE  F's CI wholly below 0;
  RIVAL SIDE       F's CI covers 0 and R's CI wholly below 0;
  NOT SEPARATED    otherwise.
Contrasts use the judged statistic's construction (stat_v3 with v2's strata: row kind x first try x opportunity bin,
within learner, gap minus same, weighted by gap rows; COPIED below as `cell_stat`, checked equal to flight1_bridge06's
stat(2, ...) in the self-test) with the gap and same rows restricted, or with a key added.

THE NINE (ids in this order; the sweep's names):
  SETTLING IN  F: session-start gap rows (first 15 rows of a session, a session breaks at 1 h) against session-start
               rows on pairs last practised 1 h to 1 d ago. R: those under-1-d start rows against same-session rows
               (gap < 1 h) later in a session.
  R1  curriculum position. F: T on same-section returns (the pair's previous answer in the same Problem Hierarchy
      section). R: T on new-section returns.
  R2  stopping selection. F: gap and same rows whose pair's previous answer was correct. R: whose previous was wrong.
  R3  tutor scheduling. F: gap and same rows on pairs mastered before the row (T-A's latch: 3 consecutive correct first
      attempts with no hint). R: on unmastered pairs.
  R4  day effects. F: day-matched T (the learner's calendar day added to the key). R: T as judged.
  R5  same-row inflation. F: D(1+ d) - D(6-24 h), per learner (a graded drop). R: D(6-24 h) (the drop already within
      a day). Both against all same-session rows (gap < 1 h).
  R6  KC mix. F: pair-matched T (the KC combination added to the key). R: T as judged.
  R7  weekday. F: the dose (slope of the gap row's contrast on log(1 + gap days)) within learner x weekday of the
      return. R: the dose within learner only. Needs the clock-time sentinel (below).
  R8  interference. F: the time slope (log(1 + gap days)) holding log(1 + intervening rows), within learner. R: the
      intervening-rows slope holding time.
A dose readout's "contrast" for a gap row is its residual minus the mean residual of the same rows in its cell.

POSITIVITY (T-A's rule): each side needs at least 200 learners and 10,000 gap rows (regressions: 10,000 rows and 200
learners), else `NOT READ (positivity)`. R1, R2 (i), R4-R8 and SETTLING IN are countable from structure before
RUN-OPEN (`--positivity`); R2 (ii) and R3 need outcomes and are counted in flight under the same rule.

CLOCK-TIME SENTINEL (R7's precondition, registered before it was computed): the timestamps are read as local clock
time only if at least 85% of rows fall Monday to Friday and at least 60% between 07:00 and 16:00; else R7 reads
`NOT READ (fields)`.

THE FLOOR (one rule for all; the sweep's, decision 3), on SPENT half A only (`--floors`):
  - a rival world plants NO forgetting: flight 1's plain truth (alpha - delta + 0.3 log(1 + opp)) plus the rival's
    effect, sized so Best-LR's plain T (the judged statistic, all rows) reaches half A's own real Best-LR T;
  - the readout passes when: in the rival world it reads RIVAL SIDE; in phi .3 (flight 1's planted forgetting) it
    reads FORGETTING SIDE; and on the 20 Best-LR null worlds the pooled mean of F and of R (t-CI) lies inside +-.005.
  A readout whose floor failed (or was not run) reads `NOT READ (floor)`, never a finding.
The rival effects: SETTLING IN -a on session-start rows; R1 -a on a pair's first 3 rows in a new section; R2 -a on gap
rows after a wrong answer on the pair; R3 -a on gap rows of unmastered pairs; R4 -a on every row of a learner-day that
holds a gap row, plus learner-day noise SD .3; R5 -a on every row with a gap of 1 h or more (a step, no dose); R6 a
combination effect -a z(c), z the standardised share of the combination's rows that are gap rows; R7 -a on Mondays;
R8 -a log(1 + intervening rows) on every row with a previous answer on its pair.

DATA: spent algebra0607 half A (the re-flight's cache, its 20 null worlds and phi .3; the rehearsal structure cache,
for Problem Hierarchy and Step Start Time) in --floors and --positivity A; half B's STRUCTURE-ONLY cache in
--positivity B (after G2, as the structure cache itself). No half-B outcome is read by this file outside the scorer.

    python3 flight2_rivals.py --floors [--workers 3]       # spent half A; out/flight2-rival-floors.json
    python3 flight2_rivals.py --positivity A|B             # structure counts; out/flight2-rival-positivity-<half>.json
    python3 flight2_rivals.py --selftest
"""
from __future__ import annotations

import copy
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ALL_IDS = ("SETTLING IN", "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8")
# VERSION 2 (Amendment 6): six secondary rivals. SETTLING IN, R1 (v2) and R5 by their contrast readout and its
# floor; R4, R6 and R7 by the EXCLUDED BY SIZE route. R2, R3 and R8 are tertiary: outcome-based strata bias the nulls
# (R2, R3) and time and intervening rows are collinear (R8); with R9-R11 they are rivals this flight cannot test.
# Amendment 9 (M2): R6 moves to UNTESTED: its planted world is a constant per KC combination, which Best-LR's KC
# and item one-hots absorb at any size, so its EXCLUDED BY SIZE was built in (the null passes the same test).
IDS = ("SETTLING IN", "R1", "R4", "R5", "R7")
CONTRAST_IDS = ("SETTLING IN", "R1", "R5")
SIZE_IDS = ("R4", "R7")
UNTESTED = ("R2", "R3", "R6", "R8", "R9", "R10", "R11")
# the planted form each size exclusion is about (M2: a size exclusion excludes only that form)
SIZE_FORM = {"R4": "learner-day effect on return days", "R7": "Monday main effect"}
REF_DEFICIT = -0.075        # half A's real Best-LR T (-.0750 [-.0814, -.0686]), fixed as the reference
SIZE_FRACTION = 1 / 3       # EXCLUDED BY SIZE: |cap-world plain T| <= 1/3 of |REF_DEFICIT|, on half A and half B
SIZE_CAP = 3.0              # the size route's cap (v1's)
SIZING_CAP = 6.0            # the sizing search cap for the contrast readouts' rival worlds (v2; v1's 3 was a limit)
SIZE_REC_B = Path(__file__).resolve().parent / "out" / "flight2-rival-size-B.json"
SIZE_MAX_ITER = 5000        # the size worlds' Best-LR fits must converge on every fold at this limit
NAMES = {"SETTLING IN": "settling in", "R1": "curriculum position", "R2": "stopping selection",
         "R3": "tutor scheduling", "R4": "day effects", "R5": "same-row inflation", "R6": "KC mix within a stratum",
         "R7": "weekday", "R8": "interference during the gap"}
# A5.3: the model's expectation for each discriminating readout, registered before RUN-OPEN. The model (world.py)
# accounts for a drop at a return by time-based forgetting (decay to a floor, spacing), with no curriculum sections, no
# stopping rule, no mastery scheduler, no day or weekday effects, no session-start cost and no interference term, so
# it expects every readout to read FORGETTING SIDE; a RIVAL SIDE reading disconfirms that account for that rival.
PREDICTION = {**{i: "FORGETTING SIDE" for i in CONTRAST_IDS}, **{i: "EXCLUDED BY SIZE" for i in SIZE_IDS}}
# M2: the size rivals' "EXCLUDED BY SIZE" is a design determination settled before RUN-OPEN from planted worlds,
# never scored as a confirmed model prediction
DETERMINATION = {i: True for i in SIZE_IDS}
MIN_LEARNERS, MIN_ROWS = 200, 10000
K_START, SESSION_BREAK_S = 15, 3600   # K from half A's STRUCTURE counts (A5.3): 5 gave 5,799 R-side rows, 15 gives 11,145
CLOCK = {"weekday_share_min": 0.85, "hours": (7, 16), "school_share_min": 0.60}
N_BOOT, SEED = 2000, 0
EDGE = 0.005
FLOOR_REC = HERE / "out" / "flight2-rival-floors.json"
SCRATCH = Path(layout.scratch(''))
SCR2 = Path(os.environ.get("FLIGHT2_SCRATCH", "/tmp/flight2"))
HALF_A_CACHE = SCRATCH / "reflight" / "algebra0607-A" / "cache"
HALF_A_STRUCT = SCR2 / "rehearse-algebra0607-A" / "structure"
HALF_B_STRUCT = SCR2 / "algebra0607-B" / "structure"
DAY = 86400.0


# ---------------------------------------------------------------- the statistic
def base_key(ctx):
    """flight1_bridge06.stat(2, ...)'s strata: ctx.kind x the opportunity bin (0-2, 3-9, 10-29, 30+)."""
    return np.asarray(ctx.kind, np.int64) * 4 + np.digitize(np.asarray(ctx.opp), [3, 10, 30])


def cell_stat(u, key, gmask, smask, r, extra=None, nl=None):
    """COPIED from retention_v2.stat_v3 (its weighting), on compact cells (learner x key [x extra]); returns D per
    learner (NaN where none), gap rows kept per learner, same rows kept, and each row's cell id and cell same mean."""
    u = np.asarray(u, np.int64)
    nl = nl or int(u.max()) + 1
    k = np.asarray(key, np.int64)
    if extra is not None:
        e = np.asarray(extra, np.int64)
        k = k * (int(e.max()) + 1) + e
    code = u * (int(k.max()) + 1) + k
    _, c = np.unique(code, return_inverse=True)
    c = c.ravel()
    nc = int(c.max()) + 1
    ng = np.bincount(c[gmask], minlength=nc)
    sg = np.bincount(c[gmask], r[gmask], nc)
    ns = np.bincount(c[smask], minlength=nc)
    ss = np.bincount(c[smask], r[smask], nc)
    ok = (ng > 0) & (ns > 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        d = np.where(ok, sg / np.maximum(ng, 1) - ss / np.maximum(ns, 1), 0.0)
        smean = np.where(ns > 0, ss / np.maximum(ns, 1), np.nan)
    cu = np.zeros(nc, np.int64)
    cu[c] = u
    W = np.bincount(cu[ok], ng[ok], nl)
    S = np.bincount(cu[ok], (d * ng)[ok], nl)
    with np.errstate(invalid="ignore", divide="ignore"):
        D = np.where(W > 0, S / np.maximum(W, 1), np.nan)
    return {"D": D, "W": W, "same_kept": int(ns[ok].sum()), "cell": c, "cell_ok": ok, "smean": smean}


def boot_mean(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    n = len(x)
    if n < 2:
        return {"T": float("nan"), "ci": [float("nan"), float("nan")], "learners": int(n)}
    rng = np.random.default_rng(SEED)
    m = x[rng.integers(0, n, (N_BOOT, n))].mean(1)
    return {"T": float(x.mean()), "ci": [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))],
            "learners": int(n)}


def side_contrast(A, gmask, smask, r, extra=None):
    cs = cell_stat(A["u"], A["key"], gmask, smask, r, extra, A["nl"])
    out = boot_mean(cs["D"])
    out["rows"] = int(cs["W"].sum())
    return out


def side_diff(A, g1, g2, smask, r):
    d1 = cell_stat(A["u"], A["key"], g1, smask, r, None, A["nl"])
    d2 = cell_stat(A["u"], A["key"], g2, smask, r, None, A["nl"])
    both = np.isfinite(d1["D"]) & np.isfinite(d2["D"])
    out = boot_mean(np.where(both, d1["D"] - d2["D"], np.nan))
    out["rows"] = int(min(d1["W"][both].sum(), d2["W"][both].sum()))
    return out, d2


def contrasts_on_gap_rows(A, r):
    """Each kept gap row's residual minus its cell's same-row mean (the judged statistic's cells)."""
    cs = cell_stat(A["u"], A["key"], A["gap"], A["same"], r, None, A["nl"])
    rows = np.flatnonzero(A["gap"] & cs["cell_ok"][cs["cell"]])
    return rows, r[rows] - cs["smean"][cs["cell"][rows]]


def boot_slopes(u, group, X, y):
    """OLS slopes of y on X's columns within `group` (fixed effects by demeaning), learner bootstrap (2,000, seed 0)
    over per-learner cross-products. Returns a list of {T, ci} per column, the rows and learners."""
    X = np.asarray(X, float).reshape(len(y), -1)
    y = np.asarray(y, float)
    _, g = np.unique(group, return_inverse=True)
    g = g.ravel()
    ng = np.bincount(g)
    Xd = X - np.stack([np.bincount(g, X[:, j]) / ng for j in range(X.shape[1])], 1)[g]
    yd = y - (np.bincount(g, y) / ng)[g]
    lu, li = np.unique(u, return_inverse=True)
    li = li.ravel()
    L, p = len(lu), X.shape[1]
    XX = np.zeros((L, p, p))
    Xy = np.zeros((L, p))
    for a in range(p):
        Xy[:, a] = np.bincount(li, Xd[:, a] * yd, L)
        for b in range(p):
            XX[:, a, b] = np.bincount(li, Xd[:, a] * Xd[:, b], L)

    def solve(w):
        A_ = np.tensordot(w, XX, 1)
        b_ = w @ Xy
        try:
            return np.linalg.solve(A_, b_)
        except np.linalg.LinAlgError:
            return np.full(p, np.nan)
    est = solve(np.ones(L))
    rng = np.random.default_rng(SEED)
    bs = np.array([solve(np.bincount(rng.integers(0, L, L), minlength=L).astype(float)) for _ in range(N_BOOT)])
    return [{"T": float(est[j]), "ci": [float(np.nanpercentile(bs[:, j], 2.5)), float(np.nanpercentile(bs[:, j], 97.5))],
             "learners": int(L), "rows": int(len(y))} for j in range(p)]


# ---------------------------------------------------------------- the inputs (structure, plus outcomes where needed)
def clock_sentinel(ts, t0):
    """R7's precondition (registered thresholds, see the docstring): weekday and school-hours shares."""
    import pandas as pd
    t = pd.Timestamp(t0)
    sod = t.hour * 3600 + t.minute * 60 + t.second
    s = np.asarray(ts, np.int64) + sod
    wd = (t.weekday() + s // 86400) % 7
    hr = (s % 86400) // 3600
    ws, hs = float(np.mean(wd < 5)), float(np.mean((hr >= CLOCK["hours"][0]) & (hr < CLOCK["hours"][1])))
    return {"weekday_share": ws, "school_hours_share": hs,
            "pass": bool(ws >= CLOCK["weekday_share_min"] and hs >= CLOCK["school_share_min"]),
            "day": (s // 86400).astype(np.int64), "weekday": wd.astype(np.int64)}


def new_section3(u, combo, sec, same_section, prev):
    """R1 v2: the pair's first 3 rows in a section, when the pair had rows in another section before."""
    import pandas as pd
    key = u * (int(combo.max()) + 1) + combo
    newsec = (prev >= 0) & ~same_section
    first3 = pd.Series(np.ones(len(u))).groupby([key, sec]).cumcount().values < 3
    had_other = pd.Series(newsec.astype(int)).groupby([key, sec]).cummax().values > 0
    return first3 & had_other


def inputs(df, ctx, struct, y=None, hints=None):
    """Arrays every readout reads. `df`: flight 1's frame (rows in learner, time order); `ctx`: the judged all-returns
    context; `struct`: {section, sst, t0} from the structure-only cache (aligned to df), or None; y, hints: outcomes
    (real or planted; hints 0 for planted worlds), or None."""
    import flight2_secondary as FS
    n = len(df)
    u = df.user_id.values.astype(np.int64)
    ts = df.ts.values.astype(np.int64)
    assert (np.diff(u) >= 0).all() and (np.diff(ts)[np.diff(u) == 0] >= 0).all(), "rows not in learner, time order"
    g = np.nan_to_num(df.gap_days.values, nan=-1.0)
    first = np.r_[True, u[1:] != u[:-1]]
    newsess = first | np.r_[True, np.diff(ts) >= SESSION_BREAK_S]
    sid = np.cumsum(newsess) - 1
    pos = np.arange(n) - np.flatnonzero(newsess)[sid]
    prev = np.asarray(ctx.pair_prev, np.int64)
    A = {"n": n, "u": u, "nl": int(u.max()) + 1, "ts": ts, "g": g, "key": base_key(ctx), "gap": np.asarray(ctx.gap_rows),
         "same": np.asarray(ctx.same_rows), "same_any": (g >= 0) & (g < 1 / 24), "start": pos < K_START, "prev": prev,
         "combo": df.combo.values.astype(np.int64) if "combo" in df else df.kc.values.astype(np.int64),
         "interv": np.where(prev >= 0, np.arange(n) - prev - 1, -1)}
    A["fields"] = struct is not None
    if struct is not None:
        sec = np.asarray(struct["section"], np.int64)
        A["same_section"] = (prev >= 0) & (sec == sec[np.maximum(prev, 0)])
        A["section"] = sec
        A["new_section3"] = new_section3(A["u"], A["combo"], sec, A["same_section"], prev)
        A["sst"] = np.asarray(struct["sst"], float)
        cl = clock_sentinel(ts, struct["t0"])
        A["clock"] = {k: v for k, v in cl.items() if k in ("weekday_share", "school_hours_share", "pass")}
        A["day"], A["weekday"] = cl["day"], cl["weekday"]
    if y is not None:
        y = np.asarray(y)
        A["prev_ok"] = (prev >= 0) & (y[np.maximum(prev, 0)] == 1)
        A["prev_bad"] = (prev >= 0) & (y[np.maximum(prev, 0)] == 0)
        h = np.zeros(n, np.int64) if hints is None else np.asarray(hints)
        A["mastered"] = FS.mastered({"ts": ts, "user_id": u, "combo": A["combo"], "cfa": y, "hints": h})
    return A


# ---------------------------------------------------------------- the nine readouts
def readout(rid, A, r):
    """{"F": side, "R": side} for rival `rid` on residual r, or {"not_read": reason}."""
    gap, same = A["gap"], A["same"]
    if rid == "SETTLING IN":
        st = A["start"]
        b = st & (A["g"] >= 1 / 24) & (A["g"] < 1.0)
        return {"F": side_contrast(A, gap & st, b, r), "R": side_contrast(A, b, A["same_any"] & ~st, r)}
    if rid in ("R1",) and not A["fields"]:
        return {"not_read": "fields"}
    if rid == "R1":            # VERSION 2: new-section = within the pair's first 3 rows in a section it reached
        nw = A["new_section3"]  # from another section; v1 classified by the previous answer's section only.
        sm = same & ~nw         # VERSION 3 (once only): new-section rows dropped from the same rows, both sides
        return {"F": side_contrast(A, gap & ~nw, sm, r), "R": side_contrast(A, gap & nw, sm, r)}
    if rid in ("R2", "R3") and "prev_ok" not in A:
        return {"not_read": "fields"}
    if rid == "R2":
        return {"F": side_contrast(A, gap & A["prev_ok"], same & A["prev_ok"], r),
                "R": side_contrast(A, gap & A["prev_bad"], same & A["prev_bad"], r)}
    if rid == "R3":
        m = A["mastered"]
        return {"F": side_contrast(A, gap & m, same & m, r), "R": side_contrast(A, gap & ~m, same & ~m, r)}
    if rid in ("R4", "R7") and not A["fields"]:
        return {"not_read": "fields"}
    if rid == "R4":
        return {"F": side_contrast(A, gap, same, r, extra=A["day"]), "R": side_contrast(A, gap, same, r)}
    if rid == "R5":
        g624 = (A["g"] >= 6 / 24) & (A["g"] < 1.0)
        F, d2 = side_diff(A, gap, g624, A["same_any"], r)
        R = boot_mean(d2["D"])
        R["rows"] = int(d2["W"].sum())
        return {"F": F, "R": R}
    if rid == "R6":
        return {"F": side_contrast(A, gap, same, r, extra=A["combo"]), "R": side_contrast(A, gap, same, r)}
    if rid == "R7":
        if not A["clock"]["pass"]:
            return {"not_read": "fields"}
        rows, c = contrasts_on_gap_rows(A, r)
        x = np.log1p(A["g"][rows])
        F = boot_slopes(A["u"][rows], A["u"][rows] * 7 + A["weekday"][rows], x, c)[0]
        R = boot_slopes(A["u"][rows], A["u"][rows], x, c)[0]
        return {"F": F, "R": R}
    if rid == "R8":
        rows, c = contrasts_on_gap_rows(A, r)
        X = np.stack([np.log1p(A["g"][rows]), np.log1p(np.maximum(A["interv"][rows], 0))], 1)
        F, R = boot_slopes(A["u"][rows], A["u"][rows], X, c)
        return {"F": F, "R": R}
    raise ValueError(rid)


def positivity_ok(sides):
    return all(s.get("learners", 0) >= MIN_LEARNERS and s.get("rows", 0) >= MIN_ROWS for s in sides)


def reading_word(F, R):
    if not (np.isfinite(F["ci"][0]) and np.isfinite(R["ci"][0])):
        return "NOT SEPARATED"
    if F["ci"][1] < 0:
        return "FORGETTING SIDE"
    if F["ci"][0] <= 0 <= F["ci"][1] and R["ci"][1] < 0:
        return "RIVAL SIDE"
    return "NOT SEPARATED"


def _f3(v):
    return f"{v:+.3f}"


def string_of(rid, res):
    if "not_read" in res:
        return f"{rid}: NOT READ ({res['not_read']})"
    F, R = res["F"], res["R"]
    return (f"{rid}: {res['word']}, F {_f3(F['T'])} [{_f3(F['ci'][0])}, {_f3(F['ci'][1])}], "
            f"R {_f3(R['T'])} [{_f3(R['ci'][0])}, {_f3(R['ci'][1])}]")


def read_one(rid, A, r, floor_pass: bool):
    """The discriminating readout with its gates: fields, positivity, floor (in that order)."""
    out = readout(rid, A, r)
    if "not_read" not in out:
        if not positivity_ok((out["F"], out["R"])):
            out = {"not_read": "positivity", "F": out["F"], "R": out["R"]}
        elif not floor_pass:
            out = {"not_read": "floor", "F": out["F"], "R": out["R"]}
        else:
            out["word"] = reading_word(out["F"], out["R"])
    out["prediction"] = PREDICTION[rid]
    out["string"] = string_of(rid, out)
    return out


def size_word(t_a, t_b):
    lim = abs(REF_DEFICIT) * SIZE_FRACTION
    if t_a is None or t_b is None or not (np.isfinite(t_a) and np.isfinite(t_b)):
        return None
    return "EXCLUDED BY SIZE" if (abs(t_a) <= lim and abs(t_b) <= lim) else None


def size_reading(t_a, t_b, conv_a, conv_b):
    """: (word or None, NOT READ reason or None). Convergence comes first: a size world whose Best-LR fits did
    not converge on every fold (max_iter SIZE_MAX_ITER) reads NOT READ (convergence), never EXCLUDED."""
    if conv_a is False or conv_b is False:
        return None, "convergence"
    if conv_a is None or conv_b is None:
        return None, "size"
    w = size_word(t_a, t_b)
    return (w, None) if w else (None, "size")


def size_status(committed=None, at_code=None):
    """{rid: (T on half A, T on half B) at the cap} for R4, R6, R7, from the v2 floor record (half A) and the half-B
    size record; None where a record is missing, uncommitted or not at this file's hash."""
    out = {i: (None, None) for i in SIZE_IDS}
    recs = []
    for fp in (FLOOR_REC, SIZE_REC_B):
        if not fp.exists() or (committed is not None and not committed(fp)) or (
                at_code is not None and not at_code(fp, ((layout.MODEL_REL + '/flight2_rivals.py'),))[0]):
            recs.append(None)
        else:
            recs.append(json.loads(fp.read_text()))
    for i in SIZE_IDS:
        ra = (recs[0] or {}).get("size", {}).get(i) or {}
        rb = (recs[1] or {}).get("size", {}).get(i) or {}
        out[i] = (ra.get("cap_plain_T"), rb.get("cap_plain_T"), ra.get("converged"), rb.get("converged"))
    return out


def read_size(rid, A, sizes):
    if rid in ("R4", "R7") and not A["fields"]:
        out = {"not_read": "fields"}
    elif rid == "R7" and not A["clock"]["pass"]:
        out = {"not_read": "fields"}
    else:
        ta, tb, ca, cb = (tuple(sizes.get(rid, ())) + (None, None, None, None))[:4]
        w, why = size_reading(ta, tb, ca, cb)
        out = {"cap_T_halfA": ta, "cap_T_halfB": tb, "converged_halfA": ca, "converged_halfB": cb}
        out.update({"word": w} if w else {"not_read": why})
    out["prediction"] = PREDICTION[rid]
    out["design_determination"] = True
    out["string"] = (f"{rid}: NOT READ ({out['not_read']})" if "not_read" in out else
                     f"{rid}: EXCLUDED BY SIZE ({SIZE_FORM[rid]}), cap T half A {_f3(out['cap_T_halfA'])}, "
                     f"half B {_f3(out['cap_T_halfB'])}")
    return out


def floor_status(committed=None, at_code=None):
    """{rid: True | False} from the floor record (False when missing, uncommitted or at other code)."""
    if not FLOOR_REC.exists():
        return {i: False for i in IDS}, "floor record missing"
    if committed is not None and not committed(FLOOR_REC):
        return {i: False for i in IDS}, "floor record not committed unchanged"
    if at_code is not None:
        ok, why = at_code(FLOOR_REC, ((layout.MODEL_REL + '/flight2_rivals.py'),))
        if not ok:
            return {i: False for i in IDS}, why
    rec = json.loads(FLOOR_REC.read_text())
    return {i: bool(rec["rivals"].get(i, {}).get("pass")) for i in CONTRAST_IDS}, f"{FLOOR_REC.name}: {rec.get('verdict')}"


def rivals_block(A, r_blr, r_e3=None, floors=None, sizes=None):
    """VERSION 2. The secondary readouts: SETTLING IN, R1, R5 by contrast on Best-LR's residual (with floor);
    R4, R6, R7 by size. Tertiary: E3's twins of every contrast readout, and R2, R3, R8, R4's day-matched contrast and
    R7's dose within weekday on Best-LR's residual (no prediction, no floor)."""
    floors = floors or {i: False for i in CONTRAST_IDS}
    sizes = sizes or {i: (None, None, None, None) for i in SIZE_IDS}
    sec = {}
    for i in IDS:
        sec[i] = read_one(i, A, r_blr, floors.get(i, False)) if i in CONTRAST_IDS else read_size(i, A, sizes)
    ter = {}
    for i in ("R2", "R3", "R6", "R8", "R4", "R7"):
        o = readout(i, A, r_blr)
        ter[f"{i} (Best-LR residual; tertiary since v2)"] = o if "not_read" in o else {
            **o, "word": reading_word(o["F"], o["R"])}
    ter["reasons"] = {"R2": "outcome-based strata bias the nulls (v1 floor)", "R3": "outcome-based strata bias the "
                      "nulls (v1 floor)", "R8": "time and intervening rows are collinear (v1 floor)",
                      "R4": "day-matched contrast: tertiary since v2 (its rival is read by size)",
                      "R7": "dose within weekday: tertiary since v2 (its rival is read by size)",
                      "R6": "untested (M2): a per-combination constant is absorbed by Best-LR's one-hots at "
                            "any size, so its size exclusion was built in"}
    if r_e3 is not None:
        for i in ALL_IDS:
            o = readout(i, A, r_e3)
            ter[f"{i} (E3 residual)"] = o if "not_read" in o else {**o, "word": reading_word(o["F"], o["R"])}
    not_excl = [i for i in IDS if sec[i].get("word") not in ("FORGETTING SIDE", "EXCLUDED BY SIZE")]
    return {"readouts": sec, "not_excluded": not_excl, "untested": list(UNTESTED), "suffix": rival_suffix(not_excl),
            "forgetting_wording_allowed": not not_excl, "tertiary": ter}


def rival_suffix(not_excl):
    return (" (RIVALS NOT EXCLUDED AS THE WHOLE DROP: " + (", ".join(not_excl) if not_excl else "none")
            + "; UNTESTED: " + ", ".join(UNTESTED) + ")")


def tertiary_extra(A, r, dur=None, y=None):
    """Other readouts (exploratory, no prediction): SETTLING IN's gap dose and rapid-answer exclusion; R1's section
    change with no gap; R2 (i) the open step; R3 x R1's 2 x 2; R4's empty weekdays; R5's 1-6 h; R7's sentinel."""
    out = {}
    rows, c = contrasts_on_gap_rows(A, r)
    out["SETTLING IN gap dose (slope on log(1 + gap), within learner)"] = boot_slopes(
        A["u"][rows], A["u"][rows], np.log1p(A["g"][rows]), c)[0]
    if dur is not None and y is not None:
        keep = ~((np.asarray(y) == 0) & (np.asarray(dur) < 5))
        a = side_contrast(A, A["gap"], A["same"], r)
        b = side_contrast(A, A["gap"] & keep, A["same"] & keep, r)
        out["SETTLING IN rapid wrong answers (< 5 s) excluded"] = {"T_all": a, "T_excluded": b,
                                                                   "dT": b["T"] - a["T"]}
    if A["fields"]:
        ss = A["same_section"]
        out["R1 section change with no gap (same rows: new section vs same section)"] = side_contrast(
            A, A["same_any"] & (A["prev"] >= 0) & ~ss, A["same_any"] & ss, r)
        opn = A["gap"] & np.isfinite(A["sst"]) & (A["sst"] <= A["ts"] - 3600)
        out["R2 (i) open-step gap rows (Step Start Time 1 h or more before)"] = {
            "count": int(opn.sum()), "share_of_gap_rows": float(opn.sum() / max(A["gap"].sum(), 1)),
            "T_excluding": side_contrast(A, A["gap"] & ~opn, A["same"], r)}
        days = np.unique(A["day"])
        all_days = np.arange(days.min(), days.max() + 1)
        empty = np.setdiff1d(all_days, days)
        out["R4 weekdays with no row from any learner (holidays, from structure)"] = {
            "count": int(((A["weekday"][0] - A["day"][0] + empty) % 7 < 5).sum())}
        out["R7 clock-time sentinel"] = A["clock"]
        if "mastered" in A:
            m = A["mastered"]
            out["R3 x R1 (T by mastered x same-section)"] = {
                f"{'mastered' if mm else 'unmastered'}, {'same' if s_ else 'new'} section": side_contrast(
                    A, A["gap"] & (m == mm) & (ss == s_), A["same"] & (m == mm), r)
                for mm in (True, False) for s_ in (True, False)}
    out["R5 returns of 1-6 h against same-session rows"] = side_contrast(
        A, (A["g"] >= 1 / 24) & (A["g"] < 6 / 24), A["same_any"], r)
    return out


# ---------------------------------------------------------------- floors (spent half A only)
def _libs():
    import flight2_floor as FL
    F, R, LB, KT = FL.libs(HALF_A_CACHE)
    return FL, F, R, LB, KT


def halfA_inputs(y=None):
    FL, F, R, LB, KT = _libs()
    z = np.load(HALF_A_CACHE / "rows-main.npz")
    df, Q = FL.frame_from_arrays({k: z[k] for k in FL.STRUCT_ARRAYS})
    s = np.load(HALF_A_STRUCT / "rows-main.npz")
    assert all(np.array_equal(s[k], z[k], equal_nan=(k == "gap_days")) for k in FL.STRUCT_ARRAYS if k != "Q"), \
        "the half-A structure cache is not aligned with the re-flight's half-A cache"
    sj = json.loads((HALF_A_STRUCT / "structure.json").read_text())
    struct = {"section": s["section"], "sst": s["sst"], "t0": sj["rows"]["t0"]}
    ctx = LB.contexts(df)["all-returns"]
    return df, Q, ctx, struct


def plant(rid, A, df, a, seed):
    """A rival world: flight 1's plain truth plus the rival's effect (no forgetting). Returns (y, p_true)."""
    FL, F, R, LB, KT = _libs()
    y0, pt = R.truth(df, "plain", seed)
    lg = np.log(pt / (1 - pt))
    rng = np.random.default_rng(seed + 50000)
    pen = np.zeros(A["n"])
    redraw = None
    if rid == "SETTLING IN":
        pen = a * A["start"]
    elif rid == "R1":
        pen = a * A["new_section3"]
    elif rid == "R2":
        redraw = A["gap"] & (A["prev"] >= 0) & (y0[np.maximum(A["prev"], 0)] == 0)
        pen = a * redraw
    elif rid == "R3":
        import flight2_secondary as FS
        m0 = FS.mastered({"ts": A["ts"], "user_id": A["u"], "combo": A["combo"], "cfa": y0,
                          "hints": np.zeros(A["n"], np.int64)})
        redraw = A["gap"] & ~m0
        pen = a * redraw
    elif rid == "R4":
        ld = A["u"] * (int(A["day"].max()) + 1) + A["day"]
        _, ldi = np.unique(ld, return_inverse=True)
        ldi = ldi.ravel()
        retday = np.bincount(ldi, A["gap"].astype(float)) > 0
        pen = a * retday[ldi] - rng.normal(0, 0.3, int(ldi.max()) + 1)[ldi]
    elif rid == "R5":
        pen = a * (A["g"] >= 1 / 24)
    elif rid == "R6":
        share = np.bincount(A["combo"], A["gap"].astype(float)) / np.maximum(np.bincount(A["combo"]), 1)
        zc = (share - share.mean()) / (share.std() or 1)
        pen = a * zc[A["combo"]]
    elif rid == "R7":
        pen = a * (A["weekday"] == 0)
    elif rid == "R8":
        pen = a * np.where(A["prev"] >= 0, np.log1p(np.maximum(A["interv"], 0)), 0.0)
    p = 1 / (1 + np.exp(-(lg - pen)))
    if redraw is not None:
        y = y0.copy()
        y[redraw] = (rng.random(int(redraw.sum())) < p[redraw]).astype(y0.dtype)
    else:
        y = (rng.random(A["n"]) < p).astype(np.int32)
    return y, p


def structure_inputs(half):
    """(df, Q, ctx, struct) on spent half A (the re-flight cache's frame with the rehearsal structure's two fields), or
    on half B's STRUCTURE-ONLY cache (no outcome: built after G2, as the floor of record)."""
    import flight2_floor as FL
    if half == "A":
        return halfA_inputs()
    F, R, LB, KT = FL.libs(HALF_B_STRUCT)
    df, Q = FL.structure_frame(HALF_B_STRUCT)
    s_ = np.load(HALF_B_STRUCT / "rows-main.npz")
    sj = json.loads((HALF_B_STRUCT / "structure.json").read_text())
    return df, Q, LB.contexts(df)["all-returns"], {"section": s_["section"], "sst": s_["sst"], "t0": sj["rows"]["t0"]}


def fit_world_iter(df, Q, y, max_iter):
    """flight2_floor.fit_world (Best-LR out of fold, C = 1, lbfgs) with `max_iter` as an argument (COPIED; that file
    fixes 1,000). Returns (pred, iterations per fold)."""
    from sklearn.linear_model import LogisticRegression
    import warnings
    import flight2_floor as FL
    _, _, _, KT = FL.libs()
    sim = df[["user_id", "item_id", "timestamp", "skill_id"]].copy()
    sim["correct"] = y
    X = KT.encode(sim, Q, True)
    pred = np.zeros(len(sim))
    users = sim.user_id.values
    iters = []
    for tu in KT.folds(np.unique(users)):
        tem = np.isin(users, tu)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            m = LogisticRegression(solver="lbfgs", max_iter=max_iter, C=1.0).fit(X[~tem], y[~tem])
        iters.append(int(m.n_iter_[0]))
        pred[tem] = m.predict_proba(X[tem])[:, 1]
    return pred, iters


def _fit_job(rid, a, seed, half="A"):
    """One rival world (planted outcomes only), fitted out of fold by Best-LR (flight2_floor.fit_world)."""
    os.nice(19)
    import flight2_floor as FL
    df, Q, ctx, struct = structure_inputs(half)
    A = inputs(df, ctx, struct)
    y, pt = plant(rid, A, df, a, seed)
    mi = SIZE_MAX_ITER if rid in SIZE_IDS else 1000
    pred, iters = fit_world_iter(df, Q, y, mi) if rid in SIZE_IDS else FL.fit_world(df, Q, y)
    fp = SCR2 / ("rival-floors" if half == "A" else "rival-size-B") / f"{rid.replace(' ', '_')}-a{a:.4f}.npz"
    fp.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(fp, y=y, pred=pred, p_true=pt, iters=np.array(iters))
    return rid, a, str(fp)


SEEDS = {rid: 7001 + j for j, rid in enumerate(ALL_IDS)}         # v1's seeds, kept (the prior of)
# starting sizes. v2 starts the contrast rivals at v1's last sizes (calibration only; the rule is the reaching)
A0 = {"SETTLING IN": 1.0639, "R1": 3.0, "R5": 0.5862, "R2": 0.4, "R3": 0.4, "R4": 0.3, "R6": 0.3, "R7": 0.3, "R8": 0.15}


def plain_T(A, r):
    return side_contrast(A, A["gap"], A["same"], r)


def real_blr_T():
    """Half A's own Best-LR deficit on the judged statistic, all rows (spent): the floor's size."""
    FL, F, R, LB, KT = _libs()
    z = np.load(HALF_A_CACHE / "rows-main.npz")
    users = z["user_id"]
    pred = np.full(len(users), np.nan)
    for f, tu in enumerate(KT.folds(np.unique(users))):
        pred[np.isin(users, tu)] = np.load(HALF_A_CACHE / "jobs" / f"harness-main-Best-LR-f{f}.npy")
    df, Q, ctx, struct = halfA_inputs()
    A = inputs(df, ctx, struct)
    return plain_T(A, z["cfa"].astype(float) - pred)


def floors(workers=3):
    """VERSION 2 on spent half A. The contrast rivals (SETTLING IN, R1 v2, R5): the rival world is sized (up
    to 4 fits, a <= SIZING_CAP) until Best-LR's plain T reaches REF_DEFICIT; then the three floor clauses (module
    docstring). The size rivals (R4, R6, R7): one world at a = SIZE_CAP, its plain T recorded for the size route."""
    from concurrent.futures import ProcessPoolExecutor
    import flight2
    FL, F, R, LB, KT = _libs()
    df, Q, ctx, struct = halfA_inputs()
    A0in = inputs(df, ctx, struct)
    target = real_blr_T()
    tT = REF_DEFICIT
    rec = {"rule": "flight 2 Amendment 6: rival readouts on spent half A, R1 v3; contrast floors (A5.4's "
                   "rule, sizing cap 6) and the size route's half-A cap worlds (a = 3, Best-LR max_iter 5,000, "
                   "convergence required)",
           "target_real_best_lr_T_halfA": target, "reference_deficit": REF_DEFICIT, "clock_sentinel_halfA": A0in["clock"],
           "rivals": {}, "size": {}, "v1_record": "out/flight2-rival-floors-v1.json",
           "v2_record": "out/flight2-rival-floors-v2.json"}
    todo = list(CONTRAST_IDS)
    sizes = {i: [A0[i]] for i in todo}
    worlds = {}
    with ProcessPoolExecutor(max_workers=min(3, workers)) as ex:
        size_jobs = [i for i in SIZE_IDS if not (i == "R7" and not A0in["clock"]["pass"])]
        for step in range(4):
            jobs = [(i, sizes[i][-1]) for i in todo if (i not in worlds or worlds[i]["T"] > tT)
                    and not (i in worlds and worlds[i]["a"] >= SIZING_CAP)]
            if step == 0:
                jobs += [(i, SIZE_CAP) for i in size_jobs]
            if not jobs:
                break
            for rid, a, fp in ex.map(_fit_job, [j[0] for j in jobs], [j[1] for j in jobs], [SEEDS[j[0]] for j in jobs]):
                z = np.load(fp)
                Ar = inputs(df, ctx, struct, z["y"])
                T = plain_T(Ar, z["y"] - z["pred"])["T"]
                conv = bool((z["iters"] < (SIZE_MAX_ITER if rid in SIZE_IDS else 1000)).all())
                if rid in SIZE_IDS:
                    rec["size"][rid] = {"a": a, "cap_plain_T": T, "converged": conv, "max_iter": SIZE_MAX_ITER,
                                        "iters": [int(x) for x in z["iters"]], "file": fp,
                                        "limit": abs(REF_DEFICIT) * SIZE_FRACTION,
                                        "within_limit_halfA": bool(abs(T) <= abs(REF_DEFICIT) * SIZE_FRACTION)}
                    continue
                worlds[rid] = {"a": a, "file": fp, "T": T, "converged": conv}
                if T > tT:
                    sizes[rid].append(float(min(SIZING_CAP, a * (tT / T if T < 0 else 3.0) * 1.1)))
    nulls = [(f, n, np.load(p_)) for f, n, p_ in FL.halfA_worlds()]
    phi = np.load(HALF_A_CACHE / "jobs" / "floor-world-phi0.3.npz")
    for rid in CONTRAST_IDS:
        w = worlds[rid]
        z = np.load(w["file"])
        Ar = inputs(df, ctx, struct, z["y"])
        rv = readout(rid, Ar, z["y"] - z["pred"])
        Ap = inputs(df, ctx, struct, phi["y"])
        pv = readout(rid, Ap, phi["y"] - phi["pred"])
        nf, nr = [], []
        for _, _, zz in nulls:
            An = inputs(df, ctx, struct, zz["y"])
            o = readout(rid, An, zz["y"] - zz["pred"])
            nf.append(o["F"]["T"])
            nr.append(o["R"]["T"])
        PF, PR = R.pooled(nf), R.pooled(nr)
        cent = bool(-EDGE <= PF["ci"][0] and PF["ci"][1] <= EDGE and -EDGE <= PR["ci"][0] and PR["ci"][1] <= EDGE)
        rw, pw = reading_word(rv["F"], rv["R"]), reading_word(pv["F"], pv["R"])
        sized = bool(w["T"] <= tT)
        rec["rivals"][rid] = {"a": w["a"], "sizes_tried": sizes[rid], "rival_world_plain_T": w["T"], "sized": sized,
                              "converged": w["converged"], "rival_world": {**rv, "word": rw},
                              "phi0.3": {**pv, "word": pw}, "nulls_pooled_F": PF, "nulls_pooled_R": PR,
                              "nulls_centred": cent,
                              "pass": bool(sized and rw == "RIVAL SIDE" and pw == "FORGETTING SIDE" and cent)}
    k = sum(v["pass"] for v in rec["rivals"].values())
    kz = sum(v["within_limit_halfA"] and v["converged"] for v in rec["size"].values())
    rec.update(code_sha256=flight2.code_hashes(), run_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               verdict=f"RIVAL FLOORS V3: {k} OF {len(CONTRAST_IDS)} CONTRAST FLOORS PASS; "
                       f"{kz} OF {len(SIZE_IDS)} SIZE RIVALS WITHIN THE LIMIT AND CONVERGED ON HALF A")
    FLOOR_REC.write_text(json.dumps(rec, indent=1, default=float) + "\n")
    print(rec["verdict"])
    return rec


def size_B(workers=3):
    """The size route on half B's STRUCTURE-ONLY cache: R4, R6, R7's worlds at a = SIZE_CAP, planted (no
    outcome), fitted by Best-LR; their plain T against the same limit. After G2 (the structure cache is built then),
    before RUN-OPEN. Writes SIZE_REC_B once."""
    from concurrent.futures import ProcessPoolExecutor
    import flight2
    import flight2_floor as FL
    FL.require_code_check()
    if SIZE_REC_B.exists():
        raise SystemExit(f"refused: {SIZE_REC_B.name} exists")
    df, Q, ctx, struct = structure_inputs("B")
    A0in = inputs(df, ctx, struct)
    rec = {"rule": "flight 2 Amendment 6: the size route on half B's structure-only cache (planted outcomes)",
           "reference_deficit": REF_DEFICIT, "limit": abs(REF_DEFICIT) * SIZE_FRACTION, "clock_sentinel_halfB": A0in["clock"],
           "size": {}}
    jobs = [i for i in SIZE_IDS if not (i == "R7" and not A0in["clock"]["pass"])]
    with ProcessPoolExecutor(max_workers=min(3, workers)) as ex:
        for rid, a, fp in ex.map(_fit_job, jobs, [SIZE_CAP] * len(jobs), [SEEDS[j] for j in jobs], ["B"] * len(jobs)):
            z = np.load(fp)
            Ar = inputs(df, ctx, struct, z["y"])
            T = plain_T(Ar, z["y"] - z["pred"])["T"]
            rec["size"][rid] = {"a": a, "cap_plain_T": T, "converged": bool((z["iters"] < SIZE_MAX_ITER).all()),
                                "max_iter": SIZE_MAX_ITER, "iters": [int(x) for x in z["iters"]],
                                "within_limit_halfB": bool(abs(T) <= rec["limit"])}
    rec.update(code_sha256=flight2.code_hashes(), run_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    SIZE_REC_B.write_text(json.dumps(rec, indent=1, default=float) + "\n")
    print(json.dumps(rec["size"], default=float))
    return rec


def refuse_tracked(fp):
    """(G2 m5): a positivity record is written once; one tracked in git is never overwritten."""
    import subprocess
    r = subprocess.run(["git", "ls-files", "--error-unmatch", str(fp)], cwd=HERE, capture_output=True, text=True)
    if r.returncode == 0:
        raise SystemExit(f"REFUSED: {Path(fp).name} is a committed record (written once); it is not overwritten")


def positivity(half):
    """Structure-only positivity counts (no outcome) for the contrast readouts (SETTLING IN, R1, R5) and, tertiary,
    the size rivals' contrasts."""
    refuse_tracked(HERE / "out" / f"flight2-rival-positivity-{half}.json")
    df, Q, ctx, struct = structure_inputs(half)
    A = inputs(df, ctx, struct)
    zero = np.zeros(A["n"])
    out = {"half": half, "rule": f"each side >= {MIN_LEARNERS} learners and >= {MIN_ROWS} rows", "readouts": {},
           "clock_sentinel": A["clock"], "version": 2}
    for rid in ALL_IDS:
        if rid in ("R2", "R3"):
            out["readouts"][rid] = "tertiary (needs outcomes)"
            continue
        o = readout(rid, A, zero)
        if "not_read" in o:
            out["readouts"][rid] = f"NOT READ ({o['not_read']})"
            continue
        out["readouts"][rid] = {"F": {k: o["F"][k] for k in ("learners", "rows")},
                                "R": {k: o["R"][k] for k in ("learners", "rows")},
                                "positive": positivity_ok((o["F"], o["R"])),
                                "role": "secondary" if rid in CONTRAST_IDS else "tertiary"}
    fp = HERE / "out" / f"flight2-rival-positivity-{half}.json"
    fp.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps(out, indent=1, default=float))
    return out


# ---------------------------------------------------------------- self-test
_N3 = r"[+-]\d\.\d{3}"
_ERR = r"error: [A-Za-z][A-Za-z0-9_]*"      # (G2 m2): an exception in a report-only readout, by its type
GRAMMAR_CONTRAST = (rf"^(?P<id>SETTLING IN|R1|R5): ((FORGETTING SIDE|RIVAL SIDE|NOT SEPARATED), F {_N3} \[{_N3}, "
                    rf"{_N3}\], R {_N3} \[{_N3}, {_N3}\]|NOT READ \((positivity|fields|floor|{_ERR})\))$")
GRAMMAR_SIZE = (rf"^(?P<id>R4|R7): (EXCLUDED BY SIZE \((?P<form>learner-day effect on return days|Monday main "
                rf"effect)\), cap T half A {_N3}, half B {_N3}|NOT READ \((size|fields|convergence|{_ERR})\))$")
GRAMMAR_ONE = GRAMMAR_CONTRAST          # kept for the contrast readouts
# (G2 m1): only A5.3's order, no repeats: the 63 ordered non-empty subsets of the six ids, spelled out
_ORDERED = "|".join(sorted((", ".join(c) for k in range(len(IDS), 0, -1)
                            for c in __import__("itertools").combinations(IDS, k)), key=len, reverse=True))
SFX_RIV = (rf" \(RIVALS NOT EXCLUDED AS THE WHOLE DROP: (none|{_ORDERED}); UNTESTED: R2, R3, R6, R8, R9, R10, "
           rf"R11\)")                   # Amendment 9 (M3): "excluded" means excluded as the whole drop


def grammar_for(rid):
    if rid in CONTRAST_IDS:
        return GRAMMAR_CONTRAST.replace("(?P<id>SETTLING IN|R1|R5)", rid)
    return GRAMMAR_SIZE.replace("(?P<id>R4|R7)", rid).replace(
        "(?P<form>learner-day effect on return days|Monday main effect)", SIZE_FORM[rid])


def selftest():
    import re
    chk = {}
    FL, F, R, LB, KT = _libs()
    df, Q, ctx, struct = halfA_inputs()
    nulls = FL.halfA_worlds()
    z = np.load(nulls[0][2])
    r = z["y"] - z["pred"]
    A = inputs(df, ctx, struct, z["y"])
    D_ref, meta = F.stat(2, ctx, r)
    cs = cell_stat(A["u"], A["key"], A["gap"], A["same"], r, None, A["nl"])
    D = cs["D"][np.isfinite(cs["D"])]
    chk["cell_stat equals flight1_bridge06.stat(2) on a half-A null world (1e-12)"] = bool(
        len(D) == len(D_ref) and np.allclose(D, D_ref, atol=1e-12, rtol=0) and int(cs["W"].sum()) == meta["gap_rows"])
    k2 = cell_stat(A["u"], A["key"], A["gap"], A["same"], r, np.zeros(A["n"], np.int64), A["nl"])
    chk["a constant extra key changes nothing"] = bool(np.allclose(np.nan_to_num(k2["D"]), np.nan_to_num(cs["D"]), atol=1e-15))
    b = boot_mean(np.arange(10.0))
    chk["boot_mean: mean, ordered CI, seed fixed"] = b["T"] == 4.5 and b["ci"][0] < 4.5 < b["ci"][1] and \
        boot_mean(np.arange(10.0)) == b
    rng = np.random.default_rng(1)
    uu = np.repeat(np.arange(300), 50)
    x = rng.normal(size=len(uu))
    yy = 0.7 * x + rng.normal(0, 0.1, len(uu)) + uu * 0.01
    s1 = boot_slopes(uu, uu, x, yy)[0]
    chk["boot_slopes recovers a slope of .7 within learner"] = abs(s1["T"] - 0.7) < 0.01 and s1["ci"][0] < 0.7 < s1["ci"][1]
    chk["reading words"] = (reading_word({"ci": [-.02, -.01]}, {"ci": [-.03, -.01]}) == "FORGETTING SIDE"
                            and reading_word({"ci": [-.01, .01]}, {"ci": [-.03, -.01]}) == "RIVAL SIDE"
                            and reading_word({"ci": [-.01, .01]}, {"ci": [-.01, .01]}) == "NOT SEPARATED"
                            and reading_word({"ci": [.01, .02]}, {"ci": [-.03, -.01]}) == "NOT SEPARATED")
    # v2 ids and routes
    chk["A9 (M2): five secondary rivals; R2, R3, R6, R8 tertiary and untested"] = IDS == (
        "SETTLING IN", "R1", "R4", "R5", "R7") and set(ALL_IDS) - set(IDS) == {"R2", "R3", "R6", "R8"} and \
        UNTESTED == ("R2", "R3", "R6", "R8", "R9", "R10", "R11")
    chk["v1's seeds kept"] = SEEDS["R1"] == 7002 and SEEDS["R4"] == 7005 and SEEDS["R5"] == 7006 and SEEDS["R7"] == 7008
    nw = A["new_section3"]
    chk["R1 v2: new-section rows are within a pair's first 3 rows in a section reached from another"] = bool(
        nw.sum() > 0 and not (nw & (A["prev"] < 0)).any())
    lim = abs(REF_DEFICIT) * SIZE_FRACTION
    chk["size route: EXCLUDED BY SIZE needs both halves within 1/3 of .075"] = (
        size_word(-0.006, -0.01) == "EXCLUDED BY SIZE" and size_word(-0.006, -lim - 1e-9) is None
        and size_word(-0.073, -0.001) is None and size_word(None, -0.001) is None and abs(lim - 0.025) < 1e-12)
    strs = {}
    for rid in CONTRAST_IDS:
        strs[rid] = read_one(rid, A, r, True)["string"]
    fake = {"R4": (-0.073, -0.07, True, True), "R7": (-0.003, None, True, None)}
    fake_ok = {"R7": (-0.003, -0.009, True, True)}
    for rid in SIZE_IDS:
        strs[rid] = read_size(rid, A, fake)["string"]
    chk["each secondary string is in its grammar"] = all(re.match(grammar_for(i), strs[i]) for i in IDS)
    s7 = read_size("R7", A, fake_ok)["string"]
    chk["A9 (M2): R7's exclusion names its form; R4 and a missing half-B record NOT READ (size)"] = (
        s7 == "R7: EXCLUDED BY SIZE (Monday main effect), cap T half A -0.003, half B -0.009"
        and bool(re.match(grammar_for("R7"), s7)) and strs["R4"] == "R4: NOT READ (size)"
        and strs["R7"] == "R7: NOT READ (size)"
        and not re.match(grammar_for("R7"), "R7: EXCLUDED BY SIZE, cap T half A -0.003, half B -0.009"))
    chk["grammar refuses a size word on a contrast readout and an unknown reason"] = not re.match(
        grammar_for("R1"), "R1: EXCLUDED BY SIZE, cap T half A -0.006, half B -0.008") and not re.match(
        grammar_for("R7"), "R7: NOT READ (floor)")
    chk["no fields: R1 NOT READ (fields); R4, R7 NOT READ (fields)"] = (
        read_one("R1", {**A, "fields": False}, r, True).get("not_read") == "fields"
        and all(read_size(i, {**A, "fields": False}, fake).get("not_read") == "fields" for i in ("R4", "R7")))
    chk["a failed floor reads NOT READ (floor)"] = read_one("R5", A, r, False).get("not_read") == "floor"
    chk["A9 (M3): the suffix says AS THE WHOLE DROP, lists the rivals not excluded in order, and the untested"] = (
        rival_suffix(["SETTLING IN", "R4"]) == " (RIVALS NOT EXCLUDED AS THE WHOLE DROP: SETTLING IN, R4; UNTESTED: R2, R3, R6, R8, R9, R10, R11)"
        and rival_suffix([]) == " (RIVALS NOT EXCLUDED AS THE WHOLE DROP: none; UNTESTED: R2, R3, R6, R8, R9, R10, R11)"
        and bool(re.fullmatch(SFX_RIV, rival_suffix(list(IDS)))) and not re.fullmatch(SFX_RIV, rival_suffix(["R2"]))
        and not re.fullmatch(SFX_RIV, rival_suffix(["R6"]))
        and not re.fullmatch(SFX_RIV, " (RIVALS NOT EXCLUDED: none; UNTESTED: R2, R3, R6, R8, R9, R10, R11)"))
    chk["m1: SFX_RIV refuses a repeat and an order other than A5.3's"] = (
        not re.fullmatch(SFX_RIV, " (RIVALS NOT EXCLUDED AS THE WHOLE DROP: R1, R1; UNTESTED: R2, R3, R6, R8, R9, R10, R11)")
        and not re.fullmatch(SFX_RIV, " (RIVALS NOT EXCLUDED AS THE WHOLE DROP: R4, R1; UNTESTED: R2, R3, R6, R8, R9, R10, R11)")
        and all(re.fullmatch(SFX_RIV, rival_suffix(list(c))) for k in range(1, len(IDS) + 1)
                for c in __import__("itertools").combinations(IDS, k)))
    chk["m2: NOT READ (error: <type>) is in both grammars"] = bool(
        re.match(grammar_for("R1"), "R1: NOT READ (error: LinAlgError)")) and bool(
        re.match(grammar_for("R7"), "R7: NOT READ (error: RuntimeError)"))
    try:
        refuse_tracked(HERE / "flight2_rivals.py")
        chk["m5: a tracked record is not overwritten"] = False
    except SystemExit as e:
        chk["m5: a tracked record is not overwritten"] = str(e).startswith("REFUSED")
    blk = rivals_block(A, r, None, {i: True for i in CONTRAST_IDS}, {"R4": (-0.07, -0.07, True, True),
                                                                      "R7": (-0.003, -0.004, True, True)})
    chk["a size world that did not converge reads NOT READ (convergence), never EXCLUDED"] = (
        read_size("R7", A, {"R7": (-0.006, -0.007, False, True)})["string"] == "R7: NOT READ (convergence)"
        and read_size("R7", A, {"R7": (-0.006, -0.007, True, False)})["string"] == "R7: NOT READ (convergence)"
        and bool(re.match(grammar_for("R7"), "R7: NOT READ (convergence)")))
    chk["R1 v3 drops new-section rows from the same rows on both sides"] = (
        "same & ~nw" in __import__("inspect").getsource(readout))
    chk["block: size rivals EXCLUDED count as excluded; R4 not; order kept"] = (
        "R7" not in blk["not_excluded"] and "R4" in blk["not_excluded"]
        and blk["not_excluded"] == [i for i in IDS if i in blk["not_excluded"]])
    chk["block: R2, R3, R6, R8 in the tertiary part with their reasons"] = all(
        any(k.startswith(i + " (Best-LR") for k in blk["tertiary"]) and i in blk["tertiary"]["reasons"]
        for i in ("R2", "R3", "R6", "R8"))
    chk["predictions: FORGETTING SIDE for the contrasts, EXCLUDED BY SIZE for the size rivals"] = (
        all(PREDICTION[i] == "FORGETTING SIDE" for i in CONTRAST_IDS)
        and all(PREDICTION[i] == "EXCLUDED BY SIZE" for i in SIZE_IDS))
    for rid in ALL_IDS:
        if rid == "R7" and not A["clock"]["pass"]:
            continue
        y, p = plant(rid, A, df, 0.5, SEEDS[rid])
        chk[f"plant {rid} runs and is a 0/1 world"] = bool(set(np.unique(y)) <= {0, 1} and len(y) == A["n"])
    ok = all(chk.values())
    print(json.dumps({"selftest": "PASS" if ok else "FAIL", "checks": chk, "clock_halfA": A["clock"],
                      "strings_on_a_null_world": strs}, indent=1, default=float))
    return 0 if ok else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["--floors"]:
        floors(int(a[a.index("--workers") + 1]) if "--workers" in a else 3)
        sys.exit(0)
    if a[:1] == ["--positivity"]:
        positivity(a[1])
        sys.exit(0)
    if a[:1] == ["--size"] and a[1:2] == ["B"]:
        size_B(int(a[a.index("--workers") + 1]) if "--workers" in a else 3)
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
