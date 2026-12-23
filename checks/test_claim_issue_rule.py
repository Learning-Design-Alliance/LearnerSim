#!/usr/bin/env python3
"""The claim readers' issue rule "new-answer", an option off by default (model/claim_reader.py: ISSUE_RULE,
refuse_unanswered, read_claims(issue_rule=..., held=...)): a claim withheld at a read is not issued again until the
learner answers on that component.

    python3 checks/test_claim_issue_rule.py       # exit 1 if any test fails

Histories: Hypothesis draws up to 3 learners x 2 components, each read on up to 12 days, with 0 to 2 new answers before
each read and the reader's decision (issue, withhold, send to review), the cells in any order. Tests:

  OFF       the option is off by default, and read_claims is then the code before the option (read from git history), key
            for key and bit for bit, under both readers
  RULE      a claim is issued exactly when the reader issues it and no earlier read at the same number of answers
            withheld it. The reference is that sentence over all pairs of reads, with no flag and no order of passage
  SUBSET    the claims issued are among the reader's own, and refused marks exactly the cells changed
  ANSWER    between a withheld read and the next issued claim on the same learner and component there is a new answer
  SPLIT     reads passed in several calls, held handed on, give what one call gives; the held passed in is not changed
  ORDER     the order the cells come in changes nothing
  READER    in read_claims, under both readers, the rule changes only issue and unresolved: mass, lo and hi are bit for
            bit the reader's own
  DRIFT     on E3's own posterior (estimator.posterior), a learner below the prior mean gains a claim from fading
            evidence alone; the rule refuses it, and a new answer clears the way
  GUARDS    an unknown rule, held without the rule, two reads of one cell on a day, a day that goes back and a count of
            answers that falls all raise ValueError
  FAULTS    each fault planted in the code is caught by the test named beside it
  REACH     the drawn histories reach the cases the rule is about
"""
from __future__ import annotations

import importlib.util
import inspect
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))
import claim_reader as CR  # noqa: E402
import estimator as E  # noqa: E402
from test_claim_reader import world  # noqa: E402

SET = dict(max_examples=400, deadline=None, derandomize=True, database=None, report_multiple_bugs=False)
ISSUE, WITHHOLD, REVIEW = 0, 1, 2
read = st.tuples(st.integers(1, 3), st.sampled_from([0, 0, 0, 1, 2]), st.sampled_from([ISSUE, ISSUE, WITHHOLD, REVIEW]))
histories = st.tuples(st.lists(st.tuples(st.integers(0, 2), st.integers(0, 1), st.lists(read, min_size=1, max_size=12)),
                               min_size=1, max_size=4, unique_by=lambda c: c[:2]), st.randoms(use_true_random=False))


def table(case):
    """(issue, unresolved, l, day, k, n) per read, the rows shuffled."""
    hist, rnd = case
    rows = []
    for l, k, reads in hist:
        d = n = 0
        for step, new, what in reads:
            d, n = d + step, n + new
            rows.append((what == ISSUE, what == REVIEW, l, d, k, n))
    rnd.shuffle(rows)
    a = np.array(rows, np.int64)
    return a[:, 0].astype(bool), a[:, 1].astype(bool), a[:, 2], a[:, 3], a[:, 4], a[:, 5].astype(float)


def earlier_withheld(t):
    """Per read: an earlier read of the same learner and component, at the same number of answers, withheld the claim."""
    issue, unres, l, day, k, n = t
    return np.array([any(l[j] == l[i] and k[j] == k[i] and n[j] == n[i] and day[j] < day[i]
                         and not issue[j] and not unres[j] for j in range(len(l))) for i in range(len(l))])


def prop(f):
    return settings(**SET)(given(case=histories)(f))


@prop
def test_rule(case):
    t = table(case)
    issue, unres, _, _ = CR.refuse_unanswered(*t)
    stop = earlier_withheld(t)
    assert np.array_equal(issue, t[0] & ~stop) and np.array_equal(unres, t[1] & ~stop)


