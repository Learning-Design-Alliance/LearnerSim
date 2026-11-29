"""v8a r2 pre-check: the corrective rule run in-process on the real model through hooks (no model code
changed; N = 500, seed 0). Run after the corrective's gain shape was recorded (draft, 2026-10-31T17:34Z).

Weekly rule (registration, "Change"): at each weekly step of a unit after its first week, the teacher
observes m-hat for every learner in each taught domain (m = expected accuracy on the current component,
answer_short's terms with tau = 0, recognition when the
base has it (RESP_RECOG_SHORT), no misconception firing; m-hat keeps the class mean and SD, with
within-class r = r_T, r_T ~ N(.65, .14) clipped to [.30, .85], error variance .7 persistent / .3 weekly).
Learners with m-hat < THETA get one corrective on the next school day: the lesson body on the current
component at scale GAIN, on its own stream, and their practice in that domain that day is displaced (made
with learn=False, log=False). No corrective on the day before an introduction.
Arms: null; closed (as above); open (the same number of correctives per class, domain and week, to learners
drawn at random within the class). Shape LAM 1 = the lesson body; 0 = rate- and anchor-free, gap-proportional.

    python3 reviews/v8a-calc/r2/loop_r2.py ARM LAM GAIN THETA     (e.g. closed 1 1.0 0.41)
    python3 reviews/v8a-calc/r2/loop_r2.py check 1 1 0              (restatement of lessons(), exact)
CSEED=k reruns with another corrective stream (noise replicate). Writes nothing; its TAG output is deleted.
Runs before 17:46Z on 2026-10-31 used the pre-step-2 base (m without recognition, THETA .30 = its 22nd
percentile); main-run statistics read here (P8, post) are identical in the two bases.
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import contextlib, io, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[3]
os.environ.setdefault("OVERRIDE", "N_LEARNERS=500")
ARM, LAM, GAIN, THETA = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
os.environ["TAG"] = f"tmp-v8ar2-{ARM}-{LAM}-{GAIN}-{THETA}-{os.environ.get('CSEED', 0)}"
sys.path.insert(0, str(HERE)); os.chdir(HERE)
import numpy as np
import patterns as P
import response as RSP
import world as W

SEED = 0
MAIN, cap, PEND, LOG = {}, {}, {}, {"n": 0, "rev": [[0, 0], [0, 0]], "dose": None}
_build, _day, _att, _choose, _v5b = W.build, W.school_day, W.attempt, W.choose, P.v5b_patterns
T_rng = np.random.default_rng(SEED + 7750); E_rng = np.random.default_rng(SEED + 7751); C_rng = np.random.default_rng(SEED + 7755 + 1000 * int(os.environ.get("CSEED", 0)))  # CSEED: noise replicate
NC = None


def expected_correct(w, idx, k):
    items = w.practice_items[k, :w.practice_n[k]]
    L = w.limit(); th = w.theta[idx, k][:, None]
    eta = W.ability(th) - w.delta_item[items][None, :] + w.idio[np.ix_(idx, items)]
    q = W.respond(W.logistic_resp(eta), W.known(th / L[idx, k][:, None]))
    if getattr(W, "RESP_RECOG_SHORT", 0):  # recognition on multiple choice, as answer_short (response model step 2)
        return RSP.observed(q, w.item_mc[items][None, :], W.FAM_REC, w.fam[idx, k][:, None], 1 - w.lure[items][None, :]).mean(1)
    return RSP.observed(q, w.item_mc[items][None, :]).mean(1)


def lesson_body(w, idx, ks, scale, rng, lam=1, intro=True):
    """lessons() for learners idx and components ks; restated, checked against W.lessons below."""
    L = w.limit()
    prep = (L[:, ks] / L[:, ks].mean(0))[idx]
    A = W.anchor_strength(w, ks, L)[idx]
    gap = np.maximum(0, 1 - w.theta[np.ix_(idx, ks)] / L[np.ix_(idx, ks)])
    if lam == 1:
        encoded = rng.random(A.shape) < W.ENC_FLOOR + (1 - W.ENC_FLOOR) / (1 + np.exp(-W.ENC_K * (A - W.ENC_MID)))
        gain = scale * W.G_LESSON * W.rate(w)[idx][:, None] * prep * gap
        gain = np.where(encoded, gain, W.G_UNANCHORED * gain)
        mu = np.column_stack([W.mis_get(w, idx, k, 0) for k in ks])
        hybrid = (mu > A) & (rng.random(A.shape) < 1 / (1 + np.exp(-6 * (mu - A))))
        for c, k in enumerate(ks):
            W.mis_set(w, idx[hybrid[:, c]], k, 0, mu[hybrid[:, c], c] + W.MIS_GROW * (1 - mu[hybrid[:, c], c]))
        w.theta[np.ix_(idx, ks)] += np.where(hybrid, 0.5 * gain, gain)
    else:
        w.theta[np.ix_(idx, ks)] += scale * W.G_LESSON * W.rate(w).mean() * prep * gap
    if intro:
        w.half[np.ix_(idx, ks)] = W.KC_HALF * np.exp(W.BETA_LAMBDA * (A - W.ENC_MID))
    w.last_prac[np.ix_(idx, ks)] = W.calendar(w.day)
    f = w.fam[np.ix_(idx, ks)]; w.fam[np.ix_(idx, ks)] = f + W.FAM_LESSON * (1 - f)
    w.fam_peak[np.ix_(idx, ks)] = np.maximum(w.fam_peak[np.ix_(idx, ks)], w.fam[np.ix_(idx, ks)])
    s = w.span[np.ix_(idx, ks)]; w.span[np.ix_(idx, ks)] = s + W.SPAN_CASE * (1 - s)


def restatement_check():
    w = _build(SEED)
    for _ in range(45):
        _day(w)
    a, b = W.branch(w), W.branch(w)
    W.lessons(a)
    ks = [W.comp(d, 1) for d in W.TAUGHT]
    lesson_body(b, np.arange(W.N_LEARNERS), ks, 1.0, b.rng)
    bad = [f for f in a.__dataclass_fields__ if isinstance(getattr(a, f), np.ndarray) and not np.array_equal(getattr(a, f), getattr(b, f), equal_nan=True)]
    bad += [] if a.rng.bit_generator.state == b.rng.bit_generator.state else ["rng"]
    return bad


def build(seed=0):
    global NC, RT, PERS
    w = _build(seed)
    if "w" not in MAIN:
        MAIN["w"] = w; NC = w.cls.max() + 1
        RT = np.clip(T_rng.normal(0.65, 0.14, size=NC), 0.30, 0.85)
        PERS = E_rng.standard_normal((W.N_LEARNERS, W.N_DOMAINS))
        LOG["dose"] = np.zeros((W.N_LEARNERS, W.N_DOMAINS))
    return w


def observe(w, d, m):
    e = np.sqrt(0.7) * PERS[:, d] + np.sqrt(0.3) * E_rng.standard_normal(W.N_LEARNERS)
    mh = np.empty_like(m)
    for c in range(NC):
        s = w.cls == c
        r = RT[c]; ec = (e[s] - e[s].mean()) / (e[s].std() + 1e-12)
        mh[s] = m[s].mean() + r * (m[s] - m[s].mean()) + np.sqrt(1 - r ** 2) * m[s].std() * ec
    return mh


def school_day(w, extra=None):
    if w is not MAIN.get("w") or ARM == "null":
        return _day(w, extra)
    day = w.day
    for d, idx in PEND.pop(day, {}).items():
        q = min(W.PER_DOMAIN - 1, day // W.DAYS_PER_COMP)
        lesson_body(w, idx, [W.comp(d, q)], GAIN, C_rng, LAM, intro=False)
        LOG["dose"][idx, d] += 1; LOG["n"] += len(idx)
    PEND["today"] = PEND.get(day + 0.5, {})
    out = _day(w, extra)
    q = min(W.PER_DOMAIN - 1, day // W.DAYS_PER_COMP); t = day - q * W.DAYS_PER_COMP
    nxt = day + 1
    if day % 5 == 4 and t >= 5 and nxt % W.DAYS_PER_COMP and nxt < W.SCHOOL_DAYS and nxt != W.SUMMER_AT:
        plan = {}
        for d in W.TAUGHT:
            m = expected_correct(w, np.arange(W.N_LEARNERS), W.comp(d, q))
            low = observe(w, d, m) < THETA
            if ARM == "open":
                pick = np.zeros(W.N_LEARNERS, bool)
                for c in range(NC):
                    s = np.flatnonzero(w.cls == c); n = int(low[s].sum())
                    pick[C_rng.choice(s, n, replace=False)] = True
                low = pick
            plan[d] = np.flatnonzero(low)
        PEND[nxt] = plan; PEND[nxt + 0.5] = plan
    return out


def attempt(w, idx, d, *a, **k):
    if w is MAIN.get("w") and ARM != "null":
        today = PEND.get("today", {})
        if d in today and len(today[d]):
            disp = np.isin(idx, today[d])
            if disp.any():
                y = np.zeros(len(idx), bool)
                ks, ec = a[0], a[1]
                kk = dict(k)
                sup = kk.pop("support", None); tau = kk.pop("tau", None)
                for m_, learn in ((~disp, True), (disp, False)):
                    if m_.any():
                        y[m_] = _att(w, idx[m_], d, ks[m_], ec[m_], *a[2:], learn=learn, log=learn,
                                     tau=None if tau is None else tau[m_], support=None if sup is None else sup[m_], **kk)
                return y
    return _att(w, idx, d, *a, **k)


def choose(w, idx, d, *a, **k):
    ks, ec = _choose(w, idx, d, *a, **k)
    if w is MAIN.get("w") and d == W.MATHS:
        q = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP); kc = W.comp(d, q)
        old = (ks >= 0) & (ks < kc)
        old |= np.array([e >= 0 and kc not in w.hyper[e][1] for e in ec], bool)
        today = PEND.get("today", {}).get(d, np.array([], int))
        old |= np.isin(idx, today)  # displaced slots: corrective time, review of content already introduced
        y = int(w.day >= W.SUMMER_AT); LOG["rev"][y][0] += int(old.sum()); LOG["rev"][y][1] += len(idx)
    return ks, ec


def v5b(lg, w, pre, post):
    cap.update(pre=pre.copy(), post=post.copy(), cls=w.cls.copy(), b=w.b.copy())
    return _v5b(lg, w, pre, post)


if ARM == "check":
    print("restatement of lessons(): differing fields", restatement_check()); sys.exit()
W.build, W.school_day, W.attempt, W.choose, P.v5b_patterns = build, school_day, attempt, choose, v5b
sys.argv = ["patterns.py", "--seed", str(SEED)]
with contextlib.redirect_stdout(io.StringIO()):
    P.main()
outp = Path("out", f"patterns-{P.VERSION}-seed{SEED}.json")
stats = json.loads(outp.read_text())["stats"]; outp.unlink(missing_ok=True)
pre, post, cls = cap["pre"], cap["post"], cap["cls"]
c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
dose = LOG["dose"][:, W.MATHS]
res = {"cseed": os.environ.get("CSEED", "0"), "arm": ARM, "lam": LAM, "gain": GAIN, "theta": THETA, "post_mean": float(post.mean()), "post_sd": float(post.std()),
       "pre_mean": float(pre.mean()), "P8a": stats["P8_pre_post"], "P8b": stats["P8_pre_gain"], "k": float(post.std() / pre.std()),
       "rev_y1": LOG["rev"][0][0] / LOG["rev"][0][1], "rev_y2": LOG["rev"][1][0] / LOG["rev"][1][1],
       "maths_correctives_per_learner": float(dose.mean()), "share_ever": float((dose > 0).mean()),
       "r_dose_pre": c(dose, pre) if dose.std() > 0 else None,
       "far": stats.get("SIG_far"), "P13": stats.get("P13_summer_loss"), "P2a": stats.get("P2_achievement"),
       "P1_share": stats.get("P1_share"), "C4S_bottom": stats.get("C4S_bottom")}
print(json.dumps(res))
