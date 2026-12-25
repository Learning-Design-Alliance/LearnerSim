"""Belonging and identity, worked by hand: what belonging is, one week's change, and two of the things it does.

world.belonging, world.bel_logit, world.weekly_belonging (appraisal, identity, engagement, teacher support), world.build (the starting
identity), the skipping chance in world.school_day and the deliberate wrong answer in world.attempt.

THE RULE  belonging = what the class affords x sigmoid(the learner's lasting appraisal + their current appraisal). Each week, z the learner's
          standing in the subject and low = max(0, -z):
              current appraisal  moves RHO_APP of the way to  BS_TEACH support + BS_PEER peers + BS_REC z - BS_STEREO low (if stereotyped)
              identity           moves RHO_ID of the way to   logit(belonging, after that change) + ID_REC z
              teacher's support  moves RHO_TS of the way to   the class teacher's warmth + TS_AE x last week's engagement
              engagement         becomes  half the mastery goal + half logit(belonging), each a mean over the taught subjects, + noise
          peers = half the friend count + half the help given, both in SDs from the cohort's mean.

PRODUCT   .8 x sigmoid(ln 3) = .8 x .75 = .6. The parts of the appraisal add up; the class is the learner's own. The logit is taken of
          belonging held in [.001, .999].
WEEK      four learners in two classes, every number worked out beside it, in one subject where help was given and one where none was.
          The help tallies move into the year's and start again; the week is kept for the harnesses.
STILL     a learner whose appraisal and identity are where the rule sends them does not move.
SKIP      two worlds that differ in belonging alone: in each subject the logit of each learner's skipping differs by -BEL_SKIP x the
          difference in that learner's belonging there. At belonging .5 it is what it is with BEL_SKIP 0.
PROTEST   belonging .2 and .3: a deliberate wrong answer with chance sigmoid(PROT_BASE + PROT_K ln 4), and with ln (7/3).
OFF       the no_belonging arm: with the sources at 0 and ABL_BELONGING 1 the appraisal only fades, identity starts at the cohort's mean and
          stays, engagement has the cohort's mean in place of the learner's belonging, and skipping and protest do not read it.
FAULTS    each fault planted in world.py's source fails at least one of the above; an unchanged copy passes them all.

The friend count and the help given are divided by their SD + 1e-6, so WEEK allows 1e-6. The rest allows 1e-9.
Not covered here: identity in effort (IDC) and in the pull of the class climate, and three of the engagement rivals, which are in
checks/test_goal_identity_rest.py. Not covered anywhere: AE_INT, AE_EFF and AE_AUT, RELATIONAL 0, and whether any of it is true of learners.

    python3 checks/test_belonging_rule.py
"""
import math
import os
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
for p in (MODEL / "lab", MODEL / "emulator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from checks import source_variant  # noqa: E402

SRC = (MODEL / "world.py").read_text()
N, LN2, LN3 = 50, .69314718056, 1.09861228867
SETTINGS = dict(N_LEARNERS=N, RHO_APP=.15, BS_TEACH=.5, BS_PEER=.3, BS_REC=.3, BS_STEREO=.5, RHO_ID=.03, ID_REC=.5, RHO_TS=.3, TS_AE=.5,
                BEL_SKIP=.8, PROT_BASE=-8.0, PROT_K=1.5, RELATIONAL=True, ABL_PEERS=0, ABL_BELONGING=0, ABL_GOALS=0, AE_SRC=0, AE_PAP=0, AE_INT=0,
                AE_EFF=0, AE_AUT=0, AE_GOAL_SCALE=1.0, GOAL_SCALE_GB=1.0, HELP_PROP=0.0, RG0=-50.0, PRAC_SEL=0, FRAG=0, COPY=0)
ARM = dict(BEL_SKIP=0.0, PROT_K=0.0, BS_TEACH=0.0, BS_PEER=0.0, BS_REC=0.0, BS_STEREO=0.0, ABL_BELONGING=1)  # clean_switches.no_belonging
KEEP = {}


def near(got, want, tol=1e-9):
    return np.shape(got) == np.shape(want) and bool(np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol))


