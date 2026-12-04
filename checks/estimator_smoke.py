#!/usr/bin/env python3
"""The state estimator's smoke test: run on every push and pull request, in about three minutes.

Which estimator is checked is read from one setting, `current` in checks/state-estimator.yaml, so the check is named
by its role and a new estimator version changes that file (and adds its pipeline and reference), not the CI wiring.
Today `current` is E3.

For E3 the test runs E3's forgetting comparison on the smoke world (estimator_recovery.py's EST_SMOKE: 400 learners,
50 days) on the release base, seed 0, OBS_2PL 0; the full rival comparison (model/diag/e3_forgetting.py,
model/diag/E3-FORGETTING.md) takes hours and about 14 GB, so it is run on demand. Three checks:

  DEFAULT   the estimator reports its documented default when nothing is installed (E3: the forgetting term is
            ACT-R's law, estimator.FORGET; D0016)
  SELFTEST  the rival laws' arithmetic and rival_score's known-answer check (e3_forgetting.py --selftest)
  IDENTITY  one scoring job with the default (e3_forgetting.py --score ACTR 0 0) gives the reference's readouts
            (checks/reference/e3-smoke-actr-seed0-obs0.json): W2, W1 with the practice term off, and W0, each with
            its coverage, bias and calibration readouts. Floats to 1e-9 relative, as the fast tier.

    python3 checks/estimator_smoke.py                     # exit 1 if any check fails
    python3 checks/estimator_smoke.py --update-reference  # rewrite the reference from a fresh run

checks/e3_smoke.py, the old name, runs this script unchanged (the output lines are the same), so scripts that call it
keep working. Everything is written to a temporary folder and removed. The same instruction-set settings as the fast
tier (fast_tier.PORTABLE). The smoke world's numbers are for this check only and are never reported.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "model"
SETTING = ROOT / "checks" / "state-estimator.yaml"
sys.path.insert(0, str(ROOT / "checks"))
from fast_tier import FORMS_OFF, NEAR, PORTABLE, R5_OFF, base, same  # noqa: E402


def current() -> tuple[str, dict]:
    """The estimator named by the one setting, and its entry."""
    s = yaml.safe_load(SETTING.read_text(encoding="utf-8"))
    name = s["current"]
    if name not in s["estimators"]:
        raise SystemExit(f"{SETTING.relative_to(ROOT)}: current {name!r} has no entry under estimators")
    return name, s["estimators"][name]


def step(args, env, label):
    p = subprocess.run([sys.executable] + args, cwd=MODEL, env=env, capture_output=True, text=True)
    if p.returncode != 0:
        sys.stderr.write(p.stdout[-2000:] + p.stderr[-4000:])
        raise SystemExit(f"{label} failed (exit {p.returncode})")
    return p.stdout


def e3_pipeline(cfg: dict) -> tuple[bool, dict]:
    """E3: DEFAULT and SELFTEST, then the scoring job; returns (DEFAULT and SELFTEST passed, the job's readouts)."""
    _, _, over, _, _ = base()
    over = over + R5_OFF + FORMS_OFF  # the reference was made with R5 off, before D0027 (fast_tier.R5_OFF), and before D0063
    ok = True
    law, seed, obs = (str(x) for x in cfg["job"])
    with tempfile.TemporaryDirectory(prefix="estimator-smoke-") as tmp:
        env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", **PORTABLE,
                   OVERRIDE=",".join(over), EST_SMOKE="1", EST_SCRATCH=tmp, EF_SCRATCH=tmp, EF_OUT=f"{tmp}/out",
                   W1_INDEP_SITTING="1")
        d = cfg["default"]
        got = step(["-c", f"import {cfg['module']} as E; print(E.{d['attribute']})"], env, "DEFAULT").strip()
        print(f"DEFAULT   {'passed' if got == d['expected'] else 'FAILED'}: {d['what'].split(' (')[0]} is {got!r}")
        ok &= got == d["expected"]
        p = subprocess.run([sys.executable, "diag/e3_forgetting.py", "--selftest"], cwd=MODEL, env=env,
                           capture_output=True, text=True)
        print(f"SELFTEST  {'passed' if p.returncode == 0 else 'FAILED'}")
        ok &= p.returncode == 0
        step(["estimator_recovery.py", "--cutoff"], env, "cutoff")
        step(["estimator_recovery.py", "--cache", seed, obs], env, "world cache")
        step(["diag/e3_forgetting.py", "--score", law, seed, obs], env, "scoring job")
        job = json.loads(Path(f"{tmp}/out/jobs/{law}-seed{seed}-obs{obs}.json").read_text())
    return ok, job


PIPELINES = {"e3": e3_pipeline}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--update-reference", action="store_true")
    a = ap.parse_args()
    name, cfg = current()
    ref_path = ROOT / cfg["reference"]
    ok, job = PIPELINES[cfg["pipeline"]](cfg)
    if a.update_reference:
        ref_path.write_text(json.dumps(job, indent=1, sort_keys=True) + "\n")
        print(f"wrote {ref_path.relative_to(ROOT)}")
        return 0 if ok else 1
    ref = json.loads(ref_path.read_text())
    diff = same(ref, job)
    print(f"IDENTITY  {'passed' if not diff else 'FAILED'}: {len(NEAR)} floats within 1e-9 relative, not exactly"
          + "".join(f"\n    {d}" for d in diff[:20]))
    ok &= not diff
    print(f"{cfg['label']} SMOKE PASSED" if ok else f"{cfg['label']} SMOKE FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
