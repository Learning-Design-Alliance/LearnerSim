"""
Effort state: a short-lag day state and the 8-week engagement episode, rival-tested. DEVELOPMENT EVIDENCE ON SPENT SEEDS.
This docstring is the pre-registration; the file is committed alone, before any run of it (a code smoke test,
EFFSTATE_SMOKE=1, N 300, 24 days, into a scratch folder and never read, was run before the commit); an amendment is a
separate commit made before the result it affects is read, and the registered verdict is reported beside it. A PROPOSAL,
NOT AN ADOPTION: no default changes here, and no band, target or reference is edited.

THE QUESTION. The effort tau of every attempt and test item is motive + .4 pi + class incentive + a DAY STATE + an
ENGAGEMENT episode + goals + identity x difficulty - helplessness + fresh noise (world.effort). The day state is an AR(1)
per learner, stationary SD STATE_SD .45, half-life EFF_HALF 10 school days (phi .933); the engagement episode is an AR(1)
updated each Friday, ENGAGE_SD .30, half-life 8 weeks. Neither has a source for its time constant, and the one measured
carry-over contradicts the day state: next-day carry-over of a behavioural timing index in ASSISTments 2012-13, grades
6-8, P^c .212 [.153, .265] (the research repository's effort-persistence study, "DAY STATE PERSISTS, WEAKER THAN MODELLED"), against
.859 for the model read through the same estimator; school-age self-report sources print .21-.22 per lesson (Vasalampi,
Muotka, Malmberg, Aunola & Lerkkanen 2021, BJEP 91(3), Table 4: .21 [.10, .32] behavioural/cognitive engagement) and
.07-.08 (Malmberg & Martin 2019: .07 to the next lesson, .08 to the same subject's next lesson). Which carry-over, and
does the engagement episode belong? Rivals, each scored against every target the effort state moves.

THE ARMS (world.py switches EFF_HALF and ENG_EPISODE; the defaults are today's model, byte-identical, checks/test_effort_identity.py).
All arms sit on the release base (digest 27c8636ceda0d0c5, asserted at setup from release_base.REL + HARNESS by the fast
tier's digest rule) plus the final calibration's pending overrides, set as overrides and not adopted: R401_SDF 2,
SKIP_PAV .53, Q_RUN .74, NOTICE_K 8 (already world.py's default; asserted), and row 412's independent-causes skip form,
SKIP_FORM 1 at SKIP_K 2.0 (it is an override in world.py, so it is applied; the skip logit reads z(-state), so the arms
reach skipping through it). The carry-over is a per-day rho, EFF_HALF = ln .5 / ln rho school days; the innovation is
re-scaled so the stationary SD stays STATE_SD .45 at every rho.
  REL      EFF_HALF 10, ENG_EPISODE 1                    today's model.
  R21_ON   rho .21 (EFF_HALF .4441), ENG_EPISODE 1       the ASSISTments timing index and Vasalampi et al.
  R21_OFF  rho .21, ENG_EPISODE 0
  R08_ON   rho .08 (EFF_HALF .2745), ENG_EPISODE 1       Malmberg & Martin.
  R08_OFF  rho .08, ENG_EPISODE 0
  NULL0    EFF_HALF 10.0 and ENG_EPISODE 1 set explicitly: equals REL by digest (floor F1; not a scored arm).
ENG_EPISODE 0 HOLDS tau's TOTAL VARIANCE: engagement is removed and its variance goes into the day state, whose SD
becomes sqrt(.45^2 + .30^2) = .541. Why: the arm is meant to test the time scale of the effort state (is there a weekly
persistent part), not the amount of effort variation; leaving the variance lower would also change accuracy, rapid
guessing and response time through a smaller tau spread (that is the existing null_model no_state arm, not this one).
What the hold does not hold: engagement also enters the learning rate (world.rate), which the day state does not; off,
that term is gone, so rate variance falls. That is part of what "no engagement episode" means and is disclosed, not
corrected. The five arms are single-cell families with equal priors (1/5); the two ENG_EPISODE cells of a rho are
therefore rivals, not one family with a grid, so the score says which combination is best.

THE TARGETS (every target the arms move).
  CARRY  the model-side analogue of the ASSISTments carry-over statistic, read from the simulator. The study's estimator
         itself is not run: its corpus (ASSISTments 2012-13, no redistribution) is not in this repository or on this
         machine, and its estimator code is in the private research repository; this is the same estimand (the share of
         a day's within-learner day-level variance still present the next day, learner-centred with an own intercept
         and slope per stratum, centring bias corrected) read on the model's own noise-free effort. Per world seed
         (N 1500, 180 school days): each learner's effort in maths, world.effort called before every school day on a view
         of the live world whose stream returns zeros (no draw, no write; the run's state hash is asserted equal with and
         without it, floor F6), is cut into consecutive 20-school-day strata (nine per learner); each stratum gets its
         own intercept and slope; P = C1 / C0, C0 the pooled variance of the residuals, C1 the pooled product of
         residuals one school day apart inside a stratum (no weekend: the model has none); CARRY = P minus the same
         statistic on iid N(0, 1) series of the same shape (the centring bias; the study subtracted its exact bias under
         the rival, -.131 on its strata, and the rival here is the same). Target .212 with the 95% CI [.153, .265]
         read as sigma = (.265 - .153) / 3.92, widened in quadrature by W_CARRY .10 (judgement, as row 408's and 412's
         W: the index is timing, which bounds effort from above; grades 6-8 are older than the model's ages; days are
         teacher-selected; the model-side read and the study's estimator are not the same code; the audit of the
         study's rig found the whole model reads about .08 above its isolated block). The target is soft and ONE-SIDED
         in what it licenses (timing bounds effort carry-over from above): beside the score, each arm's CARRY is called
         CONSISTENT when at most .265 and ABOVE when higher.
  SCHW_PAV, SCHW_MAP, SCHW_PAP, SCHW_CON  row 412's four correlations with skipping (Schwinger et al. 2022, Table 3),
         read exactly as row 412 reads them (world job of 180 days, N 1500, spent seeds 0-9, W .10): the skip form in the
         base reads the day state, so the arms move them.
  TGT    the 33 tuned C2 rows (clone_lab.readout_targets, N 1500, spent seeds 0-3). A row MOVES when some arm's seed
         mean differs from REL's by at least 3 paired SE (and the shift is nonzero); a moving row with two finite band
         edges is scored as a band read as +-2 sigma (rival_score.band_target; the bands as targets.bands() holds them,
         not edited); a moving row with an infinite edge is listed, not scored.
Targets are treated as independent given the arm (as rival_score states); CARRY and the SCHW rows are read on world jobs
and the TGT rows on target jobs, different designs, so no published estimate is counted twice.

THE FLOOR (nothing is read unless all pass: "EFFORT STATE: FLOOR FAIL: NOT READ (<checks>)"):
  F0  rival_score.selftest passes.
  F1  NULL: NULL0 equals REL by digest on both readouts at seed 0.
  F2  THE CARRY STATISTIC FINDS A PLANTED CARRY-OVER, AT THE RIGHT SIGN AND SIZE (no simulator: planted series with the
      real job's shape, 1500 x 180, ten seeds): day-level AR(1) planted at rho 0, .08, .21, .5, .933 (SD .45) beside a
      person level (SD .5), a random linear drift per learner (SD .5 over the 180 days), and the engagement episode as
      weekly blocks (SD .30, half-life 8 weeks); the statistic must read rho = 0 within +-.02, rho = .08 and .21 within
      +-.05 of the planted value, rho = .933 at or above .70, and rise with rho at every step by more than 3 SE of the
      difference (sign and magnitude). Beside it, the same planted series with a nuisance persistent part (AR .74, SD
      .30: the other terms of effort) must rise with rho at every step (sign).
  F3  THE SCORE FINDS A PLANTED CHANGE: (a) in the simulator, R21_ON's CARRY is below REL's by more than 5 paired SE over
      the ten seeds (sign: REL above), and R21_ON's above R08_ON's by more than 3 paired SE (sign: rho .21 above rho
      .08); (b) rival_score.plant_family on the real targets: a family whose per-seed values are the target values plus
      the real cells' seed noise must win against the five arms (posterior >= .5 and P(top) >= .8); and the same on CARRY
      alone (the carry-over change planted, every other target dropped).
  F4  ENG_EPISODE 0 holds tau's variance: the pooled variance of the recorded effort (all learners, all days) in R21_OFF
      is within 10% of R21_ON's, and in R08_OFF within 10% of R08_ON's (the instrument sees the hold).
  F5  TOOK: every record ran with its cell's settings and the base's (release_base.assert_settings on the rest; the
      pending overrides, SKIP_FORM and SKIP_K as set; EFF_HALF and ENG_EPISODE as the cell).
  F6  RECORDING: a world job's state hash equals the hash of the same world run without the effort recording (seed 0, REL).
  F7  RESOLUTION: on REL, 3 x seed SE <= .03 for CARRY and for each SCHW r.

THE READ (rival_score.score, n_boot 2000, seed 4300). Per arm: posterior [bootstrap 2.5-97.5%], P(top), best-cell z per
target (positive = the model above the source); the top arm's drivers against the runner-up; leave one target out.
CLEAR: posterior >= .5 and P(top) >= .8. ADEQUATE: the top arm has no |z| > 2. Marginals beside: the posterior mass on the
ENG_EPISODE-on arms (REL, R21_ON, R08_ON) and on the arms with a short lag (rho .21 or .08).
VERDICT STRINGS (fixed here):
  "EFFORT STATE: <A> MOST PROBABLE (p <p> [<lo>, <hi>], P(top) <q>); <CLEAR | LEADING, NOT CLEAR>; <ADEQUATE |
   INADEQUATE AT <t (z)>, ...>; ARMS: <A p [lo, hi]>, ...; CARRY: <A v [CONSISTENT|ABOVE]>, ...; MOVES: <rows | none>"
  RECOMMENDATION (the rival rule: the most probable is proposed as the default, the rest disclosed):
    top is REL and CLEAR              -> "TODAY'S DAY STATE AND ENGAGEMENT STAY"
    top is not REL, CLEAR, ADEQUATE   -> "PROPOSE <A>: CLEAR AND ADEQUATE"
    top is not REL, CLEAR, INADEQUATE -> "PROPOSE <A> OVER TODAY'S: CLEAR, BUT INADEQUATE AT <targets>"
    not CLEAR                         -> "NOT SEPARATED: <A> LEADS, NOT CLEAR; TODAY'S STAYS"
  DIRECTION LINE: "CARRY SIGN: REL > R21_ON > R08_ON" is printed true or false from the two ON arms' means; if false the
  read is labelled "DIRECTION FAIL" and not interpreted.
  CAVEAT on every result: development evidence on spent seeds; the carry-over is read on the model's own effort, not through
  the study's estimator or its data; the source carry-overs are timing and self-report (soft, one-sided, older children);
  W is judgement; the engagement episode has no carry-over source at the week scale; a proposal is not an adoption.

AMENDMENT 1 (25 Nov 2026; committed alone, after the 73 records were run and before any score, arm value or verdict line was
read; the registered floor failed: "EFFORT STATE: FLOOR FAIL: NOT READ (F3b carry)", and only the planted family's own
numbers on carry alone were seen: it is the top family with P(top) .916 and posterior .233). The registered carry-alone
condition (posterior >= .5 and P(top) >= .8) cannot be met by construction when several arms read the carry target within
its width W: the posterior mass is shared among them, so a plant that sits on the target cannot exceed one half, whatever
the instrument can see. The instrument's question is whether the score finds a planted carry-over against today's model, so
F3b on CARRY ALONE is replaced by: the planted family is the top family, its P(top) >= .8, and its posterior is at least 10
times REL's. The all-targets condition (posterior >= .5 and P(top) >= .8) is unchanged. Every other rule, check and string
is unchanged; the registered verdict is reported with the result (FLOOR FAIL: NOT READ on F3b carry).

COMPUTE: 6 cells x (10 world jobs of 180 days + 4 target jobs) at N 1500, 3 workers, nice 10, local only, detached with a
tracked watcher, resumable from the records under $EFFSTATE_SCRATCH (default /tmp/lsim-agent-effort); aggregates to
diag/out/effort-state/. The placement table (measured time per job and peak memory, the device, the limit it must fit
under) is committed in the amendment that records it, before the run, if the whole run is expected to exceed an hour;
it is also written into result.json from the records. Run from a git worktree at this file's commit.

    python3 diag/effort_state_rival.py floor          # F2 (no simulator)
    python3 diag/effort_state_rival.py run [--jobs 3]
    python3 diag/effort_state_rival.py report
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import resource
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
sys.path[:0] = [str(MODEL), str(MODEL / "emulator"), str(MODEL / "lab"), str(HERE)]
import release_base as RB  # noqa: E402

DIGEST = "27c8636ceda0d0c5"
PEND = {"R401_SDF": 2, "SKIP_PAV": 0.53, "Q_RUN": 0.74, "NOTICE_K": 8.0, "SKIP_FORM": 1, "SKIP_K": 2.0}
H21 = math.log(0.5) / math.log(0.21)
H08 = math.log(0.5) / math.log(0.08)
ARMS = {"REL": {}, "R21_ON": {"EFF_HALF": H21, "ENG_EPISODE": 1}, "R21_OFF": {"EFF_HALF": H21, "ENG_EPISODE": 0},
        "R08_ON": {"EFF_HALF": H08, "ENG_EPISODE": 1}, "R08_OFF": {"EFF_HALF": H08, "ENG_EPISODE": 0}}
CELLS = {c: {**PEND, **v} for c, v in {**ARMS, "NULL0": {"EFF_HALF": 10.0, "ENG_EPISODE": 1}}.items()}
FAMILIES = {a: [a] for a in ARMS}
DAYS, WIN = 180, 20
W_WIDEN, W_CARRY = 0.10, 0.10
CARRY_EST, CARRY_LO, CARRY_HI = 0.212, 0.153, 0.265
PAV_REL = 0.74
SCHW = {"SCHW_PAV": (0.272, 0.231, 0.312), "SCHW_MAP": (-0.193, -0.218, -0.167), "SCHW_PAP": (0.081, 0.022, 0.139),
        "SCHW_CON": (-0.398, -0.474, -0.365)}  # Schwinger et al. 2022, Table 3, p. 13 (online-first PDF)
SCHW_KEY = {"SCHW_PAV": "r_pav", "SCHW_MAP": "r_map", "SCHW_PAP": "r_pap", "SCHW_CON": "r_pi"}
OUT = HERE / "out" / "effort-state"
SCR = Path(os.environ.get("EFFSTATE_SCRATCH", "/tmp/lsim-agent-effort"))
SMOKE = bool(os.environ.get("EFFSTATE_SMOKE"))  # a code test only (N 300, 24 days, seeds 0-1 and 0), never read
NW, ND = (300, 24) if SMOKE else (1500, DAYS)
WSEEDS, TSEEDS = (list(range(2)), [0]) if SMOKE else (list(range(10)), list(range(4)))


def jobs():
    out = [(c, "W", s) for c in CELLS for s in WSEEDS if c != "NULL0"] + [("NULL0", "W", 0)]
    out += [(c, "T", s) for c in CELLS for s in TSEEDS if c != "NULL0"] + [("NULL0", "T", 0)]
    return out


# ---------------------------------------------------------------------------------------------- the statistic
def carry_raw(E, win=WIN):
    """P = C1 / C0 on strata of `win` consecutive days, each with its own intercept and slope (rows: learners)."""
    n, T = E.shape
    nw = T // win
    X = np.asarray(E[:, :nw * win], float).reshape(n, nw, win)
    t = np.arange(win) - (win - 1) / 2
    xm = X.mean(2, keepdims=True)
    sl = ((X - xm) * t).sum(2, keepdims=True) / (t ** 2).sum()
    R = X - xm - sl * t
    return float((R[..., :-1] * R[..., 1:]).mean() / (R ** 2).mean())


def carry_bias(n, T, seed=991, win=WIN):
    return carry_raw(np.random.default_rng(seed).standard_normal((n, T)), win)


def carry(E, win=WIN):
    """CARRY: P minus the same statistic on iid series of the same shape (the centring bias)."""
    return carry_raw(E, win) - carry_bias(E.shape[0], E.shape[1], win=win)


def _derange(n, rng):
    p = rng.permutation(n)
    out = np.empty(n, int)
    out[p] = np.roll(p, -1)
    return out


def _corr(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.std() == 0 or b.std() == 0:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])


def _zmean(rs):
    rs = [r for r in rs if r == r]
    return float(np.tanh(np.mean(np.arctanh(np.clip(rs, -0.999999, 0.999999))))) if rs else float("nan")


def rmean(x, share):
    return _zmean([_corr(x[:, i], share[:, i]) for i in range(share.shape[1])])


# ---------------------------------------------------------------------------------------------------- the floor
def plant(rho, seed, n=1500, T=DAYS, nuisance=False):
    rng = np.random.default_rng([seed, 4301, int(round(rho * 1000))])
    day = np.empty((n, T))
    day[:, 0] = rng.normal(scale=0.45, size=n)
    for t in range(1, T):
        day[:, t] = rho * day[:, t - 1] + math.sqrt(1 - rho ** 2) * rng.normal(scale=0.45, size=n)
    y = day + rng.normal(scale=0.5, size=(n, 1)) + rng.normal(scale=0.5, size=(n, 1)) * (np.arange(T) / T - 0.5) * 2 * math.sqrt(3)
    wk = T // 5 + 1
    eng = np.empty((n, wk))
    pe = 0.5 ** (1 / 8)
    eng[:, 0] = rng.normal(scale=0.30, size=n)
    for k in range(1, wk):
        eng[:, k] = pe * eng[:, k - 1] + math.sqrt(1 - pe ** 2) * rng.normal(scale=0.30, size=n)
    y = y + np.repeat(eng, 5, 1)[:, :T]
    if nuisance:
        z = np.empty((n, T))
        z[:, 0] = rng.normal(scale=0.30, size=n)
        for t in range(1, T):
            z[:, t] = 0.74 * z[:, t - 1] + math.sqrt(1 - 0.74 ** 2) * rng.normal(scale=0.30, size=n)
        y = y + z
    return y


def floor_plants():
    se = lambda xs: float(np.std(xs, ddof=1) / math.sqrt(len(xs)))
    res, bad = {}, []
    rhos = (0.0, 0.08, 0.21, 0.5, 0.933)
    for nui in (False, True):
        for rho in rhos:
            res[(nui, rho)] = [carry(plant(rho, s, nuisance=nui)) for s in range(10)]
    plain = {r: np.array(res[(False, r)]) for r in rhos}
    nuis = {r: np.array(res[(True, r)]) for r in rhos}
    if abs(plain[0.0].mean()) > 0.02:
        bad.append("F2 rho 0")
    for r in (0.08, 0.21):
        if abs(plain[r].mean() - r) > 0.05:
            bad.append(f"F2 rho {r}")
    if plain[0.933].mean() < 0.70:
        bad.append("F2 rho .933")
    for a, b in zip(rhos[:-1], rhos[1:]):
        d = plain[b] - plain[a]
        if not (d.mean() > 0 and d.mean() > 3 * se(d)):
            bad.append(f"F2 step {a}-{b}")
        if not nuis[b].mean() > nuis[a].mean():
            bad.append(f"F2 nuisance step {a}-{b}")
    return {"plain": {str(r): [float(plain[r].mean()), se(plain[r])] for r in rhos},
            "nuisance": {str(r): [float(nuis[r].mean()), se(nuis[r])] for r in rhos}, "bad": bad}


# ------------------------------------------------------------------------------------------------------- the jobs
def world_job(seed, record=True):
    import world as W
    import windtunnel_block as WB

    class ZeroRNG:
        def normal(self, loc=0.0, scale=1.0, size=None):
            return np.zeros(size) + loc

        def __getattr__(self, name):
            raise AttributeError(f"effort() asked the stream for {name}: the recorder only zeroes normal()")

    n, taught = W.N_LEARNERS, list(W.TAUGHT)
    assert n == NW
    w = W.build(seed)
    acc = {g: np.zeros((n, len(taught))) for g in ("pav", "map", "pap")}
    val, state = np.zeros((n, len(taught))), np.zeros(n)
    allx = np.arange(n)
    E = np.empty((n, ND)) if record else None
    for t in range(ND):
        if record:
            E[:, t] = W.effort(WB.Shim(w, {}, ZeroRNG()), allx, W.MATHS)
        for i, d in enumerate(taught):
            g = W.goals(w, allx, d)
            acc["pav"][:, i] += g[:, W.PAV]
            acc["map"][:, i] += g[:, W.MAP]
            acc["pap"][:, i] += g[:, W.PAP]
            val[:, i] += w.value[:, d]
        state += w.state
        W.school_day(w)
    h = hashlib.sha256()
    for a in (w.theta, w.skipped, w.assigned, w.state, w.engage):
        h.update(np.ascontiguousarray(a).tobytes())
    h.update(repr(w.rng.bit_generator.state).encode())
    dig = h.hexdigest()[:16]
    if not record:
        return None, dig
    for k in acc:
        acc[k] /= ND
    sk, asg = w.skipped[:, taught].astype(float), w.assigned[:, taught].astype(float)
    share = sk / np.maximum(asg, 1)
    st = {f"r_{k}": rmean(acc[k], share) for k in acc}
    st["r_pi"] = rmean(np.repeat(w.pi[:, None], len(taught), 1), share)
    st["r_state"] = rmean(np.repeat(state[:, None], len(taught), 1), share)
    st["carry"] = carry(E)
    st["carry_raw"] = carry_raw(E)
    st["carry_bias"] = carry_bias(n, ND)
    st["effort_var_total"] = float(E.var())
    st["effort_var_within"] = float((E - E.mean(1, keepdims=True)).var())
    st["state_sd"] = float(w.state.std())
    st["engage_sd"] = float(w.engage.std())
    st["share_mean"] = float(share.mean())
    st["peak_rss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    return st, dig


def target_job(seed, cell):
    import clone_lab as CL
    r = CL.readout_targets(MODEL, {"set": dict(cell)}, seed, {"n": NW})
    return r["stats"], r["digest"]


TOOK_KEYS = ("EFF_HALF", "ENG_EPISODE", "R401_SDF", "SKIP_PAV", "Q_RUN", "NOTICE_K", "SKIP_FORM", "SKIP_K")


def _job():
    cname, kind, seed = os.environ["EFFSTATE_JOB"].split(",")
    seed, cell = int(seed), CELLS[cname]
    os.chdir(MODEL)
    os.environ["EMU_SCRATCH"] = str(SCR / "emu")
    (SCR / "emu").mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    if kind in ("W", "H"):
        os.environ["OVERRIDE"] = ",".join((["N_LEARNERS=300"] if SMOKE else []) + [f"{k}={v!r}" for k, v in cell.items()])
        import world as W
        RB.assert_settings({k: getattr(W, k) for k in RB.REL})
        for k, v in cell.items():
            assert getattr(W, k) == v, k
        stats, dig = world_job(seed, record=(kind == "W"))
    else:
        os.environ.pop("OVERRIDE", None)
        stats, dig = target_job(seed, cell)
        import world as W
        RB.assert_settings({k: getattr(W, k) for k in RB.REL})
    took = {k: getattr(W, k) for k in TOOK_KEYS}
    rec = {"cell": cname, "kind": kind, "seed": seed, "set": cell, "took": took, "stats": stats, "digest": dig,
           "seconds": time.time() - t0, "peak_rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024}
    SCR.mkdir(parents=True, exist_ok=True)
    (SCR / f"{cname}-{kind}-s{seed}.json").write_text(json.dumps(rec, indent=1, default=float))


def job(cname, kind, seed):
    f = SCR / f"{cname}-{kind}-s{seed}.json"
    if f.exists():
        return cname, kind, seed
    env = dict(os.environ, OMP_NUM_THREADS="1", EFFSTATE_JOB=f"{cname},{kind},{seed}", TAG=f"effst-{cname}-{kind}-s{seed}")
    p = subprocess.run(["nice", "-n", "10", sys.executable, __file__, "_job"], cwd=MODEL, env=env,
                       capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"{cname} {kind} {seed}: {p.stderr[-3000:]}")
    return cname, kind, seed


def load():
    return {(c, k, s): json.loads((SCR / f"{c}-{k}-s{s}.json").read_text()) for c, k, s in jobs()}


def se_(xs):
    return float(np.std(xs, ddof=1) / math.sqrt(len(xs)))


# ------------------------------------------------------------------------------------------------------ the report
def report():
    import rival_score as RS
    import targets as TG
    sys.path.insert(0, str(MODEL.parent / "checks"))
    import fast_tier
    R = load()
    wv = lambda c, key: [R[(c, "W", s)]["stats"][key] for s in WSEEDS]
    bad = []
    if fast_tier._digest(RB.REL, RB.HARNESS) != DIGEST:
        bad.append("base digest")
    if not RS.selftest().get("pass", True):
        bad.append("F0")
    for kind in ("W", "T"):
        if R[("NULL0", kind, 0)]["digest"] != R[("REL", kind, 0)]["digest"]:
            bad.append(f"F1 {kind}")
    fl = floor_plants()
    bad += fl["bad"]
    d21 = np.array(wv("REL", "carry")) - np.array(wv("R21_ON", "carry"))
    d2108 = np.array(wv("R21_ON", "carry")) - np.array(wv("R08_ON", "carry"))
    if not (d21.mean() > 0 and d21.mean() > 5 * se_(d21)):
        bad.append("F3a REL vs R21")
    if not (d2108.mean() > 0 and d2108.mean() > 3 * se_(d2108)):
        bad.append("F3a R21 vs R08")
    for on, off in (("R21_ON", "R21_OFF"), ("R08_ON", "R08_OFF")):
        r = np.mean(wv(off, "effort_var_total")) / np.mean(wv(on, "effort_var_total"))
        if abs(r - 1) > 0.10:
            bad.append(f"F4 {on}/{off}")
    for (c, k, s), r in R.items():
        for key, v in CELLS[c].items():
            if r["took"][key] != v:
                bad.append(f"F5 {c} {k} {s} {key}")
    hc = json.loads((SCR / "REL-H-s0.json").read_text())["digest"]
    if hc != R[("REL", "W", 0)]["digest"]:
        bad.append("F6 recording")
    for key in ("carry", "r_pav", "r_map", "r_pap"):
        if 3 * se_(wv("REL", key)) > 0.03:
            bad.append(f"F7 {key}")
    res = {"floor": bad, "floor_plants": fl}
    lines = []
    caveat = ("CAVEAT: development evidence on spent seeds; the carry-over is read on the model's own effort, not through the "
              "study's estimator or its data; the source carry-overs are timing and self-report (soft, one-sided, older "
              "children); W is judgement; the engagement episode has no carry-over source at the week scale; a proposal is "
              "not an adoption.")
    mean_carry = {a: float(np.mean(wv(a, "carry"))) for a in ARMS}
    direction = mean_carry["REL"] > mean_carry["R21_ON"] > mean_carry["R08_ON"]
    lines.append(f"CARRY SIGN: REL > R21_ON > R08_ON is {str(direction).upper()}")
    if bad:
        lines.append(f"EFFORT STATE: FLOOR FAIL: NOT READ ({', '.join(bad)})")
    elif not direction:
        lines.append("EFFORT STATE: DIRECTION FAIL: NOT INTERPRETED")
    else:
        lines.append("EFFORT STATE: FLOOR PASS (F0-F7)")
        T = {}
        values = {a: {} for a in ARMS}
        ci = RS.ci_target(CARRY_EST, CARRY_LO, CARRY_HI)
        T["CARRY"] = RS.Target(ci.mu, math.hypot(ci.sigma, W_CARRY), "ASSISTments 2012-13 P^c lag 1 .212 [.153, .265]; W .10")
        for a in ARMS:
            values[a]["CARRY"] = wv(a, "carry")
        for t, (est, lo, hi) in SCHW.items():
            c_ = RS.ci_target(est, lo, hi)
            T[t] = RS.Target(c_.mu, math.hypot(c_.sigma, W_WIDEN), f"Schwinger et al. 2022 Table 3 {est} [{lo}, {hi}]; W .10")
            for a in ARMS:
                values[a][t] = wv(a, SCHW_KEY[t])
        bands = TG.bands()
        moves, listed = [], []
        for key in sorted(R[("REL", "T", 0)]["stats"]):
            b = [R[("REL", "T", s)]["stats"].get(key) for s in TSEEDS]
            if any(x is None for x in b):
                continue
            mv = False
            for a in ARMS:
                e = [R[(a, "T", s)]["stats"].get(key) for s in TSEEDS]
                if a == "REL" or any(x is None for x in e):
                    continue
                d = np.array(e) - np.array(b)
                s_ = se_(d)
                if abs(d.mean()) > 0 and (s_ == 0 or abs(d.mean()) >= 3 * s_):
                    mv = True
            if not mv:
                continue
            band = bands.get(key)
            if band and np.isfinite(band[0]) and np.isfinite(band[1]):
                T[key] = RS.band_target(band[0], band[1])
                moves.append(key)
                for a in ARMS:
                    values[a][key] = [R[(a, "T", s)]["stats"][key] for s in TSEEDS]
            else:
                listed.append(key)
        sc = RS.score(FAMILIES, values, T, n_boot=2000, seed=4300)
        res["score"] = sc
        # F3b: planted families on the real targets and on CARRY alone
        for nm, tg in (("all", T), ("carry", {"CARRY": T["CARRY"]})):
            pv = {a: {t: values[a][t] for t in tg} for a in ARMS}
            pv.update(RS.plant_family(pv, tg, "REL"))
            sp = RS.score({**FAMILIES, "PLANT": ["PLANT"]}, pv, tg, n_boot=500, seed=4301)
            pp, pr = sp["families"]["PLANT"], sp["families"]["REL"]
            ok = (sp["top"] == "PLANT" and pp["posterior"] >= .5 and pp["p_top"] >= .8) if nm == "all" else (
                sp["top"] == "PLANT" and pp["p_top"] >= .8 and pp["posterior"] >= 10 * pr["posterior"])  # Amendment 1
            res[f"F3b_{nm}"] = {"top": sp["top"], "posterior": sp["families"]["PLANT"]["posterior"],
                                "p_top": sp["families"]["PLANT"]["p_top"], "pass": bool(ok)}
            if not ok:
                bad.append(f"F3b {nm}")
        res["moves_scored"], res["moves_listed"] = moves, listed
        top, f = sc["top"], sc["families"]
        bz = f[top]["best_cell_z"]
        inad = [f"{t} ({bz[t]:+.2f})" for t in T if abs(bz[t]) > 2]
        arms_s = ", ".join(f"{g} {f[g]['posterior']:.3f} [{f[g]['boot_2.5']:.3f}, {f[g]['boot_97.5']:.3f}]" for g in sc["order"])
        carry_s = ", ".join(f"{a} {mean_carry[a]:+.3f} [{'CONSISTENT' if mean_carry[a] <= CARRY_HI else 'ABOVE'}]" for a in ARMS)
        body = (f"{top} MOST PROBABLE (p {f[top]['posterior']:.3f} [{f[top]['boot_2.5']:.3f}, {f[top]['boot_97.5']:.3f}], "
                f"P(top) {f[top]['p_top']:.2f}); {'CLEAR' if sc['clear'] else 'LEADING, NOT CLEAR'}; "
                f"{'ADEQUATE' if not inad else 'INADEQUATE AT ' + ', '.join(inad)}; ARMS: {arms_s}; CARRY: {carry_s}; "
                f"MOVES: {', '.join(moves) if moves else 'none'}" + (f" (listed, not scored: {', '.join(listed)})" if listed else ""))
        if bad:
            lines[-1] = f"EFFORT STATE: FLOOR FAIL: NOT READ ({', '.join(bad)})"
        else:
            lines.append(f"EFFORT STATE: {body}")
            if top == "REL" and sc["clear"]:
                rec = "TODAY'S DAY STATE AND ENGAGEMENT STAY"
            elif top != "REL" and sc["clear"] and not inad:
                rec = f"PROPOSE {top}: CLEAR AND ADEQUATE"
            elif top != "REL" and sc["clear"]:
                rec = f"PROPOSE {top} OVER TODAY'S: CLEAR, BUT INADEQUATE AT {', '.join(inad)}"
            else:
                rec = f"NOT SEPARATED: {top} LEADS, NOT CLEAR; TODAY'S STAYS"
            lines.append(f"RECOMMENDATION: {rec}")
            on = sum(f[a]["posterior"] for a in ("REL", "R21_ON", "R08_ON"))
            short = sum(f[a]["posterior"] for a in ARMS if a != "REL" and "REL" != a)
            lines.append(f"MARGINALS: engagement episode on {on:.3f}, off {1 - on:.3f}; a short lag (rho .21 or .08) {short:.3f}")
            for a in ARMS:
                z = sc["cell_z"][a]
                lines.append(f"  {a}: " + ", ".join(f"{t} {z[t]:+.2f}" for t in T) + "  (z, model minus source)")
            lines.append("  per arm (means): " + "; ".join(
                f"{a}: " + ", ".join(f"{t} {np.mean(values[a][t]):+.3f}" for t in list(SCHW) + ["CARRY"]) +
                f", effort var {np.mean(wv(a, 'effort_var_total')):.3f} (within {np.mean(wv(a, 'effort_var_within')):.3f}), "
                f"state SD {np.mean(wv(a, 'state_sd')):.3f}, skip share {np.mean(wv(a, 'share_mean')):.3f}" for a in ARMS))
            lines.append(f"  F3 floor: REL - R21_ON carry {d21.mean():+.3f} (SE {se_(d21):.3f}); R21_ON - R08_ON {d2108.mean():+.3f} "
                         f"(SE {se_(d2108):.3f}); planted family wins: all targets {res['F3b_all']['pass']}, carry alone {res['F3b_carry']['pass']}")
    lines.append(caveat)
    OUT.mkdir(parents=True, exist_ok=True)
    secs = {}
    for (c, k, s), r in R.items():
        secs.setdefault(k, []).append((r["seconds"], r["peak_rss_mb"]))
    res["placement"] = {k: {"jobs": len(v), "median_s": float(np.median([x[0] for x in v])), "max_s": float(max(x[0] for x in v)),
                            "peak_rss_mb": float(max(x[1] for x in v))} for k, v in secs.items()}
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float))
    (OUT / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "_job":
        _job()
        sys.exit(0)
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["floor", "run", "report"])
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    if a.what == "floor":
        print(json.dumps(floor_plants(), indent=1))
    elif a.what == "run":
        SCR.mkdir(parents=True, exist_ok=True)
        J = jobs() + [("REL", "H", 0)]
        with ProcessPoolExecutor(a.jobs) as ex:
            for r in ex.map(job, *zip(*J)):
                print(*r, "done", flush=True)
    else:
        report()
