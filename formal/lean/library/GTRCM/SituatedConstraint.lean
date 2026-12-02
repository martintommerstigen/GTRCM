import GTRCM.GainCapacity
namespace GTRCM
namespace SituatedConstraint

-- Two coordinates are selected aspects of one local comparison.
-- They are not postulated independent objects, nor all reality.
def L {X Y : Type*} (R : X → Y → Prop) (x : X) : Prop := ∃ y,R x y
def Rt {X Y : Type*} (R : X → Y → Prop) (y : Y) : Prop := ∃ x,R x y

-- Full recombination within the supported margins, not ontological
-- independence and not statistical independence.
def Rectangular {X Y : Type*} (R : X → Y → Prop) : Prop :=
  ∀ x y,L R x → Rt R y → R x y

def Obstruction {X Y : Type*} (R : X → Y → Prop) : Prop :=
  ∃ x x' y y',R x y ∧ R x' y' ∧ ¬ R x y'

theorem obstruction_excludes_rectangle {X Y : Type*} (R : X → Y → Prop)
    (h : Obstruction R) : ¬ Rectangular R := by
  rintro hr
  obtain ⟨x,x',y,y',ha,hb,hn⟩ := h
  exact hn (hr x y' ⟨y,ha⟩ ⟨x',hb⟩)

theorem not_rectangle_iff {X Y : Type*} (R : X → Y → Prop) :
    ¬ Rectangular R ↔ Obstruction R := by
  classical
  constructor
  · intro h
    by_contra hn
    apply h
    intro x y ⟨v,hv⟩ ⟨u,hu⟩
    by_contra he
    exact hn ⟨x,u,v,y,hv,hu,he⟩
  · exact obstruction_excludes_rectangle R

theorem rectangle_iff_factor {X Y : Type*} (R : X → Y → Prop) :
    Rectangular R ↔ ∀ x y,R x y ↔ L R x ∧ Rt R y := by
  constructor
  · intro h x y
    exact ⟨fun hr => ⟨⟨y,hr⟩,⟨x,hr⟩⟩,fun he => h x y he.1 he.2⟩
  · intro h x y hx hy
    exact (h x y).mpr ⟨hx,hy⟩

