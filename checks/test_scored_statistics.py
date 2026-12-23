"""Property tests of scored statistics' definitions: each on constructed inputs, against an independent computation.

    python3 checks/test_scored_statistics.py             # every case, 60 drawn inputs each (seconds)
    python3 checks/test_scored_statistics.py --list      # the cases, the keys each covers, and what it leaves out

Before this file, 25 of the statistics the model is fitted to were checked only by the fast tier's IDENTITY, which says a
value did not change, never that it was right, and 20 more only by worked examples that missed many planted faults. Each case
below calls the statistic's own code in patterns.py (or explore_selfconcept.py, gap_carry.py) on inputs Hypothesis draws, with the simulator's calls it makes (an answer, a sitting, a
discussion) replaced by scripted ones, and compares every scored key with a second computation written another way:
a partial correlation in closed form against the code's least squares, singular values against its eigenvalues, a loop
over learners against its array code. No world is built, so no statistic of the model is computed or printed.

WHAT EACH COMPARISON ALLOWS. Counts and shares: equality of the doubles. Correlations and standardised slopes: a stated
number of ulps of 1 (ULP below), because the two computations sum in different orders. The generators keep |mean| under
10 SD and predictors' correlations under .95, and the bounds are for those inputs: a wider input could need more, and is
not claimed. Where the code adds 1e-12 to an SD, the reference carries the same term, so the bound is not widened for it.

EXACT RELATIONS, with no tolerance: negating a variable negates a correlation to the bit; multiplying one by a power of 2
changes nothing; a share does not move when learners are relabelled.

WHAT IS NOT SHOWN. (1) That a definition is the source's: the thresholds asserted here (3 right in a row, 10 tries, a
harvest share of .05, two items a component, games at 30% and above) are the code's, pinned so that a change is seen, not
verified. (2) KPc_ratio is the leading eigenvalue over the second, and is undefined (NaN) when every learner answers from one
model, where it was infinite before 22 Dec 2026. (3) P13_summer_loss and P2_self_concept are computed by summer_loss() and self_concept_r(), which main() calls:
the formulas are covered and the inputs main() gives them are not. (4) Every scored key has a case (NO_CASE is empty). H_r_ask_* is undefined when every learner asks at one rate,
KPbT_* when no term has a component to read, and C4S_top places an accuracy exactly at a cut above it (fixed 22 Dec 2026). (5) ASSUMED lists what the later cases trust.

EDGES. The later cases count how many inputs land in each edge region their claim depends on (an empty log, a value exactly at a
cut), print the counts, and fail if one is never reached.
tools/mutation_statistics.py plants faults in the covered lines and reports which of them these cases catch.
"""
from __future__ import annotations

import ast
import math
import os
import sys
import types
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = "N_LEARNERS=120"   # n1_low_mean and the array sizes read it; no world is built
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import patterns as P  # noqa: E402
import world as W  # noqa: E402

N = W.N_LEARNERS
EPS = 2.0 ** -52
# Ulps of 1. CORR: centring an input whose |mean| is up to 10 SD costs up to about 10 ulps in each of the covariance and the
# two variances, and pairwise sums over at most 1,000 values about log2(1,000) = 10 more, so 40, taken to the next power
# of 2. SLOPE: a slope from correlations good to about 13 ulps (the largest gap seen for one) under a two-predictor
# correlation matrix whose condition number at r .95 is 39, so about 500, likewise. The run prints the largest gap seen.
CORR, SLOPE = 64, 1024
WORST: dict = {}


class Wrong(AssertionError):
    pass


def need(ok, what):
    if not ok:
        raise Wrong(what)


def near(name, got, want, ulps):
    need(math.isfinite(got) and math.isfinite(want), f"{name}: not finite")
    d = abs(got - want) / EPS
    WORST[name] = max(WORST.get(name, 0.0), d)
    need(d <= ulps, f"{name}: {d:.0f} ulps of 1 apart, {ulps} allowed")


def equal(name, got, want):
    need(got == want, f"{name}: the doubles differ")


class patched:
    """Attributes set for the length of a with block, then put back."""
    def __init__(self, *triples):
        self.t = triples

    def __enter__(self):
        self.old = [(o, k, getattr(o, k)) for o, k, _ in self.t]
        for o, k, v in self.t:
            setattr(o, k, v)

    def __exit__(self, *a):
        for o, k, v in self.old:
            setattr(o, k, v)


# ------------------------------------------------------------------------------------------ independent computations
def mean(x):
    return math.fsum(x) / len(x)


def var(x, ddof=0):
    m = mean(x)
    return math.fsum((v - m) ** 2 for v in x) / (len(x) - ddof)


def r_(a, b):
    a, b = [float(v) for v in np.ravel(a)], [float(v) for v in np.ravel(b)]
    ma, mb = mean(a), mean(b)
    return math.fsum((x - ma) * (y - mb) for x, y in zip(a, b)) / len(a) / math.sqrt(var(a) * var(b))


def partial_slopes(y, x1, x2):
    """Standardised slopes of y on x1 and x2 in closed form from the three correlations."""
    a, b, c = r_(y, x1), r_(y, x2), r_(x1, x2)
    return (a - b * c) / (1 - c * c), (b - a * c) / (1 - c * c)


def class_means(x, cls):
    return np.array([mean([float(v) for v in x[cls == c]]) for c in range(int(cls.max()) + 1)])


# --------------------------------------------------------------------------------------------------------- inputs
def related(rng, n, k, shift):
    """k columns that share a factor (correlations up to about .9), each moved and scaled."""
    f = rng.normal(size=n)
    w = rng.uniform(-0.9, 0.9, k)
    x = f[:, None] * w + rng.normal(size=(n, k)) * np.sqrt(1 - w ** 2)
    return (x * 2.0 ** rng.integers(-6, 7, k) + shift * rng.uniform(-1, 1, k) * 2.0 ** -6).T


def classes(rng, n, few):
    """Unequal classes, each with at least two learners."""
    k = 4 if few else int(rng.integers(8, 25))
    return rng.permutation(np.r_[np.repeat(np.arange(k), 2), rng.integers(0, k, n - 2 * k)])


V8 = ("value_day0", "value_y1", "P_week1", "value_y2", "beta_y2", "effort_y2", "P_y2", "value_end", "P_day0", "P_y1",
      "level_y2", "verbal_pre", "b")


def v8_state(rng, shift, few=False):
    x = related(rng, N, len(V8) + 3, shift)
    return dict(zip(V8, x), cls=classes(rng, N, few)), x[-3], x[-2], x[-1]


# ---------------------------------------------------------------------------------------------------------- cases
def case_v8e(seed, shift, edge):
    rng = np.random.default_rng(seed)
    v8, pre, post, start = v8_state(rng, shift, edge)
    rel = []

    def perfect(x, reliability, _):   # a readout with no error, so that the formula is read and not its noise
        rel.append(reliability)
        return x
    with patched((P, "readout", perfect)):
        got = P.v8e_stats(v8, pre, post, start)
        flip = P.v8e_stats(dict(v8, beta_y2=-v8["beta_y2"], value_end=v8["value_end"] * 4), pre, post, start)
    c = v8["cls"]
    v0, v1, p1 = (class_means(v8[k], c) for k in ("value_day0", "value_y1", "P_week1"))
    if abs(r_(p1, v0)) < 0.95:
        near("V8E_C2_class_support", got["V8E_C2_class_support"], partial_slopes(v1 - v0, p1, v0)[0], SLOPE)
    centred = lambda x: x - class_means(x, c)[c]
    near("V8E_r_P_value_within_a70", got["V8E_r_P_value_within_a70"], r_(centred(v8["P_y2"]), centred(v8["value_y2"])), CORR)
    near("V8E_r_value_beta", got["V8E_r_value_beta"], r_(v8["value_y2"], v8["beta_y2"]), CORR)
    near("V8E_stab_value", got["V8E_stab_value"], r_(v8["value_y1"], v8["value_end"]), CORR)
    equal("V8E_r_value_beta, sign", flip["V8E_r_value_beta"], -got["V8E_r_value_beta"])
    equal("V8E_stab_value, scale", flip["V8E_stab_value"], got["V8E_stab_value"])
    need(rel[:6] == [0.8] * 4 + [0.9, 0.7], "readout reliabilities, the within-class support correlation's last: support .90, value .70")


def case_readout(seed, shift, edge):
    """The readout's own error: variance (1 - rel) / rel of the signal's, so that rel is the share that is signal."""
    rng = np.random.default_rng(seed)
    x, rel = related(rng, N, 1, shift)[0], float(rng.uniform(0.5, 0.99))
    asked = []
    unit = np.random.default_rng(seed).normal(size=N)
    fake = types.SimpleNamespace(normal=lambda scale, size: (asked.append((scale, size)), unit * scale)[1])
    out = P.readout(x, rel, fake)
    need(np.array_equal(out, x + unit * asked[0][0]), "the readout is the state plus its error")
    s2, n = asked[0][0] ** 2, asked[0][1]
    equal("readout size", n, len(x))
    v = var([float(q) for q in x])
    near("readout reliability", v / (v + s2), rel, CORR)


