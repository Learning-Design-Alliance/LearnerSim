import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

/-!
# Two open cognitive-load rivals: extraneous load as task design (#300), context-dependent chunks (#301)

Each definition transcribes a line of LearnerSim's `model/world.py` at the defaults (`EXT_ALL_ROUTES = 0`,
`R407_NEW = 0`, `CHUNK_1104 = 0`, `COND_LEVEL = CARRY_KAPPA = 0`, `R188_RED = 2`, `R188_EI = 0`, `COMPOSITE_CR = 1`,
`XFER = 0`); the line numbers are those of the file the companion test
(`formal/supports/tests/test_open_proofs_cl.py`) checks every transcription against, by calling the real functions.
Every witness is synthetic.

## #300, extraneous load as task design: SEPARATED

The code already gives each presentation its own extraneous count: `item_ext` is a fixed attribute of every item
(world.py:1591), short items included (they never take the chunked route, world.py:2741), and `attempt` reads the
presentation's load only through `item_ext[item]` (world.py:2941). A designed presentation is a planted `item_ext`
(`design_enters_by_value`). Two things separate the rival from the current form.

* The chunked route skips the item's extraneous elements (`chunk_route_ignores_ext`, `chunk_route_logit_gain_ignore_ext`):
  on a chunked attempt the overload, hence the accuracy logit and the learning gain, are the same for every `item_ext`,
  under every setting of the current form's constants. The rival as built (the `EXT_ALL_ROUTES = 1` switch) charges
  them: off the chunked route the two tie exactly (`routes_agree_off_chunk`); on it the overload rises strictly with
  `item_ext` where capacity is below `.3 + item_ext` (`rival_chunk_route_strict`, `rival_chunk_gain_strict`,
  `route_tie_iff`), and nowhere on assisted or hinted attempts (`rival_inert_assisted`, `rival_inert_hinted`).
  Witness: a learner of `b = -5/4` on day 0 (capacity 2) on a chunked attempt at an item with `item_ext = 2`
  (`chunk_route_witness`).
* Under the threshold the presentation contrast vanishes: a learner whose load plus `item_ext` fits in capacity pays
  nothing for the presentation, in accuracy and in gain, at every setting (`presentation_contrast_vanishes`); the
  contrast lies in `[0, item_ext]` and shrinks as the inner elements fall (`presentation_contrast_mono`,
  `presentation_contrast_bounds`). A rival whose presentation cost "does not vanish" (a cost outside the threshold)
  differs on exactly those learners (`rivalB_separates`).

The separating observation: accuracy (and gain) on presentations of the same components differing in `item_ext`,
among learners on the chunked route with capacity below `.3 + item_ext` (the switch), or among learners whose load
plus `item_ext` fits in capacity (a cost outside the threshold). D1_interactivity reads item difficulty against
`size + item_ext` across presentations (patterns.py:621); P4's probe draws among a hyperedge's ten presentations
(world.py `composite_item`, patterns.py:2518); every practice attempt's gain carries the overload (world.py:3240).

## #301, context-dependent chunk retrieval: TIE on every target read from `attempt`, SEPARATED on rich tasks

`attempt`'s chunked route is drawn from `w.disc` and `w.pK` alone (world.py:2746); every composite item is
school-framed (`item_ctx` needs `item_trap`, which needs a short item, world.py:1599-1601) and answered as constructed
response (`COMPOSITE_CR`, world.py:2946). So every attempt on a procedure is in one context, and a route chance kept per
context, read and updated only in the attempt's context, produces exactly the current form's route chances on every
sequence of attempts (`riv_eq_cur`); the rival's hint that names the procedure acts only in an unfamiliar context and is
inert there (`hint_inert_when_familiar`).

