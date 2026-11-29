"""Flight 2 Amendment 12 (A12.2 (d)-(e), revision 2): the 15 E3-only null worlds of E3's null rule version 2, and the
rule's arithmetic. Pinned (flight2.NEW_FILES, the 35th file). Registration: reviews/2026-11-13-flight2-amendment-12-
DRAFT.md A12.2 (adopted for flight 2 by); code sketch reviews/2026-11-10-flight2-amendment-12-code-DIFF.md s1.

Worlds (planted outcomes only; they read the frame's non-outcome fields: learner, item, combination, opportunity, item
row counts). Each is built from reflight_floor_v3_rehearsal.truth's draws for the same seed:
  slopes_twin   s2001-s2005  the slopes world's draws in truth's order (alpha, delta, Lu, Mc, then the uniforms), Lu and
                             Mc drawn and not used, one shared slope .3 ("none" world). Self-test: bit-equal to
                             diag/g6_slopes_offset.truth_variant(df, seed, "none"), and the same draws with the slopes
                             applied ("full") bit-equal to truth(df, "slopes", seed).
  itemfreq_twin s3001-s3005  truth(df, "plain", seed): truth's itemfreq branch makes no draw of its own, so the plain world
                             of the same seed shares alpha, delta and the uniforms with truth(df, "itemfreq", seed).
                             Self-test: the construction at K = .5 is bit-equal to truth itemfreq, at K = 0 to the twin.
  itemfreq_real s3001-s3005  truth's itemfreq construction at half A's measured gradient: delta = -K z + sqrt(1 - K^2) e,
                             K = 0.110 (s4: .0568 / .2586 = .2195, times the registered 0.5; rounded once).
Judged (30): plain 10, slopes_twin 5, itemfreq_twin 5 (the 20 plain-type worlds), slopes 5, itemfreq_real 5.
Disclosed, never judged (5): itemfreq at the registered strength (the stress family).

The rule (A12.2 (e), revision 2), per set; `clauses_v2` is pure arithmetic, every value unrounded:
  1 validity       NO invalid judged world (a world is invalid when any of its five fold fits fails C7). Revision 2
                   removed revision 1's one-world allowance (Q4; the review judged it post hoc). Counted by
                   score_flight2.e3_null_rule over all 35 worlds; only the 30 judged worlds decide it.
  2 N-centring     the pooled mean of the valid judged worlds' T, t-CI at k - 1 df (2.045 for k = 30), inside +-.005,
                   on all rows and on U.
  3 N-calibration  at most 4 of the valid judged worlds' CIs exclude 0, on each set.
  4 plain-type     the mean systematic part over the valid plain-type worlds inside +-.0025, all rows.
  5 slopes paired  H_s = mean over seeds of systematic(slopes s) - systematic(slopes_twin s), pairs with both members
                   valid, inside +-.0025 (point judged; t-CI at n - 1 df printed: 2.776 at 5 pairs), all rows.
  6 item frequency (real strength) paired   H_r likewise for itemfreq_real against itemfreq_twin.
  7 stress family  itemfreq at the registered strength: its mean systematic part, its paired effect H_f against the same
                   twins, the number of its 25 fold fits over the clip cap and the range of their clipped shares; it
                   enters no clause and no string of the primary.
Because clause 1 fails on any invalid judged world, the exclusions in 2-6 (an invalid world out of every clause, a pair
with an invalid member out of its paired mean) can change no verdict: they keep the printed numbers defined.

No corpus is opened here: the caller passes the frame (a spent cache in G6; half B's run cache only after RUN-OPEN).
"""
from __future__ import annotations

import hashlib
import re

import numpy as np

ITEMFREQ_REAL_K = 0.110
SLOPE_SEEDS = (2001, 2002, 2003, 2004, 2005)      # = flight2_floor.SLOPE_SEEDS (asserted in selftest)
ITEM_SEEDS = (3001, 3002, 3003, 3004, 3005)       # = flight2_floor.ITEM_SEEDS (asserted in selftest)
E3_ONLY = ([("slopes_twin", f"s{s}", s) for s in SLOPE_SEEDS] + [("itemfreq_twin", f"s{s}", s) for s in ITEM_SEEDS]
           + [("itemfreq_real", f"s{s}", s) for s in ITEM_SEEDS])
