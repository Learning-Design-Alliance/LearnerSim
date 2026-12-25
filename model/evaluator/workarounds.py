"""
Evaluator-side workarounds for four world.py defects the evaluator found (HOLES.md, CODE DEFECT; levers.yaml
`code_findings`). world.py is pinned by flight 2 and is not edited: each workaround is a function of this file (or, for
hints, an install-style wrapper set on the world module in the job's own process). Every one is labelled in the hole log
"worked around in evaluator, fix belongs in world.py (main session)": the fix in world.py would make it unnecessary.

(a) help-ok-conflation. attempt(help_ok=False) is world.py's only per-call way to turn hints off, and the same flag gates
    rapid guessing, gaming/careless/harvest/protest and attribution (and so quitting). install_hints_switch(W) wraps
    W.attempt with a `hints` argument: hints=False sets HELP_PROP to 0 for that call only and leaves help_ok True, so
    no learner asks anyone for help (hints and peer asks both flow through the ask) while rapid guessing, goal-driven
    behaviours and attribution run as usual. hints=True (the default) calls attempt unchanged, so school_day, which
    calls attempt by its global name, is bit-identical. Not draw-aligned with hints on: the peer-choice draws are made
    only for learners who ask.
(b) test-score-ignores-item-table. W.test_score draws a fresh difficulty table for every check (component offset .3 SD
    plus item .6 SD), never the world's delta_item, so check difficulty cannot be set and practice and check items come
    from different tables. test_score_items() is test_score's fixed-form path with one change: each check item is one of
    the component's own ITEMS_PER_COMP items (drawn from the form's stream) and takes the world's difficulty for it
    (delta_item, and item_a under OBS_2PL), plus an optional offset. Everything after the difficulty is _score(),
    a copy of test_score's remaining body, tested bit-identical against W.test_score (test_workarounds.py). Check
    items may be items a learner practised: test_score has no item-memory term, so practice on an item does not help
    on it at a check (as before).
(c) restudy-split. W.restudy trains the component and familiarity but not item stability. restudy() also restudies one
    practice item per learner (short_item, as practice draws it): update_stability(study=True) and last_seen.
    APPROXIMATION, flagged in levers.yaml: which item is restudied, and that one restudy touches one item, are this
    harness's choices (p9_testing's pairing), not a world rule.
(d) case-lesson-half-life / lesson-path-split. case_lesson (the harness lesson) skips lesson attachment and leaves the
    half-life at its build value; lessons() (the curriculum's) encodes from anchors, gives G_UNANCHORED of the gain to
    an unencoded lesson, grows hybrid misconceptions and sets the half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)).
    The evaluator now uses ONE path, the curriculum's: lesson() is lessons()'s body targeted at given learners and
    components (world.py has no targeted form), tested bit-identical against W.lessons on the curriculum's own lesson
    day. LESSON_PATH records the choice in every run record and aggregate.
"""
from __future__ import annotations

import numpy as np

LESSON_PATH = ("curriculum: lessons()'s attachment path targeted at the design's components (evaluator/workarounds.py "
               "lesson); case_lesson is not used")
HARNESS = {
    "version": "v1 (12 Nov 2026)",
    "lesson_path": LESSON_PATH,
    "check": "workarounds.test_score_items: test_score's fixed form, item difficulties from the world's item table",
    "restudy": "workarounds.restudy: W.restudy plus one practice item's study stability (approximation)",
    "hints_off": "workarounds.install_hints_switch: HELP_PROP 0 per call, help_ok stays True",
}
WORKED_AROUND = "worked around in evaluator, fix belongs in world.py (main session)"


# ------------------------------------------------------------------------------------------------ (a) hints
def install_hints_switch(W):
    """Wrap W.attempt with a `hints` keyword (default True: unchanged). Idempotent."""
    if getattr(W.attempt, "_hints_switch", False):
        return W
    _attempt = W.attempt

    def attempt(w, *a, hints=True, **k):
        if hints:
            return _attempt(w, *a, **k)
        assert k.get("help_ok", True), "hints=False keeps help_ok True; pass one or the other"
        prop = W.HELP_PROP
        W.HELP_PROP = 0.0
        try:
            return _attempt(w, *a, **k)
        finally:
            W.HELP_PROP = prop
    attempt._hints_switch = True
    attempt._inner = _attempt
    attempt.__doc__ = _attempt.__doc__
    W.attempt = attempt
    return W


