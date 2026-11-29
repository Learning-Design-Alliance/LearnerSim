"""G1 realism fix 1 (G1): make the simulator's practice-log TIME STRUCTURE realistic enough for E3 and
the rival benchmark, as three default-off switches in world.py (and one read in estimator.observe), re-read with the G1a
tool (realism.py). Brief: a working copy's briefs/realism-fix1.md. Prior: out/ledger/prior-realism-fix1.json,
committed with this docstring before any run of this file, any setter statistic, or any switched-on world.

WHY. The G1a check (realism/README.md, out/result.json) read sessions of 1 row against 49-59 real, within-hour
repeats .08 against .86-.94, same-day returns .41 against .02-.04, 2,180 sessions per learner against 8-21. Two causes:
estimator.observe spreads each school day's log rows over .95 of the calendar day (one learner's consecutive rows land
1-2 h apart), and world.school_day gives every learner practice every school day in all four taught domains (2 assigned,
+2 after a weak day, Poisson optional), with no attendance and no session length.

SETTLED, NOT UNDONE (decisions -read by hand; no repo-memory agent was reachable from this sub-agent). 
(3) names this fix and forbids re-sizing GAP_STEP, GAP_DOSE and GAP_OBS_* before it: they are not touched. 
(P8 Amendment 2) yoke assignment by a hook outside world.py; nothing here touches that hook or the mastery policy.
GAP_DROP and GAP_DROP_OBS read calendar-day returns; under SIT_SCHED a "day return" is still a calendar-day
return, so their definitions are unchanged. estimator_recovery.W1_INDEP_SITTING (the Part E probe-sitting fix) is about
probe answers, not practice timing, and is untouched. No earlier decision fixes observe()'s .95 spread or the school-day
schedule as a finding; both are harness/platform defaults (realism README, "Where each miss comes from").

THE SWITCHES (world.py; each 0 by default and byte-identical off: off, no new draw, no new World field, no new log key;
on, own streams only). They change WHEN a learner practises and the logged time of day, never how an attempt is
answered or learned from (attempt, lessons, decay, beliefs and every response rule are unchanged; see TESTS).

 (a) SIT_TIME: logged time within a day. world.logs() adds a key "sec" (seconds after the calendar day's midnight) to
     each logged row; estimator.observe uses t = calendar day x 86400 + sec when the key is present and its .95-day spread
     otherwise (absent = today's code path, unchanged). Rows of one learner on one day form one sitting (or, under
     SIT_SCHED, the sittings the world recorded, log key "sit"), in log order. A day's first sitting starts at a uniform
     time between SIT_START_LO and SIT_START_HI hours; a second starts after the first ends plus a break drawn
     lognormal(SIT_BREAK_MED, SIT_BREAK_LSD) seconds, at least 31 minutes (so it is a new 30-minute session;
     cut only where the day would run past midnight, a case the tests count). Within a
     sitting consecutive rows are lognormal(SIT_GAP_MED, SIT_GAP_LSD) seconds apart, clipped to [1, 1799] s. Stream
     [seed, 7923], drawn in logs() from the log alone, so logs() is a function of the world state.
 (b) SIT_SCHED: sittings. At build (init_miss_switches, stream [seed, 7920]) each learner gets a practice-day probability
     p_i = expit(logit(SIT_P_MED) + SIT_P_LSD z_i) and a typical sitting length lambda_i = SIT_LEN_MED exp(SIT_LEN_LSD
     z'_i). Each school day (stream [seed, 7921], a fixed number of draws per day): learner i sits with probability p_i;
     a sitter sits a second time that day with probability SIT_P2, in the same domain (the corpora are single-subject
     tutors, so their same-day returns are same-subject; judgement); the sitting's domain is uniform over TAUGHT. A
     sitting's length is round(lambda_i x m_id x exp(SIT_LEN_WSD z'')), capped at SIT_LEN_MAX, where m_id =
     c_id / mean_j c_jd and c_id = base - skip + optional is the count the world computes today (so the mastery policy,
     skipping, optional practice and goals keep their effect on how much a learner practises; a learner with c_id = 0
     does not practise that domain today). Everything school_day computes today is still computed (assigned, skipped,
     opt_n, the w.rng draws); then the domain's count is the sum of today's sitting lengths in that domain. The slots a
     learner "owns" (assigned minus skipped) are round(count x own/c) so the homework share (parent support on slots past
     the own ones) keeps its proportion. Quitting after a failure (quit_chance) still ends a learner's practice in that
     domain that day. Effort within a sitting: the default loop lowers tau by .05 per slot (written for 2-6 slots a
     domain-day); a 50-row sitting at that rate would push most answers below the rapid-guess threshold (-1.8) by row
     36. Under SIT_SCHED the per-row decline is STAMINA / 10 (.02 a row, the model's own sitting decline for a test,
     S2), counted from the sitting's first row. This is the one rule-adjacent choice and is stated as such: it changes the
     effort term's slope per row, not any rule of answering or learning.
 (c) SIT_MASS: massed practice on a KC within a sitting (or, without SIT_SCHED, within a domain-day). choose() is still
     called every slot (its w.rng draws unchanged); after a learner's first slot in a sitting, with probability
     1 - 1/SIT_RUN (stream [seed, 7922]) the previous slot's component or composite is kept, so a learner works a run
     of geometric(1/SIT_RUN) rows on one KC before choose() moves them on. The item within the KC is drawn as before.

WHICH CORPUS SETS EACH VALUE, WHICH TWO CHECK IT (decided here, before any statistic is computed). The spent corpora
are bridge06, Algebra I 2006-07 half A (algebraA) and assist17, read from the same caches realism.py reads (half B is
sealed; this file uses realism.guard and never opens a sealed path). Setter statistics are computed by `setstats` below
on all three corpora; the setter's value sets the constant, the other two are reported beside it as the check. A session
is realism.py's (a learner's rows with every consecutive gap <= 30 min); a day is floor(ts / 86400) of the cache's
seconds (the caches' clock; stated, not corrected).
  SIT_GAP_MED, SIT_GAP_LSD   set on bridge06 (largest corpus; step-level tutor): median and SD of log(gap s) of
                             consecutive rows within a session (gaps of 0 s counted as 1 s). Checked on algebraA, assist17.
  SIT_START_LO, SIT_START_HI set on bridge06: 10th and 90th percentiles of a day's first session's start hour.
                             Checked on algebraA, assist17. (Judgement on the form: uniform.)
  SIT_P2                     set on assist17: share of learner-days with a session that have 2+ sessions (not a
                             fingerprint, so same_day_share_of_returns stays a consequence on all three corpora).
                             Checked on bridge06, algebraA.
  SIT_BREAK_MED, _LSD        set on assist17: median and SD of log(gap s) between consecutive sessions on one day.
                             Checked on bridge06, algebraA.
  SIT_P_MED                  set on bridge06 (sessions_per_learner_median 17, central in the three-corpus range 8-21):
                             one-dimensional search on spent seed 0 at the bridge06 shape until the simulated median
                             sessions per learner is within 1 of bridge06's. Checked on algebraA (21), assist17 (8)
                             only through the range rule; the fingerprint is fitted on bridge06.
  SIT_P_LSD                  set on bridge06: robust SD (IQR / 1.349) of log(sessions per learner), less the binomial
                             part (1 / median), floored at 0. Checked: the same statistic on algebraA, assist17.
  SIT_LEN_MED                set on assist17 (session_median_rows 52, central in 49-59): one-dimensional search on spent
                             seed 0 at the assist17 shape until the simulated median session length is within 1 row of
                             assist17's. Checked on bridge06 (59), algebraA (49) through the range rule.
  SIT_LEN_LSD, SIT_LEN_WSD   set on assist17: between-learner SD of log(learner's median session length); pooled
                             within-learner SD of log(session length). Checked: the same statistics on bridge06, algebraA.
  SIT_LEN_MAX                set on assist17: 99th percentile of session length. Checked on bridge06, algebraA.
  SIT_RUN                    set on algebraA (an algebra tutor curriculum): mean run length of consecutive rows on the
                             same KC combination within a session. Checked on bridge06, assist17.
Every value goes into constants.yaml with its setter, its checks and this file as the record. A value fitted on one
corpus and judged on that corpus is not a check: for session_median_rows (fitted on assist17) and
sessions_per_learner_median (fitted on bridge06) only the other two corpora check the value; this is reported.

TESTS (traces/realism_fix1_tests.py, before the comparison):
  T1 off identity: world.py with the switches at their defaults equals origin/main's world.py by a sha256 over every
     World field (traces/ablation_switch_tests.one), at N 500 on spent seeds 0 and 1 (200 school days, with discussion),
     and at full size N 1500 seed 0; estimator.observe on a default log equals the old observe column for column.
  T2 each switch alone changes what it should: SIT_TIME alone leaves every World field identical to the base (it only
     adds "sec" to logs()) and observe's columns other than t identical; SIT_SCHED and SIT_MASS each change the world.
  T3 isolation (the learning rules are not changed): (i) code locality: every SIT_* name is read only in school_day,
     init_miss_switches, logs, sitting_seconds and attempt's log block (an AST walk of world.py), and in estimator.py
     only "sec" in observe; (ii) attempt() on two branches of a mid-year world, one with SIT_SCHED and SIT_MASS on and
     one off, given the same learners, items and effort, returns identical answers and leaves identical state except
     the new log column; (iii) every function of world.py other than school_day, init_miss_switches, logs, attempt
     (its log block) and the new sitting_seconds has an AST identical to origin/main's, and estimator.py differs only in
     observe.
THE COMPARISON (step 4). realism.py's rule, unchanged, after its bootstrap fix (realism.py Amendment 2): the switched-on
world `fix1` = SIT_TIME 1, SIT_SCHED 1, SIT_MASS 1, at the corpus-shaped sizes (1,130 / 635 / 1,708 learners), 180
school days, spent seeds 0-2, through estimator.observe; 21 fingerprints, the range rule. Report-only arms beside it:
`sit_time` (a alone), `sit_ab` (a + b), `fix1_sparse` (fix1 + SPARSE_ITEMS, rehearsal-bank direction).

VERDICT (one string, pre-registered):
  REALISM FIX 1 ADOPTABLE (<k> of 21 fingerprints inside, up from 8; session, within-hour and same-day fingerprints
    inside on all three corpora; identity when off)
      when T1 passes, and session_median_rows, sessions_per_learner_median, gap_share_lt1h and
      same_day_share_of_returns are all inside on all three shapes;
  PARTIAL (<which of those four still out, and why>) when T1 passes and at least one of the four is out;
  STOPPED (<reason>) when T1 or T3 (i)/(ii) fails, or the comparison cannot run.
  k is counted over the 21 (a fingerprint not judged is named). "Adoptable" means adoptable as a default-off switch set
  for E3 and benchmark worlds, not as the simulator's default: that is a registration decision (step 5 says why).

KNOCK-ON (step 5, report only). A schedule change shifts dose, so learning. On spent seeds 0-4, full size (N 1500),
patterns.main with discrimination_v2's base harness OVERRIDE (HARNESS_1101, HARNESS_1101B, HARNESS_IAFM), base and
fix1, every held-out key of targets.yaml (role held-out) read with its band from target_uncertainty's staged view
(record(k, e, staged=True)); listed: keys whose fix1 mean minus base mean exceeds the band's width (finite bands), with
the paired difference's interval. No target, band or constant is changed; nothing is chosen from these values.

AMENDMENT 1 (12 Nov 2026, after the first --setstats run, before any constant was set or any world switched on).
"A day is floor(ts / 86400) of the cache's clock" put the day boundary inside each corpus's active hours: the histogram of
first-session start hours on that clock peaks 2-9 h (bridge06), 17-3 h (algebraA, straddling midnight) and 22-6 h
(assist17), so a learner's evening (or school day) is split across two "days" and share_learner_days_2plus and the
same-day breaks read sittings split by the boundary. Amended rule: each corpus's clock is shifted so that its day starts
at the start of the 1-hour bin (of all session start times, ts mod 86400) with the fewest session starts; day = floor((ts
- shift) / 86400), hour = the shifted hour. The first run's values are kept in out/fix1-setstats.json under
"unshifted_clock" for the record. Only SIT_P2, SIT_BREAK_* and SIT_START_* read the day boundary; SIT_START_* matters to
no fingerprint (every fingerprint reads gaps, not clock hours) and only keeps a second sitting inside its calendar day.

AMENDMENT 2 (12 Nov 2026, after the first two fit rounds; nothing compared with a real fingerprint yet but the fit's own
two targets). The SIT_LEN_MED search cannot reach assist17's 52-row median session: lambda 52 gave 14 rows, lambda 193
gave 17 (sessions per learner 17 both times, so SIT_P_MED .0918 is fitted). A diagnosis at lambda 193 (N 400, 40 days):
86% of practice domain-days end by quitting (quit_chance after a failure: Q0 -4, Q_RUN +.5 a consecutive error, written
for 2-6 slots a domain-day), so a single-domain sitting is cut long before its scheduled length. Quitting is a behaviour
rule this fix may not change. So:
  (1) Fit stopping rule, added: the search stops when the next lambda would exceed SIT_LEN_MAX, recorded NOT CONVERGED,
      and the round whose realised median is closest to the target is taken (lambda 193.1 if round 2 confirms
      saturation). The fit is re-run from the start on the final code (the first run crashed in round 2 on an indexing
      bug in sitting_seconds' midnight guard, since fixed and tested).
  (2) The registered `fix1` world and verdict are unchanged in definition and read as registered.
  (3) Report-only arms, added, none read by the verdict: `fix1_noquit` (fix1 with Q0 -50, the P8 amendments' quitting-
      off setting, and SIT_LEN_MED 52: shows the schedule's own session length without quitting) and `fix1_alldom`
      (SIT_DOMS 4: a sitting covers the four taught domains, a quarter of its length a block; quitting ends a block and
      the sitting goes on to the next subject, which is "one or few domains per sitting" in the brief; its SIT_LEN_MED
      fitted by the same rule on assist17). To keep compute inside the brief's limits, the report-only arms `sit_ab`,
      `fix1_sparse`, `fix1_noquit` and `fix1_alldom` run on spent seed 0 at the three shapes; `fix1` and `sit_time` on
      seeds 0-2 as registered.
  (4) SIT_SCHED's sitting index is now 2 for answers logged outside a practice sitting (a harness's or a branch's), and
      sitting_seconds orders a learner-day by (sitting, log order), so a multi-domain sitting's rows are one sitting.

AMENDMENT 3 (12-13 Nov 2026, before any held-out value was read). The knock-on at full size cannot run here: a fix1
patterns.main run at N 1500 needs about 2.5 GB and was killed by the memory cgroup twice, with the shared /dev/shm at about
9 GB from other agents. It runs at the programme's rig-2 size instead, N 500 (OVERRIDE N_LEARNERS=500), base and fix1 on
spent seeds 0-4. It reads the paired base-to-fix1 shift at N 500, not full-size values; held-out bands are full-size
targets, so "moves by more than its band" compares a shift with a band width and stays a report-only flag. An N 500 fix1
run was killed too (1.9 GB): its memory grew through the day because SIT_SCHED's slot loop appends hundreds of thousands
of one-slot arrays to each log list. So school_day now joins the day's chunks into one array per key under SIT_SCHED
(memory only: logs and every other World field are identical to the pre-change code, tested against; off it
does not run), after which a fix1 run stays near 0.1 GB. A container restart (about 00:50 UTC 13 Nov) wiped /dev/shm and
the uncommitted change; it was re-applied identically and the runs finished from the working copy records.

    python3 realism/fix1.py --setstats         # setter and check statistics on the three spent corpora -> out/fix1-setstats.json
    python3 realism/fix1.py --fit              # SIT_P_MED and SIT_LEN_MED searches (spent seed 0) -> out/fix1-fit.json
    python3 realism/fix1.py --sim [--workers 2] # the comparison worlds -> scratch records
    python3 realism/fix1.py --report           # out/result-fix1.json, the table and the verdict
    python3 realism/fix1.py --knockon          # step 5 -> out/fix1-knockon.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(WM))
import realism as R  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)

OUT = HERE / "out"
SCR = R.SCRATCH_ROOT / "realfix"
D, H = 86400.0, 3600.0
SETTER = {"SIT_GAP": "bridge06", "SIT_START": "bridge06", "SIT_P2": "assist17", "SIT_BREAK": "assist17",
          "SIT_P_MED": "bridge06", "SIT_P_LSD": "bridge06", "SIT_LEN_MED": "assist17", "SIT_LEN_SD": "assist17",
          "SIT_LEN_MAX": "assist17", "SIT_RUN": "algebraA"}


# ---------------------------------------------------------------- setter statistics

def quiet_shift(t: np.ndarray, starts: np.ndarray | None = None) -> float:
    """Amendment 1: seconds to subtract so the day starts at the 1-hour bin with the fewest session starts."""
    x = t if starts is None else starts
    h = np.bincount(((x % D) // H).astype(np.int64), minlength=24)[:24]
    return float(np.argmin(h) * H)


def sitting_stats(T: dict, shift: bool = True) -> dict:
    """The setter and check statistics of the docstring, from one table (real or simulated)."""
    l, k, t = T["l"], T["k"], T["t"]
    o = np.lexsort((np.arange(len(l)), t, l))
    l, k, t = l[o], k[o], t[o]
    same = np.r_[False, l[1:] == l[:-1]]
    dt = np.r_[np.nan, np.diff(t)]
    new = ~same | (dt > R.SESSION_GAP)
    sid = np.cumsum(new) - 1
    within = same & ~new
    lg = np.log(np.maximum(dt[within], 1.0))
    start_i = np.flatnonzero(new)
    end_i = np.r_[start_i[1:] - 1, len(l) - 1]
    s_l, s_t0, s_t1 = l[start_i], t[start_i], t[end_i]
    s_len = np.diff(np.r_[start_i, len(l)]).astype(float)
    sh = quiet_shift(t, s_t0) if shift else 0.0
    s_t0, s_t1 = s_t0 - sh, s_t1 - sh
    s_day = np.floor(s_t0 / D).astype(np.int64)
    # learner-days
    key = s_l.astype(np.int64) * 100000 + s_day
    ld, ld_inv, ld_n = np.unique(key, return_inverse=True, return_counts=True)
    first = np.r_[True, key[1:] != key[:-1]]
    hour = (s_t0[first] % D) / H
    brk = (s_t0[1:] - s_t1[:-1])[key[1:] == key[:-1]]
    # sessions per learner, session length by learner
    users, ui = np.unique(s_l, return_inverse=True)
    spl = np.bincount(ui).astype(float)
    lsl = np.log(s_len)
    lmean = np.bincount(ui, weights=lsl) / spl
    lmed = np.array([np.median(lsl[ui == u]) for u in range(len(users))]) if len(users) < 5000 else None
    wsd = float(np.sqrt(np.sum((lsl - lmean[ui]) ** 2) / max(len(lsl) - len(users), 1)))
    ls = np.log(spl)
    rsd = float((np.percentile(ls, 75) - np.percentile(ls, 25)) / 1.349)
    med_s = float(np.median(spl))
    # runs on one KC within a session
    run_new = new | np.r_[True, k[1:] != k[:-1]]
    run_len = np.diff(np.r_[np.flatnonzero(run_new), len(l)])
    return {
        "rows": int(len(l)), "learners": int(len(users)), "sessions": int(len(s_len)), "clock_shift_h": sh / H,
        "gap_within_median_s": float(np.exp(np.median(lg))), "gap_within_log_sd": float(np.std(lg)),
        "gap_within_share_le60s": float(np.mean(dt[within] <= 60)),
        "first_start_hour_p10": float(np.percentile(hour, 10)), "first_start_hour_p90": float(np.percentile(hour, 90)),
        "first_start_hour_hist": np.histogram(hour, bins=24, range=(0, 24))[0].tolist(),
        "share_learner_days_2plus": float(np.mean(ld_n >= 2)),
        "break_same_day_median_s": float(np.exp(np.median(np.log(brk)))) if len(brk) else None,
        "break_same_day_log_sd": float(np.std(np.log(brk))) if len(brk) else None,
        "sessions_per_learner_median": med_s, "sessions_per_learner_log_rsd": rsd,
        "sit_p_lsd_rule": float(np.sqrt(max(0.0, rsd ** 2 - 1.0 / med_s))),
        "session_len_median": float(np.median(s_len)), "session_len_p99": float(np.percentile(s_len, 99)),
        "session_len_between_log_sd": float(np.std(lmed)) if lmed is not None else None,
        "session_len_within_log_sd": wsd,
        "kc_run_mean": float(np.mean(run_len)), "kc_run_median": float(np.median(run_len)),
    }


def setstats():
    os.nice(15)
    rec = {"rule": "realism/fix1.py docstring, WHICH CORPUS SETS EACH VALUE, and Amendment 1 (shifted clock)",
           "setter": SETTER, "corpora": {}, "unshifted_clock": {}, "cache_md5": {}}
    for name in R.CACHES:
        t0 = time.time()
        rec["cache_md5"][name] = hashlib.md5(R.guard(R.CACHES[name] / "rows-main.npz").read_bytes()).hexdigest()
        T = R.real_table(name)
        rec["corpora"][name] = sitting_stats(T)
        rec["unshifted_clock"][name] = sitting_stats(T, shift=False)
        R.log("setstats", name, round(time.time() - t0), "s")
    rec.update({"commit": R.commit(), "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "fix1-setstats.json").write_text(json.dumps(rec, indent=1))
    for name, v in rec["corpora"].items():
        print(name, {a: b for a, b in v.items() if a != "first_start_hour_hist"})
        print("  start-hour histogram", v["first_start_hour_hist"])


FIX1 = {"SIT_TIME": 1, "SIT_SCHED": 1, "SIT_MASS": 1}
ARMS = {"fix1": dict(FIX1), "sit_time": {"SIT_TIME": 1}, "sit_ab": {"SIT_TIME": 1, "SIT_SCHED": 1},
        "fix1_sparse": dict(FIX1, SPARSE_ITEMS=1),
        "fix1_noquit": dict(FIX1, Q0=-50.0, SIT_LEN_MED=52.0), "fix1_alldom": dict(FIX1, SIT_DOMS=4, SIT_LEN_MED=100.7)}  # Amendment 2 (fix1-fit-alldom.json)
R.ARMS.update(ARMS)


def _fit_job(shape, seed, p_med, len_med, arm_set=None):
    os.nice(15)
    R.ARMS["fit"] = dict(arm_set or FIX1, SIT_P_MED=float(p_med), SIT_LEN_MED=float(len_med))
    t0 = time.time()
    T = R.sim_table(int(seed), R.SHAPES[shape], "fit")
    st = sitting_stats(T)
    return {"shape": shape, "seed": seed, "SIT_P_MED": p_med, "SIT_LEN_MED": len_med, "seconds": round(time.time() - t0),
            "stats": st}


def fit(max_iter: int = 6, arm_set: dict | None = None, name: str = "fix1-fit.json", fit_p: bool = True):
    """SIT_P_MED on bridge06's sessions per learner (17), SIT_LEN_MED on assist17's median session (52): multiplicative
    updates on spent seed 0, both shapes run each round (2 workers). Stops when both are within tolerance, or
    (Amendment 2) when the next SIT_LEN_MED would exceed SIT_LEN_MAX: NOT CONVERGED, the closest round is taken."""
    from concurrent.futures import ProcessPoolExecutor
    import world as W0
    ss = json.loads((OUT / "fix1-setstats.json").read_text())["corpora"]
    tgt_s = ss["bridge06"]["sessions_per_learner_median"]
    tgt_l = ss["assist17"]["session_len_median"]
    arm_set = dict(FIX1) if arm_set is None else arm_set
    p_med = arm_set.pop("SIT_P_MED", round(tgt_s / (R.SIM_DAYS * (1 + 0.029)), 4))
    len_med = arm_set.pop("SIT_LEN_MED", tgt_l)
    rounds, stop = [], "max_iter"
    for it in range(max_iter):
        with ProcessPoolExecutor(max_workers=2) as ex:
            a = ex.submit(_fit_job, "bridge06", 0, p_med, len_med, arm_set)
            b = ex.submit(_fit_job, "assist17", 0, p_med, len_med, arm_set)
            ra, rb = a.result(), b.result()
        s_obs = ra["stats"]["sessions_per_learner_median"]
        l_obs = rb["stats"]["session_len_median"]
        rounds.append({"round": it, "SIT_P_MED": p_med, "SIT_LEN_MED": len_med, "bridge06_sessions": s_obs,
                       "assist17_session_len": l_obs, "bridge06": ra, "assist17": rb})
        R.log("fit", name, it, p_med, len_med, "->", s_obs, l_obs)
        ok_s, ok_l = abs(s_obs - tgt_s) <= 1 or not fit_p, abs(l_obs - tgt_l) <= 1
        if ok_s and ok_l:
            stop = "converged"
            break
        nxt = round(len_med * tgt_l / max(l_obs, 1), 1) if not ok_l else len_med
        if nxt > W0.SIT_LEN_MAX:
            stop = "saturated: the next SIT_LEN_MED would exceed SIT_LEN_MAX"
            break
        if not ok_s:
            p_med = round(p_med * tgt_s / max(s_obs, 1), 4)
        len_med = nxt
    best = min(rounds, key=lambda r: (abs(r["assist17_session_len"] - tgt_l), abs(r["bridge06_sessions"] - tgt_s)))
    rec = {"rule": "realism/fix1.py docstring and Amendment 2: SIT_P_MED within 1 session of bridge06's median, "
                   "SIT_LEN_MED within 1 row of assist17's median session; spent seed 0; 180 school days",
           "set": arm_set, "targets": {"bridge06_sessions_per_learner_median": tgt_s, "assist17_session_len_median": tgt_l},
           "rounds": rounds, "stop": stop, "converged": stop == "converged",
           "chosen": {"SIT_P_MED": best["SIT_P_MED"], "SIT_LEN_MED": best["SIT_LEN_MED"],
                      "realised": [best["bridge06_sessions"], best["assist17_session_len"]]},
           "world_sha": world_sha(), "commit": R.commit(), "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (OUT / name).write_text(json.dumps(rec, indent=1, default=float))
    print(json.dumps(rec["chosen"]), stop)


# ---------------------------------------------------------------- the comparison (step 4)

TARGET4 = ("session_median_rows", "sessions_per_learner_median", "gap_share_lt1h", "same_day_share_of_returns")
SEEDS = (0, 1, 2)
SIM_ARMS = ("fix1", "sit_time", "sit_ab", "fix1_sparse", "fix1_noquit", "fix1_alldom")
ARM_SEEDS = {"fix1": SEEDS, "sit_time": SEEDS}  # Amendment 2: the other report-only arms on spent seed 0
REPORT_ONLY_SEED0 = (0,)


def world_sha():
    return hashlib.sha256((WM / "world.py").read_bytes() + (WM / "estimator.py").read_bytes()).hexdigest()


def rec_path(shape, seed, arm):
    return SCR / "sim" / f"{shape}-s{seed}-{arm}.json"


def sim_job(shape, seed, arm):
    fp = rec_path(shape, seed, arm)
    sha = world_sha()
    if fp.exists() and json.loads(fp.read_text()).get("world_sha") == sha:
        return
    os.nice(15)
    t0 = time.time()
    T = R.sim_table(int(seed), R.SHAPES[shape], arm)
    rec = {"shape": shape, "seed": seed, "arm": arm, "set": R.ARMS[arm], "world_sha": sha,
           "result": R.fingerprints(T, seed=seed), "slices": R.slice_table(T, seed=seed), "sitstats": sitting_stats(T),
           "seconds": round(time.time() - t0)}
    fp.parent.mkdir(parents=True, exist_ok=True)
    tmp = fp.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, indent=1, default=float))
    tmp.replace(fp)
    R.log("sim", shape, seed, arm, rec["seconds"], "s")


def run_sim(workers=2):
    from concurrent.futures import ProcessPoolExecutor
    todo = [(sh, sd, a) for a in SIM_ARMS for sd in ARM_SEEDS.get(a, REPORT_ONLY_SEED0) for sh in R.SHAPES]
    with ProcessPoolExecutor(max_workers=min(2, workers)) as ex:
        list(ex.map(sim_job, *zip(*todo)))


def own_ci(real, sim_vals, names):
    """Per corpus: is the simulator's value (mean over seeds at that corpus's shape) inside the corpus's own 95% CI."""
    out = {}
    for n in names:
        out[n] = {}
        for c in real:
            lo, hi = real[c]["fp"][n]["ci"]
            v = sim_vals[c].get(n)
            out[n][c] = None if v is None or lo is None else {"sim": v, "ci": [lo, hi], "inside": lo <= v <= hi}
    return out