`rich_score` uses every formed chunk (`w.chunked`) in every setting (world.py:4368-4369), and its settings are never
presented by `attempt`. The chunk moves the rich-task logit: it raises the level (`rich_chunk_raises_level`), and it
changes the element count by `E (b - a) / 2 (1/L_b - 1/L_a)` (`rich_chunk_load_change`), which is zero only when the
two limits are equal (`rich_chunk_load_equalL`) and can be positive (`rich_chunk_load_witness`); so the effect has
either sign. Any nonzero effect separates: a rival recognising the chunk with chance `r ≠ 1` has a different mean
(`rival_mean_differs`), and the cascade keeps the order pathwise (`cascade_pathwise`) and in mean
(`cascade_mean_strictMono`). The current form's effect on the logit does not read the setting
(`rich_chunk_effect_context_free`). The targets reading `rich_score`: P5's rich keys and P6_support
(patterns.py:2544-2564).
-/

namespace OpenProofsCL

open Real

noncomputable section

/-! ## #300. The load path of one attempt -/

/-- **`attempt`, world.py:2941.** The item's extraneous elements `ext = item_ext[item]` are added to the unautomated
count unless the attempt took the chunked route; with `EXT_ALL_ROUTES` (the rival as built) on every route. -/
def extPaid (allRoutes route : Bool) (ext : ℝ) : ℝ :=
  if allRoutes = true ∨ route = false then ext else 0

/-- **`attempt`, world.py:3057.** A hint removes `h` (HINT_REMOVES) unautomated elements, not below zero. -/
def hintUn (hinted : Bool) (h un : ℝ) : ℝ :=
  if hinted = true then max 0 (un - h) else un

/-- **`attempt.p_of`, world.py:2988.** The load: assistance removes 2 unautomated elements; automated count .3. -/
def load (assist : Bool) (un na : ℝ) : ℝ :=
  (if assist = true then max 0 (un - 2) else un) + 3 / 10 * na

/-- **`attempt.p_of`, world.py:2991-2993.** The overload, with R188_RED = 2's `red` added outside the maximum
(`red = R188_RED_C x kstep x assist`, world.py:2983, which does not read the element count at R188_EI = 0). -/
def over (assist : Bool) (un na cap red : ℝ) : ℝ :=
  max 0 (load assist un na - cap) + red

/-- **`attempt`, world.py:3240.** The learning gain's load factor `exp(-GAMMA_L overload)`. -/
def gainFactor (γL o : ℝ) : ℝ :=
  exp (-(γL * o))

/-- **`attempt.p_of`, world.py:2994.** The overload's term in the answer logit, `-GAMMA_R overload`. -/
def logitTerm (γR o : ℝ) : ℝ :=
  -(γR * o)

/-- **`World.capacity`, world.py:1461** (COND_LEVEL = CARRY_KAPPA = 0): `3 + .8 b + .25 (day + 360 cycle) / 180`,
read at the attempt's day (world.py:2962). -/
def capacity (b day : ℝ) : ℝ :=
  3 + 4 / 5 * b + 1 / 4 * day / 180

/-- **`elements` and `attempt`, world.py:2746-2753 and 2941.** One attempt's overload. On the chunked route `elements`
returns no unautomated element and one automated element (2752-2753); off it the worked route's `unW`, `naW`. The
item's extraneous elements are added by `extPaid`, then the hint, assistance and capacity act. -/
def attemptOver (allRoutes route assist hinted : Bool) (h unW naW ext cap red : ℝ) : ℝ :=
  over assist (hintUn hinted h ((if route = true then 0 else unW) + extPaid allRoutes route ext))
    (if route = true then 1 else naW) cap red

/-- **A designed presentation enters by its value.** `attempt` reads the presentation only through its extraneous
count: two presentations with the same count give the same overload on every route, so a design map from
presentations to counts is a planted `item_ext` (world.py:1591, 2941). -/
theorem design_enters_by_value (allRoutes route assist hinted : Bool) (h unW naW cap red : ℝ) {e₁ e₂ : ℝ}
    (he : e₁ = e₂) :
    attemptOver allRoutes route assist hinted h unW naW e₁ cap red =
      attemptOver allRoutes route assist hinted h unW naW e₂ cap red := by
  rw [he]

