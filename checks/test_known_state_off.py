"""The known state in every answer, and with its switch off: worked by hand at the four places the model reads it.

KnownRespondClosedForm in model/checks.py checks known() and respond() themselves, and two of the four places that call them
(answer_short, answer_kind). It matches attempt and test_score by their text, and it checks USE_KNOWN 0 on known() alone. This file adds:

SITES     a planted chance q = .6 from the logit, and a planted share of the limit f. With kappa = 1 / (1 + e^(-12 (f - .75))) the chance
          of producing the answer is .95 kappa + .6 (1 - kappa) = .6 + .35 kappa, in attempt, test_score, answer_short and
          answer_kind. A composite question has no known state: .6.
OFF       USE_KNOWN 0 (consolidate.py's no_known): .6 at every share, exactly.
NOTICED   where a question is noticed only half the time, attempt and test_score give half of each value above (checked in SITES and OFF).
REMOVED   a run of school days, a test and both probes with USE_KNOWN 0 equal, byte for byte, those of the code with the known state taken
          out of the four lines; SLIP, KN_K and ROLE_AUTO_KNOW then change nothing; with USE_KNOWN 1 they do.
ALIGNED   the switch changes no array and no draw when the world is built, and no number of draws in a test.
FAULTS    each fault planted in a copy of world.py is caught by SITES or OFF.

Elsewhere the noticing factor is held at 1 (a very wide span). The chance is read where it enters response.observed, before guessing and
recognition. Not covered: the other reader of known(), frag_share, which is off by default (FRAG 0) and with USE_KNOWN 0 would be FRAG_H
at every share. Whether learners have such a state is not tested here.

    python3 checks/test_known_state_off.py
"""
import copy
import os
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = ""
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from checks import source_variant  # noqa: E402  (model/checks.py)

SETTINGS = dict(USE_KNOWN=1, SLIP=.05, KN_K=12.0, AUTOMATED=.75, ROLE_AUTO_KNOW=1.0, FRAG=0, R231=0)
N = 40
IDX = np.arange(N)
SHARE, WANT = (np.array(x)[IDX % 5] for x in zip(
    (.75, .775),                 # kappa 1/2: .6 + .175
    (1., .9334009443878516),     # kappa 1 / (1 + e^-3) = .9525741268224332
    (.65, .6810163257753438),    # kappa 1 / (1 + e^1.2) = .2314752165009824
    (.5, .616599055612148),      # kappa 1 / (1 + e^3) = .0474258731775668
    (0., .6000431881015953)))    # kappa 1 / (1 + e^9) = .0001233945759862


def put(M, **const):
    for k, v in (SETTINGS | const).items():
        assert hasattr(M, k), k
        setattr(M, k, v)


def chances(M, half=False):
    """The chance of producing the answer at each site, one row a learner, with q = .6 planted for the logit's answer. half: the question
    lies .25 further from the taught context than the learner's span, so it is noticed with chance 1 / (1 + e^-(8 x -.25 + 2)) = 1/2."""
    M.N_LEARNERS = N
    w = M.build(0)
    w.day = 5
    k = M.comp(M.MATHS, 0)
    item = int(w.practice_items[k, 0])
    w.span[:] = 0.0 if half else 100.0  # 100: noticed for certain
    w.item_dist[:] = .25
    w.theta[:, k] = SHARE * w.limit()[:, k]
    np.testing.assert_allclose(w.theta[:, k] / w.limit()[:, k], SHARE, rtol=0, atol=1e-15)
    skill, none = np.full(N, k), np.full(N, -1)
    calls = {"attempt": lambda x: M.attempt(x, IDX, M.MATHS, skill, none, learn=False, log=False, help_ok=False),
             "composite": lambda x: M.attempt(x, IDX, M.MATHS, none, np.zeros(N, int), learn=False, log=False, help_ok=False),
             "test_score": lambda x: M.test_score(x, M.MATHS, n_items=3, comps=[k], form=3, dist=.25),
             "answer_short": lambda x: M.answer_short(x, IDX, M.MATHS, item),
             "answer_kind": lambda x: M.answer_kind(x, IDX, M.MATHS, item)}
    real, logit, out = M.RSP, M.logistic_resp, {}
    M.logistic_resp = lambda eta: np.full(np.shape(eta), .6)
    try:
        for name, call in calls.items():
            seen = []
            shim = types.SimpleNamespace(**vars(real))
            shim.observed = lambda q, *a, seen=seen, **kw: seen.append(np.array(q)) or real.observed(q, *a, **kw)
            M.RSP = shim
            call(copy.deepcopy(w))
            assert seen, f"{name}: no chance was read"
            out[name] = np.column_stack(seen)
    finally:
        M.RSP, M.logistic_resp = real, logit
    return out


def sites(M):
    put(M)
    for name, got in chances(M).items():
        want = np.full(N, .6) if name == "composite" else WANT
        np.testing.assert_allclose(got, np.broadcast_to(want[:, None], got.shape), rtol=0, atol=1e-14, err_msg=name)
    got = chances(M, half=True)
    for name in ("attempt", "test_score"):  # noticing multiplies the whole chance, the known part too: .3875 at share .75
        np.testing.assert_allclose(got[name], np.broadcast_to(WANT[:, None] / 2, got[name].shape), rtol=0, atol=1e-14, err_msg=name)


def off(M):
    put(M, USE_KNOWN=0)
    for name, got in chances(M).items():
        assert (got == .6).all(), name
    got = chances(M, half=True)
    assert (got["attempt"] == .3).all() and (got["test_score"] == .3).all()