def tests_status():
    f = OUT / "fix1-tests.txt"
    if not f.exists():
        return None, "tests not run"
    txt = f.read_text()
    t1 = [x for x in txt.splitlines() if x.startswith(("PASS T1", "FAIL T1", "direct PASS T1", "direct FAIL T1"))]
    t3 = [x for x in txt.splitlines() if "T3 (i)" in x or "T3 (ii)" in x]
    ok1 = bool(t1) and all("PASS" in x.split()[0] or x.startswith("direct PASS") for x in t1)
    ok3 = bool(t3) and all(x.startswith(("PASS", "direct PASS")) for x in t3)
    return ok1 and ok3, f"T1 {sum('PASS' in x[:12] for x in t1)}/{len(t1)}, T3 (i)-(ii) {sum('PASS' in x[:12] for x in t3)}/{len(t3)}"


def report():
    real = json.loads((OUT / "real-v2.json").read_text())["corpora"]
    sims = {}
    for a in SIM_ARMS:
        sims[a] = {sh: [json.loads(rec_path(sh, sd, a).read_text())["result"] for sd in ARM_SEEDS.get(a, REPORT_ONLY_SEED0)]
                   for sh in R.SHAPES}
    sims["default"] = {sh: [json.loads((R.SCR / "sim-a1" / f"{sh}-s{sd}-default.json").read_text())["result"]
                            for sd in SEEDS] for sh in R.SHAPES}
    res = {"real": "realism/out/real-v2.json (Amendment 2 bootstrap)", "arms": {}}
    for a, sm in sims.items():
        j = R.judge(real, sm)
        vals = {sh: {n: float(np.mean([x["fp"][n]["value"] for x in sm[sh]])) for n in R.NAMES} for sh in R.SHAPES}
        j["own_ci"] = own_ci(real, vals, TARGET4 + ("gap_share_1to7d", "gap_share_ge7d", "learner_median_rows",
                                                    "learner_rows_p10", "learner_kc_median_rows"))
        j["targets4"] = {n: j["rows"][n]["inside"] for n in TARGET4}
        res["arms"][a] = j
    ss = json.loads((OUT / "fix1-setstats.json").read_text())
    def _m(xs):
        xs = [x for x in xs if x is not None]
        return float(np.mean(xs)) if xs else None
    res["sitstats"] = {"real": ss["corpora"],
                       "sim": {a: {sh: {k: _m([json.loads(rec_path(sh, sd, a).read_text())["sitstats"][k]
                                               for sd in ARM_SEEDS.get(a, REPORT_ONLY_SEED0)])
                                        for k in ss["corpora"]["bridge06"] if k not in ("first_start_hour_hist",)
                                        and ss["corpora"]["bridge06"][k] is not None}
                                   for sh in R.SHAPES} for a in SIM_ARMS}}
    res["slices"] = {a: {sh: {st: {m: float(np.mean([json.loads(rec_path(sh, sd, a).read_text())["slices"]["strata"][st][m]["value"]
                                                    for sd in ARM_SEEDS.get(a, REPORT_ONLY_SEED0)])) for m in ("share", "p_correct")}
                              for st in R.STRATA} for sh in R.SHAPES} for a in SIM_ARMS}
    ok, tline = tests_status()
    f = res["arms"]["fix1"]
    k = f["k_inside"]
    out4 = [n for n in TARGET4 if not f["rows"][n]["inside"]]
    if ok is None or ok is False:
        verdict = f"STOPPED ({tline})"
    elif not out4:
        verdict = (f"REALISM FIX 1 ADOPTABLE ({k} of {f['n_judged']} fingerprints inside, up from "
                   f"{res['arms']['default']['k_inside']}; session, within-hour and same-day fingerprints inside on all "
                   f"three corpora; identity when off)")
    else:
        why = "; ".join(f"{n} {f['rows'][n]['sim']['bridge06']['value']:.4g}/{f['rows'][n]['sim']['algebraA']['value']:.4g}/"
                        f"{f['rows'][n]['sim']['assist17']['value']:.4g} against [{f['rows'][n]['real_range'][0]:.4g}, "
                        f"{f['rows'][n]['real_range'][1]:.4g}]" for n in out4)
        verdict = f"PARTIAL ({why})"
    res.update({"verdict": verdict, "tests": tline, "not_judged": f["not_judged"], "world_sha": world_sha(),
                "commit": R.commit(), "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    (OUT / "result-fix1.json").write_text(json.dumps(res, indent=1, default=float))
    d = res["arms"]["default"]
    for n in R.NAMES:
        rf, rd = f["rows"].get(n), d["rows"].get(n)
        if rf is None:
            print(f"{n:28s} not judged")
            continue
        sv = " ".join("NA" if rf['sim'][s_].get('value') is None else f"{rf['sim'][s_]['value']:.4g}" for s_ in R.SHAPES)
        tag = lambda r_: "n/j" if r_ is None or r_["inside"] is None else ("IN " if r_["inside"] else "OUT")  # noqa: E731
        print(f"{n:28s} default {tag(rd)} -> fix1 {tag(rf)} "
              f"sim {sv} real [{rf['real_range'][0]:.4g}, {rf['real_range'][1]:.4g}]")
    for a, j in res["arms"].items():
        print(f"arm {a:12s} {j['k_inside']}/{j['n_judged']} worst {j['worst']} targets4 {j['targets4']}")
    print(verdict)


# ---------------------------------------------------------------- knock-on (step 5)

KN_SEEDS = (0, 1, 2, 3, 4)
KN_N = 500  # Amendment 3
KN_ARMS = {"base": "", "fix1": "SIT_TIME=1,SIT_SCHED=1,SIT_MASS=1"}
BASE_OV = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_IAFM=1"


def kn_path(arm, seed):
    return SCR / f"knock-n{KN_N}" / f"{arm}-seed{seed}.json"


def kn_job(arm, seed):
    import contextlib
    seed = int(seed)
    assert seed in KN_SEEDS
    os.environ["OVERRIDE"] = ",".join(filter(None, [BASE_OV, f"N_LEARNERS={KN_N}", KN_ARMS[arm]]))
    os.environ["TAG"] = f"realfix-{arm}"
    os.chdir(WM)
    t0 = time.time()
    import world as W
    assert W.N_LEARNERS == KN_N
    for kv in filter(None, KN_ARMS[arm].split(",")):
        k_, v_ = kv.split("=")
        assert getattr(W, k_) == int(v_), k_
    import patterns as P
    _z3 = P.z3_assistance

    def z3_safe(lg, post_maths):
        """Knock-on harness adaptation (both arms): Z3 over learners with >= 1 year-2 maths short answer. Under SIT_SCHED
        a learner can have none (z3's per-learner rates are 0/0 and its least squares fails); on the base every learner
        has some, so base values are unchanged (the wrapper calls the original there)."""
        m = (lg["domain"] == W.MATHS) & (lg["comp"] >= 0) & (lg["day"] >= W.SUMMER_AT)
        n = np.bincount(lg["learner"][m].astype(int), minlength=W.N_LEARNERS)
        if (n > 0).all():
            return _z3(lg, post_maths)
        keep = np.flatnonzero(n > 0)
        remap = np.full(W.N_LEARNERS, -1)
        remap[keep] = np.arange(len(keep))
        rows = remap[lg["learner"].astype(int)] >= 0
        lg2 = {k: (v[rows] if hasattr(v, "__len__") and len(v) == len(lg["learner"]) else v) for k, v in lg.items()}
        lg2["learner"] = remap[lg["learner"][rows].astype(int)]
        saved = W.N_LEARNERS
        W.N_LEARNERS = len(keep)
        try:
            out = _z3(lg2, np.asarray(post_maths)[keep])
        finally:
            W.N_LEARNERS = saved
        out["Z3_n_learners"] = int(len(keep))
        return out
    P.z3_assistance = z3_safe
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = WM / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    fp = kn_path(arm, seed)
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_text(json.dumps({"arm": arm, "seed": seed, "override": os.environ["OVERRIDE"], "world_sha": world_sha(),
                              "seconds": round(time.time() - t0, 1), "stats": d["stats"]}, default=float))


def run_knock(workers=2, arms=None):
    todo = [(a, s) for s in KN_SEEDS for a in (arms or KN_ARMS)
            if not (kn_path(a, s).exists() and json.loads(kn_path(a, s).read_text())["world_sha"] == world_sha())]
    live = []
    (SCR / f"knock-n{KN_N}").mkdir(parents=True, exist_ok=True)
    while todo or live:
        while todo and len(live) < workers:
            a, s = todo.pop(0)
            lg = open(SCR / f"knock-n{KN_N}" / f"{a}-seed{s}.log", "w")
            p = subprocess.Popen(["nice", "-n", "15", sys.executable, __file__, "--kn-job", a, str(s)], cwd=WM,
                                 stdout=lg, stderr=subprocess.STDOUT)
            live.append((p, a, s))
            R.log("start", a, s)
        time.sleep(5)
        for p, a, s in list(live):
            if p.poll() is not None:
                live.remove((p, a, s))
                R.log("done", a, s, "rc", p.returncode)


def knock_report():
    import yaml
    sys.path.insert(0, str(WM))
    import target_uncertainty as TU
    ents = {e["key"]: e for e in __import__("targets_files").load(WM)["entries"]}
    held = [k for k, e in ents.items() if e.get("role") == "held-out"]
    st = {a: {s: json.loads(kn_path(a, s).read_text())["stats"] for s in KN_SEEDS} for a in KN_ARMS}
    rows, moved = {}, []
    for k in held:
        rec = TU.record(k, ents[k], staged=True)
        band = rec.get("band")
        b = [st["base"][s].get(k) for s in KN_SEEDS]
        f = [st["fix1"][s].get(k) for s in KN_SEEDS]
        ok = all(isinstance(x, (int, float)) and not isinstance(x, bool) and np.isfinite(x) for x in b + f)
        if not ok:
            rows[k] = {"band": band, "computable": False}
            continue
        dlt = np.array(f, float) - np.array(b, float)
        m, se = float(dlt.mean()), float(dlt.std(ddof=1) / np.sqrt(len(dlt)))
        finite = isinstance(band, list) and len(band) == 2 and all(np.isfinite(float(x)) for x in band)
        width = float(band[1]) - float(band[0]) if finite else None
        r = {"band": band, "band_used": rec.get("band_used"), "form": rec.get("form"), "base_mean": float(np.mean(b)),
             "fix1_mean": float(np.mean(f)), "diff": m, "diff_ci95": [m - 2.776 * se, m + 2.776 * se],
             "band_width": width, "moves_beyond_band": bool(finite and abs(m) > width), "computable": True}
        if not finite and isinstance(band, list) and len(band) == 2:
            edge = float(band[0]) if np.isfinite(float(band[0])) else float(band[1])
            r["sign_side_changes"] = bool((np.mean(b) > edge) != (np.mean(f) > edge))
        rows[k] = r
        if r["moves_beyond_band"]:
            moved.append(k)
    rec = {"rule": "realism/fix1.py docstring, KNOCK-ON: report only; staged-view bands (target_uncertainty.record "
                   "staged=True); paired over spent seeds 0-4, N 500 (Amendment 3)", "n_learners": KN_N,
           "held_out": len(held), "moved_beyond_band": moved,
           "sign_side_changes": [k for k, r in rows.items() if r.get("sign_side_changes")],
           "not_computable": [k for k, r in rows.items() if not r["computable"]], "rows": rows,
           "seconds": {a: [json.loads(kn_path(a, s).read_text())["seconds"] for s in KN_SEEDS] for a in KN_ARMS},
           "world_sha": world_sha(), "commit": R.commit(),
           "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (OUT / "fix1-knockon.json").write_text(json.dumps(rec, indent=1, default=float))
    print(len(moved), "of", len(held), "held-out keys move beyond their band:", moved)
    print("sign-band side changes:", rec["sign_side_changes"], "| not computable:", rec["not_computable"])


# ---------------------------------------------------------------- cross-family code check (blind excerpts)

CODECHECK_MODEL = "openai/gpt-6-sol"
CODECHECK_PROMPT = """You are reviewing a code change to a learner simulator, written by another AI model family. You see
only the code: no results, no data. Three new switches, each 0 by default, are meant to change WHEN simulated learners
practise and the TIME STAMPS of logged answers, and nothing else:
  SIT_TIME  - world.logs() adds "sec" (seconds after midnight per logged row); estimator.observe uses it for t.
  SIT_SCHED - practice in sittings on a subset of days: per-learner attendance probability and sitting length; each
              domain-day's number of attempts becomes the sum of that day's sitting lengths in that domain, scaled by the
              world's own per-learner count (base - skip + optional) over its mean; effort falls STAMINA/10 per row
              within a sitting instead of .05 per slot.
  SIT_MASS  - within a sitting, the previous slot's component/composite is kept with probability 1 - 1/SIT_RUN.
Claims to check: (1) with all three at 0 the program is byte-identical to before (same random draws in the same order,
same state, same logs); (2) when on, each switch uses only its own random streams and does not change how an attempt is
answered or learned from (attempt(), lessons, decay and belief updates unchanged); (3) the code does what the
descriptions say, with no off-by-one, dtype, ordering or aliasing bug (e.g. the sitting index per slot, the "fresh" run
start, timestamps ordered within a learner-day, a second sitting after the first's end).
Answer with a numbered list of findings, each marked BLOCKING (wrong result or broken claim), MINOR, or NOTE, with the
line it concerns and why. End with one line: VERDICT: NO BLOCKING or VERDICT: BLOCKING (n).

=== unified diff of world.py and estimator.py ===
{diff}

=== school_day after the change (full function) ===
{school_day}

=== choose() (unchanged, for reference) ===
{choose}
"""


def codecheck():
    sys.path.insert(0, str(layout.repo(WM)))
    from shared import llm
    root = layout.repo(WM)
    diff = subprocess.run(["git", "diff", "origin/main", "--", (layout.MODEL_REL + '/world.py'),
                           (layout.MODEL_REL + '/estimator.py')], cwd=root, capture_output=True, text=True).stdout
    src = (WM / "world.py").read_text()
    cut = lambda a, b: src[src.index(a):src.index(b)]  # noqa: E731
    prompt = CODECHECK_PROMPT.format(diff=diff, school_day=cut("def school_day", "def weekly_teaching"),
                                     choose=cut("def choose", "def school_day"))
    meta = {}
    ans = llm.call(CODECHECK_MODEL, prompt, 0, cache=SCR / "llm-cache", max_tokens=6000, temperature=0.2, meta=meta)
    rec = {"model": CODECHECK_MODEL, "meta": {k: v for k, v in meta.items() if k in ("model", "provider", "usage")},
           "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(), "answer": ans,
           "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (OUT / "fix1-codecheck.json").write_text(json.dumps(rec, indent=1, default=str))
    print(ans)
    print(rec["meta"])


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--kn-job":
        kn_job(sys.argv[2], sys.argv[3])
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("--setstats", action="store_true")
    ap.add_argument("--fit", action="store_true")
    ap.add_argument("--fit-alldom", action="store_true", help="Amendment 2: SIT_LEN_MED for the fix1_alldom arm")
    ap.add_argument("--sim", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--knockon", action="store_true")
    ap.add_argument("--knock-report", action="store_true")
    ap.add_argument("--kn-arms", default="", help="comma list of knock-on arms to run (default both)")
    ap.add_argument("--codecheck", action="store_true")
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    if a.codecheck:
        codecheck()
    if a.setstats:
        setstats()
    if a.fit:
        fit()
    if a.fit_alldom:
        f = json.loads((OUT / "fix1-fit.json").read_text())["chosen"]
        fit(arm_set=dict(FIX1, SIT_DOMS=4, SIT_P_MED=f["SIT_P_MED"]), name="fix1-fit-alldom.json", fit_p=False)
    if a.sim:
        run_sim(a.workers)
    if a.report:
        report()
    if a.knockon:
        run_knock(a.workers, a.kn_arms.split(",") if a.kn_arms else None)
    if a.knock_report:
        knock_report()


if __name__ == "__main__":
    main()