def cols(*x):
    """One row a learner, the same number in each of the six subjects."""
    return np.repeat(np.array(x, float)[:, None], 6, axis=1)


class Noise:
    def normal(self, scale, size):
        assert (scale, size) == (.5, 4)
        return np.array([.1, -.1, 0, .2])


def four(M, **over):
    M.N_LEARNERS = 4
    friends = np.full((4, 12), -1)
    friends[[0, 2], 0] = 9             # 1, 3, 1 and 3 friends: -1, 1, -1 and 1 SD
    friends[[1, 3], :3] = 9
    given = np.zeros((4, 6))
    given[:, 0] = 0, 4, 4, 0           # in the first subject -1, 1, 1 and -1 SD; none in the others
    goal = np.zeros((4, 6, 4))
    goal[:, :, M.MAP] = cols(.6, -.4, 0, 1.0)
    state = np.zeros((4, 6, 4))
    state[:, :, M.MAP] = cols(.2, 0, 0, 0)
    goal[:, 4:] = 50                   # the two subjects that are not taught are not read
    w = SimpleNamespace(
        cls=np.array([0, 0, 1, 1]), afford=np.array([.8, .9]), friends=friends, help_given=given, help_recv=np.full((4, 6), 2.0),
        help_given_year=np.ones((4, 6)), help_recv_year=np.ones((4, 6)), tsup=np.array([.4, -.2, .4, 0]), warmth=np.array([.5, -.1]),
        ae=np.array([.2, -.4, 1.0, 0]), stereo=np.repeat([[True], [True], [False], [False]], 6, axis=1),
        app_trait=np.zeros((4, 6)), app_state=cols(.1, 0, -.5, 1.0), ident=cols(.2, 0, 0, 0), goal_trait=goal, goal_state=state,
        rng=Noise(), weekly_ae=[])
    for k, v in over.items():
        setattr(w, k, v)
    return w


# ------------------------------------------------------------------------------------------------------ worked by hand
def product(M):
    w = SimpleNamespace(cls=np.array([1, 0, 1, 0, 1]), afford=np.array([.5, .8]),
                        app_trait=np.array([[LN3, 0], [0, LN3], [LN2 - .4, -LN3], [1000, -1000], [1.0, -50]]),
                        app_state=np.array([[0, 0], [LN3, 0], [.4, 0], [0, 0], [-1.0, 0]]))
    want = [[.6, .4], [.375, .375], [.53333333333, .2], [.5, 0], [.4, 0]]  # .8 x 3/4, .8 x 1/2; .5 x 3/4 twice; .8 x 2/3, .8 x 1/4; .8 / 2
    with np.errstate(over="ignore"):
        assert near(M.belonging(w), want)
        got = M.bel_logit(w)
    ln = {.6: .405465108108, .4: -.405465108108, .375: -.510825623766, .53333333333: .133531392624, .2: -1.386294361120, .5: 0,
          0: -6.906754778649}  # ln 1.5, ln (3/5), ln (8/7), ln (1/4); and 0 is read as .001: ln (1/999)
    assert near(got, [[ln[b] for b in row] for row in want])
    w = SimpleNamespace(cls=np.array([0]), afford=np.array([1.0]), app_trait=np.array([[50.0]]), app_state=np.zeros((1, 1)))
    assert near(M.bel_logit(w), [[6.906754778649]])


Z = cols(-2, 1, -1, 0)
#            first subject (peers -1, 1, 0, 0)     another subject (peers -.5, .5, -.5, .5)
#   0   .5 x .4 - .3 - .6 - .5 x 2 = -1.7      .2 - .15 - .6 - 1 = -1.55    from .1:  .1 + .15 (-1.8), .1 + .15 (-1.65)
#   1   -.1 + .3 + .3 = .5                     -.1 + .15 + .3 = .35         from 0;  a high standing is not held against anyone
#   2   .2 - .3 = -.1, not stereotyped         .2 - .15 - .3 = -.25         from -.5
#   3   0                                      .15                          from 1
STATE = np.column_stack([[-.17, .075, -.44, .85]] + [[-.1475, .0525, -.4625, .8725]] * 5)


