"""Self-concept from comparison, worked by hand: a learner's standing, and one week's change in what they think of themselves.

The self-concept part of world.weekly_beliefs, and world.sc_residual.

THE RULE  Each week, in each taught subject, the learner's accuracy in practice is put in SDs from the mean twice: among their class
          (z) and among the cohort (zc). Their standing is  zs = LAM z + (1 - LAM) zc.  With own = zs in the subject, far = the mean
          zs of the two subjects of the other family, near = zs in the paired subject (maths with science, verbal with history):
              self-concept  +=  RHO_SELF x (S x (own + SIGMA x residual) - self-concept)
                                - S x RHO_SELF x (A x (far - own) - C x (near - own))
          The residual is a fixed part of the learner: sqrt(PHI) x general + sqrt(PSI) x family + sqrt(1 - PHI - PSI) x subject; each
          part drifts weekly as an AR(1) with time constant TAU weeks, on a stream of its own. A learner who did not practise all
          four subjects that week is not moved. Left alone, self-concept settles at
              S x (own + SIGMA x residual - A x (far - own) + C x (near - own)).
          A second copy without the residual (f_bach) is kept for the value rule. Before v8e2 the rule was
              self-concept += RHO_SELF x (z - self-concept) - KAPPA_SELF x (far - z) + KAPPA_NEAR x (near - z).

STANDING  eight learners in two classes, accuracies chosen so that every SD is .15, .2 or .25 (cohort means .5, .5, .5, .4): at LAM .25 each standing is one of
          +/-1.3, +/-.4, +/-.1. A ninth learner (number 4) did nothing and counts nowhere.
WEEK      the 32 new self-concepts at RHO_SELF .1, S .57, SIGMA 2, A .4, C .5, residual fixed; the first is worked out beside it.
          At C 0, the release value, the near term is gone. The copy without the residual.
GATE      a learner without one subject this week is not moved in any; the ninth learner is not moved.
SETTLES   a self-concept at S x (...) stays there; one elsewhere closes a tenth of the gap each week (two weeks: .81 of it left).
DRIFT     at TAU 1 / ln 2 each part keeps half and takes sqrt(.75) of a new draw; the residual is rebuilt before the week's update
          reads it; the family part is read through the lower subject of each pair. At TAU 36: .9726044771.
OLD       the rule before v8e2 (class standing only), and the SC_V7W form (LAM .45, A .296, C .062, SIGMA 1, S 1), four cells each.
APART     one learner far from seven equal ones: 2.6457513 SDs above the cohort, 1.7320508 above the class (a mean, not a median; no cap).
ORDER     value's update already sees the week's new self-concept; goals and belonging read the class standing, not zs.
OFF RUN   no named off state exists. Three settings of constants each equal, byte for byte over a short whole run (40 learners,
          11 school days), the code with a term cut: V8E2_A 0 (C is 0 already): no far or near term; V8E2_LAM 0: no class standing;
          RHO_SELF 0: no weekly update of self-concept at all. V8E2_A 0 with V8E2_LAM 0 is the registry's null, no comparison: it equals
          the code without the class standing, the far and near terms and the wait for the other subjects (that wait stays in the
          code, and no learner met it in this run). In all of them the residual is still drawn and still drifts.
FAULTS    each fault planted in world.py's source fails at least one of the above; an unchanged copy passes them all.

The standings divide by an SD + 1e-6, so the self-concepts allow 5e-6.
Not covered: the size of any constant; the age terms (V8F_AF 4, optimism: test_age_rule.py); FAMILY_FORM; what else the week does
(value, goals, belonging); the falls after failure (attribution); whether learners compare like this.

    python3 checks/test_self_concept_rule.py
"""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = ""
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from checks import source_variant  # noqa: E402  (model/checks.py)

SRC = (MODEL / "world.py").read_text()
N = 9
P = [0, 1, 2, 3, 5, 6, 7, 8]  # the eight planted learners; learner 4 does nothing all week
DEFAULTS = dict(RHO_SELF=.10, KAPPA_SELF=.15, KAPPA_NEAR=.05, V8E2=1, V8E2_LAM=.5, V8E2_SIGMA=2.0, V8E2_TAU=36.0, V8E2_S=.57, V8E2_A=.4,
                V8E2_C=0.0, V8E2_PHI=.15, V8E2_PSI=0.0, SC_V7W=0, SC_LAMBDA=.45, SC_A=.296, SC_C=.062, SC_SIGMA=1.0, SC_SCALE=1.0,
                SC_RESID_TAU=0.0, SC_PHI=.4, SC_PSI=0.0, V8F=1, V8F_AF=0, V8E=0, V8E4=1, V8E5=1, VALUE_UNITS=1, EXT_TRANSIENT=0, FAMILY_FORM=0)
