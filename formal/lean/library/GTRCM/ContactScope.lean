import GTRCM.ShearExclusion
namespace GTRCM
namespace ContactScope
open ConsequenceExclusion

-- X,Y are separately chosen comparison domains; neither represents
-- all existence. R is a stipulated joint contact constraint.
def Accessible {X Y : Type*} (R : X → Y → Prop) (x : X) : Prop :=
  ∃ y, R x y

def PullBound {X Y : Type*} (R : X → Y → Prop) (Q : Y → Prop) (x : X) : Prop :=
  ∀ y, R x y → Q y

-- Exact relational adjunction, with no totality, metric or clock.
theorem transport_iff {X Y : Type*} (R : X → Y → Prop)
    (A : X → Prop) (Q : Y → Prop) :
    Sound (After R A) Q ↔ Sound A (PullBound R Q) := by
  constructor
  · intro h x hx y hr
    exact h y ⟨x,hx,hr⟩
  · rintro h y ⟨x,hx,hr⟩
    exact h x hx y hr

theorem pulled_bound_largest {X Y : Type*} (R : X → Y → Prop)
    (Q : Y → Prop) (A : X → Prop) (h : Sound (After R A) Q) :
    Sound A (PullBound R Q) := (transport_iff R A Q).mp h

theorem pullbound_sound {X Y : Type*} (R : X → Y → Prop) (Q : Y → Prop) :
    Sound (After R (PullBound R Q)) Q :=
  (transport_iff R _ Q).mpr (fun _ h => h)

theorem no_contact_satisfies_every_bound {X Y : Type*} (R : X → Y → Prop)
    (x : X) (h : ¬ Accessible R x) (Q : Y → Prop) :
    PullBound R Q x := fun y hr => (h ⟨y,hr⟩).elim

theorem impossible_target_iff_no_contact {X Y : Type*} (R : X → Y → Prop)
    (x : X) : PullBound R (fun _ => False) x ↔ ¬ Accessible R x := by
  constructor
  · rintro h ⟨y,hr⟩
    exact h y hr
  · exact fun h => no_contact_satisfies_every_bound R x h _

-- A physical target exclusion cannot by itself deny the source.
theorem contact_exclusion_only {X Y : Type*} (R : X → Y → Prop)
    (A : X → Prop) (h : Excluded (After R A) (fun _ => True)) (x : X)
    (hx : A x) : ¬ Accessible R x := by
  rintro ⟨y,hr⟩
  exact h ⟨y,⟨x,hx,hr⟩,trivial⟩

theorem source_exclusion_with_coverage {X Y : Type*} (R : X → Y → Prop)
    (A : X → Prop) (h : Excluded (After R A) (fun _ => True))
    (cover : ∀ x,A x → Accessible R x) : ¬ ∃ x,A x := by
  rintro ⟨x,hx⟩
  exact contact_exclusion_only R A h x hx (cover x hx)

theorem no_target_not_no_source :
    (∃ _x : Unit,True) ∧
    Excluded (After (fun (_ : Unit) (_ : Unit) => False) (fun _ => True))
      (fun _ => True) := by
  exact ⟨⟨(),trivial⟩,fun ⟨_,⟨_,_,hr⟩,_⟩ => hr⟩

-- Adding restrictions to a bridge may destroy access, not existence.
theorem restrictive_bridge_preserves_exclusion {X Y : Type*}
    (R S : X → Y → Prop) (h : ∀ x y,S x y → R x y)
    (A : X → Prop) (P : Y → Prop) (he : Excluded (After R A) P) :
    Excluded (After S A) P := by
  rintro ⟨y,⟨x,hx,hs⟩,hp⟩
  exact he ⟨y,⟨x,hx,h x y hs⟩,hp⟩

theorem bridge_weakening_pullbound {X Y : Type*}
    (R S : X → Y → Prop) (h : ∀ x y,S x y → R x y)
    (Q : Y → Prop) (x : X) (hx : PullBound R Q x) :
    PullBound S Q x := fun y hs => hx y (h x y hs)

-- A target bound propagates over an actual represented chain of
-- contacts, not by assuming that all domains share a law.
def Chain {X Y Z : Type*} (R : X → Y → Prop) (S : Y → Z → Prop)
    (x : X) (z : Z) := ∃ y,R x y ∧ S y z

theorem pullbound_chain {X Y Z : Type*} (R : X → Y → Prop)
    (S : Y → Z → Prop) (Q : Z → Prop) (x : X) :
    PullBound (Chain R S) Q x ↔ PullBound R (PullBound S Q) x := by
  constructor
  · intro h y hr z hs
    exact h z ⟨y,hr,hs⟩
  · rintro h z ⟨y,hr,hs⟩
    exact h y hr z hs

