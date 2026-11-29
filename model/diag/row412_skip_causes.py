"""
Row 412: skipping's causes. DEVELOPMENT EVIDENCE ON SPENT SEEDS. This docstring is the pre-registration; the file is
committed alone, before any run of it; an amendment is a separate commit made before the result it affects is read,
and the registered verdicts are reported beside it. A PROPOSAL, NOT AN ADOPTION: no default changes here.

THE QUESTION. Skipping assigned work in world.school_day reads the goals only: skip ~ Binomial(base, sigmoid(SKIP_BASE
+ s (SKIP_WA wa + SKIP_PAV pav - SKIP_MAP map) - BEL_SKIP (belonging - .5))), s = GOAL_SCALE GOAL_SCALE_GB (and, with
V8E2, - V8E2_SKIP value / SD). Row 408 found r(performance-avoidance, share skipped) .56-.71 at every SKIP_PAV in its
source range (.53-.94) against Schwinger et al. 2022's .272 [.231, .312], so no value of SKIP_PAV is adequate: the
correlation is high because the goals are almost the only cause of skipping in the model, and rescaling one weight
does not change that. The maintainer's account, the hypothesis to test against rivals (not adopted in advance):
performance avoidance, fatigue, interest and time pressure are related, not separate causes; a learner stops
persisting when not pursuing the goal for mastery's sake, or when the return (looking competent) is not worth the
effort required.

WHAT THE SIMULATOR CARRIES (read from world.py at this commit): the four goals (goals(): trait + state per domain;
GOAL_CORR), belonging, value (w.value, the learner's valuing of the domain, the model's nearest quantity to interest),
the persistent effort state w.state (an AR(1) with half-life STATE_HALF_LIFE school days: "fatigue, other priorities,
threat"), conscientiousness w.pi (in effort, optional practice and quitting, not in skipping), yesterday's accuracy
(the expected success). Time pressure has no state of its own in the model: NOT EXPRESSIBLE here (no rival reads it).

THE RIVALS (world.py SKIP_FORM, default 0, bit-identical; SKIP_K its one free weight; z = the cohort z-score that day):
  G  goal-only (the current form), cells SKIP_PAV .53, .6 (the base at this commit), .7047, .94 (row 408's source range).
  I  independent causes: + SKIP_K (z(-state) + z(-value) + z(-pi)) / sqrt(3): fatigue, low interest and low
     conscientiousness as causes beside the goals and unrelated to them. Cells SKIP_K .5, 1, 2.
     (Written with Table 3 in view, which scores conscientiousness too; E leaves it out, as the account does.)
  E  the expected value of doing the work (the maintainer's account): performance avoidance weighs by the expected
     failure and performance approach by the expected success (p = yesterday's accuracy), s SKIP_PAV 2 (pav (1 - p) -
     pap p) in place of s SKIP_PAV pav (the mastery and work-avoidance terms as before), and interest and fatigue weigh
     the return against the effort, + SKIP_K (z(-value) + z(-state)) / sqrt(2). Cells SKIP_K .5, 1, 2.
  I and E are read at the base's SKIP_PAV. Each family's evidence is the mean of its cells' likelihoods (rival_score),
  equal priors.

THE TARGETS. Schwinger, Trautner, Puetz, Fabianek, Lemmer, Lauermann & Wirthwein 2022, J. Educ. Psychol. 114(3),
576-596, doi:10.1037/edu0000706, Table 3 ("Average Bivariate Associations Between Antecedents and Self-Handicapping"),
p. 13 of the online-first PDF (read in this session from a copy of the published PDF, MD5 aa5dd840713e86fec5256980f038c8c3,
not committed; the same values as diag/SOURCE-CHECKS.md "Row 26"): cluster-robust mean true correlations with academic
self-handicapping, performance-avoidance goals .272 [.231, .312] (k 62, N 37,053), mastery-approach goals -.193
[-.218, -.167] (k 78), performance-approach goals .081 [.022, .139] (k 65), conscientiousness -.398 [-.474, -.365]
(k 21, N 7,150; the printed interval is not symmetric about the estimate, and is used as printed). Mapping as row 26
and row 408: self-handicapping (mostly self-reported, broader than leaving work undone) stands for the share of
assigned work skipped; the goals are the latent ones (the PALS reliability .74 beside); conscientiousness is w.pi.
Each is a printed 95% CI (half width / 1.96) widened by W .10 in quadrature (row 408's widening).
  SCHW_PAV, SCHW_MAP, SCHW_PAP, SCHW_CON: r(goal or pi, share skipped) per taught domain over the first 180 school days (goal = the mean
  of goals(w, all, d) read before each day's events; share = skipped / assigned), Fisher-z mean over the taught domains;
  N 1500; spent seeds 0-9 (row 26b's B4 readout, extended to the other two goals).
  TGT: the 33 tuned C2 rows (clone_lab.readout_targets, N 1500, seeds 0-3). A row MOVES when some cell shifts its seed
  mean from the base cell's by at least 3 paired SE; a moving row with two finite band edges is scored as a band read
  as +-2 sigma (rival_score.band_target); a moving row with an infinite edge is listed, not scored. Held-out targets are
  not read (G4_skip is not computed by either readout).

THE FLOOR (nothing is read unless all pass: "ROW 412: FLOOR FAIL: NOT READ (<checks>)"):
  F0 rival_score.selftest passes.
  F1 NULL: the cell SKIP_FORM 0 set explicitly equals the base cell by digest on both readouts at seed 0.
  F2 A PLANTED CAUSE IN A WORLD SHAPED LIKE THE REAL ONE: in cell I2 (conscientiousness planted as a cause at weight
     2/sqrt(3)) r(pi, share) is below 0 by more than 5 SE over the 10 seeds; in the base cell, where pi is not a cause,
     |r(pi, share)| <= 3 SE. And the instrument sees the dilution: I2's SCHW_PAV is below the base's by more than 3
     paired SE.
  F3 LOG PLANTS on the base's worlds: share replaced by a synthetic share with r +.27, -.19 and 0 against pav recovered
     within .03 (seed mean); pav deranged across learners, |mean r| <= .02.
  F4 TOOK: every record ran with its cell's settings and the base's (release_base.assert_settings on the rest).
  F5 RESOLUTION: on the base, 3 x seed SE <= .03 for each SCHW r.

THE READ (rival_score.score, n_boot 2000, seed 412). Per family: posterior [bootstrap 2.5-97.5%], P(top), best cell and
its z per target (positive = the model above the source); the top family's drivers against the runner-up; leave one
target out. CLEAR: posterior >= .5 and P(top) >= .8. ADEQUATE: the top family's best cell has no |z| > 2.
VERDICT STRINGS (fixed here):
  "ROW 412 STAGED (SKIP_PAV <v>): <F> MOST PROBABLE (p <p> [<lo>, <hi>], P(top) <q>); <CLEAR | LEADING, NOT CLEAR>;
   <ADEQUATE | INADEQUATE AT <t (z)>, ...>; BEST CELL <c>; RIVALS: <F p [lo, hi]>, ...; MOVES: <rows | none>"
  "ROW 412 STAGED: THE MAINTAINER'S ACCOUNT (E): p <p> [<lo>, <hi>]; <MOST PROBABLE | NOT MOST PROBABLE>; <ADEQUATE |
   INADEQUATE AT ...>"
  "ROW 412 FINAL (SKIP_PAV <v>, ROW 408'S D-RECORD <id>): <the STAGED string's body>" only when a decision record names
   row 408's SKIP_PAV result and the base's SKIP_PAV at the read equals the staged one; if row 408 sets another value,
   every cell is re-run at it, same rules and strings; until then: "ROW 412: STAGED, NOT FINAL (ROW 408 HAS NOT SET
   SKIP_PAV IN THE RELEASE BASE)".
  CAVEAT on every result: development evidence on spent seeds; self-handicapping stands for skipping (a mapping);
  the goals are latent; W is judgement; time pressure is not expressible; a proposal is not an adoption.

COMPUTE: 10 cells x (10 world jobs of 180 days + 4 target jobs) at N 1500, 3 workers, nice 10, detached with a tracked
watcher, resumable from the records under $ROW412_SCRATCH (default /tmp/lsim-agent-412); aggregates to diag/out/row412/. Run from a git worktree at
this file's commit.

AMENDMENT 2 (24 Nov 2026; committed alone, after the floor and before any score or verdict line was read). The
registered floor failed: "ROW 412: FLOOR FAIL: NOT READ (F2 BASE r_pi)". In the base cell r(pi, share skipped) is
-.0965 (SE .0042, 10 seeds), not null: pi has no term in the skip logit, but it reaches skipping indirectly (pi raises
effort, effort raises accuracy, and the goal states move with failure), so F2's premise that pi is not a cause in the
base was wrong, not the instrument. F2's base condition is replaced by the planted effect as a paired difference: I2's
r(pi, share) below the base's by more than 5 paired SE (it reads -.5917, SE .0040). These two values are SCHW_CON's
statistic for two cells and were seen in checking the floor; nothing else was. Every other rule, check and string is
unchanged; the registered verdict is reported with the result.

AMENDMENT 3 (25 Nov 2026; committed alone, before any run at the new values). The maintainer's decision of 25 Nov 2026 (recorded in the
research repository's ledger, not named here) adopts row 408's NOTICE_K 8, SKIP_PAV .53
and Q_RUN .74, to enter the release base in the final calibration's pass; until then this row is re-run at them as an OVERRIDE
(not a base change), so the staged .6 read (diag/out/row412, kept) is superseded by a re-run. ROW412_ADOPT408=1 applies
{SKIP_PAV .53, Q_RUN .74, NOTICE_K 8.0} under EVERY cell (a cell's own setting wins: the goal-only cells G0705 and G094 keep
their source-range SKIP_PAV .7047 and .94, so they are read at Q_RUN .74; BASE is the override base, which makes G053 equal to
it; NOTICE_K 8 is already world.py's default). Nothing else changes: the cells, seeds (spent, 0-9 and 0-3), targets, floor (as
amended in Amendment 2), W, scoring and verdict strings are as registered. F4 also checks Q_RUN and NOTICE_K. Outputs go to
diag/out/row412_adopt408 and the scratch default is /tmp/lsim-agent-412-adopt408, so the .6 read is not overwritten. The "FINAL"
line, which the registration ties to a D-record of row 408, is given as "ROW 412 FINAL (SKIP_PAV .53, ROW 408'S ADOPTED VALUES): <body>"
when the override is on and the base's SKIP_PAV at the read is .53 (the maintainer's adoption is the record naming row 408's result). The base's
r(pi, share) condition of Amendment 2 is unchanged. Run: ROW412_ADOPT408=1 python3 diag/row412_skip_causes.py run, then report.

ROW412_SMOKE=1 (N 500, 20 days, a code test, never read) was run before this commit, into a scratch folder, to check that
the jobs and the report run end to end.

    python3 diag/row412_skip_causes.py run [--jobs 3]
    python3 diag/row412_skip_causes.py report
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
sys.path[:0] = [str(MODEL), str(MODEL / "emulator"), str(MODEL / "lab"), str(HERE)]
import release_base as RB  # noqa: E402

CELLS = {"G053": {"SKIP_PAV": 0.53}, "BASE": {}, "G0705": {"SKIP_PAV": 0.7047}, "G094": {"SKIP_PAV": 0.94},
         "I05": {"SKIP_FORM": 1, "SKIP_K": 0.5}, "I1": {"SKIP_FORM": 1, "SKIP_K": 1.0}, "I2": {"SKIP_FORM": 1, "SKIP_K": 2.0},
         "E05": {"SKIP_FORM": 2, "SKIP_K": 0.5}, "E1": {"SKIP_FORM": 2, "SKIP_K": 1.0}, "E2": {"SKIP_FORM": 2, "SKIP_K": 2.0},
         "NULL0": {"SKIP_FORM": 0}}
FAMILIES = {"G": ["G053", "BASE", "G0705", "G094"], "I": ["I05", "I1", "I2"], "E": ["E05", "E1", "E2"]}

DAYS = 180
W_WIDEN = 0.10
PAV_REL = 0.74
SCHW = {"SCHW_PAV": (0.272, 0.231, 0.312), "SCHW_MAP": (-0.193, -0.218, -0.167), "SCHW_PAP": (0.081, 0.022, 0.139),
        "SCHW_CON": (-0.398, -0.474, -0.365)}  # Schwinger et al. 2022, Table 3, p. 13 (online-first PDF)
SCHW_KEY = {"SCHW_PAV": "r_pav", "SCHW_MAP": "r_map", "SCHW_PAP": "r_pap", "SCHW_CON": "r_pi"}
ADOPT408 = bool(os.environ.get("ROW412_ADOPT408"))
OVR = {"SKIP_PAV": 0.53, "Q_RUN": 0.74, "NOTICE_K": 8.0} if ADOPT408 else {}  # Amendment 3: row 408's adopted values as an override
CELLS = {c: {**OVR, **v} for c, v in CELLS.items()}
OUT = HERE / "out" / ("row412_adopt408" if ADOPT408 else "row412")
SCR = Path(os.environ.get("ROW412_SCRATCH", "/tmp/lsim-agent-412-adopt408" if ADOPT408 else "/tmp/lsim-agent-412"))
SMOKE = bool(os.environ.get("ROW412_SMOKE"))  # a code test only (N 500, 20 days, seeds 0-2 and 0-1), never read
WSEEDS, TSEEDS = (list(range(3)), list(range(2))) if SMOKE else (list(range(10)), list(range(4)))


def jobs():
    out = [(c, "W", s) for c in CELLS for s in WSEEDS if c != "NULL0"] + [("NULL0", "W", 0)]
    out += [(c, "T", s) for c in CELLS for s in TSEEDS if c != "NULL0"] + [("NULL0", "T", 0)]
    return out


def _corr(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.std() == 0 or b.std() == 0:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])


def _zmean(rs):
    rs = [r for r in rs if r == r]
    return float(np.tanh(np.mean(np.arctanh(np.clip(rs, -0.999999, 0.999999))))) if rs else float("nan")


def _derange(n, rng):
    p = rng.permutation(n)
    out = np.empty(n, int)
    out[p] = np.roll(p, -1)
    return out


def rmean(x, share):
    return _zmean([_corr(x[:, i], share[:, i]) for i in range(share.shape[1])])


def world_job(seed):
    import world as W
    n, taught = W.N_LEARNERS, list(W.TAUGHT)
    assert n == (500 if SMOKE else 1500)
    w = W.build(seed)
    acc = {g: np.zeros((n, len(taught))) for g in ("pav", "map", "pap")}
    val, state = np.zeros((n, len(taught))), np.zeros(n)
    allx = np.arange(n)
    for _ in range(20 if SMOKE else DAYS):
        for i, d in enumerate(taught):
            g = W.goals(w, allx, d)
            acc["pav"][:, i] += g[:, W.PAV]
            acc["map"][:, i] += g[:, W.MAP]
            acc["pap"][:, i] += g[:, W.PAP]
            val[:, i] += w.value[:, d]
        state += w.state
        W.school_day(w)
    for k in acc:
        acc[k] /= (20 if SMOKE else DAYS)
    sk, asg = w.skipped[:, taught].astype(float), w.assigned[:, taught].astype(float)
    share = sk / np.maximum(asg, 1)
    st = {f"r_{k}": rmean(acc[k], share) for k in acc}
    pi = np.repeat(w.pi[:, None], len(taught), 1)
    st["r_pi"] = rmean(pi, share)
    st["r_value"] = rmean(val, share)
    st["r_state"] = rmean(np.repeat(state[:, None], len(taught), 1), share)
    noisy = np.column_stack([acc["pav"][:, i] + np.random.default_rng([seed, 4120, i]).normal(
        scale=acc["pav"][:, i].std() * math.sqrt((1 - PAV_REL) / PAV_REL), size=n) for i in range(len(taught))])
    st["r_pav_rel74"] = rmean(noisy, share)
    der = np.column_stack([acc["pav"][_derange(n, np.random.default_rng([seed, 4121, i])), i] for i in range(len(taught))])
    st["r_pav_deranged"] = rmean(der, share)
    plants = {}
    for j, rho in enumerate((0.27, -0.19, 0.0)):
        cols = []
        for i in range(len(taught)):
            z = (acc["pav"][:, i] - acc["pav"][:, i].mean()) / acc["pav"][:, i].std()
            e = np.random.default_rng([seed, 4122, i, j]).standard_normal(n)
            cols.append(np.rint(asg[:, i] * np.clip(0.20 + 0.04 * (rho * z + math.sqrt(1 - rho * rho) * e), 0, 1)))
        plants[f"{rho:+.2f}"] = rmean(acc["pav"], np.column_stack(cols) / np.maximum(asg, 1))
    st["plants"] = plants
    st["share_mean"] = float(share.mean())
    h = hashlib.sha256()
    for a in (w.theta, w.skipped, w.assigned):
        h.update(np.ascontiguousarray(a).tobytes())
    return st, h.hexdigest()[:16]


def target_job(seed, cell):
    import clone_lab as CL
    r = CL.readout_targets(MODEL, {"set": dict(cell)}, seed, {"n": 500 if SMOKE else 1500})
    return r["stats"], r["digest"]


def _job():
    cname, kind, seed = os.environ["ROW412_JOB"].split(",")
    seed, cell = int(seed), CELLS[cname]
    os.chdir(MODEL)
    os.environ["EMU_SCRATCH"] = str(SCR / "emu")
    (SCR / "emu").mkdir(parents=True, exist_ok=True)
    if kind == "W":
        os.environ["OVERRIDE"] = ",".join((["N_LEARNERS=500"] if SMOKE else []) + [f"{k}={v}" for k, v in cell.items()])
        import world as W
        RB.assert_settings({k: getattr(W, k) for k in RB.REL})
        for k, v in cell.items():
            assert getattr(W, k) == v, k
        stats, dig = world_job(seed)
        took = {k: getattr(W, k) for k in ("SKIP_FORM", "SKIP_K", "SKIP_PAV", "SKIP_MAP", "SKIP_WA", "Q_RUN", "NOTICE_K")}
    else:
        os.environ.pop("OVERRIDE", None)
        stats, dig = target_job(seed, cell)
        import world as W
        took = {k: getattr(W, k) for k in ("SKIP_FORM", "SKIP_K", "SKIP_PAV", "SKIP_MAP", "SKIP_WA", "Q_RUN", "NOTICE_K")}
        RB.assert_settings({k: getattr(W, k) for k in RB.REL})
    rec = {"cell": cname, "kind": kind, "seed": seed, "set": cell, "took": took, "stats": stats, "digest": dig}
    SCR.mkdir(parents=True, exist_ok=True)
    (SCR / f"{cname}-{kind}-s{seed}.json").write_text(json.dumps(rec, indent=1, default=float))


def job(cname, kind, seed):
    f = SCR / f"{cname}-{kind}-s{seed}.json"
    if f.exists():
        return cname, kind, seed
    env = dict(os.environ, OMP_NUM_THREADS="1", ROW412_JOB=f"{cname},{kind},{seed}", TAG=f"r412-{cname}-{kind}-s{seed}")
    p = subprocess.run(["nice", "-n", "10", sys.executable, __file__, "_job"], cwd=MODEL, env=env,
                       capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"{cname} {kind} {seed}: {p.stderr[-3000:]}")
    return cname, kind, seed


def load():
    R = {}
    for c, k, s in jobs():
        R[(c, k, s)] = json.loads((SCR / f"{c}-{k}-s{s}.json").read_text())
    return R


def row408_record():
    """A decision record naming row 408's result for SKIP_PAV, if one has landed."""
    for f in sorted((MODEL.parent / "decisions").glob("D*.md")):
        t = f.read_text()
        if re.search(r"row 408", t, re.I) and "SKIP_PAV" in t:
            return f.name
    return None