def case_v8e6(seed, shift, edge):
    rng = np.random.default_rng(seed)
    v8, pre, _, _ = v8_state(rng, shift)
    waves = related(rng, N, 10, shift)
    v8["vs6"], v8["vs6_beta"] = list(waves[:5]), list(waves[5:])
    with patched((P, "readout", lambda x, *_: x)):
        got = P.v8e6_stats(v8, pre, seed)["V8F_EY4_within_r"]
        first = P.v8e6_stats(dict(v8, vs6=[waves[0] * 100 + 5] + list(waves[1:5])), pre, seed)["V8F_EY4_within_r"]
        moved = P.v8e6_stats(dict(v8, vs6=[w + 2.0 ** -3 * np.sign(waves[9]) for w in waves[:5]]), pre, seed)["V8F_EY4_within_r"]
    a, b = [], []
    for i in range(N):   # each learner's own mean over waves 1-4 taken off, then one correlation over learner-waves
        x, y = [float(waves[t][i]) for t in range(1, 5)], [float(waves[5 + t][i]) for t in range(1, 5)]
        a += [v - mean(x) for v in x]
        b += [v - mean(y) for v in y]
    near("V8F_EY4_within_r", got, r_(a, b), CORR)
    equal("V8F_EY4_within_r, the build draw (wave 0) is not read", first, got)
    near("V8F_EY4_within_r, a learner's level is not read", moved, got, CORR * 16)   # the added level is up to 16 SD of a wave


def _behaviour(rng):
    return types.SimpleNamespace(opt_wk=rng.integers(0, 3, (N, 36)), prac_day=rng.random((N, 40)) < 0.5,
                                 quit_day=rng.random((N, 40)) < 0.3, opt_n=rng.integers(0, 30, (N, W.N_DOMAINS)),
                                 pi=rng.normal(size=N))


def _z(x):   # the statistics' own z-score, whose SD carries 1e-12
    return (x - mean([float(v) for v in x])) / (math.sqrt(var([float(v) for v in x])) + 1e-12)


