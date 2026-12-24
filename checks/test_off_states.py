"""Eight mechanisms switched off, each compared with the code that does not have the mechanism's term: a whole run, byte for byte.

For each mechanism the same short world is run twice. Once on world.py as it is, with the mechanism's off state set. Once on a copy of
world.py from which the mechanism's term has been cut by editing the source, at the defaults; each edit must match the source exactly
once. The two runs are compared in every array of the world, every random stream's position, every log column and every score read at
the end. A cut removes the term: no cut sets the off constant another way.

The run: 40 learners built from seed 0, every second one made fluent in everything (so that friends can explain); 11 school days (the
lesson of day 0 and two weekly updates); then a sitting: a test, a multiple-choice test on a fixed form, both probes on a
multiple-choice trap question, two rich tasks, and a lesson given to ten learners. Option elimination and discrimination take 50 days:
no trap question is practised and no question hides its component before the second component is taught on day 45.

EQUAL     the off state is the code without the term:
          cognitive-load          GAMMA_R 0, GAMMA_L 0              the overload terms of the answer's logit, the gain and the rich task
          option-elimination      USE_ELIM 0 (no_elimination)       the elimination draw and the landing, in attempt and answer_kind
          attribution-persistence clean_switches no_attribution     what a cause does (self-concept, PAV, helplessness, value, Q_AB)
KEEPS     the off state is the code without the term only when the cut leaves in what is listed. Each line is shown twice: the run
          equals the cut that leaves it in, and differs from the cut that takes it out as well.
          lesson-attachment       clean_switches no_lesson_attachment   the encoding draw is still made (its result is not read)
          goals-behaviour         clean_switches no_goals               friends explain at EXPLAIN_RATE, on a draw from a stream the
                                                                        code as shipped never opens; engagement keeps the cohort's
                                                                        mean goal
          belonging-identity      clean_switches no_belonging           identity is held at its cohort mean from the build on (effort
                                                                        and the class-climate pull still read it); engagement keeps
                                                                        the cohort's mean belonging
          peer-help-networks      clean_switches no_peers               the draw for asking a friend is still made
          discrimination          clean_switches no_confusion (new:     the confusion draw is still made; discrimination is still
                                  ABL_CONFUSE 1)                        kept, and is the only array that differs without it
ALSO      lesson-attachment with LESSON_PREP 0 as well (the registry's null: prep 1) equals the cut with prep taken out too.
          discrimination: SIM_MAX 0 (no_discrimination) is not the code without confusion, and sets every dissimilarity read by
          sequential attention to 1; ABL_CONFUSE leaves them as drawn. At ABL_CONFUSE 0 the run is that of the code before the switch.
REACHED   the run executes every cut line at the defaults but the ones listed in NOT_REACHED, which are not tested. Executed is all
          that is shown: no cut line is shown, one by one, to change the run.
FAULTS    the comparison fails when one constant of an off state is left on, and when one place in the code goes round the switch.

What the cuts leave, in both runs: the cause of each outcome is still drawn and counted (attribution); elements are still counted and
response times read the count (cognitive-load); friendships are still made (peers); anchor strength still gates the wrong-idea rule
(lesson-attachment). Not covered: rival forms that are off by default (AE_PAP, EXPLAIN_PROB, SKIP_FORM 2, COPY, FRAG, MNEMONIC,
ABSENT_DAYS, R231, IL_D1 0), the harness in patterns.py, longer runs, other seeds and cohort sizes, and whether learners work this way.

    python3 checks/test_off_states.py
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = ""
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from checks import source_variant  # noqa: E402  (model/checks.py)

SRC = (MODEL / "world.py").read_text()
N, DAYS, LONG = 40, 11, 50  # LONG: past day 45, when a second component is taught and questions stop naming their component
# the off constants' defaults, and the switches that decide which lines a run reaches
SETTINGS = dict(GAMMA_R=.7, GAMMA_L=.6, USE_ELIM=1, ENC_FLOOR=.3, BETA_LAMBDA=1.0, LESSON_PREP=1.0, GOAL_SCALE=.3, GOAL_SCALE_GB=1.0,
                EXPLAIN_GOAL_SCALE=1.0, AE_GOAL_SCALE=1.0, EXPLAIN_PROB=0, AE_SRC=0, AE_PAP=0, SKIP_FORM=1, AB_BETA=.02, AB_PAV=.05,
                HELP_TAU=.3, EFF_TAU=.15, EXT_VAL=.01, Q_AB=1.0, BEL_SKIP=.8, PROT_K=1.5, BS_TEACH=.5, BS_PEER=.3, BS_REC=.3,
                BS_STEREO=.5, ABL_BELONGING=0, ABL_GOALS=0, PEER_SHARE=.4, ABL_PEERS=0, WHO_KNOWS=0.0, RELATIONAL=True, SIM_MAX=.6,
                ABL_CONFUSE=0, IL_D1=1, IL_D2=1, D1_SIM_MAX=1.0, R101=0, R231=0, COPY=0, FRAG=0, MNEMONIC=0, ABSENT_DAYS=0,
                CURRIC_LESSON=0, GUESS_NO_RETRIEVAL=1, V8E2=1, V8E4=1, ELIM_OWN_ONLY=0, MISVAR=0, CHUNK_1104=0)


def piece(start, end):
    """The source from the one place start is found to the end of the next `end` after it."""
    assert SRC.count(start) == 1, f"{SRC.count(start)} matches: {start!r}"
    a = SRC.index(start)
    return SRC[a:SRC.index(end, a) + len(end)]


# ---- cognitive-load ----
ETA_LOAD = ("        eta = eta0 - GAMMA_R * over + ASSIST_ETA * assist", "        eta = eta0 + ASSIST_ETA * assist")
LOAD = ((ETA_LOAD),
        (" * np.exp(-GAMMA_L * overload)\n                * ~guess * gen * retrieved)", "\n                * ~guess * gen * retrieved)"),
        ("\n                            * np.exp(-GAMMA_L * overload), gain)", ", gain)"),
        ("    eta = (ability(level) - GAMMA_R * overload + ZETA * tau", "    eta = (ability(level) + ZETA * tau"))

# ---- option-elimination ----
PICK = piece("    pick = is_short & mc & w.item_trap[item] & ~(u_y < p_y)", "        miserr[pick & (support == ANSWER_AI)] = False\n")
KIND = piece("    if w.item_trap[item] and mc and USE_ELIM:", "        fired |= ~right & (w.rng.random(len(idx)) < RSP.lure_pick(fr, **lures))\n")
ELIM = ((PICK, ""), (KIND, ""))

# ---- attribution-persistence ----
CAUSE = piece("    w.beta[ab, d] -= AB_BETA\n", "        w.ext_out[ex, d] += EXT_VAL\n")
Q_AB = ("Q0 + run + Q_AB * (w.last_attr[idx] == 1) - Q_PI", "Q0 + run - Q_PI")
ATTR = ((CAUSE, ""), Q_AB)

# ---- lesson-attachment ----
ENC = "    encoded = w.rng.random(A.shape) < ENC_FLOOR + (1 - ENC_FLOOR) / (1 + np.exp(-ENC_K * (A - ENC_MID)))\n"
ENC_ALL, ENC_ONE = "    A = anchor_strength(w, ks, L)\n" + ENC, "    A = anchor_strength(w, ks, L)[idx]\n" + ENC
UNENC = "    gain = np.where(encoded, gain, G_UNANCHORED * gain)\n"
UNENC_ALL, UNENC_ONE = UNENC + "    every = np.arange(N_LEARNERS)\n", UNENC + "    mu = np.column_stack([mis_get(w, idx, k, 0) for k in ks])\n"
HALF = " = KC_HALF * np.exp(BETA_LAMBDA * (A - ENC_MID))\n"
HALF_ALL = "    w.half[:, ks]" + HALF
HALF_TAIL = "    if had is not None:\n        w.half[ix] = np.maximum(w.half[ix], had)\n    w.last_prac[ix] = calendar(w.day)\n    if WD_CLOCK:"
HALF_PRESENT, HALF_ONE = "    w.half[ix]" + HALF + HALF_TAIL + "\n", "    w.half[ix]" + HALF + HALF_TAIL + "  # row 401"
NO_DRAW = "    encoded = np.ones(A.shape, bool)\n"  # read only by the mnemonic rival, which is off
DRAW = "    w.rng.random(A.shape)\n" + NO_DRAW


def lesson(draw):
    return (*((e, e.replace(ENC, draw)) for e in (ENC_ALL, ENC_ONE)), *((e, e.replace(UNENC, "")) for e in (UNENC_ALL, UNENC_ONE)),
            *((e, e.replace(HALF, " = KC_HALF\n")) for e in (HALF_ALL, HALF_PRESENT, HALF_ONE)))


PREP = (("        gain = G_LESSON * rate(w)[:, None] * prep * np.maximum(0, 1 - w.theta[:, ks] / L[:, ks])\n",
         "        gain = G_LESSON * rate(w)[:, None] * np.maximum(0, 1 - w.theta[:, ks] / L[:, ks])\n"),
        ("        gain = G_LESSON * rate(w)[idx][:, None] * prep * np.maximum(0, 1 - th / Li)\n",
         "        gain = G_LESSON * rate(w)[idx][:, None] * np.maximum(0, 1 - th / Li)\n"))

# ---- goals-behaviour ----
GB = "GOAL_SCALE * GOAL_SCALE_GB * "
HARV = piece(" + " + GB + "(HARV_WA * g[:, WA]\n", " - HARV_MAP * g[:, MAP])")
SKIP2 = "        s = " + GB + "SKIP_PAV\n        return s * (2 * (g[:, PAV] * (1 - p) - g[:, PAP] * p) - g[:, PAV]) + SKIP_K"
GATE = piece("            if ABL_GOALS or (s_ex == 1 and not EXPLAIN_PROB):\n",
             "                explains = _explain_draw(w, best, d, ~passes & (frac_h > auto_at(ROLE_AUTO_BEHAV)), g_best, s_ex)\n")
AUTO = "~passes & (frac_h > auto_at(ROLE_AUTO_BEHAV))"
RATE = ("        p = s * (g_best[:, MAP] > 0) + (1 - s) * EXPLAIN_RATE\n", "        p = EXPLAIN_RATE\n")
NOISE = " + w.rng.normal(scale=0.5, size=N_LEARNERS)\n"
ENGAGE = piece("    if not ABL_GOALS and (AE_SRC or s_ae != 1):", "        ae_now = 0.5 * g_map + 0.5 * bel_ae" + NOISE)
GOALS_PLAIN = (
    ("\n           + " + GB + "(0.2 * g[:, MAP] + 0.1 * g[:, PAP] - 0.15 * g[:, WA] - 0.05 * g[:, PAV])", ""),
    ("CARELESS * np.exp(" + GB + "CARELESS_PAP * g[:, PAP])", "CARELESS"),
    (HARV, ""),
    (SKIP2, "        return SKIP_K"),
    ("SKIP_BASE + " + GB + "(SKIP_WA * g[:, WA] + SKIP_PAV * g[:, PAV] - SKIP_MAP * g[:, MAP])\n", "SKIP_BASE\n"),
    ("        opt_logit = " + GB + "(0.4 * g[:, MAP] - 0.4 * g[:, WA])\n", "        opt_logit = 0.0\n"))
GATE_RATE = ((GATE, f"            explains = _explain_draw(w, best, d, {AUTO}, g_best, 0.0)\n"), RATE)  # a draw at the rate, no goal read
GATE_NONE = ((GATE, f"            explains = {AUTO}\n"),)                                               # no gate: every able friend explains
ENGAGE_MEAN = ((ENGAGE, "    ae_now = 0.5 * g_map.mean() + 0.5 * bel_ae" + NOISE),)
ENGAGE_NONE = ((ENGAGE, "    ae_now = 0.5 * bel_ae" + NOISE),)

# ---- belonging-identity ----
ID_BUILD = ("    if ABL_BELONGING:  # ablation: identity at its cohort mean per domain, never updated (weekly_belonging)\n"
            "        w.ident = np.broadcast_to(w.ident.mean(0), w.ident.shape).copy()\n")
AE_BEL = ("    if ABL_BELONGING:  # ablation: no between-learner belonging term in engagement, the cohort mean kept\n"
          "        bel_ae = np.full_like(bel_ae, bel_ae.mean())\n")
BEL_PLAIN = (
    ("\n                      - BEL_SKIP * (belonging(w)[:, d] - 0.5))", ")"),
    ("PROT_BASE - PROT_K * bel_logit(w)[idx, d]", "PROT_BASE"),
    ("    target = BS_TEACH * w.tsup[:, None] + BS_PEER * peer + BS_REC * z - BS_STEREO * w.stereo * low\n"
     "    w.app_state += RHO_APP * (target - w.app_state)\n", ""),
    ("    if not ABL_BELONGING:  # ablation: identity held at its built cohort mean\n"
     "        w.ident += RHO_ID * (bel_logit(w) + ID_REC * z - w.ident)\n", ""))
ID_MEAN = ((ID_BUILD, "    w.ident = np.broadcast_to(w.ident.mean(0), w.ident.shape).copy()\n"),)
ID_NONE = ((ID_BUILD, "    w.ident = np.zeros_like(w.ident)\n"),)  # no identity: 0 for everyone
AE_MEAN = ((AE_BEL, "    bel_ae = np.full_like(bel_ae, bel_ae.mean())\n"),)
AE_NONE = ((AE_BEL, "    bel_ae = np.zeros_like(bel_ae)\n"),)

# ---- peer-help-networks ----
ASK = piece("        to_peer = ask & is_short & (w.rng.random(n) < PEER_SHARE)\n", "                    w.help_edges.append(np.column_stack([best, ai]))\n")
ASK_CUT = "        support[ask] = HINT\n        ask_to[ask] = 1\n"  # every request goes to the teacher or the system
PEER_SRC = piece("    if RELATIONAL:\n        nf = (w.friends >= 0).sum(1).astype(float)\n", "        peer = np.zeros_like(peer)\n")
PEERS_PLAIN = ((PEER_SRC, ""), ("BS_TEACH * w.tsup[:, None] + BS_PEER * peer + BS_REC * z", "BS_TEACH * w.tsup[:, None] + BS_REC * z"))
ASK_DRAW = ((ASK, "        w.rng.random(n)\n" + ASK_CUT),)
ASK_NONE = ((ASK, ASK_CUT),)

# ---- discrimination ----
CONF = piece("    if R231:  # row 231 rival: choosing is the item's own component's choice, learned (diag/row230_il_b5_decomp.py)\n",
             "    p = np.where(confused, RSP.floor(mc), p)\n")
CONF_T = piece("        if R231:  # row 231 rival (diag/row230_il_b5_decomp.py): the item's own component's learned choice\n",
               '        p = np.where(confused, RSP.floor(fmt == "mc", options), p)\n')
KEPT = ("            dl, dr = has_l & ~guess, has_r & ~guess\n            np.add.at(w.discrim, (idx[dl], kl[dl]), inc[dl])\n"
        "            np.add.at(w.discrim, (idx[dr], k_c[dr]), inc[dr])\n")
NOW = "            np.add.at(w.discrim, (idx[has_l], kl[has_l]), inc[has_l])\n            np.add.at(w.discrim, (idx[has_r], k_c[has_r]), inc[has_r])\n"
SWITCH_A = "    if ABL_CONFUSE:  # ablation: no confusion (the draw above is still made)\n        confused = np.zeros(n, bool)\n"
SWITCH_T = "        if ABL_CONFUSE:  # ablation: no confusion (the draw above is still made)\n            confused = np.zeros((n, n_items), bool)\n"
NONE_A, NONE_T = "    confused = np.zeros(n, bool)\n", "        confused = np.zeros((n, n_items), bool)\n"
CONF_DRAW = ((CONF, "    w.rng.random(n)\n" + NONE_A), (CONF_T, "        w.rng.random((n, n_items))\n" + NONE_T))
CONF_NONE = ((CONF, NONE_A), (CONF_T, NONE_T))
UNKEPT = ((KEPT, "            pass\n"), (NOW, "            pass\n"))

NO_ATTR = dict(AB_BETA=0.0, AB_PAV=0.0, HELP_TAU=0.0, EFF_TAU=0.0, EXT_VAL=0.0, Q_AB=0.0)
NO_BEL = dict(BEL_SKIP=0.0, PROT_K=0.0, BS_TEACH=0.0, BS_PEER=0.0, BS_REC=0.0, BS_STEREO=0.0, ABL_BELONGING=1)
# name: (the off state, the cut it equals, {what the off state keeps: the cut without it}, where the off state is defined[, days])
CASES = {
    "cognitive-load": (dict(GAMMA_R=0.0, GAMMA_L=0.0), LOAD, {}, None),
    "option-elimination": (dict(USE_ELIM=0), ELIM, {}, "consolidate:no_elimination", LONG),
    "attribution-persistence": (NO_ATTR, ATTR, {}, "no_attribution"),
    "lesson-attachment": (dict(ENC_FLOOR=1.0, BETA_LAMBDA=0.0), lesson(DRAW), {"the encoding draw": lesson(NO_DRAW)}, "no_lesson_attachment"),
    "goals-behaviour": (dict(GOAL_SCALE_GB=0.0), GOALS_PLAIN + GATE_RATE + ENGAGE_MEAN,
                        {"friends explain at EXPLAIN_RATE, on a draw": GOALS_PLAIN + GATE_NONE + ENGAGE_MEAN,
                         "engagement keeps the cohort's mean goal": GOALS_PLAIN + GATE_RATE + ENGAGE_NONE}, "no_goals"),
    "belonging-identity": (NO_BEL, BEL_PLAIN + ID_MEAN + AE_MEAN,
                           {"identity at its cohort mean": BEL_PLAIN + ID_NONE + AE_MEAN,
                            "engagement keeps the cohort's mean belonging": BEL_PLAIN + ID_MEAN + AE_NONE}, "no_belonging"),
    "peer-help-networks": (dict(PEER_SHARE=0.0, ABL_PEERS=1), PEERS_PLAIN + ASK_DRAW,
                           {"the draw for asking a friend": PEERS_PLAIN + ASK_NONE}, "no_peers"),
    "discrimination": (dict(ABL_CONFUSE=1), CONF_DRAW, {"the confusion draw": CONF_NONE, "discrimination is still kept": CONF_DRAW + UNKEPT},
                       "no_confusion", LONG),
}
# name: (a constant of the off state left on, one place that goes round the switch)
FAULTS = {
    "cognitive-load": ("GAMMA_L", (ETA_LOAD[0], ETA_LOAD[0].replace("GAMMA_R", "0.7"))),
    "option-elimination": (None, ("& ~fired & ~guess & bool(USE_ELIM)\n", "& ~fired & ~guess\n")),
    "attribution-persistence": ("EFF_TAU", (Q_AB[0], Q_AB[0].replace("Q_AB", "1.0"))),
    "lesson-attachment": ("BETA_LAMBDA", (UNENC_ALL, UNENC_ALL.replace("np.where(encoded, gain, G_UNANCHORED * gain)", "G_UNANCHORED * gain"))),
    "goals-behaviour": (None, ("SKIP_BASE + " + GB, "SKIP_BASE + GOAL_SCALE * ")),
    "belonging-identity": ("BS_STEREO", ("- BEL_SKIP * (belonging(w)[:, d] - 0.5))", "- 0.8 * (belonging(w)[:, d] - 0.5))")),
    "peer-help-networks": ("ABL_PEERS", ("(w.rng.random(n) < PEER_SHARE)\n", "(w.rng.random(n) < 0.4)\n")),
    "discrimination": (None, (SWITCH_T, "")),
}


def state(w):
    out = {}
    for k, v in vars(w).items():
        if isinstance(v, np.random.Generator):
            out[k] = repr(v.bit_generator.state)
        elif isinstance(v, np.ndarray):
            out[k] = v.tobytes() if v.dtype != object else repr(v)
    out.update({"log " + k: np.concatenate([np.ravel(x) for x in v]).tobytes() for k, v in w.log.items() if len(v)})
    return out


def run(M, days=DAYS):
    """School days, then the sitting. Every array, stream position, log column and score, by name."""
    M.N_LEARNERS = N
    w = M.build(0)
    for _ in range(500):  # every second learner starts fluent (.9 of the limit, which rises with the level: repeated until it holds)
        new = np.maximum(w.theta[::2], .9 * w.limit()[::2])
        if (new == w.theta[::2]).all():
            break
        w.theta[::2] = new
    else:
        raise AssertionError("the planted level did not settle")
    w.theta0, w.peak = w.theta.copy(), w.theta.copy()  # held as prior knowledge
    M.init_stores(w)
    for _ in range(days):
        M.school_day(w)
    idx = np.arange(N)
    item = int(np.flatnonzero(w.item_trap & w.item_mc)[0])  # the first multiple-choice trap question, in its own subject
    d = item // M.ITEMS_PER_COMP // M.PER_DOMAIN
    task = list(w.hyper[0][1])
    reads = [M.test_score(w, M.MATHS), M.test_score(w, M.MATHS, form=5, fmt="mc"), *M.answer_short(w, idx, d, item),
             *M.answer_kind(w, idx, d, item), M.rich_score(w, idx, task, 0), M.rich_score(w, idx, task, 1, task_class=1)]
    M.lessons(w, idx[:10], [M.comp(M.MATHS, 1)])
    out = state(w)
    out.update({f"read {i}": np.asarray(r).tobytes() for i, r in enumerate(reads)})
    return out


def differ(a, b):
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def fresh(edits=(), **const):
    M = source_variant("world", tuple(edits), "off")
    for k, v in const.items():
        assert hasattr(M, k), k
        setattr(M, k, v)
    return M


def test_settings():
    for k, v in SETTINGS.items():
        assert getattr(W, k) == v, f"{k} is now {getattr(W, k)}"


def test_named():
    """Each off state is the one the ablation of that name sets."""
    import clean_switches as CS
    import consolidate
    for name, (off, _, _, where, *_) in CASES.items():
        if where is None:
            continue
        if where.startswith("consolidate:"):
            assert consolidate.ABLATIONS[where.split(":")[1]][1] == " ".join(f"{k}={v}" for k, v in off.items()), name
        else:
            assert CS.SWITCHES[where]["mechanism"] == name and CS.SWITCHES[where]["set"] == off, name


def days_of(name):
    return (*CASES[name], DAYS)[4]


KEEP = {}


def base(days):
    """The run of the code as it is, at the defaults (made once)."""
    if days not in KEEP:
        KEEP[days] = run(fresh(), days)
    return KEEP[days]


def bare(name):
    """The run of the code without the mechanism's term (made once)."""
    if name not in KEEP:
        KEEP[name] = run(fresh(CASES[name][1]), days_of(name))
    return KEEP[name]


