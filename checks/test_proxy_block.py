"""The target registry's `proxy:` block (L10) and KPbT_strong's production against it (L9).

    python3 checks/test_proxy_block.py

L10: target_registry.proxy_problems() allows a `proxy:` block only when every field is filled. It refuses a missing
field, `unspecified` in any spelling, a TODO/TBD/FIXME placeholder, a field outside the schema, a why_closest that is
not a mapping, and a date that is unreadable or in the future; a complete block passes, carries harness.statistic at
T3 (missing()), and proxy_keys() extends a retired key's block to the key it was restated as.

L9: the registry's KPb_strong block is complete, and its `production` field is what the code does. Every name it cites
exists; the run reads kp_term_end on the KP_TERM_END days and pools with kp_term_pooled; and, on a built world
(N_LEARNERS 300, seed 0, one term), KPbT_strong / KPbT_weak_e / KPbT_weak_n's per-term values equal an independent
computation from the KP-b answer kinds: the diagonal of D = U'U / n is each model's share averaged over learners, so
expert (or intuitive) share among learners whose class teacher knows the component's misconception (on) or does not
(off), averaged over components. The read leaves the world untouched. Prints pass or fail only: no statistic of a
built world is printed. That no other key moves is the fast tier's IDENTITY.
"""
import copy
import datetime as dt
import inspect
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=300")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import patterns as P  # noqa: E402
import target_registry as R  # noqa: E402
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


# ---- L10: the schema check -------------------------------------------------------------------------------------

FULL = {"construct": "c", "stands_in_for": "s", "production": "p", "transport": "t", "wanted": "w",
        "why_closest": {"searched": "where", "date": "2026-12-01", "by": "agent: reader"}}


def with_(change, path=()):
    b = copy.deepcopy(FULL)
    tgt = b
    for p in path:
        tgt = tgt[p]
    change(tgt)
    return {"key": "X", "proxy": b}


check("no block: no problem", R.proxy_problems({"key": "X"}) == [])
check("a complete block passes", R.proxy_problems({"key": "X", "proxy": FULL}) == [])
for f in R.PROXY_FIELDS:
    check(f"missing {f} refused", R.proxy_problems(with_(lambda b, f=f: b.pop(f))) != [])
for f in ("construct", "production"):
    for bad in ("unspecified", "unspecified: not searched", "Unspecified (later)", "TODO: the search", "see tbd", ""):
        check(f"{f} = {bad!r} refused", R.proxy_problems(with_(lambda b, f=f, bad=bad: b.__setitem__(f, bad))) != [])
for f in ("searched", "by"):
    check(f"why_closest.{f} unspecified refused",
          R.proxy_problems(with_(lambda b, f=f: b.__setitem__(f, "unspecified"), ("why_closest",))) != [])
    check(f"why_closest.{f} missing refused",
          R.proxy_problems(with_(lambda b, f=f: b.pop(f), ("why_closest",))) != [])
check("why_closest.date TODO refused",
      R.proxy_problems(with_(lambda b: b.__setitem__("date", "TODO"), ("why_closest",))) != [])
check("why_closest.date unreadable refused",
      R.proxy_problems(with_(lambda b: b.__setitem__("date", "early December"), ("why_closest",))) != [])
future = (dt.date.today() + dt.timedelta(days=40)).isoformat()
check("why_closest.date in the future refused",
      R.proxy_problems(with_(lambda b: b.__setitem__("date", future), ("why_closest",))) != [])
check("why_closest.date as a YAML date passes",
      R.proxy_problems(with_(lambda b: b.__setitem__("date", dt.date(2026, 12, 1)), ("why_closest",))) == [])
check("why_closest as a string refused", R.proxy_problems(with_(lambda b: b.__setitem__("why_closest", "x"))) != [])
check("a field outside the schema refused", R.proxy_problems(with_(lambda b: b.__setitem__("weight", "x"))) != [])
check("a why_closest field outside the schema refused",
      R.proxy_problems(with_(lambda b: b.__setitem__("query", "x"), ("why_closest",))) != [])
check("a block that is not a mapping refused", R.proxy_problems({"key": "X", "proxy": "yes"}) != [])
base = {"key": "X", "harness": {"statistic": "unspecified", "function": "f", "mismatches": "unspecified"}}
check("without a proxy, harness.statistic is missing", "harness.statistic" in R.missing(base))
check("a complete proxy's production carries harness.statistic (T3)",
      "harness.statistic" not in R.missing({**base, "proxy": FULL}))
check("an incomplete proxy carries nothing",
      "harness.statistic" in R.missing({**base, "proxy": {**FULL, "production": "TODO"}}))
check("a proxy does not excuse the mismatch comparison", "harness.mismatches" in R.missing({**base, "proxy": FULL}))

# ---- L9: the registry's KPb_strong block against the code --------------------------------------------------------

