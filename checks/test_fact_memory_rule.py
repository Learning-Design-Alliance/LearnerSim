"""Memory for a fact, worked by hand: what a review does to it and the chance of recalling it, at the settings the model ships with.

world.fact_update_stability and world.fact_recall_p, which the fact paradigms call. Skill questions follow other rules
(checks/test_item_memory_rule.py). S is a fact's stability in days, R its recall (1 + F t / S)^-1/2.

THE RULE  first study S = FACT_G_S_STUDY (6.75 days);  a later study leaves S as it is (FACT_G_STUDY_FRAC 0)
          success     S g,  g = 1 + FACT_G_STAB S^-E (e^(H (1 - p)) - 1);  on a new fact, a first study and then that success
          failure     S / 2;  with the answer shown, one study from S, never above what a success at that p would give
          same day    a second graded review on one day: FSRS-6's rule, as for a skill question (R401_SD 3, R401_SDF 3)
          recall      logit p = logit R + boost - difficulty + the learner's own term, R held within [.02, .95]
          boost       1.2 at the last sighting, falling by e every 13.649 waking hours; at the first bedtime all of it becomes a
                      settled part, which falls by e every 1.896 days, asleep or awake

REVIEW    each rule at the shipped settings, and at a second set where every answer is a whole number and the cap on a shown answer binds.
SAMEDAY   the same-day rule on facts.
RECALL    the chance where 1 + F t / S is a square, at both ends of R's range, with a difficulty and a learner term planted.
BOOST     hours after a sighting the same day, across one night and two, after a sighting later than bedtime, and never seen; then with
          half-measures planted (a share .25 settles, .25 of the waking rate asleep, a novelty term). Each learner has their own waking
          day and clock and all are read in one call, so another learner's would show.
LEARNER   the learner's own term is one draw a learner, the same at every call, other in another world, normal, and scales with FACT_SD.
OLD       FACT_FIX 0 gives the skill question's rule (a first study .2), and no learner term; the boost stays.
FAULTS    each fault planted in a copy of world.py is caught by the check named beside it; a copy with none passes them all.

Not covered: which reviews and which p the fact paradigms pass in, the forms that are off (FACT_ADD, R401_BRANCH, R401_TAU, WD_SHORT,
WD_SLEEP), and the size of the learner term's spread. No setting switches a fact's memory off: no_item_memory (MEM_FAST and MEM_DUR 0)
takes away the boost and leaves R.

    python3 checks/test_fact_memory_rule.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_item_memory_rule as I  # noqa: E402
from test_item_memory_rule import P2, S_HALF, SHOWN, STUDY, W, near, np, source_variant, swap  # noqa: E402

SETTINGS = I.SETTINGS | dict(FACT_FIX=1, FACT_FIX_GROWTH=1, FACT_FIX_SHOWN=1, FACT_G_S_STUDY=6.75, FACT_G_STAB=15.0, FACT_G_STUDY_FRAC=0.0,
                             FACT_S_STUDY=11.0, FACT_SD=.46, FACT_ADD=0, R401_CS=1, R401_T=13.649, R401_SIGMA=1.0, R401_RHO=0.0,
                             R401_TS=1.896, R401_IOTA=0.0, R401_U=.5, R401_TAU=0.0, R401_BRANCH=0, WD_SHORT=0, WD_SLEEP=0)
SECOND = dict(FACT_G_S_STUDY=16.0, FACT_G_STAB=4.0, FACT_G_STUDY_FRAC=.5, S_EXP=.5, R_EFF=np.log(2), FAIL_FRAC=.25)


def put(M, **const):
    for k, v in (SETTINGS | const).items():
        assert hasattr(M, k), k
        setattr(M, k, v)


def after(M, *a, **kw):
    return I.review(M, *a, rule="fact_update_stability", **kw)


def review(M):
    put(M)
    for S, success, p, kw, want in [
            (0., STUDY, 0., {}, 6.75), (3., STUDY, 0., {}, 3.),
            (1., True, P2, {}, 16.),                       # 1 + 15 x 1 x (2 - 1)
            (S_HALF, True, P2, {}, 8.5 * S_HALF),          # 1 + 15 x 1/2
            (1 / S_HALF, True, P2, {}, 31 / S_HALF),       # 1 + 15 x 2
            (1., True, .5, {}, 8.377370464619051),         # 1 + 15 (e^.4 - 1)
            (5., True, 1., {}, 5.), (0., True, 1., {}, 6.75),
            (0., True, P2, {}, 79.93353618439829),         # 6.75 (1 + 15 x 6.75^-.17)
            (0., True, .5, {}, 42.743470556210614),        # 6.75 (1 + 15 x 6.75^-.17 (e^.4 - 1))
            (8., False, .5, {}, 4.), (0., False, .5, {}, 0.),
            (8., False, .5, SHOWN, 8.), (0., False, .5, SHOWN, 6.75), (1., True, P2, SHOWN, 16.)]:
        near(after(M, S, success, p, **kw), want)
    put(M, **SECOND)  # g = 1 + 4 S^-1/2 (2^(1 - p) - 1): at p 0, 3 at S 4 and 2 at S 16
    for S, success, p, kw, want in [
            (0., STUDY, 0., {}, 16.), (4., STUDY, 0., {}, 8.), (4., True, 0., {}, 12.), (16., True, 0., {}, 32.),
            (0., True, 0., {}, 32.), (4., False, 0., {}, 1.),
            (4., False, 0., SHOWN, 8.), (16., False, 0., SHOWN, 24.),  # a study at p 0, whatever the chance was: S (1 + (g - 1) / 2)
            (4., False, 1., SHOWN, 4.), (16., False, 1., SHOWN, 16.),  # the cap: a success at p 1 gives S
            (4., False, .19264507794239588, SHOWN, 8.),  # 2^(1 - p) is 1.75: a success gives 10
            (0., False, 0., SHOWN, 16.)]:
        near(after(M, S, success, p, **kw), want)


def sameday(M):
    put(M)
    for S, success, kw, want in [
            (1., True, {}, 1.0507203746232235), (10., True, {}, 10.),  # e^(.5425 x .0912); and never a fall
            (0., True, {}, 96.43941888578958),  # 6.75 (1 + 15 x 6.75^-.17 (e^.8 - 1)): a new fact, the ordinary rule
            (8., False, {}, 4.), (8., False, SHOWN, 4.), (.005, False, SHOWN, .0025156801268233),
            (.005, False, {}, .0025), (.001, False, SHOWN, .001), (0., False, SHOWN, 6.75),
            (3., STUDY, {}, 3.)]:
        near(after(M, S, success, 0., graded=30, **kw), want)


# --------------------------------------------------------------------------------------------------------------- the chance
def chance(M, S, age, seen, clock=12, diff=0.0, who=None, term=0.0, wake=7, bed=21):
    """One learner a row, on question 1 of 2 on calendar day 7. clock, wake, bed: hours after midnight, each learner's own; seen: the
    stamp of the last sighting, in days."""
    S, age, seen, clock, diff, term, wake, bed = (np.array(x, float, ndmin=1) for x in np.broadcast_arrays(S, age, seen, clock, diff, term, wake, bed))
    n, cal, now = S.size, 7, 7 + clock / 24
    w = M.World.__new__(M.World)
    w.wd_t, w.wd_bd, w.wd_wk = 3600 * clock, 3600 * bed, 3600 * wake
    w.stab, w.wd_rev, w.wd_seen = (np.column_stack([np.broadcast_to(bad, n), x]) for bad, x in ((500., S), (now, now - age), (now, seen)))
    w.last_seen = w.rev_day = np.full((n, 2), -1)
    real = M.fact_u
    M.fact_u = lambda w_: term
    try:
        return M.fact_recall_p(w, np.arange(n), np.ones(n, int), diff, cal, who)
    finally:
        M.fact_u = real


NEVER, L3 = -999., np.log(3)


def recall(M):
    put(M)
    #                   R 1/2      1/3        .9       .95, not 1   .02, not 0   .02 (S 0)
    S, age = np.array([19., 19., 19., 19., 19., 0.]), np.array([243., 648., 19., 0., 1e7, 1.])
    near(chance(M, S, age, NEVER), [.5, 1 / 3, .9, .95, .02, .02])
    near(chance(M, S, age, NEVER, diff=L3)[:3], [1 / 4, 1 / 7, 3 / 4])        # the odds 1, 1/2 and 9, over 3
    near(chance(M, S, age, NEVER, diff=L3, term=2 * L3)[:3], [3 / 4, 3 / 5, 27 / 28])  # and times 9
    hard, good = np.array([0., L3, 0., 0., 0., 0.]), np.array([0., 0., L3, 0., 0., 0.])
    near(chance(M, S, age, NEVER, diff=hard, term=good, who=np.array([1, 2])), [1 / 7, 27 / 28])  # who: only these rows, each its own


DAYS = [  # wake, bed, last seen (in days; noon is .5), clock on day 7, the boost
    (7, 21, 7.5, 12, 1.2), (7, 21, NEVER, 12, 0.),
    (7, 21, 7.5, 18, .7731585918355308),            # 6 h awake: 1.2 e^(-6 / 13.649)
    (7, 21, 6.5, 12, .44632461309953158),           # 9 h to bed, then 15 h: 1.2 e^(-9 / 13.649) e^(-(15 / 24) / 1.896)
    (7, 21, 5.5, 12, .26338592683330547),           # and a day more: 39 h
    (7, 21, 6 + 23 / 24, 12, .8319311061778361),    # seen at 23:00: asleep to 07:00, 5 h awake, no bedtime yet
    (6, 20, 6.5, 12, .4698135293980707),            # 8 h to bed, then 16 h
    (6, 20, 6.875, 10, .8951712788745754),          # seen at 21:00: asleep to 06:00, 4 h awake
    (8, 22, 6.5, 9, .452906380564889),              # 10 h to bed, then 11 h
    (6, 20, 7.25, 19, .462953263758497)]            # 13 h awake


def lift(M, rows):
    """The boost of each row, all in one call: R is 1/2, so the logit is the boost."""
    wake, bed, seen, clock = np.array(rows, float).T[:4]
    p = chance(M, 19., 243., seen, clock, wake=wake, bed=bed)
    return np.log(p / (1 - p))


def boost(M):
    put(M)
    near(lift(M, DAYS), [d[-1] for d in DAYS], 1e-9)
    put(M, R401_T=10.0, R401_SIGMA=.25, R401_RHO=.25, R401_TS=2.0, R401_IOTA=.4)  # e-folding 10 / (1 + .4 x .5) hours
    # bed at 21:00: pre = 1.2 e^-1.08; kept .75 pre e^(-(5 + 10 / 4) x .12), settled .25 pre e^(-(15 / 24) / 2)
    # bed at 20:00: pre = 1.2 e^-.96;  kept .75 pre e^(-(4 + 10 / 4) x .12), settled .25 pre e^(-(14 / 24) / 2)
    near(lift(M, [(7, 21, 6.5, 12), (6, 20, 6.5, 10)]), [.1242623135798035 + .0745360182246563, .1579683605552972 + .0858083059703327], 1e-9)


def learner(M):
    put(M)
    w = M.World.__new__(M.World)
    w.seed, w.theta = 3, np.zeros((50, 2))
    one = M.fact_u(w)
    assert one.shape == (50,) and len(set(one)) == 50 and (M.fact_u(w) == one).all()
    M.FACT_SD = .92
    near(M.fact_u(w), 2 * one)
    w.seed = 4
    assert not np.isin(M.fact_u(w), 2 * one).any(), "two worlds share their learners' terms"
    M.FACT_SD, w.theta = 1.0, np.zeros((20000, 2))
    u = M.fact_u(w)  # a normal draw: mean 0 (SE .007), and 2.3% beyond 2 on either side (SE .1%); a uniform one of SD 1 has none
    assert abs(u.mean()) < .03 and abs((u > 2).mean() - .02275) < .005 and abs((u < -2).mean() - .02275) < .005


def old(M):
    put(M, FACT_FIX=0, FACT_FIX_GROWTH=0, FACT_FIX_SHOWN=0)
    for S, success, kw, want in [(0., STUDY, {}, .2), (1., True, {}, 10.), (0., True, {}, 1.), (1.5, False, SHOWN, 1.)]:
        near(after(M, S, success, 0. if success is None else P2, **kw), want)
    near(chance(M, 19., 243., NEVER, term=L3), .5)
    near(lift(M, DAYS), [d[-1] for d in DAYS], 1e-9)  # the boost is the same rule


CHECKS = (review, sameday, recall, boost, learner, old)
GROW = "    grow = 1 + gs * np.maximum(S, 1e-6) ** -S_EXP * (np.exp(R_EFF * (1 - p)) - 1)\n"
LATER = "        new = np.where(S > 0, S * (1 + sf * (grow - 1)), s1)\n"
NEW = "win = np.where(S > 0, S * grow, s1 * (1 + gs * s1 ** -S_EXP * (np.exp(R_EFF * (1 - p)) - 1)))"
FAIL = "        new = np.where(success, win, S * FAIL_FRAC)\n"
FROM = "            Sf = S if FACT_FIX_SHOWN else S * FAIL_FRAC"
G0 = "            g0 = 1 + gs * np.maximum(Sf, 1e-6) ** -S_EXP * (np.exp(R_EFF) - 1)\n"
SEEN = "            shown = np.where(Sf > 0, Sf * (1 + sf * (g0 - 1)), s1)\n            new = np.where(success, win, np.minimum(shown, win))\n"
SET = "    s1, gs, sf = ((FACT_G_S_STUDY, FACT_G_STAB, FACT_G_STUDY_FRAC) if FACT_FIX_GROWTH\n"
CLIP = "items[m]], item_age(w, every[m], items[m], cal)), 0.02, 0.95)\n    boost"
OUT = "    return 1 / (1 + np.exp(-(np.log(R / (1 - R)) + boost - diff[m] + fact_u(w)[every[m]])))\n"
FAST = "        boost = sum(r401_parts(w, every[m], items[m], cal))\n"
PRE = "MEM_FAST * np.exp(-_r401_E(w, idx, s, np.where(slept, fb, now), s, tw, rho)), 0.0)"
KEPT = "    lab = np.where(slept, (1.0 - sig) * pre * np.exp(-_r401_E("
SETTLED = "    st = np.where(slept, sig * pre * np.exp(-np.maximum(now - fb, 0.0) / ts), 0.0)\n"
DAY = "    bd, wk = _wd_per(w.wd_bd, idx, s) / 86400.0, _wd_per(w.wd_wk, idx, s) / 86400.0\n"
SIGHT = "    s = w.wd_seen[idx, item]\n    now = np.maximum(_wd_now(w, idx, cal, s), s)\n"
FAULTS = {
    "growth reads p, not 1 - p": (review, swap(GROW, "(1 - p)", "p")),
    "growth reads S under a day as a day": (review, swap(GROW, "np.maximum(S, 1e-6)", "np.maximum(S, 1.0)")),
    "growth rises with S": (review, swap(GROW, "-S_EXP", "S_EXP")),
    "a skill question's growth": (review, swap(SET, "FACT_G_STAB", "G_STAB")),
    "the older first study": (review, swap(SET, "FACT_G_S_STUDY", "FACT_S_STUDY")),
    "a skill question's restudy": (review, swap(SET, "FACT_G_STUDY_FRAC", "STUDY_FRAC")),
    "a later study starts again": (review, swap(LATER, "S * (1 + sf * (grow - 1))", "s1")),
    "a later study counts in full": (review, swap(LATER, "sf * ", "")),
    "a new fact recalled gives S0": (review, swap(NEW, "s1 * (1 + gs * s1 ** -S_EXP * (np.exp(R_EFF * (1 - p)) - 1))", "S0")),
    "a new fact recalled is only a first study": (review, swap(NEW, "s1 * (1 + gs * s1 ** -S_EXP * (np.exp(R_EFF * (1 - p)) - 1))", "s1")),
    "a failure keeps S": (review, swap(FAIL, "S * FAIL_FRAC", "S")),
    "the shown answer starts from half": (review, swap(FROM, "S if FACT_FIX_SHOWN else ", "")),
    "the shown answer reads p": (review, swap(G0, "np.exp(R_EFF)", "np.exp(R_EFF * (1 - p))")),
    "the shown answer without the cap": (review, swap(SEEN, "np.minimum(shown, win)", "shown")),
    "the shown answer lifts a success": (review, swap(SEEN, "np.where(success, win, np.minimum(shown, win))", "np.maximum(win, shown)")),
    "a same-day success may shrink S": (sameday, ("    fac = np.maximum(1.0, np.exp(R401_SD_W17 * R401_SD_W18)", "    fac = np.maximum(0.0, np.exp(R401_SD_W17 * R401_SD_W18)")),
    "the same-day failure rule with no answer shown": (sameday, ("    if R401_SDF in (2, 3) and not feedback:\n        return new\n", "")),
    "a same-day failure under the least stability": (sameday, ("np.maximum(R401_SDF_SMIN, S * fac)", "S * fac")),
    "a same-day failure under half": (sameday, ("S * FAIL_FRAC if R401_SDF == 3 else 0.0", "0.0")),
    "recall is not held under .95": (recall, swap(CLIP, "0.95", "1 - 1e-9")),
    "recall is not held over .02": (recall, swap(CLIP, "0.02", "1e-9")),
    "recall reads the last sighting": (recall, swap(CLIP, "item_age(", "item_lag(")),
    "difficulty helps": (recall, swap(OUT, "- diff[m]", "+ diff[m]")),
    "every row's difficulty": (recall, swap(OUT, "diff[m]", "diff[:len(R)]")),
    "the learner's term taken off": (recall, swap(OUT, "+ fact_u", "- fact_u")),
    "the learner's term by row": (recall, swap(OUT, "[every[m]]", "[:len(R)]")),
    "the boost taken off": (boost, swap(OUT, "+ boost", "- boost")),
    "only the part not yet settled": (boost, swap(FAST, "sum(r401_parts(w, every[m], items[m], cal))", "r401_parts(w, every[m], items[m], cal)[0]")),
    "a skill question's fast trace": (boost, swap(FAST, FAST, "        pass\n")),
    "no fading before bed": (boost, swap(PRE, "np.exp(-_r401_E(w, idx, s, np.where(slept, fb, now), s, tw, rho))", "1.0")),
    "nothing leaves the unsettled part": (boost, swap(KEPT, "(1.0 - sig) * ", "")),
    "the settled part does not fade": (boost, swap(SETTLED, " * np.exp(-np.maximum(now - fb, 0.0) / ts)", "")),
    "all of it settles": (boost, swap(SETTLED, "sig * ", "")),
    "the first learner's bedtime": (boost, ("    bd = _wd_per(w.wd_bd, idx, s) / 86400.0\n    c_s", "    bd = _wd_per(w.wd_bd, 0 * idx, s) / 86400.0\n    c_s")),
    "the first learner's waking day": (boost, (DAY, DAY.replace("idx", "0 * idx"))),
    "the first learner's clock": (boost, ("    t = np.asarray(w.wd_t[idx], dtype=float)\n", "    t = np.asarray(w.wd_t[0 * idx], dtype=float)\n")),
    "the first learner's sighting": (boost, (SIGHT, SIGHT.replace("[idx,", "[0 * idx,"))),
    "sleep counts as waking": (boost, ("        return (wake_h + rho * ((b - a) * 24.0 - wake_h)) / tw\n", "        return (b - a) * 24.0 / tw\n")),
    "novelty slows the fading": (boost, ("R401_T / (1.0 + R401_IOTA * R401_U)", "R401_T * (1.0 + R401_IOTA * R401_U)")),
    "the learner's term drawn anew": (learner, ("np.random.default_rng([int(w.seed), 2664])", "np.random.default_rng()")),
    "the learner's term the same in every world": (learner, ("np.random.default_rng([int(w.seed), 2664])", "np.random.default_rng([2664])")),
    "the learner's term is uniform": (learner, ("2664]).standard_normal(w.theta.shape[0])", "2664]).uniform(-3 ** .5, 3 ** .5, w.theta.shape[0])")),
    "the boost needs FACT_FIX": (old, ("    if R401_CS:  # row 401 rivals: lab + st in place of the fast term\n", "    if R401_CS and FACT_FIX:\n")),
    "FACT_SD is not read": (learner, ("    return FACT_SD * np.random", "    return .46 * np.random")),
    "FACT_FIX is not read by the update": (old, ("    if not FACT_FIX:\n        return update_stability(", "    if False:\n        return update_stability(")),
    "FACT_FIX is not read by recall": (old, ("    if not FACT_FIX:\n        return 1 / (1", "    if False:\n        return 1 / (1")),
}


def test_settings():
    for k, v in SETTINGS.items():
        assert getattr(W, k) == v, f"{k} is now {getattr(W, k)}: the hand cases still hold, but the docstring's settings do not"


def test_rule_and_faults():
    clean = source_variant("world", (), "clean")
    for c in CHECKS:
        c(clean)
    for name, (check, edit) in FAULTS.items():
        assert edit[0] != edit[1], name
        M = source_variant("world", (edit,), "fault")
        try:
            check(M)
        except AssertionError:
            print(f"  {name}: {check.__name__.upper()}")
        else:
            raise AssertionError(f"nothing catches: {name}")


if __name__ == "__main__":
    test_settings()
    test_rule_and_faults()
    print("FACT MEMORY RULE: PASS (review, same-day, recall, boost across nights, the learner's term, the older rule; every fault caught)")
