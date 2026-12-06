"""N1_low_mean (D0054): the mean of the low-C game shares over more games, beside N1_low; and N1_low_takeovers
(D0066): the number of those games in which the minority's practice took over.

    python3 checks/test_n1_low_mean.py

On a built world (N 500, 30 days): the key is the mean of the three original games and N1_REPS further games per C;
the further games leave the world untouched (practice_game writes nothing); and, over 24 independent runs of the whole
readout on the same world (fresh streams), the game-to-game variance of N1_low_mean is well under N1_low's. Prints pass
or fail only: no statistic of a built world is printed. That no other key moves is the fast tier's IDENTITY.
"""
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=500")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import patterns as P  # noqa: E402
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def snapshot(w):
    return {k: np.copy(v) for k, v in vars(w).items() if isinstance(v, np.ndarray)}


w = W.build(0)
for _ in range(30):
    W.school_day(w)
before, state = snapshot(w), w.rng.bit_generator.state
out = P.n1_tipping(w)
after = snapshot(w)
check("n1_tipping emits N1_low_mean, N1_low_mean_1game, N1_low_games beside N1_low",
      all(k in out for k in ("N1_low", "N1_low_mean", "N1_low_mean_1game", "N1_low_games")))
check("games counted: 3 x (1 + N1_REPS)", out["N1_low_games"] == 3 * (1 + P.N1_REPS))
low = [out["N1_C10"], out["N1_C15"], out["N1_C20"]]
check("N1_low_mean_1game is the mean of N1_C10, N1_C15, N1_C20", out["N1_low_mean_1game"] == float(np.mean(low)))
extra = [W.practice_game(w, C, rng=np.random.default_rng([5403, int(round(C * 100)), r]))
         for C in (0.10, 0.15, 0.20) for r in range(P.N1_REPS)]
check("N1_low_mean is the mean of the three games and the further ones, on their own streams",
      out["N1_low_mean"] == float(np.mean(low + extra)))
check("the readout writes nothing to the world (arrays and main stream unchanged)",
      all(np.array_equal(before[k], after[k]) for k in before) and w.rng.bit_generator.state == state)
check("N1_low itself unchanged: the max of the three low-C games", out["N1_low"] == max(low))
check("N1_low_takeovers counts the same games whose share is above N1_TAKEOVER (.5), as an int",
      P.N1_TAKEOVER == 0.5 and isinstance(out["N1_low_takeovers"], int)
      and out["N1_low_takeovers"] == sum(v > P.N1_TAKEOVER for v in low + extra)
      and 0 <= out["N1_low_takeovers"] <= out["N1_low_games"])
fake = P.n1_low_mean(w, {0.10: 0.9, 0.15: 0.5, 0.20: 0.51}, reps=0)
check("takeover is strictly above one half (.9 and .51 count, .5 does not)", fake["N1_low_takeovers"] == 2)


def one(seed):
    rng = np.random.default_rng([seed, 1])
    sh = {C: W.practice_game(w, C, rng=rng) for C in (0.10, 0.15, 0.20)}
    ext = [W.practice_game(w, C, rng=np.random.default_rng([seed, int(round(C * 100)), r]))
           for C in sh for r in range(P.N1_REPS)]
    return max(sh.values()), float(np.mean(list(sh.values()) + ext))


runs = np.array([one(s) for s in range(100, 124)])
v_max, v_mean = runs[:, 0].var(ddof=1), runs[:, 1].var(ddof=1)
check("game-to-game variance on one world: N1_low_mean's is under a third of N1_low's", v_mean < v_max / 3)
bad = [n for n, ok in RESULTS if not ok]
print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
sys.exit(1 if bad else 0)
