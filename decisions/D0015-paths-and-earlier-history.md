# D0015 Paths outside the model folder come from one module; references to the earlier history are named

Recorded 23 Nov 2026, under the move's instruction that code behaviour must not change.

**Decision.** The scripts copied from the programme's working repository counted parent folders to reach the
repository root (from the model folder, two levels up, because the model sat two folders deeper there), and named the
model folder by its path there. Here every such expression goes through `model/layout.py`, the one place the layout is
written down:

- `layout.repo(<model folder>)` is the repository root above a model folder. It is a pure function of the path it is
  given, so a copy of the model in a scratch tree (the clone lab's `head/` and `edit/` trees) resolves to that tree's
  root, as the parent-counting did.
- `layout.MODEL_REL` (`"model"`) is the model folder relative to the root, for git paths and tree copies.
- `layout.MODEL` and `layout.REPO` stand where a script had this checkout's absolute path.
- `layout.scratch(name)` stands where a script had a session's scratch directory: `name` under
  `shared/paths.scratch_root()` (`LDA_SCRATCH_DIR`, else `external/`).
- `layout.history(what)` stands where a script named a commit or branch of the history it was first run in (a frozen
  commit it asserts, a branch it reads with `git show`). That history is not here, so the value names what it stood
  for and is no valid ref: git refuses it by name at the step that needs it, and every other step runs as it did.
- `layout.elsewhere(what)` stops with a clear message at a step that runs another study's code, which is not here.

A script that runs from a subfolder of `model/` imports `layout` with one line that puts the model folder on the
import path and takes it off again.

**Decision ids in code.** Where a decision id from the earlier log was part of an identifier, a result key, a file name
or a run label, it is replaced by what it stood for: the settings of the worked-example load rule as `BASE_D0011` (with
`_OFF`, `_SET`), the clock and sleep form as `BASE_D0012`; the model-flag rows' study as `model_flags` (its output
folder already `model-flags`); the row-222 study as `row222`; and the rest by their meaning (`ORDERINGS_GATED`,
`THRESHOLDS_GATED` for the gated harm rule's orderings and thresholds; `a2v_adopted`; `pre_role_rule`;
`P_I2_prior_weighted`). A value that only named a decision in printed output became the decision's subject in words.
The full list is the move's rename table, applied the same way to the code and to the check that compares it with its
source (`checks/EQUIVALENCE.md`, section 6).

**Corpora this repository does not register.** `shared/paths.data_path()` for a corpus with no entry in
`data/data-sources.json` now stops with a message saying the corpus is not registered here because its terms do not
allow its data or aggregates to be published, and which variable to set to a copy held under those terms (it raised a
bare `KeyError` before). Scripts that read such a corpus through `os.environ[...]` raise as they did, naming the
variable.

**Why.** A change of layout should be a change to one file, not a hunt through two hundred scripts; and a reference to
a history that is not here should say so where it is used, not fail somewhere else with a missing commit.
