#!/usr/bin/env python3
"""The known-reference study's runner: the coupling membership trial and the registry targets, with KNOWN_REF 1 and 2.
The plan is preregistration.md, committed before this file. When this file was committed, `selftest` and `check` had been run
(check passed: COUPLED on seed 0, the switch off, equalled the trial's stored run) and no world with the switch on.

    python3 run.py check              # section 5: the trial's self-checks, the leave rule's floor, and COUPLED seed 0
                                      # through this runner against the trial's stored run (one world, about a minute)
    python3 run.py trial run          # part A: KR1 and KR2 on seeds 0 to 9 (resumes; JOBS processes, default 1)
    python3 run.py trial read         # part A's reading and verdicts, to out/trial.json
    python3 run.py targets copy-base 1|2 [FOLDER]   # BASE's cached runs from the code-corrections study (default: its cache/)
    python3 run.py targets run 1|2    # part B, stage 1 (fast world) or 2 (full size): BASE, KR1, KR2 (resumes; JOBS)
    python3 run.py targets read 1|2   # part B's reading and verdicts, to out/stage1.json, out/stage2.json
    python3 run.py job ARM SEED       # one trial world (used by trial run)

Design. This file adds two settings to two existing programs and nothing else.
Part A is experiments/coupling-membership-trial/trial.py's job(): the arms KR1 and KR2 are added to its ARMS as the
release base plus KNOWN_REF 1 or 2, and its output folder is pointed here. BASE is the trial's own COUPLED arm, read from
its stored runs. Part B is experiments/code-corrections/study.py's one(), judge() and read(), with its arms replaced;
what the two amendments add (the marks, the lost targets and their verdict, the copied BASE runs) is written into its result
file afterwards (mark). The job also stores the member contrast in theta over the arm's own reference (amendment 2).
Each run is saved as it ends (out/runs/ for the trial, cache/ for the targets, which git ignores) and is not repeated.

Controls. `check` shows that this runner changes only the override: COUPLED on seed 0 gives the stored T, B and T_non to
every digit. The reading refuses to give a verdict if a floor of section 5 has not passed here (out/check.json).

What went wrong: nothing yet; the study has not been run. `selftest` exercises the verdict rule on made-up results and the
wiring of the two programs; the pooling in trial_read has not been exercised.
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
OUT, RUNS = HERE / "out", HERE / "out" / "runs"
KR = {"KR1": "KNOWN_REF=1", "KR2": "KNOWN_REF=2"}
SEEDS = list(range(10))
STATS = ("T", "B", "T_non", "B_non")
READS_L = ("SL1_", "R1_misfit", "EE1_", "EE3_")  # amendment 1: statistics whose definition selects by theta / L in the harness


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def trial_module():
    sys.path.insert(0, str(TRIAL))
    TR = load_module("membership_trial", TRIAL / "trial.py")
    for arm, setting in KR.items():
        TR.ARMS[arm] = (setting, 0, False)
    TR.OUT, TR.RUNS = OUT, RUNS
    return TR


def job(arm, seed):
    """The trial's job, and (amendment 2, point 1) the member contrast in theta over the arm's own reference, read where the
    trial reads its latent contrasts: at the start of day 135, before the sitting, from the world the sitting copies."""
    TR = trial_module()
    os.environ["OVERRIDE"] = TR.override(arm, 1.0)[0]  # world.py reads it when imported; the trial's job sets the same string
    os.chdir(TR.MODEL)
    sys.path.insert(0, str(TR.MODEL))
    import numpy as np
    import stats as S
    import world as W
    seen, real = {}, W.branch

    def branch(w):
        if w.day == TR.DAY_A and not seen:
            g = np.random.default_rng([seed, 5610]).permutation(len(w.theta)) % 2  # the trial's groups
            share = w.theta / W.known_ref(w, w.limit())
            ks, kh = ([W.comp(d, q) for q in (0, 1, 2)] for d in (W.SCIENCE, W.HISTORY))
            v, se = S.arm_gap(share[:, ks].mean(1) - share[:, kh].mean(1), g)
            seen.update(value=v, se=se)
        return real(w)
    W.branch = branch
    out = TR.job(arm, seed, write=False)
    out["latent_135"]["T_theta_over_ref"] = seen
    RUNS.mkdir(parents=True, exist_ok=True)
    (RUNS / f"{arm}-s{seed}.json").write_text(json.dumps(out, indent=1) + "\n")


def spawn(arm, seed):
    if (RUNS / f"{arm}-s{seed}.json").exists():
        return
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    r = subprocess.run([sys.executable, str(Path(__file__).resolve()), "job", arm, str(seed)], env=env, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"{arm} seed {seed} failed:\n{r.stderr[-2000:]}")
    print(arm, seed, "done", flush=True)


def stored(arm, seed, folder=RUNS):
    return json.loads((folder / f"{arm}-s{seed}.json").read_text())


def check():
    """Section 5's floors that can be run before the study: (i) the trial's self-checks, (ii) the runner on COUPLED seed 0
    against the stored run, and part B's leave rule on its planted seeds."""
    env = dict(os.environ, OMP_NUM_THREADS="1")
    res = {}
    res["trial selfcheck"] = subprocess.run([sys.executable, str(TRIAL / "trial.py"), "selfcheck"], cwd=ROOT / "model", env=env).returncode == 0
    res["trial test_stats"] = subprocess.run([sys.executable, str(TRIAL / "test_stats.py")], cwd=ROOT / "model", env=env).returncode == 0
    res["leave rule floor"] = subprocess.run([sys.executable, str(Path(__file__).resolve()), "floor"], env=env).returncode == 0
    spawn("COUPLED", 0)
    new, old = stored("COUPLED", 0), stored("COUPLED", 0, TRIAL / "out" / "runs")
    res["runner reproduces COUPLED seed 0"] = all(new[k] == old[k] for k in ("T", "B", "T_non", "B_non", "T_180", "R", "means_135", "n"))
    res["with the switch off, theta over the reference is theta over L"] = new["latent_135"]["T_theta_over_ref"] == old["latent_135"]["T_theta_over_L"]
    OUT.mkdir(exist_ok=True)
    (OUT / "check.json").write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res.items():
        print("PASS" if v else "FAIL", k)
    return all(res.values())


