"""
Items and rungs in step (OVERVIEW.md §10 candidate 10, maintainer 10 Nov 2026).

An item records where a piece of work is (out/ledger/items.ndjson); a rung records how certain a component model is
(mechanisms.yaml). Nothing linked the two: work could reach a state that produces rung evidence while the component's
rung stayed where it was, or a rung could sit above what any item ever showed. This compares them and warns.

Each item state that produces rung evidence (OVERVIEW.md §5.3), and the rung it bears on:
  REVIEWED     C1 (rivals, null, signature, conditions written and reviewed)
  BUILT        C2 (switch, byte-identical off, closed-form checks)
  CALIBRATED   C3
  DATA-TESTED  C4 evidence (counts once C3 holds)
  ADOPTED      C5 at the integrated level, when the registration's passing targets were held out and fully mapped

Skipped, because their states describe other work: items whose work ended REJECTED or PRUNED (a failed calibration
earns no rung); rig 1 isolation items (`*-rig1`: building a harness is not building the component; their evidence is
the isolated level, judged by mechanisms_registry.py); flight and pre-flight items (`flight*`, `preflight*`,
`reflight*`: building flight code); process items. The rest is a heuristic: a warning is a prompt to check.

A hold: an item whose latest move carries `rung_hold: <reason>` has its warnings printed under "held", with
the reason, and not counted (nor by --strict). The hold lapses with the item's next move, so a changed item is
re-checked. Holds change no rule above.

A warning means one of: the evidence exists and the rung was not updated (record it in mechanisms.yaml with the file
or decision that shows it), or the item's state overstates the evidence (correct the item). Every rung claim still
needs its evidence; mechanisms_registry.py --check enforces that.

    python3 rung_watch.py            list the warnings
    python3 rung_watch.py --strict   exit 1 when there is any warning

Reads the two ledgers and mechanisms.yaml only. Standard library and PyYAML.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
RUNGS = ["none", "C0", "C1", "C2", "C3", "C4", "C5", "C6"]
SKIP_END = {"REJECTED", "PRUNED"}
SKIP_PREFIX = ("flight", "preflight", "reflight")
EVIDENCE = {"REVIEWED": "C1", "BUILT": "C2", "CALIBRATED": "C3", "DATA-TESTED": "C4", "ADOPTED": "C5"}
LATER = {"REVIEWED": {"DATA-TESTED", "BUILT", "CALIBRATED", "SCREENED", "REGISTERED", "ADOPTED"},
         "DATA-TESTED": {"BUILT", "CALIBRATED", "SCREENED", "REGISTERED", "ADOPTED"},
         "BUILT": {"CALIBRATED", "SCREENED", "REGISTERED", "ADOPTED"},
         "CALIBRATED": {"SCREENED", "REGISTERED", "ADOPTED"},
         "ADOPTED": set()}


def items() -> dict:
    """Each item's moves in order, with the mechanisms carried forward from its earlier events."""
    out = {}
    for line in (HERE / "out" / "ledger" / "items.ndjson").read_text().splitlines():
        if not line.strip():
            continue
        e = json.loads(line)
        it = out.setdefault(e["item"], {"moves": [], "mechanism": [], "kind": e.get("kind")})
        if e.get("mechanism") is not None:
            it["mechanism"] = e["mechanism"]
        it["moves"].append((e.get("state"), e.get("date"), e.get("evidence")))
        it["hold"] = e.get("rung_hold")  # in force only while it rides the latest move
    return out


def warnings() -> list[str]:
    """The counted warnings (items with no rung_hold on their latest move)."""
    return classify()[0]


def classify() -> tuple[list[str], list[tuple[str, str]]]:
    """(counted warnings, held warnings as (warning, reason)). The rules are the same for both; a hold only moves an
    item's warnings out of the count."""
    counted, held = [], []
    for iid, it in sorted(items().items()):
        w = item_warnings(iid, it)
        if it.get("hold"):
            held += [(x, it["hold"]) for x in w]
        else:
            counted += w
    return counted, held


def item_warnings(iid: str, it: dict) -> list[str]:
    mech = MECH()
    out = []
    reached = {s for s, _, _ in it["moves"]}
    current = it["moves"][-1][0]
    if current in SKIP_END or iid.endswith("-rig1") or iid.startswith(SKIP_PREFIX) or it.get("kind") == "process":
        return out
    for state, rung in EVIDENCE.items():
        if state not in reached and not (reached & LATER[state] and state == "BUILT"):
            continue
        if state == "DATA-TESTED":
            continue  # C4 evidence counts only once C3 holds; reported apart below
        for m in it["mechanism"] or []:
            if m not in mech:
                out.append(f"{iid}: names mechanism {m}, which is not in mechanisms.yaml")
                continue
            have = (mech[m].get("certainty") or {}).get("rung", "none")
            if RUNGS.index(have) < RUNGS.index(rung) and state != "ADOPTED":
                out.append(f"{iid} reached {state} (evidence for {rung}) on {m}, whose rung is {have}: check "
                           f"whether the evidence exists and record it, or correct the item (now {current})")
    if "DATA-TESTED" in reached:
        for m in it["mechanism"] or []:
            if m in mech and RUNGS.index((mech[m].get("certainty") or {}).get("rung", "none")) < RUNGS.index("C3"):
                out.append(f"{iid} is DATA-TESTED on {m}: C4 evidence held until {m} reaches C3 "
                           f"(OVERVIEW.md §10 candidate 8)")
    return out


_MECH = None


def MECH() -> dict:
    global _MECH
    if _MECH is None:
        _MECH = {m["id"]: m for m in yaml.safe_load((HERE / "mechanisms.yaml").read_text())["mechanisms"]}
    return _MECH


def main(argv: list[str]) -> int:
    w, held = classify()
    for x in w:
        print("warning:", x)
    if held:
        print("held (rung_hold on the item's latest move; shown, not counted):")
        for x, why in held:
            print(f"  held: {x}\n        reason: {why}")
    print(f"rung watch: {len(w)} warning(s)" + (f", {len(held)} held" if held else ""))
    return 1 if (w and "--strict" in argv) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
