"""K55a_near_ratio_dm's read-out (model/near_transfer.py, #375): the statistic, the identity check and the sensitivity check.

    python3 checks/test_near_transfer.py

The ratio is checked on hand-made scores and its standard error against resampled learners. On built worlds (300 learners)
the reading leaves the world, its log and its streams as they were and repeats to the bit; and a planted change (half the
transfer arm's attempts moved to the skill the direct arm practises) raises the ratio by more than 3 standard errors over
seeds. The four worlds run side by side. No statistic of a built world is printed.
"""
import copy
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = "N_LEARNERS=300"
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import near_transfer as NT  # noqa: E402
import world as W  # noqa: E402

RESULTS = []
KEY = "K55a_near_ratio_dm"


def check(name, ok):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


def test_ratio():
    c = np.array([.2, .4, .6, .8])
    r = NT.ratio(c, c + .1, c + [.1, .3, .1, .3])
    check("a gain of .1 against .2 is one half", np.isclose(r[KEY], .5) and np.isclose(r["K55a_direct_gain"], .2))
    check("a loss in the transfer arm is negative", np.isclose(NT.ratio(c, c - .1, c + .2)[KEY], -.5))
    check("no direct gain, or a loss: NaN", all(np.isnan(NT.ratio(c, c + .1, c + x)[KEY]) for x in (0., -.1)))
    g = np.random.default_rng(1)
    c = g.random(400)
    t, d = c + g.normal(.05, .2, 400), c + g.normal(.15, .2, 400)
    boot = [NT.ratio(c[i], t[i], d[i])[KEY] for i in (g.integers(0, 400, 400) for _ in range(4000))]
    check("the standard error agrees with resampled learners within 10%",
          abs(NT.ratio(c, t, d)[KEY + "_se"] / np.std(boot) - 1) < .1)


def world(seed):
    w = W.build(seed)
    for _ in range(NT.START):
        W.school_day(w)
    return w


def streams(w):
    return {k: copy.deepcopy(v.bit_generator.state) for k, v in vars(w).items() if isinstance(v, np.random.Generator)}


def one_seed(seed):
    """(how much the planted change raises the ratio, the checks made on this world)."""
    w, done = world(seed), []
    arrays = {k: v.copy() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    rng, log, day = streams(w), {k: len(v) for k, v in w.log.items()}, w.day
    c, t, d, planted = (NT.arm(w, x) for x in ((), (4,), (5,), (4, 5)))
    done.append((f"seed {seed}: direct practice raises the tasks", d.mean() > c.mean()))
    if seed == 0:
        done += [
            ("the curriculum has not reached q4 or q5 at the branch", w.day // W.DAYS_PER_COMP < NT.EDGE[0]),
            ("near_ratio reads the same three arms again, to the bit", NT.near_ratio(w) == NT.ratio(c, t, d)),
            ("every array of the world is as it was", len(arrays) > 10 and
             all(np.array_equal(getattr(w, k), v, equal_nan=v.dtype.kind == "f") for k, v in arrays.items())),
            ("its streams, log and day are as they were",
             streams(w) == rng and {k: len(v) for k, v in w.log.items()} == log and w.day == day)]
    return NT.ratio(c, planted, d)[KEY] - NT.ratio(c, t, d)[KEY], done


def test_worlds():
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
        diff, done = zip(*pool.map(one_seed, range(4)))
    for row in done:
        for name, ok in row:
            check(name, ok)
    check("the planted change raises the ratio by over 3 standard errors over seeds",
          np.mean(diff) > 3 * np.std(diff, ddof=1) / len(diff) ** .5)


if __name__ == "__main__":
    test_ratio()
    test_worlds()
    print(f"{sum(RESULTS)}/{len(RESULTS)} pass")
    sys.exit(0 if all(RESULTS) else 1)
