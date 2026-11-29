# Blind review: value-family instrument reliabilities, and a target for V8E_value_to_ach (2026-11-04)

**Read:** `targets.py` (`V8F_CALIB`); `patterns.py` `v8e_stats`, `v8e6_stats`, `v8e2_stats`; `out/audit/target-ages.md`
only; K25 and its addendum, K5 3.1, K35, K39 4.4; reviews of r(SC, pre) (11-01) and r(value, pre) (11-03). **Not
opened:** the rest of `out/`, `traces/`, STATUS, QUEUE, PREREGISTRATION, RESULT files, a private research file of the programme, child-composition.
No simulator value was seen. Crossref (title and first author): 10.1037/0022-0663.97.2.184, 10.1111/cdev.12458,
10.1111/bjep.12028, 10.1080/00313831.2014.904419, 10.1111/bjep.12143. "(derived)" = my arithmetic.

## Part A: what each band's instruments are

| Band | Source(s) | Value / SC instrument | Achievement instrument | Scale |
|---|---|---|---|---|
| V8E_r_value_pre (.12, .30) | Garon-Carrier 2016 (SECONDARY via K25, FULL there) | 3-item ESMS; α not reported for the sample; quoted .75–.81 (Guay 2010) | NKT α .79 (G1); CAT .76 (G2), .81 (G4) | observed r |
| | Lepper, Corpus & Iyengar 2005 (**FULL**, Reed copy) | 17-item intrinsic scale, **α .90**, 6-week retest r .74; school-general, not maths | California Achievement Test (CAT5), next academic period; **reliability not reported** | observed r |
| | TIMSS 2019 G4 (**FULL**, Methods ch. 16 App. 16A, pp. 16.92–16.95) | Students Like Learning Mathematics, 9 items; α .63–.95 by country, median **.92** (derived, 58 countries) | plausible values (population model; near latent for achievement) | observed scale vs PV |
| V8E2_r_sc_pre (.27, .44) | TIMSS 2011/2015 G4; Putwain 2019 (per 11-01 review) | TIMSS 2011 median α .84; Putwain SDQ α .85 | TIMSS PV; KS2 α .96–.97 | observed (Putwain latent .37 converted) |
| V8E_ach_to_value (.09, .14), _ab | Garon-Carrier Fig. 2; Vu 2024 (ABS) | latent, 3 indicators | latent subscales, ability-controlled (Block Design, no reliability) | **latent** standardised path |
| V8E4_PF2_value_direct (−.10, .06) | Putwain 2019, Penk & Richter 2017, Guo 2016 (via K35) | attainment/importance value; α not read here | KS2; German Grade 9 tests | latent β |

V8E_r_value_beta, V8F_EY4, V8E6_VS6 and V8E_stab_value relate value to self-concept or to itself, not to achievement.

**Corrections found.**
1. **Lepper's test r rests on n 136, not 797** ("Standardized test data were available for only a subset of students in
   the first school district (n = 136)", Procedure). Table 2: CAT5 overall **.27**, math **.28**, reading .21. The 11-03
   review's interval [.20, .33] used N 797. (derived) Fisher 95% for .28 at n 136: **[.12, .43]**. The point still
   sits inside (.12, .30); the precision was overstated.
2. **TIMSS 2019 G4 prints Pearson r directly** (p. 16.95): liking with maths achievement, international median
   **.21** (England .22, US .19; range .09–.41). It replaces K25's derived η .19–.24 and agrees with it. Same appendix:
   Confident in Mathematics r median **.42** (England .45, US .46), α median .86 (derived).
3. Harness vs sources: `V8E_ach_to_value` uses latent value on both waves against an **observed** pre-test, so it is
   mixed-scale. Its source is fully latent. The `_ab` variant adds the ability control at α .85.
4. TIMSS achievement reliability: the 2019 ch. 10 reports scoring agreement only. TIMSS 2015 G4 maths booklet α median
   is **.83** (Exhibit 11.7, FULL). TIMSS r uses PVs, so it is closer to latent on the achievement side.

## Part B: V8E_value_to_ach (value → later maths, given prior maths)

| Source | Age | Path | Read |
|---|---|---|---|
| Garon-Carrier 2016 | G1→2, G2→4 (7–10) | **−.01, .02**, ns; latent; achievement ability-controlled | SECONDARY (K25 addendum FULL) |
| Viljaranta et al. 2014 | G1–7, n 216 | interest → performance ns ("In no case did ... interest predict ... academic performance"); teacher ratings, then grades | FULL (accepted ms) |
| Pinxten et al. 2014 | G3–7, n 4,724 | abstract reports no enjoyment → achievement effect | ABS |
| Weidinger et al. 2017 | G2–4, n 542 | grades ↔ intrinsic motivation "small at best" | ABS |
| Arens & Niepel 2023 | G5–7 | no value → achievement path | ABS (K39) |
| Vu 2024 meta | pooled | values/interest → achievement ns | ABS (K25) |

**Age trend:** none reported; null from Grade 1 to Grade 7 in every source.

**Band: (−.06, .07)**, standardised, sign null. Derivation: rule (b) on Garon-Carrier's two points, [min − .05,
max + .05]. Every other source is direction-only and agrees. **Match PART:** the source is latent and ability-controlled;
the harness regresses an observed post on an observed pre and latent value. (derived, illustrative: latent stability
.8, r(value, true maths) .25, pre reliability .85) error in the pre-test alone adds about **+.03**. So read the upper
half as expected, and read a value above .07 as value driving learning, which no source shows. One sized study:
counted-eligible only if registered as a null-band row, as PF2 is.
