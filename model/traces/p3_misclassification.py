"""P3 under exposure misclassification (decision): do the memory trio and its rivals predict separable retention
for "failure followed by the answer" events when a share 1 - pi of flagged events had no real exposure?

Simulator output only. No corpus is read: the only corpus-derived inputs are the positivity counts printed in
a separate study (learners and events with a same-skill return >= 7 / 14 / 28 d), which
set the sample sizes. The rule, the closed forms and the verdict were written first in traces/p3_misclassification.md.

The trio (MEM_FLOOR), R1 (MEM_FLOOR 2 / MEM_C), R2 (MEM_SAV) and R3 (MEM_INTF) are specified but not built, so each
model's prediction is its stated closed form applied to real simulator states: every new-day non-guess failure on a
single-component item, harvested by wrapping world.space() and world.lessons() read-only (the wrappers call the
originals unchanged and draw from their own stream, so the world's draws are untouched). world.py defaults are not
changed; the base-s2 harness flags are set on the module in this process only.

    python3 traces/p3_misclassification.py harvest <seed> <out.npz>     # spent seeds 0-2, one core each
    python3 traces/p3_misclassification.py analyse <out.json> <npz>...  # closed forms, misclassification, SE
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

BASE = dict(INSTR_2C=1, COMPOSITE_CR=1, HARNESS_1101=1, HARNESS_1101B=1, PSTATE=1, GUESS_NO_RETRIEVAL=1,
            COPY_NO_RETRIEVAL=1)
CONSTS = {"table4": (-4.51, 1.03, 0.55), "nine_cell": (-6.20, 1.67, 0.48)}  # design note section 1(a): arithmetic
GAP_CAP = 56
HALF_MAX = 2000.0  # world.py HALF_MAX
GAPS = (7, 14, 28)
PIS = (0.77, 0.85, 0.92, 1.0)
Z_BAR = 2.8
REPS = 400
# retention-floor README positivity (learners, events at >= 7 d); events at 14 / 28 d scaled by the learner ratio
CORPORA = {"assist_longitudinal": {"learners": {7: 577, 14: 551, 28: 491}, "events7": 1174},
           "edm_cup_2023": {"learners": {7: 14845, 14: 11355, 28: 6832}, "events7": 147804}}


def harvest(seed: int, out: str):
    import world as W
    for k, v in BASE.items():
        setattr(W, k, v)
    W.N_LEARNERS = 500
    w = W.build(seed)
    N, K = w.theta.shape
    rng = np.random.default_rng([seed, 7717])
    ratio = {c: bg / bn for c, (b0, bn, bg) in CONSTS.items()}
    neff = {c: np.zeros((N, K)) for c in CONSTS}
    last_cnt = np.full((N, K), -1, int)
    day_cnt = np.full((N, K), -1, int)
    shrinks = np.zeros((N, K), int)
    rec = {key: [] for key in ("i", "k", "cal", "theta", "theta0", "peak", "L", "half", "shrinks", "gap",
                               "neff_table4", "neff_nine_cell", "s", "a", "delta")}
    orig_space, orig_lessons = W.space, W.lessons

    def count(i, k, cal):
        """One session per learner-component per day (E4), weight (1 + min(gap, 56))^(bg/bn), gap_1 = 0."""
        fresh = day_cnt[i, k] != cal
        i, k = i[fresh], k[fresh]
        if len(i) == 0:
            return
        # duplicates within one call: keep the first
        key = i * K + k
        _, first = np.unique(key, return_index=True)
        i, k = i[first], k[first]
        gap = np.where(last_cnt[i, k] >= 0, np.minimum(GAP_CAP, cal - last_cnt[i, k]), 0)
        for c in CONSTS:
            neff[c][i, k] += (1 + gap) ** ratio[c]
        last_cnt[i, k] = cal
        day_cnt[i, k] = cal

    def space(w_, i, k, cal, y, g=None):
        i, k, y = np.asarray(i), np.asarray(k), np.asarray(y, bool)
        last = w_.last_prac[i, k]
        new = (last >= 0) & (cal - last >= 1)
        fail = new & ~y
        if fail.any():
            fi, fk = i[fail], k[fail]
            L = w_.limit()
            th = w_.theta[fi, fk]
            items = w_.practice_items[fk, (rng.random(len(fk)) * w_.practice_n[fk]).astype(int)]
            s = (W.FAIL_LEARN * W.G_PRACTICE * W.ROLE_GAIN_FAIL * W.rate(w_, fi)
                 * np.maximum(0, 1 - th / L[fi, fk]))
            gap = np.where(last_cnt[fi, fk] >= 0, np.minimum(GAP_CAP, cal - last_cnt[fi, fk]), 0)
            vals = dict(i=fi, k=fk, cal=np.full(len(fi), cal), theta=th, theta0=w_.theta0[fi, fk],
                        peak=w_.peak[fi, fk], L=L[fi, fk], half=w_.half[fi, fk], shrinks=shrinks[fi, fk], gap=gap,
                        neff_table4=neff["table4"][fi, fk], neff_nine_cell=neff["nine_cell"][fi, fk], s=s,
                        a=(w_.item_a[items] if w_.item_a is not None else np.ones(len(items))), delta=w_.delta_item[items])
            for key, v in vals.items():
                rec[key].append(np.asarray(v, float))
        orig_space(w_, i, k, cal, y, g)
        if new.any():
            ok = new & y
            exposed = new & ~y & (np.asarray(g) == 0) if g is not None else np.zeros_like(new)
            cnt = ok | exposed
            count(i[cnt], k[cnt], cal)
            if not W.M1F:
                shrinks[i[new & ~y], k[new & ~y]] += 1

    def lessons(w_):
        before = w_.last_prac.copy()
        orig_lessons(w_)
        today = W.calendar(w_.day)
        ii, kk = np.nonzero((w_.last_prac == today) & (before != today))
        if len(ii):
            count(ii, kk, today)

    W.space, W.lessons = space, lessons
    for _ in range(W.SUMMER_AT):
        W.school_day(w)
    arr = {key: np.concatenate(v) for key, v in rec.items()}
    arr["seed"] = np.full(len(arr["i"]), seed, float)
    np.savez_compressed(out, **arr)
    print(json.dumps({"seed": seed, "events": int(len(arr["i"])), "learners": int(len(np.unique(arr["i"])))}))


def ability(th):
    return 1.6 * np.log(np.maximum(th, 1e-3) / 0.6)


def prob(th, a, d):
    return 1 / (1 + np.exp(-a * (ability(th) - d)))


def floor_of(e, neff, const):
    b0, bn, bg = const
    f = 1 / (1 + np.exp(-(b0 + bn * np.log(np.maximum(neff, 1e-9)))))
    return np.minimum(e["peak"], e["theta0"] + f * np.maximum(0, e["peak"] - e["theta0"]))


def decay_floor(th, floor, t, h):
    return np.where(th > floor, floor + (th - floor) / (1 + t / h), th)


def predictions(e, t, const="table4", s_on=False, rho=1.0, sav_k=1.0):
    """Delta per event (p exposed - p unexposed) for TRIO, R1, R2, R3, CURRENT, from the closed forms in the .md."""
    c = CONSTS[const]
    # attempt() adds the failure's gain to theta before space() runs, and peak catches up later: both arms start from
    # peak = max(peak, theta), so an exposure-free difference cannot come from the bookkeeping order
    e = dict(e, peak=np.maximum(e["peak"], e["theta"]))
    hT = np.minimum(HALF_MAX, e["half"] / (0.85 ** e["shrinks"]))
    neff0 = e[f"neff_{const}"]
    w_add = (1 + e["gap"]) ** (c[2] / c[1])
    neff1 = neff0 + w_add
    s = e["s"] if s_on else np.zeros_like(e["theta"])
    th_u, th_x = e["theta"], e["theta"] + s
    pk_x = np.maximum(e["peak"], th_x)
    ex = dict(e, peak=pk_x)
    a, d = e["a"], e["delta"]

    def trio(tt, sav=1.0):
        fl_u = floor_of(e, neff0, c)
        thx = e["theta"] + s * sav
        exx = dict(e, peak=np.maximum(e["peak"], thx))
        fl_x = floor_of(exx, neff1, c)
        return prob(decay_floor(thx, fl_x, tt, hT), a, d) - prob(decay_floor(th_u, fl_u, tt, hT), a, d)

    out = {"TRIO": trio(t)}
    th0 = e["theta0"]
    r1 = lambda th: np.where(th > th0, th0 + (th - th0) * (1 + t / hT) ** -1.0, th)
    out["R1"] = prob(r1(th_x), a, d) - prob(r1(th_u), a, d)
    S = np.maximum(0, e["peak"] - th0)
    sav = 1 + sav_k * S / e["L"]
    out["R2"] = trio(t, sav=np.where(e["theta"] < e["peak"], sav, 1.0))
    out["R3"] = trio(rho * t)
    fl_c = np.maximum(th0, 0.5 * e["peak"])
    fl_cx = np.maximum(th0, 0.5 * pk_x)
    out["CURRENT"] = prob(decay_floor(th_x, fl_cx, t, e["half"] * 0.85), a, d) - \
        prob(decay_floor(th_u, fl_c, t, e["half"] * 0.85), a, d)
    out["_p_unexposed"] = prob(decay_floor(th_u, floor_of(e, neff0, c), t, hT), a, d)
    # design note's episode contrast (report-only): an added failed-with-answer day vs none, clocks from the event
    out["_episode_TRIO"] = out["TRIO"]
    out["_episode_CURRENT"] = prob(decay_floor(th_u, fl_c, t, e["half"] * 0.85), a, d) - \
        prob(decay_floor(th_u, fl_c, t, e["half"]), a, d)
    return out


def sampling_se(lid, p_u, delta, corpus, t, rng):
    """SE of the flagged-group mean at the corpus's learners and events per learner, for each pi (reference group
    infinite). Learners sampled with replacement from the harvested learners, their events from their own pool."""
    order = np.argsort(lid, kind="stable")
    lid_s, pu_s, d_s = lid[order], p_u[order], delta[order]
    uniq, start, cnt = np.unique(lid_s, return_index=True, return_counts=True)
    nL = CORPORA[corpus]["learners"][t]
    m = CORPORA[corpus]["events7"] * nL / CORPORA[corpus]["learners"][7] / nL
    means = {pi: [] for pi in PIS}
    for _ in range(REPS):
        L_ = rng.integers(0, len(uniq), nL)
        m_l = np.floor(m).astype(int) + (rng.random(nL) < m - np.floor(m))
        m_l = np.maximum(m_l, 1)
        rep = np.repeat(np.arange(nL), m_l)
        idx = start[L_][rep] + (rng.random(len(rep)) * cnt[L_][rep]).astype(int)
        u = rng.random(len(idx))
        for pi in PIS:
            p = pu_s[idx] + pi * d_s[idx]
            means[pi].append(float((u < p).mean()))
    return {pi: float(np.std(v, ddof=1)) for pi, v in means.items()}


def analyse(out: str, files):
    parts = [dict(np.load(f)) for f in files]
    e = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    e = {k: v for k, v in e.items()}
    lid = e["seed"] * 100000 + e["i"]
    models = ("TRIO", "R1", "R2", "R3")
    pairs = [(a, b) for j, a in enumerate(models) for b in models[j + 1:]]
    rng = np.random.default_rng([2026, 1104, 106])
    res = {"events": int(len(lid)), "learners": int(len(np.unique(lid))), "seeds": sorted({int(s) for s in e["seed"]}),
           "state_summary": {"t_over_hT_median": {}, "p_unexposed_mean": {},
                             "neff_table4_quartiles": [float(x) for x in np.percentile(e["neff_table4"], [25, 50, 75])],
                             "hT_quartiles_days": [float(x) for x in np.percentile(
                                 np.minimum(HALF_MAX, e["half"] / 0.85 ** e["shrinks"]), [25, 50, 75])],
                             "share_exposure_gap_weight_gt1": float((e["gap"] > 0).mean())},
           "primary": {}, "sensitivity": {}, "verdict": {}}
    for t in GAPS:
        pr = predictions(e, t)
        res["state_summary"]["t_over_hT_median"][t] = float(np.median(t / np.minimum(HALF_MAX, e["half"] / 0.85 ** e["shrinks"])))
        res["state_summary"]["p_unexposed_mean"][t] = float(pr["_p_unexposed"].mean())
        delta = {m: float(pr[m].mean()) for m in models + ("CURRENT",)}
        cell = {"delta_mean": delta, "episode_contrast_report_only": {
            "TRIO": float(pr["_episode_TRIO"].mean()), "CURRENT": float(pr["_episode_CURRENT"].mean())}, "corpora": {}}
        for corpus in CORPORA:
            se = sampling_se(lid, pr["_p_unexposed"], pr["TRIO"], corpus, t, rng)
            zs = {}
            for pi in PIS:
                zs[pi] = {f"{a}-{b}": pi * abs(delta[a] - delta[b]) / se[pi] for a, b in pairs}
                zs[pi]["CURRENT-TRIO (report)"] = pi * abs(delta["CURRENT"] - delta["TRIO"]) / se[pi]
            readable = all(z > Z_BAR for k, z in zs[0.77].items() if "report" not in k)
            cell["corpora"][corpus] = {"se": {str(pi): se[pi] for pi in PIS},
                                       "z": {str(pi): zs[pi] for pi in PIS},
                                       "min_pair_z_at_.77": min(z for k, z in zs[0.77].items() if "report" not in k),
                                       "readable_at_.77": readable,
                                       "min_detectable_model_difference_at_.77": Z_BAR * se[0.77] / 0.77,
                                       "learners": CORPORA[corpus]["learners"][t]}
        res["primary"][t] = cell
        sens = {}
        for name, kw in {"nine_cell_constants": dict(const="nine_cell"), "study_gain_s": dict(s_on=True),
                         "R3_rho_1.5": dict(rho=1.5), "study_gain_s_R2_savk_5": dict(s_on=True, sav_k=5.0)}.items():
            ps = predictions(e, t, **kw)
            sens[name] = {m: float(ps[m].mean()) for m in models + ("CURRENT",)}
        res["sensitivity"][t] = sens
    for corpus in CORPORA:
        ok = any(res["primary"][t]["corpora"][corpus]["readable_at_.77"] for t in GAPS)
        res["verdict"][corpus] = "P3 READABLE" if ok else "P3 NOT READABLE"
    res["verdict"]["overall"] = "P3 READABLE" if any(v == "P3 READABLE" for k, v in res["verdict"].items()
                                                     if k != "overall") else "P3 NOT READABLE"
    Path(out).write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps(res["verdict"]))


if __name__ == "__main__":
    if sys.argv[1] == "harvest":
        harvest(int(sys.argv[2]), sys.argv[3])
    else:
        analyse(sys.argv[2], sys.argv[3:])
