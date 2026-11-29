"""Anchored grading against E3's graded step: with every scheme and reliability, the expected grade E3 assumes
(floor + (ceil - floor) P) equals the mean grade the observation mechanism draws, and the graded step is the one used
(the scalar case with both reliabilities 1 once fell to the plain step; independent review, 26 Nov).

    python3 checks/test_grading_anchored.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model"))
import e3_core as E  # noqa: E402
import grading as G  # noqa: E402

fails = []
for scheme in ("categorical", "partial", "scalar"):
    for rel in (1.0, 0.8):
        rng = np.random.default_rng(11)
        P = 0.6
        y = rng.random(40000) < P
        G.SCHEME, G.GRADE_MODEL, G.ASSESS_REL, G.GRADER_REL = scheme, "anchored", rel, rel
        x, info = G.grade(y, rng)
        G.install_e3(info)
        routed = bool(E.GRADE_EPS0 or E.GRADE_EPS1 or E.GRADE_VAR or E.GRADE_FLOOR or E.GRADE_CEIL != 1.0)
        model = E.GRADE_FLOOR + (E.GRADE_CEIL - E.GRADE_FLOOR) * P
        if not routed or abs(model - x.mean()) > 0.01:
            fails.append(f"{scheme} rel {rel}: routed {routed}, E3 expects {model:.3f}, drawn {x.mean():.3f}")
        E.set_grading()
G.SCHEME = "off"
print("FAIL\n" + "\n".join(fails) if fails else "PASS: anchored grades match E3's expected grade (6 cases)")
sys.exit(1 if fails else 0)