def trial_verdict(t, diff, t_non, manip_ok, floors_ok, arm):
    """Section 7, part A. t, diff (KR - BASE) and t_non are pool() or paired() results: value, lo, hi."""
    if floors_ok is not True:  # False: check has not been run here; a string: the floors that failed
        return [f"FLOOR FAIL: {floors_ok}" if floors_ok else "FLOOR FAIL: run.py check has not been run here"]
    if not manip_ok:
        return ["UNANSWERABLE: the extra practice did not lead"]
    if t["lo"] > 0:
        out = [f"{arm}: T POSITIVE"]
    elif t["hi"] >= 0 and diff["lo"] > 0:
        out = [f"{arm}: T NO LONGER NEGATIVE, NOT TOLD FROM 0"]
    elif t["hi"] < 0 and diff["lo"] > 0:
        out = [f"{arm}: T STILL NEGATIVE, LESS SO"]
    else:
        out = [f"{arm}: T UNCHANGED OR LOWER"]
    if t_non["lo"] <= 0 <= t_non["hi"]:
        out.append("NON-MEMBER CONTROL AT 0")
    else:
        out.append(f"NON-MEMBER CONTROL NOT AT 0 ({'+' if t_non['lo'] > 0 else '-'})")
    return out


def floors():
    f = OUT / "check.json"
    if not f.exists():
        return False
    res = json.loads(f.read_text())
    bad = [k for k, v in res.items() if not v]
    return ", ".join(bad) if bad else True


