#!/usr/bin/env python3
"""Data requests: aggregate-only analyses a data holder runs on its own machine (steward kit, version 1 format).

Each request in steward/requests/<request>/ asks one question that LearnerSim's own corpora leave open and that the
holder's data could settle. The holder runs this script on its own systems; it reads one CSV export, computes the
statistic the request names, runs a detection floor on the holder's own design, and writes one JSON file of
aggregates in the steward kit's `steward-aggregates-v1` shape. No row, no learner, item or response id, and no
per-learner value leaves the machine: every reported number is a mean, a count or an interval over many learners, and
any cell resting on fewer than 20 distinct learners is suppressed. Read the output before you send it.

    python3 steward/requests/drq.py selftest <request>                     # synthetic data shaped like yours
    python3 steward/requests/drq.py score <request> --input LOG.csv --out results.json [--map their=ours ...]
    python3 steward/requests/drq.py eedi-join --answers ... --out answers.csv   # Eedi only: build the input file

Requests: offer-log (the scheduler's prediction at serving), assigned-items (items assigned at random within a
skill), long-retention (re-tests 7 days to 2 years after practice), eedi-human-codes (a human reference for a
rule-coded misconception proxy). Each folder's README.md states the question, the fields, the statistic and the
verdict strings; its verdicts.json fixes them before any run.

The answer-log requests share one design, the one the simulation that sized them used. A re-attempt row is an answer
on a skill the learner has answered before; its gap is the seconds since the learner's previous answer on that skill,
binned into 12 log bins from 60 s to 694 days (60 x 10^(k/2) s). Learners are ordered by a salted SHA-256 of their id
and grouped into units of about 5,000 re-attempt rows; each statistic is computed per unit and summarised over units
(mean vector, covariance, number of units: the summary a two-world identifiability comparison needs), and intervals
are 95% percentile bootstrap intervals over units (each unit a block of whole learners).

Standard library only (Python 3.9 or later). About 10-30 seconds per million rows.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import sys
import tempfile
from bisect import bisect_right
from datetime import datetime, timezone
from pathlib import Path

VERSION = "1.0.0"
HERE = Path(__file__).resolve().parent
EDGES = [60.0 * 10 ** (k / 2.0) for k in range(13)]          # 60 s .. 6e7 s (694 d)
NB = 12
BAND_OF_BIN = [0, 1, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4]          # 1-3 min, 3 min-5.6 h, 5.6 h-2.3 d, 2.3-23 d, 23-694 d
NBAND = 5
UNIT_ROWS = 5000
MIN_LEARNERS = 20            # smallest number of distinct learners behind any reported cell
MIN_UNITS = 20
MISS_MAX = 0.10
CH_GROUPS = [[0], [1], [2], [3, 4, 5], [6, 7, 8, 9]]       # 1-3 min, 3-10 min, 10-32 min, 32 min-17 h, 17 h-69 d
CH_STRATA = 20
BOOT = 200
SALT = "learnersim-data-request-v1"
HOUR, DAY = 3600.0, 86400.0
REQUESTS = ("offer-log", "assigned-items", "long-retention", "eedi-human-codes")


# ------------------------------------------------------------------------------------------------ small helpers
def parse_time(s):
    s = s.strip()
    try:
        return float(s)
    except ValueError:
        pass
    d = datetime.fromisoformat(s.replace("Z", "+00:00").replace(" ", "T", 1))
    if d.tzinfo is None:
        d = d.replace(tzinfo=timezone.utc)
    return d.timestamp()


def logit(p):
    p = min(max(p, 0.02), 0.98)
    return math.log(p / (1 - p))


def expit(x):
    return 1.0 / (1.0 + math.exp(-x)) if x > -40 else 0.0


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def pct(xs, q):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    k = (len(xs) - 1) * q
    lo, hi = math.floor(k), math.ceil(k)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def rnd(x, d=6):
    if x is None:
        return None
    if isinstance(x, float):
        if math.isnan(x) or math.isinf(x):
            return None
        return round(x, d)
    return x


def hkey(s):
    return hashlib.sha256(f"{SALT}:{s}".encode()).hexdigest()


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def read_csv(path, need, optional=(), colmap=None):
    """Columns `need` (and any of `optional`) of a CSV, renamed by colmap {their name: our name}. Ids are kept as
    strings; nothing else is read."""
    colmap = colmap or {}
    out = {c: [] for c in list(need) + list(optional)}
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.reader(f)
        head = [colmap.get(h.strip(), h.strip()) for h in next(r)]
        miss = [c for c in need if c not in head]
        if miss:
            raise SystemExit(f"missing column(s) {miss}; columns found {head}. Use --map their_name=our_name.")
        pos = {c: head.index(c) for c in out if c in head}
        for c in list(out):
            if c not in pos:
                del out[c]
        for row in r:
            if not row:
                continue
            for c, i in pos.items():
                out[c].append(row[i])
    return out


# ------------------------------------------------------------------------------------------------ the shared design
class Design:
    """Re-attempt rows of an answer log, with gap bins, units and learner-hash order. Only the analysis rows are kept
    after construction; `drop` counts the rest by reason."""

    def __init__(self, raw, keep=None, extra=()):
        n = len(raw["learner"])
        lid, cid, iid = {}, {}, {}
        L = [lid.setdefault(x, len(lid)) for x in raw["learner"]]
        C = [cid.setdefault(x, len(cid)) for x in raw["skill"]]
        I = [iid.setdefault(x, len(iid)) for x in raw["item"]]
        T, Y = [], []
        self.drop = {"unparsable_time_or_outcome": 0, "first_answer_on_skill": 0, "gap_under_60_s": 0,
                     "gap_over_694_d": 0, "excluded_by_request_filter": 0}
        bad = [False] * n
        for i in range(n):
            try:
                T.append(parse_time(raw["time"][i]))
                y = float(raw["correct"][i])
                if y not in (0.0, 1.0):
                    raise ValueError
                Y.append(int(y))
            except (ValueError, TypeError):
                T.append(0.0)
                Y.append(0)
                bad[i] = True
        # first answers per (learner, item): the calibration rows for an item property, never analysis rows' outcome
        first = {}
        for i in sorted(range(n), key=lambda i: (L[i], I[i], T[i])):
            if not bad[i]:
                first.setdefault((L[i], I[i]), Y[i])
        isum, icnt = {}, {}
        for (l_, it), y in first.items():
            isum[it] = isum.get(it, 0) + y
            icnt[it] = icnt.get(it, 0) + 1
        self.item_first_rate = {it: isum[it] / icnt[it] for it in icnt}
        self.item_first_n = icnt
        order = sorted(range(n), key=lambda i: (L[i], C[i], T[i]))
        gap = [None] * n
        prev = None
        for i in order:
            if bad[i]:
                continue
            if prev is not None and L[prev] == L[i] and C[prev] == C[i]:
                gap[i] = T[i] - T[prev]
            prev = i
        rows = []
        for i in range(n):
            if bad[i]:
                self.drop["unparsable_time_or_outcome"] += 1
                continue
            g = gap[i]
            if g is None:
                self.drop["first_answer_on_skill"] += 1
                continue
            if g < EDGES[0]:
                self.drop["gap_under_60_s"] += 1
                continue
            if g >= EDGES[-1]:
                self.drop["gap_over_694_d"] += 1
                continue
            if keep is not None and not keep(i):
                self.drop["excluded_by_request_filter"] += 1
                continue
            rows.append(i)
        self.n_read = n
        self.n_learners_read, self.n_skills_read, self.n_items_read = len(lid), len(cid), len(iid)
        inv_l = {v: k for k, v in lid.items()}
        self.user = [L[i] for i in rows]
        self.comp = [C[i] for i in rows]
        self.item = [I[i] for i in rows]
        self.gap = [gap[i] for i in rows]
        self.gbin = [bisect_right(EDGES, g) - 1 for g in self.gap]
        self.y = [Y[i] for i in rows]
        self.x = {k: [raw[k][i] for i in rows] for k in extra}
        self.n = len(rows)
        cnt = {}
        for u in self.user:
            cnt[u] = cnt.get(u, 0) + 1
        ordered = sorted(cnt, key=lambda u: hkey(inv_l[u]))
        uunit, cum = {}, 0
        for u in ordered:
            uunit[u] = cum // UNIT_ROWS
            cum += cnt[u]
        self.unit = [uunit[u] for u in self.user]
        self.n_units = (max(self.unit) + 1) if self.unit else 0
        self.n_learners = len(cnt)
        # learners per unit, for the privacy note
        lu = {}
        for u, k in uunit.items():
            lu[k] = lu.get(k, 0) + 1
        self.min_learners_per_unit = min(lu.values()) if lu else 0

    def bin_cells(self):
        """Rows and distinct learners per gap bin; a bin with fewer than MIN_LEARNERS learners is suppressed."""
        rows, lset = [0] * NB, [set() for _ in range(NB)]
        lg = [0.0] * NB
        for b, u, g in zip(self.gbin, self.user, self.gap):
            rows[b] += 1
            lset[b].add(u)
            lg[b] += math.log(g)
        out = []
        for b in range(NB):
            ok = len(lset[b]) >= MIN_LEARNERS
            out.append({"bin": b, "from_s": rnd(EDGES[b], 1), "to_s": rnd(EDGES[b + 1], 1),
                        "rows": rows[b] if ok else None, "learners": len(lset[b]) if ok else None,
                        "mean_log_gap_s": rnd(lg[b] / rows[b], 4) if ok and rows[b] else None,
                        "suppressed": (not ok) and rows[b] > 0})
        return out


# ------------------------------------------------------------------------------------------------ per-unit channels
def curve_units(D, y):
    """Per unit and gap bin: the bin's mean outcome minus the unit's mean outcome (the 'curve' channel)."""
    nu = D.n_units
    s, c = [0.0] * nu, [0] * nu
    sb = [[0.0] * NB for _ in range(nu)]
    cb = [[0] * NB for _ in range(nu)]
    for k, b, v in zip(D.unit, D.gbin, y):
        s[k] += v
        c[k] += 1
        sb[k][b] += v
        cb[k][b] += 1
    return [[(sb[k][b] / cb[k][b] - s[k] / c[k]) if cb[k][b] else None for b in range(NB)] for k in range(nu)]


def _resid(keys, y):
    s, c = {}, {}
    for k, v in zip(keys, y):
        s[k] = s.get(k, 0.0) + v
        c[k] = c.get(k, 0) + 1
    return [v - s[k] / c[k] for k, v in zip(keys, y)]


def _contrast_units(D, r, grp, side, ngrp, strata=None):
    """Per unit and group: the side-1 minus side-0 mean of r within each (unit, stratum), weighted n1 n0 / (n1 + n0)."""
    acc = {}
    st = strata if strata is not None else [0] * D.n
    for k, g, sd, s_, v in zip(D.unit, grp, side, st, r):
        if g is None or sd is None:
            continue
        a = acc.setdefault((k, g, s_), [0.0, 0, 0.0, 0])
        if sd:
            a[0] += v
            a[1] += 1
        else:
            a[2] += v
            a[3] += 1
    num = [[0.0] * ngrp for _ in range(D.n_units)]
    den = [[0.0] * ngrp for _ in range(D.n_units)]
    for (k, g, _), (s1, c1, s0, c0) in acc.items():
        if c1 and c0:
            w = c1 * c0 / (c1 + c0)
            num[k][g] += w * (s1 / c1 - s0 / c0)
            den[k][g] += w
    return [[(num[k][g] / den[k][g]) if den[k][g] > 0 else None for g in range(ngrp)] for k in range(D.n_units)]


def zw_units(D, y, Z):
    """Per unit and gap band: the within-skill Z = 1 minus Z = 0 contrast of learner-by-band residual outcomes."""
    band = [BAND_OF_BIN[b] for b in D.gbin]
    r = _resid(list(zip(D.user, band)), y)
    # the stratum is the skill: the contrast is taken within (unit, skill) and pooled over skills
    return _contrast_units(D, r, band, Z, NBAND, strata=D.comp)


def ch_units(D, y, C, strata=None):
    """Per unit and gap group: chosen minus served mean of the learner-residual outcome; with strata, within strata of
    the scheduler's logged prediction."""
    gmap = {}
    for gi, bins in enumerate(CH_GROUPS):
        for b in bins:
            gmap[b] = gi
    grp = [gmap.get(b) for b in D.gbin]
    r = _resid(D.user, y)
    return _contrast_units(D, r, grp, C, len(CH_GROUPS), strata=strata)


