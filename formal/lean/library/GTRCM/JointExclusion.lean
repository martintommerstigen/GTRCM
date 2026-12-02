import GTRCM.ContactScope
namespace GTRCM
namespace JointExclusion

-- A selected family of comparison regimes, not a universal carrier.
-- Edge and R are represented compatibility requirements, not all reality.
variable {I : Type*} {X : I → Type*}

def Supported (E : I → I → Prop) (R : ∀ i j, X i → X j → Prop)
    (A : ∀ i, X i → Prop) : Prop :=
  ∀ i x, A i x → ∀ j, E i j → ∃ y, A j y ∧ R i j x y

def Within (A B : ∀ i, X i → Prop) : Prop :=
  ∀ i x, A i x → B i x

def Survives (E : I → I → Prop) (R : ∀ i j, X i → X j → Prop)
    (B : ∀ i, X i → Prop) (i : I) (x : X i) : Prop :=
  ∃ A : ∀ j, X j → Prop, Within A B ∧ Supported E R A ∧ A i x

theorem survivors_within (E : I → I → Prop) (R : ∀ i j, X i → X j → Prop)
    (B : ∀ i, X i → Prop) : Within (Survives E R B) B := by
  rintro i x ⟨A,hb,_,hx⟩
  exact hb i x hx

theorem survivors_supported (E : I → I → Prop) (R : ∀ i j, X i → X j → Prop)
    (B : ∀ i, X i → Prop) : Supported E R (Survives E R B) := by
  rintro i x ⟨A,hb,hs,hx⟩ j he
  obtain ⟨y,hy,hr⟩ := hs i x hx j he
  exact ⟨y,⟨A,hb,hs,hy⟩,hr⟩

theorem greatest_supported (E : I → I → Prop) (R : ∀ i j, X i → X j → Prop)
    (A B : ∀ i, X i → Prop) (hb : Within A B) (hs : Supported E R A) :
    Within A (Survives E R B) := fun _ _ hx => ⟨A,hb,hs,hx⟩

theorem survivor_unfold (E : I → I → Prop) (R : ∀ i j, X i → X j → Prop)
    (B : ∀ i, X i → Prop) (i : I) (x : X i) :
    Survives E R B i x ↔ B i x ∧
      ∀ j,E i j → ∃ y,Survives E R B j y ∧ R i j x y := by
  constructor
  · intro h
    exact ⟨survivors_within E R B i x h,survivors_supported E R B i x h⟩
  · intro h
    let A : ∀ j,X j → Prop := fun j y =>
      Survives E R B j y ∨ ∃ e : i=j, (e ▸ x) = y
    have hb : Within A B := by
      intro j y hy
      rcases hy with hy|⟨e,hy⟩
      · exact survivors_within E R B j y hy
      · cases e
        cases hy
        exact h.1
    have hs : Supported E R A := by
      intro j y hy k he
      rcases hy with hy|⟨e,hy⟩
      · obtain ⟨z,hz,hr⟩ := survivors_supported E R B j y hy k he
        exact ⟨z,Or.inl hz,hr⟩
      · cases e
        cases hy
        obtain ⟨z,hz,hr⟩ := h.2 k he
        exact ⟨z,Or.inl hz,hr⟩
    exact ⟨A,hb,hs,Or.inr ⟨rfl,rfl⟩⟩

theorem more_restrictions_fewer_survivors
    (E : I → I → Prop) (R : ∀ i j, X i → X j → Prop)
    (B C : ∀ i,X i → Prop) (h : Within C B) :
    Within (Survives E R C) (Survives E R B) := by
  rintro i x ⟨A,ha,hs,hx⟩
  exact ⟨A,fun j y hy => h j y (ha j y hy),hs,hx⟩

theorem more_contacts_fewer_survivors
    (E F : I → I → Prop) (R : ∀ i j,X i → X j → Prop)
    (B : ∀ i,X i → Prop) (h : ∀ i j,E i j → F i j) :
    Within (Survives F R B) (Survives E R B) := by
  rintro i x ⟨A,hb,hs,hx⟩
  exact ⟨A,hb,fun j y hy k he => hs j y hy k (h j k he),hx⟩

-- A joint assignment is an EXTRA comparison hypothesis, not ontology.
def Joint (E : I → I → Prop) (R : ∀ i j,X i → X j → Prop)
    (B : ∀ i,X i → Prop) (f : ∀ i,X i) : Prop :=
  (∀ i,B i (f i)) ∧ ∀ i j,E i j → R i j (f i) (f j)

