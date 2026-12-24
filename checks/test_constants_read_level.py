"""The constants registry's check of how far a source was read (model/constants_registry.py): a main source and a range's source each
accept the same five words, PARTIAL included, and refuse anything else.

    python3 checks/test_constants_read_level.py
"""
import copy
import sys
from pathlib import Path

MODEL = Path(__file__).resolve().parent.parent / "model"
sys.path.insert(0, str(MODEL))
import constants_registry as R  # noqa: E402

LEVELS = ("FULL", "PARTIAL", "ABSTRACT", "SECONDARY", "NONE")
UNKNOWN = ("partial", "PARTIALLY", "FULL TEXT", "READ", "PARTIAL ", "", None, 1)
NAME = "FACT_ADD_STUDY"  # a constant with a main source and range sources


def problems(where, level):
    """What the check says about NAME with one read_level changed, in the main source or in a range's first source."""
    reg = copy.deepcopy(ENTRY)
    e = reg["entries"][0]
    (e["source"] if where == "main" else e["range"]["sources"][0])["read_level"] = level
    return R.check(reg, WORLD)


REG = R.load()
ENTRY = {"entries": [e for e in REG["entries"] if e["name"] == NAME], "literals": []}
WORLD = {NAME: R.world_constants()[NAME]}


def test_accepts():
    for where in ("main", "range"):
        for level in LEVELS:
            assert problems(where, level) == [], (where, level, problems(where, level))


def test_refuses():
    for where in ("main", "range"):
        for level in UNKNOWN:
            assert problems(where, level), f"{where} source: {level!r} was accepted"


if __name__ == "__main__":
    for t in (test_accepts, test_refuses):
        t()
        print("PASS", t.__name__)
