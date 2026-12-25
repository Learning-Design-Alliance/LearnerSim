"""ASK_NO_ETA0, what the help-ask rule judges: 0 (the default) is byte-identical to the code before the switch, and with 1 the
chance of asking is worked by hand.

THE RULE  A learner who may ask does so with chance min(1, prop / (1 + exp(-3 (.5 + ASK_DT - ph)))), and only when ph < .6 + ASK_DT.
          ph is the learner's judged chance of success: 1 / (1 + exp(-(m x + .5 (1 - m)))), x the log-odds of answering unaided and
          m the learner's calibration (.3 for the lowest standing in the subject, .65 in the middle, 1 for the highest). Off, x holds
          ATT_ETA0, the easiness of practice items as attempted. On, the ask rule's x leaves it out. Nothing else changes.

off        worlds of 300 learners, twelve school days from day 0 and twelve from day 45, equal the earlier world.py's (read from
           git): every array, the log and the main random stream.
moves      with 1 the same worlds differ, and more attempts carry a request: so the comparison above can fail.
only_asks  with HELP_PROP 0 (nobody asks) worlds with 0 and 1 are equal in every byte: the switch reaches nothing but asking and
           adds no draw. The same with ATT_ETA0_OBS 1, where the chance holds no intercept to take off.
by_hand    six learners, each with a base log-odds b and a standing of their own; ATT_ETA0 is ln 4 and prop .8, so the judged chances
           are round numbers (table below). The draw is put just below and just above the hand value of the chance, off and on, at
           ASK_DT 0 and .25, and with ATT_ETA0_OBS 1 (on must then equal off).
others     in the same call the judged chances handed to the other rules (rapid guessing) are the ones with ATT_ETA0, off and on, and
           the answer's own chance keeps it; on makes exactly one more judgement, the hand value without it.
faults     each planted fault fails at least one of by_hand and others, and an unchanged copy passes both.

Hand table (A = ln 4; chance at prop .8; "none" = past the cut-off):
    learner  m    b      ph off   ph on    ASK_DT 0: off, on       ASK_DT .25: off, on
    0        1    0      .8       .5       none, .4                .370056, .543343
    1        1   -A      .5       .2       .4, .568760             .543343, .671113
    2        1    A      16/17    .8       none, none              none, .370056
    3        .3   0      .682631  .586618  none, .348320           .440284, .496113
    4        .65 -A      .543639  .326053  .373854, .502062        .520008, .624846
    5        .65  0      .745754  .543639  none, .373854           .402548, .520008
  e.g. learner 3 on: x = 0, ph = 1 / (1 + exp(-.35)) = .586618 < .6; chance .8 / (1 + exp(-3 (.5 - .586618))) = .8 / 2.296740 = .348320.

Not covered: what the switch does to any statistic (experiments/ask-rule); composite tasks (the rule is the same line); HELP_DISP_SD
above 0, which rescales prop around the same chance.

    python3 checks/test_ask_no_eta0.py
"""
import copy
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault("OVERRIDE", "")
for p in (ROOT / "checks", ROOT / "model"):
    sys.path.insert(0, str(p))
os.chdir(ROOT / "model")
import numpy as np  # noqa: E402
import switch_tools as T  # noqa: E402
import world as W  # noqa: E402

N = 6
IDX = np.arange(N)
A = float(np.log(4.0))
B = np.array([0.0, -A, A, 0.0, -A, 0.0])          # base log-odds of answering, without ATT_ETA0
Z = np.array([30.0, 30.0, 30.0, -30.0, 0.0, 0.0])  # standing in the subject: m 1, 1, 1, .3, .65, .65
PH = {0: np.array([.8, .5, 16 / 17, .682631, .543639, .745754]), 1: np.array([.5, .2, .8, .586618, .326053, .543639])}
CHANCE = {  # (ASK_DT, switch): the chance of asking by hand, 0 past the cut-off
    (0.0, 0): np.array([0, .4, 0, 0, .373854, 0]), (0.0, 1): np.array([.4, .568760, 0, .348320, .502062, .373854]),
    (0.25, 0): np.array([.370056, .543343, 0, .440284, .520008, .402548]),
    (0.25, 1): np.array([.543343, .671113, .370056, .496113, .624846, .520008])}
