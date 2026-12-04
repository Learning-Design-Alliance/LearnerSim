"""Quit shares in ASSISTments 2015 skill builders, on all learner-by-set pairs: the PS2 bands (D0045).

Reads a corpus: ASSISTments 2015 skill-builder data (registry id `assist2015-skillbuilder`,
`data/data-sources.json`), through the environment variable ASSIST2015_SB (`shared.paths.data_path`). We acknowledge
the ASSISTments TestBed, which provided the data (Heffernan, N. T., & Heffernan, C. L. (2014). The ASSISTments
ecosystem. International Journal of Artificial Intelligence in Education, 24(4), 470-497.
https://doi.org/10.1007/s40593-014-0024-x). Its terms: research use only, no commercial use, no redistribution. The
raw file stays outside the repository; only aggregates are written, to model/out/ps-shares/.

What it measures (pre-registered before any outcome was read, 3 Dec 2026, in a separate study to be reported in the
next research report). The unit is a pair,
(user_id, sequence_id). Attempts within a pair are ordered by `log_id` (ASSUMED: the file has no time column; the
provider documents problem-log ids as chronological for `order_id`). Mastery is three right in a row within the
first ten attempts, as in LearnerSim's `ps_skill_builder`. Each pair is exactly one of
  m    mastered before the tenth attempt (third right in a row at attempt 3..9),
  m10  mastered on the tenth attempt,
  w    not mastered in the first ten and at least ten attempts in the file (reached ten without mastery),
  q    not mastered and fewer than ten attempts (stopped before the tenth without mastery).
PS2_quit = q, PS2_share = q / (q + m), both on all pairs. An attempt is right only when correct == 1;
any other value (a teacher-graded fraction) is wrong. Intervals: learner-clustered bootstrap (resample user_id),
2,000 draws, 95% percentile.

Controls, before the real read (the detection floor, item 9 of the pre-registration): synthetic logs shaped like the file (same
learners and pairs per learner, read from the id columns only) from a generator that labels its own pairs by an
independent online state machine, with learner random effects, fractional `correct` values, attempts after mastery
and after the tenth attempt, interleaved global log ids and shuffled rows. F1 exact recovery in three worlds; F2
bootstrap coverage of the superpopulation value in world A (100 replicates, 500 draws, >= 90/100); F3 reversing the
order within pairs moves at least one share by more than .01 (the order assumption matters).

Only the PS2 rows are read here: no wheel-spin share is written, and nothing from which one could be derived.

    ASSIST2015_SB=<path to 2015_100_skill_builders_main_problems.csv> python3 model/ps_shares.py [--floor-only] [--quick]
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from shared.paths import data_path  # noqa: E402

OUT = HERE / "out" / "ps-shares"
CUT = 10                    # the simulator's ten-attempt cutoff
RUN = 3                     # three right in a row
NAMES = ("q", "m", "m10", "w")
BANDS = {"PS2_quit": (0.04, 0.20), "PS2_share": (0.30, 0.60)}                     # registered before D0045
OTHER_ALL_PAIRS = {"PS2_quit": (0.101, 0.101)}                                     # Kai et al. 2018, all pairs
KAI_SHARE_BOUND = (.105, .438)   # Kai et al. 2018: 43.8% quit share on a filtered denominator, an upper bound on all pairs


# ---------------------------------------------------------------- the instrument (one code path for real and synthetic)

def classify(user, seq, log_id, correct):
    """Per pair: outcome code (0 q, 1 m, 2 m10, 3 w), the pair's learner index, attempts, last attempt right.

    Inputs are row arrays in any order. Duplicate (user, log_id) rows must already be removed."""
    order = np.lexsort((log_id, seq, user))
    u, s, r = user[order], seq[order], (correct[order] == 1)
    new = np.ones(len(u), bool)
    new[1:] = (u[1:] != u[:-1]) | (s[1:] != s[:-1])
    start = np.flatnonzero(new)
    n_pairs = len(start)
    pair = np.cumsum(new) - 1
    pos = np.arange(len(u)) - start[pair]                       # 0-based attempt index within the pair
    length = np.diff(np.append(start, len(u)))
    grid = np.zeros((n_pairs, CUT), bool)
    keep = pos < CUT
    grid[pair[keep], pos[keep]] = r[keep]
    present = np.arange(CUT)[None, :] < length[:, None]
    streak = np.zeros(n_pairs, int)
    k = np.zeros(n_pairs, int)                                  # 1-based attempt of mastery, 0 = none
    for t in range(CUT):
        streak = np.where(present[:, t] & grid[:, t], streak + 1, 0)
        hit = (streak >= RUN) & (k == 0)
        k[hit] = t + 1
    code = np.where(k > 0, np.where(k < CUT, 1, 2), np.where(length >= CUT, 3, 0))
    last_right = r[start + length - 1]
    return code, u[start], length, last_right


def per_learner(code, puser, last_right):
    """Learners x 5 counts: q, m, m10, w, q ending on a right answer."""
    uid, inv = np.unique(puser, return_inverse=True)
    c = np.zeros((len(uid), 5))
    np.add.at(c, (inv, code), 1)
    np.add.at(c[:, 4], inv[(code == 0) & last_right], 1)
    return c


def stats(tot):
    n = tot[..., :4].sum(-1)
    q, m, m10, w = (tot[..., i] / n for i in range(4))
    with np.errstate(invalid="ignore", divide="ignore"):
        share = tot[..., 0] / (tot[..., 0] + tot[..., 1])
    return {"q": q, "m": m, "m10": m10, "w": w, "q_share": share}


def bootstrap(counts, draws, rng):
    L = len(counts)
    out = np.empty((draws, counts.shape[1]))
    for b in range(draws):
        wts = np.bincount(rng.integers(0, L, L), minlength=L)
        out[b] = wts @ counts
    st = stats(out)
    return {k: (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))) for k, v in st.items()}


def measure(user, seq, log_id, correct, draws, rng):
    code, puser, length, last_right = classify(user, seq, log_id, correct)
    counts = per_learner(code, puser, last_right)
    tot = counts.sum(0)
    point = {k: float(v) for k, v in stats(tot).items()}
    ci = bootstrap(counts, draws, rng) if draws else {}
    return {"pairs": int(tot[:4].sum()), "learners": int(len(counts)), "counts": dict(zip(NAMES, map(int, tot[:4]))),
            "point": point, "ci95": ci, "q_last_right": int(tot[4]),
            "attempts_per_pair": {"mean": float(length.mean()), "median": float(np.median(length)),
                                  "one_attempt_share": float((length == 1).mean()),
                                  "ten_plus_share": float((length >= CUT).mean())}}


# ---------------------------------------------------------------- the detection floor's generator

WORLDS = {   # base logit, learning per attempt, learner SD, pair SD, quit hazard after an error / after a right
    # Tuned on a synthetic shape before the real read to the registered targets (A q ~.10 w ~.02; B q ~.25 w ~.10;
    # C q ~.03 w ~.005): reached A .12/.014, B .26/.07, C .03/.005.
    "A": dict(base=2.0, learn=0.10, sd_l=0.8, sd_p=0.6, h_err=0.15, h_right=0.01),
    "B": dict(base=1.1, learn=0.05, sd_l=1.0, sd_p=0.7, h_err=0.16, h_right=0.02),
    "C": dict(base=2.4, learn=0.12, sd_l=0.6, sd_p=0.4, h_err=0.04, h_right=0.006),
}
T_MAX = 16            # attempts generated past the tenth, so late mastery and long tails exist
P_FRAC = 0.02         # share of attempts carrying a fractional `correct` (scored wrong)
P_AFTER = 0.15        # pairs that keep going after mastery (relearning rows; must not change the outcome)


def generate(ppl, world, rng):
    """Synthetic rows for learners with `ppl[i]` pairs each, and the generator's own labels per pair."""
    p = WORLDS[world]
    L = len(ppl)
    puser = np.repeat(np.arange(L), ppl)
    P = len(puser)
    a = rng.normal(0, p["sd_l"], L)[puser] + rng.normal(0, p["sd_p"], P) + p["base"]
    label = np.full(P, -1)
    streak = np.zeros(P, int)
    alive = np.ones(P, bool)              # still producing rows
    after = rng.random(P) < P_AFTER
    rows_pair, rows_t, rows_c = [], [], []
    for t in range(T_MAX):
        act = np.flatnonzero(alive)
        if not len(act):
            break
        pr = 1 / (1 + np.exp(-(a[act] + p["learn"] * t)))
        right = rng.random(len(act)) < pr
        frac = rng.random(len(act)) < P_FRAC
        cval = np.where(right, 1.0, 0.0)
        cval[frac] = rng.choice([0.25, 0.5, 0.75], frac.sum())
        right &= ~frac                    # a fractional value is scored wrong by the generator too
        rows_pair.append(act); rows_t.append(np.full(len(act), t)); rows_c.append(cval)
        n = t + 1
        streak[act] = np.where(right, streak[act] + 1, 0)
        und = label[act] == -1
        mast = und & (streak[act] >= RUN)
        label[act[mast & (n < CUT)]] = 1
        label[act[mast & (n == CUT)]] = 2
        spin = und & ~mast & (n == CUT)
        label[act[spin]] = 3
        # stopping: mastery ends the pair unless it keeps going; otherwise a hazard after an error / a right answer
        h = np.where(right, p["h_right"], p["h_err"])
        stop = rng.random(len(act)) < h
        quit_now = und & ~mast & ~spin & stop
        label[act[quit_now]] = 0
        ended = (mast & ~after[act]) | stop | (n >= T_MAX)
        if t >= CUT:
            ended |= rng.random(len(act)) < 0.3
        alive[act[ended]] = False
    label[label == -1] = 0                # cannot happen (n reaches 10 or the pair stops first); kept as a guard
    pr_, t_, c_ = map(np.concatenate, (rows_pair, rows_t, rows_c))
    # global, interleaved log ids: each pair starts at a random time and its attempts follow in order
    when = rng.random(P)[pr_] * 1000 + t_ * 0.5 + rng.random(len(pr_)) * 0.01
    log_id = np.argsort(np.argsort(when)) + 1
    # one learner cannot have two pairs on one set. (The first floor run drew set ids at random and two pairs of one
    # learner could share one, merging them; F1 caught it, 3 Dec 2026.)
    seq = rng.permutation(P)
    user = puser[pr_]
    shuffle = rng.permutation(len(pr_))
    return (user[shuffle], seq[pr_][shuffle], log_id[shuffle], c_[shuffle]), label, puser


