"""
Held-out child check of the adopted sleep form C3-ND against Backhaus et al. 2008 (queued by the 24 Nov
2026 decision on the Backhaus and Glenberg readings; source read in the private repository's SOURCE-CHECKS "Row 401: Backhaus et al. 2008, the results pages").
BASE: the release base, digest 27c8636ceda0d0c5 (D0027), read at world.py's own defaults (R401_CS 1, WD_CLOCK 1, C3-ND's
constants), no override except the null arm's own. DEVELOPMENT EVIDENCE ON SPENT SEEDS, but the TARGET is held out:
Backhaus was in no fit and in no band. This docstring is the pre-registration; it is committed alone with this code
before any read of a result. The code was run once before this commit at N 400 on seed 0 as a code test only (it must
finish and produce finite numbers; nothing in its output was read or printed beyond "ok"). It found one geometry bug, fixed before this commit: the eligibility rule compared the next
day's sleep-first test 2 with today's bedtime, so no learner was eligible.

WHAT IS SIMULATED (Backhaus, Hoeckesfeld, Born, Hohagen & Junghanns 2008, Neurobiol Learn Mem 89, 76-80; 27 children
aged 9-12, within subject, two conditions a week apart, order balanced): 40 related word pairs, cued recall, the list
repeated WITH feedback until at least 50% are recalled (the criterion trial, read before its own feedback); then a first
delayed cued-recall test and a second, both WITHOUT feedback. Sleep-Wake: criterion in the evening, test 1 after the
night, test 2 after the following day awake. Wake-Sleep: criterion in the morning, test 1 after a day awake, test 2
after the following night. Every interval is the child's habitual night length plus half an hour (the paper sets the
waking interval to the habitual sleep period).
  The model: a warm world at school day 180 (age 8.5 at the year's start; the sleep window is the model's, init_sleep,
  stream [seed, 7930]: bedtime by the age table plus the learner's offset, wake time its own), N 1500 learners, each
  doing BOTH conditions (two branches of the warm world, fresh facts on comp(TYPING, 2) in each, difficulty mean 4.3,
  seed 4014; the branch's random stream reseeded per condition). Per learner bedtime bd, wake wk (days), night length
  N = 1 - (bd - wk), interval D = N + 30 min.
    Sleep-first: criterion trial ends at bd - 15 min; test 1 at the next wake + 15 min (= D later); test 2 at test 1 + D.
    Wake-first:  test 1 at bd - 15 min; criterion trial ends D earlier; test 2 at the next wake + 15 min (= D later).
  The learning phase is one study of the 20 facts at the criterion end - 40 s, then up to four retrieval trials 10 s
  apart each with the answer shown (patterns.FEEDBACK); a learner's criterion trial is the first with at least 10 of 20
  recalled (the 50% criterion), its score is that trial's sampled recall; a learner who reaches no criterion in four
  trials is dropped from that condition. The delayed tests are retrievals with feedback off (sampled recall, so the
  test is itself an event, as in the paper); test 2 follows test 1 in the same branch. A learner is ELIGIBLE if the
  wake-first criterion study starts at least 5 min after wake and sleep-first test 2 is at least 15 min before that day's bedtime;
  only eligible learners reaching criterion in both conditions are read. Scores are the mean of sampled recall over the
  20 facts times 40 (words of 40, the paper's scale).
  The data-sheet limits: the model's age is 9.5 at day 180 against the children's mean 10.1 (bedtime is the age
  table's at 8.5); the model's facts are not related pairs and its learners do not differ in the paper's ways; one
  condition per week is not modelled (the two branches start from the same world); the criterion level, which is not
  scored, depends on the model's first-trial recall.

THE STATISTICS (words of 40; v the paper's value, sigma the paper's SE derived here as |difference| / t from Table 1 and
p. 78, so approximate; the sign of each paper value read from the text, Table 1 and Fig. 2):
  S1  sleep-first, criterion to test 1 (across the night):                v +3.5,  sigma .583 (t 6.0)
  S2  wake-first, criterion to test 1 (across the day awake):             v +1.3,  sigma .765 (t 1.7)
  S3  S1 - S2 (PRIMARY: the first-interval gain after sleep over wake):   v +2.2,  sigma .846 (t 2.6)
  S4a wake-first, test 1 to test 2 (the night after the day):             v +1.0,  sigma .303 (t 3.3)
  S4b sleep-first, test 1 to test 2 (the day after the night):            v +0.1,  sigma .370 (t .27)
Reported, not scored: the criterion levels (paper 28.7 and 26.9 of 40: the model's first-trial level), trials to
criterion (paper 1.7 and 1.6), the first-test difference (paper +4.0 includes a 1.8-word criterion difference by chance,
so it is not S3), and the learner-level SEs.
  A seed's reading is its mean over eligible learners; SEED = a warm world built at seed s. SEEDS: 0-19, fixed now, the
  spent seeds (as every held-out check here: the seeds are spent, the target is not). m the mean over seeds, s_m = seed
  SD / sqrt(20). z = (m - v) / sqrt(sigma^2 + s_m^2); a statistic is REPRODUCED if |z| <= 2.
  DIRECTION first (three sign errors in one day once cleared an abs() threshold): S1, S3 and S4a were significant in
  the paper, so each needs model m > 2 s_m (the right sign, distinguishable from zero) before its magnitude is looked at.

THE VERDICT (strings fixed here; the floor first):
  "BACKHAUS HELD-OUT: FLOOR PASS" or "BACKHAUS HELD-OUT: FLOOR FAIL: NOT READ (<failed checks>)". Nothing below is
  stated if the floor fails.
  PRIMARY S3, one of:
    "BACKHAUS S3: SLEEP ADVANTAGE REPRODUCED (model <m> [SE <s_m>] words, paper +2.2; z <z>)"        m > 2 s_m and |z| <= 2
    "BACKHAUS S3: RIGHT SIGN, TOO SMALL (...)" / "RIGHT SIGN, TOO LARGE (...)"                        m > 2 s_m, |z| > 2
    "BACKHAUS S3: WRONG SIGN OR NOT DISTINGUISHABLE FROM ZERO (...)"                                    otherwise
  Per statistic: "BACKHAUS <S>: model <m> [SE <s_m>] v paper <v> (sigma <sigma>); z <z>; REPRODUCED|NOT REPRODUCED" and
  for S1, S3, S4a also "SIGN OK|SIGN NOT OK".
  OVERALL, one of:
    "BACKHAUS HELD-OUT (C3-ND): PASS"      S3 REPRODUCED, and S1 and S4a SIGN OK, and at least 4 of the 5 REPRODUCED
    "BACKHAUS HELD-OUT (C3-ND): PARTIAL"   S3 SIGN OK (m > 2 s_m) but not PASS
    "BACKHAUS HELD-OUT (C3-ND): FAIL"      otherwise
  No band, target, switch or constant is changed whatever the result; a FAIL or PARTIAL is disclosed (disclosures
  section 20), not repaired. If a statistic cannot be computed, the check stops and is reported, not rewritten.

THE DETECTION FLOOR (the instrument must separate C3-ND from a model with no sleep effect, and read a null as null):
  The no-sleep-effect arm is CLK: the same world and clock with the sleep step off (R401_CS 0, MEM_FAST e^(-lag / 1.2)
  on the clock, sleep-blind), the null arm of the rivals study; its sleep windows come from the same stream.
  F1  BASE: the release-base digest read here is 27c8636ceda0d0c5 and world.py's defaults are the release base
      (release_base.assert_module on the C3-ND arm; WORLD_DEFAULTS_ARE_REL).
  F2  SEPARATION: S3(C3-ND) - S3(CLK), paired by seed, is > 0 and at least 2 x its paired SE (so the instrument sees a
      sleep step when the model has one, in the direction the paper reports).
  F3  A/A NULL: with both conditions run on the SAME sleep-first schedule (a second pair of branches, own random
      streams), the difference of their first-interval gains has |mean| < 2 x its seed SE on C3-ND (a null reads as
      centred at zero, not at an artefact of the pairing).
  F4  RESOLUTION: 3 x the seed SE of C3-ND's S3 is at most 1.1 words (half the paper's S3), so a gap that size is seen.
  F5  READABLE: at least 300 learners per seed are eligible and reach criterion in both conditions (C3-ND and CLK), seed
      mean; and every seed's record of C3-ND differs from CLK's (the sleep step takes).
  CLK's own S3 is reported, not required to be zero: the model's same-day review rule (R401_SD 3) treats a same-day
  test differently from a next-day one in both arms.

COMPUTE: 2 arms x 20 seeds = 40 jobs, each a 180-day warm world at N 1500 (about 40-60 s) plus four short conditions;
3 workers at nice 15, about 15 minutes, about 1 GB each; launched detached with a tracked watcher; resumable per job
record. Reads no corpus. Records are aggregates (statistics only).

    BHH_SCRATCH=<dir> python3 diag/backhaus_heldout.py run       # resumable: the jobs, then the report
    BHH_SCRATCH=<dir> python3 diag/backhaus_heldout.py report
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
from concurrent.futures import ThreadPoolExecutor  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
for _p in (str(MODEL), str(HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import release_base as RB  # noqa: E402

OUT = HERE / "out" / "backhaus-heldout"
SCR = Path(os.environ.get("BHH_SCRATCH", "/tmp/lsim-bhh"))
SMOKE_N = os.environ.get("BHH_SMOKE_N")  # a code test only, never read
SEEDS = (0,) if SMOKE_N else tuple(range(20))
ARMS = {"C3-ND": [], "CLK": ["R401_CS=0"]}
DIGEST = "27c8636ceda0d0c5"
PARAMS = {"day": 180, "comp_q": 2, "diff": 4.3, "diff_seed": 4014, "rng_base": 4101, "words": 40.0,
          "crit_frac": 0.5, "max_trials": 4, "d_trial_s": 10.0, "pad_min": 30.0, "test_pad_min": 15.0,
          "wake_margin_min": 5.0, "bed_margin_min": 15.0}
# paper: value, sigma = |difference| / t (Table 1 and p. 78); sign check required for the ones significant there
PAPER = {"S1": (3.5, 3.5 / 6.0, True), "S2": (1.3, 1.3 / 1.7, False), "S3": (2.2, 2.2 / 2.6, True),
         "S4a": (1.0, 1.0 / 3.3, True), "S4b": (0.1, 0.1 / 0.27, False)}


# ------------------------------------------------------------------------------------------------ job side
def release_digest():
    return hashlib.sha256(json.dumps({"REL": RB.REL, "HARNESS": RB.HARNESS}, sort_keys=True).encode()).hexdigest()[:16]


def job(arm, seed):
    import numpy as np
    import world as W
    import patterns as P
    from row401_rivals import _Facts
    p = PARAMS
    if arm == "C3-ND":
        RB.assert_module(W)
        assert W.R401_CS == 1 and W.R401_SIGMA == 1.0 and W.R401_RHO == 0.0 and W.R401_TS == 1.896, "not C3-ND"
    else:
        assert W.R401_CS == 0 and W.WD_CLOCK == 1, "CLK did not take"
    w = W.build(seed)
    while w.day < p["day"]:
        W.school_day(w)
    if not hasattr(w, "wd_bd"):
        W.init_sleep(w, seed)
    n = W.N_LEARNERS
    ipc = W.ITEMS_PER_COMP
    bd, wk = np.asarray(w.wd_bd, float) / 86400.0, np.asarray(w.wd_wk, float) / 86400.0
    M = 1 / 1440.0
    S = 1 / 86400.0
    D = (1.0 - (bd - wk)) + p["pad_min"] * M
    tp = p["test_pad_min"] * M
    sched = {  # criterion end, test 1, test 2 (days from the world's calendar midnight)
        "S": (bd - tp, 1.0 + wk + tp, 1.0 + wk + tp + D),
        "W": (bd - tp - D, bd - tp, 1.0 + wk + tp)}
    # the intervals are D by construction
    assert np.allclose(sched["S"][1] - sched["S"][0], D) and np.allclose(sched["W"][1] - sched["W"][0], D)
    assert np.allclose(sched["S"][2] - sched["S"][1], D) and np.allclose(sched["W"][2] - sched["W"][1], D)
    el = ((sched["W"][0] - p["max_trials"] * p["d_trial_s"] * S >= wk + p["wake_margin_min"] * M)
          & (sched["S"][2] <= 1.0 + bd - p["bed_margin_min"] * M))

    def condition(code, key):
        f = _Facts(W, P, w, {"comp_q": p["comp_q"], "diff": p["diff"], "diff_seed": p["diff_seed"]})
        f.b.rng = np.random.default_rng([seed, p["rng_base"] + code])
        E, T1, T2 = sched[key]
        dt = p["d_trial_s"] * S
        f.study(E - p["max_trials"] * dt, m=el)
        crit = np.full(n, np.nan)
        trials = np.zeros(n)
        act = el.copy()
        for j in range(1, p["max_trials"] + 1):
            if not act.any():
                break
            _, y = f.retrieve(E - (p["max_trials"] - j) * dt, feedback=P.FEEDBACK, m=act)
            sc = np.where(act, np.nanmean(np.where(np.isnan(y.reshape(n, ipc)), 0.0, y.reshape(n, ipc)), 1), np.nan)
            done = act & (sc >= p["crit_frac"] - 1e-12)
            crit[done] = sc[done]
            trials[done] = j
            act = act & ~done
        reached = ~np.isnan(crit)

        def test(T):
            _, y = f.retrieve(T, feedback=False, m=reached)
            return np.where(reached, y.reshape(n, ipc).mean(1), np.nan)
        t1 = test(T1)
        t2 = test(T2)
        return crit, trials, t1, t2

    cs, trs, t1s, t2s = condition(0, "S")
    cw, trw, t1w, t2w = condition(1, "W")
    ca, tra, t1a, _ = condition(2, "S")  # A/A: the same schedule again, its own random stream
    cb, trb, t1b, _ = condition(3, "S")
    ok = el & ~np.isnan(cs) & ~np.isnan(cw)
    okaa = el & ~np.isnan(ca) & ~np.isnan(cb)
    K = p["words"]

    def mean(x, m=ok):
        return float(K * np.mean(x[m]))

    def se(x, m=ok):
        return float(K * np.std(x[m], ddof=1) / math.sqrt(int(m.sum())))
    g_s, g_w = t1s - cs, t1w - cw
    out = {"arm": arm, "seed": seed, "n_learners": int(n), "n_eligible": int(el.sum()), "n_ok": int(ok.sum()),
           "digest_release": release_digest(),
           "S1": mean(g_s), "S2": mean(g_w), "S3": mean(g_s - g_w), "S4a": mean(t2w - t1w), "S4b": mean(t2s - t1s),
           "S1_se_l": se(g_s), "S2_se_l": se(g_w), "S3_se_l": se(g_s - g_w), "S4a_se_l": se(t2w - t1w),
           "S4b_se_l": se(t2s - t1s),
           "crit_s": mean(cs), "crit_w": mean(cw), "t1_s": mean(t1s), "t1_w": mean(t1w), "t2_s": mean(t2s),
           "t2_w": mean(t2w), "trials_s": float(trs[ok].mean()), "trials_w": float(trw[ok].mean()),
           "first_test_diff": mean(t1s - t1w), "n_ok_aa": int(okaa.sum()), "AA": mean((t1a - ca) - (t1b - cb), okaa),
           "AA_se_l": se((t1a - ca) - (t1b - cb), okaa)}
    h = hashlib.sha256()
    for a in (cs, cw, t1s, t1w, t2s, t2w):
        h.update(np.nan_to_num(a, nan=-1.0).tobytes())
    out["record_digest"] = h.hexdigest()
    bad = [k for k, v in out.items() if isinstance(v, float) and not math.isfinite(v)]
    assert not bad, f"non-finite: {bad} n_el {int(el.sum())} n_ok {int(ok.sum())} n_okaa {int(okaa.sum())}"
    return out


def _job_main(arm, seed):
    d = SCR / "records"
    d.mkdir(parents=True, exist_ok=True)
    rec = job(arm, int(seed))
    (d / f"{arm}-s{seed}.json").write_text(json.dumps(rec, indent=1))


# ------------------------------------------------------------------------------------------------ parent side
def run():
    (SCR / "records").mkdir(parents=True, exist_ok=True)
    todo = [(a, s) for s in SEEDS for a in ARMS if not (SCR / "records" / f"{a}-s{s}.json").exists()]

    def one(js):
        a, s = js
        env = dict(os.environ)
        ov = ARMS[a] + ([f"N_LEARNERS={SMOKE_N}"] if SMOKE_N else [])
        env["OVERRIDE"] = ",".join(ov)
        env["BHH_SCRATCH"] = str(SCR)
        r = subprocess.run(["nice", "-n", "15", sys.executable, str(Path(__file__).resolve()), "job", a, str(s)],
                           env=env, cwd=str(MODEL), capture_output=True, text=True)
        if r.returncode:
            print(f"JOB FAILED {a} s{s}: {r.stderr[-1500:]}", flush=True)
        return r.returncode
    with ThreadPoolExecutor(int(os.environ.get("BHH_WORKERS", "3"))) as ex:
        rc = list(ex.map(one, todo))
    print(f"jobs {len(todo)} failed {sum(1 for r in rc if r)}", flush=True)
    if not any(rc):
        report()


def _stats(vals):
    m = sum(vals) / len(vals)
    sd = math.sqrt(sum((v - m) ** 2 for v in vals) / (len(vals) - 1)) if len(vals) > 1 else float("nan")
    return m, sd, sd / math.sqrt(len(vals))


def report():
    recs = {a: [json.loads((SCR / "records" / f"{a}-s{s}.json").read_text()) for s in SEEDS] for a in ARMS}
    assert SMOKE_N or all(r["n_learners"] == 1500 for a in ARMS for r in recs[a]), "not N 1500"
    res = {"seeds": list(SEEDS), "release_digest": release_digest(), "arms": {}}
    for a in ARMS:
        res["arms"][a] = {}
        for k in ("S1", "S2", "S3", "S4a", "S4b", "crit_s", "crit_w", "t1_s", "t1_w", "t2_s", "t2_w", "trials_s",
                  "trials_w", "first_test_diff", "AA", "n_ok"):
            m, sd, s = _stats([r[k] for r in recs[a]])
            res["arms"][a][k] = {"mean": m, "seed_sd": sd, "seed_se": s}
        res["arms"][a]["learner_level_se_S3_mean"] = sum(r["S3_se_l"] for r in recs[a]) / len(recs[a])
    c3, ck = recs["C3-ND"], recs["CLK"]
    # the floor
    d = [x["S3"] - y["S3"] for x, y in zip(c3, ck)]
    dm, dsd, dse = _stats(d)
    aam, aasd, aase = _stats([r["AA"] for r in c3])
    s3m, s3sd, s3se = _stats([r["S3"] for r in c3])
    nok_c3 = sum(r["n_ok"] for r in c3) / len(c3)
    nok_ck = sum(r["n_ok"] for r in ck) / len(ck)
    fails = []
    if release_digest() != DIGEST or any(r["digest_release"] != DIGEST for r in c3 + ck):
        fails.append("F1 BASE")
    if not (dm > 0 and dm >= 2 * dse):
        fails.append("F2 SEPARATION")
    if not abs(aam) < 2 * aase:
        fails.append("F3 A/A NULL")
    if not 3 * s3se <= 1.1:
        fails.append("F4 RESOLUTION")
    if not (nok_c3 >= 300 and nok_ck >= 300 and all(x["record_digest"] != y["record_digest"] for x, y in zip(c3, ck))):
        fails.append("F5 READABLE")
    floor = {"F2_separation": {"c3_minus_clk_mean": dm, "paired_se": dse, "ratio": dm / dse if dse else None},
             "F3_aa_c3nd": {"mean": aam, "seed_se": aase, "ratio": aam / aase if aase else None},
             "F4_resolution": {"three_seed_se_S3_words": 3 * s3se, "limit": 1.1},
             "F5_readable": {"n_ok_c3nd": nok_c3, "n_ok_clk": nok_ck},
             "CLK_S3": res["arms"]["CLK"]["S3"], "fails": fails}
    res["floor"] = floor
    lines = []
    if fails:
        lines.append(f"BACKHAUS HELD-OUT: FLOOR FAIL: NOT READ ({'; '.join(fails)})")
        res["verdict"] = lines
        _emit(res, lines)
        return
    lines.append("BACKHAUS HELD-OUT: FLOOR PASS")
    zs, ok_rep, sign = {}, {}, {}
    for k, (v, sig, need_sign) in PAPER.items():
        m, sd, s = _stats([r[k] for r in c3])
        z = (m - v) / math.sqrt(sig ** 2 + s ** 2)
        zs[k], ok_rep[k] = z, abs(z) <= 2
        sign[k] = (m > 2 * s) if need_sign else None
        res["arms"]["C3-ND"][k].update({"paper": v, "paper_sigma": sig, "z": z, "reproduced": ok_rep[k],
                                        "sign_ok": sign[k]})
    m3, _, s3 = _stats([r["S3"] for r in c3])
    if sign["S3"] and ok_rep["S3"]:
        lines.append(f"BACKHAUS S3: SLEEP ADVANTAGE REPRODUCED (model {m3:+.2f} [SE {s3:.2f}] words, paper +2.2; z {zs['S3']:+.2f})")
    elif sign["S3"]:
        lines.append(f"BACKHAUS S3: RIGHT SIGN, TOO {'SMALL' if m3 < 2.2 else 'LARGE'} (model {m3:+.2f} [SE {s3:.2f}] words, paper +2.2; z {zs['S3']:+.2f})")
    else:
        lines.append(f"BACKHAUS S3: WRONG SIGN OR NOT DISTINGUISHABLE FROM ZERO (model {m3:+.2f} [SE {s3:.2f}] words, paper +2.2; z {zs['S3']:+.2f})")
    for k, (v, sig, need_sign) in PAPER.items():
        m, sd, s = _stats([r[k] for r in c3])
        lines.append(f"BACKHAUS {k}: model {m:+.2f} [SE {s:.2f}] v paper {v:+.1f} (sigma {sig:.2f}); z {zs[k]:+.2f}; "
                     f"{'REPRODUCED' if ok_rep[k] else 'NOT REPRODUCED'}"
                     + ("" if sign[k] is None else f"; {'SIGN OK' if sign[k] else 'SIGN NOT OK'}"))
    if sign["S3"] and ok_rep["S3"] and sign["S1"] and sign["S4a"] and sum(ok_rep.values()) >= 4:
        lines.append("BACKHAUS HELD-OUT (C3-ND): PASS")
    elif sign["S3"]:
        lines.append("BACKHAUS HELD-OUT (C3-ND): PARTIAL")
    else:
        lines.append("BACKHAUS HELD-OUT (C3-ND): FAIL")
    res["verdict"] = lines
    _emit(res, lines)


def _emit(res, lines):
    OUT.mkdir(parents=True, exist_ok=True)
    if SMOKE_N:
        print("ok")
        return
    (OUT / "result.json").write_text(json.dumps(res, indent=1))
    rd = OUT / "records"
    rd.mkdir(exist_ok=True)
    for f in (SCR / "records").glob("*.json"):
        (rd / f.name).write_text(f.read_text())
    print("\n".join(lines))
    print(json.dumps({k: res["floor"][k] for k in res["floor"] if k != "fails"}, indent=1))
    for a in ARMS:
        print(a, {k: round(res["arms"][a][k]["mean"], 3) for k in ("S1", "S2", "S3", "S4a", "S4b", "crit_s", "crit_w",
                                                                    "trials_s", "trials_w", "first_test_diff", "n_ok")})


if __name__ == "__main__":
    if sys.argv[1] == "job":
        _job_main(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "run":
        run()
    else:
        report()
