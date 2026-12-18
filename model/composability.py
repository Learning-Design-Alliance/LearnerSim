"""
Composability: a learner's structure state for a family of skills, off by default (COMPOSABILITY_ENABLED False).

THE MECHANISM (a candidate: "same examples, different structure"; Phillips 2021 and Phillips, Takeda &
Sugimoto 2016 on systematicity as a universal construction). Besides each skill's mastery, a learner carries for a
skill family a state z in {0, 1}:

  z = 1 (composable): a multi-skill item is answered from its parts, by the conjunctive (AND) gate inside the
        slip-and-guess envelope, P = guess + (1 - guess - slip) * prod_k p_k, where p_k is the chance of producing
        component k. A combination never practised is answered exactly as a practised one with the same component
        masteries.
  z = 0 (associative): each combination c is learned only by practising it, as an item: an association trace whose
        logit is a0 + g + rate * eta * log(1 + n_c) - d_c (n_c the learner's earlier answers on c, g the general
        factor), answered P = guess + (1 - guess - slip) * sigmoid(trace). A never-practised combination is answered
        at the trace's start, whatever the component masteries.

  The switch from 0 to 1 is a learning event of its own, by one of three rules: "count" (at n_star distinct
  combinations met), "hazard" (each new combination met flips z with probability sigmoid(hazard_slope * (n - n_star)))
  and "instruction" (an instruction event that names the structure flips z with probability p_instruction). With
  n_star_scales_with_K, n_star = ceil(n_star_ratio * K) for a family of K combinations (Phillips et al. 2016's cost
  trade-off; the ratio is a dial until that paper is read for it). z never returns to 0.

OFF. With the switch off every combination is answered by the AND gate (z = 1 from the start), which is what
`and_gate` computes; nothing in world.py calls this module yet, so world.py's outputs are unchanged by its presence
(checks/test_composability.py: OFF). Wiring it into world.py's hyperedge items (`w.hyper`) is a separate change.

THE FLOOR WORLDS. `simulate` draws answer logs from the floor worlds of a pre-registered composition test on one layout: K_single skills practised alone, K_combo_only skills met only inside combinations (so
some first encounters are not unseen in Lake & Baroni's sense), pairs as combinations.
  W1 associative, matched: z = 0; a combination already practised is answered at the AND gate's value (the same-law
     pair with W2: identical on every seen-combination answer, different only on unseen ones).
  W1t associative, traced: z = 0, every combination learned by practice as an item.
  W2 compose-only: z = 1 throughout (the switch off).
  W3 switch-at-count: z = 0 (traced) until n_star distinct combinations met, then 1.
  W4 learning-rate change: z = 0 (traced); every rate doubles at a learner-specific answer index.
  W5 general factor: z = 0 (traced); the general factor's SD is tripled.
  W6 rising discrimination: z = 0 (traced); every logit is scaled by 1 + kappa * (answers so far / answers in all).
Component mastery: logit m_k = g + b_k - d_k + rate * log(1 + n_k), n_k the learner's earlier answers on items that
carry k (single or combined; practising a combination trains its parts in every world).

INVARIANTS (formal screen, build; property tests in checks/test_composability.py):
  OFF     the switch off: every combination's P is the AND gate's, z is 1, and no random number is drawn by the
          transition;
  MONO    z never returns from 1 to 0, under every rule;
  RANGE   every P lies in [guess, 1 - slip];
  SEEN    z = 1: a seen and an unseen combination with equal component masteries have equal P;
  INDEP   z = 0: P on a never-practised combination does not change with the component masteries, given g;
  W1W2    the matched pair: on any answer to a combination already practised, W1's P equals W2's.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

COMPOSABILITY_ENABLED = False


@dataclass(frozen=True)
class Config:
    enabled: bool = COMPOSABILITY_ENABLED
    rule: str = "count"                 # count | hazard | instruction
    n_star: int = 8
    hazard_slope: float = 1.0
    p_instruction: float = 0.5
    n_star_scales_with_K: bool = False
    n_star_ratio: float = 0.3
    assoc: str = "traced"               # traced | matched (W1: a practised combination answers at the AND gate)
    a0: float = -1.5                    # association trace's start (logit)
    eta: float = 1.0                    # association learning, multiplies the learner's rate


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def envelope(q, guess, slip):
    """P(correct) from P(producing the answer) q, inside the slip-and-guess envelope."""
    return guess + (1.0 - guess - slip) * q


def and_gate(p_components, guess, slip):
    """The conjunctive gate: the product of the components' production chances (last axis), in the envelope."""
    return envelope(np.prod(np.asarray(p_components, float), axis=-1), guess, slip)


