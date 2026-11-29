# D0004 Settings from studies not yet published

Recorded 23 Nov 2026. Decided by the maintainer (David).

**Decision.** Some settings were measured by studies in this programme that are not yet published. Such a setting is
here as a switch with a neutral name, off by default or set to its value, **without** its explanation: no study
name, no result and no pointer to the study. Where a registry field held that explanation, it reads "Withheld until
the study it comes from is published; the setting stands as set." The explanation is added when the study is
published, by a new record that names the setting.

**Why.** The simulator has to run here before those studies are published, and nothing here may point at an
unpublished result before its release.

**Settings concerned now.** `QUIT_CURVE` and its constants (D0009); `OBS_2PL` and its constants (item discrimination
and guessing; off by default); and the registry fields marked as withheld in `model/constants.yaml`,
`model/mechanisms.yaml`, `model/flight.yaml` and `model/targets*.yaml`.

Amended by D0013: while this repository is private, results and names of unpublished studies may be held here; the
withheld registry fields stay withheld.