def test_off_states():
    for name, (off, cut, keeps, *_) in CASES.items():
        days = days_of(name)
        got = run(fresh(**off), days)
        gap = differ(got, bare(name))
        assert not gap, f"{name}: the off state is not the code without the term; they differ in {gap}"
        assert got != base(days), f"{name}: switching it off changed nothing in this run: the comparison is empty"
        print(f"  {name}: {days} days, equal to the cut" + (" that keeps what follows" if keeps else ""))
        for what, strict in keeps.items():
            gap = differ(got, run(fresh(strict), days))
            assert gap, f"{name}: the run is the same without '{what}'"
            print(f"    keeps {what}: without it {len(gap)} of {len(got)} entries differ" + (f" ({', '.join(gap)})" if len(gap) < 4 else ""))


def test_also():
    """The registry's null for lessons, and the two off states of discrimination side by side."""
    off, cut = CASES["lesson-attachment"][:2]
    both = run(fresh(cut + PREP))
    assert not differ(run(fresh(**off, LESSON_PREP=0.0)), both)
    assert differ(bare("lesson-attachment"), both), "prep changed nothing: the comparison is empty"
    before = fresh(((SWITCH_A, ""), (SWITCH_T, "")))  # the code before the switch: its two branches taken out
    assert not differ(run(before, LONG), base(LONG)), "ABL_CONFUSE 0 is not the code before the switch"
    gap = differ(run(fresh(SIM_MAX=0.0), LONG), bare("discrimination"))
    assert gap, "SIM_MAX 0 is the code without confusion"
    print(f"  discrimination: SIM_MAX 0 differs from the code without confusion in {len(gap)} entries")
    ks = np.arange(W.K)
    seen = {}
    for name, const in (("on", {}), ("ABL_CONFUSE", dict(ABL_CONFUSE=1)), ("SIM_MAX", dict(SIM_MAX=0.0))):
        M = fresh(**const)
        M.N_LEARNERS = N
        seen[name] = M.d2_dissim(M.build(0), ks)
    assert (seen["ABL_CONFUSE"] == seen["on"]).all() and (seen["on"] < 1).any()
    assert (seen["SIM_MAX"] == 1).all()


