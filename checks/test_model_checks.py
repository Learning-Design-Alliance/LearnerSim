"""All of model/checks.py, with the few tests this repository cannot run named here and checked to be so.

A test in NEEDS stops for want of something that is not in the repository: a held-out band (D0068: the private file named
by LEARNERSIM_SEALED_BANDS) or a file of the earlier history (D0015). It must stop with exactly that error. If it passes,
or stops with another error, this script fails, so an entry cannot hide a fault or outlive its reason. With the private
file at hand the tests that need only a band run as ordinary tests. Every other test must pass; skips are printed.

    python3 checks/test_model_checks.py    # about 4 minutes
"""
import os
import sys
import unittest
from pathlib import Path

MODEL = Path(__file__).resolve().parents[1] / "model"
os.chdir(MODEL)
sys.path.insert(0, str(MODEL))

import checks as C  # noqa: E402
import sealed_bands as SB  # noqa: E402

BAND, FILE = "a held-out band", "a file of the earlier history"
NEEDS = {  # test: (what is missing, the error it stops with, a part of the message)
    "Harness1101B.test_p1_keys": (BAND, SB.SealedValue, "checks.py@719-1"),
    "Harness1101B.test_h1_help_after_error": (BAND, SB.SealedValue, "checks.py@754-11"),
    "ScoredOn.test_agree": (BAND, SB.SealedValue, "score_flight1.py@160-1"),
    "Targets.test_live_held_out_target": (BAND, KeyError, "P8_pre_post"),
    "V8E4.test_harness_1101b_bands_registered": (BAND, KeyError, "P1_share_1101b"),
    "V8E4.test_scorer_decides_p1_h1_by_passes_1101b": (FILE, FileNotFoundError, "patterns-v7k-ee-wt500-cnr-seed0.json"),
    "V8E4.test_job_runs_every_zero_arm": (FILE, FileNotFoundError, "v8e4-tests.sh"),
}


class Result(unittest.TextTestResult):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.stopped = {}

    def addError(self, test, err):
        name = test.id().split(".", 1)[-1]
        if name in NEEDS:
            what, kind, part = NEEDS[name]
            if not (what == BAND and SB.available()) and err[0] is kind and part in str(err[1]):
                self.stopped[name] = what
                self.stream.writeln(f"not runnable here: needs {what}")
                return
        super().addError(test, err)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromModule(C)
    res = unittest.TextTestRunner(verbosity=2, resultclass=Result).run(suite)
    want = {k for k, v in NEEDS.items() if not (v[0] == BAND and SB.available())}
    stale = sorted(want - set(res.stopped))
    print(f"{res.testsRun} tests; {len(res.failures)} failed, {len(res.errors)} errors, {len(res.skipped)} skipped, "
          f"{len(res.stopped)} not runnable here")
    for t, why in res.skipped:
        print("  skipped:", t.id().split(".", 1)[-1], "-", why)
    for k in stale:
        print("  listed in NEEDS but did not stop as listed:", k)
    sys.exit(0 if res.wasSuccessful() and not stale else 1)