def truth(label, puser):
    c = np.zeros(4)
    np.add.at(c, label, 1)
    return {k: float(v) for k, v in stats(np.append(c, 0)).items()}


def floor(ppl, reps, draws, seed):
    rng = np.random.default_rng(seed)
    res = {"worlds": {}, "F1": True}
    for wname in WORLDS:
        rows, label, puser = generate(ppl, wname, rng)
        got = measure(*rows, draws=0, rng=rng)["point"]
        tru = truth(label, puser)
        err = max(abs(got[k] - tru[k]) for k in tru)
        res["worlds"][wname] = {"truth": tru, "measured": got, "max_abs_error": err}
        res["F1"] &= err < 1e-9
        if wname == "A":
            u, s, lid, c = rows
            rev = measure(u, s, -lid, c, draws=0, rng=rng)["point"]
            res["F3_reversed_order"] = rev
            res["F3_max_shift"] = max(abs(rev[k] - got[k]) for k in ("q", "m", "m10", "w"))
            res["F3"] = res["F3_max_shift"] > .01
    # F2: coverage of the superpopulation value in world A
    big = rng.choice(ppl, 400_000)
    _, lab, pu = generate(big, "A", rng)
    sup = truth(lab, pu)
    cover = {k: 0 for k in ("q", "w", "q_share")}
    for _ in range(reps):
        rows, _, _ = generate(ppl, "A", rng)
        ci = measure(*rows, draws=draws, rng=rng)["ci95"]
        for k in cover:
            cover[k] += ci[k][0] <= sup[k] <= ci[k][1]
    res.update(F2_superpopulation=sup, F2_cover=cover, F2_reps=reps, F2_draws=draws,
               F2=all(v >= math.ceil(0.9 * reps) for v in cover.values()))
    res["verdict"] = "FLOOR PASSED" if res["F1"] and res["F2"] and res["F3"] else \
        "FLOOR FAILED: " + ", ".join(f for f in ("F1", "F2", "F3") if not res[f])
    return res