theorem joint_survives (E : I → I → Prop) (R : ∀ i j,X i → X j → Prop)
    (B : ∀ i,X i → Prop) (f : ∀ i,X i) (h : Joint E R B f) :
    ∀ i,Survives E R B i (f i) := by
  intro i
  refine ⟨fun j y => y=f j,?_,?_,rfl⟩
  · intro j y hy
    rw [hy]
    exact h.1 j
  · intro j y hy k he
    rw [hy]
    exact ⟨f k,rfl,h.2 j k he⟩

theorem local_exclusion_excludes_joint
    (E : I → I → Prop) (R : ∀ i j,X i → X j → Prop)
    (B : ∀ i,X i → Prop) (i : I) (x : X i)
    (h : ¬ Survives E R B i x) :
    ¬ ∃ f : ∀ j,X j,Joint E R B f ∧ f i=x := by
  rintro ⟨f,hf,he⟩
  exact h (he ▸ joint_survives E R B f hf i)

theorem empty_local_excludes_joint
    (E : I → I → Prop) (R : ∀ i j,X i → X j → Prop)
    (B : ∀ i,X i → Prop) (i : I)
    (h : ∀ x,¬ Survives E R B i x) :
    ¬ ∃ f : ∀ j,X j,Joint E R B f := by
  rintro ⟨f,hf⟩
  exact h (f i) (joint_survives E R B f hf i)

-- Exact finite triangle elimination. No chosen first event.
def Triangle {A B C : Type*} (R : A → B → Prop)
    (S : B → C → Prop) (T : C → A → Prop) : Prop :=
  ∃ a b c,R a b ∧ S b c ∧ T c a

theorem triangle_rotate {A B C : Type*} (R : A → B → Prop)
    (S : B → C → Prop) (T : C → A → Prop) :
    Triangle R S T ↔ Triangle S T R := by
  constructor
  · rintro ⟨a,b,c,hr,hs,ht⟩
    exact ⟨b,c,a,hs,ht,hr⟩
  · rintro ⟨b,c,a,hs,ht,hr⟩
    exact ⟨a,b,c,hr,hs,ht⟩

theorem triangle_eliminate {A B C : Type*} (R : A → B → Prop)
    (S : B → C → Prop) (T : C → A → Prop) :
    Triangle R S T ↔ ∃ a c,ContactScope.Chain R S a c ∧ T c a := by
  constructor
  · rintro ⟨a,b,c,hr,hs,ht⟩
    exact ⟨a,c,⟨b,hr,hs⟩,ht⟩
  · rintro ⟨a,c,⟨b,hr,hs⟩,ht⟩
    exact ⟨a,b,c,hr,hs,ht⟩

theorem triangle_excluded_by_composition {A B C : Type*}
    (R : A → B → Prop) (S : B → C → Prop) (T : C → A → Prop)
    (h : ∀ a c,ContactScope.Chain R S a c → ¬ T c a) :
    ¬ Triangle R S T := by
  intro he
  obtain ⟨a,c,hrs,ht⟩ := (triangle_eliminate R S T).mp he
  exact h a c hrs ht

-- Every local candidate has support in the odd triangle, yet no
-- simultaneous context-independent assignment exists.
def edges (i j : Fin 3) : Prop := i ≠ j
def differ (_i _j : Fin 3) (x y : Bool) : Prop := x ≠ y

theorem odd_all_survive :
    ∀ i : Fin 3,∀ x : Bool,
      Survives edges differ (fun _ _ => True) i x := by
  intro i x
  refine ⟨fun _ _ => True,fun _ _ _ => trivial,?_,trivial⟩
  intro j y _ k _
  exact ⟨!y,trivial,by unfold differ; cases y <;> decide⟩

theorem odd_no_joint :
    ¬ ∃ f : Fin 3 → Bool,Joint edges differ (fun _ _ => True) f := by
  rintro ⟨f,h⟩
  have h01 := h.2 0 1 (by unfold edges; decide : edges 0 1)
  have h12 := h.2 1 2 (by unfold edges; decide : edges 1 2)
  have h20 := h.2 2 0 (by unfold edges; decide : edges 2 0)
  unfold differ at *
  cases h0 : f 0 <;> cases h1 : f 1 <;> cases h2 : f 2 <;>
    simp_all

-- A family of independent spokes, conditional on a shared local
-- occurrence. Constructively a joint witness yields individual support;
-- the reverse for arbitrary index types uses classical choice.
theorem star_joint_implies_support {A J : Type*} {Y : J → Type*}
    (R : ∀ j,A → Y j → Prop) (B : ∀ j,Y j → Prop)
    (a : A) (h : ∃ f : ∀ j,Y j,∀ j,B j (f j) ∧ R j a (f j)) :
    ∀ j,∃ y,B j y ∧ R j a y := by
  obtain ⟨f,hf⟩ := h
  exact fun j => ⟨f j,hf j⟩

