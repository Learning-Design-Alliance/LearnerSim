# Coupling alone: the rig-1 isolation harness (flight 2 blocker, item coupling-rig1)

Started 6 Nov 2026, a blocker-owner agent in an earlier session's branch (PROCESS 37, 43). PLAYBOOK 1,
4.4, 5c, 5d, 5e (rig 1); PROCESS 19b, 23, 26-28, 32, 34. Driver: `coupling_rig1.py` (this folder); outputs `floor.json`,
`rig1.json` here. Simulator seeds: spent only (0-31); no counted seed, no held-out corpus, no real data at all; nothing
under the programme's private research folder; `a separate study` untouched; no pinned file edited (the harness imports
world.py, builds its worlds with `world.build`, calls `World.limit` and executes world.py's own statement text for the
growth and gain lines; module constants change only inside its own process).

## What was asked

Flight 2 (`retention-weeks`, flight.yaml) has `fly_flagged: {}`, so coupling is in its cone with no accepted flag and
needs an isolated or subsystem rung of C2 or above (hop criterion b). The readiness item reads "validate coupling alone
(rig 1): build an isolation harness" (state: isolated none, harness none; subsystem `structure`).

## What the record already said (PROCESS 23)

The Agent tool was not available to this worker, so the repo-memory and data-expert agents could not be asked; the
record was read directly (a limit, recorded). No data question arises: every input comes from the simulator.
- `traces/windtunnel_rig1.md` (4 Nov): coupling's units sit in seven phase blocks (B02, B03, B15, B21, B32, B36, B61),
  none with a target of its own, so carried it as `untested-coupling`; its null (no_coupling) moved LF_rt on
  flight 1's proxies (`traces/untested_spread/coupling.json`).
- `out/audit/coupling.md` (4 Nov, the coupling lead) names the one test of coupling that can fail: an intervention
  contrast, teach B and test an untaught A against teaching A (K55-a). The integrated model fails it: K55-a .002, .001,
  -.005 (seeds 0-2, `traces/k55_couple.py`). Growth is proportional to the receiver's own level (van der Maas 2006's
  product form), so coupling only raises the ceiling L = k + M theta; and every readout reads theta / L, so raising
  theta_B lowers the measured proficiency of A at first (audit point 2). An XFER candidate (world.XFER, off, not
  registered) reaches K55-a .50-.52 (`traces/k55_xfer.py`); it is not in the current model and is not tested here.
- mechanisms.yaml: rung C1 integrated; rung blocker for C2 "no checks.py test of M, L or the intrinsic term"; held-out
  targets D1_interactivity, KPg_gap, LF_rt, NWa_r, P4_expert, P8_pre_post, none judgeable on coupling alone.
- The shape copied is `traces/cogload_rig1/` (schedule mode, a planted-effect floor with pooled truths, rules and
  priors committed before any run) and `traces/belonging_rig1/` (the mechanism's own world.py text executed, not
  re-typed).

**Disclosure:** this agent has read model values for K55-a (above) before writing these rules, so it cannot grade the
K55 targets blind (PLAYBOOK 4.4). The bands are the literature note's, written 3-4 Nov, before this harness.

## The mechanism and the harness

Coupling's statements in world.py (code_anchors.yaml spans), each found verbatim and run from world.py's own text:
- **S_M** (build): `M = raw * C_COUPLING / max(abs(np.linalg.eigvals(raw)))`, through `world.build(seed)` itself;
- **S_LIMIT** (World.limit): `return self.k_tilde + self.theta @ self.M.T`, called as `World.limit` on the held state;
- **S_GROW** (school_day): `w.theta += R_INTRINSIC * w.theta * np.maximum(0, 1 - w.theta / L)`, executed as compiled;
- **S_GAIN** (attempt): `w.theta[i, k] += g * np.maximum(0, 1 - w.theta[i, k] / L[i, k])`, executed as compiled.
- Not exercised (mirror check only): lesson prep `L / mean L` and `anchor_strength`'s reuse of M (they scale lesson
  gains and encoding; no coupling target reads them). A pass or fail here covers S_M, S_LIMIT, S_GROW and S_GAIN only.

**Boundary inputs, held (schedule mode).**
- Planted state: k_tilde and theta from `world.build(seed)` (the general factor stays in k_tilde, as in the model).
- No other store is used: memory, forgetting, chunking, misconceptions, effort, beliefs, lessons and the response play
  no part; theta moves only through S_GROW (each school day) and S_GAIN (each scheduled attempt).
