"""PRE-REGISTERED: Eedi M4's systematic share by ability third, with the least-chosen distractor picked on a holdout.

Written 2026-11-01, before any statistic below was computed. Prompted by the blind target and harness review of C4
(reviews/2026-10-31-c4-la-ee1-target-review.md; PREREGISTRATION.md, "C4, LA and EE1", 2026-11-01): M4's per-third
S = 1 - 3 x (share of the least-chosen distractor) takes the minimum of noisy counts, so it is biased upward, most
when the two lesser distractors are near-equal. C4S_bottom and C4S_top are in doubt until M4 is recomputed this way
and their bands recentred. This script reports the numbers only; bands are set through review.

Reads, through shared.paths.data_path("EEDI_ZIP"), Eedi's NeurIPS 2020 release (research use confirmed with Eedi; no
redistribution): train_task_1_2.csv (QuestionId, UserId, IsCorrect, CorrectAnswer, AnswerValue), one answer per
(learner, question), the latest. Only per-third aggregates are written.

AS M4 (the difficulty-sources study): questions with >= 300 answers and >= 60 wrong answers;
learners with >= 20 answers on them; ability = accuracy on the learner's other answers, placed against decile edges
of learners' accuracy; thirds = deciles 1-3 / 4-7 / 8-10. Halves: sha256(uid) even / odd, as M2.

PRIMARY, per third: for each question, the least-chosen distractor is picked on even-half learners' errors in that
  third and its share measured on odd-half learners' errors in that third; a question enters a third if each half
  has >= 15 errors there. S_holdout = 1 - 3 x (sum over questions of odd errors on the picked distractor) / (sum of
  odd errors): M4's error weighting. 95% intervals from 1,000 bootstraps over questions, one resample shared by the
  three thirds, so the gap top - bottom has its own interval.
REPORTED: (a) M4 as published (in-sample minimum, >= 30 errors per question and third), to check the pipeline
  reproduces .300 / .483 / .615; (b) the in-sample minimum on the odd half alone, on the primary's questions (the
  bias at the primary's sample size); (c) the reverse direction (pick on odd, measure on even) and the mean of the
  two directions; (d) the primary at >= 30 errors per half.
READING: a holdout pick that misses the population minimum is biased down (the measured share is then above the
  minimum), so (b) and the primary bracket the population S; the review asks for the primary.

SYNTHETIC FLOOR (before the data are read, by the same code): simulated learners and questions whose errors fall on
  the distractors with planted shares, independent of ability, so every third's population S is the error-weighted
  1 - 3 x (planted least share). Lesser distractors (i) equal, (ii) apart by U(0, .1). The primary must recover the
  planted S within .03 in all three thirds, in both conditions, on 5 of 5 seeds; otherwise every number is reported
  UNCALIBRATED.

AMENDMENT (2026-11-01, after the synthetic floor ran and before the data were read): the floor FAILS in condition
  (ii): with the lesser distractors apart by U(0, .1), the primary is .03-.05 below the planted S on every seed (the
  mis-pick bias stated under READING), while it recovers the planted S within .03 when they are equal (i). The
  original verdict stands and the numbers carry UNCALIBRATED. Added, as a second floor: BRACKET holds if the planted
  S lies between the primary - .03 and the odd-half in-sample minimum (reported (b)) + .03 in every third, in both
  conditions, on 5 of 5 seeds; if it holds, the two are reported as a bracket on the population S. (First written
  without the .03; that failed in condition (i) only, where the unbiased primary sat up to .017 above the planted S
  by sampling error. The tolerance is the original floor's.)

    python3 eedi_m4_holdout.py synthetic | analyse
"""
from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
ROOT = layout.repo(HERE)
sys.path.insert(0, str(ROOT))
from shared.paths import data_path  # noqa: E402

OUT = HERE / "out"
SEED = 20261101
MIN_ANS, MIN_WRONG, MIN_LEARNER = 300, 60, 20  # as M4
MIN_HALF, MIN_HALF_STRICT, MIN_M4 = 15, 30, 30
BOOT = 1000
THIRDS = ("bottom", "middle", "top")