def week(M):
    # lasting appraisals that make belonging .8 x 3/4 = .6, .8 x 2/3, none and .9 x 1/3 = .3 once the current one has moved
    trait = np.array([[LN3], [LN2], [-99], [-LN2]]) - STATE
    trait[:, 4:] += 3  # belonging in the two subjects that are not taught, which engagement must not read
    w = four(M, app_trait=trait, ident=cols(.2, 0, 0, -.847297860387))
    M.weekly_belonging(w, Z.copy())
    assert near(w.app_state, STATE, 1e-6)
    #   0: ln 1.5 - 1 = -.594534891892, from .2;  1: ln (8/7) + .5;  2: ln (1/999) - .5;  3: ln (3/7), where they are already
    assert near(w.ident[:, :4], cols(.176163953243, .019005941779, -.222202643359, -.847297860387)[:, :4], 1e-6)
    # the teachers: .5 + .1 from .4; .5 - .2 from -.2; -.1 + .5 from .4; -.1 from 0
    assert near(w.tsup, [.46, -.05, .4, -.03])
    # .4 + ln 1.5 / 2 + .1;  -.2 + ln (8/7) / 2 - .1;  ln (1/999) / 2;  .5 + ln (3/7) / 2 + .2
    assert near(w.ae, [.702732554054, -.233234303688, -3.453377389325, .276351069806], 1e-6)
    assert len(w.weekly_ae) == 1 and near(w.weekly_ae[0][0], [.2, -.4, 1.0, 0]) and near(w.weekly_ae[0][1], [.4, -.2, .4, 0])
    assert (w.help_recv == 0).all() and (w.help_given == 0).all() and (w.help_recv_year == 3).all()
    assert w.help_given_year.tolist() == [[1] * 6, [5] + [1] * 5, [5] + [1] * 5, [1] * 6]
    assert w.friends.max() == 9 and near(w.warmth, [.5, -.1]) and near(w.app_trait, trait)


def still(M):
    """Everyone has as many friends as the next and gave no help: the peers' part is 0."""
    w = four(M, friends=np.full((4, 12), 9), help_given=np.zeros((4, 6)), tsup=np.array([.4, .4, 0, 0]), ae=np.array([-.2, -.2, .2, .2]))
    goes_to = cols(.2 - .6 - 1.0, .5, -.3, 0)  # .5 x .4 + .3 z, less .5 x 2 for the first
    w.app_state = goes_to.copy()
    w.app_trait = cols(LN3, LN3, LN3, LN3) - goes_to
    w.ident = cols(.405465108108 - 1, .405465108108 + .5, .730887508543 - .5, .730887508543)  # belonging .6 and .9 x 3/4 = .675
    before = {k: getattr(w, k).copy() for k in ("app_state", "ident", "tsup")}
    for _ in range(3):
        w.ae = np.array([-.2, -.2, .2, .2])  # .5 + .5 x -.2 = .4 and -.1 + .5 x .2 = 0, the support they have
        M.weekly_belonging(w, Z.copy())
    assert all(near(getattr(w, k), v) for k, v in before.items())


class Told(np.random.Generator):
    """numpy's stream; the skipping chances it is asked for are kept, and uniforms for `u` learners are planted."""
    kept = u = None

    def binomial(self, n, p, size=None):
        if self.kept is not None:
            self.kept.append(np.array(p))
        return super().binomial(n, p, size)

    def random(self, size=None, *a, **k):
        return self.u.copy() if self.u is not None and size == len(self.u) else super().random(size, *a, **k)


def world(M):
    if id(M) not in KEEP:
        KEEP[id(M)] = (M, M.build(0))
    w = M.branch(KEEP[id(M)][1])
    M._g9_init(w)  # the memory arrays the first lesson makes
    return w


