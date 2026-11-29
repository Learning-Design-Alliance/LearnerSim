#!/usr/bin/env python3
"""The old name of the state estimator's smoke test, kept so that scripts calling it keep working.

The check is named by role now: checks/estimator_smoke.py, which reads the current estimator from
checks/state-estimator.yaml (D0028). This file runs it unchanged, with the same arguments and the same output lines.
New callers use checks/estimator_smoke.py.
"""
import runpy
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.argv[0] = str(Path(__file__).with_name("estimator_smoke.py"))
    runpy.run_path(sys.argv[0], run_name="__main__")
