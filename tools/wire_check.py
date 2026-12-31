#!/usr/bin/env python3
"""What must be handed on from one day to the next? Two single returns to a skill are put together and held against the third day.

    python3 tools/wire_check.py my_log.csv                                          a log you have: learner, step, day, right (and class, if known)
    python3 tools/wire_check.py --part contributing/parts/my_part.py                small schools, with the model as it is and with your part in it
    python3 tools/wire_check.py --part contributing/parts/my_part.py --size 1       the same at another size of your part
    python3 tools/wire_check.py --school                                            the model as it is, alone

The parts of a simulator are joined by wires: what one hands to the next. If a wire carries too little, parts that are each right alone go wrong
together. This asks it of learners over time. A learner meets a skill on day A, again on day B, again on day C. From one half of the learners two
maps are learned: from A to B, and from B to C. Put together they foretell C from A for the other half, and the other way round. Only what the
wire carries gets across day B. Three wires are tried:

  day's score     how the day at this skill went, and nothing else
  blind level     one number, found: what the day and all work on OTHER skills say of the next return. It does not know of earlier visits
  whole level     the same, and it knows how earlier visits to this skill went

The distance: high and low starters are the top and bottom quarter by their score on day A. How far apart are they on day C, less how far apart the
joined maps put them? Near 0: the wire carries enough. Above 0: learners differ more than what got across, so something was left behind. Below 0:
it sets them too far apart. In points of 100, at the first answer of the day.

  JOINS           the whole range lies within --within points of 0 (5 if you say nothing: a size to try and no standard), and so does the average
                  over all of these returns
  DOESN'T JOIN    one of the two ranges lies wholly beyond a third of that
  CAN'T TELL      anything else, or too few learners who came back twice

A range such as +2 to +4 fits the first two. Then JOINS wins: something is left behind, and all of it is less than you said you would let pass. The
report says so where it happens.

All of this is about learners who came back twice to a skill. Whoever came once or twice in all is in the log and not in the answer.

A log is a CSV file with the columns learner, step, day, right (1 or 0), in the order in which the answers came. day is a whole number. An answer
with help counts as you enter it; 0 is the usual choice. It is read on your own computer and goes nowhere.
"""
from __future__ import annotations

import argparse
import csv
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
WIRES = ("day's score", "blind level", "whole level")
JOINS, NOT, OPEN = "JOINS", "DOESN'T JOIN", "CAN'T TELL"
GROUPS, CELLS, EASE, LEAN, LONG = 20, 25, 3, 20.0, 21     # groups left out in turn; groups of a wire's number and of the skills' ease; a thin cell leans
#                                                           on the line through the others with the weight of 20 returns; a wait of 21 days or more is a long one
FEWEST = 60                                               # learners with three visits, below which nothing is said
T19 = 2.093                                               # Student's t for 20 groups left out in turn, 95 in 100


# ------------------------------------------------------------------------------------------------------------------------ visits
def nameless(names):
    """How many of the names are empty."""
    return sum(x is None or x != x or not str(x).strip() for x in np.asarray(names).tolist())


