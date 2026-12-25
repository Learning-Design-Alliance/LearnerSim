# Amendment 1 to `fixed-reference`: a full-size stage (before any full-size run with the switch on)

Written 2026-12-25, after part A and the fast-world part B were read (README.md) and before any run of `KNOWN_REF 3` at
1,500 learners through the targets. The plan had no full-size stage; D0023 gives full size the last word on a band.

- **Seen already:** the fast world's result (three targets leave: `P6_support`, `C4S_bottom`, `M1_switch_rw`) and the
  full-size base runs, which the code-corrections and known-reference studies have read. So the calls below are not blind to
  the fast world. The rules are not chosen here: they are the known-reference study's stage 2 as it stands.
- **Runs:** `KNOWN_REF=3`, 1,500 learners, the fast tier's settings, seeds 20 to 27. BASE for these seeds is copied from
  the known-reference study's cache (the same 67 targets). Run check: BASE is run again here on seed 20 and every target must
  equal the copy exactly; if one differs, every BASE run is done here and the copies are dropped.
- **Reading:** `code-corrections/study.py` `judge` with at least 5 seeds, the lost-target rule and `targets_verdict` of
  `known-reference/run.py`. All 8 seeds, read once. Fewer than 8: read nothing.
- **Verdicts:** the same strings as part B, prefixed `FULL SIZE`. Where full size and the fast world differ on whether a
  target leaves, full size stands (D0023).
- **Calls:** `P6_support` leaves (.95); `C4S_bottom` leaves (.7); `M1_switch_rw` leaves (.5); at least one other leaves (.4).

Code: `full_size.py`. Output: `out/full-size.json`.
