# formal/bridge/: the memory kernels, written once, proved over ℝ, run as Lean and as Python

A trial of keeping the simulator's code and its proofs in step, on one module: the closed-form memory updates that
`formal/supports/LearnerSimSpec/Memory.lean` specifies. The aim is that a change to a line of the running code cannot
land without its proof and a second, independent execution of it agreeing.

## The pieces

| file | what it is |
|---|---|
| `memory_spec.py` | each kernel once, as an expression tree that keeps the written order of operations, with its contracts (pre/postconditions on the doubles) and the Memory.lean theorems it carries |
| `generate.py` | prints each tree as Python (`model/memory_kernels.py`), as executable Lean (`formal/LearnerSimBridge/MemoryKernels.lean`, `Main.lean`), and as Memory.lean's ℝ text; `--check` fails when a committed file differs from its printed text or a kernel's ℝ text is not in Memory.lean |
| `model/memory_kernels.py` | the kernels `model/world.py` calls: pure, typed, no world, no I/O, no draws |
| `formal/LearnerSimBridge/` | the same kernels over `Float`, and `memory-bridge`, which runs them on inputs given as IEEE bit patterns (core Lean, no Mathlib; builds in seconds) |
| `checks/test_memory_kernels.py` | the text check; each kernel's contracts on Hypothesis draws, as doubles; the proved relations between calls (`ret_antitone`, `factor_mul`, `setRet_fall_eq`); the glue (`world.py`'s decay, M1 event, `_g9_add` and spacing compose the kernels as Memory.lean does, bit for bit, on a built world); the bridge (Lean against Python, bit for bit, or within `exp`'s ulp carried through the formula) |
| `tools/proof_obligations.py` | the pre-commit check (`.githooks/pre-commit`): a staged change to a kernel or a specified world.py function names its proofs and bridge test, and the commit is refused unless the text check, the drift guard, the Lean build and the kernel tests (bridge included) pass; the ℝ proofs build in CI's `formal` job, which now runs on changes to `model/world.py` and `model/memory_kernels.py` |
| `tools/mutation_memory.py` | the mutation score of the module's checks, and its ratchet (`checks/mutation-memory.json`) |

    python3 formal/bridge/generate.py           # after editing memory_spec.py
    python3 formal/bridge/generate.py --check
    python3 checks/test_memory_kernels.py       # the bridge needs Lean (elan; formal/lean-toolchain)
    python3 tools/proof_obligations.py --list
    python3 tools/mutation_memory.py --check    # a minute when checks/mutation-memory.json holds the rows for this code
                                                # and these checks; otherwise about 45 minutes (each process capped at 2 GB)

## Why a tree of our own and not SymPy

SymPy puts an expression in canonical order: `1 + t/h` becomes `t/h + 1`, `a - b` becomes `a + (-1) b`, a quotient a
product with a power. The printed code then rounds differently from the code it replaces, and the point of the
refactor was that it computes the same doubles. The tree here is small, keeps the order it is written in, and prints
three ways. The refactor of `world.py` onto the kernels was checked byte-identical: hashes of every state array after
each of 70 school days and after a 400.5-day jump, seeds 0 and 1, equal to `dev` before the change.

## Float bounds

The proofs are over ℝ. On doubles some of their statements are exact, some hold within a stated number of ulps, and
some fail; each contract says which, with no tolerance like `1e-9`:

- exact on doubles: `ret ≤ 1`; a fall of ret never raises theta and never takes it below `min(theta, theta0)`; the
  decay factor lies in (0, 1]; the floors; a positive gain never lowers G; a success never lowers the stability; the
  spacing multiplier is at least 1 on a success;
- within 1 ulp: a rise of ret takes theta at most to `max(theta, L)`;
- conditional: the decay step `floor + (x - floor) f` never rises above x when `floor ≥ x / 2` (then `x - floor` is
  exact, Sterbenz); otherwise it can land above x by up to 2 ulps of `|x| + |floor|`
  (`toward(-3, 1e-12, 1) = 1.00009e-12`), so `decayTo_θ_le` holds on doubles only with that bound;
- ret's positivity (`ret_pos`) fails on doubles past `gap / S ≈ 708`, where `exp` goes subnormal and then 0; the
  contract states it so.

The bridge compares the Lean `Float` kernels with the Python on 400 draws per kernel. All arithmetic kernels agree bit
for bit; `ret` differs from numpy's vector `exp` by one ulp on about 3% of draws (Lean calls the C library's `exp`).
In `new_s` that ulp is in `Rt`, and `1 - Rt` cancels when an event falls on the day of the last one, so its bound is the
ulp carried through the formula's sensitivity to `Rt` (`BRIDGE_BOUND`; 5 ulps at most on the draws). Half the draws of
a kernel taking `cal` and `tev` put them within two days of each other: uniform draws never did, and the mutation score
showed a planted fault there going uncaught.

## Mutation score

One planted fault per mutant (an operator, comparison, `min`/`max`, branch or constant changed) on each line the
release base reaches, scored by whether any check fails. Before (dev, the spec property tests on `world.py`'s memory
functions): 83 of 164 caught, 0.506. After (the kernels and the glue, all checks): 121 of 148, 0.818. The survivors are
listed in `checks/mutation-memory.json`: 26 of the 27 are in `world.py` around the kernels (branch conditions, masks,
the `eps` constants), one is a boundary in `set_ret_theta`; which are equivalent mutants and which are gaps in the
checks has not yet been read one by one.

## What this does not do

- It does not prove anything about doubles: Lean has no lemmas about `Float`, so the `Float` kernels are executed,
  not proved. The proofs stay over ℝ and the bridge carries them to the doubles only on the inputs it draws.
- The ℝ text check ties a kernel's tree to the body of a proved definition, not to the theorem's strength: a kernel
  edit must change Memory.lean too, and then the proofs must rebuild, which CI does; whether the theorems still say
  enough is the mutation score's question.
- Only the memory module is covered. Practice, observation, E3 and the claim reader keep the earlier arrangement
  (hand-written Lean, drift guard, property tests).