def trial_read():
    sys.path.insert(0, str(TRIAL))
    import stats as S
    base = [stored("COUPLED", s, TRIAL / "out" / "runs") for s in SEEDS]
    res = {"seeds": SEEDS, "base": {k: S.pool([r[k]["value"] for r in base], [r[k]["se"] for r in base]) for k in STATS}, "arms": {}}
    ok = floors()
    for arm, setting in KR.items():
        runs = [stored(arm, s) for s in SEEDS]
        assert all(r["override"] == setting and r["n"] == base[0]["n"] for r in runs)
        a = {k: S.pool([r[k]["value"] for r in runs], [r[k]["se"] for r in runs]) for k in STATS}
        a["minus_base"] = {k: S.paired([r[k]["value"] for r in runs], [r[k]["value"] for r in base]) for k in STATS}
        for k in ("T_log_theta", "T_theta_over_L", "T_theta_over_ref", "T_log_L"):  # reported, never counted
            a[k] = S.pool([r["latent_135"][k]["value"] for r in runs], [r["latent_135"][k]["se"] for r in runs])
        a["lead_practised"] = sum((r["latent_135"]["sum_theta_maths"][0] - r["latent_135"]["sum_theta_maths"][1]
                                   + r["latent_135"]["sum_theta_verbal"][1] - r["latent_135"]["sum_theta_verbal"][0]) / 2 for r in runs) / len(runs)
        a["manip_ok"] = all(r["manip_ok"] for r in runs)
        a["verdict"] = trial_verdict(a["T"], a["minus_base"]["T"], a["T_non"], a["manip_ok"], ok, arm)
        res["arms"][arm] = a
        print(arm, "|", " | ".join(a["verdict"]))
        print("  ", " ".join(f"{k} {a[k]['value']:+.4f} [{a[k]['lo']:+.4f}, {a[k]['hi']:+.4f}]" for k in STATS),
              f"| T minus BASE {a['minus_base']['T']['value']:+.4f} [{a['minus_base']['T']['lo']:+.4f}, {a['minus_base']['T']['hi']:+.4f}]")
    OUT.mkdir(exist_ok=True)
    (OUT / "trial.json").write_text(json.dumps(res, indent=1) + "\n")


def study_module():
    ST = load_module("code_corrections_study", ROOT / "experiments" / "code-corrections" / "study.py")
    ST.HERE = HERE
    ST.ARMS = {"BASE": []} | {arm: [setting] for arm, setting in KR.items()}
    for s in ST.STAGE.values():
        s["arms"] = list(ST.ARMS)
    return ST


def is_lost(base, on, least, ok):
    """Amendment 2, point 2: the base gives a number on at least `least` seeds, and base and rival together on fewer."""
    return sum(ok(a) for a in base) >= least and sum(ok(a) and ok(b) for a, b in zip(base, on)) < least


def targets_verdict(arm, floor_ok, leaves, lost):
    """Section 7, part B, as amendment 2 leaves it."""
    if not floor_ok:
        return "FLOOR FAIL: the leave rule misses its plant"
    if leaves:
        return f"{arm} TAKES TARGETS OUT OF BAND: refit the settings they depend on"
    if lost:
        return f"{arm} NOT SETTLED: a target could not be read"
    return f"{arm} KEEPS THE BAND SET: no registry target leaves its band"