def lines(old):
    a = SRC.index(old)
    first = SRC.count("\n", 0, a) + 1
    return range(first, first + old.rstrip("\n").count("\n") + 1)


def executed(days):
    """The lines of world.py a run at the defaults executes (sys.monitoring: each line is reported once)."""
    mon, tool, hit = sys.monitoring, sys.monitoring.COVERAGE_ID, set()
    M = fresh()

    def line(code, n):
        if code.co_filename == M.__name__:
            hit.add(n)
        return mon.DISABLE
    mon.use_tool_id(tool, "off-states")
    try:
        mon.register_callback(tool, mon.events.LINE, line)
        mon.set_events(tool, mon.events.LINE)
        run(M, days)
    finally:
        mon.set_events(tool, 0)
        mon.register_callback(tool, mon.events.LINE, None)
        mon.free_tool_id(tool)
    return hit


# Lines inside a cut that the run must execute: a cut of many lines is entered by every answer, these only when the term acts.
INSIDE = {"option-elimination": ("        miserr[pick] = w.rng.random(pick.sum()) < RSP.lure_pick(np.where(frag[pick], 0.0, fr))\n",
                                 "        fired |= ~right & (w.rng.random(len(idx)) < RSP.lure_pick(fr, **lures))\n"),
          "goals-behaviour": ("                explains = ~passes & (frac_h > auto_at(ROLE_AUTO_BEHAV)) & (g_best[:, MAP] > 0)\n",),
          "peer-help-networks": ("            np.add.at(w.help_given, (best[explains | answers], d), 1)\n",),
          "discrimination": ("            np.add.at(w.discrim, (idx[dl], kl[dl]), inc[dl])\n",
                             "        p_r = np.where(has_r, w.sim[k_c] / (1 + np.exp(w.discrim[idx, k_c] - D1_C0)), 0.0)\n")}
