"""Row 19: G_STAB against the FSRS and DHP stability-growth terms, like for like. Arithmetic only.

BASE: none. This reads no world and runs no simulation; it evaluates published update rules at stated points and the
world's own update_stability form (world.py 2178-2190, constants R_EFF 0.8, S_EXP 0.17, MEM_FAST 1.2, FACT_DIFF 2.0 as
the fact engine passes them). Results are printed and written to out/row19/slot.json; diag/SOURCE-CHECKS.md "Row 19"
carries the reading.

Sources (each value read where it is printed; locations in SOURCE-CHECKS.md):
- FSRS v4, 4.5, 5, 6 default weights and update rules: open-spaced-repetition/awesome-fsrs wiki, "The Algorithm"
  (wiki in an earlier commit); FSRS-6 also in py-fsrs 6.3.3 scheduler.py DEFAULT_PARAMETERS and _next_recall_stability, and
  srs-benchmark models/fsrs_v6.py init_w and default_params_stddev_tensor (in an earlier commit).
- DHP (MaiMemo; Ye, Su & Cao 2022): maimemo/SSP-MMC model/utils.py cal_recall_halflife (in an earlier commit). The paper
  itself is unread (ACM, not reachable here).

Like for like. The world: S' = S (1 + G_STAB S^-S_EXP (e^(R_EFF (1 - p)) - 1)), p the attempt's success probability.
FSRS 4-6 (inter-day success): S' = S (1 + e^w8 (11 - D) S^-w9 (e^(w10 (1 - R)) - 1) [w15 if Hard] [w16 if Easy]), R the
predicted recall probability. Equating the two at the same success probability and the same S gives the G_STAB that
reproduces FSRS's stability multiplier:
    G_eq = e^w8 (11 - D) g (e^(w10 x) - 1) / (e^(0.8 x) - 1) * S^(0.17 - w9),   x = 1 - p = 1 - R, g the grade factor.
FSRS 5-6 same-day reviews use a different rule, S' = S e^(w17 (G - 3 + w18)) [S^-w19 in v6], which the world does not
have: the world applies the inter-day form to same-day repeats. The same-day G_eq is the G_STAB that gives FSRS's
same-day multiplier at the p the fact engine reads on a same-day repeat.
"""
import json
import math
import os

R_EFF, S_EXP, MEM_FAST = 0.8, 0.17, 1.2
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "row19")

# name: (w8, w9, w10, w15 hard, w16 easy, D0(Good), same-day (w17, w18, w19) or None)
def d0_v4(w4, w5):  # FSRS v4 / 4.5: D0(G) = w4 - (G - 3) w5; Good -> w4
    return w4


def d0_v5(w4, w5):  # FSRS 5 / 6: D0(G) = w4 - e^(w5 (G - 1)) + 1, clamped to [1, 10]
    return min(10.0, max(1.0, w4 - math.exp(w5 * 2) + 1))


W = {
    "FSRS v4": [0.4, 0.6, 2.4, 5.8, 4.93, 0.94, 0.86, 0.01, 1.49, 0.14, 0.94, 2.18, 0.05, 0.34, 1.26, 0.29, 2.61],
    "FSRS-4.5": [0.4872, 1.4003, 3.7145, 13.8206, 5.1618, 1.2298, 0.8975, 0.031, 1.6474, 0.1367, 1.0461, 2.1072,
                 0.0793, 0.3246, 1.587, 0.2272, 2.8755],
    "FSRS-5": [0.40255, 1.18385, 3.173, 15.69105, 7.1949, 0.5345, 1.4604, 0.0046, 1.54575, 0.1192, 1.01925, 1.9395,
               0.11, 0.29605, 2.2698, 0.2315, 2.9898, 0.51655, 0.6621],
    "FSRS-6": [0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194, 0.001, 1.8722, 0.1666, 0.796, 1.4835, 0.0614,
               0.2629, 1.6483, 0.6014, 1.8729, 0.5425, 0.0912, 0.0658, 0.1542],
}
W8_SD_FSRS6 = 0.39  # srs-benchmark fsrs_v6.py default_params_stddev_tensor[8] (the L2 prior's SD; origin not stated)


def g_eq(w, x, D, S=1.0, grade=1.0):
    w8, w9, w10 = w[8], w[9], w[10]
    return math.exp(w8) * (11 - D) * grade * (math.exp(w10 * x) - 1) / (math.exp(R_EFF * x) - 1) * S ** (S_EXP - w9)