# the hand cases: class and cohort standing weighted unequally, a near term, and no drift
SETTINGS = DEFAULTS | dict(N_LEARNERS=N, CLASS_SIZE=5, V8E2_LAM=.25, V8E2_C=.5, V8E2_TAU=0.0)
OLD_STACK = dict(V8F_AF=0, V8F=0, V8E5=0, VALUE_UNITS=0, V8E4=0, V8E2=0, V8E=0, EXT_TRANSIENT=0)

# accuracy this week, by planted learner: the first four in class 0, the last four (learners 5-8) in class 1; subjects maths, science, verbal, history
ACC = np.array([[.15, .45, .85, .05], [.15, .85, .55, .45], [.45, .45, .55, .45], [.45, .85, .85, .05],
                [.55, .15, .45, .35], [.55, .55, .15, .75], [.85, .15, .15, .75], [.85, .55, .45, .35]])
# maths:   class means .3 and .7, SD .15 in each; cohort mean .5, SD sqrt(.15^2 + .2^2) = .25
#          .15: z -1, zc -1.4, zs -.25 - 1.05 = -1.3     .45: z 1, zc -.2, zs .1     .55: z -1, zc .2, zs -.1     .85: 1.3
# science: class means .65 and .35, SD .2; cohort .5, SD sqrt(.2^2 + .15^2) = .25
#          .45: z -1, zc -.2, zs -.4     .85: 1.3     .15: -1.3     .55: z 1, zc .2, zs .4
# verbal as maths with the classes exchanged (.55: -.1, .85: 1.3, .15: -1.3, .45: .1)
# history as science with the classes exchanged and everyone .1 lower (cohort mean .4): .05: -1.3, .45: .4, .35: -.4, .75: 1.3
ZS = np.array([[-1.3, -.4, 1.3, -1.3], [-1.3, 1.3, -.1, .4], [.1, -.4, -.1, .4], [.1, 1.3, 1.3, -1.3],
               [-.1, -1.3, .1, -.4], [-.1, .4, -1.3, 1.3], [1.3, -1.3, -1.3, 1.3], [1.3, .4, .1, -.4]])
BETA = np.array([[-.3, -.25, -.2, -.15], [-.2, -.15, -.1, -.05], [-.1, -.05, 0, .05], [0, .05, .1, .15],
                 [.1, .15, .2, .25], [.2, .25, .3, .35], [.3, .35, .4, .45], [.4, .45, .5, .55]])
RESID = np.array([[-1.5, 1, 0, -1], [0, -1, 1.5, .5], [1.5, .5, -.5, -1.5], [-.5, -1.5, 1, 0],
                  [1, 0, -1, 1.5], [-1, 1.5, .5, -.5], [.5, -.5, -1.5, 1], [-1.5, 1, 0, -1]])
SHADOW = np.array([[.5, .6, .7, .8], [.4, .5, .6, .7], [.3, .4, .5, .6], [.2, .3, .4, .5],
                   [.1, .2, .3, .4], [0, .1, .2, .3], [-.1, 0, .1, .2], [-.2, -.1, 0, .1]])
# new = .9 x old + .057 own + .114 residual - .0228 (far - own) + .0285 (near - own)
# learner 0, maths: own -1.3, far (1.3 - 1.3) / 2 = 0, near -.4:  -.27 - .0741 - .171 - .02964 + .02565 = -.51909
# learner 0, verbal: own 1.3, far (-1.3 - .4) / 2 = -.85, near -1.3:  -.18 + .0741 + 0 + .04902 - .0741 = -.13098
NEW = np.array([[-.51909, -.16857, -.13098, -.25926], [-.21306, -.22278, .08727, .02967], [.07131, -.00909, -.04731, -.10491],
                [-.01482, -.05646, .21768, .0894], [.16524, .06888, .07569, .39429], [.07227, .41367, .29394, .28422],
                [.35664, .22836, .15936, .54864], [.27051, .57999, .42435, .34395]])
NEW_C0 = np.array([[-.54474, -.14292, -.05688, -.33336], [-.28716, -.14868, .07302, .04392], [.08556, -.02334, -.06156, -.09066],
                   [-.04902, -.02226, .29178, .0153], [.19944, .03468, .08994, .38004], [.05802, .42792, .21984, .35832],
                   [.43074, .15426, .08526, .62274], [.29616, .55434, .4386, .3297]])  # the same without the last term
# the copy without the residual: .9 x old + .057 own - .0228 (far - own) + .0285 (near - own)
# learner 0, maths: .45 - .0741 - .02964 + .02565 = .37191
NEW_SHADOW = np.array([[.37191, .48243, .67902, .70974], [.32694, .47622, .54627, .64767], [.26031, .33891, .45969, .56109],
                       [.22218, .33954, .37368, .4044], [.05124, .11388, .27969, .35829], [.00627, .10767, .14694, .29622],
                       [-.06036, -.02964, .06036, .20964], [-.09849, -.02901, -.02565, .05295]])


def near(got, want, tol=5e-6):
    return np.shape(got) == np.shape(want) and bool(np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol))