KN = "    kn = np.where(is_short, known(w.theta[idx, k_c] / L[idx, k_c]), 0.0)\n"
ATT = "        q = notice * respond(logistic_resp(eta), kn)\n"
SCORE = "    q = respond(logistic_resp(eta), known(th / Lk)) / (1"
PROBE = "    q = respond(logistic_resp(eta), known(w.theta[idx, k] / L[idx, k]))\n"
TAIL = "    mc, opt = (w.item_mc[item], {}) if inst is None else (inst.mc, dict(options=inst.options, keyed=inst.keyed))\n    if RESP_RECOG_"
SHORT, KIND = PROBE + TAIL + "SHORT:", PROBE + TAIL + "KIND:"
BARE = "logistic_resp(eta)"
REMOVED = ((ATT, ATT.replace("respond(logistic_resp(eta), kn)", BARE)),
           (SCORE, SCORE.replace("respond(logistic_resp(eta), known(th / Lk))", BARE)),
           *((s, s.replace("respond(logistic_resp(eta), known(w.theta[idx, k] / L[idx, k]))", BARE)) for s in (SHORT, KIND)))
KNOWN = "    return USE_KNOWN / (1 + np.exp(-KN_K * (frac - auto_at(ROLE_AUTO_KNOW))))\n"
RESPOND = "    return kn * (1 - SLIP) + (1 - kn) * q\n"
FAULTS = {
    "attempt has no known state": (sites, REMOVED[0]),
    "test_score has no known state": (sites, REMOVED[1]),
    "answer_short has no known state": (sites, REMOVED[2]),
    "answer_kind has no known state": (sites, REMOVED[3]),
    "attempt reads the level, not its share of the limit": (sites, (KN, KN.replace(" / L[idx, k_c]", ""))),
    "test_score reads the level, not its share of the limit": (sites, (SCORE, SCORE.replace("th / Lk", "th"))),
    "a composite question has a known state": (sites, (KN, "    kn = known(w.theta[idx, k_c] / L[idx, k_c])\n")),
    "attempt: the known state goes round noticing": (sites, (ATT, "        q = respond(notice * logistic_resp(eta), kn)\n")),
    "test_score: the known state goes round noticing": (sites, (SCORE + " + np.exp(-(NOTICE_K * (span - dist) + NOTICE_0)))\n",
        "    q = respond(logistic_resp(eta) / (1 + np.exp(-(NOTICE_K * (span - dist) + NOTICE_0))), known(th / Lk))\n")),
    "attempt swaps q and the known state": (sites, (ATT, ATT.replace("logistic_resp(eta), kn", "kn, logistic_resp(eta)"))),
    "the switch is not read": (off, (KNOWN, KNOWN.replace("USE_KNOWN", "1"))),
    "the switch leaves the slip": (off, (RESPOND, "    return (kn + (1 - kn) * q) * (1 - SLIP)\n")),
    "attempt goes round the switch": (off, (KN, "    kn = np.where(is_short, 1 / (1 + np.exp(-KN_K * (w.theta[idx, k_c] / L[idx, k_c] - .75))), 0.0)\n")),
}


def state(w):
    out = {k: repr(v.bit_generator.state) if isinstance(v, np.random.Generator) else v.tobytes() if v.dtype != object else repr(v)
           for k, v in vars(w).items() if isinstance(v, (np.random.Generator, np.ndarray))}
    return out, {k: np.concatenate([np.ravel(x) for x in v]).tobytes() for k, v in w.log.items() if len(v)}


def run(M, n=8):
    """Eight school days, then a test and both probes on a skill question."""
    M.N_LEARNERS = N
    w = M.build(0)
    for _ in range(n):
        M.school_day(w)
    item = int(w.practice_items[M.comp(M.MATHS, 0), 0])
    reads = M.test_score(w, M.MATHS), *M.answer_short(w, IDX, M.MATHS, item), *M.answer_kind(w, IDX, M.MATHS, item)
    return state(w), [np.asarray(r).tobytes() for r in reads]


def fresh(edits=(), **const):
    M = source_variant("world", tuple(edits), "known")
    put(M, **const)
    return M


def test_settings():
    for k, v in SETTINGS.items():
        assert getattr(W, k) == v, f"{k} is now {getattr(W, k)}"


def test_sites_and_off():
    M = fresh()
    sites(M)
    off(M)


def test_removed():
    base = run(fresh(USE_KNOWN=0))
    assert base == run(fresh(REMOVED)), "the off state is not the code without the known state"
    other = dict(SLIP=.4, KN_K=3.0, ROLE_AUTO_KNOW=.5)
    assert base == run(fresh(USE_KNOWN=0, **other)), "a constant of the known state is read with the switch off"
    on = run(fresh())
    assert on != base and on != run(fresh(**other)), "the known state changed nothing: the comparison is empty"


def test_aligned():
    got = []
    for use in (1, 0):
        M = fresh(USE_KNOWN=use)
        M.N_LEARNERS = N
        w = M.build(0)
        built = state(w)
        M.test_score(w, M.MATHS)
        got.append((built, repr(w.rng.bit_generator.state)))
    assert got[0] == got[1]


def test_faults():
    for name, (check, edit) in FAULTS.items():
        assert edit[0] != edit[1], name
        M = fresh([edit])
        try:
            check(M)
        except AssertionError:
            print(f"  {name}: {check.__name__.upper()}")
        else:
            raise AssertionError(f"nothing catches: {name}")


if __name__ == "__main__":
    test_settings()
    test_sites_and_off()
    test_removed()
    test_aligned()
    test_faults()
    print("KNOWN STATE OFF: PASS (hand values at the four sites, .6 with the switch off, off = the code without it, build and test draws "
          "aligned; every fault caught)")