def floor_at(ST, n, least):
    """study.py's three plants on n synthetic seeds (it plants 15 only), and a fourth: a target the base reads and the rival
    does not is lost, and is not counted as kept."""
    import random
    key = "P9_testing"
    lo, hi = ST.BANDS[key]
    sd = json.loads(ST.FT.FAST_SD.read_text())["targets"][key]["sd"]
    rng = random.Random(1)
    mid, step = (lo + hi) / 2, 4 * sd / n ** .5
    noise = [rng.gauss(0, sd) for _ in range(n)]
    c = sum(noise) / n
    inside = [mid + v - c for v in noise]
    outside = [hi + step + v - c + rng.gauss(0, sd / 10) for v in noise]
    same, leave, enter = (ST.judge(a, b, lo, hi, least) for a, b in ((inside, inside), (inside, outside), (outside, inside)))
    gone, none = [None] * n, ST.judge(inside, [None] * n, lo, hi, least)
    good = (not (same["leaves"] or same["moved"]) and leave["leaves"] and not leave["enters"] and enter["enters"] and not enter["leaves"]
            and none["base"] == "UNREAD" and not none["leaves"]
            and is_lost(inside, gone, least, ST.ok) and not is_lost(inside, inside, least, ST.ok) and not is_lost(gone, gone, least, ST.ok)
            and not is_lost(inside, inside[:least] + gone[least:], least, ST.ok) and is_lost(inside, inside[:least - 1] + gone[least - 1:], least, ST.ok)
            and targets_verdict("X", True, [], [key]) == "X NOT SETTLED: a target could not be read"
            and targets_verdict("X", True, [key], [key]).startswith("X TAKES") and targets_verdict("X", True, [], []).startswith("X KEEPS")
            and targets_verdict("X", False, [], []).startswith("FLOOR FAIL"))
    print(f"FLOOR PASS at {n} seeds" if good else f"FLOOR FAIL at {n} seeds: the leave rule misses its plant")
    return good


def floor():
    ST = study_module()
    return all([ST.floor(), floor_at(ST, 15, 6), floor_at(ST, 8, 5)])


def copy_base(stage, src):
    """Amendment 2, point 4: BASE's cached runs from the code-corrections study, in place of running the same worlds again."""
    ST = study_module()
    (HERE / "cache").mkdir(exist_ok=True)
    note = HERE / "cache" / "copied.json"
    done = json.loads(note.read_text()) if note.exists() else {}
    for seed in ST.STAGE[stage]["seeds"]:
        a, b = Path(src) / f"s{stage}-BASE-{seed}.json", HERE / "cache" / f"s{stage}-BASE-{seed}.json"
        if b.exists() or not a.exists():
            continue
        if set(json.loads(a.read_text())) != set(ST.BANDS):
            raise SystemExit(f"{a}: its keys are not the registry targets this runner reads; run BASE here instead")
        b.write_text(a.read_text())
        done.setdefault(str(stage), []).append(seed)
    note.write_text(json.dumps(done) + "\n")
    print(f"stage {stage}: BASE copied from {src} for seeds {done.get(str(stage), [])}; the others are run here")


def mark(stage):
    """What the two amendments add to the stage's result: the targets whose definition reads L and the LEAVES without them
    (amendment 1); the lost targets and the verdict they unsettle, and which BASE runs were copied (amendment 2)."""
    ST = study_module()
    f = OUT / f"stage{stage}.json"
    res = json.loads(f.read_text())
    least, seeds = ST.STAGE[stage]["least"], ST.STAGE[stage]["seeds"]
    got = {a: [json.loads((HERE / "cache" / f"s{stage}-{a}-{x}.json").read_text()) for x in seeds] for a in ST.ARMS}
    note = HERE / "cache" / "copied.json"
    res["base_copied_from_code_corrections"] = (json.loads(note.read_text()) if note.exists() else {}).get(str(stage), [])
    print(f"stage {stage}: BASE runs copied from the code-corrections study for seeds {res['base_copied_from_code_corrections']}")
    for arm, r in res["reading"].items():
        lost = [k for k in ST.BANDS if is_lost([x[k] for x in got["BASE"]], [x[k] for x in got[arm]], least, ST.ok)]
        assert set(r.get("lost", lost)) == set(lost), (arm, r.get("lost"), lost)
        r["lost"] = lost
        r["verdict"] = targets_verdict(arm, not r["verdict"].startswith("FLOOR FAIL"), r["leaves"], lost)
        r["definition_reads_L"] = [k for k in r["rows"] if k.startswith(READS_L)]
        r["leaves_without_them"] = [k for k in r["leaves"] if not k.startswith(READS_L)]
        print(arm, "|", r["verdict"], "| lost:", lost, "| definition reads L:", r["definition_reads_L"],
              "| leaves:", len(r["leaves"]), "without them:", len(r["leaves_without_them"]))
    f.write_text(json.dumps(res, indent=1) + "\n")


