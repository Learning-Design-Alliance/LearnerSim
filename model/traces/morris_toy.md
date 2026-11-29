# Morris elementary effects: toy check (no simulator runs)

`python3 sensitivity.py selftest --morris`, 2026-11-05, one core. This is a smoke check written and scored by the same
agent, not a detection floor. The screen is `sensitivity.py --morris`: p = 4 levels, Delta = 2/3 of each log box,
tours spread as in Campolongo et al. (2007), and each tour on one seed. It replaces the two-point map **when a constant
screen is next run**. Nothing has been run on the simulator. A dry generation of the job list (in the working copy)
gives 260 constants and 1,044 runs at r = 4.

Toy: f = 4 x1 + 6 x2² + 6 x3 x4 + 2 sin(2 pi x7) on [0, 1]^7, with x5 and x6 inert; 20 tours.

```
input  mu      mu*     sigma   mu*(indep. noise)
x1    +4.000  4.000   0.000   4.076
x2    +5.600  5.600   2.010   5.573
x3    +2.900  2.900   2.936   2.982
x4    +3.000  3.000   2.471   3.162
x5    +0.000  0.000   0.000   0.569
x6    +0.000  0.000   0.000   0.361
x7    -2.598  2.598   0.000   2.594
PASS  x1 linear: mu* = 4 and sigma = 0
PASS  x2 nonlinear: sigma > 0.2 mu*
PASS  x3, x4 interacting: sigma > 0.3 mu*
PASS  x5, x6 inert: mu* = 0
PASS  active inputs all rank above the inert ones
PASS  a per-tour offset (shared seed) cancels exactly
PASS  independent per-run noise (sd .3) does not cancel: inert mu* > 0
```

**Changed after the first run.** The first toy used 2 sin(2 pi x2) as the nonlinear input, and the check
"sigma > 0.5 mu*" failed with sigma = 0. The cause is the grid, not the code. On p = 4 with Delta = 2/3, the only
admissible steps are 0 -> 2/3 and 1/3 -> 1, and a period-1 sine has the same secant on both. So Morris reads it as
linear. The sine moved to x7, where it is reported and not checked. x2 became 6 x2², and its threshold became
sigma > 0.2 mu*. Both were set after the first run, so this is a smoke check only. The blind spot is real for any
statistic that is periodic in a constant on the grid's scale, and a screen with p = 6 or 8 would narrow it.