@prop
def test_subset(case):
    t = table(case)
    keep = [x.copy() for x in t]
    issue, unres, refused, _ = CR.refuse_unanswered(*t)
    assert not (issue & ~t[0]).any() and not (unres & ~t[1]).any()
    assert np.array_equal(refused, (issue != t[0]) | (unres != t[1]))
    assert all(np.array_equal(a, b) for a, b in zip(t, keep)), "an input array was changed"


@prop
def test_answer(case):
    t = table(case)
    issue, unres, _, _ = CR.refuse_unanswered(*t)
    _, _, l, day, k, n = t
    for i in np.flatnonzero(issue):
        for j in np.flatnonzero((l == l[i]) & (k == k[i]) & (day < day[i]) & ~issue & ~unres):
            assert n[i] > n[j], "a claim follows a withheld read with no new answer"


@prop
def test_split(case):
    t = table(case)
    whole = CR.refuse_unanswered(*t)
    issue, unres, refused, held = t[0].copy(), t[1].copy(), np.zeros(len(t[0]), bool), None
    for d in np.unique(t[3]):
        m, was = t[3] == d, None if held is None else dict(held)
        passed = held
        issue[m], unres[m], refused[m], held = CR.refuse_unanswered(*(x[m] for x in t), held=passed)
        assert passed == was, "the held passed in was changed"
    assert all(np.array_equal(a, b) for a, b in zip(whole[:3], (issue, unres, refused))) and whole[3] == held


@prop
def test_order(case):
    t = table(case)
    o = np.lexsort((t[4], t[2], t[3]))
    a, b = CR.refuse_unanswered(*t), CR.refuse_unanswered(*(x[o] for x in t))
    assert all(np.array_equal(x[o], y) for x, y in zip(a[:3], b[:3])) and a[3] == b[3]


# ---------------------------------------------------------------- read_claims
def before():
    """claim_reader.py before the option (the parent of the commit that added ISSUE_RULE; HEAD while uncommitted)."""
    add = subprocess.check_output(["git", "log", "-S", "ISSUE_RULE = ", "--format=%H", "--", "model/claim_reader.py"],
                                  cwd=ROOT, text=True).split()
    src = subprocess.check_output(["git", "show", (f"{add[-1]}~1" if add else "HEAD") + ":model/claim_reader.py"],
                                  cwd=ROOT, text=True)
    assert "ISSUE_RULE" not in src, "the code before the option holds it"
    mod = importlib.util.module_from_spec(importlib.util.spec_from_loader("claim_reader_before", loader=None))
    sys.modules["claim_reader_before"] = mod
    exec(compile(src, "<claim_reader before the option>", "exec"), mod.__dict__)
    return mod


def same(a, b):
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[x], b[x]) for x in a)
    if isinstance(a, np.ndarray):
        return a.dtype == b.dtype and a.tobytes() == b.tobytes()
    return a == b


def few(cells, n=2):
    """The first n learners' cells: LAPSE-RLC's intervals take 16 s on the whole cohort."""
    m = cells["l"] < n
    return {x: v[m] for x, v in cells.items()}


def growing(cells):
    """The constructed cohort's cells with each learner's answers on a component never falling from day to day."""
    cells = {x: v.copy() for x, v in cells.items()}
    o = np.lexsort((cells["day"], cells["k"], cells["l"]))
    last = {}
    for i in o:
        c = (cells["l"][i], cells["k"][i])
        # every third read has no new answer; n_u stays at most n
        cells["n"][i] = last.get(c, 0.0) if i % 3 == 0 and c in last else max(last.get(c, 0.0), cells["n"][i])
        last[c] = cells["n"][i]
    return cells


def test_off():
    assert CR.ISSUE_RULE == "any"
    pre = before()
    cells, curves, nbr = world()
    old = {k: pre.Domain4PL(c.a, c.b, c.c, c.d) for k, c in curves.items()}
    for rd in (None, "e3", "lapse-rlc"):
        for c, iv in ((cells, False), (few(cells), True)):
            want = pre.read_claims(c, old, nbr, reader=rd, interval=iv)
            assert same(CR.read_claims(c, curves, nbr, reader=rd, interval=iv), want)
            assert same(CR.read_claims(c, curves, nbr, reader=rd, interval=iv, issue_rule="any"), want)


