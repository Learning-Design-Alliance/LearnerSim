"""
mechanisms_registry.py's isolation.rung_evidence check (an isolation pass judged against a provisional or
diagnostic target row grants the isolated rung only marked provisional), on copies of the live records.

    python3 test_mechanisms_registry.py        (or pytest test_mechanisms_registry.py)

Each mutation must fire: the provisional marker removed from a rung judged on a provisional row (belonging-identity,
B1_test) and on a diagnostic row (item-memory, P9_testing); the row's mapping completed while the marker stays; a
marker on a row that is neither; a recorded target_row that differs from targets.yaml; no reverts_if; not cited;
a rung below the claimed one with no ladder evidence; a rung_evidence rung that differs from validation_levels. The
live records must pass unmutated.
"""
from __future__ import annotations

import copy

import mechanisms_registry as R


def live():
    M = {m["id"]: m for m in R.load_yaml(R.MECH)["mechanisms"]}
    T = R.targets()
    D = R.decision_ids()
    return M, T, D


def probs(m, T, D):
    return R.check_level_evidence(m["id"], m["validation_levels"], m["isolation"], T, D)


def test_live_records_pass():
    M, T, D = live()
    for i in ("item-memory",):  # attribution-persistence and belonging-identity reverted to none,
        assert M[i]["isolation"].get("rung_evidence"), i
        assert probs(M[i], T, D) == [], (i, probs(M[i], T, D))


def fires(i, mutate, needle, mutate_targets=None):
    M, T, D = live()
    m = copy.deepcopy(M[i])
    T = copy.deepcopy(T)
    mutate(m["isolation"]["rung_evidence"][0], m)
    if mutate_targets:
        mutate_targets(T)
    p = probs(m, T, D)
    assert any(needle in x for x in p), (i, needle, p)


def test_mutations_fire():
    fires("item-memory", lambda e, m: e.pop("provisional"), "is not marked provisional")
    fires("item-memory", lambda e, m: e.update(provisional=False), "is not marked provisional")
    # the row's mapping is completed: the recorded row is stale and the marker no longer applies
    fires("item-memory", lambda e, m: None, "differs from targets.yaml",
          lambda T: T["P9_testing"].update(role="held-out"))
    fires("item-memory", lambda e, m: e.update(target_row={"provisional": False, "role": "held-out"}),
          "is marked provisional but", lambda T: T["P9_testing"].update(role="held-out"))
    fires("item-memory", lambda e, m: e.update(target_row={"provisional": True, "role": "diagnostic"}),
          "differs from targets.yaml")
    fires("item-memory", lambda e, m: e.pop("reverts_if"), "names no reverts_if")
    fires("item-memory", lambda e, m: e["evidence"].remove(R.PROVISIONAL_RULE), "does not cite ")
    fires("item-memory", lambda e, m: e["ladder"].pop("C1"), "ladder names no evidence for ['C1']")
    fires("item-memory", lambda e, m: m["validation_levels"].update(isolated="C3"), "but validation_levels.isolated is C3")
    fires("item-memory", lambda e, m: e.update(target="NO_SUCH_ROW"), "is not in targets.yaml")


if __name__ == "__main__":
    test_live_records_pass()
    test_mutations_fire()
    print("test_mechanisms_registry: all checks pass (10 mutations fire, live records clean)")