def quantile_strata(x, k=CH_STRATA):
    xs = sorted(v for v in x if v is not None)
    cuts = [xs[int(len(xs) * j / k)] for j in range(1, k)]
    return [bisect_right(cuts, v) for v in x]


# ------------------------------------------------------------------------------------------------ summaries
def summarise(M, names):
    """Units x statistics -> the screen's summary: per-statistic mean, the covariance over units (missing values take
    the statistic's mean; a statistic missing in more than 10% of units is dropped), and the number of units."""
    nu = len(M)
    keep = [j for j in range(len(names)) if sum(1 for row in M if row[j] is None) <= MISS_MAX * nu]
    mu = {j: mean([row[j] for row in M]) for j in keep}
    X = [[row[j] if row[j] is not None else mu[j] for j in keep] for row in M]
    m = [sum(col) / nu for col in zip(*X)] if nu else []
    cov = [[sum((X[u][a] - m[a]) * (X[u][b] - m[b]) for u in range(nu)) / max(nu - 1, 1) for b in range(len(keep))]
           for a in range(len(keep))]
    return {"n_units": nu, "statistics": [names[j] for j in keep],
            "dropped_missing_over_10pct": [names[j] for j in range(len(names)) if j not in keep],
            "mean": [rnd(v, 8) for v in m], "covariance": [[rnd(v, 10) for v in row] for row in cov]}


def boot(M, fn, seed, B=BOOT):
    """fn(list of unit rows) -> number; its value on all units and a 95% percentile interval over units."""
    rng = random.Random(seed)
    v = fn(M)
    draws = []
    for _ in range(B):
        draws.append(fn([M[rng.randrange(len(M))] for _ in range(len(M))]))
    return {"value": rnd(v), "interval": [rnd(pct(draws, .025)), rnd(pct(draws, .975))],
            "interval_type": f"95% percentile bootstrap over units ({B} draws)"}


def colmean(M, j):
    return mean([row[j] for row in M])


# ------------------------------------------------------------------------------------------------ forgetting forms
def _grid(lo, hi, n):
    return [lo * (hi / lo) ** (k / (n - 1)) for k in range(n)]


def family_vectors(g):
    """Candidate curves f(g) per family on the bins' representative gaps g (None where a bin is empty)."""
    fam = {"ONE": [], "TWO": [], "PL": []}
    for tau in _grid(60, 1e8, 41):
        fam["ONE"].append([math.exp(-x / tau) if x else None for x in g])
    t1s, t2s = _grid(300, 3e6, 11), _grid(3e3, 3e7, 11)
    for t1 in t1s:
        for t2 in t2s:
            if t2 < 10 * t1:
                continue
            for s in (0.25, 0.375, 0.5, 0.625, 0.75):
                fam["TWO"].append([(s * math.exp(-x / t1) + (1 - s) * math.exp(-x / t2)) if x else None for x in g])
    for t0 in _grid(1, 1e6, 13):
        for beta in [0.05 + 0.1 * k for k in range(15)]:
            fam["PL"].append([((1 + x / t0) ** -beta) if x else None for x in g])
    return fam