def world(M, shadow=True):
    w = M.build(0)
    w.cls = np.array([0, 0, 0, 0, 1, 1, 1, 1, 1])  # learner 4, in class 1, is the one who does nothing
    w.beta[:] = 7.0  # what an untaught subject or the ninth learner would show if it were read
    w.beta[P, :4] = BETA
    if getattr(w, "sc_resid", None) is not None:
        w.sc_resid[:] = 3.0
        w.sc_resid[P, :4] = RESID
    if shadow:
        w.f_bach[:] = -7.0
        w.f_bach[P, :4] = SHADOW
    practise(w)
    return w


def practise(w):
    w.week_n[:], w.week_correct[:] = 0, 0
    w.week_n[P, :4] = np.array([20, 40, 20, 40, 20, 40, 40, 20])[:, None]  # 3 of 20 and 6 of 40 are the same accuracy
    w.week_correct[P, :4] = np.round(ACC * w.week_n[P, :4])
    w.week_correct[4] = 5  # right answers with no attempts: not a week of practice


def week(M):
    w = world(M)
    was = w.beta.copy()
    M.weekly_beliefs(w)
    assert near(w.beta[P, :4], NEW) and near(w.f_bach[P, :4], NEW_SHADOW)
    assert (w.beta[4] == 7).all() and (w.beta[:, 4:] == was[:, 4:]).all() and (w.f_bach[4] == -7).all() and (w.f_bach[:, 4:] == -7).all()
    assert not w.week_n.any() and not w.week_correct.any()  # the week's tallies start again
    M.V8E2_C = 0.0
    w = world(M)
    M.weekly_beliefs(w)
    assert near(w.beta[P, :4], NEW_C0)


def standing(M):
    """The standings alone: with the old self-concept at 0, no residual, A 0 and C 0, the new one is .1 x .57 x zs."""
    M.V8E2_A, M.V8E2_C = 0.0, 0.0
    w = world(M)
    w.beta[:], w.sc_resid[:] = 0, 0
    M.weekly_beliefs(w)
    assert near(w.beta[P, :4], .057 * ZS, 1e-6)
    M.V8E2_LAM = 1.0  # the class alone: every learner is 1 SD from the class mean
    w = world(M)
    w.beta[:], w.sc_resid[:] = 0, 0
    M.weekly_beliefs(w)
    assert near(w.beta[P, :4], .057 * np.array([[-1, -1, 1, -1], [-1, 1, -1, 1], [1, -1, -1, 1], [1, 1, 1, -1]] * 2), 1e-6)
    M.V8E2_LAM = 0.0  # the cohort alone: (accuracy - .5) / .25
    w = world(M)
    w.beta[:], w.sc_resid[:] = 0, 0
    M.weekly_beliefs(w)
    assert near(w.beta[P, :4], .057 * (ACC - [.5, .5, .5, .4]) / .25, 1e-6)


def gate(M):
    w = world(M)
    w.week_n[2, 1] = 0  # learner 2 did no science
    M.weekly_beliefs(w)
    assert near(w.beta[2, :4], BETA[2], 0) and near(w.f_bach[2, :4], SHADOW[2], 0) and (w.beta[4] == 7).all()
    assert not np.isnan(w.beta).any()
    # the others' science standing is now read without learner 2 (class 0 and the cohort have new means and SDs), the rest as before
    rest = [0, 1, 3, 4, 5, 6, 7]
    assert near(w.beta[P][rest][:, [0, 2, 3]], NEW[rest][:, [0, 2, 3]], .04) and not near(w.beta[[0, 1, 3], 1], NEW[[0, 1, 3], 1], 1e-4)
    assert near(w.beta[P[4:], 0], NEW[4:, 0], .01) and not near(w.beta[P[4:], 0], NEW[4:, 0])


def settles(M):
    # .57 x (own + 2 residual - .4 (far - own) + .5 (near - own)); learner 0, maths: .57 x (-1.3 - 3 - .52 + .45) = -2.4909
    # learner 3, history: own -1.3, residual 0, far (.1 + 1.3) / 2 = .7, near 1.3: .57 x (-1.3 - .8 + 1.3) = -.456
    w = world(M)
    w.beta[0, 0], w.beta[3, 3] = -2.4909, -.456
    M.weekly_beliefs(w)
    assert near(w.beta[[0, 3], [0, 3]], [-2.4909, -.456]) and near(w.beta[1:3, :4], NEW[1:3])
    w = world(M)
    for _ in range(2):
        practise(w)
        M.weekly_beliefs(w)
    # from -.3: -2.4909 + .81 x 2.1909; from .15: -.456 + .81 x .606
    assert near(w.beta[[0, 3], [0, 3]], [-.716271, .03486])


class Parts:
    """The residual's stream: standard normals of the shapes asked for, planted."""

    def __init__(self, g, u, b):
        self.left = [np.array(g, float)[:, None], np.array(u, float), np.array(b, float)]

    def standard_normal(self, shape):
        out = self.left.pop(0)
        assert out.shape == shape, f"{shape} asked for where {out.shape} was planned"
        return out


