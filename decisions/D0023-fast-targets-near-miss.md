# D0023 The fast tier's TARGETS check reads each miss against seed noise

Recorded 24 Nov 2026. Decided by the maintainer (David), who approved the change on 24 Nov 2026 in plain words:
"Yes update the fast check". A change to a check: the release base, the bands and the list of fast targets do not
change.

**Why.** The fast tier reads its 41 fast targets on one seed of a 500-learner world. Three times on 24 Nov a target
fell outside its band by a hair (`P8_pre_post` [sealed] against an upper edge of [sealed]; `AT5_d` [sealed] against a lower edge
of -.02), and each time it could not be told whether the change had moved the statistic or the seed had. One seed
cannot answer that, so the check needs the size of the seed noise beside each target.

**Decision.**

- Each fast target's seed-to-seed SD is measured at the fast tier's own size and settings (500 learners, the release
  base, the same run settings), over 16 spent development seeds (0-16 without 12), and stored in
  `checks/fast-targets-sd.json` with the base digest it was measured on and the command that regenerates it
  (`python3 checks/fast_tier.py --measure-sd`). Sixteen because an SD from n seeds has a relative standard error of
  about 1/sqrt(2(n-1)): 18% at 16, against 27% at 8, and a seed costs a few minutes.
- A target outside its band by **more than 2 seed SDs fails**, as before.
- A target outside its band by **2 seed SDs or less is a near miss**. The check prints
  `NEAR MISS: <key> <value> against <band>, <z> seed SDs: confirm at full size before this base is adopted`, and on
  CI also a warning annotation; the fast tier still passes.
- **A near miss on a base that is to be adopted must be confirmed** in band, or out of it, by a full-size reading
  (1500 learners) over several spent seeds before the base is adopted, and that reading is recorded in the change's
  decision record.
- A target with no usable SD (none stored, fewer than six finite values, or zero) fails on any miss. If the reference
  is regenerated on a new base without remeasuring the SDs (the digests differ), every miss fails until they are
  remeasured; so a base change remeasures them in the same commit.
- Before reading any run, the check tests its own rule on the reference (`RULE`): for every fast target and every
  finite band edge, a value 5 SDs outside fails, 2.5 SDs outside fails, 1 SD outside is a near miss, a value just
  outside on a target without an SD fails, a missing value fails, and the reference's own in-band value passes (366
  cases). `python3 checks/fast_tier.py --self-test` runs it alone; CI runs it inside the fast tier.

BASE, IDENTITY and PLANTS are unchanged. No band, target or plant is removed or widened.

**What the SDs showed.** On the release base (digest 86d19a688bb91113) the seed SDs are large beside some bands. Over
the 16 seeds, `AT5_d` (band [[sealed], [sealed]]) has mean [sealed] and SD [sealed] and lies outside its band on 6 of 16 seeds;
`P8_pre_post` (band [[sealed], [sealed]]) has SD [sealed] and is outside on 3 of 16; `C4S_bottom` 3 of 16; 11 other targets on one
or two seeds. Seed 0, the check's own seed, happens to pass all 41. So a hair's miss on these targets is expected from
the seed alone, and for `AT5_d` in particular the fast tier now fails only a value below about [sealed]: on that target
the fast world can say little, and the full-size reading is what decides.

**Checks.** On the release base the fast tier passes with no near miss (RULE 366 of 366, IDENTITY 376 of 376 exact,
PLANTS, TARGETS 41 of 41). With the rule deliberately broken (a 3-SD threshold; no near misses; everything passing)
the self-test reports 71, 71 and 325 wrong cases.
