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

end NegativeBoundary
end GTRCM
