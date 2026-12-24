"""
Fix-queue row 28's follow-up, data side (20 Nov 2026): can T-REP (the same-day repeat advantage that separates
no_item_memory) and T-CHUNK-RT (composite over single-step RT, which separates no_chunks on average) be read from open
logs, and at what value? DEVELOPMENT EVIDENCE ONLY: every corpus read for an outcome here is spent. Written and
committed, with its sister diag/row35_sim.py, before any of it ran on a corpus or a simulated log.

CORPORA (licences in data/data-sources.json only; raw files stay in a working copy, only aggregates are
committed to diag/out/row28-35/):
  ednet-kt1            EdNet KT1 (Riiid; adults preparing for TOEIC; CC BY-NC 4.0). SPENT. Read: timestamp,
                       question_id, user_answer, with contents/questions.csv (correct_answer, part, bundle_id). Members
                       streamed from the zip (never extracted); every 10th member of the namelist (a regenerable slice).
  assist2012           ASSISTments 2012-13 skill builders (G6-8). RESERVED for flight 3: STRUCTURE ONLY.
                       Columns read: user_id, problem_id, skill_id, start_time, original, assignment_id. No outcome
                       column (correct, attempt_count, hint_count, ms_first_response, ...) is parsed: `usecols` excludes
                       them, as counted gap bins on flight 2's reserved half on structure.
  kddcup2010-bridge06  KDD Cup 2010 Bridge to Algebra 2006-07 (DataShop terms). SPENT (flights 1, re-flight). Read for
                       T-CHUNK-RT: Anon Student Id, Step Duration (sec), Correct First Attempt, Hints, KC(SubSkills).
XES3G5M is not read (reserved; MEM_FAST's own source). Nothing unpublished is read.

FEEDBACK BETWEEN REPEATS (what each corpus says):
  EdNet: VERIFIED (riiid/ednet README, KT3): "After each student solves given questions, corresponding explanations are
    given to him"; "The student can re-do the questions that he already solved before using review system". So a
    same-day repeat in KT1 is a learner-chosen re-do, with an explanation offered between (whether viewed is in KT3,
    not KT1). Timestamps are "shifted by fixed values": gaps are valid, calendar days are not, so "same day" is a gap
    of at most 24 h here.
  ASSISTments: INFERRED, not verified: a skill-builder problem ends only when the learner enters the right answer or
    takes the bottom-out hint (codebook: correct 0 when the student "saw the answer"), so the answer lies between
    repeats. No open set has repeats without feedback.

T-REP, THE STATISTIC (identical code reads the simulator's log in row35_sim.py; `trep` below).
  Rows: one learner's attempts in time order, each with item, component (EdNet: TOEIC part; ASSISTments: skill_id;
  simulator: component), time, correctness y. First meeting = the learner's first row on the item. A REPEAT EVENT is
  the learner's second row on an item within the window of its first (EdNet and simulator data side: <= 24 h; the
  simulator: the same school day). y0 = y at the first meeting. Its COMPARISON SET: the learner's first meetings of
  OTHER items of the same component inside the same window [first meeting, first meeting + window], excluding items of
  the same bundle (EdNet bundle_id; elsewhere none). Item centring: c(row) = y - mean first-meeting y of the row's item
  among the OTHER half of learners (learner halves by numpy default_rng(0) over learner index; an item with no
  first meetings in the other half drops the row). Per learner and stratum s (y0 = 1, y0 = 0, pooled):
  d_l = mean c over its repeat events in s minus mean c over the union of their comparison sets.
  T-REP_s = mean of d_l over learners with at least one event in s that has a non-empty comparison set; SE = SD/sqrt(n).
  PRIMARY: T-REP1 (after a correct first meeting): the stratum least shaped by feedback (an explanation after a success
  teaches the key little) and by outcome-selected review. T-REP0 and the pooled value are secondary. Also printed: the
  raw O4 form of discriminate_v1 (accuracy on same-window repeats minus all other rows; uncentred, unmatched).
  Known shared bias, deliberately not removed: conditioning on y0 selects learner-by-item ease (the simulator's idio
  term), so T-REP1 is positive with no item memory at all. Data and simulator compute it identically, so the target
  compares like with like; the floor reports the offset.

POSITIVITY (structure only, before any outcome is read): per corpus, learners with >= 1 repeat event that has a
  non-empty comparison set, overall and (EdNet, reading y0 only after the floor passes) per stratum. ANSWERABLE when
  >= 500 learners (overall, for assist2012; per stratum for EdNet's read). Else the verdict is "UNANSWERABLE" with the
  count and the dataset index's named alternative. Also printed: repeats per learner, the gap distribution (< 1 h, 1-24 h), and the
  share of learners with any same-window repeat.

FLOOR (EdNet structure, synthetic outcomes; nothing real is read unless it passes). y ~ Bernoulli(sigmoid(a_l + b_q +
  e_lq + PLANT x [row is a repeat event])), a_l ~ N(0, 1), b_q ~ N(0, 1), e_lq ~ N(0, .35) persistent per learner and
  item (the simulator's IDIO_SD), rng 2811. Worlds: N0 (PLANT 0), P (PLANT .5), and N0' (PLANT 0, e_lq 0). The known
  answer for P minus N0 in stratum s is the mean over its repeat events of sigmoid(eta + .5) - sigmoid(eta) (computed in
  the generator). Plant size check: the planted change must be >= 4 SE of T-REP1 in N0 (else PLANT TOO SMALL: NOT READ).
  FLOOR PASS when, for s in (1, 0): (F1) T-REP_s(P) - T-REP_s(N0) is within 50% of the known answer and at least 4 of
  its SEs (sqrt of the summed SE^2) from 0, with its sign; (F2) T-REP_s(N0') is within 3 SE of 0 (the instrument is
  unbiased when there is no selection). N0's reading is reported as the idio-selection offset.

T-CHUNK-RT (bridge06; `chunk_rt`). Steps with a first attempt correct and no hint, Step Duration finite and > 0.
  Composite = a step tagged with >= 2 KCs (`~~`); single = exactly one KC. T-CHUNK-RT = median composite duration /
  median single duration over all such steps (pooled, O3/S11's form); secondary: the median over learners with >= 10
  of each of their own ratio. SE by a learner bootstrap (500, rng 2812). The simulator reads the same (composite =
  hyperedge item, single = short item, clean = not a guess and no help). The positivity rule: >= 200 learners with
  >= 10 of each. No floor beyond that: a ratio of medians has no fitted part (stated, not hidden).

VERDICT STRINGS (fixed here):
  "T-REP ON <corpus>: ANSWERABLE (<n> learners)" | "T-REP ON <corpus>: UNANSWERABLE (<n> learners < 500)"
  "FLOOR PASS" | "FLOOR FAIL: NOT READ" | "PLANT TOO SMALL: NOT READ"
  "T-REP1 = <x> [<lo>, <hi>] (EdNet, adults, review re-dos with explanation offered)", likewise T-REP0, pooled
  "ASSIST2012: POSITIVITY <PASS|FAIL> ON STRUCTURE; OUTCOME NOT READ (reserved)"
  "T-CHUNK-RT = <x> [<lo>, <hi>] (bridge06)" | "T-CHUNK-RT: UNANSWERABLE"

    python3 diag/row28_data.py ednet-structure | ednet-floor | ednet-read | assist-structure | chunk | report
Outputs: diag/out/row28-35/*.json. Two cores at most, nice 10.
"""
from __future__ import annotations