theorem mediated_access_iff {X Y Z : Type*} (R : X → Y → Prop)
    (S : Y → Z → Prop) (x : X) :
    Accessible (Chain R S) x ↔ ∃ y,R x y ∧ Accessible S y := by
  constructor
  · rintro ⟨z,y,hr,hs⟩
    exact ⟨y,hr,z,hs⟩
  · rintro ⟨y,hr,z,hs⟩
    exact ⟨z,y,hr,hs⟩

theorem no_first_bridge_no_mediation {X Y Z : Type*} (R : X → Y → Prop)
    (S : Y → Z → Prop) (x : X) (h : ¬ Accessible R x) :
    ¬ Accessible (Chain R S) x := by
  intro he
  obtain ⟨y,hr,_⟩ := (mediated_access_iff R S x).mp he
  exact h ⟨y,hr⟩

theorem direct_absence_not_mediated_absence :
    ¬ Accessible (fun (_ : Unit) (_ : Unit) => False) () ∧
    Accessible (Chain (fun (_ : Unit) (_ : Unit) => True)
      (fun (_ : Unit) (_ : Unit) => True)) () :=
  ⟨fun ⟨_,h⟩ => h,⟨(),(),trivial,trivial⟩⟩

-- Same physical consequences do not identify the source or
-- prove an uncontacted extension exists in nature.
theorem no_access_extension_same_consequences {X Y H : Type*}
    (R : X → Y → Prop) (A : X → Prop) (B : H → Prop) (y : Y) :
    After (fun (z : X ⊕ H) v => match z with
      | .inl x => R x v
      | .inr _ => False)
      (fun z => match z with | .inl x => A x | .inr h => B h) y
      ↔ After R A y := by
  constructor
  · rintro ⟨z,hz,hr⟩
    cases z with
    | inl x => exact ⟨x,hz,hr⟩
    | inr h => exact hr.elim
  · rintro ⟨x,hx,hr⟩
    exact ⟨Sum.inl x,hx,hr⟩

-- An explicit local birth does not imply a first occurrence of
-- the encompassing represented process. No global time postulate.
def Entry {X : Type*} (R : X → X → Prop) (P : X → Prop)
    (x y : X) : Prop := R x y ∧ ¬ P x ∧ P y

def NoFirst {X : Type*} (R : X → X → Prop) : Prop :=
  ∀ x,∃ y,R y x

theorem local_entry_has_predecessor {X : Type*} (R : X → X → Prop)
    (P : X → Prop) (x y : X) (h : Entry R P x y) :
    ∃ z,R z y ∧ ¬ P z := ⟨x,h.1,h.2.1⟩

theorem no_first_no_initial {X : Type*} (R : X → X → Prop)
    (h : NoFirst R) : ¬ ∃ x,∀ y,¬ R y x := by
  rintro ⟨x,hx⟩
  obtain ⟨y,hy⟩ := h x
  exact hx y hy

theorem local_entry_without_global_first :
    NoFirst (fun a b : ℤ => b=a+1) ∧
    Entry (fun a b : ℤ => b=a+1) (fun z => 0≤z) (-1) 0 ∧
    ¬ ∃ a : ℤ,∀ b : ℤ,¬ b=a-1 := by
  refine ⟨?_,?_,?_⟩
  · intro x
    exact ⟨x-1,by omega⟩
  · norm_num [Entry]
  · rintro ⟨a,h⟩
    exact h (a-1) rfl

-- A cyclic representation also has no first occurrence, so no-first
-- does not logically require an infinite metric past.
theorem cyclic_no_first_and_entry :
    NoFirst (fun a b : Bool => b=(!a)) ∧
    Entry (fun a b : Bool => b=(!a)) (fun b => b=true) false true := by
  constructor
  · intro b
    exact ⟨!b,by cases b <;> rfl⟩
  · exact ⟨rfl,by decide,rfl⟩

#print axioms transport_iff
#print axioms pulled_bound_largest
#print axioms pullbound_sound
#print axioms no_contact_satisfies_every_bound
#print axioms impossible_target_iff_no_contact
#print axioms contact_exclusion_only
#print axioms source_exclusion_with_coverage
#print axioms no_target_not_no_source
#print axioms restrictive_bridge_preserves_exclusion
#print axioms bridge_weakening_pullbound
#print axioms pullbound_chain
#print axioms mediated_access_iff
#print axioms no_first_bridge_no_mediation
#print axioms direct_absence_not_mediated_absence
#print axioms no_access_extension_same_consequences
#print axioms local_entry_has_predecessor
#print axioms no_first_no_initial
#print axioms local_entry_without_global_first
#print axioms cyclic_no_first_and_entry

end ContactScope
end GTRCM
