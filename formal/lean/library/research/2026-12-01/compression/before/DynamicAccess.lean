import GTRCM.RepresentationAudit

namespace GTRCM

-- An already represented regime and a chosen deterministic action family.
-- Depth counts actions in a test, not physical duration or a global clock.
def indistDepth {X A Y : Type*} (obs : X → Y) (act : A → X → X) :
    Nat → X → X → Prop
  | 0, x, y => obs x = obs y
  | n+1, x, y => obs x = obs y ∧
      ∀ a, indistDepth obs act n (act a x) (act a y)

theorem depth_refl {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (n : Nat) (x : X) : indistDepth obs act n x x := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih => exact ⟨rfl, fun a => ih (act a x)⟩

theorem depth_symm {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (n : Nat) (x y : X) (h : indistDepth obs act n x y) :
    indistDepth obs act n y x := by
  induction n generalizing x y with
  | zero => exact h.symm
  | succ n ih =>
    exact ⟨h.1.symm, fun a => ih _ _ (h.2 a)⟩

theorem depth_trans {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (n : Nat) (x y z : X) (h : indistDepth obs act n x y)
    (k : indistDepth obs act n y z) : indistDepth obs act n x z := by
  induction n generalizing x y z with
  | zero => exact h.trans k
  | succ n ih =>
    exact ⟨h.1.trans k.1, fun a => ih _ _ _ (h.2 a) (k.2 a)⟩

theorem depth_mono {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (n : Nat) (x y : X) (h : indistDepth obs act (n+1) x y) :
    indistDepth obs act n x y := by
  induction n generalizing x y with
  | zero => exact h.1
  | succ n ih => exact ⟨h.1, fun a => ih _ _ (h.2 a)⟩

-- If a refinement step adds no distinctions ANYWHERE, the next step
-- cannot add any either. A plateau for only one pair is not sufficient.
theorem stable_next {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (n : Nat)
    (h : ∀ x y, indistDepth obs act n x y →
      indistDepth obs act (n+1) x y) :
    ∀ x y, indistDepth obs act (n+1) x y →
      indistDepth obs act (n+2) x y := by
  intro x y hxy
  exact ⟨hxy.1, fun a => h _ _ (hxy.2 a)⟩

theorem stable_all {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (n : Nat)
    (h : ∀ x y, indistDepth obs act n x y →
      indistDepth obs act (n+1) x y) :
    ∀ m x y, indistDepth obs act n x y →
      indistDepth obs act (n+m) x y := by
  have hs : ∀ m x y, indistDepth obs act (n+m) x y →
      indistDepth obs act (n+m+1) x y := by
    intro m
    induction m with
    | zero => simpa using h
    | succ m ih => exact stable_next obs act (n+m) ih
  intro m
  induction m with
  | zero => simp
  | succ m ih =>
    intro x y hxy
    exact hs m x y (ih x y hxy)

-- Current observational equivalence gives an autonomous deterministic
-- action on observations exactly when it is a congruence for that action.
theorem closure_iff {X A Y : Type*} [Nonempty Y]
    (obs : X → Y) (act : A → X → X) :
    (∃ F : A → Y → Y, ∀ a x, F a (obs x) = obs (act a x)) ↔
    (∀ x y, obs x = obs y → ∀ a, obs (act a x) = obs (act a y)) := by
  classical
  constructor
  · rintro ⟨F,h⟩ x y hxy a
    rw [← h a x, ← h a y,hxy]
  · intro h
    have hex : ∀ a, ∃ F : Y → Y, ∀ x, F (obs x) = obs (act a x) := by
      intro a
      apply (reconstruction_iff obs (fun x => obs (act a x))).mpr
      intro x y hxy
      exact h x y hxy a
    exact ⟨fun a => Classical.choose (hex a), fun a => Classical.choose_spec (hex a)⟩

-- Arbitrarily late distinction for a countdown model: no new sensor,
-- but the represented continuation changes what it can distinguish.
def countdownObs (x : Nat) : Bool := x == 0
def countdownAct (_ : Unit) (x : Nat) : Nat := x-1

theorem countdown_hidden (n x y : Nat) (hx : n < x) (hy : n < y) :
    indistDepth countdownObs countdownAct n x y := by
  induction n generalizing x y with
  | zero =>
    simp [indistDepth, countdownObs, Nat.ne_of_gt hx, Nat.ne_of_gt hy]
  | succ n ih =>
    refine ⟨?_, fun a => ?_⟩
    · simp [countdownObs, show x ≠ 0 by omega, show y ≠ 0 by omega]
    · exact ih (x-1) (y-1) (by omega) (by omega)

theorem countdown_distinct (n : Nat) :
    ¬ indistDepth countdownObs countdownAct n n (n+1) := by
  induction n with
  | zero => simp [indistDepth, countdownObs]
  | succ n ih =>
    intro h
    have hh := h.2 ()
    apply ih
    simpa [countdownAct] using hh

theorem arbitrarily_late (n : Nat) :
    indistDepth countdownObs countdownAct n (n+1) (n+2) ∧
    ¬ indistDepth countdownObs countdownAct (n+1) (n+1) (n+2) :=
  ⟨countdown_hidden n _ _ (by omega) (by omega), countdown_distinct (n+1)⟩

#print axioms depth_refl
#print axioms depth_symm
#print axioms depth_trans
#print axioms depth_mono
#print axioms stable_next
#print axioms stable_all
#print axioms closure_iff
#print axioms countdown_hidden
#print axioms countdown_distinct
#print axioms arbitrarily_late

-- Relating the recursive definition to actual finite action words.
def performWord {X A : Type*} (act : A → X → X) : List A → X → X
  | [], x => x
  | a :: w, x => performWord act w (act a x)

theorem depth_word_iff {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (n : Nat) (x y : X) :
    indistDepth obs act n x y ↔
    ∀ w : List A, w.length ≤ n →
      obs (performWord act w x) = obs (performWord act w y) := by
  induction n generalizing x y with
  | zero =>
    constructor
    · intro h w hw
      have hz : w.length = 0 := by omega
      have he : w = [] := List.length_eq_zero_iff.mp hz
      subst w
      exact h
    · intro h
      exact h [] (by simp)
  | succ n ih =>
    constructor
    · intro h w hw
      cases w with
      | nil => exact h.1
      | cons a w =>
        apply (ih (act a x) (act a y)).mp (h.2 a) w
        simp only [List.length_cons] at hw
        omega
    · intro h
      refine ⟨h [] (by simp), ?_⟩
      intro a
      apply (ih (act a x) (act a y)).mpr
      intro w hw
      exact h (a :: w) (by simp only [List.length_cons]; omega)

-- A simple two-probe example: immediate access agrees, later access differs.
def flipAct (_ : Unit) (x : Bool × Bool) : Bool × Bool := (x.2, x.1)
def firstObs (x : Bool × Bool) := x.1

theorem same_now_not_later :
    indistDepth firstObs flipAct 0 (false,false) (false,true) ∧
    ¬ indistDepth firstObs flipAct 1 (false,false) (false,true) := by
  constructor
  · rfl
  · intro h
    have hh := h.2 ()
    change false = true at hh
    contradiction

-- Post-processing of one record cannot break its fibres.
theorem postprocess_indifferent {X A B : Type*} (obs : X → A)
    (f : A → B) (x y : X) (h : obs x = obs y) :
    f (obs x) = f (obs y) := congrArg f h

#print axioms depth_word_iff
#print axioms same_now_not_later
#print axioms postprocess_indifferent
-- Full operational equivalence under the *chosen* action family.
def allDepth {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (x y : X) : Prop := ∀ n, indistDepth obs act n x y

theorem allDepth_congruence {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (x y : X) (h : allDepth obs act x y) :
    obs x = obs y ∧ ∀ a, allDepth obs act (act a x) (act a y) :=
  ⟨h 0, fun a n => (h (n+1)).2 a⟩

-- Maximality: any relation respecting the observation and every chosen
-- action is contained in allDepth. No assumption of equivalence needed.
theorem allDepth_maximal {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (R : X → X → Prop)
    (ho : ∀ x y, R x y → obs x = obs y)
    (ha : ∀ x y, R x y → ∀ a, R (act a x) (act a y)) :
    ∀ x y, R x y → allDepth obs act x y := by
  intro x y hr n
  induction n generalizing x y with
  | zero => exact ho x y hr
  | succ n ih => exact ⟨ho x y hr, fun a => ih _ _ (ha x y hr a)⟩

-- Observational equivalence at all finite depths is an equivalence
-- relation, and its quotient is an exact autonomous effective model.
def operationalSetoid {X A Y : Type*} (obs : X → Y) (act : A → X → X) :
    Setoid X where
  r := allDepth obs act
  iseqv := ⟨fun x n => depth_refl obs act n x,
    fun h n => depth_symm obs act n _ _ (h n),
    fun h k n => depth_trans obs act n _ _ _ (h n) (k n)⟩

def effectiveAct {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (a : A) : Quotient (operationalSetoid obs act) → Quotient (operationalSetoid obs act) :=
  Quotient.map (act a) (fun x y h => (allDepth_congruence obs act x y h).2 a)

def effectiveObs {X A Y : Type*} (obs : X → Y) (act : A → X → X) :
    Quotient (operationalSetoid obs act) → Y :=
  Quotient.lift obs (fun x y h => (allDepth_congruence obs act x y h).1)

theorem effective_step {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (a : A) (x : X) :
    effectiveAct obs act a (Quotient.mk (operationalSetoid obs act) x) =
      Quotient.mk (operationalSetoid obs act) (act a x) := rfl

theorem effective_read {X A Y : Type*} (obs : X → Y) (act : A → X → X) (x : X) :
    effectiveObs obs act (Quotient.mk (operationalSetoid obs act) x) = obs x := rfl

#print axioms allDepth_congruence
#print axioms allDepth_maximal
#print axioms effective_step
#print axioms effective_read
end GTRCM