def _fit(d, w, vecs):
    """Best (c, a, vector) for d ~ c + a f with a >= 0, weighted least squares over bins with data."""
    best = None
    js = [j for j in range(len(d)) if d[j] is not None and w[j] > 0]
    if len(js) < 3:
        return None
    W = sum(w[j] for j in js)
    dbar = sum(w[j] * d[j] for j in js) / W
    for f in vecs:
        if any(f[j] is None for j in js):
            continue
        fbar = sum(w[j] * f[j] for j in js) / W
        sff = sum(w[j] * (f[j] - fbar) ** 2 for j in js)
        a = sum(w[j] * (f[j] - fbar) * (d[j] - dbar) for j in js) / sff if sff > 0 else 0.0
        a = max(a, 0.0)
        c = dbar - a * fbar
        sse = sum(w[j] * (d[j] - c - a * f[j]) ** 2 for j in js)
        if best is None or sse < best[0]:
            best = (sse, c, a, f)
    return best


def _half_stats(M):
    d, w = [], []
    for j in range(NB):
        col = [row[j] for row in M if row[j] is not None]
        if len(col) >= 3:
            mu = sum(col) / len(col)
            var = sum((v - mu) ** 2 for v in col) / (len(col) - 1)
            d.append(mu)
            w.append(len(col) / max(var, 1e-6))
        else:
            d.append(None)
            w.append(0.0)
    return d, w


def crossfit(MA, MB, fam):
    """Each family fitted on one half of the units and scored on the other, both ways: weighted squared error."""
    dA, wA = _half_stats(MA)
    dB, wB = _half_stats(MB)
    out = {}
    for name, vecs in fam.items():
        tot = 0.0
        for (d1, w1), (d2, w2) in (((dA, wA), (dB, wB)), ((dB, wB), (dA, wA))):
            fit = _fit(d1, w1, vecs)
            if fit is None:
                return None
            _, c, a, f = fit
            tot += sum(w2[j] * (d2[j] - c - a * f[j]) ** 2 for j in range(NB) if d2[j] is not None and w2[j] > 0
                       and f[j] is not None)
        out[name] = tot
    return out


def form_readout(M, unit_ids, fam, seed, B=100):
    """The forgetting-law readout: each family's cross-fitted error, and the differences PL - TWO, ONE - TWO and
    PL - ONE (positive favours the second family), with a bootstrap over units within each half."""
    A = [M[k] for k in range(len(M)) if unit_ids[k] % 2 == 0]
    Bh = [M[k] for k in range(len(M)) if unit_ids[k] % 2 == 1]
    base = crossfit(A, Bh, fam)
    if base is None:
        return None
    rng = random.Random(seed)
    pairs = (("PL", "TWO"), ("ONE", "TWO"), ("PL", "ONE"))
    draws = {p: [] for p in pairs}
    for _ in range(B):
        a = [A[rng.randrange(len(A))] for _ in A]
        b = [Bh[rng.randrange(len(Bh))] for _ in Bh]
        cf = crossfit(a, b, fam)
        if cf:
            for p in pairs:
                draws[p].append(cf[p[0]] - cf[p[1]])
    it = f"95% percentile bootstrap over units within halves ({B} draws)"
    out = {"crossfit_error": {k: rnd(v) for k, v in base.items()}}
    for p in pairs:
        out[f"{p[0]}_minus_{p[1]}"] = {"value": rnd(base[p[0]] - base[p[1]]),
                                       "interval": [rnd(pct(draws[p], .025)), rnd(pct(draws[p], .975))],
                                       "interval_type": it}
    return out


# ------------------------------------------------------------------------------------------------ planted outcomes
def trace(spec, g):
    k = spec[0]
    if k == "TWO":
        return 0.5 * math.exp(-g / (2 * HOUR)) + 0.5 * math.exp(-g / (20 * DAY))
    if k == "PL":
        return (1 + g / spec[1]) ** -spec[2]
    raise ValueError(spec)


def latent_offsets(D):
    """A learner and an item offset on the logit scale from the data's own means (a plant's base: it keeps who is
    strong and what is hard, and nothing of the gap)."""
    tot = sum(D.y) / max(D.n, 1)
    base = logit(tot)
    su, cu, si, ci = {}, {}, {}, {}
    for u, i, v in zip(D.user, D.item, D.y):
        su[u] = su.get(u, 0) + v
        cu[u] = cu.get(u, 0) + 1
        si[i] = si.get(i, 0) + v
        ci[i] = ci.get(i, 0) + 1
    au = {u: logit((su[u] + tot) / (cu[u] + 1)) - base for u in su}
    ei = {i: logit((si[i] + tot) / (ci[i] + 1)) - base for i in si}
    return base, au, ei


def plant(D, eta_extra, seed):
    """Bernoulli outcomes: base + learner + item offsets + eta_extra(row), centred so the mean accuracy is kept."""
    base, au, ei = latent_offsets(D)
    ex = [eta_extra(k) for k in range(D.n)]
    shift = sum(ex) / max(len(ex), 1)
    rng = random.Random(seed)
    return [1 if rng.random() < expit(base + au[u] + ei[i] + e - shift) else 0
            for u, i, e in zip(D.user, D.item, ex)]


# ------------------------------------------------------------------------------------------------ verdict helpers
def judge(stat, v):
    """A statistic's verdict from its 95% interval [lo, hi] and the verdicts file's rule: if_beyond when the interval
    lies wholly beyond +-beyond (the data sit outside both worlds along their axis); if_above when lo > above;
    if_below when hi < below; if_within when the interval lies inside (-band, band); otherwise `otherwise`."""
    lo, hi = stat.get("interval", [None, None])
    if lo is None or hi is None:
        return v["unanswerable"]
    if "beyond" in v and (lo > v["beyond"] or hi < -v["beyond"]):
        return v["if_beyond"]
    if lo > v["above"]:
        return v["if_above"]
    if "below" in v and hi < v["below"]:
        return v["if_below"]
    if "band" in v and lo > -v["band"] and hi < v["band"]:
        return v["if_within"]
    return v["otherwise"]


def load_verdicts(req):
    return json.loads((HERE / req / "verdicts.json").read_text())


def header(req, V, input_path, extra_inputs=()):
    import platform
    return {"format": "steward-aggregates-v1", "request": req, "verdicts_id": V["id"], "script_version": VERSION,
            "run": {"input_sha256": sha256_file(input_path) if input_path else None,
                    "extra_inputs_sha256": [sha256_file(p) for p in extra_inputs],
                    "verdicts_sha256": sha256_file(HERE / req / "verdicts.json"),
                    "script_sha256": sha256_file(Path(__file__)), "python": platform.python_version(),
                    "date": datetime.now(timezone.utc).date().isoformat()},
            "privacy": {"rows_included": False, "ids_included": False,
                        "min_learners_per_reported_cell": MIN_LEARNERS}}


def design_block(D):
    return {"rows_read": D.n_read, "learners_read": D.n_learners_read, "skills_read": D.n_skills_read,
            "items_read": D.n_items_read, "rows_dropped": D.drop, "analysis_rows": D.n,
            "analysis_learners": D.n_learners, "units": D.n_units, "rows_per_unit_target": UNIT_ROWS,
            "fewest_learners_in_a_unit": D.min_learners_per_unit, "gap_bins": D.bin_cells()}


