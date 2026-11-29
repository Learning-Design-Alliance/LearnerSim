"""P8 Amendment 2, STEP 1 diagnosis (spent seeds 0-9 only): decompose the practice gap between space_off and full by path.
Main-stream world as Amendment 1's counter ran it (build, SCHOOL_DAYS school days, summer decay at SUMMER_AT), N 1500,
P8's harness OVERRIDE. Read-only counters, no draw added or removed: a wrapper on world.attempt (counts), and per-day
deltas of w.assigned, w.skipped (and w.opt_n, year 2) around each school_day.
Paths per learner and taught domain: assigned = 2 per day + 2 extra (mastery rule, yesterday's accuracy < .55);
skipped (Binomial(base, p_skip)); optional (Poisson); quit loss = assigned - skipped + optional - attempts.
NO TEST IS SCORED: no P8_pre_post, no test_score, no latent level is computed or written.
Usage: traces/p8_amend2_diag.py <whole-model dir> <arm> <seed> <out.npz>"""
import os, sys, time
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
WM, arm, seed, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
assert seed in range(10), "spent seeds 0-9 only"
HP8 = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_IAFM=1"
OV = {"full": "", "space_off": ",SPACE_RULE=none", "full_q0": ",Q0=-50.0", "space_off_q0": ",SPACE_RULE=none,Q0=-50.0"}[arm]
os.environ["OVERRIDE"] = HP8 + OV
sys.path.insert(0, WM); os.chdir(WM)
import numpy as np
import world as W
assert W.SPACE_RULE == ("none" if "space_off" in arm else "v7h") and W.Q0 == (-50.0 if arm.endswith("q0") else -4.0)
t0 = time.time()
W.N_LEARNERS = 1500
n, D = W.N_LEARNERS, W.N_DOMAINS
day_att = np.zeros((n, D))
_att = W.attempt
def attempt(w, idx, d, *a, **k):
    np.add.at(day_att, (idx, d), 1)
    return _att(w, idx, d, *a, **k)
W.attempt = attempt
# sums[y, quantity, learner, domain]; quantities: 0 assigned, 1 extra_days, 2 skipped, 3 optional, 4 attempts, 5 days,
# 6 days with optional > 0, 7 practised days (count > 0)
S = np.zeros((2, 8, n, D))
w = W.build(seed)
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:
        W.decay_to(w, W.calendar(day))
    a0, s0, o0 = w.assigned.copy(), w.skipped.copy(), w.opt_n.copy()
    day_att[:] = 0
    W.school_day(w)
    y = int(day >= W.SUMMER_AT)
    da, ds = w.assigned - a0, w.skipped - s0
    if y == 1:
        do = w.opt_n - o0
    else:  # year 1: optional is not tallied by world.py; exact only with quitting off (attempts = base - skip + optional)
        do = day_att - (da - ds) if arm.endswith("q0") else np.full((n, D), np.nan)
    S[y, 0] += da; S[y, 1] += (da == 4); S[y, 2] += ds; S[y, 3] += do; S[y, 4] += day_att; S[y, 5] += 1
    S[y, 6] += do > 0; S[y, 7] += (da - ds + do) > 0
np.savez_compressed(out, S=S[:, :, :, list(W.TAUGHT)], quit_days=w.quit_days[:, list(W.TAUGHT)],
                    prac_days=w.prac_days[:, list(W.TAUGHT)], wall=time.time() - t0)
print("ok", arm, seed, round(time.time() - t0))
