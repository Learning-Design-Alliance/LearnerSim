# rival_spacing_p8.py, Amendment 2 (post-freeze): practice-matched pair (status page)

The amendment's text is the docstring of `rival_spacing_p8_amend2.py` (the primary record); this page is its status.
Written 12 Nov 2026 (Denver) for by an agent with no part in the frozen test or Amendment 1 (post-freeze).

**Status: REGISTERED AND RUN (12 Nov 2026, Denver); scored once.** Confirmation review of the two round-2 fixes: CONFIRMED (reviews/2026-11-12-confirm-p8-amendment2-fixes.md, google/gemini-4-argon). Registration: out/spacing-p8/ADOPTION.json and registration-amend2.json (hashes); seeds 118-147 reserved in holdout.yaml; selftest PASS at the registration commit. Nothing ran on seeds 118-147 before registration; no model value of P8_pre_post was read.

| step | result | file |
|---|---|---|
| prior, committed alone | | out/ledger/prior-p8-amend2.json |
| STEP 1 diagnosis (spent seeds 0-9) | the mastery-policy assignment carries the whole gap: share 1.03 [1.02, 1.04]; optional practice -.001 [-.008, .006]; full gets the +2 on .660 of learner-days, space_off .574 | amendment2-diagnosis.json |
| yoke, no world.py edit | 11 of 11 identity checks (observer; self-yoke bit-identical; cross-yoke assignment identical per day, domain and learner) | amend2/identity.json |
| practice check (a), direct loop, seeds 0-9 | PASSES: year-2 maths attempts +0.03% (seed range -0.11% to +0.11%; unyoked -4.6%); quitting 0 vs 0 | amend2/practice-check.json |
| practice check (b), patterns.main, seeds 0-4 | PASSES every seed (-0.08% to +0.15%) | amend2/mfloor.json |
| matched floor F4m | failed rule (e) at 10 seeds (LOWERS .53 at -2 sd_t); passes at 20 by the pre-stated route (more seeds: counted seeds plus pool 138-147) | amend2/mfloor-attempt1.json, mfloor.json |
| pairing diagnostic | the matched pair's weak seed pairing (paired SD .0083 vs the frozen .0033) comes from quitting off (unyoked .0099), not the yoke (.0050) | amend2/mfloor-pairing-diagnostic.json |
| review, round 1 (gpt-6-sol) | 2 blocking (overclaiming labels; "equal-dose" headline), fixed | reviews/2026-11-12-adversary-p8-amendment2*.md |
| re-review | round-1 items resolved; 2 new blocking (a combined string; the floor's blinding sentence), fixed in text, not re-reviewed | as above |
| full selftest at main | PASS (frozen selftest, frozen pipeline, amendment strings and identity) | |
| confirmation review of the round-2 fixes (gemini-4-argon) | CONFIRMED: both resolved, no change to what a pass means, no new blocking item | reviews/2026-11-12-confirm-p8-amendment2-fixes.md |
| registration | ADOPTION.json, registration-amend2.json; 118-147 reserved; selftest PASS at the registration commit | out/spacing-p8/ |

Why not registered: the re-review's two new blocking items were fixed without a further review, and the programme does
not register over that. Why not run even if registered: on one local core the frozen refit (114-126 runs at
about 7 min) exceeds its own 9 h hard stop, and the counted run (up to 100 runs) its 7 h stop; the matched arms add up
to 100 runs. The run needs a rented machine (frozen section 11's standing approval) or a recorded extension by David.

## Result of the counted run (scored once, on the rented machine, 12 Nov 2026)

One DigitalOcean s-8vcpu-32gb-amd pool worker (the account's largest CPU size is 8 vCPU), `rival_spacing_p8_amend2.py run 8` at
registration in an earlier commit (hashes in registration-amend2.json; every hash check at every phase matched). Self-check against
out/reference-n500-seed0.json: 0 of 343 statistics differ. Wall time: refit 2.77 h (stop 9 h), frozen counted 1.33 h (stop 7 h),
matched 1.87 h (stop 6 h). No failed job, no seed replacement. Outputs: RESULT.json (frozen), RESULT-amend2.json, refit.json,
hashcheck-*.json; raw run files on branch a working branch only.

**Combined (amended): P8 DOES NOT SUPPORT SPACING OVER RIVAL A (frozen conditions not met).**

| reading | result |
|---|---|
| Q1 (full, seeds 118-127) | REPRODUCED (I 2.95, against the cut 3): mean .9005 (between-seed SD .0052) against the band centre .87, outside the printed interval .85-.89 |
| Q2 frozen pair (space_off - full, 10 seeds) | LOWERS BUT STAYS IN BAND: -.0283, 99% paired CI [-.0377, -.0188]; space_off mean .8723 (I 0.21) |
| Q2s | NOT ASSESSED (Q2 not NECESSARY); I no_growth_coupling 1.89, no_attribution 1.67 |
| Q3 rival A (forgetting only) | RIVAL A REPRODUCES P8 (2 of 2 GO points inside the cut; edge-fitted on KC_HALF): Ad22 .8663 (I 0.35), Ad10 .8660 (I 0.36) |
| Q3 rival B | GO NOT FOUND (screen coverage failed; report-only) |
| Q2-matched (space_off_q0y - full_q0, 20 seeds) | MATCHED: SPACING OFF LOWERS P8: -.0334, 99% paired CI [-.0392, -.0277] |
| size reading | MATCHED EFFECT AT LEAST HALF THE ORIGINAL (point estimate): ratio 1.18; 99% CI of matched minus half the original, 10 shared seeds, [-.0330, -.0089] (report-only) |
| Q3-matched | MATCHED RIVAL A DIFFERS FROM FULL (all 2 GO points): Ad22 [-.0397, -.0310], Ad10 [-.0396, -.0288] (99% paired) |
| practice check (c) | PASSES on all 60 comparisons (3 yoked arms x 20 seeds): year-2 maths volume -0.08% to +0.13%; quitting 0 vs 0; per-learner r >= .983; other domains -0.09% to +0.20% (report-only) |

Plain reading. The spacing lesion lowers P8 by about .03 whether or not assignment is yoked and quitting is off (the matched
effect is, if anything, larger), so practice dose does not carry it. But the frozen test fails on its own terms: the full model
sits at the edge of the cut (I 2.95, mean .90 against .87), spacing off moves it toward the target rather than out of the band,
and the forgetting-only rival reproduces P8 at least as well as the full model. Q3-matched's "DIFFERS" is a two-sided paired
difference and here it differs in the direction of the target (rival A lower, nearer .87); it is not evidence for spacing over
rival A, and the combined reading does not use it as such, because the frozen conditions already fail. Known limit beside it
: SP_FAIL's form, through which this memory rule runs, is contradicted by the literature.
