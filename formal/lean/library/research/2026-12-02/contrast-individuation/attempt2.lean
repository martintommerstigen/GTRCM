import GTRCM.DynamicAccess
namespace GTRCM
namespace ContrastIndividuation

-- X is an already represented comparison domain. Not ontological stuff.
-- D records a specified operative contrast; its absence is not a claim
-- of physical identity, nor proof of the impossibility of other contacts.
def Same {X : Type*} (D : X → X → Prop) (x y : X) : Prop :=
  ∀ z, D x z ↔ D y z

def profileSetoid {X : Type*} (D : X → X → Prop) : Setoid X where
  r := Same D
  iseqv := ⟨fun _ _ => Iff.rfl, fun h z => (h z).symm,
    fun h k z => (h z).trans (k z)⟩

def role {X : Type*} (D : X → X → Prop) (x : X) : Quotient (profileSetoid D) :=
  Quotient.mk _ x

theorem role_eq_iff {X : Type*} (D : X → X → Prop) (x y : X) :
    role D x = role D y ↔ Same D x y :=
  ⟨fun h => Quotient.exact h, fun h => @Quotient.sound X (profileSetoid D) x y h⟩

theorem contrast_separates {X : Type*} (D : X → X → Prop)
    (hir : ∀ x, ¬ D x x) (x y : X) (h : D x y) :
    role D x ≠ role D y := by
  intro he
  exact hir y (((role_eq_iff D x y).mp he y).mp h)

theorem uniform_has_no_distinct_roles {X : Type*} (D : X → X → Prop)
    (h : ∀ x y, ¬ D x y) : Subsingleton (Quotient (profileSetoid D)) := by
  constructor
  intro a b
  induction a using Quotient.inductionOn with
  | _ x =>
    induction b using Quotient.inductionOn with
    | _ y =>
      apply Quotient.sound
      intro z
      exact ⟨fun hx => (h x z hx).elim, fun hy => (h y z hy).elim⟩

theorem no_contrast_iff_no_distinct_roles {X : Type*} (D : X → X → Prop)
    (hir : ∀ x, ¬ D x x) :
    (∀ x y, ¬ D x y) ↔ Subsingleton (Quotient (profileSetoid D)) := by
  constructor
  · exact uniform_has_no_distinct_roles D
  · intro h x y hd
    exact contrast_separates D hir x y hd (h.allEq _ _)

-- Without any contrast even the number of represented candidates is
-- not recoverable; the quotient being subsingleton is not "one body".
theorem uniform_no_injective_label {X Y : Type*} (D : X → X → Prop)
    (h : ∀ x y, ¬ D x y) (x y : X) (hne : x ≠ y)
    (f : Quotient (profileSetoid D) → Y) :
    f (role D x)=f (role D y) ∧ ¬ Function.Injective (fun z => f (role D z)) := by
  have hsub := uniform_has_no_distinct_roles D h
  have he : f (role D x)=f (role D y) := congrArg f (hsub.allEq _ _)
  exact ⟨he,fun hi => hne (hi he)⟩

-- Negative evidence and completed equality are separate.
theorem profile_same_implies_no_direct {X : Type*} (D : X → X → Prop)
    (hir : ∀ x, ¬ D x x) (x y : X) (h : Same D x y) : ¬ D x y :=
  fun hd => hir y ((h y).mp hd)

def Cotrans {X : Type*} (D : X → X → Prop) : Prop :=
  ∀ x y z, D x z → D x y ∨ D y z

theorem absence_trans_iff_cotrans {X : Type*} (D : X → X → Prop) :
    (∀ x y z, ¬ D x y → ¬ D y z → ¬ D x z) ↔ Cotrans D := by
  classical
  constructor
  · intro h x y z hxz
    by_cases hxy : D x y
    · exact Or.inl hxy
    · by_cases hyz : D y z
      · exact Or.inr hyz
      · exact (h x y z hxy hyz hxz).elim
  · intro h x y z hxy hyz hxz
    exact (h x y z hxz).elim hxy hyz

theorem cotrans_absence_profile {X : Type*} (D : X → X → Prop)
    (hir : ∀ x, ¬ D x x) (hs : ∀ x y, D x y → D y x)
    (hc : Cotrans D) (x y : X) :
    (¬ D x y) ↔ Same D x y := by
  constructor
  · intro h z
    constructor
    · intro hx
      exact (hc x y z hx).resolve_left h
    · intro hy
      exact (hc y x z hy).resolve_left (fun hyx => h (hs y x hyx))
  · exact profile_same_implies_no_direct D hir x y

-- Three candidates: a and b are directly contrasted, c has no
-- documented edge. Absence cannot be substituted for equality.
inductive Mark where | a | b | c deriving DecidableEq

def edge : Mark → Mark → Prop
  | .a,.b => True
  | .b,.a => True
  | _,_ => False

theorem missing_edge_counterexample :
    ¬ edge Mark.a Mark.c ∧ ¬ edge Mark.c Mark.b ∧ edge Mark.a Mark.b := by
  simp [edge]

theorem missing_edge_not_identity :
    ¬ edge Mark.a Mark.c ∧ ¬ Same edge Mark.a Mark.c := by
  refine ⟨by simp [edge],?_⟩
  intro h
  exact (h Mark.b).mp (by simp [edge])

-- A pair of contexts is represented with its provenance retained.
def Joint {X : Type*} (D E : X → X → Prop) (x y : X) : Prop :=
  Same D x y ∧ Same E x y

theorem joint_refines {X : Type*} (D E : X → X → Prop) (x y : X) :
    Joint D E x y → Same D x y := And.left

theorem joint_never_erases {X : Type*} (D E : X → X → Prop) (x y : X)
    (h : ¬ Same D x y) : ¬ Joint D E x y := fun hj => h hj.1

def otherEdge : Mark → Mark → Prop
  | .c,.b => True
  | .b,.c => True
  | _,_ => False

-- Forgetting which context supplied the contrast can erase a
-- previously available difference between contrast profiles.
theorem untagged_union_erases :
    ¬ Same edge Mark.a Mark.c ∧
    Same (fun x y => edge x y ∨ otherEdge x y) Mark.a Mark.c := by
  refine ⟨missing_edge_not_identity.2,?_⟩
  intro z
  cases z <;> simp [edge,otherEdge]

-- No absolute positive/negative side is selected by a binary cut.
def cut {X : Type*} (f : X → Prop) (x y : X) : Prop :=
  (f x ∧ ¬ f y) ∨ (¬ f x ∧ f y)

theorem cut_complement {X : Type*} (f : X → Prop) (x y : X) :
    cut f x y ↔ cut (fun x => ¬ f x) x y := by
  classical
  unfold cut
  tauto

theorem cut_contrast_nontrivial {X : Type*} (f : X → Prop) :
    (∃ x y, cut f x y) ↔ (∃ x, f x) ∧ (∃ y, ¬ f y) := by
  constructor
  · rintro ⟨x,y,h⟩
    rcases h with h|h
    · exact ⟨⟨x,h.1⟩,⟨y,h.2⟩⟩
    · exact ⟨⟨y,h.2⟩,⟨x,h.1⟩⟩
  · rintro ⟨⟨x,hx⟩,⟨y,hy⟩⟩
    exact ⟨x,y,Or.inl ⟨hx,hy⟩⟩

theorem cut_cotrans {X : Type*} (f : X → Prop) : Cotrans (cut f) := by
  classical
  intro x y z h
  unfold cut at *
  tauto

end ContrastIndividuation
end GTRCM
