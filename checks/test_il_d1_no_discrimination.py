"""IL_D1 rescales the similarity draw by D1_SIM_MAX / SIM_MAX. With SIM_MAX = 0 (the no-discrimination rival) that
divided by zero and every build crashed once IL_D1 was on by default (D0063). The rescale is now skipped when SIM_MAX is
0, where every similarity is drawn at 0 already. Checks: the default build's similarities lie in [0, D1_SIM_MAX] and
repeat bitwise (the default path is the unchanged expression; CI's identity check covers every key); a SIM_MAX = 0 build completes with every similarity 0; before the fix that build raised. No statistic is
printed, only pass or fail.
    python3 checks/test_il_d1_no_discrimination.py
"""
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

RESULTS = []


def check(name, ok):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


check("precondition: IL_D1 is on and R101 off by default", W.IL_D1 and not W.R101)
w = W.build(0)
check("default build: similarities within [0, D1_SIM_MAX] and the domain ends 0",
      np.all(w.sim >= 0) and np.all(w.sim <= W.D1_SIM_MAX + 1e-12)
      and np.all(w.sim[W.PER_DOMAIN - 1::W.PER_DOMAIN] == 0))
w_again = W.build(0)
check("default build: bitwise repeatable", np.array_equal(w.sim, w_again.sim))
keep = W.SIM_MAX
try:
    W.SIM_MAX = 0.0
    try:
        with np.errstate(divide="raise", invalid="raise"):
            z = 0.0 * (W.D1_SIM_MAX / W.SIM_MAX)
        crashed_old = False
    except (ZeroDivisionError, FloatingPointError):
        crashed_old = True
    check("before the fix: the rescale at SIM_MAX 0 divides by zero (reproduced)", crashed_old)
    w0 = W.build(0)
    check("SIM_MAX 0: the build completes and every similarity is 0", np.all(w0.sim == 0))
finally:
    W.SIM_MAX = keep
sys.exit(0 if all(RESULTS) else 1)
