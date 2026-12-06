"""The precision sub-run (D0066) and ld_paired's optional stream.

    python3 checks/test_precision_subrun.py

At 200 learners, spent seed 3 (about a minute):
  - the sub-run at the default size reproduces explore_selfconcept's year1.observed BF1_context, BF_ind and BF2_angle
    exactly (same world, same wave, same observation stream): the sub-run reads the registered statistic, only larger;
  - it reports its size (learners, classes of 25);
  - ld_paired with a stream (used by D0066's noise decomposition, model/traces/precision_noise_d0066.py) is
    repeatable, leaves the world untouched, and its default (no stream) is the registered readout (the fast tier's
    IDENTITY holds LD_high_paired to the reference).
Prints pass or fail only: no statistic of a built world is printed.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
N, SEED = 200, 3
ENV = {**os.environ, "OMP_NUM_THREADS": "1", "OVERRIDE": f"N_LEARNERS={N}", "SEED": str(SEED), "TAG": "test-subrun"}
RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


subprocess.run([sys.executable, "explore_selfconcept.py"], cwd=MODEL, env=ENV, check=True, stdout=subprocess.DEVNULL)
sc_file = MODEL / "out" / f"explore-selfconcept-test-subrun-seed{SEED}.json"
sc = json.loads(sc_file.read_text())["year1"]["observed"]
sc_file.unlink()
sub = json.loads(subprocess.run([sys.executable, "precision_subrun.py", "--seed", str(SEED), "--learners", str(N)],
                                cwd=MODEL, env=ENV, check=True, capture_output=True, text=True).stdout)
check("sub-run at the default size reproduces explore_selfconcept's BF1_context, BF_ind, BF2_angle exactly",
      all(sub[f"{k}_sub"] == sc[k] for k in ("BF1_context", "BF_ind", "BF2_angle")))
check("sub-run reports its size", sub["subrun_learners"] == N and sub["subrun_classes"] == N // 25)

os.environ["OVERRIDE"] = f"N_LEARNERS={N}"
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import patterns as P  # noqa: E402
import world as W  # noqa: E402

w = W.build(SEED)
for _ in range(20):
    W.school_day(w)
before = {k: np.copy(v) for k, v in vars(w).items() if isinstance(v, np.ndarray)}
state = w.rng.bit_generator.state
a = P.ld_paired(w, stream=[SEED, 6104, 0])
b = P.ld_paired(w, stream=[SEED, 6104, 0])
d1, d2 = P.ld_paired(w), P.ld_paired(w)
check("ld_paired with a stream is repeatable", a == b)
check("ld_paired's default is repeatable and differs from a fresh stream (the stream is used)", d1 == d2 and a != d1)
check("ld_paired writes nothing to the world", w.rng.bit_generator.state == state
      and all(np.array_equal(before[k], v) for k, v in vars(w).items() if k in before))
bad = [n for n, ok in RESULTS if not ok]
print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
sys.exit(1 if bad else 0)
