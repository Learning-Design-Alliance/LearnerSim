## v7t: domain-specific aptitude (draft, before any v7t run)

**Problem.** Of the patterns no single removal moves, P2 is the cleanest case for one structural fix.
- At the end of year 2, maths and verbal test scores correlate .83 (band .55–.80; Möller et al. 2009
  give .67). Their self-concepts correlate −.11 (band −.05 to .25; Möller et al. .10).
- Each learner's ceiling on each component (`k_tilde`) is exp(0.25 b + 0.15 h + 0.2 ε_component). b is
  capacity and h is home; ε is independent for each component. So about 70% of the variance in
  log-ceilings is general, and none of it is shared within a domain beyond what b and h give. Mutualism
  coupling then spreads growth across domains.
- Self-concept is formed by comparison with classmates within each domain. It also has an internal
  comparison across domains (Marsh's internal/external frame), which pushes maths and verbal
  self-concepts apart more strongly the more correlated their achievement is.

**Change.** A domain aptitude a_{i,d} ~ N(0, 1), drawn once for each learner and domain, independent of
b, h and value, enters the ceiling: exp(0.25 b + 0.15 h + A_DOM · a_{i,dom(k)} + 0.2 ε). Nothing else
changes.

**Calibration (fitted, not tested).**
- A_DOM is chosen from {0, 0.1, 0.2, 0.3, 0.4} on seed 0, as the value whose maths–verbal achievement
  correlation at the end of year 2 is nearest .67.
- From then on, P2's achievement half is a calibration target, and P2 is no longer counted as a pattern.

**Tests, on seeds 0–4 with the chosen A_DOM.**
- **P2-SC:** r(maths self-concept, verbal self-concept) at the end of year 2 lies in −.05 to .25
  (Möller et al. 2009: .10).
- **No-harm:** none of the 19 carried patterns may fall below 4 of 5 seeds. Each that does is reported
  as a cost of the change.
- **Reported, not counted:**
  - total passes over the 58 counted patterns, against the base's 116;
  - the I/E paths: the regression of each self-concept on both achievements (Möller et al. 2009:
    same-domain about .6, cross-domain about −.2).

Verdict `V7T: P2-SC pass/fail; no-harm n of 19`.