EPS = 2e-6
SETTINGS = dict(ATT_ETA0=A, ATT_ETA0_OBS=0, HELP_PROP=0.8, PEER_SHARE=0.0, HELP_DISP_SD=0.0, WHO_KNOWS=0.0, USE_KNOWN=0, GAMMA_R=0.0,
                MEM_FAST=0.0, MEM_DUR=0.0, WD_SHORT=0, GAP_DROP=0, IL_D2=0, NOTICE_0=50.0, FRAG=0, G9=0, XFER=0, MEM_SAV=0, MEM_INTF=0,
                V8E4=0, MNEMONIC=0, R188_MOT=0)
BASE = {}


def base(M):
    if M not in BASE:
        keep, M.N_LEARNERS = M.N_LEARNERS, 2 * N
        try:
            BASE[M] = M.build(0)
        finally:
            M.N_LEARNERS = keep
        BASE[M].item_mc[:] = False   # constructed response: no guessing floor, no recognition
        BASE[M].item_trap[:] = False
        BASE[M].idio[:] = 0
    return BASE[M]


class Same:
    """A stand-in for the main stream: every draw over all six learners returns the same planted value per learner."""

    def __init__(self, u):
        self.u = np.asarray(u, float)

    def random(self, size=None):
        return self.u.copy() if size == len(self.u) else np.full(size, .5)  # a draw over fewer learners comes after the request

    def normal(self, loc=0., scale=1., size=None):
        return np.zeros(size)

    def uniform(self, lo, hi, size=None):
        return np.full(size, (lo + hi) / 2)

    def integers(self, lo, hi, size=None):
        return np.full(size, lo)

    def geometric(self, p, size=None):
        return np.ones(size, int)


def call(M, u, on, dt=0.0, **settings):
    """One attempt each by the six learners with the draws u; returns who asked and the chances handed to judged, in order."""
    w = copy.deepcopy(base(M))
    d = M.TAUGHT[0]
    k = M.comp(d, 2)
    w.rng = Same(u)
    seen = []
    judged0 = M.judged

    def judged(w_, i, d_, p):
        seen.append(np.array(p, float))
        return judged0(w_, i, d_, p)
    put = SETTINGS | dict(ASK_NO_ETA0=on, ASK_DT=dt, judged=judged, logistic_resp=lambda eta: 1 / (1 + np.exp(-eta)),
                          item_eta_v=lambda w_, ab, item, var: B.copy(), prior_z=lambda w_, i, d_: Z[i],
                          short_item=lambda w_, ks, i=None: ks * M.ITEMS_PER_COMP + np.arange(len(ks)),
                          goals=lambda w_, i, d_: np.zeros((len(i), w.goal_trait.shape[-1]))) | settings
    put = {a: b for a, b in put.items() if hasattr(M, a)}
    keep = {a: getattr(M, a) for a in put}
    vars(M).update(put)
    try:
        M.attempt(w, IDX, d, np.full(N, k), np.full(N, -1), tau=np.zeros(N), cued=np.ones(N, bool), help_ok=True)
    finally:
        vars(M).update(keep)
    return w.log["ask"][-1] > 0, seen


def by_hand(M):
    for (dt, on), chance in CHANCE.items():
        can = chance > 0
        below, _ = call(M, np.where(can, chance - EPS, 0.0), on, dt)
        assert np.array_equal(below, can), f"ASK_DT {dt}, switch {on}, just below the chance: {below}, by hand {can}"
        above, _ = call(M, np.where(can, chance + EPS, 0.0), on, dt)
        assert not above.any(), f"ASK_DT {dt}, switch {on}, just above the chance: {above}"
    for dt in (0.0, 0.25):  # ATT_ETA0_OBS 1: the chance holds no intercept, so off and on both judge the base log-odds
        chance = CHANCE[(dt, 1)]
        for on in (0, 1):
            below, _ = call(M, np.where(chance > 0, chance - EPS, 0.0), on, dt, ATT_ETA0_OBS=1)
            above, _ = call(M, np.where(chance > 0, chance + EPS, 0.0), on, dt, ATT_ETA0_OBS=1)
            assert np.array_equal(below, chance > 0) and not above.any(), f"ATT_ETA0_OBS 1, ASK_DT {dt}, switch {on}: {below} {above}"


