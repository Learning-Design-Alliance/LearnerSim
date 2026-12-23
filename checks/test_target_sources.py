"""Every target that states what its source measured names that source (#368), and the issue list asks only for what is open.

    python3 checks/test_target_sources.py

A target's estimand (who was measured, how, when) and its age match are facts about a source, so a row that holds either
says which source and where in it. A row fails when:
  source   it fills an estimand field and names no source, or no place in it (citation, locator)
  age      it says how the source's ages match the simulator's and gives no age or grade
KNOWN lists the rows that failed when the check was written. A row on it that no longer fails must be taken off, so the
list only shrinks. Held-out rows are recorded privately (D0068) and are counted, not checked. Prints names, never a value.
"""
import copy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "tools"))
import issue_list as I  # noqa: E402
import target_registry as T  # noqa: E402

KNOWN = {
    "AT2_r": {"age"},
    **{k: {"source"} for k in ("G3_value", "KPbT_strong", "KPbT_weak_e", "KPb_before", "KPc_l1", "KPc_ratio", "M4_isolates",
                               "M4N_isolates", "NWc_gap_sd", "T1_dip_share", "Z1_hint_test")},  # a paper, and no place in it
}


def faults(e: dict) -> set:
    src, out = e.get("source") or {}, set()
    if any(not T._unset((e.get("estimand") or {}).get(f)) for f in T.ESTIMAND) and (
            T._unset(src.get("citation")) or T._unset(src.get("locator"))):
        out.add("source")
    if not T._unset(e.get("age_status")) and T._unset(e.get("age_note")):
        out.add("age")
    return out


def test_every_row_names_its_source():
    ents = T.entries(T.load())
    open_ = {k: e for k, e in ents.items() if not e.get("sealed_fields")}
    found = {k: f for k, f in ((k, faults(e)) for k, e in open_.items()) if f}
    print(f"{len(open_)} rows checked, {len(ents) - len(open_)} held out")
    assert len(open_) > 90, "the registry was not read whole"
    assert found == KNOWN, f"new: { {k: v for k, v in found.items() if KNOWN.get(k) != v} }; mended: {sorted(set(KNOWN) - set(found))}"


GOOD = {"source": {"citation": "A 2020", "locator": "p. 3", "read_level": "FULL"}, "age_status": "ON", "age_note": "grade 4",
        "estimand": {f: "stated" for f in T.ESTIMAND}}


def planted(**edits) -> dict:
    e = copy.deepcopy(GOOD)
    for path, v in edits.items():
        part, _, field = path.partition("__")
        if field:
            e[part][field] = v
        else:
            e[part] = v
    return e


def test_planted_faults_are_found():
    assert faults(planted()) == set()
    assert faults(planted(source__citation="unspecified")) == {"source"}
    assert faults(planted(source__locator="unspecified: not looked for")) == {"source"}
    assert faults(planted(age_note="unspecified")) == {"age"}
    assert faults(planted(age_note="unspecified", age_status="unspecified")) == set()


def test_what_the_issue_list_counts_as_settled():
    f = "estimand__reliability"
    for text in ("unspecified: not reported in source (no coding)", "unspecified: as PS1_spin: not reported in source",
                 "unspecified: the source states no age"):
        assert I.settled(planted(**{f: text}), "reliability"), text
        assert not I.settled(planted(**{f: text, "source__read_level": "ABSTRACT"}), "reliability"), text
    for text in ("unspecified", "unspecified: not looked for", None):
        assert not I.settled(planted(**{f: text}), "reliability"), text


if __name__ == "__main__":
    test_planted_faults_are_found()
    test_what_the_issue_list_counts_as_settled()
    test_every_row_names_its_source()
    print("OK")