PLACE = (np.arange(N)[:, None] + np.arange(4)) % 4  # which of four appraisals a learner has in a subject: neighbours in either differ


def skip_logit(M, share, trait):
    """One school day. The logit of skipping, a row a learner and a column a taught subject."""
    w = world(M)
    w.afford[:], w.app_trait[:], w.app_state[:] = share, 4.0, 0
    w.app_trait[:, :4] = trait
    w.rng = Told(np.random.PCG64(1))
    w.rng.kept = []
    M.school_day(w)
    p = np.column_stack(w.rng.kept)
    assert p.shape == (N, 4)
    return np.log(p / (1 - p))


def skip(M):
    trait = np.array([LN3, 0, -LN3, LN2])[PLACE]  # sigmoids 3/4, 1/2, 1/4 and 2/3
    moved = skip_logit(M, .9, trait) - skip_logit(M, .3, trait)
    assert near(moved, np.array([-.36, -.24, -.12, -.32])[PLACE])  # -.8 x .6 x the sigmoid
    at_half = skip_logit(M, 1.0, 0)
    M.BEL_SKIP = 0.0
    assert near(at_half, skip_logit(M, .3, 0))


def protest_at(M, u, d=0):
    """Learner 0 has belonging .2 in subject d, logit -ln 4; learner 1 has .3, logit -ln (7/3)."""
    w = world(M)
    k = M.comp(d, 0)
    w.afford[:], w.app_trait[:], w.app_state[:] = .4, 4.0, 0
    w.app_trait[:, d] = 0
    w.app_trait[1, d] = LN3
    w.game_disp[:], w.harv_disp[:] = -99, -99
    w.theta[:, k] = .3 * w.limit()[:, k]
    w.rng = Told(np.random.PCG64(1))
    w.rng.u = np.array(u)
    n = len(u)
    M.attempt(w, np.arange(n), d, np.full(n, k), np.full(n, -1), tau=np.zeros(n))
    return w.log["behav"][-1].tolist()


def protest(M):
    # -2 + 1.5 ln 4 = .079441541680: .519849947; -2 + 1.5 ln (7/3) = -.729053209419: .325402528
    M.PROT_BASE = -2.0
    for d in (0, 1):
        assert protest_at(M, [.5198, .3255], d) == [4, 0]
        assert protest_at(M, [.5199, .3253], d) == [0, 4]
    M.PROT_BASE = -8.0  # -8 + 1.5 ln 4 = -5.920558458320: .002676518
    assert protest_at(M, [.00267, .5]) == [4, 0] and protest_at(M, [.00268, .5]) == [0, 0]


def off(M):
    w = M.build(5)
    assert near(w.ident, M.bel_logit(w)) and w.ident.std(0).min() > .1
    M.ABL_BELONGING = 1
    v = M.build(5)
    assert near(v.ident, np.tile(w.ident.mean(0), (N, 1))) and v.app_trait.tobytes() == w.app_trait.tobytes()
    for k, x in ARM.items():
        setattr(M, k, x)
    assert near(skip_logit(M, .9, 0), skip_logit(M, .3, LN3))
    M.PROT_BASE = -2.0
    assert protest_at(M, [.1192, .1193]) == [4, 0]  # sigmoid(-2) = .119202922, whatever the belonging
    ident = cols(.2, .2, .2, .2)
    w = four(M, ident=ident.copy(), app_trait=cols(LN3, LN3, LN3, LN3), app_state=cols(.1, 0, -.5, 1.0))
    M.weekly_belonging(w, Z.copy())
    assert near(w.app_state, cols(.085, 0, -.425, .85)) and near(w.ident, ident)  # .85 of what it was
    b = w.ae - np.array([.4, -.2, 0, .5]) - np.array([.1, -.1, 0, .2])
    mean = .5 * M.bel_logit(w)[:, :4].mean()
    assert near(b, [mean] * 4) and np.ptp(M.bel_logit(w)[:, 0]) > .1