def assoc_logit(cfg: Config, g, rate, n_c, d_c):
    """The association trace of a combination practised n_c times before (logit)."""
    return cfg.a0 + g + rate * cfg.eta * np.log1p(n_c) - d_c


def response_p(cfg: Config, z, p_components, g, rate, n_c, d_c, guess, slip):
    """P(correct) on a combination. Off: the AND gate. On: z = 1 the AND gate; z = 0 the association trace, or under
    assoc 'matched' the AND gate on a combination practised before and the trace's start on a new one."""
    gate = and_gate(p_components, guess, slip)
    if not cfg.enabled:
        return gate
    z = np.asarray(z, bool)
    n_c = np.asarray(n_c, float)
    trace = envelope(sigmoid(assoc_logit(cfg, g, rate, n_c, d_c)), guess, slip)
    if cfg.assoc == "matched":
        trace = np.where(n_c > 0, gate, trace)
    return np.where(z, gate, trace)


def n_star_for(cfg: Config, K: int) -> int:
    return int(math.ceil(cfg.n_star_ratio * K)) if cfg.n_star_scales_with_K else int(cfg.n_star)


def transition(cfg: Config, z, n_met, rng=None, new_met=None, instruction=None, K: int = 0):
    """z after an answer: n_met distinct combinations met so far (after this answer), new_met whether this answer met a
    new combination, instruction whether an instruction event named the structure. Off: z is 1 and nothing is drawn."""
    z = np.asarray(z, bool)
    if not cfg.enabled:
        return np.ones_like(z)
    ns = n_star_for(cfg, K)
    n_met = np.asarray(n_met)
    if cfg.rule == "count":
        flip = n_met >= ns
    elif cfg.rule == "hazard":
        nm = np.zeros_like(z) if new_met is None else np.asarray(new_met, bool)
        flip = nm & (rng.random(z.shape) < sigmoid(cfg.hazard_slope * (n_met - ns)))
    elif cfg.rule == "instruction":
        ins = np.zeros_like(z) if instruction is None else np.asarray(instruction, bool)
        flip = ins & (rng.random(z.shape) < cfg.p_instruction)
    else:
        raise ValueError(f"unknown rule {cfg.rule!r}")
    return z | flip


# ------------------------------------------------------------------------------------------------ the floor worlds
WORLDS = ("W1", "W1t", "W2", "W3", "W4", "W5", "W6")


@dataclass
class Layout:
    K_single: int = 8          # skills practised alone (their pairs can be unseen combinations)
    K_combo_only: int = 3      # skills met only inside combinations
    singles: int = 60          # single-skill answers per learner
    repeats: int = 40          # answers on combinations met before
    nonqual: tuple = (4, 20)   # first encounters of non-qualifying combinations, uniform in this range
    guess: float = 0.10
    slip: float = 0.05
    sd_g: float = 0.5
    sd_b: float = 0.5
    sd_dk: float = 0.5
    sd_dc: float = 0.3
    rate_mu: float = math.log(0.8)
    rate_sd: float = 0.3
    w5_sd_g_mult: float = 3.0
    w4_mult: float = 2.0
    w6_kappa: float = 1.0
    extra: dict = field(default_factory=dict)


