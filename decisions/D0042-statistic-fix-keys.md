# D0042 Corrected and new statistic keys beside fourteen statistics that do not compute what their source measured

Recorded 3 Dec 2026. Proposed and tested by an agent for the maintainer, from code reviews and blind derivations of each
source's estimand (written without any model value); adopted on the evidence under the maintainer's rule of 1 Dec
2026. Every corrected key sits beside the old one, which is unchanged, so earlier runs stay comparable. No band, target
or fast target is edited, and no key is scored: each new key waits for a registry entry and its own band review.

**Behind a switch, off by default** (settable as `OVERRIDE=patterns.<NAME>=1`; absent when off):
- `HARNESS_SUFIX`: SU_year_gain_sd_ratio_theta divides raw theta averaged over all eight maths components, four of
  them untaught by day 180, while its source (Atteberry & McEachin) is on a Rasch logit scale over the content the test
  covers. `SU_year_gain_sd_ratio_logit` (year 1, the taught components, on `world.ability`) and
  `SU_y2_gain_sd_ratio_logit` (year 2, fall to spring, all components).
- `HARNESS_SU4R`: SU4_home_r2_theta is an r^2, which hides the sign that von Hippel, Workman & Downey (2018, Table 5)
  report. `SU4_home_r_logit` and `SU4_home_r_escore`, signed.
- `HARNESS_A3`: a sitting before the day's events on a block's first day includes the component taught that day.
  `P13_summer_loss_taught` reads the taught pool only, on its own streams. Moving the other sittings to the taught pool
  is a base change, not a key.
- `HARNESS_Z3CV`: Z3_increase compares an in-sample multiple correlation with a simple one, so it is at least 0 by
  construction and its sign test cannot fail. `Z3_increase_cv` is the out-of-sample difference (10 folds, own
  stream), as Feng, Heffernan & Koedinger (2009) also report models on held-out years.
- `HARNESS_P10FIX`: P10_spurt is positive for any learner still improving, and P10_var_ratio includes binomial noise
  that grows when a day has fewer attempts. `P10_jump` (equally spaced windows, 0 under linear growth) and
  `P10_excess_var_ratio` (variance net of its binomial part).

**Always on (report-only keys, no draw):**
- `M4N_isolates`: the source's isolate (van Rijsewijk et al. 2018) names no helper and is named by nobody, in a
  nomination network; M4_isolates counts a single help event as a tie. `M4_peer_help` is 0 where no peer help exists
  (an isolate share of 1 by construction).
- `M1_prevail_right`, `M1_prevail_wrong`, `M1_prevail_ratio`, `M1_p0`, `M1_coconstruct`: M1_asymmetry (wr / rw) mixes
  persuasion with item difficulty and co-construction; the source's quantity is the prevail ratio in mixed pairs.
- `M1_neither_q2`: Smith et al. (2009) report the share right on the isomorphic question in groups where nobody was
  right on the first; they had no comparison classes, which M1_neither_gain subtracts.
- `V8_value_r_cross_y2`: no key computed the cross-domain correlation of value that Goetz et al. (2007) measure.
- `PS4_share_deteriorated`, `PS4_share_same`, `PS4_share_improved`: the shares Diener & Dweck (1978, Table 2) report.
- `H1_bottom_eng`, `H1_top_eng`: Wood & Wood (1999) counted help after an engaged error; gamed, harvested and protest
  attempts and rapid guesses leave the denominator.
- `G2_share_time` (issue #374): gaming as a share of time, the unit of Baker, Corbett, Koedinger & Wagner (2004).
- `C4G_bottom`, `C4G_middle`, `C4G_top`: the guessed share of wrong multiple-choice trap answers per third, a route
  check reported beside C4S and never scored.
- SM_slope gets no key: its docstring now says it is 0 in expectation at STAMINA 0 and negative for every STAMINA > 0,
  so it constrains the product STAMINA x ZETA, a readout of two constants rather than a test of a mechanism.

**Test.** `checks/test_statistic_fix_keys.py`, 36 of 36: each corrected key against a closed form or constructed data
(the logit ratio against SD(gain) / SD(level); the signed r recovers a planted sign; one help event is no nomination;
Z3_increase_cv is below 0 in null worlds and near the population increase in an informative one; P10_jump is 0 under
linear growth and the step size under a step; P10_excess_var_ratio is 1 when only the attempt counts change; G2_share_time
equals the share of 20-second windows coded gaming; the M1 identities rw = prevail_wrong and wr = prevail_right + 2 x
co-constructed on spied tallies). With all five switches on, none of the existing statistics of the fast world moves.

**Checks.** Fast tier, reference regenerated: 18 statistics added (the always-on keys above), none changed or removed;
RULE, BASE, IDENTITY (440 of 440 exact), PLANTS, TARGETS 43 of 43 pass. Reference SHA-256
2b5959af96f5ceec927daba066ebf3b5d0c55f7b59f877b1b9e97174dd647dae. The release base is unchanged.