def drift(M):
    M.V8E2_TAU, M.V8E2_PHI = 1.4426950409, .36  # each part keeps exp(-ln 2) = .5; the residual is .6 general + .8 subject
    z9, z96 = np.zeros(9), np.zeros((9, 6))
    w = world(M)
    w.sc_g[:], w.sc_u[:], w.sc_b[:] = 0, 0, 5.0
    w.sc_g[0], w.sc_u[0, :4], eg, eu = 2, (0, 2, 4, -2), z9.copy(), z96.copy()
    eg[1], eu[2, :4] = 1, (1, -1, 2, 0)
    w.sc_rng = Parts(eg, eu, z96)
    M.weekly_beliefs(w)
    assert not w.sc_rng.left  # three draws: general, subject, family
    # learner 0: general 2 -> 1, subject (0, 2, 4, -2) -> (0, 1, 2, -1): .6 + .8 x that. Learner 1: general 0 -> .8660254: .5196152.
    # learner 2: subject 0 -> .8660254 x (1, -1, 2, 0): .6928203 x that. The family part, 5 -> 2.5, has no weight.
    resid = np.zeros((9, 6))
    resid[0], resid[1], resid[2, :4] = (.6, 1.4, 2.2, -.2, .6, .6), .5196152423, (.6928203230, -.6928203230, 1.3856406461, 0)
    assert near(w.sc_resid, resid, 1e-9) and near(w.sc_g[:3, 0], [1, .8660254038, 0], 1e-9) and near(w.sc_b, np.full((9, 6), 2.5), 1e-9)
    assert near(w.beta[P, :4], NEW + .114 * (resid[P, :4] - RESID))  # the week's update reads the residual after its drift
    M.V8E2_PHI, M.V8E2_PSI = .36, .64  # general and family only: .6 general + .8 family, the family's number kept under maths and verbal
    w = world(M)
    w.sc_g[:], w.sc_u[:], w.sc_b[:] = 0, 9.0, 0
    w.sc_b[4] = (2, 7, 4, 7, 6, 8)  # the residual is kept for every learner, practising or not
    w.sc_g[4] = 1
    w.sc_rng = Parts(z9, z96, z96)
    M.weekly_beliefs(w)
    assert near(w.sc_resid[4], [1.1, 1.1, 1.9, 1.9, 2.7, 3.5], 1e-9) and near(M.sc_residual(w), w.sc_resid, 0)
    M.V8E2_TAU = 36.0
    w = world(M)
    w.sc_g[:] = 1
    w.sc_rng = Parts(np.full(9, 2.0), z96, z96)
    M.weekly_beliefs(w)
    assert near(w.sc_g, np.full((9, 1), .9726044771 + 2 * .2324661934), 1e-9)  # exp(-1 / 36) and sqrt(1 - exp(-2 / 36))
    M.V8E2_TAU = 0.0
    w = world(M)
    w.sc_rng = None  # no drift: the stream is not touched
    M.weekly_beliefs(w)


def old(M):
    for k, v in OLD_STACK.items():
        setattr(M, k, v)
    w = world(M, shadow=False)  # the class alone: every standing is +/-1
    M.weekly_beliefs(w)
    # .9 x old + .1 z - .15 (far - z) + .05 (near - z)
    #   learner 0, maths: -.27 - .1 - .15 x 1 + 0          learner 0, verbal: -.18 + .1 - .15 x -2 + .05 x -2
    #   learner 3, history: .135 - .1 - .15 x 2 + .05 x 2  learner 6, science: .315 - .1 - .15 x 1 + .05 x 2
    assert near(w.beta[[0, 0, 3, 7], [0, 2, 3, 1]], [-.52, .12, -.165, .165])  # the seventh planted learner is number 7
    assert (w.beta[4] == 7).all() and (w.beta[:, 4:] == 7).all()
    M.SC_V7W = 1  # zs = .45 z + .55 zc: learner 0 at -1.22, -.56, 1.22, -1.22
    w = world(M, shadow=False)
    M.weekly_beliefs(w)
    # .9 x old + .1 (own + residual) - .0296 (far - own) + .0062 (near - own)
    #   maths: -.27 - .122 - .15 - .0296 x 1.22 + .0062 x .66          verbal: -.18 + .122 + 0 - .0296 x -2.11 + .0062 x -2.44
    #   learner 6 at 1.22, -1.22, -1.22, 1.22; science (residual -.5): .315 - .122 - .05 - .0296 x 1.22 + .0062 x 2.44
    #   learner 6, history (residual 1): .405 + .122 + .1 - .0296 x -1.22 + .0062 x -2.44
    assert near(w.beta[[0, 0, 7, 7], [0, 2, 1, 3]], [-.57402, -.010672, .122016, .647984])


