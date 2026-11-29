# Coupling trace: why value and effort track attainment (QUEUE 4c-m step 2; exploration, seed 0, N = 500)

`coupling_trace.py` monkeypatches world.py, runs `patterns.main()`; base reproduces stored `wt500-base` seed 0. Pre = maths
test; level = mean θ of its pool; noisy = reliability .85; within = class-demeaned. The prereg's .811/.654 are the **end of year 1** (day 180, before the summer decay); after it: .792/.645.

## Causal chain (world.py line refs)
1. Start: beta = .3 general + .5 domain noise (685), `value = beta.copy()` (687), pi a fixed trait (657), goal traits
   (745). None depends on θ (|r| ≤ .09 at day 0). Effort is .14, mostly class incentive (h-sorted classes).
2. Attainment → beta (1540–1580): weekly practice accuracy → class z → `beta += RHO_SELF(own − beta) − KAPPA_SELF(other −
   own) + KAPPA_NEAR(nb − own)`. Fixed point 2·own − 1.5·other + .5·nb; 10-week memory, so 98% of the start is gone by
   week 36. No residual: SC_V7W's stable residual (387, 1576) is off.
3. beta → value (1581): `value += RHO_VALUE(beta − value)`, .05/week. This is value's **only** steady input; the day-0 draw
   keeps 16% weight by y2. Second attainment feed: EXT_VAL (1768), −.01 per externally attributed failure. It accumulates
   and decays only through the beta pull.
4. value → behaviour: effort = .5 value + .4 pi + incentive + state + engage + goals + IDC·ident·(1 − acc) − helpless +
   noise (1050). Rate = exp(.3 b + .3 mean value …) (988) scales lesson (1001) and practice (1273) gains. τ enters
   practice accuracy (1141) and gain (1273); gaming falls with value (1234). Loop: effort → accuracy → z → beta → value.
5. Test τ = .5 value + .4 pi + incentive (1825) → ZETA·τ (1835), guess floor (1840). Other feeds: GOAL_FAIL (1584), ID_REC·z (1619), attributions (1765).

## Time course (base, r with level): starts at zero, climbs within one term
| | day 0 | wk 5 | wk 9 | wk 17 | end y1 | start y2 | end y2 |
|---|---|---|---|---|---|---|---|
| value | −.02 | .27 | .43 | .62 | .73 | .70 | .69 |
| beta | −.02 | .53 | .65 | .72 | .71 | .69 | .61 |
| SD value / beta | .60/.61 | .61/.75 | .65/.92 | .75/1.10 | 1.08/1.30 | 1.08/1.30 | 1.45/1.53 |

Start of y2, r with pre (cohort / noisy / noisy-within / level): value .79/.74/.74/.70; beta .76/.70/.75/.69; effort
.65/.61/.59/.56; pi .33/.30/.32/.22; MAP .25/.22/.25/.23; PAV −.37/−.34/−.32/−.32; PAP .01; WA −.05. Within ≈ cohort.
Order: value ≥ beta > effort, against K25's self-concept > effort ≈ value. Value is 2.5–4× its band, beta 1.5×.
Value's day-0 → y2 stability .39 is in K25's .3–.4 only because attainment replaces the start. **Effort's r(pre) .645 by term** (cov with pre ÷ SDs): value .36, pi .11, ident·(1 − acc) .06, incentive .05, helpless
.05, goals .02, rest ≈ 0. Without value's term, effort is .39 (.37 noisy), just above K25's .25–.35.

## Measurement share (test τ at its mean, same draws)
Value r(pre) .792 → .748; effort .645 → .593; r(pre, flat pre) .98. In base, the coupling is value tracking level, not
the test. Effort's r(pre) > r(level) is .05 test term; the rest is θ-mean being a coarser index (r(flat pre, level) .89).
The share grows once the dynamics are fixed: in trait+noloop+noext, value r(pre) .25 → .11 flat, so half of what is left
is the test. Whole-run testflat: P8b .325 → .267, P2_achievement .76 → .85, G1R/G4 unchanged.