import io
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(HERE.parent)
sys.path.insert(0, str(REPO))
from shared.paths import scratch_root  # noqa: E402

OUT = HERE / "out" / "row28-35"
SCR = scratch_root()
DAY_MS = 86_400_000
MIN_LEARNERS = 500
STEP = 10                       # every 10th EdNet member


# ------------------------------------------------------------------------------------------------ the statistics
def halves(n_learners):
    return np.random.default_rng(0).random(n_learners) < 0.5


def repeat_events(df, window):
    """df: learner (0..L-1), item, comp, t, bundle (or -1), sorted by learner then t. A repeat event is a second row on
    an item with t - t(first) <= window (window 0 with t in days: the same day). Returns (df, events' rows, their first
    meetings' rows, comparison pairs as (event id, row))."""
    df = df.reset_index(drop=True)
    ni = int(df.item.max()) + 1
    key = df.learner.values.astype(np.int64) * ni + df.item.values
    occ = pd.Series(key).groupby(key).cumcount().values
    first_idx = pd.Series(np.arange(len(df))).groupby(key).transform("first").values
    t = df.t.values.astype(np.int64)
    t = t - t.min()
    ev_rows = np.flatnonzero((occ == 1) & (t - t[first_idx] <= window))
    ev_first = first_idx[ev_rows]
    L, C, B, I = df.learner.values.astype(np.int64), df.comp.values.astype(np.int64), df.bundle.values, df.item.values
    nc = int(C.max()) + 2
    big = int(t.max()) + window + 2
    fm = np.flatnonzero(occ == 0)
    sk = (L[fm] * nc + (C[fm] + 1)) * big + t[fm]
    o = np.argsort(sk, kind="stable")
    fm, sk = fm[o], sk[o]
    g = (L[ev_first] * nc + (C[ev_first] + 1)) * big
    lo = np.searchsorted(sk, g + t[ev_first], side="left")
    hi = np.searchsorted(sk, g + t[ev_first] + window, side="right")
    cnt = hi - lo
    pe = np.repeat(np.arange(len(ev_rows)), cnt)
    pr = fm[np.repeat(lo - np.cumsum(np.r_[0, cnt[:-1]]), cnt) + np.arange(cnt.sum())] if cnt.sum() else np.zeros(0, int)
    f = ev_first[pe]
    keep = (I[pr] != I[f]) & ((B[f] < 0) | (B[pr] != B[f]))
    return df, ev_rows, ev_first, pe[keep], pr[keep]


