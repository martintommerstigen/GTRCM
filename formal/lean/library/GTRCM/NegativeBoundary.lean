import GTRCM.ContrastIndividuation
namespace GTRCM
namespace NegativeBoundary

-- B is a stipulated continuity of indistinguishability, not a
-- graph of physical particles. Its edges assert a constraint on
-- permitted comparisons, NOT a missing observation.
inductive Unbroken {X : Type*} (B : X → X → Prop) : X → X → Prop
  | refl (x : X) : Unbroken B x x
  | link {x y : X} : B x y → Unbroken B x y
  | symm {x y : X} : Unbroken B x y → Unbroken B y x
  | trans {x y z : X} : Unbroken B x y → Unbroken B y z → Unbroken B x z

def Respects {X : Type*} (B : X → X → Prop) (P : X → Prop) : Prop :=
  ∀ x y, B x y → (P x ↔ P y)

def Separates {X : Type*} (P : X → Prop) (x y : X) : Prop :=
  P x ∧ ¬ P y

theorem unbroken_respects {X : Type*} (B : X → X → Prop)
    (P : X → Prop) (hp : Respects B P) {x y : X} (h : Unbroken B x y) :
    P x ↔ P y := by
  induction h with
  | refl => rfl
  | link h => exact hp _ _ h
  | symm _ ih => exact ih.symm
  | trans _ _ ih1 ih2 => exact ih1.trans ih2

theorem reach_respects {X : Type*} (B : X → X → Prop) (x : X) :
    Respects B (Unbroken B x) := by
  intro a b h
  exact ⟨fun ha => Unbroken.trans ha (Unbroken.link h),
    fun hb => Unbroken.trans hb (Unbroken.symm (Unbroken.link h))⟩

-- Negative-first: no possible admissible distinction across an
-- unbroken comparison. No numbers, time, metric, or classical axioms.
theorem no_separation_iff {X : Type*} (B : X → X → Prop) (x y : X) :
    Unbroken B x y ↔
      ∀ P : X → Prop, Respects B P → (P x ↔ P y) := by
  constructor
  · intro h P hp
    exact unbroken_respects B P hp h
  · intro h
    exact (h (Unbroken B x) (reach_respects B x)).mp (Unbroken.refl x)

theorem forbidden_cut_iff {X : Type*} (B : X → X → Prop) (x y : X) :
    (¬ Unbroken B x y) ↔
      ∃ P : X → Prop, Respects B P ∧ Separates P x y := by
  constructor
  · intro h
    exact ⟨Unbroken B x,reach_respects B x,Unbroken.refl x,h⟩
  · rintro ⟨P,hp,hx,hy⟩ h
    exact hy ((unbroken_respects B P hp h).mp hx)

theorem everywhere_unbroken_no_thing {X : Type*} (B : X → X → Prop)
    (h : ∀ x y, Unbroken B x y) (P : X → Prop) (hp : Respects B P) :
    ¬ ∃ x y, Separates P x y := by
  rintro ⟨x,y,hx,hy⟩
  exact hy ((unbroken_respects B P hp (h x y)).mp hx)

theorem no_thing_iff {X : Type*} (B : X → X → Prop) :
    (∀ P : X → Prop, Respects B P → ∀ x y, P x ↔ P y) ↔
      ∀ x y, Unbroken B x y := by
  constructor
  · intro h x y
    exact (no_separation_iff B x y).mpr (fun P hp => h P hp x y)
  · intro h P hp x y
    exact unbroken_respects B P hp (h x y)

theorem cut_requires_break {X : Type*} (B : X → X → Prop)
    (P : X → Prop) (hp : Respects B P) (x y : X)
    (h : Separates P x y) : ¬ B x y :=
  fun hb => h.2 ((hp x y hb).mp h.1)

theorem cut_respects_complement {X : Type*} (B : X → X → Prop)
    (P : X → Prop) (hp : Respects B P) : Respects B (fun x => ¬ P x) := by
  intro x y h
  exact not_congr (hp x y h)