def _pairs(K_single, K_combo_only):
    K = K_single + K_combo_only
    pairs = [(a, b) for a in range(K) for b in range(a + 1, K)]
    qual = np.array([b < K_single for a, b in pairs])
    return np.array(pairs), qual


def simulate(world: str, n_learners: int, m_unseen: int, seed: int, n_star: int = 8, layout: Layout | None = None):
    """One world's answer log. Each learner gives `singles` single-skill answers on the K_single skills, meets
    `m_unseen` unseen combinations (both parts practised alone at least once before, the combination never: the
    probes), a uniform number in `nonqual` of combinations carrying a combination-only skill, and `repeats` answers
    on combinations met before; the order is random, with each probe placed after its parts' first single answers.
    Returns a dict of flat arrays, one entry per answer, in learner then time order:
      learner, t, kind (0 single, 1 first encounter of a qualifying combination = probe, 2 first encounter of a
      non-qualifying combination, 3 repeat), skill_a, skill_b (b = -1 for a single), combo (-1 for a single),
      n_met_before (distinct combinations met before this answer), n_c (earlier answers on this combination), y,
      and the truth: p (the answer's P), z (the structure state at the answer).
    The world's own random stream is np.random.default_rng(seed); nothing else is drawn from."""
    if world not in WORLDS:
        raise ValueError(world)
    L = layout or Layout()
    rng = np.random.default_rng(seed)
    K = L.K_single + L.K_combo_only
    pairs, qual = _pairs(L.K_single, L.K_combo_only)
    C = len(pairs)
    if m_unseen > int(qual.sum()):
        raise ValueError("m_unseen exceeds the qualifying combinations")
    N = n_learners
    sd_g = L.sd_g * (L.w5_sd_g_mult if world == "W5" else 1.0)
    g = rng.normal(0, sd_g, N)
    b = rng.normal(0, L.sd_b, (N, K))
    dk = rng.normal(0, L.sd_dk, K)
    dc = rng.normal(0, L.sd_dc, C)
    rate = np.exp(rng.normal(L.rate_mu, L.rate_sd, N))
    nq = rng.integers(L.nonqual[0], L.nonqual[1] + 1, N)
    T = L.singles + L.repeats + m_unseen + nq            # answers per learner
    Tmax = int(T.max())
    # the event plan: a shuffled list of kinds per learner (padded with -1 beyond T)
    plan = np.full((N, Tmax), -1, np.int64)
    for i in range(N):
        kinds = np.r_[np.zeros(L.singles, int), np.ones(m_unseen, int), np.full(nq[i], 2), np.full(L.repeats, 3)]
        plan[i, :T[i]] = rng.permutation(kinds)
    t_switch_rate = rng.integers(0, np.maximum(1, T)) if world == "W4" else None
    cfg = Config(enabled=world != "W2", rule="count", n_star=n_star,
                 assoc="matched" if world == "W1" else "traced")
    z = np.zeros(N, bool) if cfg.enabled else np.ones(N, bool)
    n_k = np.zeros((N, K))
    n_c = np.zeros((N, C))
    met = np.zeros((N, C), bool)
    sing = np.zeros((N, K))
    pending = np.zeros(N, np.int64)                       # probes that could not be placed yet
    out = {k: [] for k in ("learner", "t", "kind", "skill_a", "skill_b", "combo", "n_met_before", "n_c", "y", "p", "z")}
    rows = np.arange(N)
    t = 0
    while True:
        active = t < T
        if not active.any() and not pending.any():
            break
        kind = np.where(active, plan[:, min(t, Tmax - 1)], -1)
        # a pending probe goes first when one can now be placed
        elig = (~met) & qual[None, :] & (sing[:, pairs[:, 0]] >= 1) & (sing[:, pairs[:, 1]] >= 1)
        can = elig.any(1)
        go_pending = (pending > 0) & can & (kind != 1)
        kind = np.where(go_pending, 1, kind)
        pending -= go_pending
        # a probe that cannot be placed waits, and this answer becomes a single
        blocked = (kind == 1) & ~can & ~go_pending
        pending += blocked
        kind = np.where(blocked, 0, kind)
        # a repeat with nothing met becomes a single, and is answered again later as a repeat
        norep = (kind == 3) & ~met.any(1)
        kind = np.where(norep, 0, kind)
        # learners past their plan with a pending probe they still cannot place get a single first
        extra_single = (~active) & (pending > 0) & ~can
        kind = np.where(extra_single, 0, kind)
        live = kind >= 0
        if not live.any():
            t += 1
            continue
        sa = np.full(N, -1)
        sb = np.full(N, -1)
        cc = np.full(N, -1)
        s0 = live & (kind == 0)
        sa[s0] = rng.integers(0, L.K_single, int(s0.sum()))
        for kd, pool in ((1, elig), (2, (~met) & ~qual[None, :]), (3, met)):
            sel = live & (kind == kd)
            if sel.any():
                sc = np.where(pool[sel], rng.random((int(sel.sum()), C)), -1.0)
                cc[sel] = sc.argmax(1)
        comb = cc >= 0
        sa[comb], sb[comb] = pairs[cc[comb], 0], pairs[cc[comb], 1]
        r_eff = rate.copy()
        if world == "W4":
            r_eff = np.where(t >= t_switch_rate, rate * L.w4_mult, rate)
        scale = np.ones(N)
        if world == "W6":
            scale = 1.0 + L.w6_kappa * np.minimum(1.0, t / np.maximum(1, T))
        def comp_logit(k):
            return g + b[rows, k] - dk[k] + r_eff * np.log1p(n_k[rows, k])
        p = np.zeros(N)
        la = comp_logit(np.maximum(sa, 0)) * scale
        p_single = envelope(sigmoid(la), L.guess, L.slip)
        p = np.where(s0, p_single, p)
        if comb.any():
            lb = comp_logit(np.maximum(sb, 0)) * scale
            pc = np.stack([sigmoid(la), sigmoid(lb)], -1)
            ncc = n_c[rows, np.maximum(cc, 0)]
            dcc = dc[np.maximum(cc, 0)]
            if world == "W6":
                trace = envelope(sigmoid(assoc_logit(cfg, g, r_eff, ncc, dcc) * scale), L.guess, L.slip)
                gate = and_gate(pc, L.guess, L.slip)
                pcomb = np.where(z, gate, trace)
            else:
                pcomb = response_p(cfg, z, pc, g, r_eff, ncc, dcc, L.guess, L.slip)
            p = np.where(comb, pcomb, p)
        y = rng.random(N) < p
        idx = np.flatnonzero(live)
        n_met_before = met.sum(1)
        for key, val in (("learner", rows), ("t", np.full(N, t)), ("kind", kind), ("skill_a", sa), ("skill_b", sb),
                         ("combo", cc), ("n_met_before", n_met_before), ("n_c", np.where(comb, n_c[rows, np.maximum(cc, 0)], 0)),
                         ("y", y), ("p", p), ("z", z)):
            out[key].append(np.asarray(val)[idx])
        # updates: practice counts, singles, met, and the structure state
        n_k[idx, sa[idx]] += 1
        ib = idx[comb[idx]]
        n_k[ib, sb[ib]] += 1
        i0 = idx[s0[idx]]
        sing[i0, sa[i0]] += 1
        n_c[ib, cc[ib]] += 1
        new = np.zeros(N, bool)
        new[ib] = ~met[ib, cc[ib]]
        met[ib, cc[ib]] = True
        if world == "W3":
            z = transition(cfg, z, met.sum(1), rng=None, new_met=new, K=C)
        t += 1
        if t > 4 * Tmax + 1000:
            raise RuntimeError("probe placement did not finish")
    res = {k: np.concatenate(v) for k, v in out.items()}
    o = np.lexsort((res["t"], res["learner"]))
    return {k: v[o] for k, v in res.items()}
