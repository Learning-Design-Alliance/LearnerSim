"""
v7q5: study choice that reads judgements of learning (PREREGISTRATION.md, v7q to v7q4; reviews K8, K10).

v7q4: an item is dropped after its first successful self-test in a session (K10); under learner control
each offered event is taken with a chance that rises with ability (opt-in or opt-out designs).

Learners choose which fact to work on (a policy drawn once), drop facts they judge known, and choose to
reread or self-test by strategy strengths that track the change in judgement they feel. Rereading
always feels productive (the answer is in working memory); a test feels productive only when it
succeeds. Judgements are not refreshed between sessions. All arms branch from the same state after
day 0, so comparisons are within learner.

    python3 choice.py --seed 0
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import numpy as np

import facts as F
import srl as S
import world as W

J_KNOWN, REVISIT = 0.8, 0.4
POLICY = (0.72, 0.23, 0.05)  # in order; lowest judgement first; at random
B0, B_S, B_U, B_B, BELIEF, ETA_S = -2.0, 8.0, 0.5, 2.0, 0.05, 0.2
SKILL_R, SK_WORST, SK_BELIEF = 0.25, 0.8, 1.0  # v7q3: self-regulatory skill
UPTAKE = {"in": 0.41, "out": 0.68}  # v7q4: share of offered practice taken (K10)
UP_B = 0.5
SESSIONS, EVENTS, FINAL = 4, 30, 11.0


class Study:
    """A learner-controlled (or program-controlled) course of study on one Facts set."""

    def __init__(self, f, J, ability, rng):
        n = len(ability)
        self.f, self.J, self.rng = f, J, rng
        skill = SKILL_R * ability + np.sqrt(1 - SKILL_R ** 2) * rng.normal(size=n)
        p_worst = S.sig(S.logit(POLICY[1]) + SK_WORST * skill)
        p_order = (1 - p_worst) * POLICY[0] / (POLICY[0] + POLICY[2])
        self.policy = (rng.random(n)[:, None] > np.c_[p_order, p_order + p_worst]).sum(1)
        self.belief = rng.random(n) < S.sig(S.logit(BELIEF) + SK_BELIEF * skill)
        self.z = ability
        self.ended = np.zeros((SESSIONS, n), bool)
        self.strength = np.zeros((n, 2))  # reread, test
        self.jol = J.jol(f, 0.1 * S.MIN, np.ones(n, bool), wm=True)
        self.dropped = np.zeros(self.jol.shape, bool)
        self.pos = np.zeros(n, int)
        self.last = np.full(n, -1)
        self.tests = np.zeros((SESSIONS, n))
        self.events = np.zeros((SESSIONS, n))

    def judge(self, t, o):
        """Judgement of every item after an event; o is the test outcome, or None after a reread."""
        cue = self.J.cue(self.f, t)
        signal = 0.0 if o is None else S.K_O * (2 * o - 1)
        j = S.sig(self.J.bias[:, None] + S.logit(cue) + signal + self.rng.normal(0, S.J_SD, cue.shape))
        return j if o is None else (1 - S.ANCHOR) * j + S.ANCHOR * o

    def choose(self, avail):
        n, N = avail.shape
        rows = np.arange(n)
        idx = (self.pos[:, None] + np.arange(N)) % N
        in_order = idx[rows, np.argmax(avail[rows[:, None], idx], 1)]
        score = np.where(avail, self.jol, np.inf)
        repeat = (avail.sum(1) > 1) & (self.last >= 0)
        score[rows[repeat], self.last[repeat]] = np.inf
        worst = np.argmin(score, 1)
        rand = np.argmax(np.where(avail, self.rng.random(avail.shape), -1), 1)
        return np.choose(self.policy, [in_order, worst, rand])

    def learner_session(self, s, drop=True, force=None, uptake=None):
        f, n = self.f, len(self.policy)
        rows = np.arange(n)
        self.dropped &= ~(self.rng.random(self.dropped.shape) < REVISIT)
        take = None if uptake is None else S.sig(S.logit(UPTAKE[uptake]) + UP_B * self.z)
        for k in range(EVENTS):
            t = 1.0 + s + k * S.MIN
            avail = ~self.dropped
            self.ended[s] |= ~avail.any(1)
            active = avail.any(1)
            if take is not None:
                active &= self.rng.random(n) < take
            item = self.choose(avail)
            j = self.jol[rows, item]
            p_test = S.sig(B0 + B_S * (self.strength[:, 1] - self.strength[:, 0]) + B_U * 4 * j * (1 - j) + B_B * self.belief)
            if force is not None:
                p_test = np.full(n, 1.0 if force == "test" else 0.0)
            test = active & (self.rng.random(n) < p_test)
            reread = active & ~test
            m = np.zeros(self.jol.shape, bool)
            m[rows, item] = True
            ok = f.retrieve(t, m & test[:, None], feedback=True)
            f.study(t, m & reread[:, None])
            o = ok[rows, item].astype(float)
            j_test = self.judge(t, o[:, None])[rows, item]
            j_read = self.judge(t, None)[rows, item]
            new = np.where(test, j_test, j_read)
            delta = new - j
            for a, who in ((1, test), (0, reread)):
                self.strength[who, a] += ETA_S * (delta[who] - self.strength[who, a])
            self.jol[rows[active], item[active]] = new[active]
            if drop:  # dropped after a successful self-test (v7q4)
                hit = active & test & (o > 0)
                self.dropped[rows[hit], item[hit]] = True
            self.pos = np.where(active, item + 1, self.pos)
            self.last = np.where(active, item, self.last)
            self.tests[s] += test
            self.events[s] += active

    def program_session(self, s, retrieval):
        """Fixed order, every event used: a retrieval with the answer, or a presentation (the v7q2 arm)."""
        for k in range(EVENTS):
            t = 1.0 + s + k * S.MIN
            m = np.zeros(self.jol.shape, bool)
            m[:, (s * EVENTS + k) % m.shape[1]] = True
            self.f.retrieve(t, m, feedback=True) if retrieval else self.f.study(t, m)
            self.events[s] += 1
            self.tests[s] += retrieval

    def final(self):
        return self.f.retrieve(FINAL, np.ones(len(self.policy), bool), feedback=False).mean(1)


def run_arm(base, kind, **kw):
    st = copy.deepcopy(base)
    for s in range(SESSIONS):
        if kind == "learner":
            st.learner_session(s, **kw)
        else:
            st.program_session(s, retrieval=(kind == "retrieval"))
    end_t = 1.0 + SESSIONS - 1 + EVENTS * S.MIN
    over = st.jol.mean(1) - st.f.p_recall(end_t).mean(1)
    return st, st.final(), over


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def d_of(a, b):
    return float((a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    fit = json.loads(Path(__file__).with_name("out").joinpath("srl-fit-v7p5.json").read_text())
    S.set_params(fit["best"])
    w = W.build(args.seed)
    ability = F.learners(w)
    n = len(ability)
    rng = np.random.default_rng(8800 + args.seed)
    dm = S.calibrate(ability, args.seed, 1.0)
    f = F.Facts(n, ability, dm, rng)
    J = S.Judge(ability, rng)
    f.study(0.0, np.ones(n, bool))
    base = Study(f, J, ability, rng)
    lc, rec_lc, over = run_arm(base, "learner")
    _, rec_keep, _ = run_arm(base, "learner", drop=False)
    _, rec_in, _ = run_arm(base, "learner", uptake="in")
    _, rec_out, _ = run_arm(base, "learner", uptake="out")
    _, rec_prog, _ = run_arm(base, "presentation")
    _, rec_ret, _ = run_arm(base, "retrieval")
    cards, rec_test, _ = run_arm(base, "learner", force="test")
    _, rec_read, _ = run_arm(base, "learner", force="reread")
    share = lc.tests.sum(0) / np.maximum(lc.events.sum(0), 1)
    by_session = lc.tests.sum(1) / np.maximum(lc.events.sum(1), 1)
    used = lc.events.sum(0) > 0
    out = {
        "difficulty": dm,
        "recall": {"learner": float(rec_lc.mean()), "no_drop": float(rec_keep.mean()), "program": float(rec_prog.mean()), "opt_in": float(rec_in.mean()), "opt_out": float(rec_out.mean()), "retrieval_program": float(rec_ret.mean()),
                   "all_test": float(rec_test.mean()), "all_reread": float(rec_read.mean())},
        "C5_drop_minus_keep": float(rec_lc.mean() - rec_keep.mean()),
        "R1_share": float(lc.tests.sum() / lc.events.sum()),
        "R1_by_session": [float(x) for x in by_session],
        "R1_change": float(by_session[-1] - by_session[0]),
        "R1_condition": float(rec_test.mean() - rec_read.mean()),
        "R4_r": corr(share[used], rec_lc[used]),
        "S2_r": corr(over, rec_lc),
        "T1_d": d_of(rec_in, rec_prog),
        "T2_r": corr(ability, rec_in - rec_prog),
        "T1_fixed_block": d_of(rec_lc, rec_prog),
        "T1_opt_out": d_of(rec_out, rec_prog),
        "ST1_share_ended": float(cards.ended.mean()),  # flashcard design (correction after v7q4)
        "ended_free_choice": float(lc.ended.mean()),
        "T1_retrieval": d_of(rec_lc, rec_ret),
        "T2_retrieval": corr(ability, rec_lc - rec_ret),
        "events_used": float(lc.events.sum(0).mean() / (SESSIONS * EVENTS)),
        "policy_recall": [float(rec_lc[lc.policy == p].mean()) for p in range(3)],
    }
    r1_testable = out["R1_condition"] > 0
    checks = {
        "C5": -0.15 <= out["C5_drop_minus_keep"] <= -0.01,
        "R1": r1_testable and 0.08 <= out["R1_share"] <= 0.25 and out["R1_change"] <= 0.05,
        "R4": 0.10 <= out["R4_r"] <= 0.45,
        "S2": out["S2_r"] <= -0.10,
        "T1": -0.15 <= out["T1_d"] <= 0.20,
        "ST1": 0.33 <= out["ST1_share_ended"] <= 0.43,
    }
    verdict = f"V7Q5: {sum(checks.values())} OF 6" + (" | failed: " + ", ".join(k for k, v in checks.items() if not v) if not all(checks.values()) else "")
    if not r1_testable:
        verdict += " | R1 untestable (testing no better than rereading)"
    Path(__file__).with_name("out").joinpath(f"choice-v7q5-seed{args.seed}.json").write_text(
        json.dumps({"verdict": verdict, "checks": checks, "stats": out}, indent=1, default=float))
    print(verdict)
    for k, v in out.items():
        print(f"  {k:20s} {v}")


if __name__ == "__main__":
    main()
