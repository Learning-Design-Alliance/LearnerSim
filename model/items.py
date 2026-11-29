"""
Item ledger: where every open question stands in the playbook's states (PLAYBOOK.md §3), as an append-only log of
moves (David, 4 Nov 2026: "turn these states into a progress map ... combined with the decision ledger to show how
actions are moving us toward more certainty").

out/ledger/items.ndjson, one event per line:
  item        short id, e.g. "value-form", "memory-P3", "off-age-bands"
  title       plain name (first event of an item only)
  kind        miss | target | mechanism | data | process
  state       one of STATES (or a terminal outcome)
  level       the miss ladder level (PLAYBOOK §1) when known: target | harness | arithmetic | code | parameter |
              form | theory | data | process
  date        Denver date (filled)
  evidence    path
  decisions   decision-log ids this move rests on (list; checked against the earlier decision log (not in this repository))
  note        one line
  reconstructed  true for moves written after the fact
  audit       path of a fresh-eyes audit of levels 1-4 (target, harness, arithmetic, code) for this item, by an agent
              with no part in the work (PROCESS 28). a move whose level is parameter, form or theory, or a move to
              CALIBRATED, is refused unless this move or an earlier move of the same item names one, and the file exists.
              Applies to moves added from 4 Nov 2026 on; earlier moves keep their history and are never backfilled
  mechanism   optional: mechanisms.yaml ids the item bears on (a list; [] = checked, none). Carried forward from the
              item's earlier events; the first event of each item was backfilled 4 Nov 2026 for the model map
              (mechanisms_registry.py --export reads it)
  rung_hold   optional: why this item's rung_watch.py warnings are a documented hold, not an error (a non-empty string;
              proposal, 10 Nov 2026). rung_watch.py shows a held item's warnings apart and does not count them.
              In force only while it rides the item's latest move: any later move drops it, so a real change is
              re-checked and a hold that still applies is written again
  run         optional: which run the item's test belongs to (process fixes, 11 Nov 2026; replaces workaround
              of `mechanism: []` on later-run items, so the mechanisms stay recorded). Carried forward from the item's
              earlier events like `mechanism`; null clears it. One of:
                <flight id>             a flight in flight.yaml: the test belongs to that flight and blocks it alone
                <flight id>/secondary   a secondary analysis of that flight: blocks no flight
                after <flight id>       a run after that flight: blocks no flight
                later: <text>           a run flight.yaml does not plan (closed loop, benchmark readout,
                                        a partner cohort ...): blocks no flight
              A flight id flight.yaml does not have is refused. Absent: the item blocks every flight whose cone holds
              one of its mechanisms (flight_readiness.py), as before

Progress is the state's rank on the main line (NOTICED 0 ... ADOPTED 10); a target/harness fix runs NOTICED ->
TRIAGED -> FIX -> STAGED -> APPLIED. Terminal: ADOPTED, APPLIED, REJECTED, PRUNED. PARKED holds an item with a named
blocker. Certainty is read from it in two ways, both derived, never stored: how far each open item has moved, and how
many items have reached a terminal state with evidence.

    python3 items.py --add '{...}'     # one move (validated)
    python3 items.py                   # current state of every item
    python3 items.py --export          # out/ledger/items-dashboard.json for the dashboard
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = HERE / "out" / "ledger" / "items.ndjson"
DECISIONS = HERE / "out" / "ledger" / "decisions.ndjson"
EXPORT = HERE / "out" / "ledger" / "items-dashboard.json"
MAIN = ["NOTICED", "TRIAGED", "EXPLAINED", "DESIGNED", "REVIEWED", "DATA-TESTED", "BUILT", "CALIBRATED", "SCREENED",
        "REGISTERED", "ADOPTED"]
FIX = ["NOTICED", "TRIAGED", "FIX", "STAGED", "APPLIED"]
OTHER = ["PARKED", "REJECTED", "PRUNED"]
STATES = set(MAIN) | set(FIX) | set(OTHER)
TERMINAL = {"ADOPTED", "APPLIED", "REJECTED", "PRUNED"}
KINDS = {"miss", "target", "mechanism", "data", "process"}
LEVELS = {"target", "harness", "arithmetic", "code", "parameter", "form", "theory", "data", "process"}
AUDITED_LEVELS = {"parameter", "form", "theory"}  # / PROCESS 28: triage here needs a level 1-4 audit on record
AUDITED_STATES = {"CALIBRATED"}


def audit_problem(e, existing):
    """: None when the move may be added, else why not. A move at the parameter, form or theory level, or into
    CALIBRATED, needs `audit: <path>` (a fresh-eyes level 1-4 audit, PROCESS 28) on itself or an earlier move of the
    item, naming a file that exists. Never inferred from evidence or note text: the field is the record."""
    if e.get("level") not in AUDITED_LEVELS and e["state"] not in AUDITED_STATES:
        return None
    paths = [x["audit"] for x in existing if x["item"] == e["item"] and x.get("audit")]
    if e.get("audit"):
        if not (HERE / e["audit"]).exists():
            return f"audit {e['audit']} does not exist (paths are relative to {HERE.name}/)"
        paths.append(e["audit"])
    if not paths:
        why = f"level {e['level']}" if e.get("level") in AUDITED_LEVELS else f"state {e['state']}"
        return (f"a move at {why} needs a fresh-eyes audit of levels 1-4 on record first (PROCESS 28): "
                f"add \"audit\": \"<path>\" naming the audit, on this move or an earlier move of {e['item']}")
    return None


def flight_ids() -> set:
    import yaml
    return {f["id"] for f in yaml.safe_load((HERE / "flight.yaml").read_text())["flights"]}


def run_kind(run, ids=None):
    """(kind, flight) for a run value: ("current", None) when absent, ("flight", F), ("secondary", F), ("after", F)
    or ("later", None). Raises ValueError on anything else, an unknown flight id included."""
    if run is None:
        return "current", None
    if not isinstance(run, str) or not run.strip():
        raise ValueError("run is a non-empty string or null")
    ids = flight_ids() if ids is None else ids
    if run.startswith("later:"):
        if not run[len("later:"):].strip():
            raise ValueError("run 'later:' needs the run named after it")
        return "later", None
    if run in ids:
        return "flight", run
    if run.endswith("/secondary") and run[: -len("/secondary")] in ids:
        return "secondary", run[: -len("/secondary")]
    if run.startswith("after ") and run[len("after "):] in ids:
        return "after", run[len("after "):]
    raise ValueError(f"run {run!r} is not a flight id in flight.yaml ({', '.join(sorted(ids))}), "
                     "'<flight id>/secondary', 'after <flight id>' or 'later: <run>'")


def blocks_flight(run, flight, ids=None) -> bool:
    """Whether an item with this run counts against the given flight (given its mechanisms are in the cone)."""
    kind, f = run_kind(run, ids)
    return kind == "current" or (kind == "flight" and f == flight)


def later_run(run, ids=None) -> bool:
    """True when the item's run blocks no flight at all."""
    return run_kind(run, ids)[0] in ("secondary", "after", "later")