def positivity(df, ev_rows, ev_first, pe, y0=None):
    has_cmp = np.bincount(pe, minlength=len(ev_rows)) > 0
    L = df.learner.values
    out = {"learners": int(df.learner.nunique()), "rows": int(len(df)), "repeat_events": int(len(ev_rows)),
           "events_with_comparison": int(has_cmp.sum()),
           "learners_with_any_repeat": int(len(np.unique(L[ev_rows]))),
           "learners_answerable": int(len(np.unique(L[ev_rows[has_cmp]])))}
    gap = df.t.values[ev_rows] - df.t.values[ev_first]
    out["gap_quantiles"] = [float(x) for x in np.quantile(gap, [.1, .25, .5, .75, .9])] if len(gap) else []
    if y0 is not None:
        for s in (0, 1):
            m = has_cmp & (y0 == s)
            out[f"learners_answerable_y0_{s}"] = int(len(np.unique(L[ev_rows[m]])))
    return out


def trep(df, y, ev_rows, ev_first, pe, pr):
    """T-REP per stratum (see the docstring). y: 0/1 per row of df."""
    L = df.learner.values
    nl = int(L.max()) + 1
    h = halves(nl)[L].astype(np.int64)
    item = df.item.values.astype(np.int64)
    ni = int(item.max()) + 1
    key = df.learner.values.astype(np.int64) * ni + item
    occ = pd.Series(key).groupby(key).cumcount().values
    fm = occ == 0
    s = np.bincount(item[fm] * 2 + h[fm], y[fm], 2 * ni)
    n = np.bincount(item[fm] * 2 + h[fm], minlength=2 * ni)
    other = item * 2 + (1 - h)
    ok = n[other] > 0
    c = np.where(ok, y - s[other] / np.maximum(n[other], 1), np.nan)
    y0 = y[ev_first]
    out = {}
    for name, sm in (("1", y0 == 1), ("0", y0 == 0), ("pooled", np.ones(len(ev_rows), bool))):
        ev_ok = sm & np.isfinite(c[ev_rows])
        pm = ev_ok[pe] & np.isfinite(c[pr])
        hasc = np.bincount(pe[pm], minlength=len(ev_rows)) > 0
        e = ev_ok & hasc
        le = L[ev_rows[e]]
        a = pd.Series(c[ev_rows[e]]).groupby(le).mean()
        lp = L[ev_rows[pe[pm]]]
        rows = pd.DataFrame({"l": lp, "r": pr[pm]}).drop_duplicates()
        b = pd.Series(c[rows.r.values]).groupby(rows.l.values).mean()
        d = (a - b).dropna()
        out[name] = {"value": float(d.mean()) if len(d) else None,
                     "se": float(d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 1 else None,
                     "learners": int(len(d)), "events": int(e.sum())}
    rep = np.zeros(len(df), bool)
    rep[ev_rows] = True
    out["raw_O4"] = float(y[rep].mean() - y[~rep].mean()) if rep.any() else None
    return out


def chunk_rt(learner, dur, composite, clean, n_boot=500, seed=2812):
    """T-CHUNK-RT: median composite over median single duration (clean rows), pooled; plus per-learner ratio."""
    m = clean & np.isfinite(dur) & (dur > 0)
    L, D, C = learner[m], dur[m], composite[m]
    ratio = float(np.median(D[C]) / np.median(D[~C])) if C.any() and (~C).any() else None
    df = pd.DataFrame({"l": L, "d": D, "c": C})
    g = df.groupby(["l", "c"]).d.agg(["median", "size"]).unstack()
    ok = (g["size"][True] >= 10) & (g["size"][False] >= 10) if True in g["size"] and False in g["size"] else None
    per = (g["median"][True] / g["median"][False])[ok] if ok is not None else pd.Series(dtype=float)
    out = {"pooled": ratio, "per_learner_median": float(per.median()) if len(per) else None,
           "learners_10_each": int(len(per)), "rows": int(m.sum()), "composite_rows": int(C.sum())}
    if n_boot and len(per) >= 2:
        ul = np.unique(L)
        rng = np.random.default_rng(seed)
        bs = []
        order = np.argsort(L, kind="stable")
        Ls = L[order]
        starts = np.searchsorted(Ls, ul)
        ends = np.searchsorted(Ls, ul, side="right")
        for _ in range(n_boot):
            pick = rng.integers(0, len(ul), len(ul))
            rows = np.concatenate([order[starts[p]:ends[p]] for p in pick])
            bs.append(np.median(D[rows][C[rows]]) / np.median(D[rows][~C[rows]]))
        out["pooled_se"] = float(np.std(bs, ddof=1))
    return out


# ------------------------------------------------------------------------------------------------ EdNet
def ednet_frame():
    cache = SCR / "row28" / "ednet-slice.pkl"
    if cache.exists():
        return pd.read_pickle(cache)
    q = pd.read_csv(SCR / "ednet" / "contents" / "questions.csv")
    key = dict(zip(q.question_id, q.correct_answer))
    part = dict(zip(q.question_id, q.part))
    bund = dict(zip(q.question_id, q.bundle_id))
    z = zipfile.ZipFile(SCR / "ednet-kt1.zip")
    names = [n for n in z.namelist() if n.endswith(".csv")][::STEP]
    frames = []
    for li, n in enumerate(names):
        d = pd.read_csv(io.BytesIO(z.read(n)), usecols=["timestamp", "question_id", "user_answer"])
        d["learner"] = li
        frames.append(d)
    df = pd.concat(frames, ignore_index=True)
    df["correct"] = (df.user_answer.values == df.question_id.map(key).values).astype(np.int8)
    df["comp"] = df.question_id.map(part).fillna(-1).astype(int)
    df["bundle"] = pd.factorize(df.question_id.map(bund))[0]
    df["item"] = pd.factorize(df.question_id)[0]
    df = df.rename(columns={"timestamp": "t"})[["learner", "t", "item", "comp", "bundle", "correct"]]
    df = df.sort_values(["learner", "t"], kind="stable").reset_index(drop=True)
    cache.parent.mkdir(parents=True, exist_ok=True)
    df.to_pickle(cache)
    return df


def ednet_events():
    df = ednet_frame()
    st = df.drop(columns=["correct"])
    return df, repeat_events(st, DAY_MS)


def ednet_structure():
    df, (d2, ev, ef, pe, pr) = ednet_events()
    p = positivity(d2, ev, ef, pe)
    gap = d2.t.values[ev] - d2.t.values[ef]
    p["gap_share_lt_1h"] = float((gap < 3_600_000).mean()) if len(gap) else None
    p["share_learners_with_repeat"] = p["learners_with_any_repeat"] / p["learners"]
    p["members_read"] = f"every {STEP}th of the KT1 namelist"
    p["answerable_overall"] = p["learners_answerable"] >= MIN_LEARNERS
    write("ednet-structure.json", p)


def ednet_floor():
    df, (d2, ev, ef, pe, pr) = ednet_events()
    rng = np.random.default_rng(2811)
    L, I = d2.learner.values, d2.item.values
    a = rng.normal(0, 1, L.max() + 1)[L]
    b = rng.normal(0, 1, I.max() + 1)[I]
    keys, inv = np.unique(L.astype(np.int64) * (I.max() + 1) + I, return_inverse=True)
    e = rng.normal(0, .35, len(keys))[inv]
    rep = np.zeros(len(d2), bool)
    rep[ev] = True
    u = rng.random(len(d2))
    sig = lambda x: 1 / (1 + np.exp(-x))  # noqa: E731
    res = {}
    for name, plant, idio in (("N0", 0.0, True), ("P", 0.5, True), ("N0p", 0.0, False)):
        eta = a + b + (e if idio else 0.0)
        y = (u < sig(eta + plant * rep)).astype(np.int8)
        res[name] = trep(d2, y, ev, ef, pe, pr)
        if name == "P":
            y0 = (u[ef] < sig(eta[ef])).astype(int)
            gain = sig(eta[ev] + plant) - sig(eta[ev])
            res["known"] = {"1": float(gain[y0 == 1].mean()), "0": float(gain[y0 == 0].mean())}
    v = {}
    size_ok = res["known"]["1"] >= 4 * res["N0"]["1"]["se"]
    for s in ("1", "0"):
        diff = res["P"][s]["value"] - res["N0"][s]["value"]
        se = np.hypot(res["P"][s]["se"], res["N0"][s]["se"])
        k = res["known"][s]
        v[f"F1_{s}"] = bool(abs(diff - k) <= .5 * abs(k) and diff / se >= 4 and np.sign(diff) == np.sign(k))
        v[f"F2_{s}"] = bool(abs(res["N0p"][s]["value"]) <= 3 * res["N0p"][s]["se"])
        v[f"diff_{s}"], v[f"diff_se_{s}"] = float(diff), float(se)
    verdict = ("PLANT TOO SMALL: NOT READ" if not size_ok else
               "FLOOR PASS" if all(v[k] for k in v if k.startswith("F")) else "FLOOR FAIL: NOT READ")
    write("ednet-floor.json", {"worlds": res, "checks": v, "plant_size_ok": bool(size_ok), "verdict": verdict})


def ednet_read():
    fl = json.loads((OUT / "ednet-floor.json").read_text())
    assert fl["verdict"] == "FLOOR PASS", "floor did not pass: not read"
    df, (d2, ev, ef, pe, pr) = ednet_events()
    y = df.correct.values.astype(np.int8)
    pos = positivity(d2, ev, ef, pe, y0=y[ef])
    t = trep(d2, y, ev, ef, pe, pr)
    out = {"positivity": pos, "trep": t, "verdicts": []}
    for s, lab in (("1", "T-REP1"), ("0", "T-REP0"), ("pooled", "T-REP pooled")):
        n = t[s]["learners"]
        if n < MIN_LEARNERS:
            out["verdicts"].append(f"{lab} ON ednet-kt1: UNANSWERABLE ({n} learners < {MIN_LEARNERS})")
            continue
        x, se = t[s]["value"], t[s]["se"]
        out["verdicts"].append(f"T-REP ON ednet-kt1: ANSWERABLE ({n} learners)")
        out["verdicts"].append(f"{lab} = {x:.3f} [{x - 1.96 * se:.3f}, {x + 1.96 * se:.3f}] "
                               "(EdNet, adults, review re-dos with explanation offered)")
    out["raw_O4"] = t["raw_O4"]
    write("ednet-read.json", out)


# ------------------------------------------------------------------------------------------------ ASSISTments
ASSIST_COLS = ["user_id", "problem_id", "skill_id", "start_time", "original", "assignment_id"]
OUTCOME_COLS = {"correct", "attempt_count", "hint_count", "ms_first_response", "bottom_hint", "first_action",
                "actions", "end_time", "hint_total", "overlap_time"}


def assist_structure():
    assert not set(ASSIST_COLS) & OUTCOME_COLS
    z = zipfile.ZipFile(SCR / "assist2012.zip")
    name = [n for n in z.namelist() if n.endswith(".csv")][0]
    parts = []
    with z.open(name) as fh:
        for ch in pd.read_csv(fh, usecols=ASSIST_COLS, chunksize=1_000_000, low_memory=False):
            ch = ch[ch.original == 1]
            parts.append(ch[["user_id", "problem_id", "skill_id", "start_time"]])
    d = pd.concat(parts, ignore_index=True)
    d["t"] = pd.to_datetime(d.start_time, errors="coerce").astype("int64") // 1_000_000
    d = d[d.t > 0]
    # multi-skill problems repeat per skill: one row per (user, problem, start_time), first skill
    d = d.drop_duplicates(["user_id", "problem_id", "start_time"])
    d["learner"] = pd.factorize(d.user_id)[0]
    d["item"] = pd.factorize(d.problem_id)[0]
    d["comp"] = pd.factorize(d.skill_id)[0]
    d["bundle"] = -1
    d = d.sort_values(["learner", "t"], kind="stable")[["learner", "t", "item", "comp", "bundle"]]
    d2, ev, ef, pe, pr = repeat_events(d, DAY_MS)
    p = positivity(d2, ev, ef, pe)
    p["answerable_overall"] = p["learners_answerable"] >= MIN_LEARNERS
    p["verdict"] = (f"ASSIST2012: POSITIVITY {'PASS' if p['answerable_overall'] else 'FAIL'} ON STRUCTURE; "
                    "OUTCOME NOT READ (reserved)")
    p["columns_read"] = ASSIST_COLS
    write("assist-structure.json", p)


# ------------------------------------------------------------------------------------------------ KDD bridge06
def chunk():
    f = SCR / "kddcup2010" / "bridge_to_algebra_2006_2007_train.txt"
    cols = ["Anon Student Id", "Step Duration (sec)", "Correct First Attempt", "Hints", "KC(SubSkills)"]
    d = pd.read_csv(f, sep="\t", usecols=cols, low_memory=False)
    kc = d["KC(SubSkills)"]
    nkc = kc.fillna("").str.count("~~") + kc.notna().astype(int)
    d = d[nkc >= 1]
    nkc = nkc[nkc >= 1]
    clean = ((pd.to_numeric(d["Correct First Attempt"], errors="coerce") == 1)
             & (pd.to_numeric(d["Hints"], errors="coerce") == 0)).values
    dur = pd.to_numeric(d["Step Duration (sec)"], errors="coerce").values.astype(float)
    learner = pd.factorize(d["Anon Student Id"])[0]
    r = chunk_rt(learner, dur, (nkc >= 2).values, clean)
    ok = r["learners_10_each"] >= 200
    lo, hi = r["pooled"] - 1.96 * r.get("pooled_se", np.nan), r["pooled"] + 1.96 * r.get("pooled_se", np.nan)
    r["verdict"] = f"T-CHUNK-RT = {r['pooled']:.3f} [{lo:.3f}, {hi:.3f}] (bridge06)" if ok else "T-CHUNK-RT: UNANSWERABLE"
    write("chunk-bridge06.json", r)


def write(name, obj):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(obj, indent=1, default=float) + "\n")
    print(name, json.dumps(obj, default=float)[:1500], flush=True)


if __name__ == "__main__":
    {"ednet-structure": ednet_structure, "ednet-floor": ednet_floor, "ednet-read": ednet_read,
     "assist-structure": assist_structure, "chunk": chunk}[sys.argv[1]]()