def public(r):
    """What is written for the real file: the two PS2 shares and their intervals. The other outcome shares (m, m10,
    w) and the share of pairs with ten or more attempts are not written."""
    keep = ("q", "q_share")
    return {"pairs": r["pairs"], "learners": r["learners"], "counts": {"q": r["counts"]["q"]},
            "point": {k: r["point"][k] for k in keep}, "ci95": {k: r["ci95"][k] for k in keep if k in r["ci95"]},
            "q_last_right": r["q_last_right"],
            "attempts_per_pair": {k: v for k, v in r["attempts_per_pair"].items() if k != "ten_plus_share"}}


# ---------------------------------------------------------------- the real file

def load():
    path = data_path("ASSIST2015_SB")
    df = pd.read_csv(path, dtype={"user_id": "int64", "log_id": "int64", "sequence_id": "int64"})
    n0 = len(df)
    df["correct"] = pd.to_numeric(df["correct"], errors="coerce")
    bad = int(df["correct"].isna().sum())
    df = df.dropna(subset=["correct"])
    dup = int(df.duplicated(["user_id", "log_id"]).sum())
    df = df.drop_duplicates(["user_id", "log_id"], keep="first")
    nonbin = ~df["correct"].isin([0, 1])
    info = {"rows_in_file": n0, "rows_unparseable_correct": bad, "rows_duplicate_user_log": dup,
            "rows_used": len(df), "rows_non_binary_correct": int(nonbin.sum()),
            "non_binary_values": {str(k): int(v) for k, v in df.loc[nonbin, "correct"].round(4).value_counts().items()},
            "learners": int(df.user_id.nunique()), "sets": int(df.sequence_id.nunique()),
            "log_id_shared_across_learners": int(df.duplicated(["log_id"]).sum())}
    return df, info


