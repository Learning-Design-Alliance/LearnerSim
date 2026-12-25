"""EXPLORATORY, written and run after part A's result was read (not in preregistration.md or its amendments; it changes
no verdict and no default). Why is the membership contrast T under KNOWN_REF 2 (+.058) twice what the trial's readout
check gave for a year grown under the release and read against a scaled k_tilde (+.027), and why does its non-member
control move (+.021)?

    cd model && OMP_NUM_THREADS=1 python3 ../experiments/known-reference/why_kr2.py run      # seeds 0-5, one process
    ... why_kr2.py smoke        # 200 learners, 12 days: the mechanics only, nothing kept
    ... why_kr2.py report       # out/exploratory-why-kr2.json from out/why-kr2/seed-*.json

world.py is not edited. A reference other than the three world.py has is put in by replacing known_ref in this
process only. Aggregates only are written. No registry target and no held-out statistic is read.

Already seen before this file was written (the stored ten-seed files of part A and of the coupling trial):
  T: BASE -.019, KR1 +.017, KR2 +.058. T_non: -.008, +.004, +.021. Contrast in log theta of the member skills at day
  135 (T_log_theta): BASE +.089, KR1 +.158, KR2 +.175. Contrast in log L: +.233, +.245, +.246. Mean member scores by
  group (maths group, verbal group), science then history: BASE .576 .583 / .553 .540; KR2 .593 .567 / .534 .567.
  The readout check: +.0268 for the BASE year read against k_tilde times one scalar.

Candidate causes, with the size each predicts (derived from the code and the stored files before any run here):
  G  The year was grown under KR2. attempt() draws a right answer with the known state in it, and a recalled right answer
     earns a full gain where a failure earns FAIL_LEARN (.5); the level of knowing also sets the elements a skill poses,
     and success moves the subject's expectancy and effort. In BASE the practised group's higher limit lowers its known
     state on the member skills, which brakes their growth; under KR2 its higher theta raises the known state, which
     speeds it. Predicted: the readout check's slope is .0268 / .0893 = .30 of score per unit of log-theta contrast, so
     KR2's stored contrast .175 gives T = +.053 of the +.058. A BASE year read under KR2 should read about +.027.
  P  KR2 scales k_tilde by a ratio for each skill; the readout check used one scalar for the six member skills.
     Predicted: under .003 on T (the ratios differ by skill, not by group).
  U  The untreated group's reference. Half the cohort's limit on a member skill rises about 12%, so every learner's
     reference for it rises about 6%. At the sitting that is common to the groups: predicted under .003 on T, and
     about -.015 on the untreated group's own member score. During the year it lowers the untreated group's known
     state, so it may learn less: size not derived; tested by arm N and by the twins.
  S  Saturation. The same theta contrast reads smaller where more skills are already known (KR1: +.017 for a contrast
     of .158). Predicted: the KR2 year read against k_tilde gives under half of its T.
  K  The control. q3 is tied to maths by M0 and to its own subject's q0-2, and success in a subject moves the subject's
     expectancy and effort. Predicted: T_non under KR2 is a contrast in q3's theta, read at about the members' slope,
     not something the reference does (the reference is common to the groups to 1 part in 750).
  Not tested, by the code: item and occasion composition (the forms are fixed by form id, the sitting's draws by seed
  and day, identical in every arm). Not separated: the lesson anchor from the limit's room to grow (the trial's
  ANCHOR_ONLY read +.005).

Worlds, per seed (1,500 learners, the trial's groups, practice and sittings; all share k_tilde and the group draw):
  TWIN_K  KNOWN_REF 2, no extra practice. Stores c[day, skill] = summed L / summed k_tilde at the start of each day:
          the reference path of a cohort nobody treated ("the norm").
  K       KNOWN_REF 2 with the practice: part A's KR2 world (its T is asserted equal to the stored run).
  B       the release with the practice: the trial's COUPLED world (asserted equal to the stored run).
  N       the practice, with knowing read against k_tilde x c[day, skill] of TWIN_K all year: a reference with a
          constant for each skill and day that no learner in the world can move.
  TWIN_B  the release, no extra practice.
Reads at a sitting (same state, same test draws, only the reference changed):
  L (the release), KR2, KR1, POOLED (k_tilde x one scalar for the form's skills, the readout check's form),
  NORM (k_tilde x c[day] of TWIN_K). SWAP: one world's state with the other's theta put in, read KR2.

Rules for calling a cause found, fixed before the run (six seeds, paired by seed, SE = SD / root 6 between seeds):
  G   found if T(K, KR2) - T(B, KR2) is above 0 in all six seeds and is at least 2/3 of T(K, KR2) - T(B, POOLED).
  G'  "it is theta and not other state" if T(B's state with K's theta, KR2) - T(B, KR2) is at least .8 of
      T(K, KR2) - T(B, KR2).
  P   found if |T(B, KR2) - T(B, POOLED)| is at least .005 and over 2 SE.
  U1  (at the sitting) found if |T(K, KR2) - T(K, NORM)| is at least .005 and over 2 SE.
  U2  (during the year) found if |T(K, KR2) - T(N, NORM)| is at least .005 and over 2 SE.
  U3  (level) the spill on the untreated is found if the untreated group's member score in K less the same group's
      in TWIN_K (both read KR2) is below 0 in all six seeds and at most -.005. For N (read NORM) the same difference
      is expected inside +-.005.
  U4  (theta) the untreated group's member log theta in K less TWIN_K: a cause of T if below 0 in all six seeds and
      at least a quarter of K's member log-theta contrast.
  S   found if T(K, KR1 read) is under half of T(K, KR2).
  K   "a real theta contrast" if q3's log-theta contrast at day 180 in K is above 0 in all six seeds and T_non / that
      contrast is within a factor 1.5 of T_180 / the members' contrast; "the reference" if
      |T_non(K, KR2) - T_non(K, NORM)| or |T_non(K, KR2) - T_non(N, NORM)| is at least .005 and over 2 SE.
Anything a rule does not reach is reported as a number and named as not explained.

Added after the run (the text above is as committed before it). Reading: exploratory-why-kr2.md. Two things were wrong
here: q3_L_via_practised counts q3's limit through one practised subject only (q3 is tied to both alike, so the two
cancel; do not read it), and rules U2 and U4 could not see what the twins show, that under KR2 the untreated group
carries most of T. The run took 50 processor-minutes on a shared machine, not the 40 planned.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRIAL = HERE.parent / "coupling-membership-trial"
MODEL = HERE.parent.parent / "model"
OUT = HERE / "out"
PER_SEED = OUT / "why-kr2"
sys.path.insert(0, str(TRIAL))

SEEDS = list(range(6))
N, PRACTICE_DAYS, DAY_A, DAY_B, PER_DAY, FORM = 1500, 135, 135, 180, 8, 880100


def setup():
    os.environ["OVERRIDE"] = ""
    os.chdir(MODEL)
    sys.path.insert(0, str(MODEL))
    import numpy as np
    import world as W
    import stats as S
    return np, W, S


class Lab:
    """One seed: the five worlds, their sittings and latent reads."""

    def __init__(self, seed, n=N, day_a=DAY_A, day_b=DAY_B, practice_days=PRACTICE_DAYS, check=True):
        self.np, self.W, self.S = setup()
        np, W = self.np, self.W
        self.seed, self.n, self.day_a, self.day_b, self.pdays, self.check = seed, n, day_a, day_b, practice_days, check
        W.N_LEARNERS = n
        self.orig_ref = W.known_ref
        self.g = np.random.default_rng([seed, 5610]).permutation(n) % 2
        self.who = [np.flatnonzero(self.g == 0), np.flatnonzero(self.g == 1)]
        self.ks = [W.comp(W.SCIENCE, q) for q in (0, 1, 2)]
        self.kh = [W.comp(W.HISTORY, q) for q in (0, 1, 2)]
        self.ns, self.nh = [W.comp(W.SCIENCE, 3)], [W.comp(W.HISTORY, 3)]
        self.c = None       # TWIN_K's reference path: (days + 1, K)
        self.out = {"seed": seed, "n": n}

    # ---- what knowing is read against
    def set_read(self, mode, w=None):
        np, W = self.np, self.W
        if mode == "L":
            W.KNOWN_REF, W.known_ref = 0, self.orig_ref
        elif mode in ("KR1", "KR2"):
            W.KNOWN_REF, W.known_ref = int(mode[2]), self.orig_ref
        elif mode == "NORM":
            c = self.c
            W.KNOWN_REF, W.known_ref = 2, (lambda x, L: x.k_tilde * c[min(x.day, len(c) - 1)])
        elif mode == "POOLED":  # one scalar for the member skills, one for the two q3 skills, the skill's own elsewhere
            L, k = w.limit(), w.k_tilde
            s = L.sum(0) / k.sum(0)
            for cols in (self.ks + self.kh, self.ns + self.nh):
                s[cols] = L[:, cols].mean() / k[:, cols].mean()
            W.KNOWN_REF, W.known_ref = 2, (lambda x, L_: x.k_tilde * s)
        else:
            raise ValueError(mode)

    # ---- one sitting of the trial's forms on a copy of w, read under `mode`
    def sit(self, w, day, mode, grown):
        np, W, S, g = self.np, self.W, self.S, self.g
        self.set_read(mode, w)
        try:
            b = W.branch(w)
            b.rng = np.random.default_rng([self.seed, 5612, day])
            W.new_sitting(b)
            sm = W.test_score(b, W.SCIENCE, 60, comps=self.ks, form=FORM + 1)
            hm = W.test_score(b, W.HISTORY, 60, comps=self.kh, form=FORM + 2)
            r = {"T": S.arm_gap(sm - hm, g)[0], "sm": [float(sm[g == v].mean()) for v in (0, 1)],
                 "hm": [float(hm[g == v].mean()) for v in (0, 1)]}
            if day != self.day_a:  # the trial's order of calls at day 180: the member forms, then the two q3 forms
                sn = W.test_score(b, W.SCIENCE, 60, comps=self.ns, form=FORM + 5)
                hn = W.test_score(b, W.HISTORY, 60, comps=self.nh, form=FORM + 6)
                r.update({"T_non": S.arm_gap(sn - hn, g)[0], "sn": [float(sn[g == v].mean()) for v in (0, 1)],
                          "hn": [float(hn[g == v].mean()) for v in (0, 1)]})
        finally:
            self.set_read(grown)
        return r

    # ---- latent state: aggregates only
    def latent(self, w):
        np, W, S, g = self.np, self.W, self.S, self.g
        th, L, k = w.theta, w.limit(), w.k_tilde
        sets = {"sm": self.ks, "hm": self.kh, "sn": self.ns, "hn": self.nh}
        r = {"log_theta": {a: [float(np.log(th[g == v][:, c]).mean()) for v in (0, 1)] for a, c in sets.items()},
             "log_L": {a: [float(np.log(L[g == v][:, c]).mean()) for v in (0, 1)] for a, c in sets.items()},
             "ratio": {a: float(L[:, c].sum() / k[:, c].sum()) for a, c in sets.items()}}

        def con(x, a, b):
            return S.arm_gap(x[:, a].mean(1) - x[:, b].mean(1), g)[0]

        r["T_log_theta"] = con(np.log(th), self.ks, self.kh)
        r["T_log_theta_non"] = con(np.log(th), self.ns, self.nh)
        r["T_log_L"] = con(np.log(L), self.ks, self.kh)
        r["T_log_L_non"] = con(np.log(L), self.ns, self.nh)
        # q3's limit: the part through the practised subject's skills and the part through its own subject's q0-2
        dom = lambda d: list(range(W.comp(d, 0), W.comp(d, 0) + W.PER_DOMAIN))
        part = lambda kk, cols: (th[:, cols] @ w.M[kk][:, cols].T).mean(1)
        r["q3_L_via_practised"] = S.arm_gap(part(self.ns, dom(W.MATHS)) - part(self.nh, dom(W.VERBAL)), g)[0] / float(
            L[:, self.ns + self.nh].mean())
        r["q3_L_via_own_members"] = S.arm_gap(part(self.ns, self.ks) - part(self.nh, self.kh), g)[0] / float(
            L[:, self.ns + self.nh].mean())
        for name in ("value", "beta", "helpless"):  # the subject's own states: science less history, group 0 less group 1
            x = getattr(w, name)
            r["T_" + name] = S.arm_gap(x[:, W.SCIENCE] - x[:, W.HISTORY], g)[0]
        return r

    # ---- grow one world; at_day(day, w) is called at the start of days day_a and day_b
    def grow(self, grown, practice, at_day, record_c=False):
        np, W = self.np, self.W
        t0 = time.time()
        self.set_read(grown)
        w = W.build(self.seed)
        own, done = np.random.default_rng([self.seed, 5611]), [0]

        def practise(x):
            done[0] += 1
            if done[0] > self.pdays:
                return
            main, x.rng = x.rng, own
            for idx, d in zip(self.who, (W.MATHS, W.VERBAL)):
                for q in range(PER_DAY):
                    W.attempt(x, idx, d, np.full(len(idx), W.comp(d, q)), np.full(len(idx), -1), log=False)
            x.rng = main

        c = []
        for day in range(self.day_b + 1):
            assert w.day == day
            if record_c:
                c.append(w.limit().sum(0) / w.k_tilde.sum(0))
            if day in (self.day_a, self.day_b):
                at_day(day, w)
            if day == self.day_b:
                break
            W.school_day(w, extra=practise if practice else None)
        if record_c:
            self.c = np.array(c)
        return round(time.time() - t0, 1)

    def run(self):
        np, W, o = self.np, self.W, self.out
        A, Bd = self.day_a, self.day_b
        key = lambda day: "d135" if day == A else "d180"
        secs = {}

        # TWIN_K: nobody practises; the norm path. Its sittings are read after the path is whole (NORM needs it).
        twin = {}
        secs["TWIN_K"] = self.grow("KR2", False, lambda day, w: twin.__setitem__(day, W.branch(w)), record_c=True)
        self.set_read("KR2")
        o["TWIN_K"] = {key(d): {"KR2": self.sit(w, d, "KR2", "KR2"), "NORM": self.sit(w, d, "NORM", "KR2"),
                                "latent": self.latent(w)} for d, w in twin.items()}
        o["norm_path"] = {a: [float(self.c[d][cols].mean()) for d in (0, A, Bd)] for a, cols in
                          (("members", self.ks + self.kh), ("q3", self.ns + self.nh))}
        del twin

        # K: KNOWN_REF 2 with the practice
        keepK, thK = {}, {}

        def at_K(day, w):
            o.setdefault("K", {})[key(day)] = {m: self.sit(w, day, m, "KR2") for m in ("KR2", "L", "KR1", "POOLED", "NORM")}
            o["K"][key(day)]["latent"] = self.latent(w)
            keepK[day], thK[day] = W.branch(w), w.theta.copy()

        secs["K"] = self.grow("KR2", True, at_K)
        if self.check:
            ref = json.loads((OUT / "runs" / f"KR2-s{self.seed}.json").read_text())
            assert abs(o["K"]["d135"]["KR2"]["T"] - ref["T"]["value"]) < 1e-12, "K is not part A's KR2 world"
            assert abs(o["K"]["d180"]["KR2"]["T_non"] - ref["T_non"]["value"]) < 1e-12

        # B: the release with the practice; the two swaps of theta
        def at_B(day, w):
            o.setdefault("B", {})[key(day)] = {m: self.sit(w, day, m, "L") for m in ("L", "KR2", "KR1", "POOLED", "NORM")}
            o["B"][key(day)]["latent"] = self.latent(w)
            assert np.array_equal(w.k_tilde, keepK[day].k_tilde), "the arms do not share learners"
            b = W.branch(w)
            b.theta = thK[day].copy()
            o["B"][key(day)]["SWAP_B_state_K_theta"] = self.sit(b, day, "KR2", "L")
            keepK[day].theta = w.theta.copy()
            o["B"][key(day)]["SWAP_K_state_B_theta"] = self.sit(keepK[day], day, "KR2", "L")

        secs["B"] = self.grow("L", True, at_B)
        if self.check:
            ref = json.loads((TRIAL / "out" / "runs" / f"COUPLED-s{self.seed}.json").read_text())
            assert abs(o["B"]["d135"]["L"]["T"] - ref["T"]["value"]) < 1e-12, "B is not the trial's COUPLED world"
            assert abs(o["B"]["d180"]["L"]["T_non"] - ref["T_non"]["value"]) < 1e-12
        keepK.clear()

        # N: the practice, knowing read against the norm path all year
        def at_N(day, w):
            o.setdefault("N", {})[key(day)] = {m: self.sit(w, day, m, "NORM") for m in ("NORM", "KR2")}
            o["N"][key(day)]["latent"] = self.latent(w)

        secs["N"] = self.grow("NORM", True, at_N)

        # TWIN_B: the release, nobody practises
        def at_TB(day, w):
            o.setdefault("TWIN_B", {})[key(day)] = {"L": self.sit(w, day, "L", "L"), "latent": self.latent(w)}

        secs["TWIN_B"] = self.grow("L", False, at_TB)
        self.set_read("L")
        o["seconds"] = secs
        return o


def job(seed):
    out = Lab(seed).run()
    PER_SEED.mkdir(parents=True, exist_ok=True)
    (PER_SEED / f"seed-{seed}.json").write_text(json.dumps(out, indent=1) + "\n")
    print("seed", seed, out["seconds"], flush=True)


def smoke():
    lab = Lab(0, n=200, day_a=8, day_b=12, practice_days=8, check=False)
    out = lab.run()
    flat = json.dumps(out)
    print("smoke ok", sorted(out), "finite", "NaN" not in flat and "Infinity" not in flat)


def report():
    import numpy as np
    seeds = [s for s in SEEDS if (PER_SEED / f"seed-{s}.json").exists()]
    R = [json.loads((PER_SEED / f"seed-{s}.json").read_text()) for s in seeds]

    def stat(f):
        x = np.array([f(r) for r in R], float)
        se = float(x.std(ddof=1) / len(x) ** .5) if len(x) > 1 else float("nan")
        return {"value": float(x.mean()), "se": se, "n_pos": int((x > 0).sum()), "per_seed": [float(v) for v in x]}

    T = lambda w, d, m, k="T": (lambda r: r[w][d][m][k])
    lat = lambda w, d, k: (lambda r: r[w][d]["latent"][k])
    diff = lambda f, h: (lambda r: f(r) - h(r))

    def untreated(w, d, m, twin, tm):  # the untreated group's member score less the same group's in the twin
        return lambda r: ((r[w][d][m]["sm"][1] - r[twin][d][tm]["sm"][1]) + (r[w][d][m]["hm"][0] - r[twin][d][tm]["hm"][0])) / 2

    def treated(w, d, m, twin, tm):
        return lambda r: ((r[w][d][m]["sm"][0] - r[twin][d][tm]["sm"][0]) + (r[w][d][m]["hm"][1] - r[twin][d][tm]["hm"][1])) / 2

    def th_un(w, d, twin, a="sm", b="hm"):  # log theta, untreated group, less its twin (mean of the two subjects)
        return lambda r: ((r[w][d]["latent"]["log_theta"][a][1] - r[twin][d]["latent"]["log_theta"][a][1])
                          + (r[w][d]["latent"]["log_theta"][b][0] - r[twin][d]["latent"]["log_theta"][b][0])) / 2

    def th_tr(w, d, twin, a="sm", b="hm"):
        return lambda r: ((r[w][d]["latent"]["log_theta"][a][0] - r[twin][d]["latent"]["log_theta"][a][0])
                          + (r[w][d]["latent"]["log_theta"][b][1] - r[twin][d]["latent"]["log_theta"][b][1])) / 2

    q = {}
    for w, reads in (("K", ("KR2", "L", "KR1", "POOLED", "NORM")), ("B", ("L", "KR2", "KR1", "POOLED", "NORM")),
                     ("N", ("NORM", "KR2"))):
        for m in reads:
            q[f"T_135[{w} read {m}]"] = stat(T(w, "d135", m))
            q[f"T_180[{w} read {m}]"] = stat(T(w, "d180", m))
            q[f"T_non[{w} read {m}]"] = stat(T(w, "d180", m, "T_non"))
    for sw in ("SWAP_B_state_K_theta", "SWAP_K_state_B_theta"):
        q[f"T_135[{sw} read KR2]"] = stat(T("B", "d135", sw))
        q[f"T_non[{sw} read KR2]"] = stat(T("B", "d180", sw, "T_non"))
    for w in ("K", "B", "N", "TWIN_K", "TWIN_B"):
        for d in ("d135", "d180"):
            for k in ("T_log_theta", "T_log_theta_non", "T_log_L", "T_log_L_non", "q3_L_via_practised",
                      "q3_L_via_own_members", "T_value", "T_beta", "T_helpless"):
                q[f"{k}[{w} {d}]"] = stat(lat(w, d, k))
    for w in ("K", "TWIN_K", "B"):
        for a in ("sm", "hm", "sn", "hn"):
            q[f"ratio_{a}[{w} d135]"] = stat(lambda r, w=w, a=a: r[w]["d135"]["latent"]["ratio"][a])

    gK = diff(T("K", "d135", "KR2"), T("B", "d135", "KR2"))
    rules = {
        "G: T(K,KR2) - T(B,KR2)": stat(gK),
        "G: T(K,KR2) - T(B,POOLED)": stat(diff(T("K", "d135", "KR2"), T("B", "d135", "POOLED"))),
        "G': T(B state, K theta; KR2) - T(B,KR2)": stat(diff(T("B", "d135", "SWAP_B_state_K_theta"), T("B", "d135", "KR2"))),
        "G': T(K,KR2) - T(K state, B theta; KR2)": stat(diff(T("K", "d135", "KR2"), T("B", "d135", "SWAP_K_state_B_theta"))),
        "P: T(B,KR2) - T(B,POOLED)": stat(diff(T("B", "d135", "KR2"), T("B", "d135", "POOLED"))),
        "U1: T(K,KR2) - T(K,NORM)": stat(diff(T("K", "d135", "KR2"), T("K", "d135", "NORM"))),
        "U2: T(K,KR2) - T(N,NORM)": stat(diff(T("K", "d135", "KR2"), T("N", "d135", "NORM"))),
        "U3: untreated member score, K - TWIN_K (KR2 read)": stat(untreated("K", "d135", "KR2", "TWIN_K", "KR2")),
        "U3: treated member score, K - TWIN_K (KR2 read)": stat(treated("K", "d135", "KR2", "TWIN_K", "KR2")),
        "U3: untreated member score, N - TWIN_K (NORM read)": stat(untreated("N", "d135", "NORM", "TWIN_K", "NORM")),
        "U3: treated member score, N - TWIN_K (NORM read)": stat(treated("N", "d135", "NORM", "TWIN_K", "NORM")),
        "U3: untreated member score, B - TWIN_B (L read)": stat(untreated("B", "d135", "L", "TWIN_B", "L")),
        "U3: treated member score, B - TWIN_B (L read)": stat(treated("B", "d135", "L", "TWIN_B", "L")),
        "U4: untreated member log theta, K - TWIN_K": stat(th_un("K", "d135", "TWIN_K")),
        "U4: treated member log theta, K - TWIN_K": stat(th_tr("K", "d135", "TWIN_K")),
        "U4: untreated member log theta, N - TWIN_K": stat(th_un("N", "d135", "TWIN_K")),
        "U4: treated member log theta, N - TWIN_K": stat(th_tr("N", "d135", "TWIN_K")),
        "U4: untreated member log theta, B - TWIN_B": stat(th_un("B", "d135", "TWIN_B")),
        "U4: treated member log theta, B - TWIN_B": stat(th_tr("B", "d135", "TWIN_B")),
        "S: T(K,KR1 read) / T(K,KR2)": stat(lambda r: r["K"]["d135"]["KR1"]["T"] / r["K"]["d135"]["KR2"]["T"]),
        "K: T_non(K,KR2) - T_non(K,NORM)": stat(diff(T("K", "d180", "KR2", "T_non"), T("K", "d180", "NORM", "T_non"))),
        "K: T_non(K,KR2) - T_non(N,NORM)": stat(diff(T("K", "d180", "KR2", "T_non"), T("N", "d180", "NORM", "T_non"))),
        "K: T_non(K,KR2) - T_non(B,KR2)": stat(diff(T("K", "d180", "KR2", "T_non"), T("B", "d180", "KR2", "T_non"))),
        "K: q3 untreated log theta, K - TWIN_K (d180)": stat(th_un("K", "d180", "TWIN_K", "sn", "hn")),
        "K: q3 treated log theta, K - TWIN_K (d180)": stat(th_tr("K", "d180", "TWIN_K", "sn", "hn")),
        "K: q3 untreated log theta, B - TWIN_B (d180)": stat(th_un("B", "d180", "TWIN_B", "sn", "hn")),
        "K: q3 treated log theta, B - TWIN_B (d180)": stat(th_tr("B", "d180", "TWIN_B", "sn", "hn")),
    }
    v = lambda k: (rules.get(k) or q[k])["value"]
    slope = {"members d135, K read KR2": v("T_135[K read KR2]") / v("T_log_theta[K d135]"),
             "members d135, B read KR2": v("T_135[B read KR2]") / v("T_log_theta[B d135]"),
             "members d135, B read POOLED": v("T_135[B read POOLED]") / v("T_log_theta[B d135]"),
             "members d135, N read NORM": v("T_135[N read NORM]") / v("T_log_theta[N d135]"),
             "members d180, K read KR2": v("T_180[K read KR2]") / v("T_log_theta[K d180]"),
             "q3 d180, K read KR2": v("T_non[K read KR2]") / v("T_log_theta_non[K d180]"),
             "q3 d180, N read NORM": v("T_non[N read NORM]") / v("T_log_theta_non[N d180]")}

    def big(k):
        return bool(abs(rules[k]["value"]) >= .005 and abs(rules[k]["value"]) > 2 * rules[k]["se"])

    s = len(seeds)
    g1, g2 = rules["G: T(K,KR2) - T(B,KR2)"], rules["G: T(K,KR2) - T(B,POOLED)"]
    u3, u4 = rules["U3: untreated member score, K - TWIN_K (KR2 read)"], rules["U4: untreated member log theta, K - TWIN_K"]
    kslope = slope["q3 d180, K read KR2"] / slope["members d180, K read KR2"]
    calls = {
        "G (the year grown under KR2)": bool(g1["n_pos"] == s and g1["value"] >= 2 / 3 * g2["value"]),
        "G' (theta, not other state)": bool(rules["G': T(B state, K theta; KR2) - T(B,KR2)"]["value"] >= .8 * g1["value"]),
        "P (a ratio for each skill)": big("P: T(B,KR2) - T(B,POOLED)"),
        "U1 (the untreated's reference, at the sitting)": big("U1: T(K,KR2) - T(K,NORM)"),
        "U2 (the untreated's reference, during the year)": big("U2: T(K,KR2) - T(N,NORM)"),
        "U3 (the untreated's score falls)": bool(u3["n_pos"] == 0 and u3["value"] <= -.005),
        "U3 (under the norm it does not)": bool(abs(rules["U3: untreated member score, N - TWIN_K (NORM read)"]["value"]) < .005),
        "U4 (the untreated's theta falls, a quarter of the contrast)": bool(
            u4["n_pos"] == 0 and -u4["value"] >= .25 * v("T_log_theta[K d135]")),
        "S (saturation)": bool(rules["S: T(K,KR1 read) / T(K,KR2)"]["value"] < .5),
        "K (a real theta contrast)": bool(q["T_log_theta_non[K d180]"]["n_pos"] == s and 1 / 1.5 <= kslope <= 1.5),
        "K (the reference)": bool(big("K: T_non(K,KR2) - T_non(K,NORM)") or big("K: T_non(K,KR2) - T_non(N,NORM)")),
    }
    res = {"note": "EXPLORATORY: run after part A's result was read; six seeds; changes no verdict and no default. "
                   "Rules and predictions: the docstring of why_kr2.py, committed before the run.",
           "seeds": seeds, "n_per_world": N, "calls": calls, "rules": rules, "slope_score_per_log_theta": slope,
           "q3_slope_over_member_slope": kslope, "quantities": q,
           "norm_path": {a: np.mean([r["norm_path"][a] for r in R], 0).tolist() for a in ("members", "q3")},
           "seconds_total": float(sum(sum(r["seconds"].values()) for r in R))}
    (OUT / "exploratory-why-kr2.json").write_text(json.dumps(res, indent=1) + "\n")
    for k, c in calls.items():
        print(f"{str(c):5s} {k}")
    for k, x in rules.items():
        print(f"{x['value']:+.4f} ({x['se']:.4f}) {x['n_pos']}/{s}  {k}")
    for k, x in slope.items():
        print(f"{x:.3f}  slope {k}")
    for k, x in q.items():
        print(f"{x['value']:+.4f} ({x['se']:.4f})  {k}")


if __name__ == "__main__":
    if sys.argv[1] == "run":
        for s_ in SEEDS:
            if not (PER_SEED / f"seed-{s_}.json").exists():
                job(s_)
        report()
    elif sys.argv[1] == "job":
        job(int(sys.argv[2]))
    elif sys.argv[1] == "smoke":
        smoke()
    else:
        report()