def visits(learner, step, day, right, cls=None):
    """One row for each learner, skill and day. The answers of a day keep their order."""
    for what, x in (("learner", learner), ("step", step), ("class", cls)):
        if x is not None and (empty := nameless(x)):
            raise ValueError(f"{empty} rows have no {what}. Rows without a name are not all the same {what}: give each its own, or leave them out"
                             + (". Or leave out the whole column" if what == "class" else ""))
    u, s = (np.unique(np.asarray(x), return_inverse=True)[1] for x in (learner, step))
    day, y = np.asarray(day, float), np.asarray(right, float)
    if not (len(u) == len(s) == len(day) == len(y)) or not len(y):
        raise ValueError("the log is empty, or its columns are not equally long")
    if not np.isin(y, (0, 1)).all():
        raise ValueError("right is 1 or 0 on every row")
    if not np.isfinite(day).all() or (day != np.floor(day)).any():
        raise ValueError("day is a whole number on every row")
    c = u if cls is None else np.unique(np.asarray(cls), return_inverse=True)[1]
    if cls is not None and len(np.unique(u * (c.max() + 1) + c)) != u.max() + 1:
        raise ValueError("a learner stands in more than one class. Leave the column out, or give each learner one")
    o = np.lexsort((np.arange(len(y)), day, s, u))
    u, s, day, y, c = u[o], s[o], day[o], y[o], c[o]
    new = np.r_[True, (u[1:] != u[:-1]) | (s[1:] != s[:-1]) | (day[1:] != day[:-1])]
    at, v = np.flatnonzero(new), np.cumsum(new) - 1
    V = {"u": u[at], "s": s[at], "day": day[at], "c": c[at], "first": y[at], "n": np.bincount(v).astype(float), "right": np.bincount(v, y)}
    V["again"] = np.r_[False, (V["u"][1:] == V["u"][:-1]) & (V["s"][1:] == V["s"][:-1])]     # is the row before the same learner's last visit here?
    V["wait"] = np.where(V["again"], np.r_[0, np.diff(V["day"])], 0)
    return V


def earlier(V, x):
    """(sum of x over the learner's earlier visits to this skill, sum over their earlier days on other skills)."""
    total = np.cumsum(x) - x
    here = total - total[np.maximum.accumulate(np.where(V["again"], 0, np.arange(len(x))))]
    o = np.lexsort((V["day"], V["u"]))
    u, d, z = V["u"][o], V["day"][o], np.cumsum(x[o]) - x[o]
    z = z[np.maximum.accumulate(np.where(np.r_[True, (u[1:] != u[:-1]) | (d[1:] != d[:-1])], np.arange(len(o)), 0))]        # up to the day before
    z = z - z[np.maximum.accumulate(np.where(np.r_[True, u[1:] != u[:-1]], np.arange(len(o)), 0))]
    everything = np.empty(len(x))
    everything[o] = z
    return here, everything - here


def cut(x, learn, k):
    return np.digitize(x, np.quantile(x[learn], np.arange(1, k) / k))


def wires(V, learn):
    """{wire: the group each visit falls in}, and the quarter by the day's score. Every border and every weight comes from the learners in `learn`."""
    k = V["s"].max() + 1
    n, r = np.bincount(V["s"][learn], V["n"][learn], k), np.bincount(V["s"][learn], V["right"][learn], k)
    nu = V["u"].astype(np.int64) * k + V["s"]
    own = np.unique(nu, return_inverse=True)[1]
    own_n, own_r = (np.bincount(own, V[x] * learn)[own] for x in ("n", "right"))            # nobody's own answers count in what is usual for them
    mean = r.sum() / n.sum()
    usual = (r[V["s"]] - own_r + 10 * mean) / (n[V["s"]] - own_n + 10)
    more = V["right"] - V["n"] * usual                                                       # right, less what is usual at this skill
    score = more / (V["n"] + 4)
    (here, others), (here_n, others_n) = earlier(V, more), earlier(V, V["n"])
    record = others / (others_n + 20)
    one = np.ones(len(score))
    blind = np.stack([one, score, more / V["n"], np.log2(V["n"]), record, record * score], 1)
    whole = np.column_stack([blind, here / (here_n + 4), (here + more) / (here_n + V["n"] + 4), np.log2(1 + here_n), V["again"]])
    a = np.flatnonzero(learn[:-1] & V["again"][1:])
    after = V["right"][a + 1] / V["n"][a + 1]
    ease = cut(((r + 10 * mean) / (n + 10))[V["s"]], learn, EASE)
    out = {"day's score": score}
    for name, X in (("blind level", blind), ("whole level", whole)):
        out[name] = X @ np.linalg.lstsq(X[a], after, rcond=None)[0]
    return {w: ease * CELLS + cut(x, learn, CELLS) for w, x in out.items()}, cut(score, learn, 4)