def denver_today() -> str:
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=7)).date().isoformat()


def load(path=LOG):
    return [json.loads(l) for l in path.open()] if path.exists() else []


def rank(state: str) -> float:
    """Progress on a 0-1 scale: main line and fix line each scaled to their own length."""
    if state in MAIN:
        return MAIN.index(state) / (len(MAIN) - 1)
    if state in FIX:
        return FIX.index(state) / (len(FIX) - 1)
    return {"PARKED": None, "REJECTED": 1.0, "PRUNED": 1.0}[state]


def validate(e, existing):
    for k in ("item", "kind", "state", "evidence"):
        assert e.get(k), f"missing {k}"
    assert e["state"] in STATES, e["state"]
    assert e["kind"] in KINDS, e["kind"]
    if e.get("level"):
        assert e["level"] in LEVELS, e["level"]
    e.setdefault("date", denver_today())
    assert e["date"] <= denver_today(), f"date {e['date']} is after today in Denver"
    known = {x["item"] for x in existing}
    if e["item"] not in known:
        assert e.get("title"), "the first move of an item needs a title"
    ids = {json.loads(l)["id"] for l in DECISIONS.open()} if DECISIONS.exists() else set()
    for r in e.get("decisions", []):
        assert r in ids, f"decision {r} is not in the decision log"
    if "mechanism" in e:
        assert isinstance(e["mechanism"], list), "mechanism is a list of mechanisms.yaml ids"
        mids = mechanism_ids()
        for m in e["mechanism"]:
            assert m in mids, f"mechanism {m} is not in mechanisms.yaml"
    if "audit" in e:
        assert isinstance(e["audit"], str) and e["audit"], "audit is a path"
    if "run" in e:
        try:
            run_kind(e["run"])
        except ValueError as err:
            raise AssertionError(str(err))
    if "rung_hold" in e:
        assert isinstance(e["rung_hold"], str) and e["rung_hold"].strip(), "rung_hold is a non-empty reason"
    prob = audit_problem(e, existing)
    assert prob is None, prob
    return e