CHECKS = (product, week, still, skip, protest, off)


# ------------------------------------------------------------------------------------------------------------- faults
def planted(fn, *edits):
    """world.py with these edits, each made once inside function fn."""
    a = SRC.index(f"\ndef {fn}(")
    b = SRC.index("\ndef ", a + 1)
    body = SRC[a:b]
    for old, new in edits:
        if body.count(old) != 1:
            raise ValueError(f"{fn}: the edit matches {body.count(old)} times: {old!r}")
        body = body.replace(old, new)
    return source_variant("world", ((SRC[a:b], body),), "belong")


APP = "    w.app_state += RHO_APP * (target - w.app_state)\n"
IDENT = "w.ident += RHO_ID * (bel_logit(w) + ID_REC * z - w.ident)"
TSUP = "    w.tsup += RHO_TS * (w.warmth[w.cls] + TS_AE * w.ae - w.tsup)  # responds to last week's engagement\n"
FAULTS = {
    "belonging": {
        "the parts of the appraisal multiplied": [("w.app_trait + w.app_state", "w.app_trait * w.app_state")],
        "the appraisal's sign turned": [("np.exp(-(w.app", "np.exp((w.app")],
        "the current appraisal left out": [("w.app_trait + w.app_state", "w.app_trait")],
        "affordance inside the sigmoid": [("w.afford[w.cls][:, None] / (1 + np.exp(-(w.app_trait", "1 / (1 + np.exp(-(w.afford[w.cls][:, None] + w.app_trait")],
        "every class affords the same": [("w.afford[w.cls][:, None]", "w.afford.mean()")]},
    "bel_logit": {
        "the logit turned": [("np.log(b / (1 - b))", "np.log((1 - b) / b)")],
        "held in a wider range": [("1e-3, 1 - 1e-3", "1e-6, 1 - 1e-6")]},
    "weekly_belonging": {
        "the appraisal jumps to its target": [(APP, APP.replace("RHO_APP * ", ""))],
        "the appraisal does not fade": [(APP, "    w.app_state += RHO_APP * target\n")],
        "support left out": [("BS_TEACH * w.tsup[:, None] + ", "")],
        "the peers' sign turned": [("+ BS_PEER * peer", "- BS_PEER * peer")],
        "standing's sign turned": [("+ BS_REC * z -", "- BS_REC * z -")],
        "the stereotype helps": [("- BS_STEREO", "+ BS_STEREO")],
        "the stereotype weighs on everyone": [("w.stereo * low", "low")],
        "the stereotype weighs on high standing": [("np.maximum(0, -z)", "np.maximum(0, z)")],
        "the stereotype weighs at any standing": [("np.maximum(0, -z)", "np.abs(z)")],
        "help given left out": [(" + 0.5 * given / (given.std(0) + 1e-6)", "")],
        "help received in place of help given": [("w.help_given - w.help_given.mean(0)", "w.help_recv - w.help_recv.mean(0)")],
        "the friend count not over its SD": [("(nf - nf.mean()) / (nf.std() + 1e-6)", "(nf - nf.mean()) / 2")],
        "identity reads last week's belonging": [(APP, "    before = bel_logit(w)\n" + APP), (IDENT, IDENT.replace("bel_logit(w)", "before"))],
        "identity reads belonging, not its logit": [(IDENT, IDENT.replace("bel_logit", "belonging"))],
        "identity's standing left out": [(IDENT, IDENT.replace(" + ID_REC * z", ""))],
        "identity at the appraisal's pace": [(IDENT, IDENT.replace("RHO_ID", "RHO_APP"))],
        "identity does not fade": [(IDENT, IDENT.replace(" - w.ident)", ")"))],
        "support ignores the teacher": [(TSUP, TSUP.replace("w.warmth[w.cls] + ", ""))],
        "support ignores engagement": [(TSUP, TSUP.replace(" + TS_AE * w.ae", ""))],
        "support does not fade": [(TSUP, TSUP.replace(" - w.tsup)", ")"))],
        "support answers this week's engagement": [(TSUP, ""), ("    w.ae = ae_now\n", "    w.ae = ae_now\n" + TSUP)],
        "engagement adds up all six subjects": [("bel_ae = bel_logit(w)[:, list(TAUGHT)].mean(1)", "bel_ae = bel_logit(w).sum(1)")],
        "engagement averages all six subjects": [("bel_ae = bel_logit(w)[:, list(TAUGHT)].mean(1)", "bel_ae = bel_logit(w).mean(1)")],
        "engagement ignores belonging": [("ae_now = 0.5 * g_map + 0.5 * bel_ae + w.rng", "ae_now = 0.5 * g_map + w.rng")],
        "engagement reads every subject's goal": [("[:, list(TAUGHT), MAP].mean(1)", "[:, :, MAP].mean(1)")],
        "the week's help kept for the next": [("    w.help_given[:] = 0\n", "")],
        "the arm leaves identity moving": [("    if not ABL_BELONGING and not ABL_BELONGING_CUT:", "    if True:")],
        "the arm leaves engagement reading belonging": [("    if ABL_BELONGING:", "    if False:")]},
    "build": {
        "the arm leaves identity as built": [("    if ABL_BELONGING:", "    if False:")],
        "identity starts at 0": [("    w.ident = bel_logit(w)\n", "    w.ident = 0 * bel_logit(w)\n")]},
    "school_day": {
        "belonging raises skipping": [("- BEL_SKIP * (belonging(w)[:, d] - 0.5)", "+ BEL_SKIP * (belonging(w)[:, d] - 0.5)")],
        "skipping centred at 0": [("belonging(w)[:, d] - 0.5", "belonging(w)[:, d]")],
        "skipping reads the first subject": [("belonging(w)[:, d] - 0.5", "belonging(w)[:, 0] - 0.5")],
        "skipping reads the cohort's mean": [("belonging(w)[:, d] - 0.5", "belonging(w)[:, d].mean() - 0.5")],
        "skipping reads the logit": [("belonging(w)[:, d] - 0.5", "bel_logit(w)[:, d] - 0.5")]},
    "attempt": {
        "belonging raises protest": [("PROT_BASE - PROT_K * bel_logit", "PROT_BASE + PROT_K * bel_logit")],
        "protest reads the first subject": [("PROT_K * bel_logit(w)[idx, d]", "PROT_K * bel_logit(w)[idx, 0]")],
        "protest reads the first learner": [("PROT_K * bel_logit(w)[idx, d]", "PROT_K * bel_logit(w)[0, d]")],
        "protest reads belonging, not its logit": [("PROT_K * bel_logit(w)", "PROT_K * belonging(w)")]},
}


def holds(check, M):
    saved = {k: getattr(M, k) for k in SETTINGS}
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
    for c in CHECKS:
        assert holds(c, W), f"{c.__name__.upper()} fails"
    import clean_switches
    assert clean_switches.SWITCHES["no_belonging"]["set"] == ARM, "OFF tests another arm"
    assert math.isclose(LN3, math.log(3)) and math.isclose(LN2, math.log(2))


def test_faults():
    for fn, faults in FAULTS.items():
        for name, edits in faults.items():
            M = planted(fn, *edits)
            by = [c.__name__.upper() for c in CHECKS if not holds(c, M)]
            KEEP.clear()
            assert by, f"nothing catches: {fn}, {name}"
            print(f"  {fn}, {name}: {', '.join(by)}")
    M = planted("weekly_belonging")
    assert all(holds(c, M) for c in CHECKS), "an unchanged copy of world.py fails"


if __name__ == "__main__":
    test_rules()
    test_faults()
    print(f"BELONGING RULE: PASS ({', '.join(c.__name__.upper() for c in CHECKS)}; {sum(map(len, FAULTS.values()))} faults, each caught)")