def diagnostics(df):
    """NOT pre-registered (added after the read, 3 Dec 2026): does the log behave like a three-in-a-row stopping rule
    under log_id order? Share of ever-mastered pairs whose last row is the mastering attempt, and where the non-0/1
    values sit. (Shares of pairs never mastered or mastered after the tenth attempt are not written.)"""
    d = df.sort_values(["user_id", "sequence_id", "log_id"])
    r = (d.correct == 1).to_numpy()
    new = np.ones(len(d), bool)
    u, q = d.user_id.to_numpy(), d.sequence_id.to_numpy()
    new[1:] = (u[1:] != u[:-1]) | (q[1:] != q[:-1])
    pair = np.cumsum(new) - 1
    pos = np.arange(len(d)) - np.flatnonzero(new)[pair]
    streak, s = np.zeros(len(r), int), 0
    for i in range(len(r)):
        s = 0 if new[i] else s
        s = s + 1 if r[i] else 0
        streak[i] = s
    n_pairs = pair[-1] + 1
    length = np.bincount(pair)
    first = np.full(n_pairs, 0)
    hit = np.flatnonzero(streak == RUN)[::-1]           # reversed so the earliest hit per pair is written last
    first[pair[hit]] = pos[hit] + 1
    ever = first > 0
    frac = ~d.correct.isin([0, 1])
    return {"mastered_pairs_ending_on_the_mastering_attempt": float((length[ever] == first[ever]).mean()),
            "sets_with_non_binary_values": int(d.loc[frac, "sequence_id"].nunique()),
            "non_binary_share_of_rows": float(frac.mean())}


