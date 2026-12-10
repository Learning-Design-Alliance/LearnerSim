#!/usr/bin/env python3
"""discrimination_v2.py Amendment 5: a held-out row leaves `report` with no number in it (D0068/D0069).

Hypothesis draws rows shaped as report() builds them (z maps of arms, a floor with rates) and checks that _seal_row
keeps every arm name, count-free verdict and boolean, and writes every number null. Also checks that the sealed half
of a run is split off by checks/sealed-keys.json, so no sealed name reaches runs/.
"""
import json
import math
import sys
from pathlib import Path

from hypothesis import given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))
import discrimination_v2 as D  # noqa: E402
import sealed_keys as SK  # noqa: E402

arm = st.sampled_from(["no_board", "no_state", "space_v7f", "no_goals", "no_rapid"])
num = st.floats(allow_nan=False, allow_infinity=False, min_value=-50, max_value=50)
zmap = st.dictionaries(arm, num, max_size=4)
row = st.fixed_dictionaries({
    "old": st.sampled_from(["yes", "no", None]), "new": st.sampled_from(["yes", "no", "unspecified"]),
    "basis": st.just("moved (|z| >= 3) by 1 of 29 ablations"), "moved_by": zmap, "near_misses": zmap,
    "reliably_moved_holm": zmap, "max_abs_z": num,
    "coupling": st.fixed_dictionaries({"no_growth_coupling": num, "no_anchor_encoding": num,
                                       "old_no_coupling_.05": st.one_of(st.none(), num)}),
    "old_moved_by": st.lists(arm, max_size=3), "rests_on_defect_arms_only": st.booleans(),
    "defect_movers": st.lists(arm, max_size=2),
    "floor": st.fixed_dictionaries({"pass": st.booleans(), "detectable_shift_sd": st.one_of(st.none(), num),
                                    "rates": st.fixed_dictionaries({f"{d:+g}": num for d in D.DELTAS})})})


def numbers(x):
    if isinstance(x, bool) or x is None or isinstance(x, str):
        return []
    if isinstance(x, (int, float)):
        return [x]
    if isinstance(x, dict):
        return [n for v in x.values() for n in numbers(v)]
    if isinstance(x, list):
        return [n for v in x for n in numbers(v)]
    return []


@settings(max_examples=300, deadline=None)
@given(row)
def test_seal_row(r):
    s = D._seal_row(r)
    assert numbers(s) == [], s
    for f in ("moved_by", "near_misses", "reliably_moved_holm", "coupling"):
        assert list(s[f]) == list(r[f])
    assert s["floor"]["pass"] == r["floor"]["pass"]
    for f in ("old", "new", "basis", "old_moved_by", "rests_on_defect_arms_only", "defect_movers"):
        assert s[f] == r[f]
    json.dumps(s)


def test_sealed_names_split():
    names, fams = SK.load()
    sealed = sorted(names)[:3] + [f + "x" for f in sorted(fams)[:2]]
    stats = {**{k: 1.0 for k in sealed}, "public_stat": math.pi}
    assert {k for k in stats if SK.is_sealed(k)} == set(sealed)


if __name__ == "__main__":
    test_seal_row()
    test_sealed_names_split()
    print("discrimination_v2 sealing: PASS")