-- B is a constraint; a proposed edge can be removed by a physical
-- change of access. This does not automatically realize a separation.
theorem enlarge_unbroken {X : Type*} (B C : X → X → Prop)
    (h : ∀ x y, B x y → C x y) {x y : X} (hb : Unbroken B x y) :
    Unbroken C x y := by
  induction hb with
  | refl => exact Unbroken.refl _
  | link he => exact Unbroken.link (h _ _ he)
  | symm _ ih => exact Unbroken.symm ih
  | trans _ _ ih1 ih2 => exact Unbroken.trans ih1 ih2

theorem more_continuity_fewer_cuts {X : Type*} (B C : X → X → Prop)
    (h : ∀ x y, B x y → C x y) (P : X → Prop) (hp : Respects C P) :
    Respects B P := fun x y hb => hp x y (h x y hb)

theorem dynamics_preserve_unbroken {X : Type*} (B : X → X → Prop)
    (F : X → X) (h : ∀ x y, B x y → Unbroken B (F x) (F y))
    {x y : X} (he : Unbroken B x y) : Unbroken B (F x) (F y) := by
  induction he with
  | refl => exact Unbroken.refl _
  | link hb => exact h _ _ hb
  | symm _ ih => exact Unbroken.symm ih
  | trans _ _ ih1 ih2 => exact Unbroken.trans ih1 ih2

def continueWith {X A : Type*} (F : A → X → X) : List A → X → X
  | [], x => x
  | a::w, x => continueWith F w (F a x)

theorem no_new_cut_under_continuation {X A : Type*}
    (B : X → X → Prop) (F : A → X → X)
    (h : ∀ a x y, B x y → Unbroken B (F a x) (F a y))
    (w : List A) (x y : X) (he : Unbroken B x y) :
    Unbroken B (continueWith F w x) (continueWith F w y) := by
  induction w generalizing x y with
  | nil => exact he
  | cons a w ih =>
    exact ih _ _ (dynamics_preserve_unbroken B (F a) (h a) he)

theorem all_continuations_indifferent {X A : Type*}
    (B : X → X → Prop) (F : A → X → X)
    (h : ∀ a x y, B x y → Unbroken B (F a x) (F a y))
    (w : List A) (x y : X) (he : Unbroken B x y)
    (P : X → Prop) (hp : Respects B P) :
    P (continueWith F w x) ↔ P (continueWith F w y) :=
  unbroken_respects B P hp (no_new_cut_under_continuation B F h w x y he)

-- Boundary becomes necessary in the representation of a newly
-- distinguishable continuation, not an entity which creates itself.
theorem new_distinction_requires_failure {X : Type*} (B : X → X → Prop)
    (F : X → X) (x y : X) (he : Unbroken B x y)
    (P : X → Prop) (hp : Respects B P)
    (hd : Separates P (F x) (F y)) :
    ¬ (∀ a b, B a b → Unbroken B (F a) (F b)) := by
  intro h
  exact hd.2 ((unbroken_respects B P hp
    (dynamics_preserve_unbroken B F h he)).mp hd.1)

-- A cut is relative to continuity constraints, including their
-- complement; no positive label or external geometry privileged.
theorem no_boundary_of_universal_cut {X : Type*} (P : X → Prop)
    (h : ∀ x, P x) : ¬ ∃ x y, Separates P x y := by
  rintro ⟨x,y,_,hy⟩
  exact hy (h y)


-- For a specified family of physical comparison consequences,
-- complete invariance is stronger than no documented witness.
def Blind {X T : Type*} (result : T → X → Prop) (x y : X) : Prop :=
  ∀ t, result t x ↔ result t y

def Witness {X T : Type*} (result : T → X → Prop) (x y : X) : Prop :=
  ∃ t, Separates (result t) x y ∨ Separates (result t) y x

theorem blind_excludes_witness {X T : Type*} (result : T → X → Prop)
    (x y : X) (h : Blind result x y) : ¬ Witness result x y := by
  rintro ⟨t,hxy|hyx⟩
  · exact hxy.2 ((h t).mp hxy.1)
  · exact hyx.2 ((h t).mpr hyx.1)

