#!/usr/bin/env python3
"""The fixed-reference study's runner: the membership trial with a twin and a control that is not q3, and the registry
targets on the fast world, with KNOWN_REF 3. The plan is preregistration.md, committed alone before this file and before
the switch.

    python3 run.py selftest           # the verdict rules on made-up results
    python3 run.py check              # section 5: the trial's self-checks, the leave rule's floor, and the release with the
                                      # practice on seed 0 through this runner against the trial's stored COUPLED run
    python3 run.py trial run          # part A: P and TWIN under KNOWN_REF 3, seeds 0 to 9 (resumes; JOBS processes, default 1)
    python3 run.py trial read         # part A's reading and verdicts, to out/trial.json
    python3 run.py targets run        # part B: BASE and KR3 on the fast world, seeds 20 to 34, seed by seed (resumes; JOBS)
    python3 run.py targets read       # part B's reading on the seeds complete in both arms, to out/targets.json
    python3 run.py job REF SEED       # one seed's two worlds under KNOWN_REF REF (used by trial run and check)

Design. Part A grows two worlds a seed with the trial's groups, practice, forms and draws (trial.py's job, whose calls are
repeated here in its order so that the release reproduces its stored numbers): P with the practice and TWIN with none.
Added after the trial's own forms at each sitting, so that nothing before them changes: 60 chess q0-2 items (the
control). Part B is experiments/code-corrections/study.py's one(), judge() and read() with arms BASE and KR3 and the
known-reference study's lost-target rule and marks.

Controls. `check` shows that this runner's P world under the release gives the trial's stored T, T_180 and T_non on
seed 0 to every digit. The reading refuses a verdict if a floor has not passed here (out/check.json).
"""
import importlib.util
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRIAL = ROOT / "experiments" / "coupling-membership-trial"
KREF = ROOT / "experiments" / "known-reference"
MODEL = ROOT / "model"
OUT, RUNS = HERE / "out", HERE / "out" / "runs"
SEEDS = list(range(10))
TARGET_SEEDS, LEAST, FAST_N = list(range(20, 35)), 6, 500
MARGIN = 0.010
N, PRACTICE_DAYS, DAY_A, DAY_B, PER_DAY, FORM, MANIP_MIN = 1500, 135, 135, 180, 8, 880100, 0.5


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def job(ref, seed, n=N, day_a=DAY_A, day_b=DAY_B, write=True):
    """Two worlds under KNOWN_REF ref: P (the trial's practice) and TWIN (none). Aggregates only."""
    os.environ["OVERRIDE"] = f"KNOWN_REF={ref}" if ref else ""
    os.chdir(MODEL)
    sys.path[:0] = [str(MODEL), str(TRIAL)]
    import time
    import numpy as np
    import stats as S
    import world as W
    assert W.KNOWN_REF == ref and (W.C_COUPLING, W.M0, W.DAYS_PER_COMP) == (0.80, 0.08, 45)
    W.N_LEARNERS = n
    g = np.random.default_rng([seed, 5610]).permutation(n) % 2
    who = [np.flatnonzero(g == 0), np.flatnonzero(g == 1)]
    subj = (W.MATHS, W.VERBAL)
    mem = {d: [W.comp(d, q) for q in (0, 1, 2)] for d in W.TAUGHT}
    non = {d: [W.comp(d, 3)] for d in (W.SCIENCE, W.HISTORY)}
    ctl = [W.comp(W.CHESS, q) for q in (0, 1, 2)]
    ks, kh = mem[W.SCIENCE], mem[W.HISTORY]

    def grow(practice):
        w = W.build(seed)
        own, done, got = np.random.default_rng([seed, 5611]), [0], {}

        def practise(x):
            done[0] += 1
            if done[0] > PRACTICE_DAYS:
                return
            main, x.rng = x.rng, own
            for idx, d in zip(who, subj):
                for q in range(PER_DAY):
                    W.attempt(x, idx, d, np.full(len(idx), W.comp(d, q)), np.full(len(idx), -1), log=False)
            x.rng = main

        def sit(day):  # the trial's calls in the trial's order, then the control form
            b = W.branch(w)
            b.rng = np.random.default_rng([seed, 5612, day])
            W.new_sitting(b)
            s = {"sm": W.test_score(b, W.SCIENCE, 60, comps=ks, form=FORM + 1),
                 "hm": W.test_score(b, W.HISTORY, 60, comps=kh, form=FORM + 2)}
            if day == day_a:
                W.test_score(b, W.MATHS, 60, comps=mem[W.MATHS], form=FORM + 3)
                W.test_score(b, W.VERBAL, 60, comps=mem[W.VERBAL], form=FORM + 4)
                for d in W.TAUGHT:
                    W.test_score(b, d, 40, comps=mem[d], form=FORM + 10 + d)
            else:
                s["sn"] = W.test_score(b, W.SCIENCE, 60, comps=non[W.SCIENCE], form=FORM + 5)
                s["hn"] = W.test_score(b, W.HISTORY, 60, comps=non[W.HISTORY], form=FORM + 6)
            s["ctl"] = W.test_score(b, W.CHESS, 60, comps=ctl, form=FORM + 7)
            L, th = w.limit(), w.theta
            s["lt_s"], s["lt_h"], s["lt_c"] = (np.log(th[:, c]).mean(1) for c in (ks, kh, ctl))
            s["lL_c"] = np.log(L[:, ctl]).mean(1)
            s["tot"] = {d: th[:, W.comp(d, 0):W.comp(d, 0) + W.PER_DOMAIN].sum(1) for d in subj}
            return s

        for day in range(day_b + 1):
            assert w.day == day
            if day in (day_a, day_b):
                got[day] = sit(day)
            if day < day_b:
                W.school_day(w, extra=practise if practice else None)
        return got

    t0 = time.time()
    P, TW = grow(True), grow(False)

    def pair(v):
        return {"value": v[0], "se": v[1]}

    def gmean(x):
        return [float(x[g == 0].mean()), float(x[g == 1].mean())]

    def cells(key_s, key_h, day, untreated):
        """P less TWIN, learner by learner: science members in one group and history members in the other, the two cells averaged.
        untreated: the group whose practice was in the subject not linked to those members."""
        gs, gh = (1, 0) if untreated else (0, 1)
        ds = (P[day][key_s] - TW[day][key_s])[g == gs]
        dh = (P[day][key_h] - TW[day][key_h])[g == gh]
        v = (ds.mean() + dh.mean()) / 2
        se = np.sqrt(ds.var(ddof=1) / len(ds) + dh.var(ddof=1) / len(dh)) / 2
        return {"value": float(v), "se": float(se), "science_cell": float(ds.mean()), "history_cell": float(dh.mean())}

    a, z, ta, tz = P[day_a], P[day_b], TW[day_a], TW[day_b]
    lead = {"sum_theta_maths": gmean(a["tot"][W.MATHS]), "sum_theta_verbal": gmean(a["tot"][W.VERBAL])}
    out = {"ref": ref, "seed": seed, "n": n, "override": os.environ["OVERRIDE"],
           "T": pair(S.arm_gap(a["sm"] - a["hm"], g)), "T_180": pair(S.arm_gap(z["sm"] - z["hm"], g)),
           "T_non": pair(S.arm_gap(z["sn"] - z["hn"], g)),
           "T_ctl": pair(S.arm_gap(z["ctl"], g)), "T_ctl_135": pair(S.arm_gap(a["ctl"], g)),
           "U": cells("sm", "hm", day_a, True), "R": cells("sm", "hm", day_a, False),
           "U_log_theta": cells("lt_s", "lt_h", day_a, True), "R_log_theta": cells("lt_s", "lt_h", day_a, False),
           "T_twin": pair(S.arm_gap(ta["sm"] - ta["hm"], g)), "T_ctl_twin": pair(S.arm_gap(tz["ctl"], g)),
           "ctl_mean_180": float(z["ctl"].mean()), "ctl_sd_180": float(z["ctl"].std(ddof=1)),
           "ctl_less_twin_180": gmean(z["ctl"] - tz["ctl"]),
           "T_log_theta": pair(S.arm_gap(a["lt_s"] - a["lt_h"], g)),
           "T_ctl_log_theta_180": pair(S.arm_gap(z["lt_c"], g)), "T_ctl_log_L_180": pair(S.arm_gap(z["lL_c"], g)),
           "means_135": {k: gmean(a[k]) for k in ("sm", "hm")}, "means_135_twin": {k: gmean(ta[k]) for k in ("sm", "hm")},
           "means_180": {k: gmean(z[k]) for k in ("sm", "hm", "sn", "hn")}, "lead": lead,
           "manip_ok": bool(lead["sum_theta_maths"][0] - lead["sum_theta_maths"][1] >= MANIP_MIN
                            and lead["sum_theta_verbal"][1] - lead["sum_theta_verbal"][0] >= MANIP_MIN),
           "seconds": round(time.time() - t0, 1)}
    if write:
        RUNS.mkdir(parents=True, exist_ok=True)
        (RUNS / f"KR{ref}-s{seed}.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def spawn(ref, seed):
    if (RUNS / f"KR{ref}-s{seed}.json").exists():
        return
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    r = subprocess.run([sys.executable, str(Path(__file__).resolve()), "job", str(ref), str(seed)], env=env, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"KNOWN_REF {ref} seed {seed} failed:\n{r.stderr[-2000:]}")
    print("KR", ref, "seed", seed, "done", flush=True)


def stored(name, seed, folder=RUNS):
    return json.loads((folder / f"{name}-s{seed}.json").read_text())


def check():
    env = dict(os.environ, OMP_NUM_THREADS="1")
    res = {}
    res["trial selfcheck"] = subprocess.run([sys.executable, str(TRIAL / "trial.py"), "selfcheck"], cwd=MODEL, env=env).returncode == 0
    res["trial test_stats"] = subprocess.run([sys.executable, str(TRIAL / "test_stats.py")], cwd=MODEL, env=env).returncode == 0
    res["leave rule floor"] = subprocess.run([sys.executable, str(KREF / "run.py"), "floor"], env=env).returncode == 0
    spawn(0, 0)
    new, old = stored("KR0", 0), stored("COUPLED", 0, TRIAL / "out" / "runs")
    res["runner reproduces COUPLED seed 0"] = (all(new[k] == old[k] for k in ("T", "T_180", "T_non", "n", "manip_ok"))
                                               and new["means_135"] == {k: old["means_135"][k] for k in ("sm", "hm")}
                                               and new["T_log_theta"] == old["latent_135"]["T_log_theta"])
    OUT.mkdir(exist_ok=True)
    (OUT / "check.json").write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res.items():
        print("PASS" if v else "FAIL", k)
    return all(res.values())


def floors():
    f = OUT / "check.json"
    if not f.exists():
        return "run.py check has not been run here"
    bad = [k for k, v in json.loads(f.read_text()).items() if not v]
    return ", ".join(bad) if bad else True


def t_verdict(t, diff, manip_ok, floors_ok, twin_fair):
    """Section 7, part A, T. t and diff (KR3 - BASE) are pooled results: value, lo, hi."""
    if floors_ok is not True:
        return f"FLOOR FAIL: {floors_ok}"
    if not twin_fair:
        return "FLOOR FAIL: the twin shows a contrast with no practice"
    if not manip_ok:
        return "UNANSWERABLE: the extra practice did not lead"
    if t["lo"] > 0:
        return "KR3: T POSITIVE"
    if t["hi"] >= 0 and diff["lo"] > 0:
        return "KR3: T NO LONGER NEGATIVE, NOT TOLD FROM 0"
    if t["hi"] < 0 and diff["lo"] > 0:
        return "KR3: T STILL NEGATIVE, LESS SO"
    return "KR3: T UNCHANGED OR LOWER"


def u_verdict(u, margin=MARGIN):
    if -margin < u["lo"] and u["hi"] < margin:
        first = f"UNTREATED GROUP HOLDS: within {margin:.3f}".replace("0.", ".") + " of its twin"
    elif u["lo"] >= margin or u["hi"] <= -margin:
        first = f"UNTREATED GROUP MOVES ({'+' if u['lo'] > 0 else '-'})"
    else:
        first = "UNTREATED GROUP NOT SETTLED"
    second = "U AT 0" if u["lo"] <= 0 <= u["hi"] else f"U NOT AT 0 ({'+' if u['lo'] > 0 else '-'})"
    return [first, second]


def ctl_verdict(t, mean):
    if not .05 <= mean <= .95:
        return "CONTROL UNREADABLE (floor)"
    if t["lo"] <= 0 <= t["hi"]:
        return "UNLINKED-AS-CAN-BE CONTROL AT 0"
    return f"UNLINKED-AS-CAN-BE CONTROL NOT AT 0 ({'+' if t['lo'] > 0 else '-'})"


def trial_read():
    sys.path.insert(0, str(TRIAL))
    import stats as S
    base = [stored("COUPLED", s, TRIAL / "out" / "runs") for s in SEEDS]
    runs = [stored("KR3", s) for s in SEEDS]
    assert all(r["override"] == "KNOWN_REF=3" and r["n"] == base[0]["n"] for r in runs)
    keys = ("T", "T_180", "T_non", "T_ctl", "T_ctl_135", "U", "R", "U_log_theta", "R_log_theta", "T_twin", "T_ctl_twin",
            "T_log_theta", "T_ctl_log_theta_180", "T_ctl_log_L_180")
    a = {k: S.pool([r[k]["value"] for r in runs], [r[k]["se"] for r in runs]) for k in keys}
    a["minus_base"] = {k: S.paired([r[k]["value"] for r in runs], [b[k]["value"] for b in base]) for k in ("T", "T_180", "T_non")}
    a["base"] = {k: S.pool([b[k]["value"] for b in base], [b[k]["se"] for b in base]) for k in ("T", "T_180", "T_non")}
    a["ctl_mean_180"] = sum(r["ctl_mean_180"] for r in runs) / len(runs)
    a["ctl_sd_180"] = sum(r["ctl_sd_180"] for r in runs) / len(runs)
    a["ctl_less_twin_180"] = [sum(r["ctl_less_twin_180"][j] for r in runs) / len(runs) for j in (0, 1)]
    a["lead_practised"] = sum((r["lead"]["sum_theta_maths"][0] - r["lead"]["sum_theta_maths"][1]
                               + r["lead"]["sum_theta_verbal"][1] - r["lead"]["sum_theta_verbal"][0]) / 2 for r in runs) / len(runs)
    a["manip_ok"] = all(r["manip_ok"] for r in runs)
    a["twin_fair_seeds"] = sum(abs(r["T_twin"]["value"]) <= 3 * r["T_twin"]["se"] for r in runs)
    a["verdict"] = [t_verdict(a["T"], a["minus_base"]["T"], a["manip_ok"], floors(), a["twin_fair_seeds"] >= 9),
                    *u_verdict(a["U"]), ctl_verdict(a["T_ctl"], a["ctl_mean_180"])]
    OUT.mkdir(exist_ok=True)
    (OUT / "trial.json").write_text(json.dumps({"seeds": SEEDS, "margin": MARGIN, "KR3": a}, indent=1) + "\n")
    print(" | ".join(a["verdict"]))
    for k in keys:
        print(f"  {k:22s} {a[k]['value']:+.4f} [{a[k]['lo']:+.4f}, {a[k]['hi']:+.4f}]")
    print("  KR3 - BASE on T        {value:+.4f} [{lo:+.4f}, {hi:+.4f}]".format(**a["minus_base"]["T"]),
          "| above 0 in", sum(v > 0 for v in a["minus_base"]["T"]["per_seed"]), "of", len(SEEDS))
    print("  chess score", round(a["ctl_mean_180"], 3), "SD", round(a["ctl_sd_180"], 3), "| each group less its twin", [round(v, 4) for v in a["ctl_less_twin_180"]],
          "| lead", round(a["lead_practised"], 2), "| twin fair in", a["twin_fair_seeds"], "of", len(SEEDS))


def study_module():
    ST = load_module("code_corrections_study", ROOT / "experiments" / "code-corrections" / "study.py")
    ST.HERE = HERE
    ST.ARMS = {"BASE": [], "KR3": ["KNOWN_REF=3"]}
    ST.STAGE = {1: dict(n=FAST_N, seeds=list(TARGET_SEEDS), arms=list(ST.ARMS), least=LEAST)}
    return ST


def complete():
    """The seeds complete in both arms, in order from the first; the reading stops at the first seed that is not."""
    done = []
    for s in TARGET_SEEDS:
        if not all((HERE / "cache" / f"s1-{a}-{s}.json").exists() for a in ("BASE", "KR3")):
            break
        done.append(s)
    return done


def targets_read():
    KR = load_module("known_reference_run", KREF / "run.py")
    ST = study_module()
    seeds = complete()
    if len(seeds) < LEAST:
        res = {"seeds": seeds, "verdict": "NOT RUN TO ITS LEAST COUNT"}
        print(res["verdict"], seeds)
    else:
        ST.STAGE[1]["seeds"] = seeds
        ST.read(1)
        f = OUT / "stage1.json"
        res = json.loads(f.read_text())
        f.unlink()
        got = {a: [json.loads((HERE / "cache" / f"s1-{a}-{x}.json").read_text()) for x in seeds] for a in ST.ARMS}
        r = res["reading"]["KR3"]
        lost = [k for k in ST.BANDS if KR.is_lost([x[k] for x in got["BASE"]], [x[k] for x in got["KR3"]], LEAST, ST.ok)]
        assert set(r.get("lost", lost)) == set(lost)
        r["lost"] = lost
        r["verdict"] = KR.targets_verdict("KR3", not r["verdict"].startswith("FLOOR FAIL"), r["leaves"], lost)
        r["definition_reads_L"] = [k for k in r["rows"] if k.startswith(KR.READS_L)]
        r["leaves_without_them"] = [k for k in r["leaves"] if not k.startswith(KR.READS_L)]
        res.update(world="fast (500 learners); no full-size stage", seeds_planned=TARGET_SEEDS, base_runs="all run here; none copied")
        print(r["verdict"], f"| fast world, {len(seeds)} seeds ({seeds[0]} to {seeds[-1]})")
        for name in ("leaves", "enters", "moved", "lost", "definition_reads_L"):
            print(f"  {name}: {r[name]}")
        for k in r["leaves"] + r["enters"]:
            x = r["rows"][k]
            print(f"  {k}: band {x['band']} base {x['m0']:.4f} ({x['base']}) KR3 {x['m1']:.4f} ({x['on']}) d {x['d']:+.4f} SE {x['se']:.4f}")
    OUT.mkdir(exist_ok=True)
    (OUT / "targets.json").write_text(json.dumps(res, indent=1) + "\n")


def selftest():
    def r(lo, hi):
        return dict(value=(lo + hi) / 2, lo=lo, hi=hi)
    cases = [((r(.01, .03), r(.02, .05), True, True, True), "KR3: T POSITIVE"),
             ((r(-.01, .02), r(.01, .04), True, True, True), "KR3: T NO LONGER NEGATIVE, NOT TOLD FROM 0"),
             ((r(-.02, -.005), r(.002, .02), True, True, True), "KR3: T STILL NEGATIVE, LESS SO"),
             ((r(-.03, -.01), r(-.01, .01), True, True, True), "KR3: T UNCHANGED OR LOWER"),
             ((r(.01, .03), r(.02, .05), False, True, True), "UNANSWERABLE: the extra practice did not lead"),
             ((r(.01, .03), r(.02, .05), True, "leave rule floor", True), "FLOOR FAIL: leave rule floor"),
             ((r(.01, .03), r(.02, .05), True, True, False), "FLOOR FAIL: the twin shows a contrast with no practice")]
    for args, want in cases:
        assert t_verdict(*args) == want, (t_verdict(*args), want)
    for u, want in ((r(.003, .007), ["UNTREATED GROUP HOLDS: within .010 of its twin", "U NOT AT 0 (+)"]),
                    (r(-.002, .003), ["UNTREATED GROUP HOLDS: within .010 of its twin", "U AT 0"]),
                    (r(-.029, -.021), ["UNTREATED GROUP MOVES (-)", "U NOT AT 0 (-)"]),
                    (r(.010, .02), ["UNTREATED GROUP MOVES (+)", "U NOT AT 0 (+)"]),
                    (r(.006, .012), ["UNTREATED GROUP NOT SETTLED", "U NOT AT 0 (+)"]),
                    (r(-.012, .001), ["UNTREATED GROUP NOT SETTLED", "U AT 0"])):
        assert u_verdict(u) == want, (u_verdict(u), want)
    assert ctl_verdict(r(-.01, .01), .3) == "UNLINKED-AS-CAN-BE CONTROL AT 0"
    assert ctl_verdict(r(.001, .01), .3) == "UNLINKED-AS-CAN-BE CONTROL NOT AT 0 (+)"
    assert ctl_verdict(r(-.01, -.001), .3) == "UNLINKED-AS-CAN-BE CONTROL NOT AT 0 (-)"
    assert ctl_verdict(r(-.01, .01), .02) == "CONTROL UNREADABLE (floor)"
    ST = study_module()
    assert list(ST.ARMS) == ["BASE", "KR3"] and ST.STAGE[1]["seeds"] == list(range(20, 35)) and ST.STAGE[1]["n"] == 500 and ST.HERE == HERE
    print("selftest ok")


if __name__ == "__main__":
    what = sys.argv[1]
    jobs = int(os.environ.get("JOBS", "1"))
    if what == "selftest":
        selftest()
    elif what == "check":
        sys.exit(0 if check() else 1)
    elif what == "job":
        job(int(sys.argv[2]), int(sys.argv[3]))
    elif what == "smoke":
        print(json.dumps(job(int(sys.argv[2]), 0, n=200, day_a=4, day_b=8, write=False), indent=1)[:1500])
    elif what == "trial" and sys.argv[2] == "run":
        with ThreadPoolExecutor(jobs) as ex:
            list(ex.map(lambda s: spawn(3, s), SEEDS))
    elif what == "trial":
        trial_read()
    elif what == "targets" and sys.argv[2] == "run":
        ST = study_module()
        with ThreadPoolExecutor(jobs) as ex:
            list(ex.map(lambda a: ST.one(1, *a), [(a, s) for s in TARGET_SEEDS for a in ST.ARMS]))
    else:
        targets_read()
