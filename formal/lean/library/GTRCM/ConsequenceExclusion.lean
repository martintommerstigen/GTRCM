import GTRCM.IndifferenceCalculus
namespace GTRCM
namespace ConsequenceExclusion

-- A local representation of candidate continuations, not an ontic
-- catalogue of all possibilities. C records justified constraints.
def Compatible {X I : Type*} (C : I → X → Prop) (x : X) : Prop :=
  ∀ i, C i x

def Excluded {X : Type*} (A P : X → Prop) : Prop :=
  ¬ ∃ x, A x ∧ P x

def Sound {X : Type*} (actual bound : X → Prop) : Prop :=
  ∀ x, actual x → bound x

theorem sound_exclusion {X : Type*} (actual bound P : X → Prop)
    (h : Sound actual bound) (he : Excluded bound P) :
    Excluded actual P := by
  rintro ⟨x,hx,hp⟩
  exact he ⟨x,h x hx,hp⟩

theorem joint_constraints_sound {X I : Type*} (actual : X → Prop)
    (C : I → X → Prop) (h : ∀ i, Sound actual (C i)) :
    Sound actual (Compatible C) := fun x hx i => h i x hx

theorem excluded_by_consequence {X I : Type*} (actual : X → Prop)
    (C : I → X → Prop) (h : ∀ i, Sound actual (C i))
    (P : X → Prop) (he : Excluded (Compatible C) P) :
    Excluded actual P :=
  sound_exclusion actual _ P (joint_constraints_sound actual C h) he

theorem more_constraints_preserve_exclusion {X : Type*} (A B P : X → Prop)
    (h : Excluded A P) : Excluded (fun x => A x ∧ B x) P := by
  rintro ⟨x,hx,hp⟩
  exact h ⟨x,hx.1,hp⟩

-- Uniqueness of a surviving description is not an existence theorem.
theorem sole_survivor_given_actual {X : Type*} (actual bound : X → Prop)
    (h : Sound actual bound) (a : X) (ha : ∀ x,bound x → x=a)
    (x : X) (hx : actual x) : x=a := ha x (h x hx)

theorem sole_candidate_not_actual :
    (∃! x : Bool, x=true) ∧ ¬ ∃ x : Bool, False ∧ x=true := by
  exact ⟨⟨true,rfl,fun _ h => h⟩,fun ⟨_,h,_⟩ => h⟩

-- Image and preimage describe the consequences of stipulated contacts.
-- Neither is an observation, and no actual contact is selected here.
def After {X Y : Type*} (R : X → Y → Prop) (A : X → Prop) (y : Y) : Prop :=
  ∃ x,A x ∧ R x y

def Before {X Y : Type*} (R : X → Y → Prop) (P : Y → Prop) (x : X) : Prop :=
  ∃ y,R x y ∧ P y

theorem after_sound {X Y : Type*} (R : X → Y → Prop)
    (A B : X → Prop) (h : Sound A B) : Sound (After R A) (After R B) := by
  rintro y ⟨x,hx,hr⟩
  exact ⟨x,h x hx,hr⟩

theorem excluded_after_iff_before {X Y : Type*} (R : X → Y → Prop)
    (A : X → Prop) (P : Y → Prop) :
    Excluded (After R A) P ↔ Excluded A (Before R P) := by
  constructor
  · rintro h ⟨x,hx,y,hr,hp⟩
    exact h ⟨y,⟨x,hx,hr⟩,hp⟩
  · rintro h ⟨y,⟨x,hx,hr⟩,hp⟩
    exact h ⟨x,hx,y,hr,hp⟩

theorem exclusion_after_composition {X Y Z : Type*}
    (R : X → Y → Prop) (S : Y → Z → Prop) (A : X → Prop) (P : Z → Prop) :
    Excluded (After S (After R A)) P ↔ Excluded A (Before R (Before S P)) :=
  (excluded_after_iff_before S (After R A) P).trans
    (excluded_after_iff_before R A (Before S P))

