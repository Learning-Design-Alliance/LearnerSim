# D0089 G9_GFIX 2 and 3: two rival rules for how a slow loss is split, off

Recorded 24 Dec 2026. Proposed and tested by an agent for the maintainer. No default, output, target, band or reference
changes.

**Why.** A skill has a part that fades within weeks (`g9_G` x `g9_ret`) and a lasting part, the rest. Since D0060
(`G9_GFIX` 1) the slow step multiplies the short-lived store by the same factor as the skill's height above its floor.
Where the short-lived part is larger than that height, this takes more from it than the skill loses, so the lasting part
rises while the learner does nothing. The skill itself never rises. The comment on `G9_GFIX` in `world.py` said that both
parts shrink together, which holds only when the short-lived part is the smaller; it is corrected.

**What changes.** Two values of `G9_GFIX`, neither the default:
- 2 (LOSS): the short-lived part loses its own share or what the skill loses, whichever is smaller. The lasting part cannot rise.
- 3 (PROP): the short-lived part keeps the share of the gain over the starting level that the skill keeps.

The skill takes the same slow step under all three. The next loss of the short-lived part differs, so later values differ.

**Not adopted.** Under the default the lasting part does rise over an idle summer, and under 2 it does not. But neither
rival, nor 2 with the short-lived half-life refitted, comes nearer the published retention ranges overall than the default
does. The default stays. None of those findings observes the lasting part, so they cannot say which split is right.

**What it means for use.** Do not read a change in the lasting part over an idle stretch as learning.

**Limits.** The memory constants were fitted with `G9_GFIX` 1 on; only the short-lived half-life was refitted.

**Test.** `checks/test_g9_split_laws.py`: property tests of all three rules on the simulator's own step (the skill never rises,
2 never lets the lasting part rise, 1 does at a planted state), and six planted faults that each fail. The fast tier is
unchanged at the defaults.