def shape(df):
    return df.groupby("user_id").sequence_id.nunique().to_numpy()


def verdict(name, x, lo, hi):
    a, b = BANDS[name]
    if a <= lo and hi <= b:
        v = "INSIDE the current band"
    elif hi < a or lo > b:
        v = "OUTSIDE the current band (" + ("above" if lo > b else "below") + ")"
    else:
        v = "STRADDLES the band edge"
    return f"{name} = {x:.4f} [{lo:.4f}, {hi:.4f}] on all pairs: {v} {a}-{b}"


def sig2(x, up):
    if x <= 0:
        return 0.0
    e = math.floor(math.log10(abs(x))) - 1
    f = 10 ** e
    return round((math.ceil(x / f) if up else math.floor(x / f)) * f, 10)


def band(name, x, lo, hi):
    a, b = min(lo, x / 1.5), max(hi, x * 1.5)
    if name in OTHER_ALL_PAIRS:
        a, b = min(a, OTHER_ALL_PAIRS[name][0]), max(b, OTHER_ALL_PAIRS[name][1])
    return [sig2(a, False), sig2(b, True)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--floor-only", action="store_true")
    ap.add_argument("--quick", action="store_true", help="smoke: 5 floor replicates, 50 draws (not a result)")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    df, info = load()
    ppl = shape(df)          # pairs per learner: id columns only
    reps, fdraws, draws = (5, 50, 50) if args.quick else (100, 500, 2000)
    fl = floor(ppl, reps, fdraws, seed=20261203)
    print(fl["verdict"], json.dumps({k: fl[k] for k in ("F1", "F2_cover", "F3_max_shift")}), flush=True)
    res = {"targets": "PS2_quit, PS2_share (D0045)", "quick": args.quick, "data": dict(info), "floor": fl}
    if not args.floor_only and fl["verdict"] == "FLOOR PASSED":
        rng = np.random.default_rng(7)
        cols = lambda d: (d.user_id.to_numpy(), d.sequence_id.to_numpy(), d.log_id.to_numpy(), d.correct.to_numpy())
        main_ = measure(*cols(df), draws=draws, rng=rng)
        bad_pairs = df.loc[~df.correct.isin([0, 1]), ["user_id", "sequence_id"]].drop_duplicates()
        s1 = df.merge(bad_pairs, how="left", indicator=True).query("_merge == 'left_only'").drop(columns="_merge")
        sens = measure(*cols(s1), draws=draws, rng=rng)
        p, ci = main_["point"], main_["ci95"]
        targets = {"PS2_quit": ("q",), "PS2_share": ("q_share",)}
        verdicts = [verdict(t, p[k[0]], *ci[k[0]]) for t, k in targets.items()]
        verdicts.append("CONSISTENT WITH KAI'S BOUND .105-.438" if KAI_SHARE_BOUND[0] <= p["q_share"] <= KAI_SHARE_BOUND[1]
                        else "OUTSIDE KAI'S BOUND")
        res["diagnostics_not_preregistered"] = diagnostics(df)
        res.update(primary=public(main_), sensitivity_S1_drop_nonbinary_pairs=public(sens), verdicts=verdicts,
                   proposed_bands={t: band(t, p[k[0]], *ci[k[0]]) for t, k in targets.items()},
                   q_ending_on_right_share=main_["q_last_right"] / max(main_["counts"]["q"], 1))
        for v in verdicts:
            print(v)
        print("proposed bands", res["proposed_bands"])
    res["seconds"] = round(time.time() - t0, 1)
    name = "result-quick.json" if args.quick else "result.json"
    (OUT / name).write_text(json.dumps(res, indent=1) + "\n")
    print("wrote", OUT / name)


if __name__ == "__main__":
    main()