# ----------------------------------------------------------------------------------------------------------------------- the maps
def mean_by(cell, x):
    """For each cell the mean of x. A thin cell leans on the straight line through all cells of the same ease."""
    m, at = EASE * CELLS, np.tile(np.arange(CELLS) - (CELLS - 1) / 2, EASE)
    n, s = np.bincount(cell, minlength=m) + 1e-9, np.bincount(cell, x, m)
    per = lambda z: z.reshape(EASE, CELLS).sum(1).repeat(CELLS)  # noqa: E731
    N, mid = per(n), per(n * at) / per(n)
    slope = per(s * (at - mid)) / (per(n * (at - mid) ** 2) + 1.0)
    return (s + LEAN * (per(s) / N + slope * (at - mid))) / (n + LEAN)


def foretell(V, cell, learn, short_first, short_then):
    """For each cell at A: the chance of a right first answer at C after two waits of the given kinds, by way of B. Whether a learner comes back
    after such a wait may hang on how the day went, so that is a part of map 2 and is weighed."""
    a = np.flatnonzero(learn[:-1] & V["again"][1:])
    kind = V["wait"][a + 1] < LONG
    came = (np.r_[V["again"][1:] & (V["wait"][1:] < LONG if short_then else V["wait"][1:] >= LONG), False])[learn].astype(float)
    f = np.r_[V["first"][1:], 0][learn]
    come, right = mean_by(cell[learn], came), mean_by(cell[learn], came * f)                     # map 2, for every cell at B
    a = a[kind == short_first]
    b = cell[a + 1]                                                                              # map 1: where those in each cell at A arrive
    return mean_by(cell[a], right[b]) / np.maximum(mean_by(cell[a], come[b]), 1e-9)


def once(V, half, stay):
    """{wire: (distance, overall)}, measured less foretold, in points of 100; and how far apart the quarters lay."""
    miss, quarter, seen = {w: [] for w in WIRES}, [], []
    whole = np.r_[V["again"][1:], False] & np.r_[V["again"][2:], False, False] & stay            # A, with B and C after it
    for h in (0, 1):
        learn = stay & (half == h)
        cells, q = wires(V, learn)
        for short_first in (True, False):
            for short_then in (True, False):
                a = np.flatnonzero(whole & (half != h))
                a = a[((V["wait"][a + 1] < LONG) == short_first) & ((V["wait"][a + 2] < LONG) == short_then)]
                if len(a):
                    quarter.append(q[a]), seen.append(V["first"][a + 2])
                    for w in WIRES:
                        miss[w].append(V["first"][a + 2] - foretell(V, cells[w], learn, short_first, short_then)[cells[w][a]])
    q, y = np.concatenate(quarter), np.concatenate(seen)
    apart = lambda x: 100 * (x[q == 3].mean() - x[q == 0].mean())  # noqa: E731
    return {w: (apart(m), 100 * m.mean()) for w, m in ((w, np.concatenate(m)) for w, m in miss.items())}, apart(y)


def word(ranges, within):
    """JOINS is asked first: a range that also lies wholly beyond a third of `within` is a small miss that was allowed."""
    if not np.isfinite(ranges).all():
        return OPEN
    if all(-within <= low and high <= within for _, low, high in ranges):
        return JOINS
    return NOT if any(low > within / 3 or high < -within / 3 for _, low, high in ranges) else OPEN


def left_behind(got, w):
    """Does this wire join although something is known to be left behind?"""
    return got[w]["word"] == JOINS and any(low > got["within"] / 3 or high < -got["within"] / 3 for _, low, high in (got[w]["distance"], got[w]["overall"]))