def check_size(D):
    if D.n_units < MIN_UNITS or D.n_learners < MIN_LEARNERS:
        raise SystemExit(f"too few re-attempt rows for this request: {D.n} rows, {D.n_learners} learners, "
                         f"{D.n_units} units (need {MIN_UNITS} units). Nothing written.")


def suppress_columns(M, D, cells_ok):
    """Blank any statistic whose cell rests on fewer than MIN_LEARNERS learners in total."""
    return [[(v if cells_ok[j] else None) for j, v in enumerate(row)] for row in M]


# ------------------------------------------------------------------------------------------------ the two-world screen
CRIT = 7.848860509326199      # lambda_crit(k = 1, alpha .05, power .8): the identifiability screen, version 2
GUARD = 1.645


def _chol(S):
    k = len(S)
    L = [[0.0] * k for _ in range(k)]
    for i in range(k):
        for j in range(i + 1):
            s = S[i][j] - sum(L[i][t] * L[j][t] for t in range(j))
            L[i][j] = math.sqrt(max(s, 1e-300)) if i == j else s / L[j][j]
    return L


def _fsolve(L, b):
    z = []
    for i in range(len(b)):
        z.append((b[i] - sum(L[i][t] * z[t] for t in range(i))) / L[i][i])
    return z


def _impute(M, keep):
    mu = [mean([row[j] for row in M]) for j in keep]
    return [[row[j] if row[j] is not None else mu[t] for t, j in enumerate(keep)] for row in M]


def _mv(X):
    n = len(X)
    m = [sum(c) / n for c in zip(*X)]
    S = [[sum((x[a] - m[a]) * (x[b] - m[b]) for x in X) / max(n - 1, 1) for b in range(len(m))] for a in range(len(m))]
    return m, S


def two_world(MA, MB, n_units):
    """The identifiability screen, version 2, for one pair of worlds planted on the holder's own design: per-unit
    statistic vectors of world A and world B (several outcome draws each), whitened by their pooled covariance; per
    whitened statistic the noise-corrected discriminant li - c, its guard and its sampling sd (the simulation's terms());
    the pair is separated at the holder's n units when n (A - 1.645 G) > 7.85. Also returns the linear discriminant
    used to score the real data: s = w.(x - mid) / w.(mA - mB), +0.5 at world A's mean and -0.5 at world B's."""
    k = len(MA[0])
    keep = [j for j in range(k) if sum(1 for r in MA if r[j] is None) <= MISS_MAX * len(MA)
            and sum(1 for r in MB if r[j] is None) <= MISS_MAX * len(MB)]
    if not keep:
        return None
    XA, XB = _impute(MA, keep), _impute(MB, keep)
    mA, SA = _mv(XA)
    mB, SB = _mv(XB)
    nA, nB = len(XA), len(XB)
    S = [[((nA - 1) * SA[a][b] + (nB - 1) * SB[a][b]) / (nA + nB - 2) for b in range(len(keep))] for a in range(len(keep))]
    tr = sum(S[i][i] for i in range(len(keep))) / len(keep)
    for i in range(len(keep)):
        S[i][i] += 1e-9 * tr
    L = _chol(S)
    WA = [_fsolve(L, x) for x in XA]
    WB = [_fsolve(L, x) for x in XB]
    wmA, wSA = _mv(WA)
    wmB, wSB = _mv(WB)
    A = G2 = V = 0.0
    for j in range(len(keep)):
        va, vb = wSA[j][j], wSB[j][j]
        v = max(va + vb, 1e-12)
        li = (wmA[j] - wmB[j]) ** 2 / v
        c = (va / nA + vb / nB) / v
        A += li - c
        G2 += 2 * c * c
        V += 2 * c * c + 4 * c * max(li - c, 0.0)
    G = math.sqrt(G2)
    sA = math.sqrt(V)
    need = CRIT / (A - GUARD * G) if A - GUARD * G > 0 else None
    # w = S^-1 (mA - mB) through the Cholesky factor
    d = [mA[j] - mB[j] for j in range(len(keep))]
    z = _fsolve(L, d)
    k_ = len(keep)
    w = [0.0] * k_
    for i in reversed(range(k_)):
        w[i] = (z[i] - sum(L[t][i] * w[t] for t in range(i + 1, k_))) / L[i][i]
    mid = [(mA[j] + mB[j]) / 2 for j in range(k_)]
    scale = sum(w[j] * d[j] for j in range(k_))
    return {"keep": keep, "w": w, "mid": mid, "scale": scale,
            "screen": {"statistics_used": len(keep), "A_per_unit": rnd(A, 8), "G_per_unit": rnd(G, 8),
                       "lambda_at_this_size": rnd(n_units * A, 4), "guard_sd_at_this_size": rnd(n_units * G, 4),
                       "units_here": n_units, "separated_at_this_size": n_units * (A - GUARD * G) > CRIT,
                       "units_needed": rnd(need, 1), "units_needed_interval_90": [
                           rnd(CRIT / (A + GUARD * sA - GUARD * G), 1) if A + GUARD * sA - GUARD * G > 0 else None,
                           rnd(CRIT / (A - GUARD * sA - GUARD * G), 1) if A - GUARD * sA - GUARD * G > 0 else None],
                       "rule": "separated when n (A - 1.645 G) > 7.85, n the number of units of about 5,000 rows"}}


def disc_score(M, tw, seed):
    """Mean discriminant score of units M toward world A (+0.5) or world B (-0.5), with a bootstrap over units."""
    X = _impute(M, tw["keep"])
    s = [sum(tw["w"][j] * (x[j] - tw["mid"][j]) for j in range(len(x))) / tw["scale"] for x in X]
    return boot([[v] for v in s], lambda MM: sum(r[0] for r in MM) / len(MM), seed)


def pair_reading(D, chan, plants, seed, n_draws=3):
    """One pair: plant world A and world B on the holder's design (n_draws outcome draws each, for the screen and the
    discriminant), and one fresh draw of each to check that the discriminant recovers each world (the floor)."""
    (na, fa), (nb, fb) = plants
    MA, MB = [], []
    for r in range(n_draws):
        MA += chan(plant(D, fa, seed + 100 + r))
        MB += chan(plant(D, fb, seed + 200 + r))
    tw = two_world(MA, MB, D.n_units)
    if tw is None:
        return None, None
    ra = disc_score(chan(plant(D, fa, seed + 300)), tw, seed + 1)
    rb = disc_score(chan(plant(D, fb, seed + 400)), tw, seed + 2)
    fpass = tw["screen"]["separated_at_this_size"] and (ra["interval"][0] or -1) > 0 and (rb["interval"][1] or 1) < 0
    floor = {"world_a": na, "world_b": nb, "screen": tw["screen"], "fresh_world_a_score": ra, "fresh_world_b_score": rb,
             "result": "FLOOR PASS" if fpass else "FLOOR FAIL",
             "rule": "the screen separates the two planted worlds at this size, and a fresh draw of each scores on its "
                     "own side (A's interval above 0, B's below 0)"}
    return tw, floor


def pair_verdict(real_score, floor, v):
    if floor is None or floor["result"] != "FLOOR PASS":
        return v["if_floor_fails"]
    return judge(real_score, v)


