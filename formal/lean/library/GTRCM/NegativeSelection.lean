import GTRCM.NegativeBoundary
namespace GTRCM
namespace NegativeSelection

-- All carriers and comparisons are representations. R is a stipulated
-- admissibility relation, not a generator of physical JA.
def Covariant {X Y : Type*} (s : X → X) (t : Y → Y)
    (R : X → Y → Prop) : Prop :=
  ∀ x y, R x y → R (s x) (t y)

def Possible {X Y : Type*} (R : X → Y → Prop) (x : X) (P : Y → Prop) :=
  ∃ y, R x y ∧ P y

def Necessary {X Y : Type*} (R : X → Y → Prop) (x : X) (P : Y → Prop) :=
  ∀ y, R x y → P y

theorem fixed_input_closed {X Y : Type*} (s : X → X) (t : Y → Y)
    (R : X → Y → Prop) (h : Covariant s t R) (x : X) (hx : s x=x)
    (y : Y) (hy : R x y) : R x (t y) := by
  simpa only [hx] using h x y hy

theorem unique_no_asymmetry {X Y : Type*} (s : X → X) (t : Y → Y)
    (R : X → Y → Prop) (h : Covariant s t R) (x : X) (hx : s x=x)
    (y : Y) (hy : R x y) (hu : ∀ a b, R x a → R x b → a=b) :
    t y=y := hu _ _ (fixed_input_closed s t R h x hx y hy) hy

-- Exact uniqueness of the hidden state is unnecessary. Uniqueness
-- of the actually specified observable consequence is sufficient.
theorem unique_consequence_no_contrast {X Y Z : Type*}
    (s : X → X) (t : Y → Y) (R : X → Y → Prop)
    (h : Covariant s t R) (x : X) (hx : s x=x)
    (read : Y → Z) (hu : ∀ a b, R x a → R x b → read a=read b)
    (y : Y) (hy : R x y) : read (t y)=read y :=
  hu _ _ (fixed_input_closed s t R h x hx y hy) hy

theorem possible_reflected {X Y : Type*} (s : X → X) (t : Y → Y)
    (R : X → Y → Prop) (h : Covariant s t R) (x : X) (hx : s x=x)
    (P : Y → Prop) (ht : ∀ y, t (t y)=y)
    (hp : Possible R x P) : Possible R x (fun y => P (t y)) := by
  obtain ⟨y,hy,hp⟩ := hp
  exact ⟨t y,fixed_input_closed s t R h x hx y hy,by change P (t (t y)); rw [ht]; exact hp⟩

theorem possible_flip_iff {X Y : Type*} (s : X → X) (t : Y → Y)
    (R : X → Y → Prop) (h : Covariant s t R) (x : X) (hx : s x=x)
    (P : Y → Prop) (ht : ∀ y, t (t y)=y) :
    Possible R x P ↔ Possible R x (fun y => P (t y)) := by
  constructor
  · exact possible_reflected s t R h x hx P ht
  · intro hp
    obtain ⟨y,hy,hyP⟩ := hp
    exact ⟨t y,fixed_input_closed s t R h x hx y hy,hyP⟩

theorem necessary_flip_iff {X Y : Type*} (s : X → X) (t : Y → Y)
    (R : X → Y → Prop) (h : Covariant s t R) (x : X) (hx : s x=x)
    (P : Y → Prop) (ht : ∀ y, t (t y)=y) :
    Necessary R x P ↔ Necessary R x (fun y => P (t y)) := by
  constructor
  · intro hp y hy
    exact hp _ (fixed_input_closed s t R h x hx y hy)
  · intro hp y hy
    have he := hp _ (fixed_input_closed s t R h x hx y hy)
    change P (t (t y)) at he
    rwa [ht] at he

-- No preferred side can be necessary if some continuation exists
-- and the side is incompatible with its reflected counterpart.
theorem no_necessary_side {X Y : Type*} (s : X → X) (t : Y → Y)
    (R : X → Y → Prop) (h : Covariant s t R) (x : X) (hx : s x=x)
    (P : Y → Prop) (hc : ∀ y, P y → ¬ P (t y))
    (existsNext : ∃ y,R x y) : ¬ Necessary R x P := by
  rintro hp
  obtain ⟨y,hy⟩ := existsNext
  exact hc y (hp y hy) (hp _ (fixed_input_closed s t R h x hx y hy))