E3_ONLY_FAMILIES = ("slopes_twin", "itemfreq_twin", "itemfreq_real")
PLAIN_TYPE = ("plain", "slopes_twin", "itemfreq_twin")
JUDGED = PLAIN_TYPE + ("slopes", "itemfreq_real")
DISCLOSED = ("itemfreq",)
PAIRS = {"slopes": "slopes_twin", "itemfreq_real": "itemfreq_twin", "itemfreq": "itemfreq_twin"}
EDGE, FAM_EDGE, MAX_EXCL_30 = 0.005, 0.0025, 4    # revision 2: no MAX_INVALID (no invalid judged world is allowed)
N_JUDGED, N_DISCLOSED = 30, 5
OUTCOME_COLUMNS = ("correct", "cfa", "inc", "hints", "help")


def e3_only_seed(family, name):
    """The seed of an E3-only world, resolved by (family, name) and never by name alone (the names s2001-s2005 and
    s3001-s3005 are also registered worlds' names). KeyError for any other world."""
    return {(f, n): s for f, n, s in E3_ONLY}[(family, name)]


def planted(df, family, seed, R):
    """(y, p_true) for an E3-only world. R = reflight_floor_v3_rehearsal, bound through flight2_floor.libs()."""
    if family == "itemfreq_twin":
        return R.truth(df, "plain", seed)
    rng = np.random.default_rng(seed)
    nl, I = int(df.user_id.max()) + 1, int(df.item_id.max()) + 1
    u, i, c = df.user_id.values, df.item_id.values, df.combo.values
    alpha = rng.normal(0, 1, nl)
    delta = rng.normal(0, 1, I)
    slope = 0.3
    if family == "slopes_twin":
        rng.normal(0, 0.5, nl)                                # Lu, drawn and not used (truth's order)
        rng.normal(0, 0.5, int(c.max()) + 1)                  # Mc, drawn and not used
    elif family == "itemfreq_real":
        lc = np.log(np.maximum(np.bincount(i, minlength=I), 1).astype(float))
        z = (lc - lc.mean()) / lc.std()
        delta = -ITEMFREQ_REAL_K * z + np.sqrt(1 - ITEMFREQ_REAL_K ** 2) * delta
    else:
        raise ValueError(family)
    pt = 1 / (1 + np.exp(-(alpha[u] - delta[i] + slope * np.log1p(df.opp.values))))
    y = (rng.random(len(df)) < pt).astype(np.int32)
    return y, pt


def world_sha(y, pt) -> str:
    """sha256 of a planted world's y (as int32) and p_true (as float64), so a world read back from a file hashes as the
    planted one did (each e3null job records it, for all 35 worlds; the scorer re-plants and compares)."""
    return hashlib.sha256(np.ascontiguousarray(y, dtype=np.int32).tobytes()
                          + np.ascontiguousarray(pt, dtype=np.float64).tobytes()).hexdigest()


def _construct(df, seed, mode, K=None):
    """Self-test only: planted's draws with the slope multipliers applied (mode 'full') or the itemfreq construction at
    an arbitrary K (mode 'K'), to check planted against R.truth bit for bit."""
    rng = np.random.default_rng(seed)
    nl, I = int(df.user_id.max()) + 1, int(df.item_id.max()) + 1
    u, i, c = df.user_id.values, df.item_id.values, df.combo.values
    alpha = rng.normal(0, 1, nl)
    delta = rng.normal(0, 1, I)
    slope = 0.3
    if mode == "full":
        Lu = np.exp(rng.normal(0, 0.5, nl))
        Mc = np.exp(rng.normal(0, 0.5, int(c.max()) + 1))
        slope = 0.3 * Lu[u] * Mc[c]
    else:
        lc = np.log(np.maximum(np.bincount(i, minlength=I), 1).astype(float))
        z = (lc - lc.mean()) / lc.std()
        delta = -K * z + np.sqrt(1 - K ** 2) * delta
    pt = 1 / (1 + np.exp(-(alpha[u] - delta[i] + slope * np.log1p(df.opp.values))))
    y = (rng.random(len(df)) < pt).astype(np.int32)
    return y, pt


def tcrit(k):
    """The t quantile at .975 with k - 1 degrees of freedom (2.045 at k = 30, 2.776 at k = 5)."""
    from scipy.stats import t
    return float(t.ppf(0.975, k - 1))


