"""
Exploratory, not a registered run: the current model on review K14's self-concept structure patterns
(DC1-DC4, BF1-BF2, DV1, RE1, RE2, RE4), seed 0 only, as the null before a self-concept registration.
Waves are the ends of school years 1 and 2 (days 180 and 360). Self-concept is reported latent (beta)
and observed (beta plus noise at reliability .85).

    python3 explore_selfconcept.py
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import numpy as np

import world as W

GRADES = {}
GRADE_S, GRADE_C = 0.284, 0.118  # teacher grade shares (solved before any run; PREREGISTRATION)
SEED, REL = int(os.environ.get("SEED", "0")), 0.85
T = list(W.TAUGHT)


def z(x):
    return (x - x.mean(0)) / x.std(0)


def ols(y, X):
    X = np.column_stack([np.ones(len(y)), X])
    return np.linalg.lstsq(X, y, rcond=None)[0][1:]


SPREAD = {}


def wave(w):
    b = W.branch(w)
    tests = z(np.column_stack([W.test_score(b, d) for d in T]))
    SPREAD[len(SPREAD)] = {"P2a_achievement_r": float(np.corrcoef(tests[:, T.index(W.MATHS)], tests[:, T.index(W.VERBAL)])[0, 1]),
                           "beta_sd": float(w.beta[:, T].std(0).mean()), "value_sd": float(w.value[:, T].std(0).mean()),
                           "value_mean": float(w.value[:, T].mean())}
    GRADES[len(GRADES)] = grades(w, len(GRADES))
    return tests, w.beta[:, T].copy(), w.cls.copy()


def grades(w, year):
    """Grade-like achievement per taught domain (David's decision 2026-11-03, PREREGISTRATION "DC rows on grades"):
    proportion correct over the school year's practice so far (year 0: before the summer; year 1: after), z-scored.
    Marsh et al. 2015's dimensional-comparison rows use midterm grades (K14 1.4), not separate tests. Reads the log only."""
    lg = W.logs(w)
    yr = (lg["day"] < W.SUMMER_AT) if year == 0 else (lg["day"] >= W.SUMMER_AT)
    cols = []
    for d in T:
        m = yr & (lg["domain"] == d)
        i = lg["learner"][m].astype(int)
        n = np.bincount(i, minlength=W.N_LEARNERS)
        cols.append(np.bincount(i, weights=lg["correct"][m].astype(float), minlength=W.N_LEARNERS) / np.maximum(n, 1))
    acc = z(np.column_stack(cols))
    # teacher grade (PREREGISTRATION "Teacher grade in the harness"): achievement, conduct (pi) and noise, sized on K52 and
    # Marsh et al. 2015 S1; own stream; read by the harness only
    s_, c_ = GRADE_S, GRADE_C
    pi = z(np.asarray(w.pi, float).reshape(len(acc), -1).mean(1))[:, None]
    g_rng = np.random.default_rng([SEED, 9930, year])
    base = np.sqrt(s_) * acc + np.sqrt(c_) * pi
    noise_var = np.maximum(1e-9, 1 - base.var(0))
    return {"acc": acc, "grade": z(base + np.sqrt(noise_var) * g_rng.standard_normal(acc.shape))}


def _angle(num, den, lo):
    """atan2(num, den) wrapped to [lo, lo + 2 pi) (D0041). tan of it is num / den wherever den > 0, and it is continuous
    through den = 0, so a ratio band (r1, r2) on a positive denominator is the band (atan r1, atan r2) here. The cut (the
    ray at angle lo) lies where neither the source nor the runs go."""
    return float((np.arctan2(num, den) - lo) % (2 * np.pi) + lo)


DC4_SOURCE_NEAR = ((W.MATHS, W.SCIENCE),)  # the near pair the on-age sources measure (Guo et al. 2018: maths, science)
DC4_VH = (W.VERBAL, W.HISTORY)  # the pair the sources do not settle: reading-writing (Ehm et al. 2013) is near; history is unread


def dc4_readings(R):
    """DC4 (near-pair minus far-pair self-concept r) once per reading of the pair map (D0051), on the domains' names, not
    world.FAMILY, so a family rival does not move them. DC4_near_minus_far reads world.FAMILY (maths-science and
    verbal-history near). The on-age sources settle maths-science as near and do not settle verbal-history:
      DC4_vh_far  near: maths-science; far: the four cross pairs and verbal-history;
      DC4_vh_out  near: maths-science; far: the four cross pairs; verbal-history in neither;
      DC4_vh_near near: maths-science and verbal-history; far: the four cross pairs (DC4_near_minus_far under the
                  default family map).
    SC_r_ms and SC_r_vh are the two pairs' r. R: the self-concept correlation matrix over T. Draws nothing."""
    at = {d: T.index(d) for d in T}
    r = lambda a, b: float(R[at[a], at[b]])
    pairs = [(T[i], T[j]) for i in range(len(T)) for j in range(i + 1, len(T))]
    key = lambda a, b: frozenset((a, b))
    ms = [key(*p) for p in DC4_SOURCE_NEAR]
    vh = key(*DC4_VH)
    cross = [p for p in pairs if key(*p) not in ms and key(*p) != vh]
    rms = float(np.mean([r(*p) for p in DC4_SOURCE_NEAR]))
    rcross = [r(*p) for p in cross]
    rvh = r(*DC4_VH)
    return {"SC_r_ms": rms, "SC_r_vh": rvh,
            "DC4_vh_far": rms - float(np.mean(rcross + [rvh])),
            "DC4_vh_out": rms - float(np.mean(rcross)),
            "DC4_vh_near": float(np.mean([rms, rvh])) - float(np.mean(rcross))}


def stats(tests, sc, cls):
    out = {}
    near, far, match, ratio_n, ratio_f = [], [], [], [], []
    for j, d in enumerate(T):
        c = ols(sc[:, j], tests)
        nj = T.index(W.FAMILY[d])
        fj = [i for i in range(len(T)) if i not in (j, nj)]
        match.append(c[j]); near.append(c[nj]); far.append(np.mean(c[fj]))
        ratio_n.append(c[nj] / c[j]); ratio_f.append(np.mean(c[fj]) / c[j])
    out.update({"DC_match": float(np.mean(match)), "DC1_near": float(np.mean(near)), "DC2_far": float(np.mean(far)),
                "DC2_gap": float(np.mean(near) - np.mean(far)), "DC3_near_ratio": float(np.mean(ratio_n)),
                "DC3_far_ratio": float(np.mean(ratio_f))})
    # D0041: DC3_far_ratio averages per-domain ratios whose denominator (the matching path) crosses 0 where V8E4_ES < 0,
    # so one domain can send it anywhere. The angle of the mean far path against the mean matching path has no pole.
    out["DC3_far_angle"] = _angle(float(np.mean(far)), float(np.mean(match)), -0.75 * np.pi)
    R = np.corrcoef(sc.T)
    near_r = [R[T.index(d), T.index(W.FAMILY[d])] for d in T]
    far_r = [R[i, j] for i in range(len(T)) for j in range(len(T)) if i < j and T[j] != W.FAMILY[T[i]]]
    out.update({"DC4_near_minus_far": float(np.mean(near_r) - np.mean(far_r)), "SC_r_near": float(np.mean(near_r)),
                "SC_r_far": float(np.mean(far_r)), "DV1_r_maths_verbal": float(R[T.index(W.MATHS), T.index(W.VERBAL)])})
    out.update(dc4_readings(R))
    ctx, ind = [], []
    for j in range(len(T)):
        cm = np.array([tests[cls == c, j].mean() for c in cls])
        c = ols(sc[:, j], np.column_stack([tests[:, j], cm]))
        ind.append(c[0]); ctx.append(c[1])
    out.update({"BF1_context": float(np.mean(ctx)), "BF2_ratio": float(np.mean(ctx) / np.mean(ind))})
    # D0041: BF2_ratio's denominator (the individual coefficient) crosses 0 where V8E4_ES < 0; report it, and the angle
    out.update({"BF_ind": float(np.mean(ind)), "BF2_angle": _angle(float(np.mean(ctx)), float(np.mean(ind)), -1.25 * np.pi)})
    jm, jv = T.index(W.MATHS), T.index(W.VERBAL)
    fit = np.column_stack([np.ones(len(sc)), tests[:, [jm, jv]]]) @ np.r_[0, ols(sc[:, jm], tests[:, [jm, jv]])]
    out["R2_maths"] = float(1 - ((sc[:, jm] - fit) ** 2).mean() / sc[:, jm].var())
    return out


def observed(sc, rng):
    s = z(sc)
    return z(s + rng.normal(scale=np.sqrt((1 - REL) / REL), size=s.shape))


def reciprocal_latent(t1, s1, t2, s2):
    """RE1, RE2, RE4_coef and RE4_r from two years' tests and latent self-concepts (learners x subjects), each the mean over
    subjects: last year's test on this year's self-concept, last year's self-concept on this year's test, and
    self-concept's own slope with both tests held and its plain correlation."""
    re = {"RE1": [], "RE2": [], "RE4_coef": [], "RE4_r": []}
    for j in range(len(T)):
        a1, a2, c1, c2 = t1[:, j], t2[:, j], z(s1[:, j]), z(s2[:, j])
        re["RE1"].append(ols(c2, np.column_stack([c1, a1]))[1])
        re["RE2"].append(ols(a2, np.column_stack([a1, c1]))[1])
        re["RE4_coef"].append(ols(c2, np.column_stack([c1, a1, a2]))[0])
        re["RE4_r"].append(np.corrcoef(c1, c2)[0, 1])
    return {k: float(np.mean(v)) for k, v in re.items()}


def main():
    w = W.build(SEED)
    rng = np.random.default_rng(9910 + SEED)
    waves = []
    for day in range(W.SCHOOL_DAYS):
        if day == W.SUMMER_AT:
            waves.append(wave(w))
            W.decay_to(w, W.calendar(day))
        W.school_day(w)
    waves.append(wave(w))
    out = {}
    for name, (tests, sc, cls) in zip(("year1", "year2"), waves):
        out[name] = {"latent": stats(tests, z(sc), cls), "observed": stats(tests, observed(sc, rng), cls)}
    g_rng = np.random.default_rng(9920 + SEED)  # own stream: the registered rows above keep their draws
    for k, (name, (_t, sc, cls)) in enumerate(zip(("year1", "year2"), waves)):
        out[name]["observed_grades"] = stats(GRADES[k]["acc"], observed(sc, g_rng), cls)  # practice accuracy (3 Nov)
        out[name]["latent_grades"] = stats(GRADES[k]["acc"], z(sc), cls)
        gr = GRADES[k]["grade"]
        out[name]["observed_teacher_grade"] = stats(gr, observed(sc, np.random.default_rng([SEED, 9931, k])), cls)
        jn = [T.index(W.FAMILY[d]) for d in T]
        # pre-escalation review d3 (2026-11-04): within-class DC rows (Marsh et al. 2015 is a multilevel model of 51
        # classes); predictors and self-concept centred on their class means. And d1: class share of each readout's
        # variance and the within-class near-pair r. Report-only; own stream for the readout.
        def wc(x):
            m = np.zeros_like(x)
            for c in np.unique(cls):
                m[cls == c] = x[cls == c].mean(0)
            return x - m
        obs_wc = observed(sc, np.random.default_rng([SEED, 9932, k]))
        for lab, X in (("tests", _t), ("acc", GRADES[k]["acc"])):
            out[name][f"within_class_{lab}"] = stats(wc(X), wc(obs_wc), cls)
            Xw = wc(X)
            out[name][f"class_share_{lab}"] = float(np.mean(1 - Xw.var(0) / X.var(0)))
            out[name][f"within_class_near_r_{lab}"] = float(np.mean([np.corrcoef(Xw[:, j], Xw[:, jn[j]])[0, 1] for j in range(len(T))]))
        out[name]["teacher_grade_checks"] = {
            "r_grade_own_test": float(np.mean([np.corrcoef(gr[:, j], _t[:, j])[0, 1] for j in range(len(T))])),
            "r_grade_near": float(np.mean([np.corrcoef(gr[:, j], gr[:, jn[j]])[0, 1] for j in range(len(T))]))}
    (t1, s1, _), (t2, s2, _) = waves
    out["reciprocal_latent"] = reciprocal_latent(t1, s1, t2, s2)
    # RE3: cross-domain self-concept -> achievement, maths and verbal (both directions, latent and observed)
    jm, jv = T.index(W.MATHS), T.index(W.VERBAL)
    o1 = observed(s1, rng)
    for name, S1 in (("latent", z(s1)), ("observed", o1)):
        c_v = ols(t2[:, jv], np.column_stack([t1[:, jv], t1[:, jm], S1[:, jv], S1[:, jm]]))[3]
        c_m = ols(t2[:, jm], np.column_stack([t1[:, jm], t1[:, jv], S1[:, jm], S1[:, jv]]))[3]
        out[f"RE3_{name}"] = float((c_v + c_m) / 2)
        out[f"RE2_{name}"] = float(np.mean([ols(t2[:, j], np.column_stack([t1[:, j], S1[:, j]]))[1] for j in range(len(T))]))
    out["spread"] = SPREAD
    tag = os.environ.get("TAG")
    Path(__file__).with_name("out").joinpath(f"explore-selfconcept{('-' + tag) if tag else ''}-seed{SEED}.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