- Warm-up: 100 school days of S_GROW alone (as K55's day-100 branch), then three arms from the same state: control,
  teach B, teach A.
- Practice dose: Fuchs et al. 2009's 48 sessions over 16 weeks, as `traces/k55_xfer.py`: 6 attempts a session on 3
  school days in 5, over 80 school days.
- The per-attempt gain g entering S_GAIN (the attempt's G_PRACTICE x rate x effort part) is held at G_SCHED = .02 in
  theta units, the same for every learner and attempt.
- A = maths q5, B = maths q4 (they share hyperedge (4,5,6); M_AB = .0675); A2 = verbal q5 (distant topic; M = .005,
  the M0 floor); A3 = maths q7 (same domain, no hyperedge with q4; M = .0675, since Omega cannot tell them apart).

**Readout:** frac = theta / L, the quantity every proficiency readout in world.py reads. theta itself is reported.
K55-a = (frac_A | teach B - frac_A | control) / (frac_A | teach A - frac_A | control); K55-b the same for A2 over the
same denominator; K55-b' for A3, reported. Declared mismatch: the source's outcome is a test score; frac is coupling's
own output to the readout bus, before the observation model (isolated C3 already), whose map is monotone. N = 1,500
learners per seed.

## Targets

From `a literature note`, "Candidate pattern for the simulator":
- **K55-a**, teaching B raises an untaught neighbour A that shares an element with B: band **[.25, .80]** (Fuchs et al.
  2009, .27 / .53 = .51; Fuchs et al. 2024, .30-.78, derived).
- **K55-b**, teaching B does not raise a distant topic: **|ratio| <= .20** (Fuchs 2009 word problems -.10 to +.12;
  Hebert et al. 2016 far .13 / .56, secondary).
Both are **ungraded candidate patterns**: not in targets.yaml, no clause grades (PLAYBOOK 4.4).

## Rules, verdict strings and priors, written before any run (6 Nov 2026)

A smoke run (seed 31, mechanics only: .6-.8 s a world) printed no statistic.

### Instrument checks (`--floor`, out `floor.json`); any failure gives `INSTRUMENT FAILED (<which>)`

1. **Mirror.** S_M, S_LIMIT, S_GROW, S_GAIN and the two mirror-only statements each occur exactly once in world.py.
2. **Closed-form cases** (seeds 20, 21; these are the C2 rung blocker's checks): M symmetric, non-negative, zero
   diagonal; spectral radius of M equal to C_COUPLING (to 1e-9); World.limit equal to k + theta M^T computed
   independently (1e-12); S_GROW at R = .5 run 4,000 steps on 50 learners reaches the rest point (I - M)^-1 k (relative
   error below 1e-8); one S_GAIN step equals g (1 - theta/L) computed independently; under the null (C_COUPLING 0) M is
   exactly 0, L equals k exactly, and teaching B leaves theta_A and theta_A2 bit-identical to control.
3. **Detection floor (planted effect).** Worlds P_tau: the null (C_COUPLING 0) with a planted direct transfer: each
   teach-B attempt also adds tau x g x (1 - theta_A/L_A) to A, tau in {0, .1, .25, .5, 1}; and P_far: the null with
   .3 x g x (1 - theta_A2/L_A2) planted into A2. Truth per world: K55-a and K55-b on the pooled sample of seeds 20-31
   (18,000 learners). Reading: the 10-seed mean over seeds 10-19. **Floor passes** if (a) every reading is within
   max(2 SE, .02) of its truth; (b) the K55-a reading rises strictly with tau (the direction, not only the size);
   (c) tau .1 is separated from tau 0 at z >= 3 (a resolution of .1, below the band's lower edge by .15); (d) P_far's
   K55-b reading is outside |.| <= .20 and within (a)'s tolerance of its truth (the distant-topic check can fail).
   Priors: floor passes **.85**; closed-form cases pass **.90**.

### Rig 1 (`--rig1`, out `rig1.json`), only if the floor passed

Worlds, seeds 0-9 (N = 1,500, the schedule above):
- **N0 base**: world.py's constants (the candidate is the current form).
- **N1 null**: C_COUPLING = 0 (mechanisms.yaml's null_model).
- **N2** C_COUPLING = .05 (consolidate.py's `no_coupling` ablation), descriptive.
- **S1, S2** dose sensitivity: G_SCHED x .25 and x 2, descriptive.
- **S3** K55-d's condition: theta_A planted at 1e-6 (A starts at zero), descriptive.
- **PM** van der Maas signature, report only (seeds 0-2): k drawn iid (no general factor), S_GROW run to its rest
  point; mean off-diagonal r among the 8 maths components and among all 48, base and null.

**Pass rule.** `PASSES RIG 1 (ungraded targets)` if N0's 10-seed means lie inside both K55-a [.25, .80] and K55-b
|.| <= .20, and N1 is outside at least one. `NULL PASSES: NOT DISCRIMINATING` if N1 is inside both. Otherwise
`FAILS RIG 1 (<K55-a below|above band>; <K55-b outside |.| <= .20>)`. A key within one between-seed SD of a band edge is
reported as `EDGE` beside the verdict and does not change it. No constant is fitted here.
- What a pass may decide (5e): the mechanism reproduces its own targets with the null failing; because K55-a and K55-b
  are ungraded, the item goes to SCREENED and the isolated rung is recorded as `rig1-ungraded`, moving to C2 only once
  two blind grades find both clauses firm or soft (PLAYBOOK 4.4), which this agent cannot supply.
- What a fail means: with every input held, coupling's own form produces no near transfer to an untaught neighbour;
  the isolated rung stays none, the item records the fail, the mechanism keeps flying flagged, and the miss (already
  triaged to the form level in mechanisms.yaml, rival "overlap (shared elements, XFER)") goes to the main session.
- The closed-form cases are reported whatever the verdict, as evidence for the C2 rung blocker (for checks.py, the main
  session's file).

**Priors.** N0 K55-a (frac) inside [.25, .80] **.02** (growth is proportional to the receiver's own level, R_INTRINSIC
.002 a day, so raising L_A by about .0675 x the rise in theta_B moves theta_A little in 80 days); N0 K55-a (frac) below
zero **.70** (raising L_A lowers frac_A, audit point 2); N0 K55-a (theta) in [0, .05] **.85**; N0 |K55-b| <= .20
**.97**; N1 outside at least one **.98** (K55-a is exactly 0 under the null); **PASSES .02**; FAILS (K55-a below band)
**.95**; S3 K55-a (theta) below .01 **.95** (a component at zero cannot grow); PM base maths mean r above .05 **.80**,
null |r| below .02 **.95**.

**Why run at prior .02** (PROCESS 34 (2) applies to rig 2 and above; a reason is written anyway): the run is cheap
(about 3 core-minutes, local), it turns "no isolated test possible" into a recorded verdict on the mechanism
alone, and it says whether the integrated K55-a miss is the mechanism's own form or comes from routes outside it (the
integrated trace held nothing fixed).

### Results

(written after the runs, below this line)

Rules reached the record in an earlier commit (18:36:41 UTC): another session's auto-commit ("Whole model: work in progress")
took the two files this agent had staged; its content is the rules and harness exactly (`git diff` against it empty
before the first run, 18:38 UTC).

**Floor (18:39 UTC, seeds 10-19 read, 20-31 truth, N = 1,500): `FLOOR PASSES`.** Mirror: all six statements found once.
Closed-form cases pass on seeds 20 and 21: M symmetric, non-negative, zero diagonal; spectral radius .8000000000 =
C_COUPLING; World.limit equals k + theta M^T to 9e-16; S_GROW at R .5 reaches (I - M)^-1 k to a relative 3e-15; one
S_GAIN step equals g (1 - theta/L) exactly; under C_COUPLING 0, M is 0, L equals k and teaching B leaves A and A2
bit-identical. Planted worlds (reading = truth to the fourth decimal everywhere; SE under .0012): K55-a .000, .470,
.777, .942, 1.000 at tau 0, .1, .25, .5, 1 (rising: direction holds; tau .1 against 0 at z 579); P_far K55-b .831
(truth .831), outside |.| <= .20. Note for any reuse: at this dose the ratio is far from linear in tau (direct teaching
of A takes frac_A up by .83, near its ceiling, so the denominator saturates); the resolution criterion is in planted-tau
units, as written. Output `floor.json`.

**Rig 1 (18:41 UTC, seeds 0-9, N = 1,500): `FAILS RIG 1 (K55-a below band)`.**

| World | K55-a (frac) | K55-b (frac) | K55-b' maths q7 | K55-a (theta) | direct effect on frac_A | frac_A, control |
|---|---|---|---|---|---|---|
| N0 base | **-.0094** (SD .0001) | -.0007 | -.0094 | +.0002 | .839 | .148 |
| N1 null, C_COUPLING 0 | .0000 | .0000 | .0000 | .0000 | .827 | .167 |
| N2 C_COUPLING .05 (consolidate's no_coupling) | -.0007 | -.0001 | -.0007 | .0000 | .828 | .165 |
| S1 dose x .25 | -.0094 | -.0007 | -.0093 | +.0001 | .622 | .148 |
| S2 dose x 2 | -.0094 | -.0007 | -.0094 | +.0002 | .850 | .148 |
| S3 A starts at zero | -.0000 | -.0006 | -.0081 | .0000 | .985 | .000 |

Bands: K55-a [.25, .80]; K55-b |.| <= .20. Between-seed SDs are below .0001 on every ratio (the schedule has no noise;
only the planted learners differ by seed).

Positive manifold (report only; k drawn iid, theta at its rest point, seeds 0-2): base mean r among the 8 maths
components .463, .466, .452, among all 48 .274, .277, .287; null .010, .005, -.005 and -.000, -.000, .001.

- **Verdict by the rule:** N1 is outside K55-a's band (0), so the null fails; N0 is below K55-a's band (-.009 against a
  lower edge of .25) and inside K55-b: `FAILS RIG 1 (K55-a below band)`; no key is at an edge.
- **What it locates.** With every input held, coupling's own statements give **no near transfer**: teaching maths q4
  for 48 sessions raises frac_q4 by .84 and moves the untaught neighbour's frac by -.008 (a ratio of -.009), its theta by
  .0002 of what direct teaching gives. The sign is negative because raising theta_B raises L_A, and the readout reads
  theta_A / L_A (audit point 2), while growth proportional to theta_A at R_INTRINSIC .002 a day adds almost nothing in 80
  days. A component that starts at zero gets exactly nothing (S3). The ratio does not depend on the dose (S1, S2). So the
  integrated K55-a miss (.002, `traces/k55_couple.py`) is the mechanism's own form, not a route outside it: rig 1
  confirms at the mechanism the form-level reading already in mechanisms.yaml (rival "overlap (shared elements, XFER)").
  The same-domain q7 component, which shares no element with q4, moves exactly as q5 does: Omega cannot tell a
  neighbour that shares an element from one that does not (audit point 6).
- **What it does not touch.** The van der Maas signature holds alone: from independent ceilings the coupling produces a
  positive manifold (r .46 within maths) that the null does not. That is the mutualism claim coupling is faithful to;
  K55-a tests the near-transfer claim it was never written to make.
- **C2 evidence.** The closed-form cases are exactly the rung blocker mechanisms.yaml names for C2 ("no checks.py test
  of M, L or the intrinsic term"); they pass here, in isolation. They are not in checks.py (the main session's file).
- Priors against outcomes: closed-form .90 (passed); floor .85 (passed); N0 K55-a inside .02 (no); below zero .70 (yes,
  -.0094); theta ratio in [0, .05] .85 (yes, .0002); |K55-b| <= .20 .97 (yes); N1 outside .98 (yes); PASSES .02 (no);
  FAILS (K55-a below band) .95 (yes); S3 theta ratio below .01 .95 (yes); PM base above .05 .80 (yes, .46); PM null
  below .02 .95 (yes).

Cost: about 4 core-minutes on the local cores (floor 132 worlds and closed-form checks, rig 1 60 worlds plus the
manifold runs; .6 s a world with one BLAS thread); no rented machine (the work never approached an hour of a machine's
cores, SETUP section 4), $0 of spend.

### Proposal (for the main session; no decision-log entry written here)

One line: *"coupling fails rig 1 alone (S_M, S_LIMIT, S_GROW, S_GAIN from world.py, schedule mode at Fuchs's dose;
closed-form cases and floor pass): K55-a -.009 against [.25, .80], K55-b -.001 inside |.| <= .20, null 0, so its
isolated rung stays none and flight 2's 'validate coupling alone' blocker is resolved as a fail; the K55-a miss is the
mechanism's own form (no transfer into an untaught component, and a negative readout through theta/L); flight 2 can fly
only with coupling accepted as a flag (untested-coupling narrowed to 'tested alone: no near transfer', its spread on
flight 2's proxies reported) or with a transfer form through rig 0 first (the XFER candidate, K55-a .50-.52 integrated),
after a fresh-eyes level 1-4 audit (PROCESS 28); K55-a and K55-b go to the blind-grade worklist and targets.yaml, and the
closed-form cases to checks.py for coupling's C2."* Accepting a flag on flight 2 follows revision 4's precedent (the main
session's file); this agent does not judge whether it needs David.