def even(u) -> bool:
    return int(hashlib.sha256(str(u).encode()).hexdigest()[:8], 16) % 2 == 0


def counts(a: pd.DataFrame) -> tuple[np.ndarray, dict, np.ndarray]:
    """Errors per (third, half, question, distractor) after M4's filters (half 0 even, 1 odd); the questions."""
    nq = a.groupby("QuestionId").size()
    nw = a[a.IsCorrect == 0].groupby("QuestionId").size().reindex(nq.index, fill_value=0)
    a = a[a.QuestionId.isin(nq.index[(nq >= MIN_ANS) & (nw >= MIN_WRONG)])]
    per = a.groupby("UserId").IsCorrect.agg(["sum", "count"])
    per = per[per["count"] >= MIN_LEARNER]
    a = a[a.UserId.isin(per.index)]
    s_, n_ = per["sum"].reindex(a.UserId).to_numpy(), per["count"].reindex(a.UserId).to_numpy()
    ability = (s_ - a.IsCorrect.to_numpy()) / (n_ - 1)
    edges = np.quantile((per["sum"] / per["count"]).to_numpy(), np.arange(0.1, 1.0, 0.1))
    dec = np.searchsorted(edges, ability, side="right") + 1
    third = np.where(dec <= 3, 0, np.where(dec <= 7, 1, 2))
    ev = pd.Series([even(u) for u in per.index], index=per.index)
    half = 1 - ev.reindex(a.UserId).to_numpy().astype(int)
    wrong = a.IsCorrect.to_numpy() == 0
    q_codes, q_ids = pd.factorize(a.QuestionId)
    av, ca = a.AnswerValue.to_numpy(), a.CorrectAnswer.to_numpy()
    pos = av - 1 - (av > ca)  # distractor 0-2 in option order, the correct option skipped
    C = np.zeros((3, 2, len(q_ids), 3), np.int64)
    np.add.at(C, (third[wrong], half[wrong], q_codes[wrong], pos[wrong]), 1)
    info = {"answers": int(len(a)), "learners": int(len(per)), "learners_even_half": int(ev.sum()),
            "questions": int(len(q_ids))}
    return C, info, np.asarray(q_ids)


def ratio(num, den, mult=None):
    """1 - 3 x sum(num) / sum(den), optionally with bootstrap multiplicities (reps x questions)."""
    if mult is None:
        return float(1 - 3 * num.sum() / max(den.sum(), 1))
    return 1 - 3 * (mult @ num) / np.maximum(mult @ den, 1)


def estimates(C: np.ndarray, rng) -> dict:
    Q = C.shape[2]
    mult = np.stack([np.bincount(rng.integers(0, Q, Q), minlength=Q) for _ in range(BOOT)]).astype(float)
    res = {}

    def put(name, nums, dens):
        pts = [ratio(nums[t], dens[t]) for t in range(3)]
        bs = np.stack([ratio(nums[t], dens[t], mult) for t in range(3)])  # (3, BOOT)
        gap = bs[2] - bs[0]
        res[name] = {**{THIRDS[t]: {"S": pts[t], "ci": [float(x) for x in np.percentile(bs[t], [2.5, 97.5])],
                                    "questions": int((dens[t] > 0).sum()), "errors": int(dens[t].sum())}
                        for t in range(3)},
                     "gap_top_minus_bottom": {"S": pts[2] - pts[0],
                                              "ci": [float(x) for x in np.percentile(gap, [2.5, 97.5])]}}

    def holdout(pick, meas, min_half):
        nums, dens = [], []
        for t in range(3):
            P, M = C[t, pick], C[t, meas]
            ok = (P.sum(1) >= min_half) & (M.sum(1) >= min_half)
            least = P.argmin(1)
            nums.append(np.where(ok, M[np.arange(Q), least], 0))
            dens.append(np.where(ok, M.sum(1), 0))
        return nums, dens

    allC = C.sum(1)
    ok = [allC[t].sum(1) >= MIN_M4 for t in range(3)]
    put("m4_in_sample", [np.where(ok[t], allC[t].min(1), 0) for t in range(3)],
        [np.where(ok[t], allC[t].sum(1), 0) for t in range(3)])
    n_eo, d_eo = holdout(0, 1, MIN_HALF)
    put("primary_holdout_even_pick_odd_measure", n_eo, d_eo)
    put("odd_half_in_sample_same_questions", [np.where(d_eo[t] > 0, C[t, 1].min(1), 0) for t in range(3)], d_eo)
    n_oe, d_oe = holdout(1, 0, MIN_HALF)
    put("reverse_odd_pick_even_measure", n_oe, d_oe)
    put("both_directions", [n_eo[t] + n_oe[t] for t in range(3)], [d_eo[t] + d_oe[t] for t in range(3)])
    put("primary_at_30_per_half", *holdout(0, 1, MIN_HALF_STRICT))
    return res