/-- **The chunked route ignores the item's extraneous elements** (`attempt`, world.py:2941, `EXT_ALL_ROUTES = 0`):
for every hint, assistance, capacity and `red`, the overload of a chunked attempt is the same for any two values of
`item_ext`. -/
theorem chunk_route_ignores_ext (assist hinted : Bool) (h unW naW ext ext' cap red : ℝ) :
    attemptOver false true assist hinted h unW naW ext cap red =
      attemptOver false true assist hinted h unW naW ext' cap red := by
  simp [attemptOver, extPaid]

/-- **So do its accuracy logit and learning gain, at every setting** (world.py:2994, 3240): `GAMMA_R` and `GAMMA_L`
are arbitrary. -/
theorem chunk_route_logit_gain_ignore_ext (assist hinted : Bool) (h unW naW ext ext' cap red γR γL : ℝ) :
    logitTerm γR (attemptOver false true assist hinted h unW naW ext cap red) =
        logitTerm γR (attemptOver false true assist hinted h unW naW ext' cap red) ∧
      gainFactor γL (attemptOver false true assist hinted h unW naW ext cap red) =
        gainFactor γL (attemptOver false true assist hinted h unW naW ext' cap red) := by
  rw [chunk_route_ignores_ext assist hinted h unW naW ext ext' cap red]
  exact ⟨rfl, rfl⟩

/-- **Off the chunked route the rival as built and the current form tie exactly** (`EXT_ALL_ROUTES` only changes the
chunked branch of world.py:2941). -/
theorem routes_agree_off_chunk (assist hinted : Bool) (h unW naW ext cap red : ℝ) :
    attemptOver true false assist hinted h unW naW ext cap red =
      attemptOver false false assist hinted h unW naW ext cap red := by
  simp [attemptOver, extPaid]

/-- `max 0 a < max 0 b` when `0 < b` and `a < b`. -/
theorem max0_lt {a b : ℝ} (hb : 0 < b) (hab : a < b) : max 0 a < max 0 b :=
  max_lt (lt_max_of_lt_right hb) (lt_max_of_lt_right hab)

/-- The rival's chunked, unassisted, unhinted overload in closed form: `max 0 (ext + .3 - cap) + red`. -/
theorem rival_chunk_over (h unW naW ext cap red : ℝ) :
    attemptOver true true false false h unW naW ext cap red = max 0 (ext + 3 / 10 - cap) + red := by
  simp only [attemptOver, extPaid, hintUn, over, load]
  norm_num

/-- The current form's chunked, unassisted, unhinted overload: `max 0 (.3 - cap) + red`. -/
theorem current_chunk_over (h unW naW ext cap red : ℝ) :
    attemptOver false true false false h unW naW ext cap red = max 0 (3 / 10 - cap) + red := by
  simp only [attemptOver, extPaid, hintUn, over, load]
  norm_num

/-- **The rival charges the chunked route, strictly where capacity is short.** With `EXT_ALL_ROUTES`, an unassisted,
unhinted chunked attempt's overload rises strictly from `ext` to `ext'` whenever capacity is below `.3 + ext'`. -/
theorem rival_chunk_route_strict (h unW naW cap red : ℝ) {ext ext' : ℝ} (hext : ext < ext')
    (hcap : cap < 3 / 10 + ext') :
    attemptOver true true false false h unW naW ext cap red <
      attemptOver true true false false h unW naW ext' cap red := by
  rw [rival_chunk_over, rival_chunk_over]
  have := max0_lt (a := ext + 3 / 10 - cap) (b := ext' + 3 / 10 - cap) (by linarith) (by linarith)
  linarith

/-- **And so its learning gain falls strictly** (world.py:3240, `GAMMA_L > 0`). -/
theorem rival_chunk_gain_strict (h unW naW cap red : ℝ) {ext ext' γL : ℝ} (hγ : 0 < γL) (hext : ext < ext')
    (hcap : cap < 3 / 10 + ext') :
    gainFactor γL (attemptOver true true false false h unW naW ext' cap red) <
      gainFactor γL (attemptOver true true false false h unW naW ext cap red) := by
  unfold gainFactor
  apply exp_lt_exp.mpr
  have := rival_chunk_route_strict h unW naW cap red hext hcap
  nlinarith

/-- **Where the rival and the current form tie on the chunked route.** For an unassisted, unhinted chunked attempt at
an item, the two overloads agree exactly when `ext + .3 ≤ cap` (given `.3 ≤ cap`). -/
theorem route_tie_iff (h unW naW cap red : ℝ) {ext : ℝ} (hc : 3 / 10 ≤ cap) :
    attemptOver true true false false h unW naW ext cap red =
        attemptOver false true false false h unW naW ext cap red ↔ ext + 3 / 10 ≤ cap := by
  rw [rival_chunk_over, current_chunk_over, max_eq_left (by linarith : 3 / 10 - cap ≤ 0)]
  constructor
  · intro heq
    by_contra hlt
    push_neg at hlt
    have : 0 < max 0 (ext + 3 / 10 - cap) := lt_max_of_lt_right (by linarith)
    linarith
  · intro hle
    rw [max_eq_left (by linarith : ext + 3 / 10 - cap ≤ 0)]

/-- **The rival is inert on assisted chunked attempts** (world.py:2988: assistance removes 2 elements, and
`item_ext ≤ 2`, world.py:1591). -/
theorem rival_inert_assisted (hinted : Bool) (h unW naW cap red : ℝ) {ext : ℝ} (h0 : 0 ≤ h) (hext : ext ≤ 2) :
    attemptOver true true true hinted h unW naW ext cap red =
      attemptOver false true true hinted h unW naW ext cap red := by
  have k1 : max 0 (ext - 2) = 0 := max_eq_left (by linarith)
  have k2 : max 0 (max 0 (ext - h) - 2) = 0 :=
    max_eq_left (sub_nonpos.mpr (max_le (by norm_num) (by linarith)))
  have k3 : max 0 (max 0 (-h) - 2) = 0 := max_eq_left (sub_nonpos.mpr (max_le (by norm_num) (by linarith)))
  have k4 : max (0 : ℝ) (-2) = 0 := by norm_num
  cases hinted <;> simp [attemptOver, extPaid, hintUn, over, load, k1, k2, k3, k4]

/-- **And on hinted chunked attempts** (world.py:3057 with HINT_REMOVES = 2, world.py:726). -/
theorem rival_inert_hinted (assist : Bool) (unW naW cap red : ℝ) {ext : ℝ} (hext : ext ≤ 2) :
    attemptOver true true assist true 2 unW naW ext cap red =
      attemptOver false true assist true 2 unW naW ext cap red := by
  simp [attemptOver, extPaid, hintUn, max_eq_left (by linarith : ext - 2 ≤ 0)]

/-- **Witness** (synthetic): a learner of `b = -5/4` on day 0 has capacity 2; on a chunked attempt at an item with
`item_ext = 2` the current form's overload is 0 and the rival's is `3/10`; the gains differ at `GAMMA_L = .6`
(world.py:381). -/
theorem chunk_route_witness :
    capacity (-5 / 4) 0 = 2 ∧
      attemptOver false true false false 2 0 0 2 2 0 = 0 ∧
      attemptOver true true false false 2 0 0 2 2 0 = 3 / 10 ∧
      gainFactor (3 / 5) (attemptOver true true false false 2 0 0 2 2 0) <
        gainFactor (3 / 5) (attemptOver false true false false 2 0 0 2 2 0) := by
  refine ⟨by norm_num [capacity], ?_, ?_, ?_⟩
  · rw [current_chunk_over]; norm_num
  · rw [rival_chunk_over]; norm_num
  · rw [current_chunk_over, rival_chunk_over]
    unfold gainFactor
    apply exp_lt_exp.mpr
    norm_num

/-- The worked route's unassisted, unhinted overload in closed form: `max 0 (un + ext + .3 na - cap) + red`. -/
theorem worked_over (h un na ext cap red : ℝ) :
    attemptOver false false false false h un na ext cap red = max 0 (un + ext + 3 / 10 * na - cap) + red := by
  simp [attemptOver, extPaid, hintUn, over, load]

/-- **Under the threshold the presentation contrast vanishes, at every setting.** Off the chunked route, unassisted
and unhinted: if the worked route's load plus the presentation's extraneous elements fits in capacity, the overload
is the same as at `item_ext = 0` (world.py:2988-2993). -/
theorem presentation_contrast_vanishes (h un na cap red : ℝ) {ext : ℝ} (hext : 0 ≤ ext)
    (hfit : un + ext + 3 / 10 * na ≤ cap) :
    attemptOver false false false false h un na ext cap red =
      attemptOver false false false false h un na 0 cap red := by
  rw [worked_over, worked_over, add_zero, max_eq_left (by linarith : un + ext + 3 / 10 * na - cap ≤ 0),
    max_eq_left (by linarith : un + 3 / 10 * na - cap ≤ 0)]

/-- The contrast `max 0 (x + e) - max 0 x` is monotone in `x` for `e ≥ 0`. -/
theorem max0_shift_mono {e x y : ℝ} (he : 0 ≤ e) (hxy : x ≤ y) :
    max 0 (x + e) - max 0 x ≤ max 0 (y + e) - max 0 y := by
  simp only [max_def]
  split_ifs <;> linarith

/-- **The presentation contrast shrinks as the inner elements fall** (expertise lowers `un`, `elements`,
world.py:2740 and 2753): the extra overload of a presentation with `ext` elements is monotone in `un`. -/
theorem presentation_contrast_mono (h na cap red : ℝ) {ext un un' : ℝ} (hext : 0 ≤ ext) (hu : un' ≤ un) :
    attemptOver false false false false h un' na ext cap red - attemptOver false false false false h un' na 0 cap red ≤
      attemptOver false false false false h un na ext cap red - attemptOver false false false false h un na 0 cap red := by
  simp only [worked_over, add_zero]
  have := max0_shift_mono (e := ext) (x := un' + 3 / 10 * na - cap) (y := un + 3 / 10 * na - cap) hext (by linarith)
  have e1 : un' + ext + 3 / 10 * na - cap = un' + 3 / 10 * na - cap + ext := by ring
  have e2 : un + ext + 3 / 10 * na - cap = un + 3 / 10 * na - cap + ext := by ring
  rw [e1, e2]
  linarith

/-- **The contrast lies in `[0, ext]`.** -/
theorem presentation_contrast_bounds (h un na cap red : ℝ) {ext : ℝ} (hext : 0 ≤ ext) :
    0 ≤ attemptOver false false false false h un na ext cap red - attemptOver false false false false h un na 0 cap red ∧
      attemptOver false false false false h un na ext cap red -
          attemptOver false false false false h un na 0 cap red ≤ ext := by
  simp only [worked_over, add_zero]
  constructor <;> simp only [max_def] <;> split_ifs <;> linarith

/-- **A presentation cost outside the threshold separates.** For a learner whose load plus `ext` fits in capacity,
the current form's logit contrast between the presentation and `item_ext = 0` is zero for every `GAMMA_R`; a rival
adding `-κ m ext` to the logit (a cost paid by every learner, `κ m > 0`) has a nonzero contrast. -/
theorem rivalB_separates (h un na cap red γR : ℝ) {ext κm : ℝ} (hext : 0 < ext) (hκ : 0 < κm)
    (hfit : un + ext + 3 / 10 * na ≤ cap) :
    logitTerm γR (attemptOver false false false false h un na ext cap red) -
        logitTerm γR (attemptOver false false false false h un na 0 cap red) = 0 ∧
      (logitTerm γR (attemptOver false false false false h un na ext cap red) - κm * ext) -
          logitTerm γR (attemptOver false false false false h un na 0 cap red) ≠ 0 := by
  rw [presentation_contrast_vanishes h un na cap red hext.le hfit]
  refine ⟨sub_self _, ?_⟩
  have : 0 < κm * ext := mul_pos hκ hext
  intro hc
  linarith

/-! ## #301. Context-dependent chunk retrieval -/

section Route

variable {C S α : Type*} [DecidableEq C]

/-- **The current form's route chances along a sequence of attempts on one hyperedge.** One state per learner and
hyperedge (`w.disc`, `w.pK`, `w.prof`), read by the route draw (world.py:2746) and updated after it (world.py:3331-3343);
each attempt carries its context and its draws `a`; the context is not read. -/
def curRun (upd : α → S → S) : S → List (C × α) → List S
  | _, [] => []
  | s, (_, a) :: t => s :: curRun upd (upd a s) t

/-- **The rival's route chances.** One state per context: an attempt reads and updates only its own context's. -/
def rivRun (upd : α → S → S) : (C → S) → List (C × α) → List S
  | _, [] => []
  | q, (c, a) :: t => q c :: rivRun upd (Function.update q c (upd a (q c))) t

/-- **Tie: in one context the rival is the current form.** If every attempt is in context `c₀` and the rival's state
there starts at the current form's, the two give the same state at every attempt, whatever the update rule and the
draws. In `attempt` every composite item is school-framed and constructed response (world.py:1599-1601, 2946). -/
theorem riv_eq_cur (upd : α → S → S) (c₀ : C) :
    ∀ (xs : List (C × α)) (s : S) (q : C → S), (∀ x ∈ xs, x.1 = c₀) → q c₀ = s →
      rivRun upd q xs = curRun upd s xs
  | [], _, _, _, _ => rfl
  | (c, a) :: t, s, q, hall, hq => by
    have hc : c = c₀ := hall (c, a) List.mem_cons_self
    subst hc
    simp only [rivRun, curRun, hq]
    congr 1
    apply riv_eq_cur upd c t (upd a s) (Function.update q c (upd a s))
    · intro x hx
      exact hall x (List.mem_cons_of_mem _ hx)
    · simp

end Route

/-- **The rival's route chance in a context:** familiar, or prompted by a hint naming the procedure, the chunk is
retrieved with the learned chance `p`; otherwise with `r p`. -/
def rivChance (familiar hinted : Bool) (r p : ℝ) : ℝ :=
  if familiar = true ∨ hinted = true then p else r * p

/-- **The rival's hint recovery is inert where every context is familiar** (the case of `attempt`). -/
theorem hint_inert_when_familiar (hinted : Bool) (r p : ℝ) : rivChance true hinted r p = p := by
  simp [rivChance]

/-! ### Rich tasks: a formed chunk in a setting never practised -/

/-- **`rich_score`, world.py:4370.** The level of a three-component task, `.5 min + .5 mean`. -/
def lvl3 (a b c : ℝ) : ℝ :=
  1 / 2 * min (min a b) c + 1 / 2 * ((a + b + c) / 3)

/-- **A formed chunk raises the level** (world.py:4368-4369 replaces the chunk's components by their mean): with the
chunk on two unequal components and the third at or above their mean. -/
theorem rich_chunk_raises_level {a b c : ℝ} (hab : a < b) (hc : (a + b) / 2 ≤ c) :
    lvl3 a b c < lvl3 ((a + b) / 2) ((a + b) / 2) c := by
  unfold lvl3
  rw [min_eq_left hab.le, min_eq_left (by linarith : a ≤ c), min_self, min_eq_left hc]
  linarith

/-- **`rich_score`, world.py:4373-4374.** The inner elements of an unautomated component, `1 + E (1 - θ / L)`. -/
def inner1 (E θ L : ℝ) : ℝ :=
  1 + E * (1 - θ / L)

/-- **The chunk changes the element count by `E (b - a) / 2 (1/L_b - 1/L_a)`** (both components unautomated before
and after): the mean replacement keeps `a + b`, not `a / L_a + b / L_b`. -/
theorem rich_chunk_load_change (E a b La Lb : ℝ) (ha : La ≠ 0) (hb : Lb ≠ 0) :
    (inner1 E ((a + b) / 2) La + inner1 E ((a + b) / 2) Lb) - (inner1 E a La + inner1 E b Lb) =
      E * (b - a) / 2 * (1 / Lb - 1 / La) := by
  unfold inner1
  field_simp
  ring

/-- **With equal limits the count is unchanged.** -/
theorem rich_chunk_load_equalL (E a b L : ℝ) (hL : L ≠ 0) :
    (inner1 E ((a + b) / 2) L + inner1 E ((a + b) / 2) L) - (inner1 E a L + inner1 E b L) = 0 := by
  rw [rich_chunk_load_change E a b L L hL hL]
  ring

/-- **Witness** (synthetic): the lower component has the larger limit (`a = .2`, `L_a = 2`; `b = .5`, `L_b = 1`;
`E_INNER = 3`, world.py:684); the chunk raises the element count by `9/40`. -/
theorem rich_chunk_load_witness :
    (inner1 3 (7 / 20) 2 + inner1 3 (7 / 20) 1) - (inner1 3 (1 / 5) 2 + inner1 3 (1 / 2) 1) = 9 / 40 := by
  norm_num [inner1]

/-- **The current form's chunk effect does not read the setting** (world.py:4384: the setting's familiarity
`CONTEXT_SD x[i, context]` is added to the logit whatever the chunk state). -/
theorem rich_chunk_effect_context_free (A₁ A₀ o₁ o₀ γR κ x x' rest : ℝ) :
    (A₁ - γR * o₁ + κ * x + rest) - (A₀ - γR * o₀ + κ * x + rest) =
      (A₁ - γR * o₁ + κ * x' + rest) - (A₀ - γR * o₀ + κ * x' + rest) := by
  ring

/-- **Any nonzero chunk effect separates.** If the chunk moves the rich-task mean from `x₀` to `x₁ ≠ x₀`, a rival
that recognises the chunk in the new setting with chance `r ≠ 1` has mean `r x₁ + (1 - r) x₀ ≠ x₁`. -/
theorem rival_mean_differs {x₀ x₁ r : ℝ} (hx : x₁ ≠ x₀) (hr : r ≠ 1) : r * x₁ + (1 - r) * x₀ ≠ x₁ := by
  intro h
  have : (r - 1) * (x₁ - x₀) = 0 := by linarith
  rcases mul_eq_zero.mp this with h1 | h1
  · exact hr (by linarith)
  · exact hx (by linarith)

/-- **The cascade keeps the order pathwise** (world.py:4390-4391): with the same uniform `u`, a wrong turn when
`u < 1 / (1 + exp η)` costing `C ≥ 0`, a higher logit gives a score higher by at least the logit's difference. -/
theorem cascade_pathwise {η η' C u : ℝ} (hC : 0 ≤ C) (hlt : η < η') :
    η' - η ≤ (η' - C * (if u < 1 / (1 + exp η') then 1 else 0)) - (η - C * (if u < 1 / (1 + exp η) then 1 else 0)) := by
  have hs : 1 / (1 + exp η') ≤ 1 / (1 + exp η) :=
    one_div_le_one_div_of_le (by positivity) (by linarith [exp_lt_exp.mpr hlt])
  split_ifs with h1 h2 h2
  · linarith
  · exact absurd (lt_of_lt_of_le h1 hs) h2
  · nlinarith
  · linarith

/-- **And in mean** (`E score = η - C / (1 + exp η)` is strictly increasing for `C ≥ 0`). -/
theorem cascade_mean_strictMono {C : ℝ} (hC : 0 ≤ C) : StrictMono fun η : ℝ => η - C * (1 / (1 + exp η)) := by
  intro x y hxy
  have hs : 1 / (1 + exp y) ≤ 1 / (1 + exp x) :=
    one_div_le_one_div_of_le (by positivity) (by linarith [exp_lt_exp.mpr hxy])
  have := mul_le_mul_of_nonneg_left hs hC
  show x - C * (1 / (1 + exp x)) < y - C * (1 / (1 + exp y))
  linarith

end

end OpenProofsCL