def check(V, within=5.0, seed=0):
    """What came back: {"learners", "wholes", "apart", wire: {"distance", "overall", "word"}}; the wires are left out if there is too little."""
    whole = np.flatnonzero(np.r_[V["again"][1:], False] & np.r_[V["again"][2:], False, False])
    out = {"learners": len(np.unique(V["u"][whole])), "in the log": len(np.unique(V["u"])), "wholes": len(whole), "within": within}
    lots = np.random.default_rng([seed, 41]).permutation(V["c"].max() + 1)[V["c"]]              # classes stay together, or learners if none are given
    out["groups"] = min(GROUPS, V["c"].max() + 1)
    if out["learners"] < FEWEST or out["groups"] < GROUPS or not 0 < V["first"][whole + 2].mean() < 1:
        return out
    half, group, all_in = lots % 2, lots % GROUPS, np.ones(len(V["u"]), bool)
    with np.errstate(all="ignore"):
        mid, out["apart"] = once(V, half, all_in)
        left_out = [once(V, half, group != g)[0] for g in np.unique(group)]
    m = len(left_out)
    for w in WIRES:
        r = []
        for j in (0, 1):
            x = np.array([o[w][j] for o in left_out])
            wide = T19 * np.sqrt((m - 1) / m * ((x - x.mean()) ** 2).sum()) if m == GROUPS else np.inf
            r.append((mid[w][j], mid[w][j] - wide, mid[w][j] + wide))
        out[w] = {"distance": r[0], "overall": r[1], "word": word(np.array(r), within)}
    return out


# ----------------------------------------------------------------------------------------------------------------------- the report
def lines(got, title, simulated):
    out = [title, f"  {got['learners']} of {got['in the log']} learners came back twice to a skill, {got['wholes']} times in all. Everything here is about those returns"
           + (f", and nothing about the other {got['in the log'] - got['learners']} learners." if got["in the log"] > got["learners"] else ".")]
    if WIRES[0] not in got:
        return out + [f"  NOTHING CAN BE TOLD. It takes {FEWEST} learners who came back twice, {GROUPS} learners or classes to set against each other, and right and "
                      "wrong answers on the third day."]
    out += [f"  On the third day high and low starters lay {got['apart']:.1f} points apart.", "",
            f"  {'handed on at the second day':<30}{'distance left, points':>24}{'over all these returns':>24}"]
    for w in WIRES:
        a, b = ("{:+.1f} ({:+.1f} to {:+.1f})".format(*got[w][x]) for x in ("distance", "overall"))
        out.append(f"  {w:<30}{a:>24}{b:>24}   {got[w]['word']}")
    out += [f"  {w}: something is left behind, and all of it is less than the {got['within']:g} points you let pass. So it joins." for w in WIRES if left_behind(got, w)]
    enough = [w for w in WIRES if got[w]["word"] == JOINS]
    out += ["", f"  What must this wire carry? " + (f"The first that joins: {enough[0]}." if enough else "None of these three is shown to be enough.")]
    if enough and any(got[w]["word"] == OPEN for w in WIRES[:WIRES.index(enough[0])]):
        out.append("  A thinner one could not be told, so it may do as well.")
    return out


CANNOT = """
WHAT THIS CANNOT TELL
  Why a wire is too thin, or what is missing on it. Only that something is.
  Whether anything grows from day to day: learners who simply stay as they are would join as well.
  About one learner. "Joins" is about the average of groups, and a miss inside the range can still be there.
  That the whole level can be had from single returns. To find it, learners with several visits were needed.
  What a wait does. Who comes back, to what and when may hang on how they did.
  Learners of one class share their luck. If the log has no classes, the ranges are too narrow."""


def show(blocks, simulated):
    print("\n\n".join("\n".join(b) for b in blocks) + "\n" + CANNOT + ("\n  Anything about people. These learners are made up." if simulated else ""))


