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


def sealed_numbers(x, parent=None):
    """Every (name, path) where a sealed statistic's name carries a number: a mapping key, or the statistic of an
    "<arm>|<statistic>" z entry."""
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            name = k.split("|", 1)[1] if isinstance(k, str) and "|" in k else k
            if isinstance(name, str) and SK.is_sealed(name) and numbers(v):
                out.append(name)
            out += sealed_numbers(v, k)
    elif isinstance(x, list):
        for v in x:
            out += sealed_numbers(v, parent)
    return out


def test_part_report_writes_no_sealed_number():
    """A synthetic part (base and two arms; stats: every held-out key, a sealed key that is not held out, and public
    keys; a planted shift) through the real report(): no sealed name carries a number anywhere in the file."""
    import hashlib
    import os
    import tempfile
    import numpy as np
    import targets_files as TF
    reg = TF.load(D.HERE)
    held = [e["key"] for e in reg["entries"] if e.get("role") == "held-out"]
    names, fams = SK.load()
    extra = sorted(n for n in names if n not in held)[:3]
    keys = held + extra + [f"pub_{i}" for i in range(5)]
    sha = hashlib.sha256((D.HERE / "world.py").read_bytes()).hexdigest()
    rng = np.random.default_rng(0)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        D.RUNS, D.SEALED_RUNS, D.OUT = tmp / "runs", tmp / "sealed-runs", tmp
        D.RESULT = tmp / "part.json"
        os.environ["DV2_ARMS"] = "no_board,no_state"
        A = D.arms()
        for a in A:
            for s in (D.BASE_SEEDS if a == "base" else D.ABL_SEEDS):
                st_ = {k: float(rng.normal() + (5 if a == "no_board" and k in held[:3] + extra[:1] else 0)) for k in keys}
                sealed = {k: v for k, v in st_.items() if SK.is_sealed(k)}
                for p, body in ((D.sealed_path(a, s), {"arm": a, "seed": s, "stats": sealed}),
                                (D.run_path(a, s), {"arm": a, "seed": s, "code": {"world.py": sha},
                                                    "override": ",".join(filter(None, [D.BASE_OV, A[a][1]])),
                                                    "commit": {"head": "", "dirty_py": False, "world_blob": ""},
                                                    "noop_constants": [],
                                                    "stats": {k: v for k, v in st_.items() if k not in sealed}})):
                    p.parent.mkdir(parents=True, exist_ok=True)
                    p.write_text(json.dumps(body))
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            D.report()
        os.environ.pop("DV2_ARMS")
        part = json.loads(D.RESULT.read_text())
    leaks = sealed_numbers(part)
    assert not leaks, f"sealed names carrying a number: {sorted(set(leaks))}"
    assert any("no_board" in r.get("moved_by", {}) for r in part["held_out"].values()), "the plant was not found"


if __name__ == "__main__":
    test_seal_row()
    test_sealed_names_split()
    test_part_report_writes_no_sealed_number()
    print("discrimination_v2 sealing: PASS")
