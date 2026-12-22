"""Property tests of scored statistics' definitions: each on constructed inputs, against an independent computation.

    python3 checks/test_scored_statistics.py             # every case, 60 drawn inputs each (seconds)
    python3 checks/test_scored_statistics.py --list      # the cases, the keys each covers, and what it leaves out

Before this file, 25 of the statistics the model is fitted to were checked only by the fast tier's IDENTITY, which says a
value did not change, never that it was right. Each case below calls the statistic's own code in patterns.py (or
explore_selfconcept.py) on inputs Hypothesis draws, with the simulator's calls it makes (an answer, a sitting, a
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
verified. (2) KPc_ratio is the leading eigenvalue over the second, and is infinite when every learner answers from one
model: the case pins that as it is, and a statistic an emulator reads would better be undefined (NaN) there. (3) The four INLINE keys are written inside a main(): the test runs that statement as it stands in the file, so
the formula is covered and the inputs main() gives it are not. (4) C4S_top and NWi_wicked_pooled have no case here.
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

    def traps(b, k, ctx=None):
        return [(k, "school", j) if ctx == 0 else (k, "everyday", j) if ctx == 1 else (k, "all", j)
                for j in range(7 if ctx is None else items[k])]   # seven, of which the density reads five

    def answers(b, idx, k, its, inst=None):
        return np.column_stack([kinds[i[0], i[1]][idx, i[2]] for i in its])
    w = types.SimpleNamespace(mis_comps=comps, cls=classes(rng, N, True), teacher_knows=rng.random((4, W.PER_DOMAIN * W.N_DOMAINS)) < 0.5)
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
    lead, ratio = [], []
    for c in used:
        U = np.array([[math.sqrt(row.count(j) / 5) for j in range(3)] for row in kinds[c, "all"][:, :5].tolist()])
        s = np.linalg.svd(U, compute_uv=False) ** 2 / N
        lead.append(s[0]); ratio.append(s[0] / s[1] if s[1] > 0 else math.inf)
    near("KPc_l1", got["KPc_l1"], mean(lead), CORR)
    if 1 in used and edge:   # the open gap in the docstring: the ratio has a pole where every learner holds one model
        need(math.isinf(got["KPc_ratio"]), "one model held by everyone: the ratio is infinite, not a large number")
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


# ---- keys written inside a main(): the statement itself, compiled from the file
INLINE = {"P13_summer_loss": "patterns.py", "P2_self_concept": "patterns.py", "RE4_r": "explore_selfconcept.py",
          "RE4_coef": "explore_selfconcept.py"}
SOURCE = {f: ast.parse((MODEL / f).read_text()) for f in set(INLINE.values())}


def inline_nodes(key, tree=None):
    """The statements of main() that write the key: one assignment, or for RE4_* the four that build `re` and average it."""
    main = next(n for n in (tree or SOURCE[INLINE[key]]).body if isinstance(n, ast.FunctionDef) and n.name == "main")
    if key.startswith("RE4"):
        i = next(i for i, s in enumerate(main.body) if isinstance(s, ast.For) and any(
            isinstance(x, ast.Constant) and x.value == key for x in ast.walk(s)))
        return main.body[i - 2:i + 2]
    hits = [s for s in ast.walk(main) if isinstance(s, ast.Assign) and isinstance(s.targets[0], ast.Subscript)
            and isinstance(s.targets[0].slice, ast.Constant) and s.targets[0].slice.value == key]
    need(len(hits) == 1, f"{key} is written once in main()")
    return hits


def run_inline(key, ns, tree=None):
    exec(compile(ast.Module(body=inline_nodes(key, tree), type_ignores=[]), key, "exec"), ns)


TREES: dict = {}   # a mutated file's tree, set by tools/mutation_statistics.py


def case_p13(seed, shift, edge):
    """P13_summer_loss: the fall in the cohort's mean over the summer, in SDs (n - 1) of the spring sitting."""
    rng = np.random.default_rng(seed)
    before = rng.random(N)
    after = before * (1 if edge else rng.uniform(0.5, 1)) - rng.random(N) * 0.1
    ns = {"r": {}, "before": before, "after": after}
    run_inline("P13_summer_loss", ns, TREES.get("patterns.py"))
    b, a = [float(v) for v in before], [float(v) for v in after]
    near("P13_summer_loss", ns["r"]["P13_summer_loss"], (mean(b) - mean(a)) / math.sqrt(var(b, 1)), CORR)
    need(ns["r"]["P13_summer_loss"] > 0, "a loss is positive")


