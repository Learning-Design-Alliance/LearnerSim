#!/usr/bin/env python3
"""E3's MML stage-2 option (calibrate(stage2="mml", cycles=1|2); off by default): the population prior by marginal
maximum likelihood with adaptive bifactor Gauss-Hermite quadrature (model/e3_mml.py) in place of the linearised cells.

    python3 checks/test_e3_mml.py            # exit 1 if any test fails; needs hypothesis (checks/requirements-spec.txt)

  OFF        calibrate at its defaults, and with stage2="cells", cycles=1 written out, gives the same model, byte for
             byte, as the code before the option (estimator.py from git history, loaded as another module), with no
             "stage2" key in meta; Hypothesis over seeded random small worlds (forgetting on and off)
  RECOVERY   the synthetic static check: on static data drawn from E3's stated form (one fixed world, 3,000 learners)
             with the true items given, the MML prior recovers the general share a^2 lambda^2 and the local share
             a^2 D within .03 (mean log ratio to the truth, on one-item and four-item components alike), and the
             default stage 2's cells do not (they under-read the shares; the check can fail)
  INVARIANTS Hypothesis over seeded random small worlds, calibrate(stage2="mml", cycles=2): D within its bounds, the
             sign anchor, thin components at the pooled values, iterations within the cap, and the model changed
  PARITY     calibrate(stage2="mml", cycles=1) and (cycles=2) reproduce the reference implementation's outputs on a
             fixed simulated input (checks/e3-mml-parity.json: items, beta, asymptotes, the prior, BKT and Elo); the
             fixture carries the input's SHA-256, checked first
  WORKERS    mml_workers=2 gives the same model, byte for byte, as mml_workers=1
  SCOPE      unsupported combinations raise (cycles 3, an unknown stage2, cycles 2 with the cells stage 2, the gap
             term, K16's loadings)
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from hypothesis import given, settings, strategies as st

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
sys.path.insert(0, str(MODEL))
import e3_core as GS  # noqa: E402
import e3_mml  # noqa: E402
import estimator as E  # noqa: E402

FIXTURE = ROOT / "checks" / "e3-mml-parity.json"
PARITY_TOL = 1e-7          # cross-CPU rounding through 60 EM iterations; on one machine the difference is 0
RECOVERY_TOL = 0.03
RECOVERY_SEED = 7
RESULTS = []
QUIET = dict(log=lambda *a, **k: None)


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}", flush=True)


# ------------------------------------------------------------------------------------------------ inputs
def parity_world(seed=20261219, nl=300, K=8, per=5, ncell=4.0):
    """A static world from E3's stated form: components of one or three items, a third of the items multiple choice
    (c .2), practice x = log1p(rank in cell). Returns the Obs columns and the item metadata. (A verbatim copy of the
    reference run's input generator; the fixture's SHA-256 of the arrays guards the copy.)"""
    rng = np.random.default_rng(seed)
    nitem = np.where(np.arange(K) % 2 == 0, 1, 3)
    item_comp = np.repeat(np.arange(K), nitem)
    I = len(item_comp)
    item_mc = (np.arange(I) % 3 == 0)
    a = rng.uniform(0.7, 1.8, I)
    b = rng.normal(0, 1, I)
    c = np.where(item_mc, 0.2, 0.0)
    d = np.full(I, 0.99)
    mu = rng.normal(0, 0.5, K)
    lam = rng.uniform(0.3, 1.0, K)
    D = rng.uniform(0.15, 1.2, K)
    beta = 0.2
    g = rng.normal(0, 1, nl)
    L_, I_, K_, Y_, T_ = [], [], [], [], []
    t = 0.0
    for l in range(nl):
        for k in rng.choice(K, per, replace=False):
            u = rng.normal(0, np.sqrt(D[k]))
            its = np.flatnonzero(item_comp == k)
            for r in range(1 + rng.geometric(1 / ncell)):
                i = int(rng.choice(its))
                eta = a[i] * (mu[k] + lam[k] * g[l] + u + beta * np.log1p(r) - b[i])
                t += 60.0
                L_.append(l), I_.append(i), K_.append(int(k)), T_.append(t)
                Y_.append(float(rng.random() < c[i] + (d[i] - c[i]) / (1 + np.exp(-eta))))
    i_ = np.array(I_, np.int64)
    cols = {"l": np.array(L_, np.int64), "i": i_, "k": np.array(K_, np.int64), "y": np.array(Y_, float),
            "t": np.array(T_, float), "mc": item_mc[i_], "help": np.zeros(len(i_), np.int8)}
    return cols, item_comp.astype(np.int64), item_mc, K


def input_sha(cols, item_comp, item_mc):
    h = hashlib.sha256()
    for k in ("l", "i", "k", "y", "t", "mc", "help"):
        h.update(np.ascontiguousarray(cols[k]).tobytes())
    h.update(np.ascontiguousarray(item_comp).tobytes())
    h.update(np.ascontiguousarray(item_mc).tobytes())
    return h.hexdigest()


def obs(M, cols):
    return M.Obs(cols["l"], cols["i"], cols["k"], cols["y"], cols["t"], cols["mc"], cols["help"])


def recovery_world(seed=RECOVERY_SEED, nl=3000, K=60, per=18, ncell=6.0):
    """The synthetic static check's world: static data from E3's stated form with known items (c 0, d .99), half the
    components holding one item and half four; each learner meets `per` components in random order and answers each
    1 + geometric(1 / ncell) times (practice x = log1p(rank in cell), as Att computes it). Returns Att and the truth."""
    rng = np.random.default_rng(seed)
    nitem = np.where(np.arange(K) < K // 2, 1, 4)
    item_comp = np.repeat(np.arange(K), nitem)
    I = len(item_comp)
    a = rng.uniform(0.7, 1.8, I)
    b = rng.normal(0, 1, I)
    c, d = np.zeros(I), np.full(I, 0.99)
    mu = rng.normal(0, 0.5, K)
    lam = rng.uniform(0.3, 1.0, K)
    D = rng.uniform(0.15, 1.2, K)
    beta = 0.2
    g = rng.normal(0, 1, nl)
    rows = []
    t = 0.0
    for l in range(nl):
        comps = rng.choice(K, per, replace=False)
        for k in comps:
            u = rng.normal(0, np.sqrt(D[k]))
            n = 1 + rng.geometric(1 / ncell)
            its = np.flatnonzero(item_comp == k)
            for r in range(n):
                i = rng.choice(its)
                eta = a[i] * (mu[k] + lam[k] * g[l] + u + beta * np.log1p(r) - b[i])
                y = float(rng.random() < c[i] + (d[i] - c[i]) / (1 + np.exp(-eta)))
                t += 1.0
                rows.append((l, i, k, y, t))
    R = np.array(rows)
    ob = E.Obs(R[:, 0].astype(np.int64), R[:, 1].astype(np.int64), R[:, 2].astype(np.int64), R[:, 3], R[:, 4],
               np.zeros(len(R), bool), np.zeros(len(R), np.int8))
    return E.Att(ob), dict(a=a, b=b, c=c, d=d, mu=mu, lam=lam, D=D, beta=beta, item_comp=item_comp, K=K)


def shares(tr, lam, D):
    """Mean log(G / G_true) and log(L / L_true) per component shape, G = a^2 lambda^2, L = a^2 D (true a)."""
    ic, a = tr["item_comp"], tr["a"]
    lg = np.log(a ** 2 * lam[ic] ** 2) - np.log(a ** 2 * tr["lam"][ic] ** 2)
    ll = np.log(a ** 2 * D[ic]) - np.log(a ** 2 * tr["D"][ic])
    single = np.bincount(ic, None, tr["K"])[ic] == 1
    return {sh: (float(lg[m].mean()), float(ll[m].mean())) for sh, m in (("one-item", single), ("four-item", ~single))}


def load_pre():
    """estimator.py before the option (the parent of the commit that added it; HEAD until it is committed)."""
    add = subprocess.check_output(["git", "log", "-S", 'stage2="cells", cycles=1', "--format=%H", "--",
                                   "model/estimator.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/estimator.py"], cwd=ROOT, text=True)
    assert 'stage2="cells"' not in src, "the pre-option estimator holds the option"
    tmp = MODEL / "_estimator_pre_mml_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("estimator_pre_mml", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["estimator_pre_mml"] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def model_bytes(m):
    """Every array and number of a Model, and its meta, as bytes."""
    out = {f: np.asarray(getattr(m, f)).tobytes() for f in ("a", "b", "c", "d", "a_ref", "b_ref", "bkt")}
    out.update(beta=repr(m.beta), c_cr=repr(m.c_cr), d_cr=repr(m.d_cr), elo_c=repr(m.elo_c), K=repr(m.K),
               mu=m.prior.mu.tobytes(), W=m.prior.W.tobytes(), D=m.prior.D.tobytes(), kind=m.prior.kind,
               meta=repr(sorted((k, repr(v)) for k, v in m.meta.items())))
    return out


def small_world(seed):
    rng = np.random.default_rng(seed)
    K = int(rng.integers(2, 10))
    return parity_world(seed=seed, nl=int(rng.integers(60, 160)), K=K, per=min(K, 1 + int(rng.integers(1, 3))),
                        ncell=float(rng.uniform(2.0, 5.0)))


# ------------------------------------------------------------------------------------------------ tests
PRE = None


def test_off():
    global PRE
    PRE = PRE or load_pre()
    seen = []

    @settings(max_examples=6, deadline=None, derandomize=True, database=None)
    @given(seed=st.integers(0, 2 ** 31 - 1), forget=st.sampled_from(["none", None]))
    def prop(seed, forget):
        cols, ic, imc, K = small_world(seed)
        for M in (E, PRE):
            if forget:
                M.set_forgetting(forget)
        try:
            m_now = E.calibrate(obs(E, cols), ic, imc, K, nest=None, fading=None, **QUIET)     # the learner level and the fading read off (D0090)
            m_cells = E.calibrate(obs(E, cols), ic, imc, K, stage2="cells", cycles=1, nest=None, fading=None, **QUIET)
            m_pre = PRE.calibrate(obs(PRE, cols), ic, imc, K, **QUIET)
        finally:
            for M in (E, PRE):
                M.set_forgetting()
        b_now, b_cells, b_pre = model_bytes(m_now), model_bytes(m_cells), model_bytes(m_pre)
        seen.append(seed)
        assert "stage2" not in m_now.meta
        assert b_now == b_pre, [k for k in b_now if b_now[k] != b_pre.get(k)]
        assert b_cells == b_pre, [k for k in b_cells if b_cells[k] != b_pre.get(k)]

    try:
        prop()
        check("OFF", True, f"{len(seen)} worlds: default and stage2='cells' byte-identical to the pre-option code")
    except AssertionError as ex:
        check("OFF", False, str(ex)[:200])


def test_recovery():
    """The synthetic static check, on its one fixed world (RECOVERY_SEED; 3,000 learners, 60 components, about 377,000
    answers). A property of the estimator's bias, so it is read on a world large enough that sampling noise sits well
    under the bar; on worlds a tenth that size the mean log ratio over a handful of components moves by +-.1 from
    noise alone, which is why this check is not drawn over random seeds (INVARIANTS are)."""
    at, tr = recovery_world()
    a, b, c, d, beta, K = tr["a"], tr["b"], tr["c"], tr["d"], tr["beta"], tr["K"]
    th = e3_mml.theta_at(at, a, b, c, d, beta)
    pr0, _ = GS.fit_dense(GS.cells(at, th, a, b, c, d, K, beta), 1)
    cells = shares(tr, np.abs(pr0.W[:, 0]), pr0.D)
    pr, info = e3_mml.prior_mml(at, a, b, c, d, K, beta, copy.deepcopy(pr0))
    mml = shares(tr, pr.W[:, 0], pr.D)
    worst = max(abs(v) for sh in mml.values() for v in sh)
    worst_cells = max(abs(v) for sh in cells.values() for v in sh)
    fmt = "; ".join(f"{sh} G {v[0]:+.3f} L {v[1]:+.3f}" for sh, v in mml.items())
    check("RECOVERY", worst <= RECOVERY_TOL, f"{at.n} answers; MML worst |mean log ratio| {worst:.3f} ({fmt}); "
                                             f"{info['iters']} iterations")
    check("RECOVERY can fail", worst_cells > RECOVERY_TOL,
          f"the default stage 2's cells on the same world: worst |mean log ratio| {worst_cells:.3f}")


def test_invariants():
    """Over seeded random small worlds: the MML prior's D lies in [D_LO, D_HI]; its median loading is positive (the
    sign anchor); a component with fewer than MIN_CELLS cells holds the pooled values (the mean loading, median D and
    median mu of the others); the iterations recorded are at most ITERS; and the option changes the model (so OFF can
    fail)."""
    seen = []

    @settings(max_examples=8, deadline=None, derandomize=True, database=None)
    @given(seed=st.integers(0, 2 ** 31 - 1))
    def prop(seed):
        cols, ic, imc, K = small_world(seed)
        m = E.calibrate(obs(E, cols), ic, imc, K, stage2="mml", cycles=2, **QUIET)
        off = E.calibrate(obs(E, cols), ic, imc, K, **QUIET)
        pr = m.prior
        lam, D, mu = pr.W[:, 0], pr.D, pr.mu
        assert np.all(D >= e3_mml.D_LO - 1e-12) and np.all(D <= e3_mml.D_HI + 1e-12), D
        assert np.median(lam) > 0, lam
        at = E.Att(obs(E, cols).single())
        n_cells = np.bincount(np.unique(at.l.astype(np.int64) * (K + 1) + at.k) % (K + 1), None, K)
        thin = n_cells < e3_mml.MIN_CELLS
        if thin.any() and (~thin).any():
            assert np.allclose(lam[thin], lam[~thin].mean()), (lam, thin)
            assert np.allclose(D[thin], np.median(D[~thin])), (D, thin)
            assert np.allclose(mu[thin], np.median(mu[~thin])), (mu, thin)
        assert all(1 <= f["iters"] <= e3_mml.ITERS for f in m.meta["stage2"]["fits"]), m.meta["stage2"]
        assert not np.array_equal(m.prior.D, off.prior.D), "the option did not change the prior"
        seen.append((seed, int(thin.sum())))

    try:
        prop()
        check("INVARIANTS", True, f"{len(seen)} worlds, {sum(t > 0 for _, t in seen)} with thin components")
    except AssertionError as ex:
        check("INVARIANTS", False, str(ex)[:300])


def test_parity():
    ref = json.loads(FIXTURE.read_text())
    cols, ic, imc, K = parity_world()
    sha = input_sha(cols, ic, imc)
    if sha != ref["input_sha256"]:
        check("PARITY input", False, "parity_world's arrays differ from the reference run's input")
        return
    check("PARITY input", True, f"{len(cols['y'])} answers, SHA-256 matches")
    E.set_forgetting("none")
    try:
        for cyc in (1, 2):
            m = E.calibrate(obs(E, cols), ic, imc, K, stage2="mml", cycles=cyc, **QUIET)
            r = ref[f"cycles{cyc}"]
            got = {"a": m.a, "b": m.b, "c": m.c, "d": m.d, "beta": m.beta, "mu": m.prior.mu, "lam": m.prior.W[:, 0],
                   "D": m.prior.D, "bkt": m.bkt, "elo_c": m.elo_c}
            diff = {k: float(np.max(np.abs(np.asarray(got[k], float) - np.asarray(r[k], float)))) for k in got}
            worst = max(diff.values())
            ok = worst <= PARITY_TOL and m.meta["stage2"]["cycles"] == cyc and len(m.meta["stage2"]["fits"]) == cyc
            check(f"PARITY cycles={cyc}", ok, f"largest difference from the reference {worst:.2e} "
                                              f"({max(diff, key=diff.get)})")
    finally:
        E.set_forgetting()


def test_workers():
    cols, ic, imc, K = small_world(11)
    m1 = E.calibrate(obs(E, cols), ic, imc, K, stage2="mml", cycles=2, mml_workers=1, **QUIET)
    m2 = E.calibrate(obs(E, cols), ic, imc, K, stage2="mml", cycles=2, mml_workers=2, **QUIET)
    check("WORKERS", model_bytes(m1) == model_bytes(m2), "mml_workers 2 against 1")


def test_scope():
    cols, ic, imc, K = small_world(12)
    ob = obs(E, cols)
    bad = [dict(stage2="mml", cycles=3), dict(stage2="other"), dict(stage2="cells", cycles=2),
           dict(stage2="mml", gap_term="step+dose"), dict(stage2="mml", loadings_tau=E.E3_K16P_TAU)]
    raised = 0
    for kw in bad:
        try:
            E.calibrate(ob, ic, imc, K, **QUIET, **kw)
        except ValueError:
            raised += 1
    check("SCOPE", raised == len(bad), f"{raised} of {len(bad)} unsupported combinations raise")


TESTS = [test_off, test_scope, test_workers, test_parity, test_invariants, test_recovery]

if __name__ == "__main__":
    for t in TESTS:
        t()
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} passed" + (f"; FAILED: {', '.join(bad)}" if bad else ""))
    sys.exit(1 if bad else 0)