def selftest():
    """The reading's arithmetic on made-up pooled results: one case for each verdict string of section 7, part A."""
    def r(lo, hi):
        return dict(value=(lo + hi) / 2, lo=lo, hi=hi)
    zero = r(-.01, .01)
    cases = [((r(.01, .03), r(.02, .05), zero, True, True), ["X: T POSITIVE", "NON-MEMBER CONTROL AT 0"]),
             ((r(-.01, .02), r(.01, .04), zero, True, True), ["X: T NO LONGER NEGATIVE, NOT TOLD FROM 0", "NON-MEMBER CONTROL AT 0"]),
             ((r(-.02, -.005), r(.002, .02), r(-.02, -.01), True, True), ["X: T STILL NEGATIVE, LESS SO", "NON-MEMBER CONTROL NOT AT 0 (-)"]),
             ((r(-.03, -.01), r(-.01, .01), r(.01, .02), True, True), ["X: T UNCHANGED OR LOWER", "NON-MEMBER CONTROL NOT AT 0 (+)"]),
             ((r(-.01, .02), r(-.01, .04), zero, True, True), ["X: T UNCHANGED OR LOWER", "NON-MEMBER CONTROL AT 0"]),
             ((r(.01, .03), r(.02, .05), zero, False, True), ["UNANSWERABLE: the extra practice did not lead"]),
             ((r(.01, .03), r(.02, .05), zero, True, False), ["FLOOR FAIL: run.py check has not been run here"]),
             ((r(.01, .03), r(.02, .05), zero, True, "leave rule floor"), ["FLOOR FAIL: leave rule floor"])]
    for args, want in cases:
        got = trial_verdict(*args, "X")
        assert got == want, (got, want)
    assert floor()
    ST = study_module()
    assert list(ST.ARMS) == ["BASE", "KR1", "KR2"] and ST.ARMS["KR2"] == ["KNOWN_REF=2"] and ST.HERE == HERE
    assert all(s["arms"] == ["BASE", "KR1", "KR2"] for s in ST.STAGE.values()) and 0 not in ST.STAGE[1]["seeds"]
    assert "SL1_err".startswith(READS_L) and "EE1_peak_decile".startswith(READS_L) and not "P2_achievement".startswith(READS_L)
    TR = trial_module()
    assert TR.override("KR1", 1.0) == ("KNOWN_REF=1", 0) and TR.RUNS == RUNS and TR.VERDICT_SEEDS == SEEDS
    print("selftest ok")


if __name__ == "__main__":
    what = sys.argv[1]
    jobs = int(os.environ.get("JOBS", "1"))
    if what == "selftest":
        selftest()
    elif what == "check":
        sys.exit(0 if check() else 1)
    elif what == "floor":
        sys.exit(0 if floor() else 1)
    elif what == "targets" and sys.argv[2] == "copy-base":
        copy_base(int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else ROOT / "experiments" / "code-corrections" / "cache")
    elif what == "job":
        job(sys.argv[2], int(sys.argv[3]))
    elif what == "trial" and sys.argv[2] == "run":
        with ThreadPoolExecutor(jobs) as ex:
            list(ex.map(lambda a: spawn(*a), [(arm, s) for s in SEEDS for arm in KR]))
    elif what == "trial":
        trial_read()
    elif what == "targets" and sys.argv[2] == "run":
        ST, stage = study_module(), int(sys.argv[3])
        with ThreadPoolExecutor(jobs) as ex:
            list(ex.map(lambda a: ST.one(stage, *a), [(a, s) for s in ST.STAGE[stage]["seeds"] for a in ST.STAGE[stage]["arms"]]))
    else:
        study_module().read(int(sys.argv[3]))
        mark(int(sys.argv[3]))
