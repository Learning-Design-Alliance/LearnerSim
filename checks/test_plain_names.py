"""Does every id a reader meets have a plain name (model/plain_names.yaml), and does the check refuse what it should?

    python3 checks/test_plain_names.py

Runs plain_names.check() on the committed file, then plants one fault at a time and fails unless the check names it. The
first fault is the one this exists for: a registry gains an id and nobody writes its plain entry. Seconds; no model run.
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "model"))
import plain_names as P  # noqa: E402


def planted() -> list[tuple[str, dict, dict, str]]:
    """(what, names, ids, words the refusal must hold) for each fault."""
    out = []

    def case(what, want, change=None, ids=None):
        n = copy.deepcopy(P.load())
        by = {e["id"]: e for e in n["entries"]}
        if change:
            change(n["entries"], by)
        out.append((what, n, {**P.registry_ids(), **(ids or {})}, want))

    new = ("constant", "constants.yaml", 1)
    held = sorted(P.held_out()[0])[0]
    entry = {"kind": "target", "part": "answer", "name": "A name for it", "text": "A sentence about it."}
    case("a new constant with no entry", "NEW_ONE: no plain entry", ids={"NEW_ONE": new})
    case("a new target with no entry", "NEW_T: no plain entry", ids={"NEW_T": ("target", "targets.yaml", 1)})
    case("a new mechanism with no entry", "new-mechanism: no plain entry", ids={"new-mechanism": ("mechanism", "mechanisms.yaml", 1)})
    case("an entry for a held-out target", f"{held}: a held-out target must have no entry",
         lambda es, by: es.append({"id": held, **entry}))
    case("an entry for a key of a held-out family", "must have no entry",
         lambda es, by: es.append({"id": P.held_out()[1][0] + "x", **entry}))
    case("an entry no registry holds", "GONE: no registry holds this id", lambda es, by: es.append({"id": "GONE", **entry}))
    case("two ids with one name", "is also", lambda es, by: by["SLIP"].update(name=by["ZETA"]["name"].upper()))
    case("the code as the name", "holds code", lambda es, by: by["SLIP"].update(name="The KC_HALF setting"))
    case("shorthand in the text", "holds code", lambda es, by: by["SLIP"].update(text="The logit of a slip."))
    case("a one-word name", "not 2 to 6", lambda es, by: by["SLIP"].update(name="Slip"))
    case("a name cut short from a sentence", "not 2 to 6",
         lambda es, by: by["SLIP"].update(name="Of the wrong answers that learners who know"))
    case("no definition", "SLIP: no text", lambda es, by: by["SLIP"].update(text=" "))
    case("a function that does not read the constant", "does not read it", lambda es, by: by["SLIP"].update(code="lessons"))
    case("a target called a mechanism", "but the registry has a target",
         lambda es, by: by["P13_summer_loss"].update(kind="mechanism"))
    case("two entries for one id", "two entries", lambda es, by: es.append(dict(by["SLIP"], name="Another name here")))
    return out


def planted_withheld() -> list[tuple[str, dict, dict, str]]:
    """(what, names, withheld rows, words the refusal must hold): the wordings these targets first had, and row fields."""
    key, out = "SS1_session_carry_r", []

    def case(what, want, entry=None, row=None):
        n, rows = copy.deepcopy(P.load()), copy.deepcopy(P.withheld_rows())
        next(e for e in n["entries"] if e["id"] == key).update(entry or {})
        rows[key].update(row or {})
        out.append((what, n, rows, want))

    neutral = "not which way it came out"
    case("an unpublished result in a plain name", neutral, {"name": "Good spells last between sessions"})
    case("an unpublished result in a plain text", neutral,
         {"text": "When a learner does better than expected in one session, they tend to do so in the next."})
    case("a plain text that states and does not ask", neutral, {"text": "Surprise carries from one session to the next."})
    case("an unpublished verdict in a locator", "quotes an estimate or a verdict", row={"source": {"locator": "R2 (DOES NOT CARRY)"}})
    case("an unpublished estimate in a row", "quotes an estimate or a verdict", row={"band_basis": "point +0.5"})
    case("a sign in a row", "`sign` says which way", row={"sign": "positive"})
    case("clauses in a row", "clauses would state", row={"clauses": [{"id": "dir", "text": "It carries."}]})
    return out


def main() -> int:
    bad = 0
    p = P.check()
    print("ok  the committed file" if not p else "BAD the committed file:\n  " + "\n  ".join(p))
    bad += bool(p)
    for what, names, ids, want in planted():
        got = P.check(names, ids)
        ok = any(want in g for g in got)
        bad += not ok
        print(f"{'ok ' if ok else 'BAD'} refuses {what}" + ("" if ok else f": wanted {want!r}, got {got[:3]}"))
    for what, names, rows, want in planted_withheld():
        ok = any(want in g for g in P.check(names, withheld=rows))
        bad += not ok
        print(f"{'ok ' if ok else 'BAD'} refuses {what}")
    held = [P.lookup(k) for k in sorted(P.held_out()[0])]
    same = len({(h["name"], h["text"]) for h in held}) == 1 and all(set(h) == {"id", "kind", "held_out", "part", "name", "text"} for h in held)
    print(f"{'ok ' if same else 'BAD'} every held-out target reads the same")
    bad += not same
    print("plain names: " + ("all as expected" if not bad else f"{bad} wrong"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