def _three(y, x1, x2, x3):
    """The three standardised slopes, by Cramer's rule on the correlation matrix."""
    X = [x1, x2, x3]
    R = [[r_(a, b) for b in X] for a in X]
    c = [r_(y, a) for a in X]
    det = lambda m: (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                     + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    d = det(R)
    return [det([[c[i] if j == k else R[i][j] for j in range(3)] for i in range(3)]) / d for k in range(3)], d


def _shrink(x):
    """SD of _z(x): s / (s + 1e-12)."""
    s = math.sqrt(var([float(v) for v in x]))
    return s / (s + 1e-12)


def case_v8e4(seed, shift, edge):
    rng = np.random.default_rng(seed)
    v8, pre, post, verbal = v8_state(rng, shift)
    rel = []
    with patched((P, "readout", lambda x, r, _: (rel.append(r), x)[1])):
        got = P.v8e4_stats(_behaviour(rng), v8, pre, post, verbal, seed)["V8E4_PF2_value_direct"]
    need(rel == [0.8, 0.85], "readout reliabilities: value .80, self-concept .85")
    b, det = _three(post, v8["beta_y2"], v8["value_y2"], pre)
    # value is z-scored twice and the outcome once, each with the 1e-12
    want = b[1] * _shrink(post) / _shrink(_z(v8["value_y2"]))
    if det > 0.05:
        near("V8E4_PF2_value_direct", got, want, SLOPE)


def case_v8e5(seed, shift, edge):
    rng = np.random.default_rng(seed)
    v8, pre, post, _ = v8_state(rng, shift)
    rel = []
    with patched((P, "readout", lambda x, r, _: (rel.append(r), x)[1])):
        got = P.v8e5_stats(_behaviour(rng), v8, pre, post, seed)["V8E5_effort_on_value_given_sc"]
    need(rel == [0.8, 0.85, 0.8], "readout reliabilities: value .80, self-concept .85, effort .80")
    if abs(r_(v8["value_y2"], v8["beta_y2"])) < 0.95:
        want = partial_slopes(v8["effort_y2"], v8["value_y2"], v8["beta_y2"])[0]
        near("V8E5_effort_on_value_given_sc", got, want * _shrink(v8["effort_y2"]) / _shrink(v8["value_y2"]), SLOPE)


def case_v5b(seed, shift, edge):
    """Gaming (behaviour 1) and harvesting (behaviour 3) as shares of a learner's maths attempts from the summer on."""
    rng = np.random.default_rng(seed)
    m = 6000
    lg = dict(learner=rng.integers(0, N, m), domain=rng.choice([W.MATHS, W.SCIENCE], m),
              day=np.where(rng.random(m) < 0.2, rng.choice([W.SUMMER_AT - 1, W.SUMMER_AT], m), rng.integers(0, 2 * W.SUMMER_AT, m)),
              behav=rng.choice(5, m, p=[0.75, 0.1, 0.05, 0.06, 0.04]), help=rng.integers(0, 3, m), correct=rng.random(m) < 0.6,
              guess=rng.random(m) < 0.1)
    if edge:   # learners at exactly the cut: 20 maths attempts after the summer, one of them a harvest
        hit = lg["learner"] < 32   # 30 and 31: one gamed attempt, and none at all
        lg = {k: v[~hit] for k, v in lg.items()}
        add = dict(learner=np.repeat(np.arange(30), 20), domain=np.full(600, W.MATHS), day=np.full(600, W.SUMMER_AT),
                   behav=np.tile([3] + [1] * 2 + [0] * 17, 30), help=np.zeros(600, int), correct=np.ones(600, bool), guess=np.zeros(600, bool))
        solo = dict(learner=30, domain=W.MATHS, day=W.SUMMER_AT, behav=1, help=0, correct=True, guess=False)
        lg = {k: np.r_[lg[k], add[k], np.asarray([solo[k]], lg[k].dtype)] for k in lg}
    x = related(rng, N, 3, shift)
    w = types.SimpleNamespace(skipped=rng.random((N, W.N_DOMAINS)), assigned=np.full((N, W.N_DOMAINS), 2.0),
                              value=rng.normal(size=(N, W.N_DOMAINS)))
    w.value[:, W.MATHS] = x[0]
    none = lambda *_: {}
    with patched((W, "goals", lambda *_: rng.normal(size=(N, 4))), (P, "g2_time_sampled", none), (P, "g2_time_share", none),
                 (P, "h1_help_after_error", none)):
        got = P.v5b_patterns(lg, w, x[1], x[2])
    game, harvest = [], []
    for i in range(N):
        b = [int(lg["behav"][j]) for j in np.flatnonzero(lg["learner"] == i)
             if lg["domain"][j] == W.MATHS and lg["day"][j] >= W.SUMMER_AT]
        game.append(b.count(1) / max(len(b), 1))
        harvest.append(b.count(3) / max(len(b), 1))
    near("G3_value", got["G3_value"], r_(game, x[0]), CORR)
    equal("S1_harvesters", got["S1_harvesters"], sum(h >= 0.05 for h in harvest) / N)


def case_kp(seed, shift, edge):
    """The Bao-Redish model density: its two largest eigenvalues are squared singular values of the square-root shares."""
    rng = np.random.default_rng(seed)
    empty, one_ = P.density(np.zeros((0, 5), int)), P.density(np.array([[0, 0, 1, 2, 2]]))
    need(all(e.shape == (3,) and np.isnan(e).all() for e in empty), "a group with no learner: three undefined shares")
    need(one_[0].shape == (3,), "three models")
    near("density of one learner", float(one_[1][0]), 1.0, CORR)
    comps = (1, 9, 17)
    items = {c: int(rng.integers(0 if edge else 2, 6)) for c in comps}   # under two items of a kind: the component is skipped
    kinds = {(c, x): rng.choice(3, (N, 7), p=rng.dirichlet(np.ones(3))) for c in comps for x in ("school", "everyday", "all")}
    if edge:
        kinds[1, "all"] = np.zeros((N, 7), int)   # one model held by everyone: the second eigenvalue is 0
    else:
        kinds[9, "all"] = rng.integers(0, 2, (N, 7))   # two models held, the third by nobody: the ratio is still defined

    def traps(b, k, ctx=None):
        return [(k, "school", j) if ctx == 0 else (k, "everyday", j) if ctx == 1 else (k, "all", j)
                for j in range(7 if ctx is None else items[k])]   # seven, of which the density reads five

    def answers(b, idx, k, its, inst=None):
        return np.column_stack([kinds[i[0], i[1]][idx, i[2]] for i in its])
    w = types.SimpleNamespace(mis_comps=comps, cls=classes(rng, N, True), teacher_knows=rng.random((4, W.PER_DOMAIN * W.N_DOMAINS)) < 0.5)
    if edge and seed % 3 == 1:
        w.teacher_knows[:] = True   # every class's teacher knows
    elif edge and seed % 3 == 2:
        w.teacher_knows[:, 9] = True   # one component whose every teacher knows
    ident = lambda q: q
    with patched((P, "trap_items", traps), (P, "kinds_on", answers), (P, "instrument", lambda h: None),
                 (W, "new_sitting", ident), (W, "branch", ident)), np.errstate(all="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            got = P.kp_end(w)
    used = [c for c in comps if items[c] >= 2]
    equal("KP components used", got["KP_comps_used"], len(used))
    if not used:
        need(math.isnan(got["KPa_diff"]) and math.isnan(got["KPc_l1"]), "no component used: NaN")
        return
    share = lambda c, x: float((kinds[c, x][:, :items[c]] == 0).sum()) / (N * items[c])
    near("KPa_diff", got["KPa_diff"], mean([share(c, "school") for c in used]) - mean([share(c, "everyday") for c in used]), 4)
    lead, ratio, second = [], [], []
    for c in used:
        U = np.array([[math.sqrt(row.count(j) / 5) for j in range(3)] for row in kinds[c, "all"][:, :5].tolist()])
        s = np.linalg.svd(U, compute_uv=False) ** 2 / N
        lead.append(s[0]); ratio.append(s[0] / s[1] if s[1] > 1e-12 else math.nan)
        plain = np.array([not w.teacher_knows[j, c] for j in w.cls])
        if plain.any():
            t = np.linalg.svd(U[plain], compute_uv=False) ** 2
            second.append(t[1] / t[0])
    reach("kp", every_teacher_knows=not second, some_component_left_out=0 < len(second) < len(used))
    if second:
        near("KPc_second_ord", got["KPc_second_ord"], mean(second), CORR)
        need(-CORR * EPS <= got["KPc_second_ord"] <= 1 + CORR * EPS, "the second eigenvalue over the first is in [0, 1]")
    else:
        nan("KPc_second_ord", got["KPc_second_ord"])   # no class with ordinary teaching: undefined, not zero
    near("KPc_l1", got["KPc_l1"], mean(lead), CORR)
    if 1 in used and edge:   # the open gap in the docstring: the ratio has a pole where every learner holds one model
        nan("KPc_ratio", got["KPc_ratio"])   # one model held by everyone: no second one to compare
    else:   # the second eigenvalue is good to about an ulp of 1, so the ratio is to its own size in ulps, relative
        near("KPc_ratio, relative", got["KPc_ratio"] / mean(ratio), 1.0, 16 * max(ratio))
    need(1 / 3 - 1e-12 <= got["KPc_l1"] <= 1 + CORR * EPS, "the leading eigenvalue of a density over three models is in [1/3, 1]")


def case_n1(seed, shift, edge):
    """N1_high: the least of the practised shares over games opened at 30% and above."""
    rng = np.random.default_rng(seed)
    table = {}

    def game(w, C, rng=None):
        table[C] = float(rng_.random())
        return table[C]
    rng_ = rng
    with patched((W, "practice_game", game), (P, "n1_low_mean", lambda *_: {})):
        got = P.n1_tipping(None)
    high = [v for C, v in table.items() if C >= 0.3]
    need(sorted(table) == [0.1, 0.15, 0.2, 0.3, 0.35], "the five games")
    equal("N1_high", got["N1_high"], sorted(high)[0])


def case_lb(seed, shift, edge):
    """LB_ratio_k: recognition corrected for guessing over recall, each weighted by the source's cohort sizes."""
    rng = np.random.default_rng(seed)
    asked, shares, forms = [], {}, set()

    def sit(b, d, form=None, fmt=None, upto=None):
        forms.add((d, form, upto))
        shares.setdefault(fmt, []).append(rng.random(N) * (0.02 if edge and fmt == "cr" else 1))
        return shares[fmt][-1]
    w = types.SimpleNamespace(day=10)
    with patched((W, "branch", lambda q: q), (W, "decay_to", lambda b, t: asked.append(t - W.calendar(10))), (W, "test_score", sit)):
        got = P.lb_known(w)["LB_ratio_k"]
    g, wt = P.RSP.chance(), [float(v) for v in P.LB_N]
    total = math.fsum(wt)
    known = math.fsum(q * (mean([float(v) for v in m]) - g) / (1 - g) for q, m in zip(wt, shares["mc"])) / total
    recall = math.fsum(q * mean([float(v) for v in m]) for q, m in zip(wt, shares["cr"])) / total
    want = known / recall
    near("LB_ratio_k, relative", got / want if want else 1 + got, 1.0, 64 if abs(known) > 0.02 else CORR * 16)
    need(all(abs(a - b * 30.44) < 1e-9 for a, b in zip(asked, P.LB_MONTHS)), "each interval is its months, 30.44 days each")
    need(len(asked) == len(P.LB_MONTHS) and len(forms) == 1 and next(iter(forms))[0] == W.MATHS and next(iter(forms))[2] == 7,
         "both formats sit the same form, over the whole of maths")


def case_p6(seed, shift, edge):
    """P6_support: Cohen's d (pooled, n - 1) of supported against unsupported scores on the same tasks."""
    rng = np.random.default_rng(seed)
    lift, log = float(rng.uniform(-1, 2)), []

    def score(w, idx, comps, ctx, support=False, task_class=None):
        x = np.random.default_rng([seed, ctx, int(support)]).normal(size=len(idx)) * (1.5 if support else 1) + lift * support
        log.append((ctx, support, x))
        need(len(set(idx.tolist())) == 400 and len(comps) == 5 and len({k // W.PER_DOMAIN for k in comps}) == 2,
             "400 learners, each task on five components of two subjects")
        need(task_class == ctx % W.N_TASK_CLASSES, "the task's class follows its context")
        return x
    with patched((W, "N_LEARNERS", 1500), (W, "rich_score", score)):
        got = P.p5_p6_rich(None)["P6_support"]
    on = {c: x for c, s, x in log if s}
    off = {c: x for c, s, x in log if not s and c in on}
    need(len(on) == 6 and len(log) == 24, "six tasks with and without support, twelve for the score's reliability")
    col = lambda d: [mean([float(d[c][i]) for c in on]) for i in range(len(log[0][2]))]
    a, b = col(on), col(off)
    near("P6_support", got, (mean(a) - mean(b)) / math.sqrt((var(a, 1) + var(b, 1)) / 2), CORR * 4)   # d reaches about 4


def case_ps2(seed, shift, edge):
    """PS2_share: of the learner-skills that ended before the tenth try, the share that ended by quitting. Mastery is three
    right in a row; a learner may quit only after a wrong answer."""
    rng = np.random.default_rng(seed)
    p, q = float(rng.uniform(0.2, 0.9)), 0.0 if edge else float(rng.uniform(0.05, 0.4))
    right, leave = rng.random((N, len(W.TAUGHT), 12)) < p, rng.random((N, len(W.TAUGHT), 12)) < q
    tries = np.zeros((N, len(W.TAUGHT)), int)

    day = int(rng.integers(0, 2 * W.PER_DOMAIN * W.DAYS_PER_COMP)) if edge else 0
    at = min(W.PER_DOMAIN - 1, day // W.DAYS_PER_COMP)

    def attempt(b, act, d, comp, sup, cued=None, log=True):
        need((comp == W.comp(d, at)).all() and (sup == -1).all() and cued.all() and not log,
             "the current skill, on a component of each subject, cued, nothing logged")
        need(tries[:, W.TAUGHT.index(d)].any() or not b.err_run[:, d].any(), "the run of errors starts at none")
        j = W.TAUGHT.index(d)
        y = right[act, j, tries[act, j]]
        tries[act, j] += 1
        return y
    # quit_chance gives 1 or 0 by script; the statistic compares it with a uniform draw in [0, 1)
    chance = lambda b, who, d, slot: leave[who, W.TAUGHT.index(d), np.asarray(slot)].astype(float)
    b = types.SimpleNamespace(err_run=np.ones((N, W.N_DOMAINS)), rng=np.random.default_rng(seed), day=day)
    with patched((W, "attempt", attempt), (W, "quit_chance", chance), (W, "branch", lambda w: b)):
        got = P.ps_skill_builder(None)
    quits = early = 0
    for i in range(N):
        for j in range(len(W.TAUGHT)):
            run = 0
            for t in range(10):
                run = run + 1 if right[i, j, t] else 0
                if run == 3:
                    early += t + 1 < 10
                    break
                if not right[i, j, t] and leave[i, j, t] and t + 1 < 10:
                    quits += 1
                    break
    equal("PS2_share", got["PS2_share"], quits / max(quits + early, 1))
    equal("PS2_quit", got["PS2_quit"], quits / (N * len(W.TAUGHT)))


def _discussion(rng):
    """Scripted concept items on one component, with what each learner answers before and after."""
    items = [(10 * j, 10 * j + 1) for j in range(6)]
    first = {i: rng.random(N) < rng.uniform(0.2, 0.8) for pair in items for i in pair}
    later = {i: rng.random(N) < rng.uniform(0.2, 0.8) for i in first}
    return items, first, later


def case_m1(seed, shift, edge):
    """M1_switch_rw: right-to-wrong switches as a share of all answers by learners who discussed."""
    rng = np.random.default_rng(seed)
    items, first, later = _discussion(rng)
    w = types.SimpleNamespace(cls=classes(rng, N, False), mis_comps=(1, 2), theta=rng.normal(size=(N, 64)))
    seen = []

    def discuss(b, a, c, item, y, conf):
        seen.append((item, a, c))
        return later[item][a], later[item][c]
    ident = lambda q: q
    with patched((P, "concept_items", lambda b: items), (P, "first_answers", lambda b, i, inst=None: (first[i], np.zeros(N))),
                 (P, "instrument", lambda h: None), (W, "discuss_pairs", discuss), (W, "new_sitting", ident), (W, "branch", ident)):
        got = P.m1_m2_discussion(w)["M1_switch_rw"]
    lost = asked = 0
    talk = {int(q) for _, a, c in seen for q in w.cls[np.r_[a, c]]}
    need(len(talk) == len(np.unique(w.cls)) // 2, "half the classes discuss, the same ones throughout")
    for item, a, c in seen[:len(items)]:   # the second half of the calls is M2, pairs of similar level
        for i in list(a) + list(c):
            asked += 1
            lost += bool(first[item][i]) and not later[item][i]
    equal("M1_switch_rw", got, lost / asked)


def case_m3(seed, shift, edge):
    """M3_right_hub: relative change in the number of wrong answers after everyone sees a right central source."""
    rng = np.random.default_rng(seed)
    items, first, later = _discussion(rng)
    calls = []

    def revise(b, every, item, y, conf, hub, hub_conf):
        calls.append(bool(hub[0]))
        need(bool((hub == hub[0]).all()) and bool((hub_conf == 0.85).all()), "every learner sees one source, .85 sure")
        return later[item] if hub[0] else ~later[item]
    ident = lambda q: q
    w = types.SimpleNamespace(cls=classes(rng, N, True))
    with patched((P, "concept_items", lambda b: items), (P, "first_answers", lambda b, i, inst=None: (first[i], np.zeros(N))),
                 (P, "instrument", lambda h: None), (W, "revise", revise), (W, "new_sitting", ident), (W, "branch", ident),
                 (W, "discuss_pairs", lambda b, a, c, item, y, conf: (y[a], y[c]))):
        got = P.m3_central(w)["M3_right_hub"]
    before = sum(int((~first[i]).sum()) for i, _ in items)
    after = sum(int((~later[i]).sum()) for i, _ in items)
    equal("M3_right_hub", got, (after - before) / before)


def case_at2(seed, shift, edge):
    """AT2_r: across learners, the share of failures put down to ability, maths against verbal."""
    rng = np.random.default_rng(seed)
    c = rng.integers(0, 9, (N, W.N_DOMAINS, 2, 3)).astype(float)
    if edge:
        c[:10, W.VERBAL, 0] = 0   # no failure on record: the share is 0, not undefined
    c[0, W.MATHS] = 1
    w = types.SimpleNamespace(attr_counts=c, quit_days=rng.random((N, W.N_DOMAINS)), prac_days=np.ones((N, W.N_DOMAINS)),
                              mindset=rng.normal(size=N), beta=rng.normal(size=(N, W.N_DOMAINS)))
    got = P.v6b_end(w, rng.normal(size=N))["AT2_r"]
    share = lambda d: [float(c[i, d, 0, 0]) / max(float(c[i, d, 0].sum()), 1.0) for i in range(N)]
    near("AT2_r", got, r_(share(W.MATHS), share(W.VERBAL)), CORR)


# ---- the two formulas main() writes through a function
def case_p13(seed, shift, edge):
    """P13_summer_loss: the fall in the cohort's mean over the summer, in SDs (n - 1) of the spring sitting."""
    rng = np.random.default_rng(seed)
    before = rng.random(N)
    after = before * (1 if edge else rng.uniform(0.5, 1)) - rng.random(N) * 0.1
    got = P.summer_loss(before, after)
    b, a = [float(v) for v in before], [float(v) for v in after]
    near("P13_summer_loss", got, (mean(b) - mean(a)) / math.sqrt(var(b, 1)), CORR)
    need(got > 0, "a loss is positive")


def case_p2(seed, shift, edge):
    rng = np.random.default_rng(seed)
    beta = related(rng, N, W.N_DOMAINS, shift).T
    near("P2_self_concept", P.self_concept_r(beta), r_(beta[:, W.MATHS], beta[:, W.VERBAL]), CORR)


def case_re4(seed, shift, edge):
    """RE4_r and RE4_coef: self-concept's year-to-year correlation, and its slope with both years' tests held, each the mean
    over subjects."""
    import explore_selfconcept as X
    rng = np.random.default_rng(seed)
    d = len(X.T)
    f = rng.normal(size=(N, d))
    mk = lambda: f * rng.uniform(-0.8, 0.8, d) + rng.normal(size=(N, d)) * 0.7
    t1, s1, t2, s2 = mk(), mk(), mk(), mk()
    got = X.reciprocal_latent(t1, s1, t2, s2)
    near("RE4_r", got["RE4_r"], mean([r_(s1[:, j], s2[:, j]) for j in range(d)]), CORR)
    want = []
    for j in range(d):
        b, det = _three(s2[:, j], s1[:, j], t1[:, j], t2[:, j])
        if det < 0.05:
            return
        want.append(b[0])
    near("RE4_coef", got["RE4_coef"], mean(want), SLOPE)


# ---- the rows whose fixes were waiting (EMU-SYNC es1, es3; 22 Dec 2026)
def mean0(x):   # the mean of no values is undefined
    return mean([float(v) for v in x]) if len(x) else math.nan


def case_h_ask(seed, shift, edge):
    """H_peer_share: requests that go to a classmate. H_r_ask_*: a learner's year-2 maths request rate with their goals."""
    rng = np.random.default_rng(seed)
    kind = seed % 4 if edge else 4   # 0 a constant rate, 1 no request, 2 two learners, 3 three learners
    who_n = {2: 2, 3: 3}.get(kind, N)
    m = 4000
    lg = dict(learner=rng.integers(0, who_n, m), domain=rng.integers(0, W.N_DOMAINS, m), ask=rng.choice(3, m, p=[0.6, 0.25, 0.15]),
              day=np.where(rng.random(m) < 0.2, rng.choice([W.SUMMER_AT - 1, W.SUMMER_AT], m), rng.integers(0, 2 * W.SUMMER_AT, m)))
    absent = rng.random(who_n) < (0.1 if who_n == N else 0)   # these make no year-2 maths attempt
    y2 = (lg["domain"] == W.MATHS) & (lg["day"] >= W.SUMMER_AT)
    drop = y2 & absent[lg["learner"]] if kind else y2
    lg = {k: v[~drop] for k, v in lg.items()}
    if kind == 0:   # every learner asks on a of b attempts: the rates are one double, whose computed SD need not be 0
        b = int(rng.integers(3, 30))
        a = int(rng.integers(1, b))
        here = np.flatnonzero(~absent)
        size = len(here) * b
        add = dict(learner=np.repeat(here, b), domain=np.full(size, W.MATHS), day=np.full(size, W.SUMMER_AT),
                   ask=np.tile(np.arange(b) < a, len(here)).astype(int))
        lg = {k: np.r_[lg[k], add[k]] for k in lg}
    if kind == 1:
        lg["ask"] = np.zeros_like(lg["ask"])
    goals = related(rng, who_n, 4, shift).T
    with np.errstate(all="ignore"):
        got = P.h_ask_route(lg, goals)
    rows = list(zip(*(lg[k].tolist() for k in ("learner", "domain", "ask", "day"))))
    asked = [a for _, d, a, _ in rows if d in W.TAUGHT and a in (1, 2)]
    if asked:
        equal("H_peer_share", got["H_peer_share"], asked.count(2) / len(asked))
    else:
        nan("H_peer_share", got["H_peer_share"])
    tries, asks = [0] * who_n, [0] * who_n
    for i, d, a, day in rows:
        if d == W.MATHS and day >= W.SUMMER_AT:
            tries[i] += 1
            asks[i] += a != 0
    on = [i for i in range(who_n) if tries[i]]
    rate = [asks[i] / tries[i] for i in on]
    reach("h_ask", constant_rate=kind == 0, constant_rate_whose_sd_rounds_above_0=kind == 0 and np.std(rate) > 0, no_request=kind == 1,
          two_learners=kind == 2, three_learners=kind == 3, a_learner_with_no_attempt=len(on) < who_n)
    for k, j in (("H_r_ask_map", W.MAP), ("H_r_ask_pap", W.PAP), ("H_r_ask_pav", W.PAV)):
        if len(on) <= 2 or len(set(rate)) == 1:
            nan(k, got[k])
        else:
            near(k, got[k], r_(rate, goals[on, j]), CORR)


def case_kpbt(seed, shift, edge):
    """KPbT_strong and KPbT_weak_e: the expert share among learners whose class teacher knows the misconception, and among
    the rest, over the components at a term's end, then over terms by their number of components."""
    rng = np.random.default_rng(seed)
    comps = tuple(d * W.PER_DOMAIN + q for d in range(3) for q in (1, 3, 5))
    n_items = {c: int(rng.integers(0 if edge else 2, 7)) for c in comps}
    if edge and seed % 3 == 0:   # one term with no component to read, another with some
        n_items.update({c: 0 for c in comps if c % W.PER_DOMAIN == 3})
        n_items[1] = 4
    if edge and seed % 6 == 5:
        n_items = dict.fromkeys(comps, 1)
    form = {c: rng.choice(3, (N, 7), p=rng.dirichlet(np.ones(3))) for c in comps}
    knows = rng.random((4, W.PER_DOMAIN * W.N_DOMAINS)) < 0.5
    knows[0], knows[1] = True, False   # each component's two groups hold somebody
    if edge and seed % 3 == 1:
        knows[:] = True   # no learner in the second group: undefined, not zero
    w = types.SimpleNamespace(mis_comps=comps, cls=classes(rng, N, True), teacher_knows=knows)
    sat = []

    def traps(b, k, ctx=None):
        return [k * 100 + j for j in range(n_items[k] if ctx is not None else 7)]

    def answers(b, idx, k, its, inst=None):
        if inst == "KP-b":
            need(len(its) == 5, "five items")
            sat.append(k)
        return form[k][np.asarray(idx)][:, [i % 100 for i in its]]
    copy_ = lambda q: types.SimpleNamespace(**vars(q))
    import warnings
    with patched((P, "trap_items", traps), (P, "kinds_on", answers), (P, "instrument", lambda h: h if h == "KP-b" else None),
                 (W, "new_sitting", lambda q: None), (W, "branch", copy_)), np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        parts = {q: P.kp_term_end(w, q) for q in (1, 3, 5)}
    need(w.mis_comps == comps, "the world's own components are left as they were")
    used = {q: [c for c in comps if c % W.PER_DOMAIN == q and n_items[c] >= 2] for q in parts}
    need(sat == [c for q in used for c in used[q]], "each term reads the components at its curriculum position")
    on = {c: knows[w.cls, c] for c in comps}
    share = lambda c, sel: float((form[c][sel][:, :5] == 0).sum()) / (5 * int(sel.sum())) if sel.any() else math.nan
    want = {"KPb_strong": lambda c: share(c, on[c]), "KPb_weak_e": lambda c: share(c, ~on[c])}
    pooled = P.kp_term_pooled(list(parts.values()))
    everything = [c for q in used for c in used[q]]
    reach("kpbt", no_component_at_all=not everything, one_term_empty=bool(everything) and any(not used[q] for q in used),
          a_group_with_no_learner=bool(knows.all()), terms_of_unequal_size=len({len(v) for v in used.values() if v}) > 1)
    for k, f in want.items():
        for q in used:
            equal("components counted", parts[q]["n"], len(used[q]))
            x = mean0([f(c) for c in used[q]])
            nan(k, parts[q][k]) if math.isnan(x) else near(k, parts[q][k], x, CORR)
        x, key = mean0([f(c) for c in everything]), k.replace("KPb_", "KPbT_")
        nan(key, pooled[key]) if math.isnan(x) else near(key, pooled[key], x, CORR)


def case_c4s(seed, shift, edge):
    """C4S_top: how unevenly wrong answers spread over the wrong options, among the ablest third's. On wrong multiple-choice
    answers to trap items of the misconception components from the summer on, m is the share that chose the misconception, a
    guess counting a third; S = (3 m - 1) / 2. An answer's third comes from the learner's accuracy on their OTHER answers in that
    subject that year, against the deciles of learners' accuracy: 1 to 3, 4 to 7, 8 to 10; under 20 answers, no third."""
    from fractions import Fraction as F
    rng = np.random.default_rng(seed)
    m, items = 9000, W.ITEMS_PER_COMP
    k_all = W.PER_DOMAIN * W.N_DOMAINS
    who_n = N if not edge else 21 + seed % 10   # few learners: deciles that fall on a learner's own accuracy
    comp = rng.integers(0, 2 * W.PER_DOMAIN, m)
    able = rng.uniform(0.2, 0.9, N)
    who = np.minimum(rng.geometric(1.5 / who_n, m) - 1, who_n - 1) if edge else rng.integers(0, who_n, m)   # some learners answer little
    lg = dict(learner=who, comp=comp, domain=comp // W.PER_DOMAIN, item=comp * items + rng.integers(0, items, m), behav=rng.integers(0, 2, m),
              help=rng.integers(0, 2, m), day=np.where(rng.random(m) < 0.1, rng.choice([W.SUMMER_AT - 1, W.SUMMER_AT], m), rng.integers(0, 2 * W.SUMMER_AT, m)))
    right = rng.random(m) < able[who]
    lg["correct"], lg["correct_diag"] = rng.random(m) < 0.5, right   # the diagnostic outcome is the one read
    lg["miserr"] = ~right & (rng.random(m) < 0.5)
    lg["miserr_elim"] = lg["miserr"] & (rng.random(m) < 0.3)
    lg["guess"] = ~lg["miserr"] & (rng.random(m) < 0.4)
    w = types.SimpleNamespace(limit=lambda: np.ones((N, k_all)), theta=rng.random((N, k_all)), mis_comps=(1, 5, 9),
                              item_trap=rng.random(k_all * items) < 0.6, item_mc=rng.random(k_all * items) < 0.6)
    import warnings
    with patched((W, "C4S_DIAG", 1), (W, "MISVAR", 0), (P, "HARNESS_1101", 1)), np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        got = P.v7d_end(lg, w)
    year = [(int(i), int(d), bool(y)) for i, d, y, t in zip(lg["learner"], lg["domain"], right, lg["day"]) if t >= W.SUMMER_AT]
    tally: dict = {}
    for i, d, y in year:
        a = tally.setdefault(d, {}).setdefault(i, [0, 0])
        a[0] += y
        a[1] += 1
    cuts = {}
    for d, t in tally.items():
        acc = sorted(F(r, n) for r, n in t.values() if n >= 20)
        at = [F(j * (len(acc) - 1), 10) for j in range(1, 10)]
        cuts[d] = [acc[int(h)] + (h - int(h)) * (acc[min(int(h) + 1, len(acc) - 1)] - acc[int(h)]) for h in at]
    picked: dict = {}
    few = tie = 0
    for j in range(m):
        k, it, i, d = int(comp[j]), int(lg["item"][j]), int(who[j]), int(lg["domain"][j])
        if k in w.mis_comps and lg["day"][j] >= W.SUMMER_AT and not right[j] and w.item_trap[it] and w.item_mc[it]:
            r, n = tally[d][i]
            if n < 20:
                few += 1
                continue
            other = F(r, n - 1)   # this answer is wrong, so leaving it out takes one from the answers only
            tie += other in cuts[d]
            decile = 1 + sum(c <= other for c in cuts[d])
            picked.setdefault(0 if decile <= 3 else 1 if decile <= 7 else 2, []).append(1.0 if lg["miserr"][j] else 1 / 3 if lg["guess"][j] else 0.0)
    reach("c4s", a_learner_with_under_20_answers=few > 0, accuracy_exactly_at_a_cut=tie > 0, all_three_thirds=len(picked) == 3)
    need([len(picked.get(t, [])) for t in range(3)] == got["C4S_n_by_third"], "the answers in each third")
    S = {t: (3 * mean(v) - 1) / 2 for t, v in picked.items()}
    for t, key in enumerate(("C4S_bottom", "C4S_middle", "C4S_top")):
        near(key, got[key], S[t], CORR) if t in S else nan(key, got[key])
    if 0 in S and 2 in S:
        near("C4S_gap", got["C4S_gap"], S[2] - S[0], CORR)


# ---- the rows that had only worked examples
REACH: dict = {}   # {case: {edge region: how many inputs landed in it}}
NO_CASE: tuple = ()
ASSUMED = (
    "The scripted simulator calls stand for the real ones: that a world gives an answer, a sitting or a game as scripted here is world.py's to show.",
    "A variable a correlation reads varies across learners: a constant one gives NaN or rounding noise, and no case here draws one.",
    "The log is in the order the answers were given: no statistic here checks it.",
    "The definition is its source's: these tests show that the code computes what the definition says, not that the source says it.",
)


def reach(case, **regions):
    """Count the edge regions this input lands in. main() fails a case one of whose regions is never reached."""
    for k, v in regions.items():
        REACH.setdefault(case, {}).setdefault(k, 0)
        REACH[case][k] += bool(v)


def nan(name, x):
    need(isinstance(x, float) and math.isnan(x), f"{name}: undefined here, so NaN")


def case_ae(seed, shift, edge):
    """AE_r_*: engagement's correlation with each driver across learners within a week, averaged over the weeks kept."""
    rng = np.random.default_rng(seed)
    skip, kept = P.AE_SKIP, 0 if edge and seed % 2 else int(rng.integers(1, 6))
    need(skip == 2, "the first two weeks are left out")
    rec = [dict(zip(("ae", "gm", "gp", "val", "be", "ts", "bel"), related(rng, N, 7, shift))) for _ in range(skip + kept)]
    got = P.ae_week_stats(rec)
    keys = dict(AE_r_map="gm", AE_r_pap="gp", AE_r_val="val", AE_r_beta="be", AE_r_tsup="ts", AE_r_bel="bel")
    reach("ae", no_week_left=not kept, one_week=kept == 1, several_weeks=kept > 1)
    need(set(got) == set(keys) | {"AE_partial_tsup"}, "seven keys")
    if not kept:
        for k in got:
            nan(k, got[k])
        return
    for k, f in keys.items():
        near(k, got[k], mean([r_(x["ae"], x[f]) for x in rec[skip:]]), CORR)
    flip = P.ae_week_stats([dict(x, bel=-x["bel"], val=x["val"] * 8) for x in rec])
    equal("AE_r_bel, sign", flip["AE_r_bel"], -got["AE_r_bel"])
    equal("AE_r_val, scale", flip["AE_r_val"], got["AE_r_val"])
    other = P.ae_week_stats([dict(x, ae=x["gm"] - x["ae"]) for x in rec[:skip]] + rec[skip:])
    need(other == got, "the skipped weeks are not read")
    slopes = [_three(x["ae"], x["ts"], x["bel"], x["gm"]) for x in rec[skip:]]
    if min(d for _, d in slopes) > 0.05:
        near("AE_partial_tsup", got["AE_partial_tsup"], mean([b[0] for b, _ in slopes]), SLOPE)


def case_dc4(seed, shift, edge):
    """DC4_near_minus_far: the mean self-concept correlation of the family pairs less that of every other pair."""
    import explore_selfconcept as X
    rng = np.random.default_rng(seed)
    tests, sc = related(rng, N, len(X.T), shift).T, related(rng, N, len(X.T), shift).T
    family = W.FAMILY_FORMS[1 + seed % len(W.FAMILY_FORMS)] if edge else W.FAMILY
    reach("dc4", default_family=not edge, rival_family=edge)
    with patched((W, "FAMILY", dict(family))):
        got = X.stats(tests, sc, classes(rng, N, True))["DC4_near_minus_far"]
    pairs = {frozenset((a, b)): r_(sc[:, i], sc[:, j]) for i, a in enumerate(X.T) for j, b in enumerate(X.T) if i < j}
    kin = {frozenset(p) for p in family.items() if set(p) <= set(X.T)}
    need(len(kin) == 2 and len(pairs) == 6, "two near pairs of six")
    want = mean([r for p, r in pairs.items() if p in kin]) - mean([r for p, r in pairs.items() if p not in kin])
    near("DC4_near_minus_far", got, want, CORR)


def case_g2(seed, shift, edge):
    """G2_share_time: the time spent on gamed attempts over the time of all attempts under the mask."""
    rng = np.random.default_rng(seed)
    m = 400
    lg = dict(rt=(rng.exponential(20, m) * 2.0 ** float(shift)).astype(np.float32), behav=rng.integers(0, 5, m).astype(np.int8))
    mask = rng.random(m) < rng.uniform(0.1, 0.9)
    case = seed % 4 if edge else 4
    if case == 0:
        mask[:] = False
    elif case == 1:
        lg["rt"][mask] = 0
    elif case == 2:
        lg["behav"][mask] = 1
    elif case == 3:
        lg["rt"][:] = np.float32(2.0 ** -140)   # below float32's normal range: the times are summed as doubles
    reach("g2", no_attempt=case == 0, no_time=case == 1, all_gamed=case == 2, tiny_times=case == 3)
    got = P.g2_time_share(lg, mask)["G2_share_time"]
    t = [(float(a), int(b)) for a, b, k in zip(lg["rt"], lg["behav"], mask) if k]
    total = math.fsum(a for a, _ in t)
    if not total:
        nan("G2_share_time", got)
        return
    near("G2_share_time", got, math.fsum(a for a, b in t if b == 1) / total, CORR)
    if case == 2:
        equal("G2_share_time, every attempt gamed", got, 1.0)


def case_kpb(seed, shift, edge):
    """KPb_before: the intuitive share of answers to a component's first five trap items, averaged over the subjects."""
    rng = np.random.default_rng(seed)
    n_items = {W.comp(d, 5): int(rng.integers(0, 8)) if edge else 5 + int(rng.integers(0, 3)) for d in W.TAUGHT}
    if edge and seed % 3 == 0:
        n_items = dict.fromkeys(n_items, 0)
    form = {k: rng.choice(3, (N, 8), p=rng.dirichlet(np.ones(3))) for k in n_items}
    log = []

    def answers(b, idx, k, its, inst=None):
        need(b == "a branch" and inst == "KP-b" and np.array_equal(idx, np.arange(N)), "every learner, on a branch, on KP-b's instrument")
        return form[k][:, list(its)]
    with patched((P, "trap_items", lambda b, k, ctx=None: list(range(n_items[k]))), (P, "kinds_on", answers), (P, "instrument", lambda h: h),
                 (W, "new_sitting", lambda q: log.append("sitting")), (W, "branch", lambda q: (log.append("branch"), "a branch")[1])):
        got = P.kp_before("the world")["KPb_before"]
    need(log == ["sitting", "branch"], "one new sitting, then a branch")
    x = [float((form[k][:, :min(n, 5)] == 1).sum()) / (N * min(n, 5)) for k, n in n_items.items() if n]
    reach("kpb", no_component=not x, a_component_skipped=0 < len(x) < len(n_items), under_five_items=any(0 < n < 5 for n in n_items.values()),
          over_five_items=any(n > 5 for n in n_items.values()))
    near("KPb_before", got, mean(x), CORR) if x else nan("KPb_before", got)


def case_kp_items(seed, shift, edge):
    """What every KP key reads: a component's trap items, the answers in item order, and the instrument it sits."""
    rng = np.random.default_rng(seed)
    total = W.PER_DOMAIN * W.N_DOMAINS * W.ITEMS_PER_COMP
    w = types.SimpleNamespace(item_trap=rng.random(total) < 0.5, item_ctx=rng.integers(0, 2, total))
    last = W.PER_DOMAIN * W.N_DOMAINS - 1
    k = int(rng.choice([0, last])) if edge else int(rng.integers(1, last))
    mine = [i for i in range(total) if i // W.ITEMS_PER_COMP == k and w.item_trap[i]]
    need(list(P.trap_items(w, k)) == mine, "a component's trap items")
    for c in (0, 1):
        need(list(P.trap_items(w, k, c)) == [i for i in mine if w.item_ctx[i] == c], "its trap items in one framing")
    idx, seen = rng.permutation(N)[:7], []

    def kind(world, who, d, item, inst):
        seen.append((d, item, inst))
        return who * 1000 + item, "the chance, not the answer"
    several = ("x", "y", "z") + ("spare",) * int(rng.integers(0, 2))
    reach("kp_items", first_component=k == 0, last_component=k == last, one_instrument=not edge, one_each=edge)
    with patched((W, "answer_kind", kind)):
        out = P.kinds_on(w, idx, k, [4, 2, 9], several if edge else "x")
        short = "accepted"
        try:
            P.kinds_on(w, idx, k, [4, 2, 9], ("x", "y"))
        except AssertionError:
            short = "refused"
    need(short == "refused", "fewer instruments than items is an error, not a shorter answer")
    need(out.tolist() == [[int(i) * 1000 + j for j in (4, 2, 9)] for i in idx], "learners by items, in the order asked")
    need(seen[:3] == [(k // W.PER_DOMAIN, j, a) for j, a in zip((4, 2, 9), "xyz" if edge else "xxx")], "each item on its own instrument")
    with patched((W, "INSTR_2C", 1)):
        need(all(P.instrument(h) is v for h, v in P.INSTRUMENT.items()), "a harness sits its source's instrument")
    with patched((W, "INSTR_2C", 0)):
        need(all(P.instrument(h) is None for h in P.INSTRUMENT), "or none with the switch off")


def case_m4(seed, shift, edge):
    """M4N_isolates: the share of a class who neither name a helper nor are named, averaged over classes. A nomination is seven
    help events from one helper to one asker."""
    rng = np.random.default_rng(seed)
    need(P.M4_C == 7, "seven events")
    cls = classes(rng, N, edge)
    count = {(int(a), int(b)): int(c) for a, b, c in zip(rng.integers(0, N, 60), rng.integers(0, N, 60), rng.choice([1, 5, 6, 7, 8, 20], 60)) if a != b}
    if edge and seed % 3 == 0:
        count = {}
    self_ = {(i, i): 9 for i in range(5)}   # helping oneself is no help event
    ev = np.array([p for p, c in {**count, **self_}.items() for _ in range(c)], int).reshape(-1, 2)
    ev = ev[rng.permutation(len(ev))]
    cut = len(ev) // 3
    w = types.SimpleNamespace(help_edges=[ev[:cut], np.empty((0, 2), int), ev[cut:]], cls=cls,
                              friends=[np.array([(i + 1) % N, (i + 2) % N, -1]) for i in range(N)])
    if edge and seed % 3 == 1:
        w.help_edges, count = [np.empty((0, 2), int)], {}
    import warnings
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        got = P.m4_nominations(w)
    named = [p for p, c in count.items() if c >= 7]
    tied = {i for p in named for i in p}
    events = any(len(e) for e in w.help_edges)
    reach("m4", no_event_at_all=not events, only_self_help=events and not count, exactly_at_the_cut=7 in count.values(),
          one_below_it=6 in count.values(), a_helper_who_names_nobody=bool({a for a, _ in named} - {b for _, b in named}))
    by_class = [mean([float(i not in tied) for i in np.flatnonzero(cls == c)]) for c in range(int(cls.max()) + 1)]
    near("M4N_isolates", got["M4N_isolates"], mean(by_class), CORR)
    equal("M4_peer_help", got["M4_peer_help"], int(bool(count)))


def case_mf(seed, shift, edge):
    """MF_longgap_*: the change in correctness from one attempt at a component to the learner's next one, after 60 days or more,
    and that less the change after 1 to 6 days."""
    import gap_carry as GC
    rng = np.random.default_rng(seed)
    need(GC.GAP_LONG == 60 and tuple(GC.SHORT) == (1, 6), "60 days, and 1 to 6")
    steps = [0, 1, 6, 7, 59, 60, 61, 150]
    if edge:
        steps = {0: [0, 7, 59], 1: [0, 1, 6, 7, 59], 2: [59, 60, 61], 3: steps}[seed % 4]
    sparse = seed % 2 == 0   # each learner on one component, so that neighbours in the sorted log are different learners
    only = rng.integers(0, 6, 150)
    now, rows = {}, []
    for _ in range(0 if edge and seed % 8 == 7 else 300):
        i = int(rng.integers(0, 150 if sparse else 6))
        k = (6 * i if sparse and seed % 4 else i, int(only[i]) if sparse else int(rng.integers(0, 4)))   # numbered with gaps, or not
        now[k] = now.get(k, int(rng.integers(0, 300))) + int(rng.choice(steps))
        rows.append((*k, now[k], int(rng.random() < 0.6)))
    who, comp, cal, y = (np.array([r[j] for r in rows], int) for j in range(4))
    got = GC.mf_gap_stats(who, comp, cal, y)
    last, long_, short = {}, [], []
    for i, c, day, right in rows:
        if (i, c) in last:
            d0, r0 = last[i, c]
            (long_ if day - d0 >= 60 else short if 1 <= day - d0 <= 6 else []).append(right - r0)
        last[i, c] = day, right
    reach("mf", no_attempt=not rows, no_long_gap=bool(rows) and not long_, no_short_gap=bool(rows) and not short, both=bool(long_ and short),
          learners_on_one_component=sparse)
    L, S = (sum(v) / len(v) if v else math.nan for v in (long_, short))   # whole numbers, so the sums are exact
    for k, x in (("MF_longgap_drop", L), ("MF_short_drop", S), ("MF_longgap_vs_short", L - S)):
        nan(k, got[k]) if math.isnan(x) else equal(k, got[k], x)
    need((got["MF_n_long"], got["MF_n_short"]) == (len(long_), len(short)), "the two counts")


def case_n1low(seed, shift, edge):
    """N1_low_mean: the mean final share over the games opened at 20% or below, the first of each and its repeats."""
    rng = np.random.default_rng(seed)
    first = {C: float(rng.random()) for C in ((0.1, 0.2, 0.21, 0.3) if edge else (0.1, 0.15, 0.2, 0.3, 0.35))}
    if edge:
        first[0.1] = 0.5   # exactly at the takeover line, which is not above it
    reps, log = [None, 0, 3][seed % 3], []

    def game(w, C, rng=None):
        log.append((C, str(rng.bit_generator.state), float(rng.random())))
        return log[-1][2]
    with patched((W, "practice_game", game)):
        got = P.n1_low_mean(None, first, reps)
    k = P.N1_REPS if reps is None else reps
    low = [C for C in first if C <= 0.2]
    need(P.N1_REPS == 8, "eight further games")
    need([C for C, _, _ in log] == [C for C in low for _ in range(k)], "each low share is replayed, and no other")
    need(len({s for _, s, _ in log}) == len(log), "each further game on its own stream")
    games = [first[C] for C in low] + [v for _, _, v in log]
    reach("n1low", at_20_percent=0.2 in low, just_above_it=0.21 in first, no_repeat=k == 0, repeats=k > 0, a_share_of_exactly_half=0.5 in games)
    near("N1_low_mean", got["N1_low_mean"], mean(games), CORR)
    near("N1_low_mean_1game", got["N1_low_mean_1game"], mean([first[C] for C in low]), CORR)
    need((got["N1_low_games"], got["N1_low_takeovers"]) == (len(games), sum(v > 0.5 for v in games)), "the games, and those above half")


def case_ps_rel(seed, shift, edge):
    """PS_rel_stop_*: of a learner's wrong answers on the easiest (hardest) fifth of items, the share after which they quit. A
    sitting is a learner's answers in one subject on one day; one that ended without a quit was cut off, and its last error
    is left out."""
    rng = np.random.default_rng(seed)
    kind = seed % 4 if edge else 4   # 0 no quit column, 1 nothing in maths, 2 an empty log, 3 nobody ever right
    m = 0 if kind == 2 else 2500
    lg = dict(learner=rng.integers(0, 25, m), day=np.sort(rng.choice([0, 1, 2, 3, 4, W.SCHOOL_DAYS - 1, W.SCHOOL_DAYS], m)),
              domain=rng.integers(1 if kind == 1 else 0, W.N_DOMAINS, m), item=rng.integers(0, 10, m) + rng.choice([0, 64, 128, 640], m))
    p = np.zeros(650) if kind == 3 else rng.uniform(0.05, 0.95, 650)   # items far apart in number, and the same in two subjects
    lg["correct"] = rng.random(m) < p[lg["item"]]
    if kind != 0:
        lg["quit"] = ~lg["correct"] & (rng.random(m) < 0.5)
    got = P.ps_rel(lg)
    for suffix, domains in (("", (W.MATHS,)), ("_all", W.TAUGHT)):
        sit: dict = {}
        for j in range(m):
            if lg["domain"][j] in domains and lg["day"][j] < W.SCHOOL_DAYS:
                sit.setdefault((int(lg["learner"][j]), int(lg["day"][j]), int(lg["domain"][j])), []).append(j)
        if not suffix:
            reach("ps_rel", no_quit_column=kind == 0, nothing_in_maths=kind == 1 and not sit, empty_log=not m, nobody_ever_right=kind == 3)
        if not sit:
            need(f"PS_rel_stop_easy{suffix}" not in got, "no attempt, no key")
            continue
        first: dict = {}   # a learner's first answer to each item, in the order of sittings
        for (i, _, d), js in sorted(sit.items()):
            for j in js:
                first.setdefault((d, int(lg["item"][j])), {}).setdefault(i, bool(lg["correct"][j]))
        share = {it: sum(v.values()) / len(v) for it, v in first.items()}
        order, cuts = sorted(share.values()), {}
        for name, q in (("hard", 0.2), ("easy", 0.8)):
            h = q * (len(order) - 1)
            near(f"PS_rel cut, {name}", got[f"PS_rel_cut_{name}{suffix}"], order[int(h)] + (h - int(h)) * (order[min(int(h) + 1, len(order) - 1)] - order[int(h)]), CORR)
            cuts[name] = got[f"PS_rel_cut_{name}{suffix}"]   # the item shares are compared with the code's own double
        errors = []   # (learner, errors in a row, last of the sitting, quit there, item share)
        for (i, _, d), js in sit.items():
            run = 0
            for j in js:
                run = 0 if lg["correct"][j] else run + 1
                if run:
                    errors.append((i, min(run, 3), j == js[-1], kind != 0 and bool(lg["quit"][j]), share[d, int(lg["item"][j])]))

        def reading(es, tail):
            easy, hard = [e for e in es if e[4] >= cuts["easy"]], [e for e in es if e[4] <= cuts["hard"]]
            for name, part in (("easy", easy), ("hard", hard)):
                key = f"PS_rel_stop_{name}{tail}"
                equal(key, got[key], sum(e[2] for e in part) / len(part)) if part else nan(key, got[key])
                equal(f"errors on {name} items", got[f"PS_rel_n_{name}_err{tail}"], len(part))
            top, bottom = [], []   # Mantel-Haenszel over learner and errors in a row; an item in both sets counts as easy
            for s in {e[:2] for e in easy + hard}:
                part = [(e[4] >= cuts["easy"], e[2]) for e in es if e[:2] == s and (e[4] >= cuts["easy"] or e[4] <= cuts["hard"])]
                n = [part.count(c) for c in ((True, True), (True, False), (False, True), (False, False))]
                top.append(n[0] * n[3] / len(part))
                bottom.append(n[1] * n[2] / len(part))
            key, a, b = f"PS_rel_or{tail}", math.fsum(top), math.fsum(bottom)
            near(f"{key}, relative", got[key] * b / a, 1.0, CORR * 4) if a > 0 and b > 0 else nan(key, got[key])
        if kind == 0:
            for k in ("stop_easy", "stop_hard", "or"):
                nan(k, got[f"PS_rel_{k}{suffix}"])
            need(got[f"PS_rel_n_easy_err{suffix}"] == got[f"PS_rel_n_hard_err{suffix}"] == 0, "no quit column, nothing counted")
        else:
            kept = [e for e in errors if e[3] or not e[2]]
            reading(kept, suffix)
            equal("errors at a forced end", got[f"PS_rel_n_forced_err{suffix}"], len(errors) - len(kept))
        if not suffix:
            reading(errors, "_literal")
            equal("PS_rel_quit_log", got["PS_rel_quit_log"], int(kind != 0))


def case_sm(seed, shift, edge):
    """SM_slope: the least-squares slope of a right answer on its place in a sitting of 40, per 10 items, averaged."""
    rng = np.random.default_rng(seed)
    y = rng.random((N, 40)) < np.linspace(rng.uniform(0.1, 0.9), rng.uniform(0.1, 0.9), 40)
    if edge:
        y[: N // 2] = True   # a learner who is always right has slope 0 and is counted
        y[N // 2:N // 2 + 5] = np.arange(40) >= 20
    reach("sm", a_learner_always_right=bool(y.all(1).any()), a_learner_who_steps=edge)

    def sitting(b, d, n_items=40, raw=False):
        need((b, d, n_items, raw) == ("a branch", W.MATHS, 40, True), "forty maths items on a branch, answers kept apart")
        return y.copy(), None
    with patched((W, "test_score", sitting), (W, "branch", lambda q: "a branch")):
        got = P.stamina_stats(None)
    sxx = 40 * (40 ** 2 - 1) / 12
    slope = [10 * sum((2 * j - 39) * int(v) for j, v in enumerate(row)) / 2 / sxx for row in y.tolist()]
    near("SM_slope", got["SM_slope"], mean(slope), CORR)
    near("SM_t over root n, times the slopes' SD", got["SM_t"] / math.sqrt(N) * math.sqrt(var(slope, 1)), mean(slope), CORR)
    for q in range(4):
        equal(f"SM_q{q + 1}", got[f"SM_q{q + 1}"], int(y[:, 10 * q:10 * q + 10].sum()) / (10 * N))
    with patched((W, "test_score", lambda *a, **k: (~y, None)), (W, "branch", lambda q: q)):
        near("SM_slope, sign", P.stamina_stats(None)["SM_slope"], -got["SM_slope"], CORR)


def case_nwi(seed, shift, edge):
    """NWi_wicked_pooled: raters needed for a generalisability of .8. The learner and residual variances of a crossed
    learners-by-raters design, summed over 50 panels of ten raters on each landscape; the answer is 4 x residual / learner."""
    import open_tasks as O
    rng = np.random.default_rng(seed)
    n, lands = int(rng.integers(5, 40)), int(rng.integers(1, 4))
    flat = edge and seed % 2 == 1   # every learner's solution has one value: nothing differs but the raters' error
    value = [np.repeat(rng.random((1, 3)), n, 0) if flat else rng.random((n, 3)) * 2.0 ** -int(shift) for _ in range(lands)]
    scores, real = [], O.rater_components

    def keep(x):
        scores.append(x.copy())
        return real(x)
    finals = [(i, np.zeros((n, 10))) for i in range(lands)]
    with patched((O, "values", lambda land, X: value[land]), (O, "rater_components", keep)):
        got, same = O.wicked_pooled(finals, seed), O.wicked_pooled(finals, seed)
    need(len(scores) == 100 * lands and all(x.shape == (n, 10) for x in scores), "fifty panels of ten raters on each landscape")
    resid, learner = [], []
    for x in scores[:50 * lands]:   # the mean squares from sums of squares, where the code takes residuals
        v = (x - x.mean()).tolist()   # moving every score alike moves no variance, and loses no digits to the common level
        total = math.fsum(map(math.fsum, v)) ** 2 / (10 * n)
        rows = math.fsum(math.fsum(r) ** 2 for r in v) / 10 - total
        cols = math.fsum(math.fsum(c) ** 2 for c in zip(*v)) / n - total
        ms = (math.fsum(q * q for r in v for q in r) - total - rows - cols) / (9 * (n - 1))
        resid.append(ms)
        learner.append((rows / (n - 1) - ms) / 10)
    r, p = math.fsum(resid), math.fsum(learner)
    reach("nwi", learners_alike=flat, undefined=p <= 0, several_landscapes=lands > 1, small_spread=not flat and shift > 4)
    if p < 1e-12:
        nan("NWi_wicked_pooled", got)
    elif p > 1e-3 * r:   # the learner variance is a difference: of a mean square and the residual one it is compared with
        near("NWi_wicked_pooled, relative", got * p / (4 * r), 1.0, CORR * max(1.0, r / p))
    need(same == got or (math.isnan(got) and math.isnan(same)), "its own stream: a second call gives the same number")
    if not flat and n > 8 and shift < 1:   # what a score is: ten raters' weights on the goals, summing to one, and error of SD .02
        fits = [np.linalg.lstsq(value[0], x, rcond=None) for x in scores[:50]]
        w = np.concatenate([f[0] for f in fits], 1)
        sd = math.sqrt(sum(float(f[1].sum()) for f in fits) / (500 * (n - 3)))
        need(0.98 < w.sum(0).mean() < 1.02 and 0.018 < sd < 0.022, "weights that sum to one, and rater error of SD .02")
        need(0.026 < float(w.var()) < 0.04, "weights spread as Dirichlet(2, 2, 2), whose variance is 2 / 63")


# case: (test, functions it covers (patterns.py's, or file:function), scored keys)
CASES = {
    "v8e": (case_v8e, ["v8e_stats", "corr"], ["V8E_C2_class_support", "V8E_r_P_value_within_a70", "V8E_r_value_beta", "V8E_stab_value"]),
    "readout": (case_readout, ["readout"], []),
    "v8e6": (case_v8e6, ["v8e6_stats"], ["V8F_EY4_within_r"]),
    "v8e4": (case_v8e4, ["v8e4_stats"], ["V8E4_PF2_value_direct"]),
    "v8e5": (case_v8e5, ["v8e5_stats"], ["V8E5_effort_on_value_given_sc"]),
    "v5b": (case_v5b, ["v5b_patterns"], ["G3_value", "S1_harvesters"]),
    "kp": (case_kp, ["kp_end", "density"], ["KPa_diff", "KPc_l1", "KPc_ratio", "KPc_second_ord"]),
    "h_ask": (case_h_ask, ["h_ask_route"], ["H_peer_share", "H_r_ask_map", "H_r_ask_pap", "H_r_ask_pav"]),
    "kpbt": (case_kpbt, ["kp_term_end", "kp_term_pooled"], ["KPbT_strong", "KPbT_weak_e"]),
    "kpbt_e": (case_kpbt, ["kp_end"], ["KPb_strong", "KPb_weak_e"]),
    "c4s": (case_c4s, ["v7d_end", "c4_loo_thirds", "loo_deciles"], ["C4S_top"]),
    "n1": (case_n1, ["n1_tipping"], ["N1_high"]),
    "lb": (case_lb, ["lb_known"], ["LB_ratio_k"]),
    "p6": (case_p6, ["p5_p6_rich"], ["P6_support"]),
    "ps2": (case_ps2, ["ps_skill_builder"], ["PS2_share"]),
    "m1": (case_m1, ["m1_m2_discussion"], ["M1_switch_rw"]),
    "m3": (case_m3, ["m3_central"], ["M3_right_hub"]),
    "at2": (case_at2, ["v6b_end"], ["AT2_r"]),
    "p13": (case_p13, ["summer_loss"], ["P13_summer_loss"]),
    "p2": (case_p2, ["self_concept_r"], ["P2_self_concept"]),
    "re4": (case_re4, ["explore_selfconcept.py:reciprocal_latent"], ["RE4_r", "RE4_coef"]),
    "nwi": (case_nwi, ["open_tasks.py:wicked_pooled", "open_tasks.py:rater_components"], ["NWi_wicked_pooled"]),
    "ae": (case_ae, ["ae_week_stats"], ["AE_r_bel", "AE_r_beta", "AE_r_tsup", "AE_r_val"]),
    "dc4": (case_dc4, ["explore_selfconcept.py:stats"], ["DC4_near_minus_far"]),
    "g2": (case_g2, ["g2_time_share"], ["G2_share_time"]),
    "kp_items": (case_kp_items, ["trap_items", "kinds_on", "instrument"], []),
    "kpb": (case_kpb, ["kp_before"], ["KPb_before"]),
    "m4": (case_m4, ["m4_nominations"], ["M4N_isolates"]),
    "mf": (case_mf, ["gap_carry.py:mf_gap_stats"], ["MF_longgap_drop", "MF_longgap_vs_short"]),
    "n1low": (case_n1low, ["n1_low_mean"], ["N1_low_mean"]),
    "ps_rel": (case_ps_rel, ["ps_rel", "ps_or", "ps_prep"], ["PS_rel_stop_easy", "PS_rel_stop_hard"]),
    "sm": (case_sm, ["stamina_stats"], ["SM_slope"]),
}


def drawn(test, examples):
    """The test over drawn (seed, shift in SDs, edge) and, always, one plain and one edge input."""
    from hypothesis import example, given, settings, strategies as st
    g = given(seed=st.integers(0, 2 ** 32 - 1), shift=st.floats(0, 10), edge=st.booleans())(lambda seed, shift, edge: test(seed, shift, edge))
    g = example(seed=1, shift=10.0, edge=True)(example(seed=0, shift=0.0, edge=False)(g))
    return settings(max_examples=examples, deadline=None, database=None, derandomize=True)(g)


def main() -> int:
    if "--list" in sys.argv:
        for name, (f, fns, keys) in CASES.items():
            print(f"{name:8s} {', '.join(keys) or 'a helper several keys share'}  [{', '.join(fns) or 'inline in main()'}]")
        print("no case:", ", ".join(NO_CASE))
        print("assumed, not shown:", *ASSUMED, sep="\n  ")
        return 0
    bad = []
    for name, (test, _, keys) in CASES.items():
        try:
            drawn(test, 60)()
            missed = [k for k, v in REACH.get(name, {}).items() if not v]   # an edge no input reached is an edge not tested
            need(not missed, f"never reached: {', '.join(missed)}")
            print(f"PASS  {name}  {', '.join(keys)}")
        except Exception as e:   # noqa: BLE001  every failure is reported by its case
            bad.append(name)
            print(f"FAIL  {name}  {type(e).__name__}: {str(e).splitlines()[0][:200] if str(e) else ''}")
    print("largest gaps, in ulps of 1: " + ", ".join(f"{k} {v:.0f}" for k, v in sorted(WORST.items())))
    print("inputs in each edge region: " + "; ".join(f"{c}: " + ", ".join(f"{k} {v}" for k, v in r.items()) for c, r in REACH.items()))
    print("ALL PASS" if not bad else "FAILED: " + ", ".join(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