def apart(M):
    M.V8E2_A, M.V8E2_C = 0.0, 0.0
    # accuracy .2, and .6 for learner 3. Class 0: mean .3, SD sqrt(.03). Cohort: mean .25, SD sqrt(.0175). Class 1: all alike.
    for lam, zs in ((1.0, [-.5773503, -.5773503, -.5773503, 1.7320508, 0, 0, 0, 0]), (0.0, [-.3779645] * 3 + [2.6457513] + [-.3779645] * 4)):
        M.V8E2_LAM = lam
        w = world(M)
        w.week_correct[P, :4] = np.where(np.array(P) == 3, .6, .2)[:, None] * w.week_n[P, :4]
        w.beta[:], w.sc_resid[:] = 0, 0
        M.weekly_beliefs(w)
        assert near(w.beta[P, :4], .057 * np.array(zs)[:, None] * np.ones(4))


def order(M):
    seen = {}
    M.value_update = lambda w: seen.update(beta=w.beta.copy())
    M.weekly_belonging = lambda w, z: seen.update(z=z.copy())
    M.GOAL_DECAY, M.GOAL_CLIMATE, M.WA_SPREAD, M.GOAL_FAIL = 0.0, 0.0, 0.0, .5
    w = world(M)
    w.goal_state[:] = 0
    M.weekly_beliefs(w)
    z = np.array([[-1, -1, 1, -1], [-1, 1, -1, 1], [1, -1, -1, 1], [1, 1, 1, -1]] * 2)  # SDs from the class mean
    assert near(seen["beta"][P, :4], NEW) and near(seen["z"][P, :4], z, 1e-4) and not seen["z"][4].any()
    assert near(w.goal_state[P, :4, M.MAP], -.5 * (z < 0), 1e-4)


CHECKS = (standing, week, gate, settles, drift, old, apart, order)
OTHERS = ("value_update", "weekly_belonging", "GOAL_DECAY", "GOAL_CLIMATE", "WA_SPREAD", "GOAL_FAIL")  # what ORDER replaces


# ------------------------------------------------------------------------------------------------------------- faults
def planted(fn, *edits):
    """world.py with these edits, each made once inside function fn."""
    a = SRC.index(f"\ndef {fn}(")
    b = SRC.index("\ndef ", a + 1)
    body = SRC[a:b]
    for old_, new in edits:
        if body.count(old_) != 1:
            raise ValueError(f"{fn}: the edit matches {body.count(old_)} times: {old_!r}")
        body = body.replace(old_, new)
    return source_variant("world", ((SRC[a:b], body),), "selfc")


ZMIX = "        zs = lam * z + (1 - lam) * zc\n"
PICK = "        own, other, nb = zs[ok, d], zs[ok][:, far].mean(1), zs[ok, near]\n"
COMPARE = "\n                              - scale * (k_far * (other - own) - k_near * (nb - own)))\n"
UP = "            w.beta[ok, d] += (RHO_SELF * (scale * target - w.beta[ok, d])" + COMPARE
SHADOW_UP = ("                w.f_bach[ok, d] += (RHO_SELF * (scale * own - w.f_bach[ok, d])\n"
             "                                    - scale * (k_far * (other - own) - k_near * (nb - own)))\n")
OLD_UP = "            w.beta[ok, d] += RHO_SELF * (own - w.beta[ok, d]) - k_far * (other - own) + k_near * (nb - own)\n"
ARG = "(V8E2_LAM, V8E2_A, V8E2_C, v8e2_sigma(w), V8E2_S, V8E2_TAU) if V8E2 else"
DRIFT_G = "        w.sc_g = rho_r * w.sc_g + np.sqrt(1 - rho_r ** 2) * g_sc.standard_normal(w.sc_g.shape)\n"
RESID_LINE = "        w.sc_resid = sc_residual(w)\n    zs = z"
PARTS = ("    return (np.sqrt(phi) * w.sc_g + np.sqrt(psi) * w.sc_b[:, sc_group()]\n"
         "            + np.sqrt(max(0.0, 1 - phi - psi)) * w.sc_u)\n")