theorem asymmetric_possible_requires_alternative {X Y : Type*}
    (s : X → X) (t : Y → Y) (R : X → Y → Prop)
    (h : Covariant s t R) (x : X) (hx : s x=x)
    (P : Y → Prop) (hc : ∀ y, P y → ¬ P (t y))
    (hp : Possible R x P) : Possible R x (fun y => ¬ P y) := by
  obtain ⟨y,hy,hp⟩ := hp
  exact ⟨t y,fixed_input_closed s t R h x hx y hy,hc y hp⟩

theorem no_equivariant_selector {X Y : Type*} (s : X → X) (t : Y → Y)
    (R : X → Y → Prop) (x : X) (hx : s x=x)
    (hn : ∀ y, R x y → t y≠y) :
    ¬ ∃ f : X → Y, (∀ a,R a (f a)) ∧ (∀ a,f (s a)=t (f a)) := by
  rintro ⟨f,hf,he⟩
  apply hn (f x) (hf x)
  exact (he x).symm.trans (congrArg f hx)

-- Physical comparison is not a choice of an arbitrary mathematical P.
-- An invariant read makes every symmetry-related outcome indistinguishable.
theorem invariant_read_blind {Y T : Type*} (t : Y → Y)
    (read : T → Y → Prop) (h : ∀ k y,read k (t y) ↔ read k y)
    (y : Y) : NegativeBoundary.Blind read (t y) y :=
  fun k => h k y

theorem reflected_not_witnessed {Y T : Type*} (t : Y → Y)
    (read : T → Y → Prop) (h : ∀ k y,read k (t y) ↔ read k y)
    (y : Y) : ¬ NegativeBoundary.Witness read (t y) y :=
  NegativeBoundary.blind_excludes_witness _ _ _ (invariant_read_blind t read h y)

-- Relations compose covariantly without a selected event or a clock.
def thenRel {X Y Z : Type*} (R : X → Y → Prop) (S : Y → Z → Prop)
    (x : X) (z : Z) := ∃ y,R x y ∧ S y z

theorem composed_covariant {X Y Z : Type*} (s : X → X) (t : Y → Y) (u : Z → Z)
    (R : X → Y → Prop) (S : Y → Z → Prop)
    (hr : Covariant s t R) (hs : Covariant t u S) :
    Covariant s u (thenRel R S) := by
  rintro x z ⟨y,hy,hz⟩
  exact ⟨t y,hr x y hy,hs y z hz⟩

theorem composite_no_necessary_side {X Y Z : Type*}
    (s : X → X) (t : Y → Y) (u : Z → Z)
    (R : X → Y → Prop) (S : Y → Z → Prop)
    (hr : Covariant s t R) (hs : Covariant t u S) (x : X) (hx : s x=x)
    (P : Z → Prop) (hc : ∀ z,P z → ¬ P (u z))
    (he : ∃ z,thenRel R S x z) : ¬ Necessary (thenRel R S) x P :=
  no_necessary_side s u _ (composed_covariant s t u R S hr hs) x hx P hc he

-- No fixed outcome is possible here, but both asymmetric outcomes
-- are permitted. This does not select the physically actual one.
theorem symmetric_relation_asymmetric_outcomes :
    Covariant (id : Unit → Unit) Bool.not (fun _ _ => True) ∧
    (∀ y : Bool, Bool.not y ≠ y) ∧
    Possible (fun (_ : Unit) (_ : Bool) => True) () (fun y => y=true) ∧
    Possible (fun (_ : Unit) (_ : Bool) => True) () (fun y => y=false) := by
  refine ⟨fun _ _ _ => trivial,?_,⟨true,trivial,rfl⟩,⟨false,trivial,rfl⟩⟩
  intro y
  cases y <;> decide

-- Asymmetry of the outcome and distinguishability for a further
-- participant are logically separate even in this minimal model.
theorem asymmetric_outcomes_blind_reader :
    ¬ NegativeBoundary.Witness (fun (_ : Unit) (_ : Bool) => True) true false :=
  NegativeBoundary.blind_excludes_witness _ _ _ (fun _ => Iff.rfl)

#print axioms fixed_input_closed
#print axioms unique_no_asymmetry
#print axioms unique_consequence_no_contrast
#print axioms possible_reflected
#print axioms possible_flip_iff
#print axioms necessary_flip_iff
#print axioms no_necessary_side
#print axioms asymmetric_possible_requires_alternative
#print axioms no_equivariant_selector
#print axioms invariant_read_blind
#print axioms reflected_not_witnessed
#print axioms composed_covariant
#print axioms composite_no_necessary_side
#print axioms symmetric_relation_asymmetric_outcomes
#print axioms asymmetric_outcomes_blind_reader

end NegativeSelection
end GTRCM