# ------------------------------------------------------------------------------------------------ request: offer-log
def run_offer_log(args, V):
    raw = read_csv(args.input, ["learner", "skill", "item", "time", "correct", "chosen", "prediction"],
                   colmap=args.colmap)
    D = Design(raw, extra=("chosen", "prediction"))
    check_size(D)
    C, P = [], []
    for c, p in zip(D.x["chosen"], D.x["prediction"]):
        try:
            C.append(int(float(c)))
            P.append(float(p))
        except ValueError:
            C.append(None)
            P.append(None)
    n_missing = sum(1 for v in P if v is None)
    strata = quantile_strata(P)
    Cm = [c if p is not None else None for c, p in zip(C, P)]
    st = [s if p is not None else 0 for s, p in zip(strata, P)]
    gl = [[set(), set()] for _ in CH_GROUPS]
    gmap = {b: gi for gi, bins in enumerate(CH_GROUPS) for b in bins}
    for u, b, c in zip(D.user, D.gbin, Cm):
        if b in gmap and c is not None:
            gl[gmap[b]][c].add(u)
    cells_ok = [min(len(a), len(b)) >= MIN_LEARNERS for a, b in gl]

    def chp(y):
        return suppress_columns(ch_units(D, y, Cm, st), D, cells_ok)

    def ch(y):
        return suppress_columns(ch_units(D, y, Cm), D, cells_ok)

    def excess(M):
        short = mean([colmean(M, 0), colmean(M, 1)])
        long_ = colmean(M, 4)
        return None if short is None or long_ is None else short - long_

    names = [f"group{g}" for g in range(len(CH_GROUPS))]
    out = header("offer-log", V, args.input)
    out["design"] = design_block(D)
    out["design"]["rows_missing_prediction_or_chosen"] = n_missing
    nC = [c for c in Cm if c is not None]
    out["design"]["chosen_share"] = rnd(sum(nC) / max(len(nC), 1))
    out["design"]["learners_per_group_and_side"] = [
        {"group": g, "chosen": len(a) if cells_ok[g] else None, "served": len(b) if cells_ok[g] else None}
        for g, (b, a) in enumerate(gl)]
    amp, tau = V["floor"]["boost_logit"], V["floor"]["boost_tau_s"]
    amp = getattr(args, "floor_boost", None) or amp          # the self-test's stronger plant (README)
    boost = ("FASTC: a chosen-exposure boost of %.2f logit fading with time constant %d s" % (amp, tau),
             lambda k: amp * math.exp(-D.gap[k] / tau) if C[k] == 1 else 0.0)
    none_ = ("SRVS: no boost; the scheduler's own selection of served items, as logged", lambda k: 0.0)
    tw, floor = pair_reading(D, chp, (boost, none_), args.seed)
    tw_plain, floor_plain = pair_reading(D, ch, (boost, none_), args.seed + 7)
    out["floor"] = {"within_strata": floor, "plain_for_comparison": floor_plain}
    real_chp, real_ch = chp(D.y), ch(D.y)
    out["channels"] = {"ch": summarise(real_ch, names), "chp": summarise(real_chp, names)}
    score = disc_score(real_chp, tw, args.seed + 3) if tw else {"interval": [None, None]}
    out["statistics"] = {
        "discriminant_within_strata": {**score, "n": D.n_learners, "n_units": D.n_units,
                                       "reads": "+0.5 at the planted boost world, -0.5 at the no-boost world"},
        "excess_within_strata": boot(real_chp, excess, args.seed + 4),
        "excess_plain": boot(real_ch, excess, args.seed + 4),
        "within_strata_by_group": [boot(real_chp, (lambda j: lambda MM: colmean(MM, j))(j), args.seed + 10 + j)
                                   for j in range(len(CH_GROUPS))],
        "plain_by_group": [boot(real_ch, (lambda j: lambda MM: colmean(MM, j))(j), args.seed + 20 + j)
                           for j in range(len(CH_GROUPS))]}
    out["verdict"] = pair_verdict(score, floor, V["statistics"]["discriminant_within_strata"])
    return out


# ------------------------------------------------------------------------------------------------ requests: forms
def item_property(D, raw_z):
    """Z per analysis row: the holder's own binary item property if given, else 1 for items in the harder half by
    their first-answer correct rate (items with fewer than 20 first answers left out)."""
    if raw_z is not None:
        return [int(float(z)) if z not in ("", None) else None for z in raw_z], "holder's column z"
    rates = {it: r for it, r in D.item_first_rate.items() if D.item_first_n[it] >= 20}
    med = pct(list(rates.values()), 0.5)
    return [(1 if rates[i] < med else 0) if i in rates else None for i in D.item], \
        "first-answer correct rate below the median item's (items with 20 or more first answers)"