# ------------------------------------------------------------------------------------------------ (b) checks
R30_CHECK_MEM = False  # row 30 candidate S1 (off = HEAD)


def test_score_items(W, w, d, comps, n_items=40, form=9101, fmt="cr", options=4, offset=0.0, select=True, raw=False, counts=True,
                     stems=None):
    """A fixed-form check whose items are the components' own items, at the world's difficulties (+ offset)."""
    pool = np.asarray(comps)
    n = W.N_LEARNERS
    f = np.random.default_rng(form)
    k1 = pool[f.integers(0, len(pool), size=n_items)]
    item = k1 * W.ITEMS_PER_COMP + f.integers(0, W.ITEMS_PER_COMP, size=n_items)
    k = np.broadcast_to(k1, (n, n_items))
    delta = np.broadcast_to(w.delta_item[item] + offset, (n, n_items))
    a_it = np.broadcast_to(w.item_a[item], (n, n_items)) if W.OBS_2PL else None
    if R30_CHECK_MEM:  # row 30 candidate S1: the check reads item memory as attempt() does (eta + mem)
        cal = W.calendar(w.day)
        lag = W.item_lag(w, slice(None), item, cal)  # row 401: the world's accessors
        R = W.retrievability(w.stab[:, item], W.item_age(w, slice(None), item, cal))
        delta = delta - (W.MEM_FAST * np.exp(-lag / W.MEM_FAST_DAYS) + W.MEM_DUR * R)
        if W.WD_SHORT:  # row 401: the short item trace
            delta = delta - W.item_short(w, slice(None), item, cal)
    return _score(W, w, d, k, delta, a_it, form, fmt, 0.0, select, raw, options, pool, counts, stems)