def case_p2(seed, shift, edge):
    rng = np.random.default_rng(seed)
    beta = related(rng, N, W.N_DOMAINS, shift).T
    ns = {"r": {}, "w": types.SimpleNamespace(beta=beta), "W": W, "corr": P.corr}
    run_inline("P2_self_concept", ns, TREES.get("patterns.py"))
    near("P2_self_concept", ns["r"]["P2_self_concept"], r_(beta[:, W.MATHS], beta[:, W.VERBAL]), CORR)


def case_re4(seed, shift, edge):
    """RE4_r and RE4_coef: self-concept's year-to-year correlation, and its slope with both years' tests held, each the mean
    over subjects."""
    import explore_selfconcept as X
    rng = np.random.default_rng(seed)
    d = len(X.T)
    f = rng.normal(size=(N, d))
    mk = lambda: f * rng.uniform(-0.8, 0.8, d) + rng.normal(size=(N, d)) * 0.7
    t1, s1, t2, s2 = mk(), mk(), mk(), mk()
    ns = dict(vars(X), waves=[(t1, s1, None), (t2, s2, None)], out={})
    run_inline("RE4_r", ns, TREES.get("explore_selfconcept.py"))
    got = ns["out"]["reciprocal_latent"]
    near("RE4_r", got["RE4_r"], mean([r_(s1[:, j], s2[:, j]) for j in range(d)]), CORR)
    want = []
    for j in range(d):
        b, det = _three(s2[:, j], s1[:, j], t1[:, j], t2[:, j])
        if det < 0.05:
            return
        want.append(b[0])
    near("RE4_coef", got["RE4_coef"], mean(want), SLOPE)


# case: (test, {file: functions it covers}, scored keys)
CASES = {
    "v8e": (case_v8e, ["v8e_stats", "corr"], ["V8E_C2_class_support", "V8E_r_P_value_within_a70", "V8E_r_value_beta", "V8E_stab_value"]),
    "readout": (case_readout, ["readout"], []),
    "v8e6": (case_v8e6, ["v8e6_stats"], ["V8F_EY4_within_r"]),
    "v8e4": (case_v8e4, ["v8e4_stats"], ["V8E4_PF2_value_direct"]),
    "v8e5": (case_v8e5, ["v8e5_stats"], ["V8E5_effort_on_value_given_sc"]),
    "v5b": (case_v5b, ["v5b_patterns"], ["G3_value", "S1_harvesters"]),
    "kp": (case_kp, ["kp_end", "density"], ["KPa_diff", "KPc_l1", "KPc_ratio"]),
    "n1": (case_n1, ["n1_tipping"], ["N1_high"]),
    "lb": (case_lb, ["lb_known"], ["LB_ratio_k"]),
    "p6": (case_p6, ["p5_p6_rich"], ["P6_support"]),
    "ps2": (case_ps2, ["ps_skill_builder"], ["PS2_share"]),
    "m1": (case_m1, ["m1_m2_discussion"], ["M1_switch_rw"]),
    "m3": (case_m3, ["m3_central"], ["M3_right_hub"]),
    "at2": (case_at2, ["v6b_end"], ["AT2_r"]),
    "p13": (case_p13, [], ["P13_summer_loss"]),
    "p2": (case_p2, [], ["P2_self_concept"]),
    "re4": (case_re4, [], ["RE4_r", "RE4_coef"]),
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
            print(f"{name:8s} {', '.join(keys) or 'the readout every V8 key draws'}  [{', '.join(fns) or 'inline in main()'}]")
        print("no case: C4S_top, NWi_wicked_pooled")
        return 0
    bad = []
    for name, (test, _, keys) in CASES.items():
        try:
            drawn(test, 60)()
            print(f"PASS  {name}  {', '.join(keys)}")
        except Exception as e:   # noqa: BLE001  every failure is reported by its case
            bad.append(name)
            print(f"FAIL  {name}  {type(e).__name__}: {str(e).splitlines()[0][:200] if str(e) else ''}")
    print("largest gaps, in ulps of 1: " + ", ".join(f"{k} {v:.0f}" for k, v in sorted(WORST.items())))
    print("ALL PASS" if not bad else "FAILED: " + ", ".join(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