def report():
    import rival_score as RS
    import targets as TG
    R = load()
    bad = []
    if not RS.selftest().get("pass", True):
        bad.append("F0")
    for kind in ("W", "T"):
        if R[("NULL0", kind, 0)]["digest"] != R[("BASE", kind, 0)]["digest"]:
            bad.append(f"F1 {kind}")
    se = lambda xs: float(np.std(xs, ddof=1) / math.sqrt(len(xs)))
    wv = lambda c, key: [R[(c, "W", s)]["stats"][key] for s in WSEEDS]
    pi_i2, pi_b = wv("I2", "r_pi"), wv("BASE", "r_pi")
    if not (np.mean(pi_i2) < 0 and abs(np.mean(pi_i2)) > 5 * se(pi_i2)):
        bad.append("F2 I2 r_pi")
    registered = abs(np.mean(pi_b)) > 3 * se(pi_b)  # the registered base condition (Amendment 2 replaces it)
    dpi = np.array(pi_i2) - np.array(pi_b)
    if not (dpi.mean() < 0 and abs(dpi.mean()) > 5 * se(dpi)):
        bad.append("F2 planted difference")
    dpav = np.array(wv("I2", "r_pav")) - np.array(wv("BASE", "r_pav"))
    if not (dpav.mean() < 0 and abs(dpav.mean()) > 3 * se(dpav)):
        bad.append("F2 dilution")
    for rho in ("+0.27", "-0.19", "+0.00"):
        m = np.mean([R[("BASE", "W", s)]["stats"]["plants"][rho] for s in WSEEDS])
        if abs(m - float(rho)) > 0.03:
            bad.append(f"F3 plant {rho}")
    if abs(np.mean(wv("BASE", "r_pav_deranged"))) > 0.02:
        bad.append("F3 deranged")
    for (c, k, s), r in R.items():
        for key, v in CELLS[c].items():
            if r["took"][key] != v:
                bad.append(f"F4 {c} {k} {s} {key}")
    for key in ("r_pav", "r_map", "r_pap"):
        if 3 * se(wv("BASE", key)) > 0.03:
            bad.append(f"F5 {key}")
    lines, res = [], {"floor": bad}
    if registered:
        lines.append("ROW 412 (REGISTERED, BEFORE AMENDMENT 2): FLOOR FAIL: NOT READ (F2 BASE r_pi"
                     + "".join(", " + b for b in bad) + ")")
        lines.append(f"  beside: the base's r(pi, share) {np.mean(pi_b):+.4f} (SE {se(pi_b):.4f}): an indirect path")
    base_pav = R[("BASE", "W", 0)]["took"]["SKIP_PAV"]
    caveat = ("CAVEAT: development evidence on spent seeds; self-handicapping stands for skipping (a mapping); the "
              "goals are latent; W is judgement; time pressure is not expressible; a proposal is not an adoption.")
    if bad:
        lines.append(f"ROW 412: FLOOR FAIL: NOT READ ({', '.join(bad)})")
    else:
        lines.append("ROW 412: FLOOR PASS (F0-F5)")
        T = {}
        values = {c: {} for fam in FAMILIES.values() for c in fam}
        for t, (est, lo, hi) in SCHW.items():
            ci = RS.ci_target(est, lo, hi)
            T[t] = RS.Target(ci.mu, math.hypot(ci.sigma, W_WIDEN), f"Schwinger et al. 2022 Table 3 {est} [{lo}, {hi}]; W .10")
            for c in values:
                values[c][t] = wv(c, SCHW_KEY[t])
        bands = TG.bands()
        moves, listed = [], []
        keys = sorted(R[("BASE", "T", 0)]["stats"])
        for key in keys:
            b = [R[("BASE", "T", s)]["stats"].get(key) for s in TSEEDS]
            if any(x is None for x in b):
                continue
            mv = False
            for c in values:
                e = [R[(c, "T", s)]["stats"].get(key) for s in TSEEDS]
                if c == "BASE" or any(x is None for x in e):
                    continue
                d = np.array(e) - np.array(b)
                s_ = se(d)
                if abs(d.mean()) > 0 and (s_ == 0 or abs(d.mean()) >= 3 * s_):
                    mv = True
            if not mv:
                continue
            band = bands.get(key)
            if band and np.isfinite(band[0]) and np.isfinite(band[1]):
                T[key] = RS.band_target(band[0], band[1])
                moves.append(key)
                for c in values:
                    values[c][key] = [R[(c, "T", s)]["stats"][key] for s in TSEEDS]
            else:
                listed.append(key)
        sc = RS.score(FAMILIES, values, T, n_boot=2000, seed=412)
        res["score"] = sc
        res["moves_scored"], res["moves_listed"] = moves, listed
        top = sc["top"]
        f = sc["families"]
        bz = f[top]["best_cell_z"]
        inad = [f"{t} ({bz[t]:+.2f})" for t in T if abs(bz[t]) > 2]
        riv = ", ".join(f"{g} {f[g]['posterior']:.3f} [{f[g]['boot_2.5']:.3f}, {f[g]['boot_97.5']:.3f}]"
                        for g in sc["order"] if g != top)
        body = (f"{top} MOST PROBABLE (p {f[top]['posterior']:.3f} [{f[top]['boot_2.5']:.3f}, "
                f"{f[top]['boot_97.5']:.3f}], P(top) {f[top]['p_top']:.2f}); "
                f"{'CLEAR' if sc['clear'] else 'LEADING, NOT CLEAR'}; "
                f"{'ADEQUATE' if not inad else 'INADEQUATE AT ' + ', '.join(inad)}; BEST CELL {f[top]['best_cell']}; "
                f"RIVALS: {riv}; MOVES: {', '.join(moves) if moves else 'none'}"
                + (f" (listed, not scored: {', '.join(listed)})" if listed else ""))
        lines.append(f"ROW 412 STAGED (SKIP_PAV {base_pav}): {body}")
        e = f["E"]
        ez = e["best_cell_z"]
        einad = [f"{t} ({ez[t]:+.2f})" for t in T if abs(ez[t]) > 2]
        lines.append(f"ROW 412 STAGED: THE MAINTAINER'S ACCOUNT (E): p {e['posterior']:.3f} [{e['boot_2.5']:.3f}, "
                     f"{e['boot_97.5']:.3f}]; {'MOST PROBABLE' if top == 'E' else 'NOT MOST PROBABLE'}; "
                     f"{'ADEQUATE' if not einad else 'INADEQUATE AT ' + ', '.join(einad)}")
        for c in values:
            lines.append(f"  {c}: " + ", ".join(f"{t} {np.mean(values[c][t]):+.3f}" for t in SCHW)
                         + f", r_value {np.mean(wv(c, 'r_value')):+.3f}, r_state {np.mean(wv(c, 'r_state')):+.3f}, share {np.mean(wv(c, 'share_mean')):.3f}"
                         + f", r_pav at rel .74 {np.mean(wv(c, 'r_pav_rel74')):+.3f}")
        rec = row408_record()
        import world as W
        if ADOPT408 and base_pav == 0.53:
            lines.append(f"ROW 412 FINAL (SKIP_PAV {base_pav}, ROW 408'S ADOPTED VALUES): {body}")
        elif rec and W.SKIP_PAV == base_pav:
            lines.append(f"ROW 412 FINAL (SKIP_PAV {base_pav}, ROW 408'S D-RECORD {rec}): {body}")
        elif rec:
            lines.append(f"ROW 412: STAGED, NOT FINAL (ROW 408 SET SKIP_PAV {W.SKIP_PAV}; RE-RUN EVERY CELL AT IT)")
        else:
            lines.append("ROW 412: STAGED, NOT FINAL (ROW 408 HAS NOT SET SKIP_PAV IN THE RELEASE BASE)")
    lines.append(caveat)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float))
    (OUT / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "_job":
        _job()
        sys.exit(0)
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["run", "report"])
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    if a.what == "run":
        SCR.mkdir(parents=True, exist_ok=True)
        J = jobs()
        with ProcessPoolExecutor(a.jobs) as ex:
            for r in ex.map(job, *zip(*J)):
                print(*r, "done", flush=True)
    else:
        report()
