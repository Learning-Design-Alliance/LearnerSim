"""The model's code without a switch, for the identity tests of switches older than this repository.

An identity test compares a switch at its off setting with the code before it. For a switch added after 1.0.0 that code
is in git; for one added before (this repository's first commit already has it) it is not. Here it is made: the switch's
own steps are undone in the module's text and the result is loaded as another module. Each entry of UNDO is (text with the switch, text
without it, how often it occurs); a count that does not hold stops the test, so a later edit to a step must be made here
too. LEFT names the switch's constants and the functions only it calls: after the undoing no other code may read them.

When these lists were written (22 Dec 2026) they were checked against the history before 1.0.0. The three world.py lists,
applied to the commit that added their switch, give the code of the commit before it (the same syntax tree outside LEFT);
e3_core.py's two, applied to the file as it stands, give step, static_items and cells as they were before the switches.
"""
import ast
import importlib.util
import sys
from pathlib import Path

MODEL = Path(__file__).resolve().parent.parent / "model"

UNDO = {
    "effort": ("world.py", (
        ("state=rng.normal(scale=state_sd(), size=n), engage=rng.normal(scale=ENGAGE_SD * ENG_EPISODE, size=n),",
         "state=rng.normal(scale=STATE_SD, size=n), engage=rng.normal(scale=ENGAGE_SD, size=n),", 1),
        ("w.rng.normal(scale=state_sd(), size=n)", "w.rng.normal(scale=STATE_SD, size=n)", 1),
        ("(1 / (STATE_HL_SHORT or EFF_HALF))", "(1 / (STATE_HL_SHORT or 10))", 1),
        ("w.rng.normal(scale=ENGAGE_SD * ENG_EPISODE, size=n)", "w.rng.normal(scale=ENGAGE_SD, size=n)", 1),
        ("    _check_effort_state()\n", "", 1),
        ("\n_check_effort_state()\n", "\n", 1),
    ), ("EFF_HALF", "ENG_EPISODE", "_check_effort_state", "state_sd")),
    "r422": ("world.py", (
        ("""    if not 0 <= START_RHO <= 1:
        raise ValueError(f"START_RHO must be in [0, 1], got {START_RHO}")
    if not LESSON_PREP >= 0:
        raise ValueError(f"LESSON_PREP must be >= 0 (0: no L scaling), got {LESSON_PREP}")
    if START_RHO != 1:  # row 422: stream [seed, 4111] is drawn only off the default
        lk = np.log(k_tilde)
        u = lk.mean(0) + lk.std(0) * np.random.default_rng([seed, 4111]).standard_normal((n, K))
        theta = START_SCALE * np.exp(START_RHO * lk + np.sqrt(1 - START_RHO ** 2) * u) * np.exp(START_H * h[:, None])
    else:
        theta = START_SCALE * k_tilde * np.exp(START_H * h[:, None])
""", "    theta = START_SCALE * k_tilde * np.exp(START_H * h[:, None])\n", 1),
        ("""    if LESSON_PREP != 1:  # row 422
        prep = prep ** LESSON_PREP
""", "", 2),
    ), ("START_RHO", "LESSON_PREP")),
    "v1": ("world.py", (
        ("""        if COND_LEVEL or CARRY_KAPPA:  # D0036
            return 0.8 * _cond_eff(self) + (3.0 + 0.8 * self.b + CAP_GROWTH * (self.day + 360 * self.cycle) / 180)
""", "", 1),
        ("""    w.cond = w.cond_hist = float(COND_LEVEL)  # D0036: read only when COND_LEVEL or CARRY_KAPPA
    if ABSENT_DAYS:  # D0037
        init_absence(w, seed)
""", "", 1),
        ("""    if COND_LEVEL or CARRY_KAPPA:  # D0036
        r = r * np.exp(RATE_B * _cond_eff(w))
""", "", 1),
        ("""    if ABSENT_DAYS:  # D0037: every draw made; the absent are left out and given the lesson on their next present day
        away = absent_today(w)
        if away.any():
            for i in np.flatnonzero(away):
                w.makeup[i].append(tuple(ks))
<MNEMONIC>            return _lesson_present(w, np.flatnonzero(~away), ks, A, gain, hybrid, mu)
""", "", 1),
        ("""    if CARRY_KAPPA:  # D0036: the slow record of learning conditions
        w.cond_hist += (w.cond - w.cond_hist) / CARRY_TAU
    away = None
    if ABSENT_DAYS:  # D0037: the present learners' missed lessons first, grouped by components
        away = absent_today(w)
        due = {}
        for i in np.flatnonzero(~away):
            for ks in w.makeup[i]:
                due.setdefault(ks, []).append(i)
            w.makeup[i] = []
        for ks, idx in due.items():
            lessons(w, np.array(idx), list(ks))
""", "", 1),
        ("""        if away is not None:  # D0037: drawn, then every assigned item skipped and not counted
            skip = np.where(away, base, skip)
            w.assigned[:, d] += np.where(away, 0, base)
            w.skipped[:, d] += np.where(away, 0, skip)
        else:
            w.assigned[:, d] += base
            w.skipped[:, d] += skip
""", """        w.assigned[:, d] += base
        w.skipped[:, d] += skip
""", 1),
        ("""        if away is not None:  # D0037
            optional = np.where(away, 0, optional)
""", "", 1),
    ), ("COND_LEVEL", "CARRY_KAPPA", "CARRY_TAU", "ABSENT_DAYS", "_cond_eff", "init_absence", "absent_today",
        "_lesson_present")),
    "grading": ("e3_core.py", (
        ("""    if GRADE_EPS0 or GRADE_EPS1 or GRADE_VAR or GRADE_FLOOR or GRADE_CEIL != 1.0:
        return _step_graded(ai, bi, ci, di, Sm, v, y, adf)
""", "", 1),
    ), ("GRADE_EPS0", "GRADE_EPS1", "GRADE_VAR", "GRADE_FLOOR", "GRADE_CEIL", "set_grading", "_step_graded",
        "set_grading_lik")),  # set_grading_lik refuses both weights at once
    "grading_lik": ("e3_core.py", (
        ("""    if GRADE_LIK != "off":
        return _static_items_lik(at, c, d, group, I, rounds=rounds, log=log)
""", "", 1),
        ("""    if GRADE_LIK != "off":
        return _cells_lik(at, th, a, b, c, d, K, beta)
""", "", 1),
        ("""    if GRADE_LIK != "off":
        return _step_lik(ai, bi, ci, di, Sm, v, y)
""", "", 1),
    ), ("GRADE_LIK", "GRADE_LIK_PAR", "set_grading_lik", "lik_score_info", "_expected_info", "_ab_objective_lik",
        "_fit_ab_once_lik", "_static_items_lik", "_cells_lik", "_expect_u", "grade_lik", "_step_lik", "set_grading")),
}
UNDO["grading_lik_obs"] = ("grading.py", (
    ("""    if scheme == "scalar":   # row 427: a continuous score, no cut; the grader's SD stated or from an ICC
        sG = GRADER_SD if GRADER_SD > 0 else scalar_grader_sd(qa, GRADER_BIAS * sa)
        obs = qa + GRADER_BIAS * sa + (sG * rng.standard_normal(len(q)) if sG > 0 else 0.0)
        x = np.clip(obs, 0.0, 1.0)
        return x, {"scheme": scheme, "sd_assess": sA, "sd_grader": sG, "quant_var": 0.0, "true": q,
                   "assessed": qa, "level": None, "wrong_mean": float(x[~y].mean()) if (~y).any() else WRONG_Q,
                   "right_mean": float(x[y].mean()) if y.any() else 1.0}
""", "", 1),
    ("""    if GRADE_MODEL == "irt":   # row 427: graded from the state margin; needs eta (the world's log does not carry it)
        if eta is None:
            raise ValueError("GRADE_MODEL irt needs eta, the answer's state margin")
        x, info = respond(eta, rng)
    else:
        x, info = grade(log["correct"], rng, eta)
""", """    x, info = grade(log["correct"], rng, eta)
""", 1),
), ("respond", "scalar_grader_sd"))
MN = """            if MNEMONIC:  # the present only; the absent are rescued, if at all, at their makeup lesson
                _mn_rescue(w, np.flatnonzero(~away), ks, A[~away], encoded[~away])
"""  # a later switch's step inside the v1 one (1.0.0 has none)


def reads(tree):
    """{name: the top-level statements that read it}."""
    out = {}
    for st in tree.body:
        who = getattr(st, "name", None)
        for x in ast.walk(st):
            if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load):
                out.setdefault(x.id, set()).add(who)
    return out


def undo(src, switch):
    """src with the switch's steps undone; stops if a step has moved or a use is left."""
    _, edits, left = UNDO[switch]
    for old, new, times in edits:
        old = old.replace("<MNEMONIC>", MN if "def _mn_rescue(" in src else "")
        n = src.count(old)
        assert n == times, f"{switch}: expected this step {times} time(s), found {n}:\n{old}"
        src = src.replace(old, new)
    use = reads(ast.parse(src))
    for name in left:
        assert use.get(name, set()) <= set(left), f"{switch}: {name} is still read by {use[name] - set(left)}"
    return src


def load(name, src):
    """src as the module `name`, executed from model/ (it reads its neighbours)."""
    tmp = MODEL / f"_{name}_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location(name, tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules[name] = m  # dataclasses resolve their annotations through sys.modules
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def without(switch):
    """The current module without the switch."""
    return load(f"{UNDO[switch][0][:-3]}_without_{switch}", undo((MODEL / UNDO[switch][0]).read_text(), switch))