def _score(W, w, d, k, delta, a_it, form, fmt, dist, select, raw, options, pool, counts=True, stems=None):
    """world.py test_score after its difficulty draw, copied unchanged (test_workarounds checks bit-identity)."""
    n, n_items = k.shape
    K = W.K
    th = np.take_along_axis(w.theta, k, 1)
    mot = W.V8E2_BV * w.value[:, d] / w.value[:, d].std() if W.V8E2 else 0.5 * w.value[:, d]
    if W.V8F:
        mot = W.V8F_BV * w.value[:, d] / w.value[:, d].std() + W.V8F_BI * w.f_m
    tau = (mot[:, None] if W.V8E4 else (mot + 0.4 * w.pi + w.incentive[w.cls])[:, None]) + w.rng.normal(scale=0.6, size=(n, n_items))
    if "A" in W.RIVAL:
        tau = tau + (w.state + w.engage + w.rng.normal(scale=W.TEST_SD, size=n))[:, None]
    if W.LOW_STAKES and not counts:
        tau = tau - W.low_stakes_effort(w)[:, None]
    if W.STAMINA:
        pos = np.arange(n_items, dtype=float)
        tau = tau - W.STAMINA * ((pos - pos.mean()) / 10.0)[None, :]
    if "B" in W.RIVAL and dist == 0.0:
        dist = W.TEST_DIST
    span = np.take_along_axis(w.span, k, 1)
    noise = w.rng.normal(scale=W.IDIO_SD, size=(n, n_items))
    if W.RESP_PERSIST:
        g = np.random.default_rng((form + 99991) if form is not None else None) if form is not None else w.resp_rng
        noise = g.normal(scale=W.resp_sd(), size=(n, n_items))
    core = W.ability(th) - delta
    if W.OBS_2PL:
        core = a_it * core
    eta = core + W.ZETA * tau + noise
    if W.BLOCK_SLOPE and W.BLOCK_SLOPE_SD:
        eta = eta + W.block_slope_eta(w, d, n_items)
    if W.STEM_DEP and stems is not None:
        eta = eta + W.stem_eta(w, d, stems, n_items, form)
    if W.IL_D2:  # world.py test_score's IL_D2 term
        eta = eta + W.d2_eta_grid(w, k)
    if W.OCC_SD:
        eta = eta + W.OCC_SD * np.random.default_rng([int(w.seed), 9971, int(W.calendar(w.day)), int(d)]).standard_normal(n)[:, None]
    if W.V8E4:
        eta = eta + W.V8E4_ES * (w.beta[:, d] / w.beta[:, d].std())[:, None]
    Lk = np.take_along_axis(w.limit(), k, 1)
    if getattr(W, "KNOWN_REF", 0):  # world.py test_score's KNOWN_REF line: the known state reads the reference
        Lk = np.take_along_axis(W.known_ref(w, w.limit()), k, 1)
    q = W.respond(W.logistic_resp(eta), W.known(th / Lk)) / (1 + np.exp(-(W.NOTICE_K * (span - dist) + W.NOTICE_0)))
    lure = (np.random.default_rng(form) if form is not None else w.rng).random(n_items)
    p = W.RSP.observed(q, fmt == "mc", W.FAM_REC, np.take_along_axis(w.fam, k, 1), (1 - lure), options=options)
    p = np.where(tau < -1.8, W.RSP.floor(fmt == "mc", options) if W.FIX_GUESS_FLOOR else W.RSP.CHANCE_MC, p)
    if select:
        in_pool = np.zeros(K + 1, bool)
        in_pool[pool] = True
        pos = k % W.PER_DOMAIN
        kl = np.maximum(k - 1, 0)
        if W.R231:  # row 231 rival (diag/row230_il_b5_decomp.py): the item's own component's learned choice
            ch_k = 1 / (1 + np.exp(np.take_along_axis(w.r231_choice, k, 1) - W.R231_C0))
            p_l = np.where((pos > 0) & in_pool[kl], w.sim[kl] * ch_k, 0.0)
            p_r = np.where((pos < W.PER_DOMAIN - 1) & in_pool[np.minimum(k + 1, K)], w.sim[k] * ch_k, 0.0)
        elif W.IL_D1:  # world.py test_score's IL_D1 branch
            p_l = np.where((pos > 0) & in_pool[kl],
                           w.sim[kl] / (1 + np.exp(np.take_along_axis(w.discrim, kl, 1) - W.D1_C0)), 0.0)
            p_r = np.where((pos < W.PER_DOMAIN - 1) & in_pool[np.minimum(k + 1, K)],
                           w.sim[k] / (1 + np.exp(np.take_along_axis(w.discrim, k, 1) - W.D1_C0)), 0.0)
        else:
            p_l = np.where((pos > 0) & in_pool[kl], w.sim[kl] / (1 + np.exp(np.take_along_axis(w.discrim, kl, 1))), 0.0)
            p_r = np.where((pos < W.PER_DOMAIN - 1) & in_pool[np.minimum(k + 1, K)],
                           w.sim[k] / (1 + np.exp(np.take_along_axis(w.discrim, k, 1))), 0.0)
        confused = w.rng.random((n, n_items)) < 1 - (1 - p_l) * (1 - p_r)
        if getattr(W, "ABL_CONFUSE", 0):  # world.py test_score's ablation: no confusion (the draw above is still made)
            confused = np.zeros_like(confused)
        p = np.where(confused, W.RSP.floor(fmt == "mc", options), p)
    y = w.rng.random((n, n_items)) < p
    return (y, k) if raw else y.mean(1)


def test_score_form_reference(W, w, d, comps, n_items=40, form=9101, fmt="cr", options=4, counts=True, stems=None):
    """test_score's own fixed-form difficulty draw fed through _score: must equal W.test_score (the copy's test)."""
    pool = np.asarray(comps)
    n = W.N_LEARNERS
    f = np.random.default_rng(form)
    k1 = pool[f.integers(0, len(pool), size=n_items)]
    k = np.broadcast_to(k1, (n, n_items))
    delta = np.broadcast_to(f.normal(scale=W.OBS_COMP_SD if W.OBS_2PL else 0.3, size=W.K)[k1]
                            + f.normal(scale=W.obs_item_sd(), size=n_items), (n, n_items))
    a_it = None
    if W.OBS_2PL:
        a_it = np.broadcast_to(np.exp(W.obs_loga_sd(fmt == "mc") * np.random.default_rng([form, 2203]).standard_normal(n_items)),
                               (n, n_items))
    return _score(W, w, d, k, delta, a_it, form, fmt, 0.0, True, False, options, pool, counts, stems)