def p_fact(R, diff, boost):
    R = min(max(R, 0.02), 0.95)
    return 1 / (1 + math.exp(-(math.log(R / (1 - R)) + boost - diff)))


def main():
    out = {"inter_day": {}, "same_day": {}, "dhp": {}, "initial_and_lapse": {}}
    for name, w in W.items():
        d0 = d0_v4(w[4], w[5]) if name in ("FSRS v4", "FSRS-4.5") else d0_v5(w[4], w[5])
        row = {"e_w8": math.exp(w[8]), "w9": w[9], "w10": w[10], "hard": w[15], "easy": w[16], "D0_good": d0,
               "slot_good_D0": math.exp(w[8]) * (11 - d0), "slot_range_D1_D10": [math.exp(w[8]) * 1, math.exp(w[8]) * 10]}
        for x in (0.1, 0.3, 0.5):
            row[f"G_eq_x{x}_D0good"] = g_eq(w, x, d0)
            row[f"G_eq_x{x}_D10"] = g_eq(w, x, 10.0)
        out["inter_day"][name] = row
    w6 = W["FSRS-6"]
    out["inter_day"]["FSRS-6"]["e_w8_pm2sd"] = [math.exp(w6[8] - 2 * W8_SD_FSRS6), math.exp(w6[8] + 2 * W8_SD_FSRS6)]

    # same day: the fact engine on a same-day repeat reads R = 1 clipped to .95 and the full fast boost
    for diff in (1.0, 2.0, 3.0):
        p = p_fact(1.0, diff, MEM_FAST)
        x = 1 - p
        unit = math.exp(R_EFF * x) - 1
        rec = {"p_same_day": p, "world_grow_at_G3_S1": 1 + 3 * unit}
        for G in (3.0, 4.24, 6.0, 13.0):
            rec[f"S_after_12_same_day_successes_G{G}_from_S1"] = _iterate(G, x, 12)
        for name, (a, b, c) in {"FSRS-5": (W["FSRS-5"][17], W["FSRS-5"][18], 0.0),
                                "FSRS-6": (w6[17], w6[18], w6[19])}.items():
            m = math.exp(a * (0 + b))  # Good (G = 3); v6 adds S^-w19, 1 at S = 1
            rec[f"{name}_same_day_multiplier_good_S1"] = m
            rec[f"{name}_G_eq_same_day"] = (m - 1) / unit
        out["same_day"][f"diff{diff}"] = rec

    # DHP: h' = h (1 + e^a d^-b h^-c (1 - p)^e), d in 1..18, h a half-life in days. Two published fits (read 21 Nov):
    # KDD 2022 eq. 12, p. 4387 (a 3.81, b .534, c .127, e .970; equals the SSP-MMC code) and TKDE 2023 eq. 18, p. 8
    # of the accepted manuscript (a 3.25, b .386, c .147, e .821; DHP-HLR refit on 220 million MaiMemo logs).
    fits = {"KDD2022": (3.81, 0.534, 0.127, 0.970), "TKDE2023": (3.25, 0.386, 0.147, 0.821)}
    for fit, (a, b, c, e) in fits.items():
        for d in (1, 5, 10, 18):
            for x in (0.1, 0.3, 0.5):
                dhp = math.exp(a) * d ** -b * x ** e
                key = f"d{d}_x{x}" if fit == "KDD2022" else f"{fit}_d{d}_x{x}"
                out["dhp"][key] = {"increment_at_h1": dhp, "G_eq_at_S1": dhp / (math.exp(R_EFF * x) - 1)}

    out["initial_and_lapse"] = {
        "FSRS-6 S0 by first rating (Again, Hard, Good, Easy)": w6[0:4],
        "FSRS-6 post-lapse S at S=0.2, D=5, R=.5": w6[11] * 5 ** -w6[12] * ((0.2 + 1) ** w6[13] - 1) * math.exp(w6[14] * 0.5),
        "FSRS-6 post-lapse S at S=1, D=8, R=.5": w6[11] * 8 ** -w6[12] * ((1 + 1) ** w6[13] - 1) * math.exp(w6[14] * 0.5),
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "slot.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


def _iterate(G, x, n, S=1.0):
    for _ in range(n):
        S *= 1 + G * S ** -S_EXP * (math.exp(R_EFF * x) - 1)
    return S


if __name__ == "__main__":
    main()
