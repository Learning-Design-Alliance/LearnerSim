# Maximin Latin hypercubes in history.py: the old designs reproduce exactly (no simulator runs)

2026-11-05. `history.design` now draws a **maximin** LHD by default: the best of `HM_LHD_K` (1,000) random LHDs by
smallest pairwise distance in the box's unit coordinates, with Morris-Mitchell tie-break, from generator seed
20261031. `HM_DESIGN=random` reproduces the pre-random LHD. A wave whose round-1 design file exists keeps the
kind it was drawn with: a file without a `design` entry is random. Asking for the other kind is refused, so a wave's
fixed design is never redrawn mid-wave. New maximin files record `design: {kind, seed, k, min_dist, pairs_at_min,
median_random_min_dist}`. `refocus` was already greedy maximin and is unchanged.

**Check.** Every existing round-1 design was redrawn with `HM_DESIGN=random` into a scratch `OUT`, from a copy of
its params file, with its own n_fit and n_val, and compared byte for byte:

```
(default)	n_fit=300	n_val=60	d=20	orig 2804309945c46e65096298924dfdc904	redrawn 2804309945c46e65096298924dfdc904	IDENTICAL	jobs 360
identity	n_fit=450	n_val=60	d=29	orig 035b30e9c2c92eb6ffae1bfc7e999901	redrawn 035b30e9c2c92eb6ffae1bfc7e999901	IDENTICAL	jobs 510
pb	n_fit=300	n_val=60	d=20	orig 2804309945c46e65096298924dfdc904	redrawn 2804309945c46e65096298924dfdc904	IDENTICAL	jobs 360
pc	n_fit=300	n_val=60	d=18	orig 9386a8e5de499bec214ed3f40e65e78e	redrawn 9386a8e5de499bec214ed3f40e65e78e	IDENTICAL	jobs 360
pd	n_fit=300	n_val=60	d=18	orig 9aa2f923f761cf487c9ea595a1ecc141	redrawn 9aa2f923f761cf487c9ea595a1ecc141	IDENTICAL	jobs 360
```

All five are **byte-identical**. A fresh maximin draw for pc's params (18 constants, 300 + 60) gives a smallest
distance of .855, against a median of .718 for single random LHDs. Redrawing it reproduces the same bytes
(md5 8dc2563c60d4fa8c63de931b3ea02255). That takes 2.4 s on one core. Study pe has params and no design yet, so it
will be the first maximin wave.
