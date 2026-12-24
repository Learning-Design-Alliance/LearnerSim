"""Working-memory load, worked by hand for one learner: the elements a task poses, the room there is, and what the excess costs.

world.elements, World.capacity, the load lines of world.attempt, and world.rich_score.

THE RULE  elements   a component at a share f of its limit poses 1 + E_INNER (1 - f) elements; above f = AUTOMATED it poses none, and
                     counts .3. A formed chunk, when used, counts as one such .3 for the whole task
          added      the item's own extra elements (item_ext), but not on a chunk's route
          taken off  HINT_REMOVES with a hint and ASSIST_STEPS with worked steps, never below 0
          room       3 + .8 b + .25 per 180 school days, a year of the course counted as 360
          excess     max(0, unautomated + .3 automated - room)
          cost       GAMMA_R x excess off the response's logit; the gain times e^(-GAMMA_L x excess)

ROOM      capacity at four learners and days.
SHORT     one-component items: extra elements, a full and an ample room, the edge at AUTOMATED, hint, worked steps, both.
TASK      tasks of three components, on the worked route and on the chunk's, and what EXT_ALL_ROUTES 1 changes.
KNOWN     the shipped option R188_RED 2: worked steps add R188_RED_C x (how well each component is known) after the room is taken off, so
          spare room does not absorb it. The registry's equation leaves this term out.
RICH      rich_score's load: support takes off 2, a task class scales the elements by 2 / (1 + e^psi), and there are no extra elements.
OFF       with GAMMA_R and GAMMA_L 0 neither the extra elements nor the room change the response or the gain.
HALVED    with R188_RED 0, worked steps halve the gain on every one-component item, but in a task only on automated components.
FAULTS    each planted fault fails at least one of ROOM to RICH; the functions put back unchanged pass them all.

How the excess is read out of attempt(): the logit handed to logistic_resp with GAMMA_R 0 less that with GAMMA_R .5 is .5 x excess, and
the gain with GAMMA_L .6 over the gain with GAMMA_L 0 is e^(-.6 x excess), each pair run from the same start and the same draws. The two
must agree with the same hand-worked number. The wanted numbers are literals. Not covered: load in response times (RT_PER_ELEM, which
the switch does not remove), averaging inside a chunk in rich_score, CHUNK_1104, R407_NEW, the other R188 options, and whether
EXT_ALL_ROUTES should be on.

    python3 checks/test_overload_rule.py
"""
import copy
import inspect
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = ""
for p in (MODEL / "lab", MODEL / "emulator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402

OPTIONS = dict(EXT_ALL_ROUTES=0, R188_RED=2, R188_KNOWN=4, R188_NOHALF=1, R188_EI=0, R188_GAIN=0, R188_MOT=0, R407_NEW=0, CHUNK_1104=0,
               R55_WE=0, COND_LEVEL=0.0, CARRY_KAPPA=0.0, ABL_GROWTH_COUP=0, SPARSE_ITEMS=0, SLOPE_HET=0)
SHIPPED = {k: getattr(W, k) for k in OPTIONS}
SETTINGS = OPTIONS | dict(R188_RED=0, R188_RED_C=2.0, GAMMA_R=.5, GAMMA_L=.6, E_INNER=3.0, AUTOMATED=.75, ROLE_AUTO_LOAD=1.0,
                          ROLE_AUTO_KNOW=1.0, KN_K=12.0, ASSIST_STEPS=2, HINT_REMOVES=2, CASCADE=0.0)
W.N_LEARNERS = 4
BASE = W.build(0)
BEFORE = {k: getattr(W, k) for k in (*SETTINGS, "_attempt_direct", "elements", "rich_score", "logistic_resp")}
CAPACITY = W.World.capacity
ME = np.array([1])
SHORT = W.comp(0, 0)                                                        # no wrong idea is attached to it
TASK = next(e for e, (d, c) in enumerate(BASE.hyper) if d == 0 and len(c) == 3)
PARTS = list(BASE.hyper[TASK][1])


def put(**const):
    for k, v in (SETTINGS | const).items():
        setattr(W, k, v)


def learner(share, b, day=0, cycle=0, ext=0, chunk=False):
    """The learner ME, every limit 1 and no coupling, at these shares of the limit (one number, or one for each part of TASK)."""
    w = copy.deepcopy(BASE)
    w.rng = np.random.default_rng(5)
    w.day, w.cycle = day, cycle
    w.b[:] = b
    w.M = np.zeros_like(w.M)
    w.k_tilde[:] = 1.0
    w.theta[ME] = .5
    w.theta[1, PARTS if np.ndim(share) else SHORT] = share
    w.theta0, w.peak = w.theta.copy(), w.theta.copy()
    w.item_ext[:] = ext
    w.delta_item[:] = -20.0  # so easy that every try succeeds and the gain is never lost to a failure
    w.disc[:] = chunk
    w.pK[:], w.prof[:] = float(chunk), .9
    return w


def one_try(w, task, support, assist):
    """The logit the response is drawn from, and what the learner gains on each component."""
    seen, real = [], BEFORE["logistic_resp"]
    W.logistic_resp = lambda eta: seen.append(np.array(eta)) or real(eta)
    before = w.theta[ME[0]].copy()
    try:
        y = W.attempt(w, ME, 0, np.array([-1 if task else SHORT]), np.array([TASK if task else -1]), assist=np.array([assist]),
                      tau=np.zeros(1), support=np.array([support]))
    finally:
        W.logistic_resp = real
    assert y[0], "the try failed: the gain cannot be read"
    return float(seen[-1][0]), (w.theta[ME[0]] - before)[PARTS if task else [SHORT]]


def excess(want, share, b, hint=False, assist=False, tol=1e-9, **start):
    """The excess, read once from the response and once from the gain, is the hand-worked number."""
    run = lambda: one_try(learner(share, b, **start), np.ndim(share) > 0, W.HINT if hint else W.NONE, assist)  # noqa: E731
    gr, gl = W.GAMMA_R, W.GAMMA_L
    W.GAMMA_R, W.GAMMA_L = 0.0, 0.0
    logit, gain = run()
    W.GAMMA_R = .5
    logit_r, _ = run()
    W.GAMMA_R, W.GAMMA_L = 0.0, .6
    _, gain_l = run()
    W.GAMMA_R, W.GAMMA_L = gr, gl
    assert (gain > 0).all(), "nothing was gained: the comparison is empty"
    assert abs((logit - logit_r) - .5 * want) <= tol, f"response: excess {(logit - logit_r) / .5}, want {want}"
    assert np.all(np.abs(gain_l / gain - np.exp(-.6 * want)) <= tol), f"gain: excess {-np.log(gain_l / gain) / .6}, want {want}"


# ------------------------------------------------------------------------------------------------------ worked by hand
def room():
    put()
    #  b, school day, year, room
    for b, day, cycle, want in ((0, 0, 0, 3.0), (1, 90, 0, 3.925), (-1, 180, 0, 2.45), (-2, 0, 1, 1.9)):  # 3 - 1.6 + .25 x 360 / 180
        assert np.all(np.abs(learner(.5, b, day=day, cycle=cycle).capacity() - want) < 1e-12), (b, day, cycle)


def short():
    put()
    excess(2.3, .5, -1, ext=2)                # 1 + 3 x .5 + 2 = 4.5; room 2.2
    excess(1.3, .5, -1, ext=1)
    excess(1.375, .5, 0, ext=2, day=90)       # room 3.125
    excess(0, .5, 1)                          # 2.5 in a room of 3.8
    excess(3.05, .25, -1, ext=2)              # 1 + 3 x .75 + 2 = 5.25
    excess(1.55, .75, -1, ext=2)              # at the edge it is not yet automated: 1.75 + 2
    excess(.1, .8, -1, ext=2)                 # automated: .3 + 2
    excess(.3, .5, -1, ext=2, hint=True)      # 4.5 - 2
    excess(.3, .5, -1, ext=2, assist=True)    # 4.5 - 2
    excess(.5, .5, -3.75, ext=2, hint=True, assist=True)  # 4.5 - 2 - 2 in a room of 0
    excess(.3, .8, -3.75, ext=1, hint=True)   # 1 - 2 stops at 0; the .3 stays
    excess(.3, .8, -3.75, ext=1, assist=True)


def task():
    put()
    parts = (.5, .75, .8)                     # 2.5, 1.75, and .3
    excess(3.35, parts, -1, ext=1)            # 2.5 + 1.75 + 1 + .3 = 5.55; room 2.2
    excess(1.35, parts, -1, ext=1, assist=True)
    excess(2.35, parts, -1)
    excess(1.2, (.8, .5, .9), -1.375)         # 2.5, and two of .3, in a room of 1.9
    excess(.3, parts, -3.75, ext=2, chunk=True)    # one element of .3, the extra ones skipped, in a room of 0
    excess(.3, (.8, .9, .9), -3.75, chunk=True)    # one element, however many parts are automated
    excess(.3, (.5, .5, .5), -3.75, chunk=True)
    excess(0, parts, -1, ext=2, chunk=True)
    put(EXT_ALL_ROUTES=1)
    excess(2.3, parts, -3.75, ext=2, chunk=True)   # 2 + .3
    excess(.1, parts, -1, ext=2, chunk=True)       # 2.3 in a room of 2.2
    excess(3.35, parts, -1, ext=1)                 # the worked route is as before


def known():
    put(R188_RED=2)
    #  how well a component is known: 1 / (1 + e^(-12 (f - .75))): .04742587317756 at .5, .5 at .75, .64565630622579 at .8
    excess(.3 + 2 * .04742587317756, .5, -1, ext=2, assist=True)
    excess(2 * .04742587317756, .5, 1, assist=True)            # .5 in a room of 3.8: the spare 3.3 absorbs nothing
    excess(2.3, .5, -1, ext=2)                                 # no worked steps, no such load
    excess(1.35 + 2 * 1.19308217940335, (.5, .75, .8), -1, ext=1, assist=True)  # the sum over the three parts
    excess(2 * 1.19308217940335, (.5, .75, .8), -1, assist=True, chunk=True)    # the parts count one by one on the chunk's route too
    put(R188_RED=2, R188_RED_C=32.0)                           # as shipped
    excess(1.51762794168213, .5, 1, assist=True)


def rich():
    put()

    def cost(want, b, support=False, psi=None):
        out = []
        for W.GAMMA_R in (0.0, .5):
            w = learner((.5, .25, .8), b, ext=2)
            w.psi[:] = 0.0 if psi is None else psi
            out.append(float(W.rich_score(w, ME, PARTS, 0, support=support, task_class=None if psi is None else 0)[0]))
        assert abs(out[0] - out[1] - .5 * want) < 1e-9, f"excess {(out[0] - out[1]) / .5}, want {want}"
    cost(3.85, -1)                                             # 2.5 + 3.25 + .3 = 6.05; no extra elements; room 2.2
    cost(1.85, -1, support=True)
    cost(.975, -1, psi=1.09861228866811)                       # e^psi = 3: half of 5.75, + .3
    cost(1.175, -3.75, support=True, psi=1.09861228866811)     # 2.875 - 2 + .3 in a room of 0
    cost(3.85, -1, psi=0.0)
    cost(0, 5)


HAND = (room, short, task, known, rich)


def restore():
    for k, v in BEFORE.items():
        setattr(W, k, v)
    W.World.capacity = CAPACITY


def holds(check):
    try:
        check()
    except AssertionError:
        return False
    finally:
        restore()
    return True


def test_hand():
    for check in HAND:
        try:
            check()
        finally:
            restore()


def test_shipped_form():
    """The options held fixed here are the shipped ones; all but KNOWN then set R188_RED 0, the registry's equation."""
    assert SHIPPED == OPTIONS, {k: (SHIPPED[k], v) for k, v in OPTIONS.items() if SHIPPED[k] != v}


def test_switched_off():
    put(GAMMA_R=0.0, GAMMA_L=0.0)
    for share in (.5, (.5, .75, .8)):
        free, full = (one_try(learner(share, 1, ext=ext), np.ndim(share) > 0, W.NONE, False) for ext in (0, 9))
        assert free[0] == full[0] and np.array_equal(free[1], full[1])
        W.World.capacity = lambda w: np.zeros(len(w.b))
        none = one_try(learner(share, 1), np.ndim(share) > 0, W.NONE, False)
        W.World.capacity = CAPACITY
        assert free[0] == none[0] and np.array_equal(free[1], none[1])
    put()
    free, full = (one_try(learner(.5, 1, ext=ext), False, W.NONE, False) for ext in (0, 9))
    assert free[0] > full[0] and free[1][0] > full[1][0], "with the load on, the extra elements cost nothing: the comparison is empty"


def test_halved():
    #  the shares, R188_RED, and the gain with worked steps over the gain without, on each component; no load is counted
    for share, red, want in ((.5, 0, [.5]), (.8, 0, [.5]), ((.5, .75, .8), 0, [1, 1, .5]), (.8, 2, [1]), ((.5, .75, .8), 2, [1, 1, 1])):
        put(R188_RED=red, GAMMA_R=0.0, GAMMA_L=0.0)
        alone, helped = (one_try(learner(share, 1), np.ndim(share) > 0, W.NONE, a)[1] for a in (False, True))
        assert np.all(np.abs(helped / alone - want) < 1e-6), (share, red, helped / alone)


# ------------------------------------------------------------------------------------------------------ planted faults
FAULTS = {  # name: (function, text, replacement); the text must be found once
    "room falls with b": ("capacity", "return 3.0 + 0.8 * self.b", "return 3.0 - 0.8 * self.b"),
    "room does not grow": ("capacity", "return 3.0 + 0.8 * self.b + 0.25 *", "return 3.0 + 0.8 * self.b + 0.0 *"),
    "a year of 180 days": ("capacity", "return 3.0 + 0.8 * self.b + 0.25 * (self.day + 360",
                           "return 3.0 + 0.8 * self.b + 0.25 * (self.day + 180"),
    "elements grow with the share, short": ("elements", "np.maximum(0, 1 - frac))\n    route", "frac)\n    route"),
    "elements grow with the share, task": ("elements", "np.maximum(0, 1 - frac)).sum(1)", "frac).sum(1)"),
    "automated components still pose elements": ("elements", "np.where(auto, 0, 1 + E_INNER * np.maximum(0, 1 - frac)).sum(1)",
                                                 "(1 + E_INNER * np.maximum(0, 1 - frac)).sum(1)"),
    "a chunk poses every element": ("elements", "np.where(ch, 0, inner)", "inner"),
    "a chunk counts each automated part": ("elements", "np.where(ch, 1, auto.sum(1))", "auto.sum(1)"),
    "extra elements dropped": ("_attempt_direct", "np.where(route, 0, w.item_ext[item])", "0"),
    "extra elements on every route": ("_attempt_direct", "np.where(route, 0, w.item_ext[item])", "w.item_ext[item]"),
    "extra elements on the chunk's route only": ("_attempt_direct", "np.where(route, 0, w.item_ext[item])",
                                                 "np.where(route, w.item_ext[item], 0)"),
    "EXT_ALL_ROUTES ignored": ("_attempt_direct", "if EXT_ALL_ROUTES else", "if False else"),
    "automated components count in full": ("_attempt_direct", "un - ASSIST_STEPS), un) + 0.3 * n_auto", "un - ASSIST_STEPS), un) + n_auto"),
    "worked steps go below 0": ("_attempt_direct", "np.maximum(0, un - ASSIST_STEPS)", "un - ASSIST_STEPS"),
    "worked steps take nothing off": ("_attempt_direct", "np.maximum(0, un - ASSIST_STEPS)", "un"),
    "a hint takes nothing off": ("_attempt_direct", "p, overload, q_rec = p_of(np.where(hinted, np.maximum(0, n_un - HINT_REMOVES), n_un)",
                                 "p, overload, q_rec = p_of(n_un"),
    "spare room pays back": ("_attempt_direct", "over = np.maximum(0.0, load - cap)", "over = load - cap"),
    "room added": ("_attempt_direct", "over = np.maximum(0.0, load - cap)", "over = np.maximum(0.0, load + cap)"),
    "the excess helps the response": ("_attempt_direct", "eta0 - GAMMA_R * over", "eta0 + GAMMA_R * over"),
    "the excess leaves the gain": ("_attempt_direct", "* np.exp(-GAMMA_L * overload)\n                * ~guess", "\n                * ~guess"),
    "the known steps count before the room": ("_attempt_direct", "R188_RED == 1", "R188_RED == 2"),
    "the known steps load everyone": ("_attempt_direct", "R188_RED_C * kstep * assist", "R188_RED_C * kstep"),
    "rich: spare room pays back": ("rich_score", "np.maximum(0.0, un_eff + 0.3 * n_auto - w.capacity()[idx])",
                                    "un_eff + 0.3 * n_auto - w.capacity()[idx]"),
    "rich: support takes nothing off": ("rich_score", "np.maximum(0, n_un - 2) if support", "n_un if support"),
    "rich: psi turned round": ("rich_score", "np.exp(w.psi", "np.exp(-w.psi"),
}


def plant(name, old="", new=""):
    """world's function `name` with old replaced by new, run in world's own namespace."""
    src = inspect.getsource(CAPACITY if name == "capacity" else BEFORE[name])
    if old and src.count(old) != 1:  # not an AssertionError: a stale fault must not pass as a caught one
        raise ValueError(f"{name}: {src.count(old)} times: {old!r}")
    made = {}
    exec(compile(inspect.cleandoc("\n" + src.replace(old, new) if old else "\n" + src), f"<{name}>", "exec"), W.__dict__, made)
    setattr(W.World if name == "capacity" else W, name, *made.values())


def test_faults():
    for name, (function, old, new) in FAULTS.items():
        by = []
        for check in HAND:
            plant(function, old, new)
            if not holds(check):
                by.append(check.__name__.upper())
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")
    for check in HAND:
        for function in ("capacity", "elements", "_attempt_direct", "rich_score"):
            plant(function)
        assert holds(check), f"{check.__name__} fails with no fault planted"


if __name__ == "__main__":
    test_shipped_form()
    test_hand()
    for test in (test_switched_off, test_halved):
        try:
            test()
        finally:
            restore()
    test_faults()
    print("OVERLOAD RULE: PASS (hand-worked room, elements, routes, hints, worked steps, rich tasks; switch off; every fault caught)")