reg = R.load()
ents = R.entries(reg)
e = ents.get("KPb_strong", {})
check("KPb_strong carries a complete proxy block", "proxy" in e and R.proxy_problems(e) == [])
pk = R.proxy_keys(reg)
check("the block covers KPbT_strong, the key KPb_strong was restated as", pk.get("KPbT_strong") == "KPb_strong")
check("the registry check raises nothing on any proxy block",
      not [p for p in R.check(reg) if ": proxy" in p])
prod = (e.get("proxy") or {}).get("production", "")
names = {"patterns.kp_term_end": P.kp_term_end, "patterns.kp_term_pooled": P.kp_term_pooled,
         "patterns.KP_TERM_END": P.KP_TERM_END, "patterns.kp_end": P.kp_end, "patterns.density": P.density,
         "world.weekly_teaching": W.weekly_teaching, "world.answer_kind": W.answer_kind,
         "TEACHER_KNOWS": W.TEACHER_KNOWS, "world.teacher_knows": "teacher_knows" in W.World.__dataclass_fields__}
check("every code name the production field cites is cited and exists",
      all(n in prod and v is not None and v is not False for n, v in names.items()))
check("the production field names the three restated keys", all(k in prod for k in ("KPbT_strong", "KPbT_weak_e",
                                                                                  "KPbT_weak_n")))
src = inspect.getsource(P)
check("the run reads kp_term_end on the KP_TERM_END days and pools with kp_term_pooled",
      "if day in KP_TERM_END:" in src and "kp_term.append(kp_term_end(w, KP_TERM_END[day]))" in src
      and "r.update(kp_term_pooled(kp_term))" in src)
check("each term-end day is the last day of its curriculum position's block",
      all(day == (q + 1) * W.DAYS_PER_COMP for day, q in P.KP_TERM_END.items()))
check("the read's instrument is KP-b's FCI force-motion format", P.instrument("KP-b") is P.RSP.FCI_FM)

# synthetic parts; the key names come from TERM_KEYS, so no held-out name sits beside a number (check_sealed_values)
TERM_KEYS = ("KPb_strong", "KPb_weak_e", "KPb_weak_n")
parts = [{**dict(zip(TERM_KEYS, (0.2, 0.4, 0.6))), "n": 1},
         {**dict(zip(TERM_KEYS, (0.5, 0.1, 0.3))), "n": 3}]
pooled = P.kp_term_pooled(parts)
check("kp_term_pooled is the component-weighted mean, renamed KPbT_",
      set(pooled) == {k.replace("KPb_", "KPbT_") for k in TERM_KEYS}
      and all(np.isclose(pooled[k.replace("KPb_", "KPbT_")], (parts[0][k] + 3 * parts[1][k]) / 4) for k in TERM_KEYS))
check("kp_term_pooled is NaN when no term has a usable component",
      all(np.isnan(v) for v in P.kp_term_pooled([{**parts[0], "n": 0}]).values()))

# a built world, read at its first term end
day, q = min(P.KP_TERM_END.items())
w = W.build(0)
for _ in range(day):
    W.school_day(w)
snap = {k: np.copy(v) for k, v in vars(w).items() if isinstance(v, np.ndarray)}
state = w.rng.bit_generator.state
kpb = P.instrument("KP-b")
seen = []
orig = P.kinds_on


def spy(b, idx, k, items, inst=None):
    out = orig(b, idx, k, items, inst)
    if inst is kpb and np.array_equal(np.asarray(items), P.trap_items(b, k)[:5]):
        seen.append((k, out, np.copy(b.teacher_knows[b.cls, k])))
    return out


P.kinds_on = spy
try:
    got = P.kp_term_end(w, q)
finally:
    P.kinds_on = orig
check("the term read uses at least one component, and only those at its curriculum position",
      got["n"] >= 1 and len(seen) == got["n"] and all(k % W.PER_DOMAIN == q for k, _, _ in seen))
check("the condition is the class teacher's knowledge of that component's misconception",
      all(np.array_equal(kn, w.teacher_knows[w.cls, k]) for k, _, kn in seen))
check("both conditions hold learners in each component read", all(kn.any() and (~kn).any() for _, _, kn in seen))
EXPERT, NAIVE = 0, 1  # answer kinds (world.answer_kind)
# (condition on, kind) for each term key, in TERM_KEYS order: on-expert, off-expert, off-naive
SIDES = ((True, EXPERT), (False, EXPERT), (False, NAIVE))
ind = {k: np.mean([(f[kn if on else ~kn] == kind).mean() for _, f, kn in seen]) for k, (on, kind) in zip(TERM_KEYS, SIDES)}
check("per-term KPb_strong / weak_e / weak_n equal the independent model shares (on: expert; off: expert, naive)",
      all(np.isclose(got[k], ind[k], rtol=1e-12, atol=1e-15) for k in ind))
check("the read writes nothing to the world (arrays and main stream unchanged)",
      all(np.array_equal(snap[k], getattr(w, k)) for k in snap) and w.rng.bit_generator.state == state)

n_fail = sum(not ok for _, ok in RESULTS)
print(f"{len(RESULTS) - n_fail} passed, {n_fail} failed")
sys.exit(1 if n_fail else 0)