# The cut lines no run at the defaults reaches: the copied answer's gain (COPY), skipping's second rival form (SKIP_FORM 2), the lesson
# for the present when someone is absent (ABSENT_DAYS), and discrimination's update at GUESS_NO_RETRIEVAL 0. Nothing here tests them.
# The explaining rate's line is run by the off state only (it is what the off state adds), so the default run cannot reach it.
NOT_REACHED = {"cognitive-load": ["\n                            * np.exp(-GAMMA_L * overload), gain)"], "goals-behaviour": [SKIP2, RATE[0]],
               "lesson-attachment": [HALF_PRESENT], "discrimination": [NOW]}


def test_reached():
    """Which cut lines the run executes at the defaults; those it does not are exactly the ones listed."""
    hit = {d: executed(d) for d in (DAYS, LONG)}
    for name, (_, cut, keeps, *_) in CASES.items():
        got = hit[days_of(name)]
        olds = {old for edits in (cut, *keeps.values(), *((PREP,) if name == "lesson-attachment" else ())) for old, _ in edits}
        missed = sorted(old for old in olds if not got & set(lines(old)))
        assert missed == sorted(NOT_REACHED.get(name, [])), f"{name}: not reached: {missed}"
        for old in INSIDE.get(name, ()):
            assert SRC.count(old) == 1 and got & set(lines(old)), f"{name}: the run never executes {old!r}"
        missed = [o for o in missed if o != RATE[0]]
        if missed:
            print(f"  {name}: not reached, not tested: world.py line {', '.join(str(min(lines(o))) for o in missed)}")


def test_faults():
    for name, (left, round_) in FAULTS.items():
        off, days, want = CASES[name][0], days_of(name), bare(name)
        assert round_[0] != round_[1]
        assert differ(run(fresh((round_,), **off), days), want), f"{name}: a place that goes round the switch is not caught"
        if left is not None:
            assert differ(run(fresh(**{k: v for k, v in off.items() if k != left}), days), want), f"{name}: {left} left on is not caught"
        print(f"  {name}: caught, one place round the switch" + (f"; {left} left on" if left else ""))


if __name__ == "__main__":
    test_settings()
    test_named()
    test_off_states()
    test_also()
    test_reached()
    test_faults()
    print("OFF STATES: PASS (three equal the code without the term; five equal it only with what is listed kept; every planted fault caught)")
