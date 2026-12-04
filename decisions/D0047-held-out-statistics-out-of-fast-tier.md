# D0047 Held-out statistics out of the fast tier

Recorded 4 Dec 2026. Proposed by an agent for the maintainer; it takes effect when the maintainer's pull request merges.

**Why.** The programme holds a set of statistics out of every fitting decision and scores them only at its held-out
stage (stage 5). The fast tier stored their single-seed values and bands in its public reference, gated 21 of them on
every push, and printed their values and bands in public CI logs on failure. A gate on every push also selects each
change to keep those statistics in band, which tunes the model to the held-out set by itself.

**What changes.**
- `checks/sealed-keys.json` lists the held-out set in plaintext: 97 names and three name prefixes (families), exported
  from the programme's sealed set. Four statistics that left the set on 4 Dec are not in it. Names are not secret:
  anyone can list what `model/patterns.py` computes; what is withheld is each held-out statistic's value, and its band
  outside the band registry. `checks/sealed_keys.py` reads it.
- The fast tier's reference (`checks/reference/release-base-n500-seed0.json`) loses 101 entries (53 statistics and
  48 stored band records of held-out keys), and `checks/fast-targets-sd.json` and `checks/fast-targets.yaml` lose 21
  held-out statistics each (`tools/seal_reference.py`, which printed counts only). `checks/fast-targets.yaml` keeps
  21 fast targets.
- `checks/fast_tier.py`: IDENTITY compares the run with held-out entries dropped (the reference's own redaction);
  RULE and TARGETS skip any held-out fast target and print how many they skipped; `--update-reference` and
  `--measure-sd` write none; a plant on a held-out statistic prints its verdict alone.
- The one plant (`occasion-noise`, OCC_SD planted high) read a held-out statistic. It now reads `SIG_retest_r`, a
  fitting statistic moved by the same mechanism (two maths sittings on different days share no occasion draw): 0.94
  at base, 0.80 under the plant, floor 0.05.
- `tools/check_sealed_values.py`, in CI with both self-tests: any new held-out name within 80 characters of a number,
  and any held-out key holding a number in JSON or YAML, fails, against the 4,048 (path, name) rows of hits that
  predate it (`checks/sealed-baseline.json`, shrink only). It prints the path, the lines and the name, never a value.

**Rival, not adopted: commitments.** Each removed value could have been kept as a salted scrypt commitment, so that
IDENTITY still checked it without anyone reading it. Not adopted: the values are already in this repository's public
history, so a commitment protects nothing the history has not already lost; stage 5 computes every held-out statistic
fresh and never reads the reference; and commitments add a dependency on a key-derivation setting, a cross-CPU
tolerance rule and code to maintain.

**What does not change.** The release base, every statistic and every band. The band registry (`model/targets*.yaml`,
`model/target-ages*.json`) keeps the held-out statistics' bands: it has always been public, the model reads it, and its
hits are in the baseline. Earlier reviews, pre-registrations and model outputs that name held-out statistics beside
numbers stay, also in the baseline. The removed values stay in git history and are treated as exposed.

**Checks.** See the pull request: the fast tier, both self-tests, the new check, and the band review
(`model/reviews/2026-12-04-band-review-held-out-fast-targets.md`).
