# ach_to_value under two harnesses (traces/v8faf_fit.md, round 2). Spent seeds 0-4; exploration, not counted.
# (a) current: coef(value_end | value_y2, observed day-180 pre-test), latent value (patterns.v8e_stats; must equal the
#     stored V8E_ach_to_value). (b) staged form, the source-estimand side: the latent pre-test (mean maths theta at
#     day 180, patterns' level_y2) in place of the observed one. Reads the trace's per-learner arrays (synthetic, working copy).
# The gate uses (a): is staged, not applied.
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
DIR = os.environ.get("V8FAF_DIR", str(layout.scratch('v8faf')))
SEEDS = range(5)
s_ = lambda x: (x - x.mean()) / x.std()


def coef(y, *xs):
    X = np.column_stack([np.ones(len(y))] + [s_(x) for x in xs])
    return np.linalg.lstsq(X, s_(y), rcond=None)[0][1:]


def read(tag):
    a, b = [], []
    for s in SEEDS:
        d = np.load(os.path.join(DIR, f"{tag}-seed{s}.npz"))
        a.append(float(coef(d["value_end"], d["d180_value"], d["pre"])[1]))
        b.append(float(coef(d["value_end"], d["d180_value"], d["d180_theta"])[1]))
        st = json.load(open(os.path.join(HERE, "out", "v8faf", f"{tag}-seed{s}.json")))["stored_ach_to_value"]
        assert abs(a[-1] - st) < 1e-9, (tag, s, a[-1], st)
    return a, b


if __name__ == "__main__":
    se = lambda v: np.std(v, ddof=1) / np.sqrt(len(v))
    for tag in sys.argv[1:]:
        a, b = read(tag)
        print(f"{tag}: current {np.mean(a):.3f} ({se(a):.3f}); latent pre {np.mean(b):.3f} ({se(b):.3f})")