def test_reader():
    changed = 0
    for seed in range(4):
        whole, curves, nbr = world(seed=seed)
        whole = growing(whole)
        for rd, cells, iv in [(rd, c, iv) for rd in CR.READERS for c, iv in ((whole, False), (few(whole), True))]:
            a = CR.read_claims(cells, curves, nbr, reader=rd, interval=iv)
            b = CR.read_claims(cells, curves, nbr, reader=rd, interval=iv, issue_rule="new-answer")
            assert b.keys() - a.keys() == {"issue_rule", "refused", "held"} and b["issue_rule"] == "new-answer"
            assert all(same(a[x], b[x]) for x in a if x not in ("issue", "unresolved"))
            want = CR.refuse_unanswered(a["issue"], a["unresolved"], cells["l"], cells["day"], cells["k"], cells["n"])
            assert all(same(b[x], w) for x, w in zip(("issue", "unresolved", "refused"), want)) and b["held"] == want[3]
            changed += int(b["refused"].sum())
    assert changed > 0, "no cell was refused: the test shows nothing"


def test_drift():
    """One component, prior N(0, 1.25), item b 0: 8 answers with evidence that puts the state below 0; the practice term
    adds beta log(1 + 8), and the evidence fades by half every 10 days."""
    prior = SimpleNamespace(W=np.array([[.5]]), D=np.array([1.0]), mu=np.array([0.0]))
    dom = CR.Domain4PL([1.7], [-3.2], [0.0], [1.0])
    days = np.arange(0, 121, 5)
    fade = 0.5 ** (days / 10)

    def cells(days, fade, q, sv, n):
        p = E.posterior(prior, (q * fade)[:, None], (sv * fade)[:, None])
        z = np.zeros(len(days), np.int64)
        return {"l": z, "k": z, "day": days, "n": np.full(len(days), float(n)),
                "s": p["m"][:, 0] + .5 * np.log1p(n), "v": p["v"][:, 0]}
    c = cells(days, fade, 6.0, -24.0, 8)
    a = CR.read_claims(c, {0: dom}, reader="e3")
    b = CR.read_claims(c, {0: dom}, reader="e3", issue_rule="new-answer")
    assert not a["issue"][0] and a["issue"][-1], "the world does not show a claim issued by fading alone"
    assert not b["issue"].any() and np.array_equal(b["refused"], a["issue"])
    c2 = cells(days + 121, fade, 9.0, 9.0, 9)                        # a ninth answer, and evidence that supports the claim
    a2 = CR.read_claims(c2, {0: dom}, reader="e3")
    b2 = CR.read_claims(c2, {0: dom}, reader="e3", issue_rule="new-answer", held=b["held"])
    assert a2["issue"][0] and b2["issue"][0], "a new answer does not clear the way"


def refuses(f):
    try:
        f()
    except ValueError:
        return
    raise AssertionError("no ValueError")


def test_guards():
    cells, curves, nbr = world()
    cells = growing(cells)
    refuses(lambda: CR.read_claims(cells, curves, nbr, issue_rule="sometimes"))
    refuses(lambda: CR.read_claims(cells, curves, nbr, held={}))
    z, one = np.zeros(2, np.int64), np.ones(2, bool)

    def two(day, n, **kw):
        return CR.refuse_unanswered(one, ~one, z, np.array(day), z, np.array(n, float), **kw)
    two([3, 4], [1, 1])
    refuses(lambda: two([3, 3], [1, 1]))                             # two reads of one cell on a day
    refuses(lambda: two([3, 4], [2, 1]))                             # answers taken back
    held = two([3, 4], [1, 1])[3]
    two([4, 5], [1, 1], held=held)                                   # the same day again, in a later call
    refuses(lambda: two([2, 5], [1, 1], held=held))                  # a day before the last one read
    refuses(lambda: CR.refuse_unanswered(one, ~one, z, z, z, np.ones(3)))