BELIEFS = {
    "the number right, not the share": [("w.week_correct / np.maximum(w.week_n, 1)", "w.week_correct / 20")],
    "no attempts counts as none right": [("acc = np.where(have, w.week_correct / np.maximum(w.week_n, 1), np.nan)", "acc = w.week_correct / np.maximum(w.week_n, 1)")],
    "the class is the cohort": [("                m = w.cls == c\n", "                m = w.cls >= 0\n")],
    "class standing not in SDs": [("                z[m] = (a - mu) / sd\n", "                z[m] = (a - mu)\n")],
    "class standing not centred": [("                z[m] = (a - mu) / sd\n", "                z[m] = a / sd\n")],
    "cohort standing not in SDs": [("zc = (acc - np.nanmean(acc, 0)) / (np.nanstd(acc, 0) + 1e-6)", "zc = (acc - np.nanmean(acc, 0))")],
    "cohort standing over all subjects at once": [("zc = (acc - np.nanmean(acc, 0)) / (np.nanstd(acc, 0) + 1e-6)", "zc = (acc - np.nanmean(acc)) / (np.nanstd(acc) + 1e-6)")],
    "LAM weighs the cohort": [(ZMIX, "        zs = (1 - lam) * z + lam * zc\n")],
    "class standing only": [(ZMIX, "        zs = z\n")],
    "cohort standing only": [(ZMIX, "        zs = zc\n")],
    "the two standings added": [(ZMIX, "        zs = z + zc\n")],
    "A and C exchanged": [(ARG, ARG.replace("V8E2_A, V8E2_C", "V8E2_C, V8E2_A"))],
    "SIGMA and S exchanged": [(ARG, ARG.replace("v8e2_sigma(w), V8E2_S", "V8E2_S, v8e2_sigma(w)"))],
    "the older module's constants": [(ARG, ARG.replace(" if V8E2 else", " if False else"))],
    "A not scaled by RHO_SELF": [("k_far, k_near = a_far * RHO_SELF, c_near * RHO_SELF", "k_far, k_near = a_far, c_near * RHO_SELF")],
    "C not scaled by RHO_SELF": [("k_far, k_near = a_far * RHO_SELF, c_near * RHO_SELF", "k_far, k_near = a_far * RHO_SELF, c_near")],
    "the old constants exchanged": [("k_far, k_near = KAPPA_SELF, KAPPA_NEAR", "k_far, k_near = KAPPA_NEAR, KAPPA_SELF")],
    "near and far exchanged": [(PICK, "        own, nb, other = zs[ok, d], zs[ok][:, far].mean(1), zs[ok, near]\n")],
    "far is every other subject": [("far = [o for o in TAUGHT if o not in (d, near)]", "far = [o for o in TAUGHT if o != d]")],
    "far includes the subject itself": [("far = [o for o in TAUGHT if o not in (d, near)]", "far = [o for o in TAUGHT if o != near]")],
    "far added up, not averaged": [(PICK, PICK.replace("zs[ok][:, far].mean(1)", "zs[ok][:, far].sum(1)"))],
    "the first far subject only": [(PICK, PICK.replace("zs[ok][:, far].mean(1)", "zs[ok][:, far[0]]"))],
    "own standing from another subject": [(PICK, PICK.replace("own, other, nb = zs[ok, d],", "own, other, nb = zs[ok, near],"))],
    "the first learners' standing": [(PICK, PICK.replace("zs[ok, d],", "zs[:ok.sum(), d],"))],
    "the unpaired family is near": [("        near = family()[d]\n", "        near = (d + 2) % 4\n")],
    "a learner missing a far subject is moved": [("ok = have[:, d] & have[:, far].all(1) & have[:, near]", "ok = have[:, d] & have[:, near]")],
    "a learner missing the near subject is moved": [("ok = have[:, d] & have[:, far].all(1) & have[:, near]", "ok = have[:, d] & have[:, far].all(1)")],
    "one far subject is enough": [("ok = have[:, d] & have[:, far].all(1) & have[:, near]", "ok = have[:, d] & have[:, far].any(1) & have[:, near]")],
    "no residual in the target": [("target = own + sigma * w.sc_resid[ok, d]", "target = own")],
    "the residual at weight 1": [("target = own + sigma * w.sc_resid[ok, d]", "target = own + w.sc_resid[ok, d]")],
    "the residual taken off": [("target = own + sigma * w.sc_resid[ok, d]", "target = own - sigma * w.sc_resid[ok, d]")],
    "another subject's residual": [("target = own + sigma * w.sc_resid[ok, d]", "target = own + sigma * w.sc_resid[ok, near]")],
    "the first learners' residual": [("target = own + sigma * w.sc_resid[ok, d]", "target = own + sigma * w.sc_resid[:ok.sum(), d]")],
    "the target not scaled": [(UP, UP.replace("(scale * target - w.beta[ok, d])", "(target - w.beta[ok, d])"))],
    "no pull back to the target": [(UP, UP.replace("(scale * target - w.beta[ok, d])", "(scale * target)"))],
    "self-concept jumps to the target": [(UP, UP.replace("RHO_SELF * (scale * target - w.beta[ok, d])", "(scale * target - w.beta[ok, d])"))],
    "the comparison added": [(UP, UP.replace("\n                              - scale * (k_far", "\n                              + scale * (k_far"))],
    "the comparison not scaled": [(UP, UP.replace("\n                              - scale * (k_far", "\n                              - (k_far"))],
    "near contrasts too": [(UP, UP.replace("- k_near * (nb - own)))", "+ k_near * (nb - own)))"))],
    "the near term outside the bracket": [(UP, UP.replace("(k_far * (other - own) - k_near * (nb - own)))", "(k_far * (other - own)) - k_near * (nb - own))"))],
    "far - own read as own - far": [(UP, UP.replace("k_far * (other - own) - k_near", "k_far * (own - other) - k_near"))],
    "no far term": [(UP, UP.replace("k_far * (other - own) - k_near", "0 * (other - own) - k_near"))],
    "no near term": [(UP, UP.replace("- k_near * (nb - own)))", "- 0 * (nb - own)))"))],
    "the copy keeps the residual": [(SHADOW_UP, SHADOW_UP.replace("(scale * own - w.f_bach[ok, d])", "(scale * target - w.f_bach[ok, d])"))],
    "the copy without the comparison": [(SHADOW_UP, SHADOW_UP.replace("\n                                    - scale * (k_far * (other - own) - k_near * (nb - own)))", ")"))],
    "the copy follows self-concept": [(SHADOW_UP, SHADOW_UP.replace("(scale * own - w.f_bach[ok, d])", "(scale * own - w.beta[ok, d])"))],
    "no copy kept": [("            if V8F:  # the accuracy-only shadow", "            if False:  # the accuracy-only shadow")],
    "old rule: far assimilates": [(OLD_UP, OLD_UP.replace("- k_far * (other - own)", "+ k_far * (other - own)"))],
    "old rule: near contrasts": [(OLD_UP, OLD_UP.replace("+ k_near * (nb - own)", "- k_near * (nb - own)"))],
    "old rule: no pull to own standing": [(OLD_UP, OLD_UP.replace("RHO_SELF * (own - w.beta[ok, d])", "RHO_SELF * (0 - w.beta[ok, d])"))],
    "the class median, not the mean": [("mu, sd = np.nanmean(a, 0)", "mu, sd = np.nanmedian(a, 0)")],
    "standing capped at 2": [(ZMIX, "        zs = np.clip(lam * z + (1 - lam) * zc, -2, 2)\n")],
    "value updated first": [("    value_update(w)\n", ""), ("    for d in TAUGHT:\n", "    value_update(w)\n    for d in TAUGHT:\n")],
    "goals read self-concept's standing": [("    zz = np.nan_to_num(z)\n", "    zz = np.nan_to_num(zs)\n")],
    "belonging reads self-concept's standing": [("    weekly_belonging(w, np.nan_to_num(z))\n", "    weekly_belonging(w, np.nan_to_num(zs))\n")],
    "drift: the time constant multiplies": [("rho_r = np.exp(-1.0 / tau_r)", "rho_r = np.exp(-1.0 * tau_r)")],
    "drift: half-life, not time constant": [("rho_r = np.exp(-1.0 / tau_r)", "rho_r = 2 ** (-1.0 / tau_r)")],
    "drift: the new draw at sqrt(1 - rho)": [(DRIFT_G, DRIFT_G.replace("np.sqrt(1 - rho_r ** 2)", "np.sqrt(1 - rho_r)"))],
    "drift: the new draw at full weight": [(DRIFT_G, DRIFT_G.replace("np.sqrt(1 - rho_r ** 2) * ", ""))],
    "drift: the general part does not drift": [(DRIFT_G, "        g_sc.standard_normal(w.sc_g.shape)\n")],
    "drift: the subject part before the general": [(DRIFT_G, ""), ("        w.sc_b = rho_r * w.sc_b", DRIFT_G + "        w.sc_b = rho_r * w.sc_b")],
    "drift: the residual not rebuilt": [(RESID_LINE, "    zs = z")],
    "drift: the residual rebuilt after the update": [(RESID_LINE, "    zs = z"), ("    value_update(w)\n    # goal states", "    if sc_on and tau_r > 0:\n        w.sc_resid = sc_residual(w)\n    value_update(w)\n    # goal states")],
}
RESIDUAL = {
    "the parts at their shares, not the roots": [(PARTS, PARTS.replace("np.sqrt(phi) * w.sc_g", "phi * w.sc_g"))],
    "the family part by subject": [(PARTS, PARTS.replace("w.sc_b[:, sc_group()]", "w.sc_b"))],
    "general and family exchanged": [(PARTS, PARTS.replace("np.sqrt(phi) * w.sc_g + np.sqrt(psi) * w.sc_b", "np.sqrt(psi) * w.sc_g + np.sqrt(phi) * w.sc_b"))],
    "the subject part at full weight": [(PARTS, PARTS.replace("np.sqrt(max(0.0, 1 - phi - psi)) * w.sc_u", "w.sc_u"))],
    "the family share not taken off the subject's": [(PARTS, PARTS.replace("1 - phi - psi", "1 - phi"))],
    "the older module's shares": [("phi, psi = (V8E2_PHI, V8E2_PSI) if V8E2 else (SC_PHI, SC_PSI)", "phi, psi = (SC_PHI, SC_PSI)")],
}
FAULTS = {f"weekly_beliefs, {k}": ("weekly_beliefs", e) for k, e in BELIEFS.items()} | {f"sc_residual, {k}": ("sc_residual", e) for k, e in RESIDUAL.items()}
FAULTS["sc_group, the family part under the higher subject"] = ("sc_group", [("min(d, fam.get(d, d))", "max(d, fam.get(d, d))")])
FAULTS["family, maths paired with verbal"] = ("family", [("return FAMILY if FAMILY_FORM == 0 else", "return FAMILY_FORMS[1] if FAMILY_FORM == 0 else")])


