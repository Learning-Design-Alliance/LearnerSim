"""A tuned target that repeats a held-out test is not scored and chooses nothing (D0092).

    python3 checks/test_repeats.py

Such a row keeps its role, which records that a constant was fitted to it, and carries `repeats_held_out` in
model/targets*.yaml. Checked here: the four rows carry the mark and the registry check accepts them; a mark with other
words, on another role or on an acceptance test fails; the counts are given without and with the rows; the scorer
reports a counted test on one and does not count it; the calibration leaves them out; no fast target is one.
"""
import copy
import dataclasses
import sys
import types
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "model"), str(ROOT / "model" / "diag")]
import target_registry as T  # noqa: E402

REPEATS = {"G1R_map", "H1_bottom", "H1_top", "P1_gain"}
ENTS = T.entries(T.load())


def test_the_four_rows_are_marked():
    assert T.repeat_keys() == REPEATS, T.repeat_keys()
    assert T.repeat_problems(ENTS) == []
    assert all(ENTS[k]["fitted_by"] for k in REPEATS)


def planted(key="G1R_map", **edits):
    e = copy.deepcopy(ENTS[key])
    e.update(edits)
    return T.repeat_problems({key: e})


def test_a_wrong_mark_fails():
    assert planted() == []
    assert len(planted(repeats_held_out="yes")) == 1
    assert len(planted(repeats_held_out="")) == 1, "an empty mark reads as none"
    assert len(planted(role="diagnostic")) == 1
    firm = [{"id": "dir", "text": "a direction", "grade": "firm", "role": "acceptance", "status": "in-force"}]
    assert any("veto" in p for p in planted(clauses=firm))


def test_counts_without_and_with_the_rows():
    ents = {"a": {"role": "tuned", "band": [0, 1]}, "b": {"role": "tuned", "band": [0, 1]},
            "c": {"role": "tuned", "band": [0, 1], T.REPEAT_FIELD: T.REPEAT_MARK},
            "d": {"role": "diagnostic", "band": [0, 1]}, "e": {"role": "tuned", "band": [0, 1]}}
    assert T.inside_counts({"a": .5, "b": 2, "c": .5, "d": .5}, ents) == {"scored": (1, 2), "with_repeats": (2, 3)}


def test_the_scorer_does_not_count_one():
    import score as S
    @dataclasses.dataclass
    class Spec:
        fits: tuple = ()
        counted: dict = None
        report_keys: tuple = ()
        graded_scoring: bool = False
    t = types.SimpleNamespace(key="x")
    row = {"key": "x", "pattern": "none", "role": "tuned"}
    miss, T.missing = T.missing, lambda e: []
    try:
        plain, _ = S.apply_target_registry(Spec(counted={"X": t}), {"entries": [row]})
        spec, rec = S.apply_target_registry(Spec(counted={"X": t}), {"entries": [{**row, T.REPEAT_FIELD: T.REPEAT_MARK}]})
    finally:
        T.missing = miss
    assert list(plain.counted) == ["X"], "the same row without the mark must count"
    assert spec.counted == {} and spec.report_keys == ["x"]
    assert rec["reported_not_counted"]["X"]["why"] == T.REPEAT_MARK


def test_the_calibration_leaves_them_out():
    fake = types.ModuleType("target_uncertainty")
    fake.build = lambda: {k: {"key": k, "form": "interval"} for k in ENTS}
    old = sys.modules.get("target_uncertainty")
    sys.modules["target_uncertainty"] = fake
    try:
        import final_calibration as F
        kept, every = set(F.rows_scored()), set(F.rows_scored(with_repeats=True))
    finally:
        sys.modules.pop("target_uncertainty")
        if old:
            sys.modules["target_uncertainty"] = old
    assert every - kept == REPEATS and kept < every, every - kept
    assert len(kept) > 30


def test_no_fast_target_is_one():
    listed = yaml.safe_load((ROOT / "checks" / "fast-targets.yaml").read_text())
    assert not REPEATS & (set(listed["targets"]) | set(listed["confirmed_out"]))


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f()
            print("ok ", name)