## Reverse path (value → learning) is small
Base y2: partial r(value, attempts | pre) .08, θ gain β .10 (observed-gain β .50 reads value tracking y2 success). The pure reverse arm (rho0+noext: value frozen at its day-0 draw but still feeding
effort, rate and test) gives r(value, level) .11 and r(value, pre) .23 (.16 flat) after a year. That is near K25's ≈ 0–.10.

## One-at-a-time arms (start of y2; value r: pre / noisy-within / level)
| arm | value | beta | effort pre/noisy | P8b | P2 ach / sc | G1R map / pav | G4 skip | post |
|---|---|---|---|---|---|---|---|---|
| base | .79/.74/.70 | .76 | .64/.61 | +.32 | .76/−.26 | .27/−.34 | −.38 | .309 |
| rho01 (RHO_VALUE .01) | .68/.64/.61 | .77 | .53/.50 | +.25 | .86/+.14 | .27/−.31 | −.35 | .287 |
| rho0 (no beta pull) | .57/.53/.46 | .78 | .53/.51 | +.11 | .87/+.27 | .27/−.29 | −.35 | .274 |
| noext (EXT_VAL 0) | .73/.69/.66 | .76 | .61/.56 | +.33 | .78/−.22 | .32/−.33 | −.44 | .365 |
| rho0+noext | .23/.21/.11 | .73 | .42/.40 | +.08 | .83/+.27 | .27/−.33 | −.41 | .386 |
| trait (.3 beta + .95 day-0 trait) | .54/.51/.40 | .75 | .53/.50 | +.20 | .79/−.01 | .27/−.32 | −.40 | .327 |
| trait+noloop+noext | .25/.24/.11 | .73 | .38/.36 | +.17 | .82/+.33 | .30/−.31 | −.39 | .384 |
| noloop (no value in effort, rate) | .79/.74/.72 | .77 | .39/.37 | +.13 | .86/+.30 | .31/−.29 | −.42 | .356 |
| nokappa (no I/E comparison) | .87/.81/.81 | .87 | .61/.56 | +.21 | .92/+.91 | .28/−.32 | −.40 | .331 |

Also: norate .77 (P8b +.34); noeff .80 (effort .42); rho0+noloop .47; rho0+noloop+noext .08. The beta pull carries the
coupling; EXT_VAL is a feed that grows when not reset (rho0 .57 vs .23). Cutting value → learning leaves r(value) at .79 but brings effort to .39 and P8b to +.13. G1R and G4 move in no arm (goals have GOAL_FAIL). P2 swings with value's role. Trait arms are too stable (.93–.97).

## Candidate mechanism changes (most direct first)
1. **Value's own inputs at 1581**: a small beta weight (achievement → value ≈ .09–.14: K25 1.2 Garon-Carrier 2016; 5.1
   Vu 2024) + an interest trait with AR drift (stability .3–.4, K25 1.2) + per-learner perceived need support/climate
   (K22 1.1 Bureau 2022 ρ ≈ .45; 3.2 Lam 2015, 89–95% within class; 5.1–5.2 Frenzel 2009, Lazarides 2019) +
   out-of-class interest (K23 3.3 Greene/Kisida 2014 ≈ +.1 SD; 2.1 Durlak 2010). Trait arm .54; .25 with 2 and 3.
2. **EXT_VAL (1768)**: remove it or let it decay; it is an unbounded failure count.
3. **Value's reach into learning** (.5 value in effort 1052; RATE_V 988): trim to K25 motivation → achievement ≈ 0–.05.
   This fixes effort (.39) and P8b, not r(value).
4. **Self-concept** (beta .76 against .35–.50, K25 2.1–2.2): the SC_V7W residual (K14). Value inherits beta.
5. **Effort's other attainment terms** (ident·(1 − acc), helpless, incentive: .16 of .645). 6. **Test τ (1825)**: small
   now, half of what is left after 1–3, moves P2_achievement: a measurement question.