def mechanism_ids():
    import yaml
    return {m["id"] for m in yaml.safe_load((HERE / "mechanisms.yaml").open())["mechanisms"]}


def current(events):
    cur = {}
    for e in events:
        c = cur.setdefault(e["item"], {"item": e["item"], "moves": 0})
        c.update({k: v for k, v in e.items() if k in ("title", "kind", "level") and v})
        if "mechanism" in e:
            c["mechanism"] = e["mechanism"]
        if "run" in e:
            c["run"] = e["run"]
        c.update(state=e["state"], date=e["date"], evidence=e["evidence"], note=e.get("note", ""))
        c["moves"] += 1
        c.setdefault("first", e["date"])
    return cur


def export():
    ev = load()
    cur = current(ev)
    dec = {d["id"]: d for d in (json.loads(l) for l in DECISIONS.open())} if DECISIONS.exists() else {}
    items = []
    for c in cur.values():
        items.append({**c, "progress": rank(c["state"]), "terminal": c["state"] in TERMINAL,
                      "track": "fix" if c["state"] in ("FIX", "STAGED", "APPLIED") else "main"})
    moves = [{"item": e["item"], "date": e["date"], "state": e["state"], "progress": rank(e["state"]),
              "level": e.get("level") or cur[e["item"]].get("level", ""), "decisions": ",".join(e.get("decisions", [])),
              "note": e.get("note", ""), "reconstructed": bool(e.get("reconstructed"))} for e in ev]
    links = [{"item": e["item"], "decision": r, "date": dec[r]["date"], "subject": dec[r]["subject"],
              "decided_by": dec[r]["decided_by"]} for e in ev for r in e.get("decisions", []) if r in dec]
    out = {"generated": denver_today(), "items": items, "moves": moves, "decision_links": links,
           "states_main": MAIN, "states_fix": FIX}
    EXPORT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    return EXPORT


def main():
    a = sys.argv[1:]
    if a and a[0] == "--add":
        ev = load()
        try:
            e = validate(json.loads(a[1]), ev)
        except AssertionError as err:
            sys.exit(f"items.py: refused: {err}")
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a") as f:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
        print(f"{e['item']} -> {e['state']}")
    elif a and a[0] == "--export":
        print(export())
    else:
        for c in sorted(current(load()).values(), key=lambda c: (c["state"] in TERMINAL, -(rank(c["state"]) or 0))):
            print(f"{c['item']:24} {c['state']:12} {c.get('level',''):10} {c['date']}  {c.get('title','')}")


if __name__ == "__main__":
    main()
