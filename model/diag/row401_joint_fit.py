"""
Row 401: a joint fit of candidate clock-and-sleep mechanisms to every sourced number at once (22 Nov 2026).

WHAT THIS IS. An analytic, single-logit fit of a few mechanism forms to published retention values. No simulator run,
no world.py import, no default changed. Every printed number is derived from the sources' printed means (or figure
read-offs, marked) and the formulas below. It is development work for diag/CLOCK-SLEEP-JOINT.md, not a
pre-registration, and nothing here is a criterion.

WHY. diag/CLOCK-SLEEP-MECHANISM.md (candidate B) fitted two constants to Gais 2006's two 24-hour conditions and found
that Payne 2012's "post-sleep waking loss halved" and 12-hour waking band (-7 to +4 points) could not be met at
the same time. David (22 Nov) asked for mechanisms that meet several studies at once, with real disagreements carried
as weighted rivals. So here every study enters at once, each with its covariates, and the covariates are tried before
any number is called a conflict.

THE COMMON CURRENCY. Each condition is a recall proportion at test, predicted from a REFERENCE read that the source
prints, through a labile logit term (the fact engine's fast term) that changes over a timeline of waking and sleeping
segments. L(test) = logit(p_ref) - lab(t_ref) + lab(t_test). So only CHANGES are fitted, never levels, and the level of
each study enters as its own reference. That is the same representation as world.fact_recall_p (logit R + fast), with
the fast term replaced.

THE REFERENCE MATTERS (the first covariate, found by reading Payne's methods, p. 3): Payne's "change from training"
(+0.8 wake, +6.6 sleep) is measured from the last criterion trial, which was followed by feedback, and "feedback on the
final training trial constitutes a learning event that does not manifest itself in performance until the retest
session" (Payne p. 3). Payne's own 30-minute groups (Fig. 4A, p. 6, read-off) show the size of that event: +12.2 to
+15.8 points at 30 minutes. So here Payne's reference is the 30-minute level (training + the pooled 30-minute gain for
the pair type), not the training read. waking band (-7 to +4) was built from training-relative values (Payne
+0.8, Wilhelm +1, James -1 to -7) and is therefore not a waking LOSS; see the doc.

DATA (every value with its location; "fig" = figure read-off at about +-0.3 points):
  Gais, Lucas & Born 2006, Learn Mem 13: 259-262, Table 1 p. 260 (words of 20, points = x5). Ages 17.4 and 18.1.
    10-min study sheet, immediate written test WITHOUT feedback (the reference, same items), retest. Foreign vocabulary
    (10 dissimilar nouns, 5 cognates, 5 verbs). Bed 23:00, sleep 7.4 h (logs, p. 260).
    E1 I  8am->8pm 36 h   .810 -> .705  (SEM .9 w = 4.5 pts)
    E1 II 8pm->8am 36 h   .865 -> .840  (2.0)
    E1 III 8pm->8pm 24 h  .760 -> .725  (3.0)
    E1 IV 8am->8am 24 h   .805 -> .700  (3.5)
    E2 sleep 8pm->8pm 48 h .780 -> .770 (3.0); E2 deprived (awake to 06:00, 5.6 h day sleep) .795 -> .705 (3.0)
  Payne et al. 2012, PLoS ONE 7: e33079 (adults, mean age about 20; 40 pairs; 60% criterion with feedback).
    Training levels Tables 2-3 pp. 4-5; changes Fig. 2A p. 4 and Fig. 3A p. 5 (fig); 30-min gains Fig. 4A p. 6 (fig):
    related AM +15.8 PM +12.2 (pooled 14.0, SE 1.7); unrelated AM +14.1 PM +13.3 (pooled 13.7, SE 1.07).
    W12 (9am->9pm): R 75.3 +6.7 (SEM 2.3), U 68.6 -5.3 (2.4)
    S12 (9pm->9am): R 78.6 +6.6 (1.6),     U 70.9 +6.9 (2.4)
    I24 (9pm->9pm): R 76.9 +4.0 (1.7),     U 73.7 -2.9 (2.1)
    D24 (9am->9am): R 75.6 -0.9 (2.1),     U 70.9 -8.6 (3.0)
    (The text gives D24 collapsed -6.5 +- 2.6, p. 4; Fig. 3B shows about -4.7 and Fig. 3A's two bars average -4.75.
    The per-type figure values are used; the discrepancy is reported.)
  Bailes, Caldwell, Wamsley & Tucker 2020, PLoS ONE 15: pp. 7-9 (ages 18-28, n 51/46; 60 unrelated pairs
    trained to 100% with feedback, 9am or 9pm). Immediate test of 20 OTHER pairs at the end of training (the reference,
    a fresh set): sleep 82.1 +- 2.7, wake 83.8 +- 2.6. 12 h retest, no interference: sleep 72.7 +- 2.8, wake 62.3 +- 3.5.
    After A-C interference learning: drops of 16.9 +- 2.3 (sleep) and 14.6 +- 3.0 (wake) points (p. 8).
  Ellenbogen, Hulbert, Jiang & Stickgold 2009, PLoS ONE 4: e4117, pp. 2-3 (ages 18-22, n 45; same paradigm, trained
    9-10 pm or am). 10-min test of a fresh set: sleep 95 (SD 6), wake 92 (SD 8). 12 h: sleep 81 (SD 18), wake 65 (SD 22).
    After A-C: sleep 71 (SD 21), wake 44 (SD 24); interference effect 10.0 (SD 13.2) and 20.8 (SD 18.9).
  Wilhelm, Diekelmann & Born 2008, Learn Mem 15: 373-377, Fig. 1A p. 374 (fig; children 6-8, 20 pairs; adults 40
    pairs; "moderately associated" pairs, p. 373). Criterion 60%; Wilhelm does not say whether the answer was given
    after each response. The same laboratory's child protocol of the same year (Backhaus et al. 2008, p. 77) gives
    feedback, so by default the criterion trial is coded as followed by Payne's 30-minute feedback gain for related
    pairs (in logits) and the reference is that level (a judgement, marked; the no-feedback coding is a sensitivity
    run). The criterion level is not printed: .68 assumed (Payne's 60% criterion gave .686-.786), .62 and .75 as the
    band. Children: sleep +1.8 (SEM .42) and wake +0.2 (.53) of 20; adults +2.3 (.78) and -0.3 (1.2) of 40.
  Potkin & Bunney 2012, PLoS ONE 7: e42191, Table 1 p. 3 (ages 10-14; 10 pairs, three study passes, no test at
    learning). 12 h sleep 7.37 (SD 1.74, n 19), wake 6.11 (1.60, n 18): only the difference is usable (+12.6, SE 5.5).

COVARIATES CODED (all from the sources, except where marked judgement):
  ref     'retest' = the reference read is a test of the SAME items with no study after it (Gais, Wilhelm);
          'fresh'  = the reference is another set or another group (Bailes, Ellenbogen, Payne's 30-min groups);
          'none'   = no reference read (Potkin).
  u       associative novelty of the pairs: 1 = unrelated English pairs (Payne U, Bailes, Ellenbogen); 0 = related or
          moderately associated (Payne R, Wilhelm); Gais .5 (judgement: translation pairs, a quarter cognates); Potkin
          .5 (both kinds, Table 1 does not split them).
  age     years; no age term is fitted (R&W p. 738, Berres p. 61, Wilhelm's interaction P > .40); children enter only
          through Wilhelm and Potkin, and their residuals are read for an age pattern.
  timing  hours awake before the first sleep, sleep length, hours awake after: from each paper's clock times; the
          bedtime of the adult 9 pm groups (Payne, Bailes, Ellenbogen) is not printed: 2 h awake, 8 h asleep, 2 h awake
          (judgement; Bailes's usual bedtime 22:58 and TST 7.2 h, p. 7, are close).

THE MECHANISM FAMILY (all forms are special cases):
  lab_u (unstabilised) starts at A_eff at the end of learning; waking e-folding T_w = T / (1 + iota u) hours; during
  sleep it decays at rho times the waking rate. At the first sleep onset after learning, a share sigma is moved into
  lab_s (stabilised), times (1 + g); lab_s then decays with a clock e-folding T_s (days). An additive G logits is added
  at that onset (a consolidation gain independent of the labile size). A_eff = A * theta for a 'retest' reference
  (the immediate test is retrieval practice: theta < 1 means the tested items forget less afterwards; Roediger &
  Karpicke 2006 is the lead for its size, not read here) and A otherwise. Wixted's temporal-gradient rival replaces
  the onset step by a waking decay rate that falls with clock age: k(a) = exp(-a / tau_c) / T_w.

FITTED FORMS (each is a rival in the doc; least squares on residual / SE in points, scipy least_squares, 12 starts;
rho is bounded to [0, 1], a night never decays faster than a day):
  B0   the design note's candidate B: one amplitude, no covariates, rho 0, sigma 1, T_s fixed 14 d, g = G = 0.
  A0   candidate A: sleep a pause only (sigma 0, rho 0).
  J1   B0 + covariates theta (reference) and iota (novelty); sigma, rho, T_s free.
  J1-no-theta, J1-no-iota  J1 without one covariate: what each covariate does.
  J2   J1 + G (a consolidation gain at sleep onset).
  J3   J1 with sigma, rho and T_s separate for the no-feedback immediate-test reference (the testing-conditioned rival).
  J1P, J3P  J1 and J3 fitted together with the model's own day curve (MEM_FAST ratios .43 at 1 day, SE .08, and
       .083 at 3 days, SE .05; the SEs a judgement from XES3G5M's spread).
  W1, W2  Wixted gradient: no step (sigma 0), rho free, tau_c free, theta and iota free (W2 adds G).
  S1, S1P  shape only: a free amplitude per study (5), shared T, sigma, rho, T_s, iota, G (S1P with the day curve).
       Tests whether one SHAPE serves every study once each study's amplitude is its own.
Fitted to Gais (6), Payne (8), Bailes (2), Ellenbogen (2), Wilhelm (4): 22 values. Potkin, the A-C interference drops,
the platform curves and R&W's slopes are out-of-fit checks (derived), reported per form.

DERIVED CHECKS (not criteria):
  - Platform (H1-repo-forgetting.md line 37; ROW401 note section 1): MEM_FAST 1.2 -> .52 at 1 day -> .10 at 3 days
    (ratios .43 and .083); XES3G5M +1 to +1.7 within half an hour, then the exposure study's binned item gains
    (withheld) in XES3G5M and ASSISTments. Read as ratios lab(lag)/lab(15 min) for a practice
    at 08:30-15:30 (uniform), bed 21:30 and wake 06:50 (Snell and Olds, ages about 11; review 2026-11-21 section 4).
  - The model's WAKE readout: the 12-hour waking loss from an immediate read at .736, with the platform amplitude 1.2.
  - R&W 1996 (Table 4 p. 744): points per e-fold of clock time over 20 min-48 h for learning at 10:00 (Luh 10-13,
    Runquist 6.9-11), from a .85 start with the fresh amplitude of each form.
  - T-REP1 (EdNet +.239; release base +.138, no item memory +.019, diag/ROW28-35-TARGETS.md): read crudely as linear in
    the same-day amplitude, T-REP1 ~ .019 + .099 X (X the labile logits at a 14-min median gap). A crude reading only.

Writes diag/out/row401-joint/result.json. Run: python3 diag/row401_joint_fit.py
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "row401-joint"


def logit(p):
    return math.log(p / (1 - p))


def sig(x):
    return 1 / (1 + math.exp(-x))


# ---------------------------------------------------------------------------------------------------------------
# Conditions. timeline: list of ('w'|'s', hours) from the end of learning to the test. t_ref: waking hours from the end
# of learning to the reference read (inside the first waking segment). p_ref, p_test proportions; se in points.
# ---------------------------------------------------------------------------------------------------------------
def gais():
    c = []
    S = 7.4
    tl = {
        "I": [("w", 15), ("s", S), ("w", 13.6)],
        "II": [("w", 3), ("s", S), ("w", 16.6), ("s", S), ("w", 1.6)],
        "III": [("w", 3), ("s", S), ("w", 13.6)],
        "IV": [("w", 15), ("s", S), ("w", 1.6)],
        "E2-sleep": [("w", 3), ("s", 7.4), ("w", 16.6), ("s", 7.5), ("w", 13.5)],
        "E2-deprived": [("w", 10), ("s", 5.6), ("w", 11.4), ("s", 7.6), ("w", 13.4)],
    }
    vals = {"I": (16.2, -2.1, .9), "II": (17.3, -.5, .4), "III": (15.2, -.7, .6), "IV": (16.1, -2.1, .7),
            "E2-sleep": (15.6, -.2, .6), "E2-deprived": (15.9, -1.8, .6)}
    for k, (w0, d, se) in vals.items():
        c.append(dict(study="Gais", cond=k, tl=tl[k], t_ref=0.0, p_ref=w0 / 20, p_test=(w0 + d) / 20, se=se * 5,
                      ref="retest", u=.5, age=17.5))
    return c


def payne():
    c = []
    gain = {"R": (14.0, 1.7), "U": (13.7, 1.07)}
    tl = {"W12": [("w", 12)], "S12": [("w", 2), ("s", 8), ("w", 2)],
          "I24": [("w", 2), ("s", 8), ("w", 14)], "D24": [("w", 14), ("s", 8), ("w", 2)]}
    vals = {("W12", "R"): (75.3, 6.7, 2.3), ("W12", "U"): (68.6, -5.3, 2.4),
            ("S12", "R"): (78.6, 6.6, 1.6), ("S12", "U"): (70.9, 6.9, 2.4),
            ("I24", "R"): (76.9, 4.0, 1.7), ("I24", "U"): (73.7, -2.9, 2.1),
            ("D24", "R"): (75.6, -.9, 2.1), ("D24", "U"): (70.9, -8.6, 3.0)}
    for (k, t), (tr, d, se) in vals.items():
        g, gse = gain[t]
        c.append(dict(study="Payne", cond=f"{k}-{t}", tl=tl[k], t_ref=0.5, p_ref=(tr + g) / 100,
                      p_test=(tr + d) / 100, se=math.hypot(se, gse), ref="fresh", u=1.0 if t == "U" else 0.0, age=20))
    return c


def bailes():
    tl = {"W12": [("w", 12)], "S12": [("w", 1.5), ("s", 7.5), ("w", 3)]}
    return [dict(study="Bailes", cond="S12", tl=tl["S12"], t_ref=0.0, p_ref=.821, p_test=.727, se=math.hypot(2.7, 2.8),
                 ref="fresh", u=1.0, age=23),
            dict(study="Bailes", cond="W12", tl=tl["W12"], t_ref=0.0, p_ref=.838, p_test=.623, se=math.hypot(2.6, 3.5),
                 ref="fresh", u=1.0, age=23)]


def ellenbogen():
    tl = {"W12": [("w", 12)], "S12": [("w", 2), ("s", 8), ("w", 2)]}
    ns, nw = 23, 22
    return [dict(study="Ellenbogen", cond="S12", tl=tl["S12"], t_ref=1 / 6, p_ref=.95, p_test=.81,
                 se=math.hypot(6 / ns ** .5, 18 / ns ** .5), ref="fresh", u=1.0, age=20),
            dict(study="Ellenbogen", cond="W12", tl=tl["W12"], t_ref=1 / 6, p_ref=.92, p_test=.65,
                 se=math.hypot(8 / nw ** .5, 22 / nw ** .5), ref="fresh", u=1.0, age=20)]


FEEDBACK_LOGIT = {"R": logit(.896) - logit(.756), "U": logit(.843) - logit(.706)}  # Payne Fig. 4A pooled 30-min gain


def wilhelm(p_crit=.68, feedback=True):
    """feedback=True: the criterion trial is taken to be followed by feedback, as in the same laboratory's child
    protocol of the same year (Backhaus et al. 2008, p. 77: cued recall with feedback until 50%); Wilhelm does not say.
    Then the reference is the criterion read plus Payne's 30-minute feedback gain for related pairs (in logits), and
    the reference is not a retest. feedback=False: the criterion read itself is the reference, a retest."""
    c = []
    # children: learning about 20:00, lights off 19:30-21:30, TST 9.45 h, retrieval about 1 h after waking (p. 373)
    tl_cs = [("w", 1), ("s", 9.5), ("w", 1)]
    tl_as = [("w", 1), ("s", 8.5), ("w", 1.5)]
    tl_w = [("w", 11)]
    for grp, n, tls, ds, dw in (("child", 20, tl_cs, (1.8, .42), (.2, .53)), ("adult", 40, tl_as, (2.3, .78), (-.3, 1.2))):
        for arm, tl, (d, se) in (("S11", tls, ds), ("W11", tl_w, dw)):
            p_ref = sig(logit(p_crit) + FEEDBACK_LOGIT["R"]) if feedback else p_crit
            se_pts = math.hypot(se / n * 100, 1.7) if feedback else se / n * 100
            c.append(dict(study="Wilhelm", cond=f"{grp}-{arm}", tl=tl, t_ref=0.5 if feedback else 0.0, p_ref=p_ref,
                          p_test=p_crit + d / n, se=se_pts, ref="fresh" if feedback else "retest", u=0.0,
                          age=7.5 if grp == "child" else 26.5))
    return c


def potkin():
    return [dict(study="Potkin", cond="S12-W12", tl_s=[("w", 1.5), ("s", 9), ("w", 1.5)], tl_w=[("w", 12)],
                 p_s=.737, p_w=.611, se=5.5, u=.5, age=12.7)]


FIT = gais() + payne() + bailes() + ellenbogen() + wilhelm()


# ---------------------------------------------------------------------------------------------------------------
# The mechanism
# ---------------------------------------------------------------------------------------------------------------
DEFAULT = dict(A=1.0, T=11.0, sigma=1.0, rho=0.0, Ts=14.0, g=0.0, G=0.0, theta=1.0, iota=0.0, tau_c=None,
               A_study=None, sigma_r=None, rho_r=None, Ts_r=None)


def run_timeline(tl, P, u, t_ref, A_eff, step_h=0.25):
    """Returns (lab at t_ref, lab at test, slept_bonus). Integrates in steps of at most step_h hours (clock age needed
    by the gradient form)."""
    Tw = P["T"] / (1 + P["iota"] * u)
    lab_u, lab_s, bonus = A_eff, 0.0, 0.0
    slept = False
    age = 0.0          # clock hours since learning
    awake_h = 0.0      # waking hours since learning
    lab_ref = None
    tau_c = P.get("tau_c")

    def rate(a):
        return (math.exp(-a / tau_c) if tau_c else 1.0) / Tw

    for kind, h in tl:
        if kind == "s" and not slept:
            slept = True
            moved = P["sigma"] * lab_u
            lab_s += moved * (1 + P["g"])
            lab_u -= moved
            bonus += P["G"]
        n = max(1, int(math.ceil(h / step_h)))
        dt = h / n
        for _ in range(n):
            if kind == "w" and lab_ref is None and awake_h + dt > t_ref - 1e-12:
                # reference read falls inside this step
                part = t_ref - awake_h
                lab_ref = lab_u * math.exp(-part * rate(age)) + lab_s
            r = rate(age + dt / 2)
            if kind == "w":
                lab_u *= math.exp(-dt * r)
                awake_h += dt
            else:
                lab_u *= math.exp(-dt * r * P["rho"])
            lab_s *= math.exp(-dt / (24 * P["Ts"]))
            age += dt
    if lab_ref is None:
        lab_ref = A_eff
    return lab_ref, lab_u + lab_s, bonus


def amp(c, P):
    A = P["A_study"][c["study"]] if P.get("A_study") else P["A"]
    return A * (P["theta"] if c.get("ref") == "retest" else 1.0)


def predict(c, P):
    if c.get("ref") == "retest" and P.get("sigma_r") is not None:
        P = dict(P, sigma=P["sigma_r"], rho=P["rho_r"], Ts=P["Ts_r"])
    A_eff = amp(c, P)
    lab_ref, lab_t, bonus = run_timeline(c["tl"], P, c["u"], c["t_ref"], A_eff)
    if c.get("ref") == "retest":
        lab_ref = A_eff  # the reference read is the test at t = 0
    L = logit(c["p_ref"]) - lab_ref + lab_t + bonus
    return sig(L)


def predict_potkin(c, P, A_fresh):
    """Potkin has no reference read: find the end-of-learning baseline that gives the sleep arm's level, then predict
    the wake arm. Study-only learning is read with the fresh amplitude (no extra parameter)."""
    P2 = dict(P, A_study=None, A=A_fresh)
    _, lab_s_arm, bonus = run_timeline(c["tl_s"], P2, c["u"], 0.0, A_fresh)
    _, lab_w_arm, _ = run_timeline(c["tl_w"], P2, c["u"], 0.0, A_fresh)
    b = logit(c["p_s"]) - lab_s_arm - bonus
    p_w = sig(b + lab_w_arm)
    return 100 * (c["p_s"] - p_w)


# ---------------------------------------------------------------------------------------------------------------
# Forms
# ---------------------------------------------------------------------------------------------------------------
STUDIES = ["Gais", "Payne", "Bailes", "Ellenbogen", "Wilhelm"]

FORMS = {
    "B0": dict(free=["A", "T"], fixed=dict(sigma=1.0, rho=0.0, Ts=14.0),
               desc="design note's candidate B: one amplitude, sleep stabilises all of the labile term, no covariates"),
    "A0": dict(free=["A", "T"], fixed=dict(sigma=0.0, rho=0.0),
               desc="candidate A: sleep only pauses the labile term"),
    "J1": dict(free=["A", "T", "sigma", "rho", "Ts", "theta", "iota"], fixed={},
               desc="B plus the reference (theta) and novelty (iota) covariates; sigma, rho, T_s free"),
    "J2": dict(free=["A", "T", "sigma", "rho", "Ts", "theta", "iota", "G"], fixed={},
               desc="J1 plus an additive consolidation gain G at the first sleep onset"),
    "J1-no-theta": dict(free=["A", "T", "sigma", "rho", "Ts", "iota"], fixed=dict(theta=1.0),
                        desc="J1 without the reference covariate"),
    "J1-no-iota": dict(free=["A", "T", "sigma", "rho", "Ts", "theta"], fixed=dict(iota=0.0),
                       desc="J1 without the novelty covariate"),
    "J3": dict(free=["A", "T", "sigma", "rho", "Ts", "theta", "iota", "sigma_r", "rho_r", "Ts_r"], fixed={},
               desc="J1 with the sleep terms (sigma, rho, T_s) separate for a no-feedback immediate-test reference"),
    "J1P": dict(free=["A", "T", "sigma", "rho", "Ts", "theta", "iota"], fixed={}, platform=True,
                desc="J1 fitted jointly with the model's own day curve (MEM_FAST ratios .43 at 1 day, .083 at 3 days)"),
    "J3P": dict(free=["A", "T", "sigma", "rho", "Ts", "theta", "iota", "sigma_r", "rho_r", "Ts_r"], fixed={},
                platform=True, desc="J3 fitted jointly with the model's own day curve"),
    "W1": dict(free=["A", "T", "rho", "theta", "iota", "tau_c"], fixed=dict(sigma=0.0),
               desc="Wixted's temporal gradient: no step; waking vulnerability falls with clock age"),
    "W2": dict(free=["A", "T", "rho", "theta", "iota", "tau_c", "G"], fixed=dict(sigma=0.0),
               desc="W1 plus the consolidation gain G"),
    "S1": dict(free=["A_study", "T", "sigma", "rho", "Ts", "iota", "G"], fixed=dict(theta=1.0),
               desc="shape only: a free amplitude per study, shared T, sigma, rho, T_s, iota and G"),
    "S1P": dict(free=["A_study", "T", "sigma", "rho", "Ts", "iota", "G"], fixed=dict(theta=1.0), platform=True,
                desc="S1 fitted jointly with the model's own day curve"),
}

BOUNDS = {"A": (0.01, 6), "T": (0.5, 200), "sigma": (0, 1), "rho": (0, 1.0), "Ts": (0.2, 60), "theta": (0.02, 3),
          "iota": (0, 10), "G": (-1.5, 1.5), "tau_c": (0.5, 200), "A_study": (0.0, 6), "sigma_r": (0, 1),
          "rho_r": (0, 1.0), "Ts_r": (0.2, 60)}
START = {"A": 1.0, "T": 11.0, "sigma": .8, "rho": .2, "Ts": 5.0, "theta": .6, "iota": 1.0, "G": .1, "tau_c": 12.0,
         "A_study": 1.0, "sigma_r": .8, "rho_r": .2, "Ts_r": 5.0}


def unpack(form, x):
    P = dict(DEFAULT)
    P.update(FORMS[form]["fixed"])
    i = 0
    for k in FORMS[form]["free"]:
        if k == "A_study":
            P["A_study"] = {s: x[i + j] for j, s in enumerate(STUDIES)}
            i += len(STUDIES)
        else:
            P[k] = x[i]
            i += 1
    return P


def x0_bounds(form):
    x0, lo, hi = [], [], []
    for k in FORMS[form]["free"]:
        n = len(STUDIES) if k == "A_study" else 1
        x0 += [START[k]] * n
        lo += [BOUNDS[k][0]] * n
        hi += [BOUNDS[k][1]] * n
    return np.array(x0), (np.array(lo), np.array(hi))


PLATFORM_TERMS = {"1d": (.43, .08), "3d": (.083, .05)}  # MEM_FAST ratios; SEs a judgement from XES3G5M's spread


def residuals(x, form, data):
    P = unpack(form, x)
    r = [(100 * (predict(c, P) - c["p_test"])) / c["se"] for c in data]
    if FORMS[form].get("platform"):
        pr = platform_ratios(dict(P, G=0.0, g=0.0), lags=("15min", "1d", "3d"))
        r += [(pr[k] - v) / se for k, (v, se) in PLATFORM_TERMS.items()]
    return np.array(r)


def fit(form, data, n_starts=12, seed=0):
    rng = np.random.default_rng(seed)
    x0, (lo, hi) = x0_bounds(form)
    best = None
    for s in range(n_starts):
        start = x0 if s == 0 else lo + (hi - lo) * rng.uniform(.02, .6, size=len(x0))
        start = np.clip(start, lo + 1e-6, hi - 1e-6)
        try:
            r = least_squares(residuals, start, bounds=(lo, hi), args=(form, data), x_scale="jac", max_nfev=4000)
        except Exception:
            continue
        if best is None or r.cost < best.cost:
            best = r
    return best


# ---------------------------------------------------------------------------------------------------------------
# Derived checks
# ---------------------------------------------------------------------------------------------------------------
def day_timeline(t0, length, bed, wake):
    """Segments from clock hour t0 for `length` hours, awake from `wake` to `bed` (bed > wake, same day)."""
    tl, t, left = [], t0, length
    while left > 1e-9:
        hod = t % 24
        if wake - 1e-9 <= hod < bed - 1e-9:
            seg, kind = bed - hod, "w"
        else:
            seg, kind = (wake - hod) % 24, "s"
            if seg < 1e-9:
                seg, kind = bed - wake, "w"
        seg = min(left, seg)
        if tl and tl[-1][0] == kind:
            tl[-1] = (kind, tl[-1][1] + seg)
        else:
            tl.append((kind, seg))
        t += seg
        left -= seg
    return tl


LAGS = {"15min": .25, "8-24h": 16.0, "1d": 24.0, "3d": 72.0, "7d": 168.0}


def platform_ratios(P, A=1.0, u=0.5, lags=tuple(LAGS)):
    """lab(lag)/lab(15 min) for practice uniformly 08:30-15:30, bed 21:30, wake 06:50 (ages about 11)."""
    out = {}
    starts = np.linspace(8.5, 15.5, 8)
    for lag_name in lags:
        lag_h = LAGS[lag_name]
        vals = []
        for t0 in starts:
            tl = day_timeline(t0, lag_h, 21.5, 6.833)
            P2 = dict(P, A_study=None, A=A)
            _, lab, bonus = run_timeline(tl, P2, u, 0.0, A)
            vals.append(lab + bonus)
        out[lag_name] = float(np.mean(vals))
    base = out["15min"]
    return {k: round(v / base, 3) for k, v in out.items()}


def wake12_points(P, A=1.2, p0=.736, u=0.5):
    P2 = dict(P, A_study=None, A=A)
    _, lab, _ = run_timeline([("w", 12)], P2, u, 0.0, A)
    return round(100 * (sig(logit(p0) - A + lab) - p0), 1)


def rw_slope(P, A, p0=.85, u=1.0):
    """Points per e-fold over 20 min, 1 h, 9 h, 24 h, 48 h (Luh's five delays are close to these) for learning at 10:00,
    bed 23:00, 8 h of sleep."""
    delays = [1 / 3, 1, 9, 24, 48]
    ys = []
    for d in delays:
        tl = day_timeline(10.0, d, 23.0, 7.0)
        P2 = dict(P, A_study=None, A=A)
        _, lab, bonus = run_timeline(tl, P2, u, 0.0, A)
        ys.append(100 * sig(logit(p0) - A + lab + bonus))
    xs = np.log(delays)
    slope = np.polyfit(xs, ys, 1)[0]
    return round(-float(slope), 1), [round(y, 1) for y in ys]


def interference_check(P, A_fresh):
    """A-C interference at 12 h, read as a logit drop c (1 + pi * share unstabilised). Fitted per study as two numbers
    each (c and pi), which is exact: what is reported is pi, the protection the data ask for, against what the form's
    unstabilised share at 12 h makes possible."""
    out = {}
    for study, (ps, pw, ds, dw) in {"Ellenbogen": (.81, .65, .100, .208), "Bailes": (.727, .623, .169, .146)}.items():
        drop_s = logit(ps) - logit(ps - ds)
        drop_w = logit(pw) - logit(pw - dw)
        P2 = dict(P, A_study=None, A=A_fresh)
        tl_s = [("w", 2), ("s", 8), ("w", 2)]
        lab_u = P2["A"]
        # unstabilised share in the sleep arm at 12 h
        Tw = P2["T"] / (1 + P2["iota"])
        u_pre = lab_u * math.exp(-2 / Tw)
        unst = (1 - P2["sigma"]) * u_pre * math.exp(-8 * P2["rho"] / Tw) * math.exp(-2 / Tw)
        st = P2["sigma"] * (1 + P2["g"]) * u_pre * math.exp(-12 / (24 * P2["Ts"]))
        share_s = unst / (unst + st) if (unst + st) > 0 else 1.0
        # c (1 + pi) = drop_w ; c (1 + pi share_s) = drop_s
        if abs(1 - share_s) > 1e-6:
            pi = (drop_w - drop_s) / (drop_s - share_s * drop_w) if (drop_s - share_s * drop_w) != 0 else float("nan")
        else:
            pi = float("nan")
        out[study] = dict(logit_drop_sleep=round(drop_s, 3), logit_drop_wake=round(drop_w, 3),
                          ratio_sleep_to_wake=round(drop_s / drop_w, 2), unstabilised_share_sleep=round(share_s, 2),
                          protection_pi=round(pi, 2) if not math.isnan(pi) else None)
    return out


MEM_FAST_POINTS = {"15min": 1.2, "1d": .52, "3d": .10}   # world.py fast term at lags 0, 1 and 3 days (design note 1)


def anchor_platform(P, u=0.5):
    """Keep a form's sleep SHAPE (sigma, rho, T_s, iota, tau_c) and refit only A and T (T within 3-40 waking hours) to
    the model's own day curve
    (MEM_FAST 1.2 at the same day, .52 at 1 day, .10 at 3 days, school-day practice times). Then derive what the
    model would read on the lab designs with that amplitude: the 12-hour waking loss from .736 (the rerun's training
    level), the Payne-design sleep-wake gap at 12 h, and Gais's 24-hour timing gap (III against IV) from .78."""
    def lab_at(Pq, lag):
        vals = []
        for t0 in np.linspace(8.5, 15.5, 15):
            tl = day_timeline(t0, lag, 21.5, 6.833)
            _, lab, bonus = run_timeline(tl, Pq, u, 0.0, Pq["A"])
            vals.append(lab + bonus)
        return float(np.mean(vals))

    def res(x):
        Pq = dict(P, A_study=None, A=x[0], T=x[1])
        return [(lab_at(Pq, {"15min": .25, "1d": 24.0, "3d": 72.0}[k]) - v) / .05 for k, v in MEM_FAST_POINTS.items()]

    best = None
    for start in ([1.3, 10.0], [1.5, 30.0], [1.2, 4.0]):
        r = least_squares(res, start, bounds=([.05, 3.0], [8, 40.0]))
        if best is None or r.cost < best.cost:
            best = r
    Pq = dict(P, A_study=None, A=best.x[0], T=best.x[1])
    fitted = {k: round(lab_at(Pq, {"15min": .25, "1d": 24.0, "3d": 72.0}[k]), 3) for k in MEM_FAST_POINTS}

    def change(tl, p0, t_ref=0.0):
        lab_ref, lab_t, bonus = run_timeline(tl, Pq, u, t_ref, Pq["A"])
        return 100 * (sig(logit(p0) - lab_ref + lab_t + bonus) - p0)

    wake12 = change([("w", 12)], .736)
    sleep12 = change([("w", 2), ("s", 8), ("w", 2)], .736)
    g3 = change([("w", 3), ("s", 7.4), ("w", 13.6)], .78)
    g15 = change([("w", 15), ("s", 7.4), ("w", 1.6)], .78)
    return dict(A=round(float(best.x[0]), 3), T=round(float(best.x[1]), 2), day_curve=fitted,
                wake12_pts=round(wake12, 1), payne_design_gap_pts=round(sleep12 - wake12, 1),
                gais24_gap_pts=round(g3 - g15, 1))


def summarise(form, r, data):
    P = unpack(form, r.x)
    rows = []
    for c in data:
        p = predict(c, P)
        rows.append(dict(study=c["study"], cond=c["cond"], ref=c["ref"], u=c["u"], age=c["age"],
                         obs_change=round(100 * (c["p_test"] - c["p_ref"]), 1),
                         pred_change=round(100 * (p - c["p_ref"]), 1),
                         resid_pts=round(100 * (p - c["p_test"]), 1), se=round(c["se"], 1),
                         z=round(100 * (p - c["p_test"]) / c["se"], 2)))
    chi2 = float(np.sum(np.array([x["z"] for x in rows]) ** 2))
    chi2_platform = None
    if FORMS[form].get("platform"):
        pr = platform_ratios(dict(P, G=0.0, g=0.0), lags=("15min", "1d", "3d"))
        chi2_platform = round(float(sum(((pr[k] - v) / se) ** 2 for k, (v, se) in PLATFORM_TERMS.items())), 2)
    k = len(r.x)
    per_study = {}
    for s in STUDIES:
        z = [x["z"] for x in rows if x["study"] == s]
        if not z:
            continue
        per_study[s] = dict(n=len(z), chi2=round(float(np.sum(np.square(z))), 2),
                            max_abs_resid_pts=max(abs(x["resid_pts"]) for x in rows if x["study"] == s))
    A_fresh = P["A_study"]["Payne"] if P.get("A_study") else P["A"]
    params = {k_: (round(v, 3) if isinstance(v, float) else v) for k_, v in P.items() if v is not None}
    if P.get("A_study"):
        params["A_study"] = {k_: round(v, 3) for k_, v in P["A_study"].items()}
    plat = platform_ratios(P)
    out = dict(form=form, desc=FORMS[form]["desc"], params=params, n=len(data), k=k, chi2=round(chi2, 2),
               chi2_platform_terms=chi2_platform,
               aic=round(chi2 + 2 * k, 2), per_study=per_study, rows=rows,
               potkin_gap_pred=round(predict_potkin(potkin()[0], P, A_fresh), 1), potkin_gap_obs=12.6, potkin_se=5.5,
               platform_ratios=plat,
               model_wake12_points_at_A1p2=wake12_points(P),
               rw_points_per_efold=rw_slope(P, A_fresh),
               interference=interference_check(P, A_fresh),
               platform_anchored=anchor_platform(P))
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    res = dict(note="Development work for diag/CLOCK-SLEEP-JOINT.md; derived from printed values; no criterion.",
               observed_targets={"platform_ratios": {"MEM_FAST": {"1d": .43, "3d": .083},
                                                     "XES3G5M": {"8-24h": "about .34-.57", "1-3d": "about .08-.13",
                                                                 "3-7d": "<= 0"},
                                                     "ASSISTments": {"1-3d": "about .72-1.05", "3-7d": "about .18"}},
                                 "rw_luh_points_per_efold": "10-13", "rw_runquist": "6.9-11",
                                 "T_REP1": {"EdNet": .239, "release_base": .138, "no_item_memory": .019}},
               forms={}, sensitivity={})
    for form in FORMS:
        r = fit(form, FIT)
        s = summarise(form, r, FIT)
        res["forms"][form] = s
        print(f"{form:3s} chi2 {s['chi2']:7.2f}  k {s['k']}  AIC {s['aic']:7.2f}  "
              + "  ".join(f"{k}:{v['chi2']:.1f}" for k, v in s["per_study"].items())
              + f"  Potkin {s['potkin_gap_pred']:+.1f}  platform-terms {s['chi2_platform_terms']}", flush=True)
        print("     params", json.dumps(s["params"], default=str), flush=True)
        print("     platform", s["platform_ratios"], " wake12@1.2", s["model_wake12_points_at_A1p2"],
              " R&W", s["rw_points_per_efold"][0], flush=True)
        print("     anchored", s["platform_anchored"], flush=True)

    # Each side of the disagreement fitted alone and read on the other: the no-feedback immediate-test design (Gais)
    # and the feedback or fresh-reference designs (Payne, Bailes, Ellenbogen, Wilhelm as coded).
    gais_only = [c for c in FIT if c["study"] == "Gais"]
    fresh_only = [c for c in FIT if c["study"] != "Gais"]
    res["cross"] = {}
    for label, form, data in (("gais_only_B0", "B0", gais_only), ("gais_only_free", "J1-no-theta", gais_only),
                              ("fresh_only", "J1-no-theta", fresh_only)):
        r = fit(form, data)
        s_all = summarise(form, r, FIT)
        res["cross"][label] = dict(fitted_on=sorted({c["study"] for c in data}), params=s_all["params"],
                                   per_study_on_all=s_all["per_study"], rows=s_all["rows"],
                                   platform_anchored=s_all["platform_anchored"])
        print(f"  cross {label:16s} on-all per study",
              {k: v["chi2"] for k, v in s_all["per_study"].items()}, json.dumps(
                  {k: s_all["params"][k] for k in ("A", "T", "sigma", "rho", "Ts", "iota")}, default=str), flush=True)

    # Sensitivity of the best joint form to the judgements: Wilhelm's criterion level and Gais's novelty code.
    for label, data in (("wilhelm_no_feedback", gais() + payne() + bailes() + ellenbogen() + wilhelm(feedback=False)),
                        ("wilhelm_p.62", gais() + payne() + bailes() + ellenbogen() + wilhelm(.62)),
                        ("wilhelm_p.75", gais() + payne() + bailes() + ellenbogen() + wilhelm(.75)),
                        ("gais_u0", [dict(c, u=0.0) if c["study"] == "Gais" else c for c in FIT]),
                        ("gais_u1", [dict(c, u=1.0) if c["study"] == "Gais" else c for c in FIT]),
                        ("payne_tod_matched", None),
                        ("payne_training_ref", [dict(c, p_ref=c["p_ref"] - {"R": .14, "U": .137}[c["cond"][-1]],
                                                     t_ref=0.0) if c["study"] == "Payne" else c for c in FIT]),
                        ("drop_wilhelm", [c for c in FIT if c["study"] != "Wilhelm"]),
                        ("drop_gais", [c for c in FIT if c["study"] != "Gais"]),
                        ("gais_payne_only", [c for c in FIT if c["study"] in ("Gais", "Payne")])):
        if data is None:
            # 30-min gain matched to time of day instead of pooled (AM: R 15.8 SE 2.5, U 14.1 SE 1.3; PM: R 12.2 SE
            # 2.3, U 13.3 SE 1.7). W12 and D24 trained in the morning, S12 and I24 in the evening.
            data = []
            for c in FIT:
                if c["study"] == "Payne":
                    k, t = c["cond"].split("-")
                    am = k in ("W12", "D24")
                    g, gse = {("R", True): (15.8, 2.5), ("R", False): (12.2, 2.3), ("U", True): (14.1, 1.3),
                              ("U", False): (13.3, 1.7)}[(t, am)]
                    pooled = {"R": 14.0, "U": 13.7}[t]
                    c = dict(c, p_ref=c["p_ref"] + (g - pooled) / 100)
                data.append(c)
        for form in ("J1", "S1"):
            r = fit(form, data, n_starts=8)
            s = summarise(form, r, data)
            res["sensitivity"][f"{label}/{form}"] = dict(params=s["params"], chi2=s["chi2"], per_study=s["per_study"])
            print(f"  sens {label:18s} {form} chi2 {s['chi2']:.2f} ",
                  json.dumps({k: s["params"][k] for k in ("sigma", "rho", "Ts", "theta", "iota", "G", "T")
                              if k in s["params"]}, default=str), flush=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