theorem preserved_constraint {X Y : Type*} (R : X → Y → Prop)
    (A : X → Prop) (B : Y → Prop) (h : ∀ x y,A x → R x y → B y) :
    Sound (After R A) B := by
  rintro y ⟨x,hx,hr⟩
  exact h x y hx hr

-- A joint physical constraint can be lost by projecting its pieces
-- independently. Matching observations need not preserve conjunction.
theorem joint_image_subset {X Y : Type*} (R : X → Y → Prop)
    (A B : X → Prop) (y : Y) (h : After R (fun x => A x ∧ B x) y) :
    After R A y ∧ After R B y := by
  obtain ⟨x,hx,hr⟩ := h
  exact ⟨⟨x,hx.1,hr⟩,⟨x,hx.2,hr⟩⟩

theorem joint_image_eq_if_unique_predecessor {X Y : Type*} (R : X → Y → Prop)
    (A B : X → Prop) (y : Y) (h : ∀ x z,R x y → R z y → x=z) :
    After R (fun x => A x ∧ B x) y ↔ After R A y ∧ After R B y := by
  constructor
  · exact joint_image_subset R A B y
  · rintro ⟨⟨x,hx,hr⟩,⟨z,hz,hs⟩⟩
    have he := h x z hr hs
    exact ⟨x,⟨hx,he ▸ hz⟩,hr⟩

theorem projected_constraints_strict :
    After (fun (_ : Bool) (_ : Unit) => True) (fun x => x=true) () ∧
    After (fun (_ : Bool) (_ : Unit) => True) (fun x => x=false) () ∧
    ¬ After (fun (_ : Bool) (_ : Unit) => True)
      (fun x => x=true ∧ x=false) () := by
  refine ⟨⟨true,rfl,trivial⟩,⟨false,rfl,trivial⟩,?_⟩
  rintro ⟨x,⟨h,k⟩,_⟩
  rw [h] at k
  cases k

-- Two hidden configurations, same chosen reading, different physical
-- constraint on the next contact (in a stipulated resource model).
def receive (s : Bool × Bool) (t : Bool × Bool) : Prop :=
  s.1=false ∧ s.2=false ∧ t=(true,false)

def release (s : Bool × Bool) (t : Bool × Bool) : Prop :=
  s=(true,false) ∧ t=(false,false)

theorem hidden_constraint :
    (fun s : Bool × Bool => s.2) (false,false) =
      (fun s : Bool × Bool => s.2) (true,false) ∧
    (∃ t,receive (false,false) t) ∧
    ¬ ∃ t,receive (true,false) t := by
  refine ⟨rfl,⟨(true,false),rfl,rfl,rfl⟩,?_⟩
  rintro ⟨t,h,_,_⟩
  cases h

theorem performed_contact_excludes_repetition (t : Bool × Bool)
    (h : receive (false,false) t) : ¬ ∃ u,receive t u := by
  rw [h.2.2]
  rintro ⟨u,h,_,_⟩
  cases h

theorem exclusion_can_change (t : Bool × Bool)
    (h : receive (false,false) t) :
    ∃ u,release t u ∧ ∃ v,receive u v := by
  rw [h.2.2]
  exact ⟨(false,false),⟨rfl,rfl⟩,⟨(true,false),rfl,rfl,rfl⟩⟩

#print axioms sound_exclusion
#print axioms joint_constraints_sound
#print axioms excluded_by_consequence
#print axioms more_constraints_preserve_exclusion
#print axioms sole_survivor_given_actual
#print axioms sole_candidate_not_actual
#print axioms after_sound
#print axioms excluded_after_iff_before
#print axioms exclusion_after_composition
#print axioms preserved_constraint
#print axioms joint_image_subset
#print axioms joint_image_eq_if_unique_predecessor
#print axioms projected_constraints_strict
#print axioms hidden_constraint
#print axioms performed_contact_excludes_repetition
#print axioms exclusion_can_change

end ConsequenceExclusion
end GTRCM
