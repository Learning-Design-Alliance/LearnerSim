#!/usr/bin/env python3
"""The data steward's helper: validate, positivity, floor and score, on data that never leaves your machine.

A steward holds data the maintainers cannot read. You put it in the shape of steward/schema.json, run these steps,
and send back only the aggregates file `score` writes (steward/README.md). Nothing here sends anything anywhere.

    python3 steward/run.py synth   --out my-test.json                 # a synthetic file in the shape, to rehearse on
    python3 steward/run.py validate DATA.json                         # the schema, plus what a schema cannot see
    python3 steward/run.py positivity DATA.json --verdicts V.json     # the counts each registered question needs
    python3 steward/run.py floor DATA.json --verdicts V.json          # plant the registered effect; is it found?
    python3 steward/run.py score DATA.json --verdicts V.json --out aggregates.json

validate checks the file against schema.json and then reads what parses but may not mean what it says: sentinel
strings standing in for a value (REMOVED, REDACTED, N/A, -999, ...), times that cannot be right (outside the
collection window, in the future, attempt numbers out of time order), outcomes outside the scale, ids that point at
nothing, duplicate ids, and nulls with no reason in the dictionary. Errors exit 1; warnings are printed.

The verdicts file (steward/verdicts.example.json) is written by the maintainers before you run anything: the
positivity counts and their minimums, each statistic with the model's predicted band and the verdict string for each
outcome, the floor's planted size, the seed and the smallest cell that may be reported. `positivity` reports the
counts; a count below its minimum makes the questions that need it UNANSWERABLE. `floor` destroys any real effect by
reassigning the arms at random across the assigned units, plants the registered effect in that copy, and requires the
statistic to find it with the planted sign; it also reports the same copy with nothing planted, which should sit near
zero. `score` computes each statistic on the real data, compares it (signed) with the predicted band and writes the
aggregates: value, interval, n, number of units, seed and verdict per statistic, and the hashes of the input, the
verdicts file and this script. A statistic resting on fewer units than `min_cell` is suppressed, not reported.

Statistics in version 1: `arm_difference` (treatment minus control in mean outcome, computed from unit means over the
unit assignment was made to, interval by bootstrap over those units, p by permuting the arms across those units) and
`mean_outcome` (mean outcome, learner means, interval by bootstrap over groups). Outcomes are read as outcome / max.
Standard library only (Python 3.9 or later).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import statistics
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = HERE / "schema.json"
SENTINEL = re.compile(r"^\s*(removed.*|redacted.*|n/?a|null|none|nan|missing|unknown|placeholder|tbd|-9+|-1)\s*$", re.I)
B = 1000  # bootstrap and permutation draws


# ---------- a small JSON-schema reader (the subset schema.json uses) ----------

def _type_ok(v, t) -> bool:
    ts = t if isinstance(t, list) else [t]
    m = {"object": dict, "array": list, "string": str, "boolean": bool, "null": type(None)}
    for x in ts:
        if x == "number" and isinstance(v, (int, float)) and not isinstance(v, bool):
            return True
        if x == "integer" and isinstance(v, int) and not isinstance(v, bool):
            return True
        if x in m and isinstance(v, m[x]):
            return True
    return False


def _date_ok(v, fmt) -> bool:
    try:
        if fmt == "date":
            date.fromisoformat(v)
        else:
            datetime.fromisoformat(v.replace("Z", "+00:00"))
        return True
    except (TypeError, ValueError):
        return False


def schema_errors(v, s, path="$", out=None, cap=50) -> list:
    out = [] if out is None else out
    if len(out) >= cap:
        return out
    if "const" in s and v != s["const"]:
        out.append(f"{path}: must be {s['const']!r}")
    if "type" in s and not _type_ok(v, s["type"]):
        out.append(f"{path}: expected {s['type']}, got {type(v).__name__}")
        return out
    if "enum" in s and v not in s["enum"]:
        out.append(f"{path}: {v!r} is not one of {s['enum']}")
    if "minimum" in s and isinstance(v, (int, float)) and v < s["minimum"]:
        out.append(f"{path}: {v} is below {s['minimum']}")
    if s.get("format") in ("date", "date-time") and isinstance(v, str) and not _date_ok(v, s["format"]):
        out.append(f"{path}: {v!r} is not an ISO {s['format']}")
    if isinstance(v, dict):
        for k in s.get("required", []):
            if k not in v:
                out.append(f"{path}: missing {k}")
        for k, sub in (s.get("properties") or {}).items():
            if k in v:
                schema_errors(v[k], sub, f"{path}.{k}", out, cap)
    if isinstance(v, list) and "items" in s:
        for i, x in enumerate(v):
            schema_errors(x, s["items"], f"{path}[{i}]", out, cap)
            if len(out) >= cap:
                break
    return out


# ---------- reading ----------

def load(p) -> dict:
    return json.loads(Path(p).read_text(encoding="utf-8"))


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def norm(d) -> float:
    return float(d["dataset"]["outcome_grading"].get("max") or 1)


def validate(d) -> tuple[list, list]:
    errors = schema_errors(d, load(SCHEMA))
    if errors:
        return errors, []
    warn = []
    dic = d["dataset"]["dictionary"]
    L = {x["learner_id"] for x in d["learners"]}
    I = {x["item_id"] for x in d["items"]}
    if len(L) != len(d["learners"]):
        errors.append("learners: duplicate learner_id")
    if len(I) != len(d["items"]):
        errors.append("items: duplicate item_id")
    lo = datetime.combine(date.fromisoformat(d["dataset"]["collected"]["from"]), datetime.min.time(), timezone.utc)
    hi = datetime.combine(date.fromisoformat(d["dataset"]["collected"]["to"]), datetime.max.time(), timezone.utc)
    now = datetime.now(timezone.utc)
    mx = norm(d)
    nulls, sentinels = defaultdict(int), defaultdict(int)
    seq = defaultdict(list)
    sch = load(SCHEMA)["properties"]
    allowed = {(part, k): set(p.get("enum") or []) for part in ("learners", "items", "responses")
               for k, p in sch[part]["items"]["properties"].items()}  # a value the schema names is never a sentinel
    for part in ("learners", "items", "responses"):
        for r in d[part]:
            for k, v in r.items():
                if v is None:
                    nulls[f"{part}.{k}"] += 1
                elif isinstance(v, str) and SENTINEL.match(v) and v not in allowed.get((part, k), ()):
                    sentinels[f"{part}.{k}"] += 1
    for i, r in enumerate(d["responses"]):
        if r["learner_id"] not in L:
            errors.append(f"responses[{i}]: unknown learner {r['learner_id']!r}")
        if r["item_id"] not in I:
            errors.append(f"responses[{i}]: unknown item {r['item_id']!r}")
        t = ts(r["time"])
        if t is not None:
            t = t if t.tzinfo else t.replace(tzinfo=timezone.utc)
            if t > now:
                errors.append(f"responses[{i}]: time {r['time']} is in the future")
            elif not lo <= t <= hi:
                warn.append(f"responses[{i}]: time {r['time']} is outside the collection window")
            seq[(r["learner_id"], r["item_id"])].append((t, r["attempt"]))
        o = r["outcome"]
        if o is not None and not 0 <= o <= mx:
            errors.append(f"responses[{i}]: outcome {o} is outside 0..{mx:g}")
        if r.get("duration_s") is not None and r["duration_s"] < 0:
            errors.append(f"responses[{i}]: negative duration")
        if len(errors) > 50:
            break
    disorder = sum(1 for v in seq.values() if [a for _, a in sorted(v)] != sorted(a for _, a in v))
    if disorder:
        warn.append(f"{disorder} learner-item sequence(s) whose attempt numbers are out of time order")
    for f, n in sorted(sentinels.items()):
        errors.append(f"{f}: {n} value(s) look like a sentinel standing in for a value; use null and give the reason "
                      f"in dataset.dictionary")
    for f, n in sorted(nulls.items()):
        if f not in dic and f.split(".", 1)[1] not in dic:
            warn.append(f"{f}: {n} null(s) with no reason in dataset.dictionary")
    c = d["conditions"]
    if c["assigned"]:
        units = {a["unit_id"] for a in c["arms"]}
        if c["unit"] == "learner" and not units <= L:
            errors.append("conditions: an assigned unit_id is not a learner_id")
        if c["unit"] == "group" and not units <= {x["group_id"] for x in d["learners"]}:
            errors.append("conditions: an assigned unit_id is not a group_id")
    if d["dataset"]["outcome_grading"].get("reliability") is None:
        warn.append("outcome reliability not given: the verdict will be read without its ceiling unless it is bounded")
    return errors, warn


# ---------- statistics ----------

def first_attempts(d) -> list:
    return [r for r in d["responses"] if r["attempt"] == 1 and r["outcome"] is not None]


def learner_means(d, responses) -> dict:
    mx, acc = norm(d), defaultdict(list)
    for r in responses:
        acc[r["learner_id"]].append(r["outcome"] / mx)
    return {k: statistics.fmean(v) for k, v in acc.items()}


def unit_of(d) -> dict:
    """learner_id -> the unit conditions were assigned to."""
    u = d["conditions"]["unit"]
    return {x["learner_id"]: (x["group_id"] if u == "group" else x["learner_id"]) for x in d["learners"]}


def arm_units(d) -> dict:
    return {a["unit_id"]: a["arm"] for a in d["conditions"]["arms"]}


def arm_difference(d, spec, rng, arms=None, lm=None):
    lm = lm if lm is not None else learner_means(d, first_attempts(d))
    unit, arms = unit_of(d), arms or arm_units(d)
    um = defaultdict(list)
    for l, m in lm.items():
        if unit.get(l) in arms:
            um[unit[l]].append(m)
    um = {k: statistics.fmean(v) for k, v in um.items()}
    T = [m for k, m in um.items() if arms[k] == spec["treatment"]]
    C = [m for k, m in um.items() if arms[k] == spec["control"]]
    if len(T) < 2 or len(C) < 2:
        return {"value": None, "n": len(lm), "n_units": len(T) + len(C), "why": "fewer than two units in an arm"}
    val = statistics.fmean(T) - statistics.fmean(C)
    boots = sorted(statistics.fmean(rng.choices(T, k=len(T))) - statistics.fmean(rng.choices(C, k=len(C)))
                   for _ in range(B))
    pool, nt, extreme = T + C, len(T), 0
    for _ in range(B):
        rng.shuffle(pool)
        extreme += abs(statistics.fmean(pool[:nt]) - statistics.fmean(pool[nt:])) >= abs(val) - 1e-12
    return {"value": val, "interval": [boots[int(.025 * B)], boots[int(.975 * B) - 1]],
            "interval_type": "95% bootstrap over assigned units", "p_permutation": (extreme + 1) / (B + 1),
            "n": sum(1 for l in lm if unit.get(l) in arms), "n_units": len(T) + len(C)}


def mean_outcome(d, spec, rng, **_):
    lm = learner_means(d, first_attempts(d))
    grp = defaultdict(list)
    for x in d["learners"]:
        if x["learner_id"] in lm:
            grp[x["group_id"] or x["learner_id"]].append(lm[x["learner_id"]])
    gs = list(grp.values())
    if not gs:
        return {"value": None, "n": 0, "n_units": 0, "why": "no outcomes"}
    val = statistics.fmean(lm.values())
    boots = sorted(statistics.fmean([m for g in rng.choices(gs, k=len(gs)) for m in g]) for _ in range(B))
    return {"value": val, "interval": [boots[int(.025 * B)], boots[int(.975 * B) - 1]],
            "interval_type": "95% bootstrap over groups", "n": len(lm), "n_units": len(gs)}


STATS = {"arm_difference": arm_difference, "mean_outcome": mean_outcome}


def verdict(spec, res) -> str:
    v, band, vs = res.get("value"), spec.get("predicted"), spec.get("verdicts") or {}
    if v is None:
        return vs.get("unanswerable", "UNANSWERABLE")
    if not band:
        return "REPORTED (no predicted band)"
    if v < band["lo"]:
        return vs.get("below", "BELOW the predicted band")
    if v > band["hi"]:
        return vs.get("above", "ABOVE the predicted band")
    return vs.get("inside", "INSIDE the predicted band")


# ---------- steps ----------

def positivity(d, V) -> list:
    out = []
    for q in V.get("positivity", []):
        if q["kind"] == "units_per_arm":
            c = defaultdict(int)
            for a in d["conditions"]["arms"]:
                c[a["arm"]] += 1
            n = min(c.values()) if c else 0
            detail = dict(c)
        elif q["kind"] == "dependent_before_prerequisite":
            skills = {i["item_id"]: set(i["skills"]) for i in d["items"]}
            first = {}
            for r in sorted(d["responses"], key=lambda r: r["time"] or ""):
                for s in skills.get(r["item_id"], ()):
                    first.setdefault((r["learner_id"], s), r["time"])
            ls = {l for l, _ in first}
            n = sum(1 for l in ls if (l, q["dependent"]) in first and
                    ((l, q["prerequisite"]) not in first or first[(l, q["dependent"])] < first[(l, q["prerequisite"])]))
            detail = {"learners": len(ls)}
        else:
            raise SystemExit(f"positivity kind {q['kind']!r} is not in this version of run.py")
        out.append({"id": q["id"], "count": n, "min": q["min"], "detail": detail,
                    "status": "ok" if n >= q["min"] else "UNANSWERABLE"})
    return out


def floor(d, V) -> list:
    rng = random.Random(V["seed"])
    out = []
    for spec in V["statistics"]:
        fl = spec.get("floor")
        if not fl or spec["kind"] != "arm_difference":
            continue
        units = sorted(arm_units(d))
        labels = [a for _, a in sorted(arm_units(d).items())]
        rng.shuffle(labels)  # reassigned at random over the assigned units: any real effect is gone
        arms = dict(zip(units, labels))
        null = arm_difference(d, spec, random.Random(V["seed"] + 1), arms=arms)
        mx, unit, plant = norm(d), unit_of(d), fl["plant"]
        lm = learner_means(d, first_attempts(d))
        planted = {l: (min(1.0, m + plant) if arms.get(unit.get(l)) == spec["treatment"] else m) for l, m in lm.items()}
        got = arm_difference(d, spec, random.Random(V["seed"] + 2), arms=arms, lm=planted)
        lo_ = (got.get("interval") or [None])[0]
        found = got["value"] is not None and (lo_ > 0 if plant > 0 else got["interval"][1] < 0)
        out.append({"id": spec["id"], "planted": plant, "recovered": got["value"], "interval": got.get("interval"),
                    "null_copy": null["value"], "status": "FLOOR PASS" if found else "FLOOR FAIL"})
    return out


def sha(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def score(d, V, data_path, verdicts_path) -> dict:
    rng = random.Random(V["seed"])
    stats = []
    for spec in V["statistics"]:
        res = STATS[spec["kind"]](d, spec, rng)
        rec = {"id": spec["id"], "kind": spec["kind"], "seed": V["seed"], **res}
        if res.get("n_units", 0) < V.get("min_cell", 10):
            rec = {"id": spec["id"], "kind": spec["kind"], "suppressed": f"fewer than {V.get('min_cell', 10)} units",
                   "n_units": res.get("n_units", 0)}
        else:
            rec["verdict"] = verdict(spec, res)
        stats.append(rec)
    return {"format": "steward-aggregates-v1", "verdicts_id": V["id"], "dataset": d["dataset"]["name"],
            "run": {"input_sha256": sha(data_path), "verdicts_sha256": sha(verdicts_path), "run_py_sha256": sha(__file__),
                    "python": sys.version.split()[0], "at": datetime.now(timezone.utc).isoformat(timespec="seconds")},
            "positivity": positivity(d, V), "floor": floor(d, V), "statistics": stats}


def synth(seed=7, groups=16, per_group=8, items=8) -> dict:
    """A synthetic file in the shape: two skills, a prerequisite order, two arms assigned by group, a small effect."""
    rng = random.Random(seed)
    learners, responses, arms = [], [], []
    t0 = datetime(2026, 9, 7, 9, 0, tzinfo=timezone.utc)
    its = [{"item_id": f"i{j:02d}", "skills": ["S1" if j < items // 2 else "S2"], "format": "multiple-choice",
            "options": 4} for j in range(items)]
    for g in range(groups):
        arm = "T" if g % 2 else "C"
        arms.append({"unit_id": f"g{g}", "arm": arm, "assigned_at": t0.isoformat()})
        for k in range(per_group):
            lid = f"g{g}l{k}"
            ability = rng.gauss(0, 1)
            learners.append({"learner_id": lid, "age": None if k == 0 else round(9 + rng.random(), 1), "grade": "4",
                             "setting": "school", "country": "ZZ", "group_id": f"g{g}"})
            for j, it in enumerate(its):
                p = 1 / (1 + 2.718281828 ** -(ability + (0.4 if arm == "T" else 0) - 0.2 * (j % 6)))
                t = t0 + timedelta(days=j * 3 + (2 if rng.random() < .1 else 0), minutes=rng.randrange(300))
                responses.append({"learner_id": lid, "item_id": it["item_id"], "time": t.isoformat(),
                                  "duration_s": round(rng.uniform(10, 90), 1), "outcome": int(rng.random() < p),
                                  "attempt": 1, "help": "none", "occasion": None})
    return {"format": "steward-data-v1",
            "dataset": {"name": "SYNTHETIC example (steward/run.py synth)", "description": "Synthetic. No learner is real.",
                        "licence": "MIT (synthetic, part of LearnerSim)", "consent_basis": "not applicable: synthetic",
                        "ai_processing_allowed": True, "collected": {"from": "2026-09-01", "to": "2026-12-20"},
                        "outcome_grading": {"graded_by": "rule", "scale": "binary", "max": 1, "reliability": None,
                                            "model_coder": None},
                        "dictionary": {"learners.age": "not recorded for the first learner of each group (synthetic gap)",
                                       "responses.occasion": "no sittings: practice items",
                                       "outcome_grading.reliability": "not estimated (synthetic)"}},
            "learners": learners, "items": its, "responses": responses,
            "conditions": {"assigned": True, "unit": "group", "method": "alternating (synthetic)", "arms": arms}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("step", choices=["synth", "validate", "positivity", "floor", "score"])
    ap.add_argument("data", nargs="?")
    ap.add_argument("--verdicts")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.step == "synth":
        Path(a.out or "synthetic.json").write_text(json.dumps(synth(), indent=1) + "\n")
        print(f"wrote {a.out or 'synthetic.json'}")
        return 0
    if not a.data:
        ap.error("give the data file")
    d = load(a.data)
    errors, warn = validate(d)
    for w in warn:
        print(f"WARNING {w}")
    for e in errors:
        print(f"ERROR {e}")
    if a.step == "validate" or errors:
        print(f"validate: {len(errors)} error(s), {len(warn)} warning(s)")
        return 1 if errors else 0
    if not a.verdicts:
        ap.error(f"{a.step} needs --verdicts")
    V = load(a.verdicts)
    if a.step == "positivity":
        res = positivity(d, V)
    elif a.step == "floor":
        res = floor(d, V)
    else:
        res = score(d, V, a.data, a.verdicts)
        if a.out:
            Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
            print(f"wrote {a.out} (aggregates only; send this file, never the data)")
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
