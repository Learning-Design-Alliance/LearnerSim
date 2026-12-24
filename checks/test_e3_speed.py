#!/usr/bin/env python3
"""E3's faster arithmetic gives the numbers the earlier code gave, bit for bit.

    python3 checks/test_e3_speed.py                 # exit 1 if any check fails (under a minute)
    python3 checks/test_e3_speed.py --seeds 24      # more made-up logs per setting
    python3 checks/test_e3_speed.py --bench         # seconds before and after, on one larger log

Six functions were rewritten to do less work for the same result: e3_core's sigmoid, _scoring, settle_theta (with
theta_terms) and fit_items_filter, and ACT-R's r_rows and _m in e3_forgetting_laws. Where evidence fades only at its next
update, the filter then asks the law for the answered components alone (r_at), not for every one the learner has practised. The code before is read from git
(the parent of the commit that added this file), and its functions are put in the new ones' place for the "before" side of each comparison.

  PARTS     each function on made-up inputs, the edges included (both signs of zero, infinities, NaN, logits past the
            exponential's range, learners whose steps are halved, components never practised)
  WHOLE     a calibration and a filter run on made-up logs, with composite items, for each setting in SETTINGS: every
            array the model and the filter return has the same bytes
  CAN FAIL  a sum taken in another order, and a trace left out, are each caught

Made-up answers only; no corpus and no simulator run is read.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from unittest import mock

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import e3_core as GS  # noqa: E402
import e3_forgetting_laws as FL  # noqa: E402
import estimator as E  # noqa: E402

CORE = ("sigmoid", "_scoring", "settle_theta", "theta_terms", "fit_items_filter")
QUIET = lambda *_: None  # noqa: E731
FAILED = []


def check(name, ok, note=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{': ' + note if note else ''}", flush=True)
    if not ok:
        FAILED.append(name)


def before(name):
    added = subprocess.check_output(["git", "log", "--diff-filter=A", "--format=%H", "--", "checks/test_e3_speed.py"],
                                    cwd=ROOT, text=True).split()
    ref = f"{added[-1]}~1" if added else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/{name}.py"], cwd=ROOT, text=True)
    assert "e = np.exp(-np.abs(z))" not in src, "the code before the change holds the change"
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / f"{name}_before.py"
        f.write_text(src)
        spec = importlib.util.spec_from_file_location(f"{name}_before", f)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = mod
        spec.loader.exec_module(mod)
    return mod


OLD, OLD_FL = before("e3_core"), before("e3_forgetting_laws")


class Before:
    """The earlier functions in place of the new ones (estimator.py has a sigmoid of its own, which did not change)."""

    def __enter__(self):
        self.ps = [mock.patch.object(GS, f, getattr(OLD, f)) for f in CORE]
        self.ps += [mock.patch.object(FL.ACTR, f, getattr(OLD_FL.ACTR, f)) for f in ("r_rows", "_m")]
        self.ps += [mock.patch.object(FL.ACTR, "r_at", FL.Law.r_at)]  # every component's row, then the ones asked for
        for p in self.ps:
            p.start()

    def __exit__(self, *a):
        for p in self.ps:
            p.stop()


def same(a, b):
    """The same bytes, except that any NaN equals any NaN."""
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    a, b = np.asarray(a), np.asarray(b)
    if a.dtype != b.dtype or a.shape != b.shape:
        return False
    if a.dtype.kind != "f":
        return bool(np.array_equal(a, b))
    nan = np.isnan(a)
    return bool(np.array_equal(nan, np.isnan(b)) and a[~nan].tobytes() == b[~nan].tobytes())


# ---------------------------------------------------------------- PARTS
def parts():
    r = np.random.default_rng(1)
    edge = np.array([0.0, -0.0, np.inf, -np.inf, np.nan, 709.0, -709.0, 746.0, -746.0, 1e-320, -1e-320, 36.8, -36.8])
    z = [edge] + [r.normal(0, s, n) for s in (1e-9, 1, 30, 400) for n in (1, 7, 8, 9, 4097)] + [r.normal(size=(5, 9))]
    with np.errstate(all="ignore"):
        check("sigmoid", all(same(GS.sigmoid(x), OLD.sigmoid(x)) for x in z), f"{sum(x.size for x in z)} values")

    ok = halved = 0
    for s in range(40):
        q = np.random.default_rng([2, s])
        nl, per, I = 30, int(q.integers(3, 60)), 25
        l, it = np.repeat(np.arange(nl), per), q.integers(0, I, nl * per)
        a, b = np.exp(q.normal(q.choice([0, 1.8]), .3, I)), q.normal(q.choice([0, 1.5]), 1, I)
        y = (q.random(nl * per) < .6).astype(float)
        x, c, d = np.log1p(np.tile(np.arange(per), nl)), np.full(nl * per, .1), np.full(nl * per, .97)
        n = [0]

        def terms(t, f=GS.theta_terms, n=n):
            n[0] += 1
            return f(t, l, nl, it, y, x, a, b, c, d, .1)
        new, calls = GS.settle_theta(np.zeros(nl), terms), n[0]
        old = OLD.settle_theta(np.zeros(nl), lambda t: terms(t, OLD.theta_terms))
        halved += (n[0] - calls) % 2  # an odd count of calls in the old code: some step was halved
        ok += same(new, old)
    check("settle_theta", ok == 40 and halved > 0, f"{ok} of 40 made-up classes, {halved} seen to halve a step")

    law, old_law, ok, cells = FL.ACTR(), OLD_FL.ACTR(), 0, 0
    for s in range(20):
        q = np.random.default_rng([3, s])
        nl, K = 12, 5
        st, so, tl = law.init(nl, K), old_law.init(nl, K), np.full((nl, K), np.nan)
        t, good = np.zeros(nl), True
        for _ in range(150):  # past NMAX traces on some components; component K - 1 is never practised
            l = np.sort(q.choice(nl, int(q.integers(1, nl + 1)), replace=False))
            t[l] += q.choice([0.0, 20.0, 4000.0, 86400.0, 3e6], len(l))
            dt = t[l][:, None] - tl[l]
            want = old_law.r_rows(so, l, dt, t[l])
            good &= same(law.r_rows(st, l, dt, t[l]), want)
            slots = q.integers(0, K, (len(l), 2))
            good &= same(law.r_at(st, l, slots, tl[l], t[l]), want[np.arange(len(l))[:, None], slots])
            k = np.minimum(q.integers(0, K, len(l)), K - 2) // int(q.integers(1, 3))
            law.update(st, l, k, t[l], None)
            old_law.update(so, l, k, t[l], None)
            tl[l, k] = t[l]
        cells += int((~np.isnan(st["tp"][..., 0])).sum())
        ok += good and same({k: v for k, v in st.items() if k != "_snap"}, {k: v for k, v in so.items() if k != "_snap"})

    class Halved(FL.ACTR):
        def r_rows(self, st, l, dt, t):
            return super().r_rows(st, l, dt, t) / 2
    ls, k = np.arange(nl), np.zeros((nl, 1), int)
    now = t + 5e5
    want = law.r_rows(st, ls, now[:, None] - tl, now)[:, :1] / 2
    check("a law that changes r_rows alone is read through it", same(Halved().r_at(st, ls, k, tl, now), want))
    check("ACT-R's rows", ok == 20 and cells > 0, f"{ok} of 20 logs, {cells} components with every trace slot full")


# ---------------------------------------------------------------- WHOLE
def log(seed, nl=60, per=60, I=60, K=6):
    """A made-up log: a general level and component parts, a third of items multiple choice, some on two components."""
    r = np.random.default_rng([4, seed])
    comp = np.sort(r.integers(0, K, I))
    two = r.random(I) < .15
    S = np.column_stack([comp, np.where(two, (comp + 1 + r.integers(0, K - 1, I)) % K, -1)])
    mc = r.random(I) < .35
    l, i = np.repeat(np.arange(nl), per), r.integers(0, I, nl * per)
    t = (np.sort(r.integers(0, 40, (nl, per)), 1) * 86400.0 + np.arange(per) * 20.0).ravel()
    lvl = r.normal(size=(nl, 1)) + .6 * r.normal(size=(nl, K))
    m = np.where(S[i, 1] >= 0, (lvl[l, S[i, 0]] + lvl[l, S[i, 1]]) / 2, lvl[l, S[i, 0]])
    a, b = np.exp(r.normal(0, .3, I)), r.normal(size=I)
    p = 1 / (1 + np.exp(-a[i] * (m - b[i])))
    y = (r.random(len(l)) < np.where(mc[i], .2 + .8 * p, p)).astype(int)
    ob = E.Obs(l=l, i=i, k=S[i, 0], y=y, t=t, mc=mc[i], help=np.zeros(len(l), int), S=S[i])
    return ob, np.where(two, -1, comp), mc, K


def band(K):
    B = np.random.default_rng(5).normal(size=(K, 2))
    return B / np.linalg.norm(B, axis=1, keepdims=True)


SETTINGS = {
    "defaults": {},
    "calibration before D0077": dict(E.E3_EARLIER),
    "evidence decayed before it is read": dict(decay_read=True),
    "K16 loadings": dict(loadings_tau=.15),
    "graph prior": lambda K: dict(graph={"B": band(K), "w": .75}),
    "item uncertainty": dict(item_unc="marginal", item_pool=("eb", 1.0)),
    "gap term": dict(gap_term="step+dose"),
    "MML stage 2": dict(stage2="mml"),
    "day-split forgetting": dict(law="day"),
    "a slower fade": dict(rate=.4),
    "a slower fade, before the read": dict(rate=.4, decay_read=True),
}


def fit(kw, seed, **shape):
    ob, comp, mc, K = log(seed, **shape)
    kw = dict(kw(K) if callable(kw) else kw)
    law, rate = kw.pop("law", None), kw.pop("rate", None)
    keep = E.FORGET
    if law:
        E.set_forgetting(FL.DaySplit())
    try:
        t0 = time.perf_counter()
        m = E.calibrate(ob, comp, mc, K, log=QUIET, **kw)
        t1 = time.perf_counter()
        o = E.run_filter(E.Att(ob), m, fade_rate=rate)
        return m, o, t1 - t0, time.perf_counter() - t1
    finally:
        E.set_forgetting(keep)


def fields(m, o):
    p = m.prior
    return [m.a, m.b, m.c, m.d, m.beta, m.a_ref, m.b_ref, m.bkt, m.elo_c, m.item_var or 0, p.W, p.D, p.mu,
            {k: v for k, v in o.items() if isinstance(v, (np.ndarray, dict)) and k != "nest"}, o.get("nest", {}).get("P", 0)]


def whole(seeds):
    for name, kw in SETTINGS.items():
        ok = 0
        for s in range(seeds):
            new = fields(*fit(kw, s)[:2])
            with Before():
                old = fields(*fit(kw, s)[:2])
            ok += same(new, old)
        check(f"whole fit, {name}", ok == seeds, f"{ok} of {seeds} logs")


# ---------------------------------------------------------------- CAN FAIL
def can_fail():
    want = fields(*fit({}, 0)[:2])
    f = GS.theta_terms

    def reordered(th, l, *a):
        r = f(th, l, *a)
        return r[0], np.nextafter(r[1], np.inf), r[2]
    with mock.patch.object(GS, "theta_terms", reordered):
        check("a gradient off by its last bit is caught", not same(fields(*fit({}, 0)[:2]), want))
    many = dict(per=250, K=3)  # enough answers a component to fill every trace slot
    want, g = fit({}, 0, **many)[1]["P"], FL.ACTR._m
    with mock.patch.object(FL.ACTR, "_m", lambda self, tp, td, now: g(self, tp[..., 1:], td[..., 1:], now)):
        check("a trace left out is caught", not same(fit({}, 0, **many)[1]["P"], want))


def bench():
    shape = dict(nl=1500, per=80, I=800, K=30)
    for tag in ("before", "after", "before", "after"):
        if tag == "before":
            with Before():
                m, o, a, b = fit({}, 0, **shape)
        else:
            m, o, a, b = fit({}, 0, **shape)
        h = hashlib.sha256(o["P"].tobytes() + m.b.tobytes()).hexdigest()[:12]
        print(f"{tag:6s}  fit {a:6.2f} s   read {b:5.2f} s   {h}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--seeds", type=int, default=2)
    ap.add_argument("--bench", action="store_true")
    a = ap.parse_args()
    if a.bench:
        return bench()
    parts()
    whole(a.seeds)
    can_fail()
    print("FAILED: " + ", ".join(FAILED) if FAILED else "every check passed")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