def mean_ci(v):
    """Mean, SE and t-CI (k - 1 df) of v, unrounded; mean None when empty, CI None under two values."""
    v = np.asarray(v, float)
    if len(v) < 2:
        return {"n": int(len(v)), "mean": float(v.mean()) if len(v) else None, "se": None, "ci": None}
    m, se = float(v.mean()), float(v.std(ddof=1) / np.sqrt(len(v)))
    return {"n": int(len(v)), "mean": m, "se": se, "ci": [m - tcrit(len(v)) * se, m + tcrit(len(v)) * se]}


def clauses_v2(W, valid):
    """A12.2 (e) clauses 2-7 on one set. W: [{family, world, T, ci, covers0, boot_se, systematic}] for every world (a
    world with no usable fit carries no numbers); valid: {(family, world): bool} over every world. Clause 1 (validity)
    is the caller's. Every value unrounded."""
    VJ = [w for w in W if w["family"] in JUDGED and valid[(w["family"], w["world"])] and "T" in w]
    k = len(VJ)
    if k >= 2:
        T = np.array([w["T"] for w in VJ], float)
        m, sd = float(T.mean()), float(T.std(ddof=1))
        h = tcrit(k) * sd / np.sqrt(k)
        pooled = {"k": k, "mean": m, "sd": sd, "se": sd / np.sqrt(k), "ci": [m - h, m + h], "t": tcrit(k)}
        cent = bool(-EDGE <= pooled["ci"][0] and pooled["ci"][1] <= EDGE)
        sdr = sd / float(np.median([w["boot_se"] for w in VJ]))
    else:
        pooled, cent, sdr = {"k": k, "mean": None, "sd": None, "se": None, "ci": None, "t": None}, False, None
    n_ex = sum(not w["covers0"] for w in VJ)
    sysd = {(w["family"], w["world"]): w["systematic"] for w in W if "systematic" in w}
    pt = [w["systematic"] for w in VJ if w["family"] in PLAIN_TYPE]
    fam_means = {f: (float(np.mean([w["systematic"] for w in W if w["family"] == f and "systematic" in w]))
                     if any(w["family"] == f and "systematic" in w for w in W) else None)
                 for f in ("plain",) + E3_ONLY_FAMILIES + ("slopes", "itemfreq")}

    def paired(fam):
        tw = PAIRS[fam]
        names = sorted({w["world"] for w in W if w["family"] == fam})
        use = [n for n in names if valid[(fam, n)] and valid[(tw, n)] and (fam, n) in sysd and (tw, n) in sysd]
        d = [sysd[(fam, n)] - sysd[(tw, n)] for n in use]
        return mean_ci(d) | {"pairs": use, "dropped": [n for n in names if n not in use], "per_pair": dict(zip(use, d))}
    hs, hr = paired("slopes"), paired("itemfreq_real")
    # the stress family: every stress world with computed numbers, valid or not; its twin must be valid
    tw = PAIRS["itemfreq"]
    st_names = sorted({w["world"] for w in W if w["family"] == "itemfreq"})
    st_use = [n for n in st_names if valid[(tw, n)] and ("itemfreq", n) in sysd and (tw, n) in sysd]
    hf = mean_ci([sysd[("itemfreq", n)] - sysd[(tw, n)] for n in st_use]) | {"pairs": st_use}
    pt_mean = float(np.mean(pt)) if pt else None
    return {"pooled": pooled, "N_centring": cent, "ci_excluding_0": int(n_ex), "judged_valid_worlds": k,
            "N_calibration": bool(n_ex <= MAX_EXCL_30), "sd_over_median_boot_se_report_only": sdr,
            "plain_type_mean_ci": mean_ci(pt),
            "plain_type": bool(pt_mean is not None and abs(pt_mean) <= FAM_EDGE),
            "slopes_paired_mean_ci": hs, "slopes_paired": bool(hs["mean"] is not None and abs(hs["mean"]) <= FAM_EDGE),
            "itemfreq_real_paired_mean_ci": hr,
            "itemfreq_real_paired": bool(hr["mean"] is not None and abs(hr["mean"]) <= FAM_EDGE),
            "family_mean_systematic_report_only": fam_means,
            "stress": {"systematic_mean": fam_means["itemfreq"], "paired": hf,
                       "paired_read": bool(st_names) and len(st_use) == len(st_names)}}


