"""RECALL_SPLIT, which correct answers count as recalled (world.attempt): 0 (the default) is byte-identical to the code before the
switch, and with 1 the split is worked by hand and against a direct simulation.

THE RULE  On multiple choice a learner produces the answer (chance q), or else recognises it (chance f), or else guesses (chance c).
          The answer is correct with chance p = c + (1 - c)(q + (1 - q) f), and a correct answer was produced with chance q / p. A
          constructed answer is correct only if produced. Where the learner's own chance was not used (a skill taken for another one, a
          disengaged guess, a handed or a copied answer), a correct answer was not recalled.

off       worlds of 300 learners, twelve school days from day 0 and twelve from day 45 (the first trap questions), equal the earlier
          world.py's (read from git): every array, the log and the main random stream. With 1 they differ, so the comparison can fail.
shares    six learners in each of three subjects, each with their own q, f and format: the draw that decides is put just below and just
          above the hand value of q / p, and the answer is recalled below it and not above it. Also at another c (response.GUESS).
replaced  a right answer whose chance was replaced is never a recall, on multiple choice and on constructed response, also where the
          replacing chance happens to equal the learner's own. Off, each of these can be one: that is the fault, reproduced.
served    a hint changes q; the split reads the q after it. ATT_ETA0_OBS (the record's own chance) does not move the split, and under
          GAP_DROP_OBS (fewer correct answers on a day's return) those that remain keep it.
gain      the learning that follows: 1.7533 times a guess's at p = .685; off, a right answer to a mistaken skill gains 2.3333 times
          too much; the memory rule (G9) is told of a recall exactly where there was one.
simulated 4,000 learners, 20 attempts each, against a separate simulation of produce, recognise, guess: the share correct and the share
          of correct answers recalled agree within 4.5 standard errors in every cell. Off, the second does not.
draws     one call uses the same random numbers on and off.
faults    each planted fault fails at least one of these, and an unchanged copy passes them all.

Which learners recalled is read from R30_RET_HALF, a switch that lengthens the half-life after a recall and does nothing else; the test
turns it on, with the spacing rule stubbed out. q is planted by standing in for logistic_resp. Not covered: whether learners split this way, and
composite questions, which have no such split.

    python3 checks/test_recall_split.py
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
import response as RSP  # noqa: E402
import switch_tools as T  # noqa: E402
import world as W  # noqa: E402

N = 6
IDX = np.arange(N)
MC, CR = True, False
# (q, familiarity, lure, multiple choice) and the hand value of q / p with c = 1/4; recognition is .6 x familiarity x (1 - lure)
CASES = {
    "MATHS": [((.4, .5, .0, MC), .4 / .685),       # f .3:  .25 + .75 (.4 + .6 x .3 = .58) = .685
              ((.1, .0, .0, MC), .1 / .325),       # f 0:   .25 + .75 x .1 = .325
              ((.2, .8, .5, MC), .2 / .544),       # f .24: .25 + .75 (.2 + .8 x .24 = .392) = .544
              ((.9, 1., .0, MC), .9 / .97),        # f .6:  .25 + .75 (.9 + .1 x .6 = .96) = .97
              ((.4, .5, .0, CR), 1.),
              ((.0, 1., .0, MC), 0.)],             # f .6:  never produced
    "SCI": [((.6, .5, .5, MC), .6 / .745),         # f .15: .25 + .75 (.6 + .4 x .15 = .66) = .745
            ((.1, .5, .0, CR), 1.),
            ((.3, .5, .0, MC), .3 / .6325),        # f .3:  .25 + .75 (.3 + .7 x .3 = .51) = .6325
            ((.05, 1., .0, MC), .05 / .715),       # f .6:  .25 + .75 (.05 + .95 x .6 = .62) = .715
            ((.8, .0, .0, MC), .8 / .85),          # f 0:   .25 + .75 x .8 = .85
            ((.5, .5, .0, MC), .5 / .7375)],       # f .3:  .25 + .75 (.5 + .5 x .3 = .65) = .7375
    "LANG": [((.5, .0, .9, CR), 1.),
             ((.5, 1., .5, MC), .5 / .7375),       # f .3, as the last one above
             ((.2, .0, .0, MC), .2 / .4),          # f 0:   .25 + .75 x .2 = .4
             ((.7, .5, .0, MC), .7 / .8425),       # f .3:  .25 + .75 (.7 + .3 x .3 = .79) = .8425
             ((.02, .5, .0, MC), .02 / .4855),     # f .3:  .25 + .75 (.02 + .98 x .3 = .314) = .4855
             ((.4, 1., .0, MC), .4 / .82)]}        # f .6:  .25 + .75 (.4 + .6 x .6 = .76) = .82
PLAIN = dict(NOTICE_0=100., USE_KNOWN=0, FAM_REC=.6, R30_RET_HALF=.5, GUESS_NO_RETRIEVAL=0, COPY_NO_RETRIEVAL=0, G9=0, FAIL_LEARN=.5,
             RE_C=1.0, KT_FAIL_CREDIT=-1.0, REC_LEARN=-1.0, OBS_2PL=0, XFER=0, MEM_SAV=0, MEM_INTF=0)


class Script:
    """A stand-in for the main stream: each random(n) call returns the next planted value, .999 past their end."""

    def __init__(self, *values):
        self.values, self.calls = list(values), 0

    def random(self, size=None):
        v = self.values[self.calls] if self.calls < len(self.values) else .999
        self.calls += 1
        return np.broadcast_to(np.asarray(v, float), () if size is None else (size,)).copy()

    def normal(self, loc=0., scale=1., size=None):
        return np.zeros(size)

    def uniform(self, lo, hi, size=None):
        return np.full(size, (lo + hi) / 2)

    def integers(self, lo, hi, size=None):
        return np.full(size, lo)

    def geometric(self, p, size=None):
        return np.ones(size, int)


def subject(M, name):
    return dict(MATHS=M.TAUGHT[0], SCI=M.TAUGHT[1], LANG=M.TAUGHT[2])[name]


def small(M, n=N):
    keep, M.N_LEARNERS = M.N_LEARNERS, n
    try:
        w = M.build(0)
    finally:
        M.N_LEARNERS = keep
    w.item_trap[:] = False
    return w


def ask(M, base, d, q, fam, lure, mc, rng, n=N, served=None, on=1, hooks=None, k=None, guess_table=None, settings=None, idx=None, **kw):
    """One attempt of each learner on skill k of subject d with these chances. (correct, recalled, the world after). served: the q of
    each later reading of the chance (after help, for the record, for the diagnosis); default the same q."""
    idx = np.arange(n) if idx is None else idx
    w = copy.deepcopy(base)
    k = M.comp(d, 1) if k is None else k
    q, fam, lure, mc = (np.broadcast_to(np.asarray(x), n) for x in (q, fam, lure, mc))
    if rng is not None:
        w.rng = rng
    w.fam[:, k] = fam
    seq = [q] + list(served or [])
    reads = []

    def planted_q(eta):
        reads.append(1)
        return np.array(np.broadcast_to(seq[min(len(reads), len(seq)) - 1], n), float)

    def item_of(w_, ks, i=None):  # one question a learner, so that each can have its own format and lure
        return ks * M.ITEMS_PER_COMP + np.asarray(i) % M.ITEMS_PER_COMP
    items = k * M.ITEMS_PER_COMP + idx % M.ITEMS_PER_COMP
    w.lure = w.lure.astype(float)
    w.lure[items], w.item_mc[items], w.item_dist[items] = lure, mc, 0
    put = PLAIN | (settings or {}) | dict(RECALL_SPLIT=on, logistic_resp=planted_q, short_item=item_of, space=lambda *a, **k_: None)
    put |= hooks or {}
    put = {a: b for a, b in put.items() if hasattr(M, a)}
    keep = {a: getattr(M, a) for a in put}
    table = dict(RSP.GUESS)
    vars(M).update(put)
    RSP.GUESS.clear()
    RSP.GUESS.update(guess_table or {})
    half = w.half.copy()
    opts = dict(tau=np.full(n, 3.), help_ok=False, cued=np.ones(n, bool)) | kw
    try:
        y = M.attempt(w, idx, d, np.full(n, k), np.full(n, -1), **opts)
    finally:
        vars(M).update(keep)
        RSP.GUESS.clear()
        RSP.GUESS.update(table)
    return np.asarray(y), w.half[idx, k] != half[idx, k], w


BASE = {}


def base(M):
    if M not in BASE:
        BASE[M] = small(M)
    return BASE[M]


# the random(n) calls of an attempt with help_ok False: confusion, correctness, recall
def drawn(recall, confusion=.999, right=0.):
    return Script(confusion, right, recall)


def shares(M):
    for name, rows in CASES.items():
        q, fam, lure, mc = map(np.array, zip(*(r[0] for r in rows)))
        want = np.array([r[1] for r in rows])
        for side, recalled in ((-1e-9, True), (1e-9, False)):
            y, got, _ = ask(M, base(M), subject(M, name), q, fam, lure, mc, drawn(np.clip(want + side, 0, .9999999999)))
            hope = np.where(~mc | (want == 1), True, (want > 0) & recalled)
            assert y.all() and (got == hope).all(), f"{name} {side:+}: recalled {got}, by hand {hope}"
    # another guessing chance: .1 + .9 x .58 = .622; .1 + .9 x .1 = .19
    q, fam, want = np.array([.4, .1] * 3), np.array([.5, 0.] * 3), np.array([.4 / .622, .1 / .19] * 3)
    for side in (-1e-9, 1e-9):
        got = ask(M, base(M), M.TAUGHT[0], q, fam, 0., True, drawn(want + side), guess_table={(4, 1): .1})[1]
        assert (got == (side < 0)).all(), "the guessing table is not read"


def replaced(M):
    d, half = M.TAUGHT[0], np.array([MC, CR] * 3)
    q = np.array([.4, .4, .9, .9, .1, .1])
    handed = dict(support=np.full(N, M.ANSWER_AI))
    gamed = dict(tau=np.full(N, -5.), settings=dict(FIX_GUESS_FLOOR=0))  # the old floor, so that a constructed guess can be right
    confused = dict(cued=np.zeros(N, bool), sel_hi=7)
    copies = dict(help_ok=True, settings=dict(COPY=1, V8E2=0), hooks=dict(copy_draws=lambda w, i: tuple(
        np.broadcast_to(np.array([v]), (1, len(i))) for v in (True, True, 9.))))
    for name, kw, mc, rng in (("handed", handed, half, lambda: drawn(0.)), ("disengaged", gamed, half, lambda: drawn(0.)),
                              ("confused", confused, MC, lambda: drawn(0., confusion=0.)), ("copied", copies, half, None)):
        if rng is None:  # an ordinary practice attempt draws more often; the recall draw is the last
            count = Script()
            ask(M, base(M), d, q, .5, 0., mc, count, **kw)
            last = [.999] * (count.calls - 1) + [0.]
            rng = (lambda v: lambda: Script(*v))(last)
        off, on = (ask(M, base(M), d, q, .5, 0., mc, rng(), on=v, **kw) for v in (0, 1))
        assert off[0].all() and on[0].all(), f"{name}: the answers were to be right"
        assert off[1].all(), f"{name}: off, every one of these counts as recalled"
        assert not on[1].any(), f"{name}: on, {on[1]} count as recalled"
    # no guessing (c = 0), q = 1/4 and no recognition: p is 1/4, and a confused answer's chance is 1/4 too
    y, got, _ = ask(M, base(M), d, .25, 0., 0., MC, drawn(0., confusion=0.), guess_table={(4, 1): 0.}, **confused)
    assert y.all() and not got.any(), "a replaced chance equal to the learner's own went unnoticed"
    y, got, _ = ask(M, base(M), d, .25, 0., 0., MC, drawn(0.), guess_table={(4, 1): 0.})
    assert y.all() and got.all(), "the same learners, not confused, produced every right answer"


def served(M):
    d, q0, q1 = M.TAUGHT[1], np.array([.1, .2, .3, .1, .2, .3]), np.array([.4, .6, .9, .4, .6, .9])
    want = np.array([.4 / .685, .6 / .79, .9 / .9475] * 2)  # f .3: .25 + .75 x (.58, .72, .93)
    late = np.full(N, .97)
    for name, kw in (("a hint", dict(support=np.full(N, M.HINT))),
                     ("the record's chance", dict(settings=dict(ATT_ETA0_OBS=1)))):
        for side in (-1e-9, 1e-9):
            y, got, _ = ask(M, base(M), d, q0, .5, 0., MC, drawn(want + side), served=[q1, late, late], **kw)
            assert y.all() and (got == (side < 0)).all(), f"{name}: {got} at {side:+}"
    b = copy.deepcopy(base(M))
    b.day = 10
    b.last_prac[:], b.gap_obs_stats = 2, np.zeros(3)
    settings = dict(GAP_DROP_OBS=1, GAP_OBS_STEP=.7, GAP_OBS_DOSE=0.)
    # the drop: logit(.685) - .7 = .0769, a chance of .5192: an answer at .6 is lost, one at .5 is kept
    for u, right in ((.6, False), (.5, True)):
        for side in (-1e-9, 1e-9):
            y, got, _ = ask(M, b, d, .4, .5, 0., MC, drawn(.4 / .685 + side, right=u), settings=settings)
            assert (y == right).all() and (got == (right and side < 0)).all(), f"a day's return: {y} {got} at {u}, {side:+}"
    assert ask(M, b, d, .4, .5, 0., CR, drawn(.999, right=.1), settings=settings)[1].all(), "a constructed answer on a day's return"


def gain(M):
    d = M.TAUGHT[2]
    k = M.comp(d, 1)

    def step(on, recall, **kw):
        kinds = []
        w = ask(M, base(M), d, .4, .5, 0., MC, drawn(recall, confusion=kw.pop("confusion", .999)), on=on,
                settings=dict(R30_RET_HALF=0., G9=M.G9), hooks=dict(_g9_event=lambda w, i, k, kind, p, cal: kinds.append(kind),
                                                                    _g9_add=lambda *a: None, _g9_tick=lambda *a: None), **kw)[2]
        return w.theta[:, k] - base(M).theta[:, k], np.concatenate(kinds)
    (hit, a), (miss, b) = step(1, .583), step(1, .585)
    assert (miss > 0).all() and np.allclose(hit / miss, 1.7533333333, rtol=1e-8), "(2 - .685) / 1.5 over .5"
    assert (a == 1).all() and (b == 0).all(), f"the memory rule was told {a} and {b}"
    mixed = dict(cued=np.zeros(N, bool), sel_hi=7, confusion=0.)
    (off, a), (on, b) = step(0, 0., **mixed), step(1, 0., **mixed)
    assert np.allclose(off / on, 2.3333333333, rtol=1e-8), "(2 - .25) / 1.5 over .5"
    assert (a == 1).all() and (b == 0).all(), f"the memory rule was told {a} and {b}"


def simulated(M, cells=((.4, .5), (.1, 0.), (.7, 1.), (.05, .8)), n=4000, reps=20):
    """Four groups of 1,000, each with its own (q, familiarity); f = .6 x familiarity."""
    if (M, n) not in BASE:
        BASE[M, n] = small(M, n)
    who = np.arange(n) % len(cells)
    q, fam = np.array(cells)[who].T
    rng, mine = np.random.default_rng(11), np.random.default_rng(12)
    seen = {0: np.zeros((2, 4)), 1: np.zeros((2, 4))}
    direct = np.zeros((2, 4))
    for _ in range(reps):
        for on in (0, 1):
            y, got, _ = ask(M, BASE[M, n], M.TAUGHT[0], q, fam, 0., MC, rng, n=n, on=on)
            seen[on] += np.bincount(who[y], minlength=4), np.bincount(who[y & got], minlength=4)
        made = mine.random(n) < q
        knew = ~made & (mine.random(n) < .6 * fam)
        lucky = ~made & ~knew & (mine.integers(4, size=n) == 0)
        direct += np.bincount(who[made | knew | lucky], minlength=4), np.bincount(who[made], minlength=4)
    tries = reps * n / 4

    def gap(a, b, na, nb):
        s = (a + b) / (na + nb)
        return np.abs(a / na - b / nb) / np.sqrt(s * (1 - s) * (1 / na + 1 / nb))
    for on in (0, 1):
        assert (gap(seen[on][0], direct[0], tries, tries) < 4.5).all(), "the share correct"
    z = {on: gap(seen[on][1], direct[1], seen[on][0], direct[0]) for on in (0, 1)}
    assert (z[1] < 4.5).all(), f"the recalled share differs from the simulation's by {z[1].round(1)} standard errors"
    assert (z[0] > 4.5).all(), f"off, the recalled share was to differ: {z[0].round(1)}"
    return seen[0][1] / seen[0][0], seen[1][1] / seen[1][0], direct[1] / direct[0]


def draws(M):
    ends = [repr(ask(M, base(M), M.TAUGHT[0], .4, .5, 0., mc, np.random.default_rng(3), on=on)[2].rng.bit_generator.state)
            for mc in (MC, CR) for on in (0, 1)]
    assert len(set(ends)) == 1, "the number of draws depends on the switch or the format"


TESTS = [shares, replaced, served, gain, simulated, draws]
SHARE = "q_rec / np.maximum(p_pre, 1e-9)"
MASK = "replaced = guess | confused | (support == ANSWER_AI)"
FAULTS = {
    "the shipped share": [(SHARE, "q_rec / np.maximum(q_rec + (1 - q_rec) * fam_f, 1e-9)", 1)],
    "the share recognised or produced": [(SHARE, "(q_rec + (1 - q_rec) * fam_f) / np.maximum(p_pre, 1e-9)", 1)],
    "the chance before help": [(SHARE, "q_rec / np.maximum(p0, 1e-9)", 1)],
    "the chance after replacement": [(SHARE, "q_rec / np.maximum(p, 1e-9)", 1), (MASK, "replaced = np.zeros(n, bool)", 1)],
    "the lowered chance of a day's return": [(SHARE, "q_rec / np.maximum(p_y, 1e-9)", 1)],
    "the record's chance": [(SHARE, "q_rec / np.maximum(p_pre if p_obs is None else p_obs, 1e-9)", 1)],
    "guessing fixed at a quarter": [(SHARE, "q_rec / np.maximum(.25 + .75 * (q_rec + (1 - q_rec) * fam_f), 1e-9)", 1)],
    "confusion forgotten": [(MASK, "replaced = guess | (support == ANSWER_AI)", 1)],
    "guesses forgotten": [(MASK, "replaced = confused | (support == ANSWER_AI)", 1)],
    "handed answers forgotten": [(MASK, "replaced = guess | confused", 1)],
    "replacement read from the value": [(MASK, "replaced = p != p_pre", 1)],
    "replacement on multiple choice only": [(MASK, "replaced = mc & (guess | confused | (support == ANSWER_AI))", 1)],
    "constructed answers split too": [("via_recall = y & ~replaced & (~mc | (", "via_recall = y & ~replaced & ((", 1),
                                      (SHARE, "q_rec / np.maximum(RSP.observed(q_rec, True, fam_f), 1e-9)", 1)],
    "an extra draw": [("        if RECALL_SPLIT:  #", "        if RECALL_SPLIT and w.rng.random(n) is not None:  #", 1)],
}


def off():
    old = T.before("RECALL_SPLIT")
    for start in (0, 45):
        assert T.days(W, start=start) == T.days(old, start=start), f"from day {start}: off differs from the code before the switch"
    assert T.days(W, RECALL_SPLIT=1) != T.days(old), "on changed nothing: the comparison cannot fail"


if __name__ == "__main__":
    assert W.RECALL_SPLIT == 0, "RECALL_SPLIT is not off by default"
    off()
    print("  off: byte-identical")
    for t in TESTS:
        r = t(W)
        print(f"  {t.__name__}: pass")
        if r:
            print("    recalled share of correct answers, off / on / simulated:", *(x.round(3) for x in r))
    T.faults_caught(TESTS, FAULTS)
    print(f"RECALL SPLIT: PASS (off byte-identical; {', '.join(t.__name__ for t in TESTS)}; {len(FAULTS)} faults caught)")