theorem star_support_implies_joint {A J : Type*} {Y : J → Type*}
    (R : ∀ j,A → Y j → Prop) (B : ∀ j,Y j → Prop)
    (a : A) (h : ∀ j,∃ y,B j y ∧ R j a y) :
    ∃ f : ∀ j,Y j,∀ j,B j (f j) ∧ R j a (f j) := by
  classical
  exact ⟨fun j => Classical.choose (h j),fun j => Classical.choose_spec (h j)⟩


-- Finite rounds of constraint elimination are sound, but need not
-- reach the greatest supported family on infinite branching domains.
def prune (E : I → I → Prop) (R : ∀ i j,X i → X j → Prop)
    (B : ∀ i,X i → Prop) : ℕ → (∀ i,X i → Prop)
  | 0 => B
  | n+1 => fun i x => B i x ∧ ∀ j,E i j →
      ∃ y,prune E R B n j y ∧ R i j x y

theorem supported_survives_each_prune
    (E : I → I → Prop) (R : ∀ i j,X i → X j → Prop)
    (B A : ∀ i,X i → Prop) (hb : Within A B) (hs : Supported E R A)
    (n : ℕ) : Within A (prune E R B n) := by
  induction n with
  | zero => exact hb
  | succ n ih =>
    intro i x hx
    refine ⟨hb i x hx,?_⟩
    intro j he
    obtain ⟨y,hy,hr⟩ := hs i x hx j he
    exact ⟨y,ih j y hy,hr⟩

theorem prune_exclusion_sound
    (E : I → I → Prop) (R : ∀ i j,X i → X j → Prop)
    (B : ∀ i,X i → Prop) (n : ℕ) (i : I) (x : X i)
    (h : ¬ prune E R B n i x) : ¬ Survives E R B i x := by
  intro he
  exact h (supported_survives_each_prune E R B _
    (survivors_within E R B) (survivors_supported E R B) n i x he)

def descending (_i _j : Unit) : Option ℕ → Option ℕ → Prop
  | none, some _ => True
  | some a, some b => b<a
  | _,_ => False

theorem descending_finite (n k : ℕ) (h : n≤k) :
    prune (fun (_ _ : Unit) => True) descending (fun _ _ => True) n () (some k) := by
  induction n generalizing k with
  | zero => trivial
  | succ n ih =>
    refine ⟨trivial,?_⟩
    intro j _
    exact ⟨some n,ih n (Nat.le_refl _),by change n<k; omega⟩

theorem descending_root_every_finite (n : ℕ) :
    prune (fun (_ _ : Unit) => True) descending (fun _ _ => True) n () none := by
  cases n with
  | zero => trivial
  | succ n =>
    exact ⟨trivial,fun _ _ => ⟨some n,descending_finite n n (Nat.le_refl _),trivial⟩⟩

theorem descending_no_supported_nat (A : Unit → Option ℕ → Prop)
    (h : Supported (fun _ _ => True) descending A) (k : ℕ) :
    ¬ A () (some k) := by
  induction k using Nat.strong_induction_on with
  | h k ih =>
    intro hk
    obtain ⟨y,hy,hr⟩ := h () (some k) hk () trivial
    cases y with
    | none => exact hr
    | some m => exact ih m hr hy

theorem descending_root_not_survivor :
    ¬ Survives (fun (_ _ : Unit) => True) descending (fun _ _ => True) () none := by
  rintro ⟨A,_,hs,ha⟩
  obtain ⟨y,hy,hr⟩ := hs () none ha () trivial
  cases y with
  | none => exact hr
  | some k => exact descending_no_supported_nat A hs k hy

#print axioms survivors_within
#print axioms survivors_supported
#print axioms greatest_supported
#print axioms survivor_unfold
#print axioms more_restrictions_fewer_survivors
#print axioms more_contacts_fewer_survivors
#print axioms joint_survives
#print axioms local_exclusion_excludes_joint
#print axioms empty_local_excludes_joint
#print axioms triangle_rotate
#print axioms triangle_eliminate
#print axioms triangle_excluded_by_composition
#print axioms odd_all_survive
#print axioms odd_no_joint
#print axioms star_joint_implies_support
#print axioms star_support_implies_joint
#print axioms supported_survives_each_prune
#print axioms prune_exclusion_sound
#print axioms descending_finite
#print axioms descending_root_every_finite
#print axioms descending_no_supported_nat
#print axioms descending_root_not_survivor

end JointExclusion
end GTRCM