def stress_line(stress, clipped, cap):
    """A12.2 (e) 7, report only: `ITEM-FREQUENCY STRESS FAMILY (report only): systematic <v>, paired <v> [<lo>, <hi>],
    <n> of 25 fits over the clip cap (<min>-<max>)`, or `... paired NOT READ (invalid twins)`. clipped: the stress
    family's 25 fold fits' clipped shares (None where a record has none); four decimals, rounded once."""
    f = lambda v: "n/a" if v is None else f"{v:+.4f}"  # noqa: E731
    cs = [c for c in clipped if c is not None]
    n_over = sum(c > cap for c in cs)
    rng = f"{min(cs):.3f}-{max(cs):.3f}" if cs else "n/a"
    p = stress["paired"]
    pair = (f"paired {f(p['mean'])} [{f(p['ci'][0])}, {f(p['ci'][1])}]" if stress["paired_read"] and p.get("ci")
            else "paired NOT READ (invalid twins)")
    return (f"ITEM-FREQUENCY STRESS FAMILY (report only): systematic {f(stress['systematic_mean'])}, {pair}, "
            f"{n_over} of {N_DISCLOSED * 5} fits over the clip cap ({rng})")


STRESS_GRAMMAR = (r"^ITEM-FREQUENCY STRESS FAMILY \(report only\): systematic ([+-]\d\.\d{4}|n/a), "
                  r"(paired [+-]\d\.\d{4} \[[+-]\d\.\d{4}, [+-]\d\.\d{4}\]|paired NOT READ \(invalid twins\)), "
                  r"\d+ of 25 fits over the clip cap (\(\d\.\d{3}-\d\.\d{3}\)|\(n/a\))$")
V2_CLAUSES = ("validity", "N-centring all rows", "N-centring U", "N-calibration all rows", "N-calibration U",
              "plain-type family", "slopes paired", "item frequency (real strength) paired")
_V2C = "|".join(re.escape(c) for c in V2_CLAUSES)        # escaped: "(real strength)" holds parentheses
V2_GRAMMAR = rf"^E3 NULL RULE V2: (PASS|FAIL: ({_V2C})(, ({_V2C}))*)$"


def verdict_v2(e3n):
    """The G6 record's and the in-flight reading's version-2 string from e3_null_rule's output (clauses in A12.2 (e)'s
    order)."""
    a, u = e3n["sets"]["all"], e3n["sets"]["U"]
    fails = [nm for nm, ok in (("validity", e3n["validity"]["pass"]),
                               ("N-centring all rows", a["N_centring"]), ("N-centring U", u["N_centring"]),
                               ("N-calibration all rows", a["N_calibration"]), ("N-calibration U", u["N_calibration"]),
                               ("plain-type family", a["plain_type"]), ("slopes paired", a["slopes_paired"]),
                               ("item frequency (real strength) paired", a["itemfreq_real_paired"])) if not ok]
    return "E3 NULL RULE V2: PASS" if not fails else "E3 NULL RULE V2: FAIL: " + ", ".join(fails)


def selftest(df, R, FL, diag_truth_variant=None) -> dict:
    """Bit-for-bit checks on a spent frame (no outcome column is read: the frame is passed to planted with every outcome
    column removed): slopes_twin == diag truth_variant 'none' (when the diag function is passed); the same draws in
    mode 'full' == R.truth(df, 'slopes', s); itemfreq_twin == R.truth(df, 'plain', s); the construction at K = .5 ==
    R.truth(df, 'itemfreq', s) and at K = 0 == the twin; itemfreq_real == the construction at K = .110; the seeds
    equal flight2_floor's; the (family, name) seed map refuses a registered world."""
    no_out = df.drop(columns=[c for c in OUTCOME_COLUMNS if c in df.columns])
    eq = lambda a, b: bool(np.array_equal(a[0], b[0]) and np.array_equal(a[1], b[1]))  # noqa: E731
    chk = {"seeds equal flight2_floor's": list(SLOPE_SEEDS) == list(FL.SLOPE_SEEDS) and
           list(ITEM_SEEDS) == list(FL.ITEM_SEEDS),
           "no outcome column reaches planted": not any(c in no_out.columns for c in OUTCOME_COLUMNS)}
    for s in SLOPE_SEEDS:
        tw = planted(no_out, "slopes_twin", s, R)
        if diag_truth_variant is not None:
            chk[f"slopes_twin s{s} == truth_variant none"] = eq(tw, diag_truth_variant(df, s, "none")[:2])
        chk[f"full construction s{s} == truth slopes"] = eq(_construct(no_out, s, "full"), R.truth(df, "slopes", s))
    for s in ITEM_SEEDS:
        tw = planted(no_out, "itemfreq_twin", s, R)
        chk[f"itemfreq_twin s{s} == truth plain"] = eq(tw, R.truth(df, "plain", s))
        chk[f"K=0.5 construction s{s} == truth itemfreq"] = eq(_construct(no_out, s, "K", 0.5), R.truth(df, "itemfreq", s))
        chk[f"K=0 construction s{s} == itemfreq_twin"] = eq(_construct(no_out, s, "K", 0.0), tw)
        chk[f"K=0.110 construction s{s} == itemfreq_real"] = eq(_construct(no_out, s, "K", ITEMFREQ_REAL_K),
                                                                planted(no_out, "itemfreq_real", s, R))
    try:
        e3_only_seed("slopes", "s2001")
        chk["seed map refuses a registered world"] = False
    except KeyError:
        chk["seed map refuses a registered world"] = True
    chk["seed map resolves (family, name)"] = (e3_only_seed("slopes_twin", "s2003") == 2003
                                               and e3_only_seed("itemfreq_real", "s3005") == 3005)
    chk["35 worlds: 15 E3-only, 30 judged, 5 disclosed"] = (len(E3_ONLY) == 15 and
                                                            len(SLOPE_SEEDS) * 2 + len(ITEM_SEEDS) * 3 + 10 == 35)
    chk = {k: bool(v) for k, v in chk.items()}
    return {"pass": all(chk.values()), "checks": chk}