def holds(check, M):
    saved = {k: getattr(M, k) for k in (*SETTINGS, *OTHERS)}
    try:
        for k, v in SETTINGS.items():
            setattr(M, k, v)
        check(M)
    except AssertionError:
        return False
    finally:
        for k, v in saved.items():
            setattr(M, k, v)
    return True


def test_rules():
    for k, v in DEFAULTS.items():
        assert getattr(W, k) == v, f"{k} is now {getattr(W, k)}: the numbers above were worked out from {v}"
    assert W.FAMILY == {0: 1, 1: 0, 2: 3, 3: 2} and W.TAUGHT == (0, 1, 2, 3)
    for c in CHECKS:
        assert holds(c, W), f"{c.__name__.upper()} fails"


def test_faults():
    for name, (fn, edits) in FAULTS.items():
        M = planted(fn, *edits)
        by = [c.__name__.upper() for c in CHECKS if not holds(c, M)]
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")
    M = planted("weekly_beliefs")
    assert all(holds(c, M) for c in CHECKS), "an unchanged copy of world.py fails"


# ------------------------------------------------------------------------------------------------ the off states, a run
NO_COMPARE = ((UP, UP.replace(COMPARE, ")\n")), (SHADOW_UP, SHADOW_UP.replace("\n                                    - scale * (k_far * (other - own) - k_near * (nb - own)))", ")")))
NO_CLASS = ((ZMIX, "        zs = zc\n"),)
WAIT = "        ok = have[:, d] & have[:, far].all(1) & have[:, near]\n"
NO_COMPARISON = NO_COMPARE + NO_CLASS + ((WAIT, "        ok = have[:, d]\n"),)
NO_UPDATE = ((UP, "            pass\n"), (SHADOW_UP, "                pass\n"))
DRIFT_BLOCK = SRC[SRC.index("    if sc_on and tau_r > 0:\n"):SRC.index("    zs = z  # standing for self-concept")]
NO_DRIFT = NO_UPDATE + ((DRIFT_BLOCK, ""),)