theorem rectangle_iff_rows {X Y : Type*} (R : X → Y → Prop) :
    Rectangular R ↔ ∀ x x',L R x → L R x' → ∀ y,R x y ↔ R x' y := by
  constructor
  · intro h x x' hx hx' y
    exact ⟨fun hr => h x' y hx' ⟨x,hr⟩,fun hr => h x y hx ⟨x',hr⟩⟩
  · intro h x y hx ⟨x',hr⟩
    exact (h x x' hx ⟨y,hr⟩ y).mpr hr

theorem rectangle_iff_columns {X Y : Type*} (R : X → Y → Prop) :
    Rectangular R ↔ ∀ y y',Rt R y → Rt R y' → ∀ x,R x y ↔ R x y' := by
  constructor
  · intro h y y' hy hy' x
    exact ⟨fun hr => h x y' ⟨y,hr⟩ hy',fun hr => h x y ⟨y',hr⟩ hy⟩
  · intro h x y ⟨y',hr⟩ hy
    exact (h y y' hy ⟨x,hr⟩ x).mpr hr

-- Logical reciprocal conditioning, not causal influence in reverse.
theorem reciprocal_obstruction {X Y : Type*} (R : X → Y → Prop) :
    Obstruction R ↔ Obstruction (fun y x => R x y) := by
  constructor <;> rintro ⟨x,x',y,y',ha,hb,hn⟩
  · exact ⟨y',y,x',x,hb,ha,hn⟩
  · exact ⟨y',y,x',x,hb,ha,hn⟩

-- An admissible pairing with a forbidden replacement witnesses
-- a distinction in consequences on both supported margins.
theorem obstruction_two_directions {X Y : Type*} (R : X → Y → Prop)
    (h : Obstruction R) :
    (∃ x x' y,L R x ∧ L R x' ∧ R x' y ∧ ¬ R x y) ∧
    (∃ y y' x,Rt R y ∧ Rt R y' ∧ R x y ∧ ¬ R x y') := by
  obtain ⟨x,x',y,y',ha,hb,hn⟩ := h
  exact ⟨⟨x,x',y',⟨y,ha⟩,⟨y',hb⟩,hb,hn⟩,
    ⟨y,y',x,⟨x,ha⟩,⟨x',hb⟩,ha,hn⟩⟩

-- Constraint-level dependence can survive arbitrary relabeling.
theorem obstruction_transport {X Y U V : Type*} (R : X → Y → Prop)
    (S : U → V → Prop) (f : X → U) (g : Y → V)
    (h : ∀ x y,R x y ↔ S (f x) (g y)) :
    Obstruction R → Obstruction S := by
  rintro ⟨x,x',y,y',ha,hb,hn⟩
  exact ⟨f x,f x',g y,g y',(h x y).mp ha,(h x' y').mp hb,
    fun hs => hn ((h x y').mpr hs)⟩

-- H labels historically situated conditions, not a global archive.
def Union {H X Y : Type*} (C : H → X → Y → Prop) (x : X) (y : Y) : Prop :=
  ∃ h,C h x y

theorem situated_subset {H X Y : Type*} (C : H → X → Y → Prop)
    (h : H) (x : X) (y : Y) (hc : C h x y) : Union C x y := ⟨h,hc⟩

-- One known history can exclude a joint outcome even when every
-- separate coordinate and even the unconditioned pair is supported.
theorem history_joint_exclusion {H X Y : Type*} (C : H → X → Y → Prop)
    (h k : H) (x x' : X) (y y' : Y)
    (ha : C h x y') (hb : C h x' y) (hc : C k x y)
    (hn : ¬ C h x y) :
    L (C h) x ∧ Rt (C h) y ∧ Union C x y ∧ ¬ C h x y ∧
      Obstruction (C h) :=
  ⟨⟨y',ha⟩,⟨x',hb⟩,⟨k,hc⟩,hn,⟨x,x',y',y,ha,hb,hn⟩⟩

-- Actual history selected by separate evidence; no inference of JA
-- from existence of a compatible mathematical candidate.
theorem actual_history_sound {H X Y : Type*} (C : H → X → Y → Prop)
    (A : X → Y → Prop) (h : H)
    (hs : ∀ x y,A x y → C h x y) (x : X) (y : Y)
    (hn : ¬ C h x y) : ¬ A x y :=
  fun ha => hn (hs x y ha)

-- A nontrivial compatibility relation with fully supported margins.
abbrev parity (h x y : Bool) : Prop := (x != y)=h

theorem parity_margins (h : Bool) :
    (∀ x,L (parity h) x) ∧ (∀ y,Rt (parity h) y) := by
  cases h <;> constructor <;> intro v <;> cases v <;>
    first | exact ⟨false,by decide⟩ | exact ⟨true,by decide⟩

theorem parity_union (x y : Bool) : Union parity x y := ⟨x != y,rfl⟩

theorem parity_not_rectangle (h : Bool) : Obstruction (parity h) := by
  cases h
  · exact ⟨false,true,false,true,by decide,by decide,by decide⟩
  · exact ⟨false,true,true,false,by decide,by decide,by decide⟩

theorem parity_no_common_pair (x y : Bool) :
    ¬ (parity false x y ∧ parity true x y) := by
  cases x <;> cases y <;> decide

theorem parity_history_not_unique (h : Bool) :
    ∃ x y x' y',parity h x y ∧ parity h x' y' ∧ x≠x' := by
  cases h
  · exact ⟨false,false,true,true,by decide,by decide,by decide⟩
  · exact ⟨false,true,true,false,by decide,by decide,by decide⟩

-- All pairwise margins of the three-aspect parity relation are full,
-- yet certain triples are impossible. Pairwise effective independence
-- is not a proof of joint independence.
theorem parity_pairwise_full :
    (∀ h x,∃ y,parity h x y) ∧ (∀ h y,∃ x,parity h x y) ∧
      (∀ x y,∃ h,parity h x y) := by
  exact ⟨fun h => (parity_margins h).1,fun h => (parity_margins h).2,parity_union⟩

theorem parity_triple_excluded : ¬ parity true false false := by decide

#print axioms obstruction_excludes_rectangle
#print axioms not_rectangle_iff
#print axioms rectangle_iff_factor
#print axioms rectangle_iff_rows
#print axioms rectangle_iff_columns
#print axioms reciprocal_obstruction
#print axioms obstruction_two_directions
#print axioms obstruction_transport
#print axioms situated_subset
#print axioms history_joint_exclusion
#print axioms actual_history_sound
#print axioms parity_margins
#print axioms parity_union
#print axioms parity_not_rectangle
#print axioms parity_no_common_pair
#print axioms parity_history_not_unique
#print axioms parity_pairwise_full
#print axioms parity_triple_excluded

end SituatedConstraint
end GTRCM