def selftest_arith() -> dict:
    """clauses_v2 and verdict-relevant arithmetic against a hand computation on a fixed table (no frame, no fit):
    35 worlds with known T, CIs and systematic parts; the pooled mean and t-CI, the CI count, the plain-type mean, both
    paired means with their t-CIs, the stress block, the dropping of a pair with an invalid member, and the stress
    family's exclusion from every clause."""
    fams = [("plain", f"p{i}") for i in range(10)] + [("slopes_twin", f"s{s}") for s in SLOPE_SEEDS] + \
        [("itemfreq_twin", f"s{s}") for s in ITEM_SEEDS] + [("slopes", f"s{s}") for s in SLOPE_SEEDS] + \
        [("itemfreq_real", f"s{s}") for s in ITEM_SEEDS] + [("itemfreq", f"s{s}") for s in ITEM_SEEDS]
    W = []
    for j, (f, n) in enumerate(fams):
        T = 0.0005 * ((j % 7) - 3)                              # -.0015 .. +.0015
        sy = 0.0001 * ((j % 5) - 2) + (0.001 if f == "slopes" else 0.0) + (0.0004 if f == "itemfreq_real" else 0) \
            + (0.02 if f == "itemfreq" else 0)
        W.append({"family": f, "world": n, "T": T, "ci": [T - .002, T + .002], "covers0": j % 10 != 0,
                  "boot_se": .001, "systematic": sy})
    valid = {(w["family"], w["world"]): True for w in W}
    out = {}
    c = clauses_v2(W, valid)
    VJ = [w for w in W if w["family"] != "itemfreq"]
    T = np.array([w["T"] for w in VJ])
    m, sd = T.mean(), T.std(ddof=1)
    from scipy.stats import t as _t
    h = _t.ppf(.975, 29) * sd / np.sqrt(30)
    out["pooled mean, sd and t-CI at 29 df over the 30 judged worlds"] = (
        c["pooled"]["k"] == 30 and abs(c["pooled"]["mean"] - m) < 1e-15 and abs(c["pooled"]["sd"] - sd) < 1e-15
        and abs(c["pooled"]["ci"][1] - (m + h)) < 1e-15 and abs(c["pooled"]["t"] - 2.045229642132703) < 1e-12)
    out["CI count over the 30 judged worlds only"] = c["ci_excluding_0"] == sum(not w["covers0"] for w in VJ)
    ptv = [w["systematic"] for w in VJ if w["family"] in PLAIN_TYPE]
    out["plain-type mean over the 20 plain-type worlds"] = (c["plain_type_mean_ci"]["n"] == 20 and
                                                            abs(c["plain_type_mean_ci"]["mean"] - np.mean(ptv)) < 1e-15)
    sysd = {(w["family"], w["world"]): w["systematic"] for w in W}
    hs = [sysd[("slopes", f"s{s}")] - sysd[("slopes_twin", f"s{s}")] for s in SLOPE_SEEDS]
    hr = [sysd[("itemfreq_real", f"s{s}")] - sysd[("itemfreq_twin", f"s{s}")] for s in ITEM_SEEDS]
    se = np.std(hs, ddof=1) / np.sqrt(5)
    out["slopes paired mean and t-CI at 4 df (2.776)"] = (
        abs(c["slopes_paired_mean_ci"]["mean"] - np.mean(hs)) < 1e-15
        and abs(c["slopes_paired_mean_ci"]["ci"][1] - (np.mean(hs) + 2.7764451051977987 * se)) < 1e-12)
    out["slopes paired judged on the point against .0025"] = c["slopes_paired"] == bool(abs(np.mean(hs)) <= .0025)
    out["itemfreq_real paired mean"] = abs(c["itemfreq_real_paired_mean_ci"]["mean"] - np.mean(hr)) < 1e-15
    out["stress family's +.02 reaches no clause"] = c["plain_type"] and c["N_centring"] == (
        -.005 <= m - h and m + h <= .005)
    out["stress block: systematic mean and paired over 5"] = (
        abs(c["stress"]["systematic_mean"] - np.mean([sysd[("itemfreq", f"s{s}")] for s in ITEM_SEEDS])) < 1e-15
        and c["stress"]["paired"]["n"] == 5 and c["stress"]["paired_read"])
    # a judged slopes world made to break the limit fails slopes paired alone
    W2 = [dict(w, systematic=w["systematic"] + (0.01 if (w["family"], w["world"]) == ("slopes", "s2001") else 0))
          for w in W]
    c2 = clauses_v2(W2, valid)
    out["slopes paired fails when one slopes world moves by .01"] = (c2["slopes_paired"] is False and c2["plain_type"]
                                                                     and c2["itemfreq_real_paired"])
    # one invalid judged world (a twin): dropped from the pool, its pair dropped; clause 1 is the caller's
    v1 = dict(valid)
    v1[("slopes_twin", "s2005")] = False
    W1 = [({"family": w["family"], "world": w["world"]} if (w["family"], w["world"]) == ("slopes_twin", "s2005") else w)
          for w in W]
    c1 = clauses_v2(W1, v1)
    out["one invalid judged world: pool k 29, pair s2005 dropped"] = (
        c1["pooled"]["k"] == 29 and c1["slopes_paired_mean_ci"]["dropped"] == ["s2005"]
        and c1["slopes_paired_mean_ci"]["n"] == 4 and c1["plain_type_mean_ci"]["n"] == 19)
    # an invalid stress world is still disclosed (computed), and its twin's invalidity makes the paired NOT READ
    v3 = dict(valid)
    v3[("itemfreq_twin", "s3001")] = False
    c3 = clauses_v2(W, v3)
    out["stress paired NOT READ when a twin is invalid"] = c3["stress"]["paired_read"] is False
    sl = stress_line(c3["stress"], [0.05] * 24 + [0.12], 0.10)
    out["stress line NOT READ form, 1 of 25 over the cap"] = bool(__import__("re").match(STRESS_GRAMMAR, sl)) and \
        "paired NOT READ (invalid twins)" in sl and "1 of 25 fits over the clip cap (0.050-0.120)" in sl
    sl2 = stress_line(c["stress"], [0.01] * 25, 0.10)
    out["stress line read form"] = bool(__import__("re").match(STRESS_GRAMMAR, sl2)) and "0 of 25" in sl2
    # the verdict: no allowance (revision 2): one invalid judged world fails on validity alone
    sets = {"all": c, "U": c}
    ok0 = verdict_v2({"sets": sets, "validity": {"pass": True}})
    ok1 = verdict_v2({"sets": sets, "validity": {"pass": False}})
    out["verdict PASS with no invalid judged world"] = ok0 == "E3 NULL RULE V2: PASS"
    out["verdict FAIL: validity with one invalid judged world"] = ok1 == "E3 NULL RULE V2: FAIL: validity"
    out["verdict strings in the grammar"] = all(bool(re.match(V2_GRAMMAR, s)) for s in (
        ok0, ok1, "E3 NULL RULE V2: FAIL: slopes paired", "E3 NULL RULE V2: FAIL: validity, N-centring U",
        "E3 NULL RULE V2: FAIL: " + ", ".join(V2_CLAUSES)))
    out["a clause with its parentheses dropped is not in the grammar"] = not re.match(
        V2_GRAMMAR, "E3 NULL RULE V2: FAIL: item frequency real strength paired")
    out["version-1 string not in the version-2 grammar"] = not __import__("re").match(V2_GRAMMAR, "E3 NULL RULE: PASS")
    out = {k: bool(v) for k, v in out.items()}
    return {"pass": all(out.values()), "checks": out}
