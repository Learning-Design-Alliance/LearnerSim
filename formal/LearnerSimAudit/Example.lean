/-!
A worked example for a first contribution (contributing/proofs.md). No code and no result rests on it.

The model adds a gain to a learner's skill and stops at a limit. Shown here: a lesson never lowers a skill that is
under its limit, never takes it past the limit, and two lessons in a row give what one lesson with both gains gives.
Skill, gain and limit are whole numbers here, to keep the proofs short.
-/

namespace Example

/-- One lesson: add the gain, stop at the limit. -/
def lesson (limit gain skill : Nat) : Nat := min limit (skill + gain)

/-- A lesson never lowers a skill that is under its limit. -/
theorem lesson_never_lowers (limit gain skill : Nat) (h : skill ≤ limit) :
    skill ≤ lesson limit gain skill := by
  unfold lesson
  omega

/-- A lesson never takes a skill past its limit. -/
theorem lesson_stays_under_limit (limit gain skill : Nat) : lesson limit gain skill ≤ limit := by
  unfold lesson
  omega

/-- Two lessons in a row are one lesson with both gains, so how the teaching is split does not matter here. -/
theorem two_lessons_are_one (limit a b skill : Nat) :
    lesson limit b (lesson limit a skill) = lesson limit (a + b) skill := by
  unfold lesson
  omega

end Example