def matched(D, target, family):
    """The member of `family` (E1: one exponential; E2: two exponentials, each part at least 25% and time constants
    at least 10 apart; PL: (1 + g/t0)^-beta) whose amplitude-and-offset fit to the logit-scale trace `target` is
    closest on this design's own gaps: the matched rival of the simulation that sized the request."""
    gs = [D.gap[i] for i in range(0, D.n, max(1, D.n // 3000))]
    tgt = [target(g) for g in gs]
    if family == "E1":
        cands = [((t,), lambda g, t=t: math.exp(-g / t)) for t in _grid(60, 1e8, 81)]
    elif family == "E2":
        cands = [((s, t1, t2), lambda g, s=s, t1=t1, t2=t2: s * math.exp(-g / t1) + (1 - s) * math.exp(-g / t2))
                 for t1 in _grid(60, 3e6, 17) for t2 in _grid(600, 3e7, 17) if t2 >= 10 * t1
                 for s in (0.25, 0.375, 0.5, 0.625, 0.75)]
    else:
        cands = [((t0, b), lambda g, t0=t0, b=b: (1 + g / t0) ** -b) for t0 in _grid(1, 1e6, 25)
                 for b in [0.02 + 0.02 * k for k in range(60)]]
    tb = sum(tgt) / len(tgt)
    best = None
    for par, fn in cands:
        f = [fn(g) for g in gs]
        fb = sum(f) / len(f)
        sff = sum((v - fb) ** 2 for v in f)
        a = max(sum((v - fb) * (t - tb) for v, t in zip(f, tgt)) / sff, 0.0) if sff > 0 else 0.0
        c = tb - a * fb
        sse = sum((t - c - a * v) ** 2 for v, t in zip(f, tgt))
        if best is None or sse < best[0]:
            best = (sse, par, fn, a, c)
    _, par, fn, a, c = best
    return {"family": family, "params": [rnd(p, 4) for p in par], "amp": rnd(a), "off": rnd(c)}, \
        (lambda g: a * fn(g) + c)


TWO_T = lambda g: 0.8 * trace(("TWO",), g)                    # noqa: E731  two exponentials, 2 h and 20 d
CASC_T = lambda g: 0.8 * (1 + g / 300.0) ** -0.5              # noqa: E731  the cascade law (power law, exponent 1/2)


def run_forms(args, V, req):
    optional = ("z", "assigned")
    raw = read_csv(args.input, ["learner", "skill", "item", "time", "correct"], optional=optional, colmap=args.colmap)
    keep = None
    if req == "assigned-items":
        if "assigned" not in raw:
            raise SystemExit("assigned-items needs the column 'assigned' (1 when the platform chose the item at random "
                             "within the skill, 0 otherwise)")
        A_ = raw["assigned"]
        keep = lambda i: A_[i].strip() in ("1", "1.0", "true", "True")  # noqa: E731
    D = Design(raw, keep=keep, extra=tuple(k for k in optional if k in raw))
    check_size(D)
    Z, zsrc = item_property(D, D.x.get("z"))
    out = header(req, V, args.input)
    out["design"] = design_block(D)
    out["design"]["item_property_z"] = zsrc
    out["design"]["z_share"] = rnd(mean([z for z in Z if z is not None]))
    cells = out["design"]["gap_bins"]
    bin_ok = [c["rows"] is not None for c in cells]
    band_l = [[set(), set()] for _ in range(NBAND)]
    for u, b, z in zip(D.user, D.gbin, Z):
        if z is not None:
            band_l[BAND_OF_BIN[b]][z].add(u)
    band_ok = [min(len(a), len(b)) >= MIN_LEARNERS for a, b in band_l]

    def curve(y):
        return suppress_columns(curve_units(D, y), D, bin_ok)

    def zw(y):
        return suppress_columns(zw_units(D, y, Z), D, band_ok)

    comp_z = {}
    for c, z in zip(D.comp, Z):
        if z is not None:
            a = comp_z.setdefault(c, [0, 0])
            a[0] += z
            a[1] += 1
    zmed = pct([a[0] / a[1] for a in comp_z.values()], 0.5)
    fast = {c for c, a in comp_z.items() if a[0] / a[1] > zmed}
    pairs = {}
    for pid in V["pairs"]:
        if pid == "TWO|PL":
            m, fn = matched(D, TWO_T, "PL")
            pairs[pid] = ("curve", ("TWO: two exponentials (2 h, 20 d), amplitude 0.8 logit", lambda k: TWO_T(D.gap[k])),
                          ("PL: the power law matched to it on this design " + json.dumps(m), lambda k, fn=fn: fn(D.gap[k])))
        elif pid in ("CASC|E2", "CASC|E1"):
            m, fn = matched(D, CASC_T, pid[-2:])
            pairs[pid] = ("curve", ("CASC: the cascade law (1 + g/300 s)^-1/2, amplitude 0.8 logit",
                                    lambda k: CASC_T(D.gap[k])),
                          (f"{pid[-2:]}: the exponentials matched to it on this design " + json.dumps(m),
                           lambda k, fn=fn: fn(D.gap[k])))
        elif pid == "RATE|SEL":
            pairs[pid] = ("zw", ("RATE: items on the Z = 1 side forget 4 times faster", lambda k: TWO_T(
                D.gap[k] * (4 if Z[k] == 1 else 1))), ("SEL: skills with more Z = 1 items than the median forget 4 "
                                                       "times faster, whatever the item", lambda k: TWO_T(
                D.gap[k] * (4 if D.comp[k] in fast else 1))))
    real = {"curve": curve(D.y), "zw": zw(D.y)}
    out["channels"] = {"curve": summarise(real["curve"], [f"bin{b}" for b in range(NB)]),
                       "zw": summarise(real["zw"], [f"band{b}" for b in range(NBAND)])}
    out["floor"], out["statistics"], out["verdicts"] = {}, {}, {}
    for i, (pid, (ch_, pa, pb)) in enumerate(pairs.items()):
        tw, floor = pair_reading(D, curve if ch_ == "curve" else zw, (pa, pb), args.seed + 1000 * (i + 1))
        out["floor"][pid] = floor
        score = disc_score(real[ch_], tw, args.seed + 1000 * (i + 1) + 5) if tw else {"interval": [None, None]}
        out["statistics"][pid] = {**score, "channel": ch_, "n": D.n_learners, "n_units": D.n_units,
                                  "reads": "+0.5 at the first world's planted mean, -0.5 at the second's"}
        out["verdicts"][pid] = pair_verdict(score, floor, V["statistics"][pid])
    out["statistics"]["curve_by_bin"] = [boot(real["curve"], (lambda j: lambda MM: colmean(MM, j))(j), args.seed + 20 + j)
                                         for j in range(NB)]
    out["statistics"]["zw_by_band"] = [boot(real["zw"], (lambda j: lambda MM: colmean(MM, j))(j), args.seed + 40 + j)
                                       for j in range(NBAND)]
    g = [math.exp(c["mean_log_gap_s"]) if c["mean_log_gap_s"] is not None else None for c in cells]
    out["statistics"]["form_crossfit_descriptive"] = form_readout(real["curve"], list(range(D.n_units)),
                                                                  family_vectors(g), args.seed + 7)
    return out


# ------------------------------------------------------------------------------------------------ request: eedi
EEDI_BANDS = [(600, DAY, "10 min-1 d"), (DAY, 7 * DAY, "1-7 d"), (7 * DAY, 60 * DAY, "7-60 d"), (60 * DAY, 1e12, "60 d+")]


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(1 for a, b in pairs if a == b) / n
    ca, cb = {}, {}
    for a, b in pairs:
        ca[a] = ca.get(a, 0) + 1
        cb[b] = cb.get(b, 0) + 1
    pe = sum(ca[k] * cb.get(k, 0) for k in ca) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else None


def run_eedi(args, V):
    raw = read_csv(args.input, ["learner", "question", "option", "correct", "time", "leaf"], colmap=args.colmap)
    lab = read_csv(args.labels, ["question", "option"], optional=("misconception", "primary"), colmap=args.colmap)
    n = len(raw["learner"])
    half = {}
    for l_ in set(raw["learner"]):
        half[l_] = int(hkey(l_)[:8], 16) % 2
    # the proxy: each question's modal wrong option among half-1 learners; its split-half twin among half-0 learners
    cnt = [{}, {}]
    for i in range(n):
        if raw["correct"][i].strip() in ("0", "0.0"):
            q, o = raw["question"][i], raw["option"][i]
            d = cnt[half[raw["learner"][i]]].setdefault(q, {})
            d[o] = d.get(o, 0) + 1
    modal = [{q: max(sorted(d), key=lambda o: d[o]) for q, d in c.items() if sum(d.values()) >= 10} for c in cnt]
    M = modal[1]
    # human codes
    misc, primary = {}, {}
    for i in range(len(lab["question"])):
        q, o = lab["question"][i], lab["option"][i]
        m = lab.get("misconception", [""] * len(lab["question"]))[i].strip()
        misc[(q, o)] = m or None
        if "primary" in lab and lab["primary"][i].strip() in ("1", "true", "True"):
            primary[q] = o
    labelled_q = {q for q, _ in misc}
    qs = sorted(q for q in labelled_q if q in M)
    rng_seed = args.seed
    out = header("eedi-human-codes", V, args.input, extra_inputs=[args.labels])
    out["design"] = {"answers_read": n, "learners_read": len(half), "questions_with_human_codes": len(labelled_q),
                     "questions_with_codes_and_proxy": len(qs), "questions_with_primary_code": len(primary),
                     "proxy": "the question's modal wrong option among a hash-defined half of learners (at least 10 "
                              "wrong answers)"}
    st = {}
    # S1: kappa between the proxy option and the coder's primary misconception option
    pq = [q for q in qs if q in primary]
    if len(pq) >= V["min_questions"]:
        rng = random.Random(rng_seed)
        v = kappa([(M[q], primary[q]) for q in pq])
        draws = []
        for _ in range(BOOT):
            s = [pq[rng.randrange(len(pq))] for _ in pq]
            draws.append(kappa([(M[q], primary[q]) for q in s]))
        st["kappa_proxy_vs_primary"] = {"value": rnd(v), "interval": [rnd(pct(draws, .025)), rnd(pct(draws, .975))],
                                        "interval_type": "95% percentile bootstrap over questions", "n_questions": len(pq),
                                        "agreement_share": rnd(sum(1 for q in pq if M[q] == primary[q]) / len(pq))}
        # floor: the codes deranged across questions (each question gets another's primary position) read near zero
        rng2 = random.Random(rng_seed + 1)
        perm = pq[:]
        rng2.shuffle(perm)
        st["kappa_floor_deranged"] = {"value": rnd(kappa([(M[q], primary[p]) for q, p in zip(pq, perm)]))}
    else:
        st["kappa_proxy_vs_primary"] = {"suppressed": f"fewer than {V['min_questions']} questions carry a primary code"}
    # S2: does the modal distractor carry a human misconception label more often than the other distractors?
    lab_m, lab_o = [], []
    for q in qs:
        opts = [o for (qq, o) in misc if qq == q]
        for o in opts:
            if o == M[q]:
                lab_m.append(1 if misc[(q, o)] else 0)
            else:
                lab_o.append(1 if misc[(q, o)] else 0)
    st["labelled_share_modal"] = rnd(mean(lab_m))
    st["labelled_share_other_distractors"] = rnd(mean(lab_o))
    # S3: split-half reliability of the proxy itself
    sh = [q for q in modal[0] if q in modal[1]]
    st["proxy_split_half_kappa"] = {"value": rnd(kappa([(modal[0][q], modal[1][q]) for q in sh])), "n_questions": len(sh)}
    # S4: carry of a misconception to the next error on the same leaf, by gap band, under the human codes and under
    # the proxy (half-0 learners' answers only, so the proxy is never read on the answers that defined it)
    rows = [i for i in range(n) if half[raw["learner"][i]] == 0]
    rows.sort(key=lambda i: (raw["learner"][i], raw["leaf"][i], parse_time(raw["time"][i])))
    wrong_dist = {}
    for i in range(n):
        if raw["correct"][i].strip() in ("0", "0.0"):
            d = wrong_dist.setdefault(raw["question"][i], {})
            d[raw["option"][i]] = d.get(raw["option"][i], 0) + 1
    hum = [[] for _ in EEDI_BANDS]
    prx = [[[], []] for _ in EEDI_BANDS]
    lrn = [set() for _ in EEDI_BANDS]
    prev = None
    for i in rows:
        if prev is not None and raw["learner"][prev] == raw["learner"][i] and raw["leaf"][prev] == raw["leaf"][i] \
                and raw["correct"][prev].strip() in ("0", "0.0") and raw["correct"][i].strip() in ("0", "0.0") \
                and raw["question"][prev] != raw["question"][i]:
            gap = parse_time(raw["time"][i]) - parse_time(raw["time"][prev])
            b = next((k for k, (lo, hi, _) in enumerate(EEDI_BANDS) if lo <= gap < hi), None)
            q1, o1, q2, o2 = raw["question"][prev], raw["option"][prev], raw["question"][i], raw["option"][i]
            if b is not None:
                m1 = misc.get((q1, o1))
                if m1 and q2 in labelled_q:
                    d = wrong_dist.get(q2, {})
                    tot = sum(d.values())
                    exp_ = sum(c for o, c in d.items() if misc.get((q2, o)) == m1) / tot if tot else 0.0
                    hum[b].append((1.0 if misc.get((q2, o2)) == m1 else 0.0) - exp_)
                    lrn[b].add(raw["learner"][i])
                if q1 in M and q2 in M:
                    prx[b][0 if o1 == M[q1] else 1].append(1.0 if o2 == M[q2] else 0.0)
                    lrn[b].add(raw["learner"][i])
        prev = i
    carry = []
    for b, (_, _, name) in enumerate(EEDI_BANDS):
        ok = len(lrn[b]) >= MIN_LEARNERS
        h = mean(hum[b]) if ok else None
        pm, po = (mean(prx[b][0]), mean(prx[b][1])) if ok else (None, None)
        carry.append({"band": name, "human_same_misconception_minus_expected": rnd(h), "human_pairs": len(hum[b]) if ok else None,
                      "proxy_modal_after_modal_minus_after_other": rnd(pm - po) if pm is not None and po is not None else None,
                      "proxy_pairs": (len(prx[b][0]) + len(prx[b][1])) if ok else None, "suppressed": not ok})
    st["carry_by_band"] = carry
    out["statistics"] = st
    k = st.get("kappa_proxy_vs_primary", {})
    out["verdict"] = judge(k, V["statistics"]["kappa_proxy_vs_primary"]) if "interval" in k else \
        V["statistics"]["kappa_proxy_vs_primary"]["unanswerable"]
    return out


def eedi_join(args):
    """Build the eedi-human-codes input from the NeurIPS 2020 Education Challenge files (tasks 1-2 layout)."""
    when = {}
    with open(args.answer_meta, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            when[r["AnswerId"]] = r["DateAnswered"]
    level = {}
    with open(args.subject_meta, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            level[r["SubjectId"]] = r["Level"]
    leaf = {}
    with open(args.question_meta, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            ids = [s.strip() for s in r["SubjectId"].strip("[]").split(",") if s.strip()]
            l3 = [s for s in ids if level.get(s) == "3"]
            if l3:
                leaf[r["QuestionId"]] = l3[0]
    n = 0
    with open(args.answers, newline="", encoding="utf-8-sig") as f, open(args.out, "w", newline="") as g:
        w = csv.writer(g)
        w.writerow(["learner", "question", "option", "correct", "time", "leaf"])
        for r in csv.DictReader(f):
            q = r["QuestionId"]
            if q in leaf and r["AnswerId"] in when:
                w.writerow([r["UserId"], q, r["AnswerValue"], r["IsCorrect"], when[r["AnswerId"]], leaf[q]])
                n += 1
    print(f"wrote {n} answers to {args.out} (stays on your machine)")


# ------------------------------------------------------------------------------------------------ synthetic data
def synth_log(path, kind, world, seed, learners=1000, skills=30, items_per=10):
    """A synthetic answer log shaped like the holder's: per learner, chains of answers on a few skills, with gaps drawn
    so that each chain's spacing is known exactly. kind: offer-log | assigned-items | long-retention."""
    rng = random.Random(seed)
    long_ = kind == "long-retention"
    a = [rng.gauss(1.0, 0.8) for _ in range(learners)]
    e = [rng.gauss(0.0, 0.7) for _ in range(skills * items_per)]
    zi = [1 if rng.random() < (0.85 if (it % skills) < skills // 2 else 0.15) else 0 for it in range(skills * items_per)]
    lo, hi = math.log(60), math.log(6e7 if long_ else 6e6)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        cols = ["learner", "skill", "item", "time", "correct"]
        if kind == "offer-log":
            cols += ["chosen", "prediction"]
        if kind == "assigned-items":
            cols += ["assigned"]
        if long_ or kind == "assigned-items":
            cols += ["z"]
        w.writerow(cols)
        for u in range(learners):
            for s in rng.sample(range(skills), 6):
                t = 1.7e9 + rng.random() * 1e7
                its = [s + skills * k for k in range(items_per)]
                for step in range(int(rng.expovariate(1 / 18)) + 2):
                    g = math.exp(lo + rng.random() * (hi - lo)) if (not long_ or rng.random() < 0.5) else \
                        math.exp(math.log(7 * DAY) + rng.random() * (math.log(6e7) - math.log(7 * DAY)))
                    if step:
                        t += g
                    chosen = 1 if rng.random() < 0.787 else 0
                    assigned = 1 if rng.random() < 0.5 else 0
                    if kind == "assigned-items" and not assigned:
                        it = min(its, key=lambda i: e[i] + rng.gauss(0, .5))      # the learner picks an easy item
                    else:
                        it = rng.choice(its)
                    pred = a[u] + e[it] + rng.gauss(0, 0.5)
                    if kind == "offer-log" and world == "SRVS" and not chosen and step and g < 1900 and rng.random() < 0.25:
                        cand = [rng.choice(its) for _ in range(5)]                  # the scheduler re-serves weak items
                        preds = [a[u] + e[c] + rng.gauss(0, 0.5) for c in cand]
                        it, pred = min(zip(cand, preds), key=lambda x: x[1])
                    eta = a[u] + e[it] - 0.3 * zi[it]
                    if step:
                        if world == "PL":
                            eta += 0.8 * (1 + g / 300) ** -0.5
                        elif world == "RATE":
                            eta += 0.8 * trace(("TWO",), g * (4 if zi[it] else 1))
                        else:
                            eta += 0.8 * trace(("TWO",), g)
                        if world == "FASTC" and chosen:
                            eta += 0.6 * math.exp(-g / 604)
                    y = 1 if rng.random() < expit(eta) else 0
                    row = [f"L{u}", f"S{s}", f"I{it}", f"{t:.0f}", y]
                    if kind == "offer-log":
                        row += [chosen, f"{expit(pred):.4f}"]
                    if kind == "assigned-items":
                        row += [assigned]
                    if long_ or kind == "assigned-items":
                        row += [zi[it]]
                    w.writerow(row)


def synth_eedi(ans_path, lab_path, seed, learners=1500, leaves=20, qper=8, agree=0.8):
    """Synthetic Eedi-shaped answers and codes: each question has one misconception distractor (planted), chosen by
    learners holding that leaf's misconception; the coder's primary option matches the plant on `agree` of questions."""
    rng = random.Random(seed)
    qs = [(lf, k) for lf in range(leaves) for k in range(qper)]
    key = {q: rng.randrange(4) + 1 for q in qs}
    mopt = {q: rng.choice([o for o in (1, 2, 3, 4) if o != key[q]]) for q in qs}
    with open(ans_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["learner", "question", "option", "correct", "time", "leaf"])
        for u in range(learners):
            hold = {lf: rng.random() < 0.3 for lf in range(leaves)}
            abil = rng.gauss(0, 1)
            t = 1.55e9 + rng.random() * 3e7
            for q in rng.sample(qs, 40):
                t += rng.expovariate(1 / (3 * DAY))
                lf = q[0]
                if rng.random() < expit(abil + (-1.5 if hold[lf] else 0.5)):
                    o = key[q]
                elif hold[lf] and rng.random() < 0.7:
                    o = mopt[q]
                else:
                    o = rng.choice([x for x in (1, 2, 3, 4) if x != key[q]])
                w.writerow([f"U{u}", f"Q{lf}-{q[1]}", o, int(o == key[q]), f"{t:.0f}", f"leaf{lf}"])
    with open(lab_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["question", "option", "misconception", "primary"])
        for q in qs:
            prim = mopt[q] if rng.random() < agree else rng.choice([o for o in (1, 2, 3, 4) if o not in (key[q], mopt[q])])
            for o in (1, 2, 3, 4):
                if o == key[q]:
                    continue
                m = f"M{q[0]}" if o == mopt[q] else (f"X{q[0]}-{q[1]}-{o}" if rng.random() < 0.5 else "")
                w.writerow([f"Q{q[0]}-{q[1]}", o, m, int(o == prim)])


SELFTEST_FLOOR_BOOST = 0.6    # the synthetic boost: 100,000 synthetic rows cannot show the registered .21 (README)
SELFTEST = {      # request: [(synthetic world, data seed, learners)]
    "offer-log": [("FASTC", 101, 1000), ("SRVS", 102, 1000)],
    "assigned-items": [("PL", 201, 4000), ("TWO", 202, 4000)],
    "long-retention": [("TWO", 301, 4000), ("PL", 302, 4000), ("RATE", 303, 4000)],
    "eedi-human-codes": [("AGREE80", 401, 1500)],
}


def key_numbers(req, out):
    """The numbers a self-test compares with its expected file."""
    if req == "offer-log":
        f = out["floor"]["within_strata"]
        return {"floor": f["result"], "units_needed": f["screen"]["units_needed"],
                "discriminant": out["statistics"]["discriminant_within_strata"]["value"],
                "interval": out["statistics"]["discriminant_within_strata"]["interval"], "verdict": out["verdict"]}
    if req in ("assigned-items", "long-retention"):
        return {pid: {"floor": out["floor"][pid]["result"], "units_needed": out["floor"][pid]["screen"]["units_needed"],
                      "discriminant": out["statistics"][pid]["value"], "interval": out["statistics"][pid]["interval"],
                      "verdict": out["verdicts"][pid]} for pid in out["verdicts"]}
    return {"kappa": out["statistics"]["kappa_proxy_vs_primary"],
            "kappa_floor_deranged": out["statistics"].get("kappa_floor_deranged"), "verdict": out["verdict"]}


def selftest(args):
    req = args.request
    exp_path = HERE / req / "selftest.expected.json"
    got = {}
    with tempfile.TemporaryDirectory() as td:
        for world, seed, learners in SELFTEST[req]:
            ns = argparse.Namespace(seed=args.seed, colmap={}, floor_boost=SELFTEST_FLOOR_BOOST)
            if req == "eedi-human-codes":
                ns.input, ns.labels = str(Path(td) / "answers.csv"), str(Path(td) / "codes.csv")
                synth_eedi(ns.input, ns.labels, seed, learners=learners)
                out = run_eedi(ns, load_verdicts(req))
            else:
                ns.input = str(Path(td) / f"{world}.csv")
                synth_log(ns.input, req, world, seed, learners=learners)
                V = load_verdicts(req)
                out = run_offer_log(ns, V) if req == "offer-log" else run_forms(ns, V, req)
            got[world] = key_numbers(req, out)
            print(f"{req} synthetic world {world}: " + json.dumps(got[world]))
    if args.write_expected:
        exp_path.write_text(json.dumps(got, indent=1) + "\n")
        print(f"wrote {exp_path}")
        return 0
    exp = json.loads(exp_path.read_text())

    def close(a, b):
        if isinstance(a, dict) and isinstance(b, dict):
            return a.keys() == b.keys() and all(close(a[k], b[k]) for k in a)
        if isinstance(a, list) and isinstance(b, list):
            return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
        if isinstance(a, float) and isinstance(b, float):
            return abs(a - b) <= 1e-4 + 1e-3 * abs(b)
        return a == b

    ok = close(got, exp)
    print("SELF-TEST PASS" if ok else "SELF-TEST FAIL: output differs from " + str(exp_path))
    return 0 if ok else 1


# ------------------------------------------------------------------------------------------------ main
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("score", help="run a request on your data and write the aggregates")
    s.add_argument("request", choices=REQUESTS)
    s.add_argument("--input", required=True, help="the CSV export (stays on your machine)")
    s.add_argument("--labels", help="eedi-human-codes only: the human codes CSV")
    s.add_argument("--out", required=True)
    s.add_argument("--map", nargs="*", default=[], help="column renames, their_name=our_name")
    s.add_argument("--seed", type=int, default=None, help="default: the verdicts file's seed")
    t = sub.add_parser("selftest", help="run a request on synthetic data and compare with the expected output")
    t.add_argument("request", choices=REQUESTS)
    t.add_argument("--seed", type=int, default=20261215)
    t.add_argument("--write-expected", action="store_true", help="maintainers only")
    j = sub.add_parser("eedi-join", help="build the eedi-human-codes input from the NeurIPS 2020 files")
    for a in ("--answers", "--answer-meta", "--question-meta", "--subject-meta", "--out"):
        j.add_argument(a, required=True)
    args = ap.parse_args(argv)
    if args.cmd == "selftest":
        return selftest(args)
    if args.cmd == "eedi-join":
        eedi_join(args)
        return 0
    V = load_verdicts(args.request)
    args.colmap = dict(m.split("=", 1) for m in args.map)
    if args.seed is None:
        args.seed = V["seed"]
    if args.request == "offer-log":
        out = run_offer_log(args, V)
    elif args.request == "eedi-human-codes":
        if not args.labels:
            raise SystemExit("eedi-human-codes needs --labels")
        out = run_eedi(args, V)
    else:
        out = run_forms(args, V, args.request)
    Path(args.out).write_text(json.dumps(out, indent=1) + "\n")
    print(f"wrote {args.out}: aggregates only. Read it before you send it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