def test_reach():
    seen = dict.fromkeys(("a claim refused", "a review refused", "a claim after a new answer to a withheld one",
                          "a claim kept with no new answer", "a review between two reads", "two learners, one component"), 0)

    @settings(**SET)
    @given(case=histories)
    def count(case):
        t = table(case)
        issue, unres, refused, _ = CR.refuse_unanswered(*t)
        i0, u0, l, day, k, n = t
        seen["a claim refused"] += bool((refused & i0).any())
        seen["a review refused"] += bool((refused & u0).any())
        same_cell = (l[:, None] == l) & (k[:, None] == k) & (day[None, :] < day[:, None])      # j before i
        withheld = ~i0 & ~u0
        seen["a claim after a new answer to a withheld one"] += bool(
            (issue[:, None] & same_cell & withheld & (n[None, :] < n[:, None])).any())
        seen["a claim kept with no new answer"] += bool((issue[:, None] & same_cell & issue & (n == n[:, None])).any())
        seen["a review between two reads"] += bool((same_cell & u0).any())
        seen["two learners, one component"] += bool(((k[:, None] == k) & (l[:, None] != l)).any())
    count()
    assert all(v > 0 for v in seen.values()), seen
    print("        reach: " + ", ".join(f"{k} {v}" for k, v in seen.items()))


# ---------------------------------------------------------------- planted faults: (name, its text, the fault, the test)
FAULTS = [
    ("a refused read clears the flag", "bool(flag or not (issue[i] or unresolved[i]))",
     "bool(not flag and not (issue[i] or unresolved[i]))", "test_rule"),
    ("the flag never cleared", "flag = flag and a == a0", "flag = flag", "test_rule"),
    ("the flag cleared at every read", "flag = flag and a == a0", "flag = False", "test_rule"),
    ("a review counted as withheld", "not (issue[i] or unresolved[i])", "not issue[i]", "test_rule"),
    ("a review kept on a held claim", "issue[i] = unresolved[i] = False", "issue[i] = False", "test_rule"),
    ("one flag for every learner", "(int(l[i]), int(k[i]))", "(0, int(k[i]))", "test_rule"),
    ("one flag for every component", "(int(l[i]), int(k[i]))", "(int(l[i]), 0)", "test_rule"),
    ("cells taken in the order given", 'np.argsort(day, kind="stable")', "range(len(day))", "test_order"),
    ("every held cell marked refused", "refused[i] = issue[i] or unresolved[i]", "refused[i] = True", "test_subset"),
    ("the caller's held changed", "held = dict(held or {})", "held = {} if held is None else held", "test_split"),
    ("held not carried", "held = dict(held or {})", "held = {}", "test_split"),
    ("the caller's decisions changed", "np.array(issue, bool), np.array(unresolved, bool)",
     "np.asarray(issue, bool), np.asarray(unresolved, bool)", "test_subset"),
    ("a day that goes back accepted", "d < d0 or a < a0", "a < a0", "test_guards"),
    ("answers taken back accepted", "d < d0 or a < a0", "d < d0", "test_guards"),
    ("two reads on a day accepted", "if (cell, d) in seen:", "if False:", "test_guards"),
]


def test_faults():
    orig = CR.refuse_unanswered
    src, missed = inspect.getsource(orig), []
    for name, old, new, test in FAULTS:
        assert src.count(old) == 1, f"fault {name!r}: its text is there {src.count(old)} times"
        try:
            exec(compile(src.replace(old, new), f"<{name}>", "exec"), CR.__dict__)
            globals()[test]()
            missed.append(f"{name} ({test})")
        except (AssertionError, ValueError):                         # a fault can also make a sound history raise
            pass
        finally:
            CR.refuse_unanswered = orig
    assert not missed, f"not caught: {missed}"
    print(f"        {len(FAULTS)} planted faults caught")


TESTS = [test_off, test_rule, test_subset, test_answer, test_split, test_order, test_reader, test_drift, test_guards,
         test_reach, test_faults]

if __name__ == "__main__":
    fails = 0
    for f in TESTS:
        try:
            f()
            print(f"  PASS  {f.__name__}")
        except Exception as err:                                     # noqa: BLE001
            fails += 1
            print(f"  FAIL  {f.__name__}: {type(err).__name__} {str(err)[:900]}")
    print("CLAIM ISSUE RULE: " + ("all pass" if not fails else f"{fails} failed"))
    sys.exit(1 if fails else 0)