# --------------------------------------------------------------------------------------------------------------- where logs come from
def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = csv.DictReader(f)
        need = ("learner", "step", "day", "right")
        if not rows.fieldnames or not set(need) <= set(rows.fieldnames):
            raise ValueError(f"{path} needs the columns {', '.join(need)}. It has: {', '.join(rows.fieldnames or ['none'])}")
        rows = list(rows)
    try:
        return visits([r["learner"] for r in rows], [r["step"] for r in rows], [float(r["day"]) for r in rows], [float(r["right"]) for r in rows],
                      [r["class"] for r in rows] if rows and "class" in rows[0] else None)
    except (TypeError, ValueError) as e:
        raise ValueError(f"{path}: {e}") from None


def log_of(W, w):
    """A finished run as learner, step, day, right, class: practice questions on one skill. Right means right without help."""
    log = W.logs(w)
    one = log["comp"] >= 0
    who, day = log["learner"][one].astype(int), log["day"][one].astype(int)
    cal = np.array([W.calendar(d) for d in range(day.max() + 1)])
    return who, log["comp"][one].astype(int), cal[day], (log["correct"] & (log["help"] == 0))[one].astype(int), np.asarray(w.cls)[who]


def school(job):
    """One small school of made-up learners as columns, with a part in it or not."""
    seed, days, part, size = job
    sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "model")]
    import part_plugs as P
    import try_part as T
    W, asks = T.simulator(), {}
    if part:
        m, s = T.load(part)
        asks = {s["part"]: T.asker(m, s, float(m.ON) if size is None else size)}
    with P.plugged_in(W, asks):
        w = W.build(seed)
        for _ in range(days):
            W.school_day(w)
    return log_of(W, w)


def schools(part, size, days, count):
    os.environ["OVERRIDE"], os.environ["OMP_NUM_THREADS"] = "", "1"
    with ProcessPoolExecutor(max(1, min(4, os.cpu_count() or 1))) as pool:
        got = list(pool.map(school, [(s, days, part, size) for s in range(1, count + 1)]))
    who, step, day, right, cls = zip(*got)
    apart = lambda x: np.concatenate([1000 * j + v for j, v in enumerate(x)])  # noqa: E731  learners and classes of different schools
    return visits(apart(who), np.concatenate(step), np.concatenate(day), np.concatenate(right), apart(cls))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog="The first lines of this file say what each word means.")
    ap.add_argument("log", nargs="?", help="a CSV file with learner, step, day, right")
    ap.add_argument("--part", help="a part to put into the model; the model as it is runs beside it")
    ap.add_argument("--size", type=float, help="the size of the part (default: ON in its file)")
    ap.add_argument("--school", action="store_true", help="the model as it is, alone")
    ap.add_argument("--days", type=int, default=80, help="school days of the made-up schools (default 80)")
    ap.add_argument("--schools", type=int, default=3, help="how many schools of 300 (default 3)")
    ap.add_argument("--within", type=float, default=5.0, help="points that you would let pass (default 5)")
    a = ap.parse_args(argv)
    if (a.log is not None) + (a.part is not None) + a.school != 1:
        ap.error("name a log, or a part with --part, or --school: one of the three")
    try:
        if a.within <= 0 or a.days < 1 or a.schools < 1:
            raise ValueError("--within, --days and --schools are above 0")
        if a.log:
            show([lines(check(read_csv(a.log), a.within), a.log, False)], False)
            return 0
        part = a.part and str(Path(a.part).resolve())
        blocks = [lines(check(schools(None, None, a.days, a.schools), a.within), "THE MODEL AS IT IS", True)]
        if part:
            blocks.append(lines(check(schools(part, a.size, a.days, a.schools), a.within), f"WITH THE PART {Path(part).name}", True))
        show(blocks, True)
    except (ValueError, OSError) as e:
        print(f"NEEDS WORK  {e}")
        return 2
    except Exception as e:  # noqa: BLE001  try_part.Broken: something the author of a part can put right
        if type(e).__name__ != "Broken":
            raise
        print(f"NEEDS WORK  {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
