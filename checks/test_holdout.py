#!/usr/bin/env python3
"""The held-out budget (model/holdout.yaml) passes its check in a clean checkout, and the check still fails on real faults
(shared/holdout.py; #656). Records marked as not in this repository are counted, not failed; an unmarked path or source
that does not exist, a wrong mark, an overlap, a gap, an unknown state, a duplicate id and a counted seed called free fail.

    python3 checks/test_holdout.py
"""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shared"))
import holdout as H  # noqa: E402

REG = H.load()
fails = [f"the registry itself: {p}" for p in H.check(REG)]


def plant(name, edit, want):
    reg = copy.deepcopy(REG)
    edit(reg)
    probs = H.check(reg)
    if not any(want in p for p in probs):
        fails.append(f"{name}: not caught ({probs})")


def seeds(reg):
    return reg["seeds"]["ranges"]


def corpus(reg, cid):
    return next(c for c in reg["corpora"] if c["id"] == cid)


def held(reg):  # the first seed range with an evidence path this repository holds
    return next(r for r in seeds(reg) if r.get("evidence"))


named = min(H.seeds_named_in_code())  # a seed a script counts or seals
PLANTS = [
    ("a mistyped seed evidence path", lambda r: held(r)["evidence"].__setitem__(0, held(r)["evidence"][0] + "x"), "does not exist"),
    ("a mistyped corpus evidence path", lambda r: corpus(r, "slepemapy")["evidence"].append("model/generalisation/PREREG.md"),
     "does not exist"),
    ("a mistyped evidence path in a corpus part", lambda r: corpus(r, "algebra0607")["parts"][0].update(evidence=["out/typo.json"]),
     "does not exist"),
    ("a record marked not here that is here", lambda r: held(r).setdefault("evidence_not_here", []).append(held(r)["evidence"][0]),
     "marked not here"),
    ("an unmarked unknown source", lambda r: corpus(r, "xes3g5m").pop("source_not_here"), "is not a data/data-sources.json id"),
    ("overlapping seed ranges", lambda r: seeds(r)[1].update(first=seeds(r)[1]["first"] - 1), "gap or overlap"),
    ("a gap between seed ranges", lambda r: seeds(r)[1].update(first=seeds(r)[1]["first"] + 1), "gap or overlap"),
    ("an unknown seed state", lambda r: seeds(r)[0].update(state="used"), "unknown state"),
    ("an unknown corpus state", lambda r: corpus(r, "xes3g5m").update(state="used"), "unknown state"),
    ("a duplicate corpus id", lambda r: r["corpora"].append(copy.deepcopy(r["corpora"][-1])), "duplicate id"),
    ("a counted seed the ledger calls free", lambda r: H.seed_state(named, r).update(state="free"), "the ledger says free"),
]
for p in PLANTS:
    plant(*p)
if H.not_here(REG)[0] == 0:
    fails.append("no record is counted as not here: the marks are not read")
for f in fails:
    print("  FAIL", f)
print(f"held-out budget: the registry passes and {len(PLANTS)} planted faults are caught" if not fails else f"{len(fails)} failure(s)")
sys.exit(1 if fails else 0)