theorem decidable_no_witness_blind {X T : Type*} (result : T → X → Prop)
    [∀ t x, Decidable (result t x)] (x y : X)
    (h : ¬ Witness result x y) : Blind result x y := by
  intro t
  constructor
  · intro hx
    by_cases hy : result t y
    · exact hy
    · exact (h ⟨t,Or.inl ⟨hx,hy⟩⟩).elim
  · intro hy
    by_cases hx : result t x
    · exact hx
    · exact (h ⟨t,Or.inr ⟨hy,hx⟩⟩).elim

theorem blind_chain_excludes_witness {X T : Type*} (result : T → X → Prop)
    (B : X → X → Prop) (h : ∀ t, Respects B (result t))
    (x y : X) (he : Unbroken B x y) : ¬ Witness result x y :=
  blind_excludes_witness result x y (fun t => unbroken_respects B (result t) (h t) he)

-- A mathematical cut is not a physically available comparison.
-- The converse needs a completeness premise for this particular family.
theorem not_unbroken_actual_witness {X T : Type*} (result : T → X → Prop)
    (B : X → X → Prop) (x y : X) (h : ¬ Unbroken B x y)
    (complete : ∀ P : X → Prop, Respects B P → Separates P x y →
      Witness result x y) : Witness result x y := by
  obtain ⟨P,hp,hs⟩ := (forbidden_cut_iff B x y).mp h
  exact complete P hp hs

theorem formal_cut_without_available_test :
    (∃ P : Bool → Prop, Respects (fun _ _ => False) P ∧
      Separates P true false) ∧
    ¬ Witness (fun (_ : Unit) (_ : Bool) => True) true false := by
  constructor
  · exact ⟨fun b => b=true,fun _ _ h => h.elim, rfl, by decide⟩
  · exact blind_excludes_witness _ _ _ (fun _ => Iff.rfl)

-- If a comparison is available only through an actual channel,
-- postprocessing cannot undo the channel's exact indifference.
theorem no_relabeling_breaks_blindness {X Y : Type*} (channel : X → Y)
    (B : X → X → Prop) (h : ∀ x y, B x y → channel x=channel y)
    (x y : X) (he : Unbroken B x y) : channel x=channel y := by
  induction he with
  | refl => rfl
  | link hb => exact h _ _ hb
  | symm _ ih => exact ih.symm
  | trans _ _ ih1 ih2 => exact ih1.trans ih2

-- A sequence of comparisons with identical results cannot itself
-- generate a distinction; this is not a physical time axiom.
theorem no_function_breaks_blindness {X Y Z : Type*} (channel : X → Y)
    (f : Y → Z) (B : X → X → Prop) (h : ∀ x y, B x y → channel x=channel y)
    (x y : X) (he : Unbroken B x y) : f (channel x)=f (channel y) :=
  congrArg f (no_relabeling_breaks_blindness channel B h x y he)

#print axioms unbroken_respects
#print axioms reach_respects
#print axioms no_separation_iff
#print axioms forbidden_cut_iff
#print axioms everywhere_unbroken_no_thing
#print axioms no_thing_iff
#print axioms cut_requires_break
#print axioms cut_respects_complement
#print axioms enlarge_unbroken
#print axioms more_continuity_fewer_cuts
#print axioms dynamics_preserve_unbroken
#print axioms no_new_cut_under_continuation
#print axioms all_continuations_indifferent
#print axioms new_distinction_requires_failure
#print axioms no_boundary_of_universal_cut
#print axioms blind_excludes_witness
#print axioms decidable_no_witness_blind
#print axioms blind_chain_excludes_witness
#print axioms not_unbroken_actual_witness
#print axioms formal_cut_without_available_test
#print axioms no_relabeling_breaks_blindness
#print axioms no_function_breaks_blindness

end NegativeBoundary
end GTRCM