# ---------------------------------------------------------------- synthetic floor

def synthetic_frame(rng, spread: float) -> tuple[pd.DataFrame, np.ndarray]:
    n_l, n_q, per_l = 3000, 300, 60
    theta = rng.normal(size=n_l)
    q_of = np.stack([rng.choice(n_q, per_l, replace=False) for _ in range(n_l)])
    b = rng.normal(size=n_q)
    S = rng.uniform(0.1, 0.7, n_q)
    s3 = (1 - S) / 3
    s2 = s3 + rng.uniform(0, spread, n_q) if spread else s3
    shares = np.stack([1 - s2 - s3, s2, s3], 1)
    for i in range(n_q):  # the least-chosen distractor sits at a random position
        shares[i] = shares[i][rng.permutation(3)]
    u = np.repeat(np.arange(n_l), per_l)
    q = q_of.ravel()
    correct = rng.integers(1, 5, n_q)
    right = rng.random(len(q)) < 1 / (1 + np.exp(-(theta[u] - b[q])))
    pos = (rng.random(len(q))[:, None] > np.cumsum(shares[q], 1)).sum(1)
    pos = np.minimum(pos, 2)
    opt = pos + 1 + (pos + 1 >= correct[q])
    a = pd.DataFrame({"QuestionId": q, "UserId": u + 10**6, "IsCorrect": right.astype(int),
                      "CorrectAnswer": correct[q], "AnswerValue": np.where(right, correct[q], opt)})
    return a, shares.min(1)


def synthetic() -> dict:
    res = {"seeds": [], "passes": True}
    for s in range(5):
        rng = np.random.default_rng(SEED + s)
        row = {}
        for cond, spread in (("equal", 0.0), ("apart", 0.1)):
            a, least = synthetic_frame(rng, spread)
            C, _, q_ids = counts(a)
            est = estimates(C, rng)
            S_q = 1 - 3 * least[q_ids]
            # truth: the planted S, weighted as the primary weights (odd errors on its questions)
            dens = [np.where((C[t, 0].sum(1) >= MIN_HALF) & (C[t, 1].sum(1) >= MIN_HALF), C[t, 1].sum(1), 0) for t in range(3)]
            truth = [float(np.average(S_q, weights=dens[t])) for t in range(3)]
            prim = [est["primary_holdout_even_pick_odd_measure"][t]["S"] for t in THIRDS]
            insm = [est["odd_half_in_sample_same_questions"][t]["S"] for t in THIRDS]
            ok = all(abs(p - tr) <= 0.03 for p, tr in zip(prim, truth))
            br = all(p - 0.03 <= tr <= i + 0.03 for p, tr, i in zip(prim, truth, insm))
            row[cond] = {"truth": truth, "primary": prim, "odd_in_sample": insm, "ok": ok, "bracket": br}
            res["passes"] &= ok
            res["bracket"] = res.get("bracket", True) and br
            print(f"seed {s} {cond}: truth {np.round(truth, 3)} holdout {np.round(prim, 3)} "
                  f"in-sample {np.round(insm, 3)} {'ok' if ok else 'MISS'}")
        res["seeds"].append(row)
    OUT.mkdir(exist_ok=True)
    (OUT / "eedi-m4-holdout-synthetic.json").write_text(json.dumps(res, indent=1) + "\n")
    print("FLOOR", "PASSES" if res["passes"] else "FAILS", "| BRACKET", "HOLDS" if res["bracket"] else "FAILS")
    return res