# ------------------------------------------------------------------------------------------------ (c) restudy
def restudy(W, w, idx, k, scale=None):
    """W.restudy on component k, plus study stability on one practice item per learner (APPROXIMATION)."""
    idx = np.asarray(idx)
    if scale is None:
        W.restudy(w, idx, k)
    else:
        W.restudy(w, idx, k, scale=scale)
    cal = W.calendar(w.day)
    item = W.short_item(w, np.full(len(idx), k))
    W.update_stability(w, idx, item, None, np.zeros(len(idx)), cal, study=True)
    W.stamp_seen(w, idx, item, cal)  # row 401
    return item


# ------------------------------------------------------------------------------------------------ (d) lesson
def _lesson_direct(W, w, idx, ks):
    """world.py lessons() body for learners idx and components ks (the curriculum's attachment path)."""
    idx = np.asarray(idx)
    ks = list(ks)
    L = w.limit()
    prep = (L[:, ks] / L[:, ks].mean(0))[idx]
    A = W.anchor_strength(w, ks, L)[idx]
    encoded = w.rng.random(A.shape) < W.ENC_FLOOR + (1 - W.ENC_FLOOR) / (1 + np.exp(-W.ENC_K * (A - W.ENC_MID)))
    th, Li = w.theta[np.ix_(idx, ks)], L[np.ix_(idx, ks)]
    if W.CURRIC_LESSON:
        gain = W.G_LESSON * W.rate(w).mean() * np.maximum(0, 1 - th / L[:, ks].mean(0))
    else:
        gain = W.G_LESSON * W.rate(w)[idx][:, None] * prep * np.maximum(0, 1 - th / Li)
    gain = np.where(encoded, gain, W.G_UNANCHORED * gain)
    mu = np.column_stack([W.mis_get(w, idx, k, 0) for k in ks])
    hybrid = (mu > A) & (w.rng.random(A.shape) < 1 / (1 + np.exp(-6 * (mu - A))))
    for c, k in enumerate(ks):
        h = idx[hybrid[:, c]]
        W.mis_set(w, h, k, 0, mu[hybrid[:, c], c] + W.MIS_GROW * (1 - mu[hybrid[:, c], c]))
    ix = np.ix_(idx, ks)
    w.theta[ix] += np.where(hybrid, 0.5 * gain, gain)
    had = W.earned_half(w, ix) if hasattr(W, "earned_half") else None
    w.half[ix] = W.KC_HALF * np.exp(W.BETA_LAMBDA * (A - W.ENC_MID))
    if had is not None:
        w.half[ix] = np.maximum(w.half[ix], had)
    w.last_prac[ix] = W.calendar(w.day)
    w.fam[ix] += W.FAM_LESSON * (1 - w.fam[ix])
    w.fam_peak[ix] = np.maximum(w.fam_peak[ix], w.fam[ix])
    w.span[ix] += W.SPAN_CASE * (1 - w.span[ix])


def lesson(W, w, idx, ks):
    """The curriculum's lesson on components ks for learners idx, with world.py's XFER and MEM_SAV/MEM_INTF wrappers."""
    th0, pk0 = w.theta.copy(), w.peak.copy()
    _lesson_direct(W, w, idx, ks)
    if W.XFER:
        W._xfer(w, th0)
    if W.MEM_SAV or W.MEM_INTF:
        W._mem_gain(w, th0, pk0)
    if getattr(W, 'R56_POT', 0):  # diag/vbc_55_57.py row 56: a failed attempt today potentiates this lesson
        W._r56_apply(w, th0)
    if getattr(W, 'G9', 0):  # diag/g9_memory.py: the lesson's gains enter the level below the component
        W._g9_study(w, th0)
