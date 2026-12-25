#!/usr/bin/env python3
"""The flights' feature encoder agrees with the same features counted one answer at a time (model/flights/kt_check.py).

    python3 checks/test_kt_encoder.py     # exit 1 if any test fails

`encode` builds Best-LR's features for a whole corpus at once; `encode_by_counting` builds one learner's with plain
counts, from their definition. Answers are made up here (no world and no corpus): items of one to three skills, items
answered more than once, and one learner with a single answer.

  AGREE       the two give the same numbers, exactly, for every learner of every made-up set
  BY-HAND     three answers whose features are written out by hand
  WRONG       four wrong versions of the count (an answer counts itself; correct answers counted as attempts; the
              item's count left out; the answers in another order) each differ from `encode`
"""
from __future__ import annotations

import importlib.util
import sys
import types
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model" / "flights"))
if importlib.util.find_spec("sklearn") is None:      # kt_check imports it for its fits; the encoders do not use it
    for name, attr in (("sklearn", None), ("sklearn.linear_model", "LogisticRegression"),
                       ("sklearn.metrics", "roc_auc_score")):
        sys.modules[name] = types.ModuleType(name)
        if attr:
            setattr(sys.modules[name], attr, None)
import kt_check as KT  # noqa: E402

ITEMS, SKILLS = 9, 5
RESULTS = []


def check(name, ok, note=""):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}", flush=True)


def made_up(seed):
    """Answers of 7 learners, the last with one answer, and an item x skill matrix with one to three skills an item."""
    rng = np.random.default_rng(seed)
    Q = np.zeros((ITEMS, SKILLS), dtype=np.int8)
    for i in range(ITEMS):
        Q[i, rng.choice(SKILLS, size=1 + i % 3, replace=False)] = 1
    combo = np.unique(Q, axis=0, return_inverse=True)[1].ravel()
    rows = []
    for u, n in enumerate([40, 25, 12, 30, 5, 2, 1]):
        item = rng.integers(0, ITEMS, n)
        rows.append(pd.DataFrame({"user_id": u, "item_id": item, "timestamp": np.sort(rng.integers(0, 10**6, n)),
                                  "correct": rng.integers(0, 2, n).astype(np.int32), "skill_id": combo[item]}))
    return pd.concat(rows, ignore_index=True), Q


def features(df, Q):
    """`encode`'s columns after the item one-hot."""
    return KT.encode(df, Q, True)[:, Q.shape[0]:].toarray()


def agree():
    same = repeats = True
    for seed in range(20):
        df, Q = made_up(seed)
        X = features(df, Q)
        repeats &= bool(df.duplicated(["user_id", "item_id"]).any()) and int(Q.sum(1).max()) == 3
        for u in df.user_id.unique():
            at = np.nonzero(df.user_id.values == u)[0]
            same &= np.array_equal(X[at], KT.encode_by_counting(df.iloc[at], Q))
    check("AGREE", same and repeats, "20 made-up sets, 7 learners each")


def by_hand():
    Q = np.array([[1, 0], [1, 1]], dtype=np.int8)
    df = pd.DataFrame({"user_id": 0, "item_id": [0, 1, 1], "timestamp": [1, 2, 3], "correct": [1, 0, 1],
                       "skill_id": [0, 1, 1]})
    a, b = np.log(2), np.log(3)
    #        skills  attempts: s0 s1 item total  correct: s0 s1 item total
    want = [[1, 0,   0, 0, 0, 0,                 0, 0, 0, 0],
            [1, 1,   a, 0, 0, a,                 a, 0, 0, a],
            [1, 1,   b, a, a, b,                 a, 0, 0, a]]
    check("BY-HAND", np.allclose(KT.encode_by_counting(df, Q), want, rtol=0, atol=1e-15)
          and np.allclose(features(df, Q), want, rtol=0, atol=1e-15))


def wrong():
    df, Q = made_up(0)
    one = df[df.user_id == 0]
    X, right = features(one, Q), KT.encode_by_counting(one, Q)
    per = SKILLS + 2                                                  # columns in a block of counts
    counts_itself = right.copy()
    counts_itself[:, SKILLS + per - 1] = np.log1p(np.arange(len(one)) + 1.0)
    wins_as_attempts = right.copy()
    wins_as_attempts[:, SKILLS + per:] = right[:, SKILLS:SKILLS + per]
    no_item = right.copy()
    no_item[:, [SKILLS + per - 2, SKILLS + 2 * per - 2]] = 0.0
    reordered = KT.encode_by_counting(one.iloc[::-1], Q)[::-1]
    for name, bad in (("counts itself", counts_itself), ("correct = attempts", wins_as_attempts),
                      ("no item count", no_item), ("another order", reordered)):
        check(f"WRONG {name}", np.array_equal(X, right) and not np.allclose(X, bad))


if __name__ == "__main__":
    agree()
    by_hand()
    wrong()
    print(f"{sum(RESULTS)} of {len(RESULTS)} passed")
    sys.exit(0 if all(RESULTS) else 1)