# ---------------------------------------------------------------- analysis

def analyse() -> None:
    syn = json.loads((OUT / "eedi-m4-holdout-synthetic.json").read_text())
    tag = "" if syn["passes"] else " (UNCALIBRATED)"
    with zipfile.ZipFile(data_path("EEDI_ZIP")) as z, z.open("data/train_data/train_task_1_2.csv") as f:
        a = pd.read_csv(f, usecols=["QuestionId", "UserId", "IsCorrect", "CorrectAnswer", "AnswerValue"])
    C, info, _ = counts(a)
    del a
    est = estimates(C, np.random.default_rng(SEED))
    res = {"calibration": "synthetic floor passes" if syn["passes"] else "UNCALIBRATED", **info, **est}
    (OUT / "eedi-m4-holdout.json").write_text(json.dumps(res, indent=1) + "\n")
    lines = [f"# Eedi M4 with a holdout pick{tag}", "",
             "`eedi_m4_holdout.py` (pre-registered in its docstring, 2026-11-01). Aggregates only; Eedi's data are not "
             "redistributed. Systematic share S = 1 - 3 x share of the least-chosen distractor, error-weighted, by "
             "ability third (leave-one-out accuracy deciles 1-3 / 4-7 / 8-10). 95% intervals: 1,000 bootstraps over "
             "questions.", "",
             f"{info['answers']:,} answers, {info['learners']:,} learners, {info['questions']:,} questions. "
             f"Synthetic floor: {'passes (5 of 5 seeds, both conditions)' if syn['passes'] else 'FAILS'}; "
             f"bracket floor (amendment): {'holds (5 of 5 seeds, both conditions)' if syn['bracket'] else 'FAILS'}. "
             "In the synthetic check the primary recovers the planted S within .03 when the two lesser distractors are "
             "equal and falls .03-.05 below it when they are apart by U(0, .1).", "",
             "| Estimate | Bottom | Middle | Top | Top - bottom |", "|---|---|---|---|---|"]
    names = {"primary_holdout_even_pick_odd_measure": "**Primary: pick on even, measure on odd** (>= 15 errors per half)",
             "m4_in_sample": "M4 as published (in-sample minimum, >= 30 errors)",
             "odd_half_in_sample_same_questions": "In-sample minimum, odd half, primary's questions",
             "reverse_odd_pick_even_measure": "Reverse: pick on odd, measure on even",
             "both_directions": "Both directions pooled",
             "primary_at_30_per_half": "Primary at >= 30 errors per half"}
    f3 = lambda d: f"{d['S']:.3f} [{d['ci'][0]:.3f}, {d['ci'][1]:.3f}]"
    for k, label in names.items():
        e = est[k]
        lines.append(f"| {label} | " + " | ".join(f3(e[t]) for t in THIRDS) + f" | {f3(e['gap_top_minus_bottom'])} |")
    lines += ["", "Questions (errors measured) per third:", ""]
    for k, label in names.items():
        e = est[k]
        lines.append(f"- {label}: " + "; ".join(f"{t} {e[t]['questions']:,} ({e[t]['errors']:,})" for t in THIRDS))
    lines += ["", "A holdout pick that misses the population minimum is biased down, the in-sample minimum up: the "
              "primary and the odd-half in-sample row bracket the population S. No band is set here; recentring goes "
              "through review."]
    (OUT / "EEDI-M4-HOLDOUT.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    {"synthetic": synthetic, "analyse": analyse}[sys.argv[1]]()