def others(M):
    full, bare = 1 / (1 + np.exp(-(B + A))), 1 / (1 + np.exp(-B))  # the chance of answering, with and without ATT_ETA0: .8 .5 16/17 ...
    assert np.allclose(full[:3], [.8, .5, 16 / 17]) and np.allclose(bare[:3], [.5, .2, .8])
    _, off = call(M, np.full(N, .999), 0)
    _, on = call(M, np.full(N, .999), 1)
    assert len(off) >= 2 and all(np.allclose(p, full, atol=1e-12) for p in off), "off: a judgement is not of the chance with ATT_ETA0"
    assert len(on) == len(off) + 1, f"on makes {len(on) - len(off)} more judgements, not one"
    assert np.allclose(on[0], full, atol=1e-12) and np.allclose(on[1], bare, atol=1e-12), "on: the ask rule's judgement is not the bare chance"
    assert all(np.allclose(p, full, atol=1e-12) for p in on[2:]), "on: another rule's judgement lost ATT_ETA0"
    for sw, ph in PH.items():  # the judged chances themselves, by hand
        m = np.array([1, 1, 1, .3, .65, .65])
        x = B + (0 if sw else A)
        assert np.allclose(1 / (1 + np.exp(-(m * x + .5 * (1 - m)))), ph, atol=1e-6), f"the hand table's ph, switch {sw}"


TESTS = [by_hand, others]
LINE = "            ph = judged(w, idx, d, p_of(n_un, -ATT_ETA0)[0])\n"
GATE = "        if ASK_NO_ETA0 and not ATT_ETA0_OBS:"
RAPID = "e_rg = v8e2_expectancy(w, idx, d, p0) if V8E2 else judged(w, idx, d, p0)"
BARE = "p_of(n_un, -ATT_ETA0 * ASK_NO_ETA0)[0]"
FAULTS = {
    "the switch ignored": [(LINE, "            pass\n", 1)],
    "the intercept added again, not taken off": [(LINE, LINE.replace("-ATT_ETA0", "ATT_ETA0"), 1)],
    "half the intercept taken off": [(LINE, LINE.replace("-ATT_ETA0", "-ATT_ETA0 / 2"), 1)],
    "the bare chance used unjudged": [(LINE, "            ph = p_of(n_un, -ATT_ETA0)[0]\n", 1)],
    "always on": [(GATE, "        if not ATT_ETA0_OBS:", 1)],
    "taken off under ATT_ETA0_OBS too": [(GATE, "        if ASK_NO_ETA0:", 1)],
    "the rapid-guess rule reads the bare chance too": [(RAPID, RAPID.replace("p0", BARE), 1)],
    "the answer's own chance loses the intercept": [("    p0, _, _ = p_of(n_un)\n", "    p0, _, _ = p_of(n_un, -ATT_ETA0 * ASK_NO_ETA0)\n", 1)],
}


def off():
    old = T.before("ASK_NO_ETA0")
    for start in (0, 45):
        assert T.days(W, start=start) == T.days(old, start=start), f"from day {start}: off differs from the code before the switch"


def moves():
    a, b = (T.days(W, start=45, ASK_NO_ETA0=on) for on in (0, 1))
    assert a != b, "on changes nothing"
    asks = [int((np.frombuffer(s["log ask"], np.int8) > 0).sum()) for s in (a, b)]
    assert asks[1] > asks[0] > 0, f"requests off and on: {asks}"
    return asks


def only_asks():
    for more in ({}, {"ATT_ETA0_OBS": 1}):
        a, b = (T.days(W, start=45, count=6, HELP_PROP=0.0, ASK_NO_ETA0=on, **more) for on in (0, 1))
        assert a == b, f"with nobody asking {more}, on moves {[k for k in a if a[k] != b[k]]}"
    a, b = (T.days(W, start=45, count=6, ATT_ETA0_OBS=1, ASK_NO_ETA0=on) for on in (0, 1))
    assert a == b, "under ATT_ETA0_OBS 1 the switch changes something"


if __name__ == "__main__":
    assert W.ASK_NO_ETA0 == 0, "ASK_NO_ETA0 is not off by default"
    off()
    print("  off: byte-identical")
    print(f"  moves: pass (attempts with a request, off and on: {moves()})")
    only_asks()
    print("  only_asks: pass")
    for t in TESTS:
        t(W)
        print(f"  {t.__name__}: pass")
    T.faults_caught(TESTS, FAULTS)
    print(f"ASK NO ETA0: PASS (off byte-identical; moves, only_asks, {', '.join(t.__name__ for t in TESTS)}; {len(FAULTS)} faults caught)")
