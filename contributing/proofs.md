# Checking, simplifying and proving the math

Each rule in the model is a short formula in `model/world.py`. Three kinds of help are welcome, from quick to thorough.

**1. Find a mistake.** A formula that can go negative, a chance above 1, two orders of the same steps that disagree. Say
which rule, which inputs, and what comes out:
[Check or prove the math](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=math.yml).

**2. Offer a simpler rule.** Write both forms side by side in one small Python file and let the computer look for an
input where they differ. That is a [rival rule](rivals/README.md) that should never differ: copy
`contributing/rivals/example_lasting_memory.py`, put your form in `rival`, and make the main check "`rival` equals
`current` for every input". A simpler form is taken up only if every number stays the same to the last digit, or if the
pull request says which digits move and why.

**3. Prove something.** On paper is welcome, in an issue. A proof the computer can check is better, because it is checked
again on every change. We use [Lean 4](https://lean-lang.org/).

## A first proof in Lean

[`formal/LearnerSimAudit/Example.lean`](../formal/LearnerSimAudit/Example.lean) is a finished file of 30 lines: a lesson
never lowers a skill, never takes it past its limit, and two lessons in a row are one bigger lesson.

1. Install Lean: <https://lean-lang.org/install/>. The right version is fetched the first time you build.
2. Copy the example to `formal/LearnerSimAudit/<YourName>.lean` and change `namespace Example` to your file's name.
3. Add `import LearnerSimAudit.<YourName>` to `formal/LearnerSimAudit.lean`.
4. Add a line `#print axioms <YourName>.<your_theorem>` to `formal/Audit.lean` for each theorem.
5. Run `python3 tools/check_my_change.py`. It names any line you missed, builds the proofs, and takes about a minute.

No Lean on your machine? Open the pull request anyway: GitHub builds it and shows the result.

## Where a proof goes

| folder | for | needs |
|---|---|---|
| `formal/LearnerSimAudit/` | whole numbers, lists, logic, counterexamples | Lean only |
| `formal/supports/LearnerSimSupports/` | real numbers, logarithms, probability | Lean and Mathlib, a large download; GitHub can build it for you |
| `formal/supports/LearnerSimSpec/` | the model's own code, written out in Lean | as above, and read its [README](../formal/supports/LearnerSimSpec/README.md) first |

## How a proof is checked

- Lean builds every file, and a warning counts as an error.
- An audit lists what each theorem rests on. Only Lean's three standard axioms are allowed, so `sorry` (a gap) and a
  home-made axiom are refused.
- A person then reads the **statement**. The computer shows that the proof is right, not that it proves what the words
  say. Write one plain sentence above each theorem, and say what it does not show.
- For the code written out in Lean, a check compares it with the code on every change, and property tests run the same
  statements on the real code.