def state(w):
    out = {}
    for k, v in vars(w).items():
        if isinstance(v, np.random.Generator):
            out[k] = repr(v.bit_generator.state)
        elif isinstance(v, np.ndarray):
            out[k] = v.tobytes() if v.dtype != object else repr(v)
    out.update({"log " + k: np.concatenate([np.ravel(x) for x in v]).tobytes() for k, v in w.log.items() if len(v)})
    return out


def run(edits=(), **const):
    """40 learners, 11 school days (two weekly updates). Every array, stream position and log column."""
    M = source_variant("world", tuple(edits), "selfrun")
    for k, v in const.items():
        assert hasattr(M, k), k
        setattr(M, k, v)
    M.N_LEARNERS = 40
    w = M.build(0)
    for _ in range(11):
        M.school_day(w)
    return state(w)


def differ(a, b):
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def test_off_run():
    import clean_switches as CS
    assert not [k for k, v in CS.SWITCHES.items() if v["mechanism"] == "self-concept-comparison"], "an off state now has a name: compare it here"
    base = run()
    assert SRC.count("RHO_SELF") == 6 and SRC.count("V8E2_A,") == 2 and SRC.count("V8E2_LAM") == 2  # each is read in weekly_beliefs alone
    for what, const, cut in (("V8E2_A 0 (no far or near term)", dict(V8E2_A=0.0), NO_COMPARE), ("V8E2_LAM 0 (no class standing)", dict(V8E2_LAM=0.0), NO_CLASS),
                             ("V8E2_A 0 and V8E2_LAM 0 (no comparison)", dict(V8E2_A=0.0, V8E2_LAM=0.0), NO_COMPARISON),
                             ("RHO_SELF 0 (no weekly update)", dict(RHO_SELF=0.0), NO_UPDATE)):
        off = run(**const)
        gap = differ(off, run(cut))
        assert not gap, f"{what} is not the code without the term; they differ in {gap}"
        gap = differ(off, base)
        assert "beta" in gap, f"{what} changed nothing in this run: the comparison is empty"
        print(f"  {what}: equal to the code without the term; against the default {len(gap)} of {len(base)} entries differ")
    gap = differ(run(RHO_SELF=0.0), run(NO_DRIFT))
    assert gap and all(k.startswith("sc_") for k in gap), gap
    print(f"  all four keep the residual's weekly drift: with it cut as well, {', '.join(gap)} differ")
    assert differ(run(((UP, UP.replace("RHO_SELF * (scale", "0.10 * (scale")),), RHO_SELF=0.0), run(NO_UPDATE)), "a place round RHO_SELF is not caught"


if __name__ == "__main__":
    test_rules()
    test_faults()
    test_off_run()
    print(f"SELF-CONCEPT RULE: PASS ({', '.join(c.__name__.upper() for c in CHECKS)}; {len(FAULTS)} faults, each caught; the off state runs)")
