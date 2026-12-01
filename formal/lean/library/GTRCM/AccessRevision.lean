import GTRCM.CompressionDynamics

namespace GTRCM
namespace AccessRevision

-- The finite type refers only to a chosen represented preparation domain.
def depthSetoid {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (n : ℕ) : Setoid X where
  r := indistDepth obs act n
  iseqv := ⟨depth_refl obs act n,
    fun h => depth_symm obs act n _ _ h,
    fun h k => depth_trans obs act n _ _ _ h k⟩

def DepthQ {X A Y : Type*} (obs : X → Y) (act : A → X → X) (n : ℕ) :=
  Quotient (depthSetoid obs act n)

instance depthQFinite {X A Y : Type*} [Finite X]
    (obs : X → Y) (act : A → X → X) (n : ℕ) : Finite (DepthQ obs act n) :=
  Finite.of_surjective (Quotient.mk (depthSetoid obs act n)) Quotient.mk_surjective

noncomputable def classCount {X A Y : Type*} (obs : X → Y) (act : A → X → X) (n : ℕ) :=
  Nat.card (DepthQ obs act n)

def forgetDepth {X A Y : Type*} (obs : X → Y) (act : A → X → X) (n : ℕ) :
    DepthQ obs act (n+1) → DepthQ obs act n :=
  Quotient.map id (fun x y h => depth_mono obs act n x y h)

theorem forget_surjective {X A Y : Type*} (obs : X → Y) (act : A → X → X) (n : ℕ) :
    Function.Surjective (forgetDepth obs act n) := by
  intro q
  refine Quotient.inductionOn q ?_
  intro x
  exact ⟨Quotient.mk (depthSetoid obs act (n+1)) x,rfl⟩

theorem classes_bounded {X A Y : Type*} [Finite X]
    (obs : X → Y) (act : A → X → X) (n : ℕ) :
    classCount obs act n ≤ Nat.card X :=
  Nat.card_le_card_of_surjective (Quotient.mk (depthSetoid obs act n)) Quotient.mk_surjective

theorem classes_mono {X A Y : Type*} [Finite X]
    (obs : X → Y) (act : A → X → X) (n : ℕ) :
    classCount obs act n ≤ classCount obs act (n+1) :=
  Nat.card_le_card_of_surjective (forgetDepth obs act n) (forget_surjective obs act n)

theorem split_increases_classes {X A Y : Type*} [Finite X]
    (obs : X → Y) (act : A → X → X) (n : ℕ)
    (x y : X) (h : indistDepth obs act n x y)
    (hn : ¬ indistDepth obs act (n+1) x y) :
    classCount obs act n < classCount obs act (n+1) := by
  classical
  letI := Fintype.ofFinite (DepthQ obs act n)
  letI := Fintype.ofFinite (DepthQ obs act (n+1))
  have hnot : ¬ Function.Injective (forgetDepth obs act n) := by
    intro hi
    apply hn
    exact Quotient.exact (hi (show forgetDepth obs act n
      (Quotient.mk (depthSetoid obs act (n+1)) x) =
      forgetDepth obs act n (Quotient.mk (depthSetoid obs act (n+1)) y)
      from Quotient.sound h))
  unfold classCount
  rw [Nat.card_eq_fintype_card,Nat.card_eq_fintype_card]
  exact Fintype.card_lt_of_surjective_not_injective _ (forget_surjective obs act n) hnot

theorem equal_count_stable {X A Y : Type*} [Finite X]
    (obs : X → Y) (act : A → X → X) (n : ℕ)
    (h : classCount obs act n = classCount obs act (n+1)) :
    ∀ x y, indistDepth obs act n x y → indistDepth obs act (n+1) x y := by
  intro x y he
  by_contra hn
  have hh := split_increases_classes obs act n x y he hn
  omega

theorem stable_depth_complete {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (n : ℕ) (h : ∀ x y, indistDepth obs act n x y → indistDepth obs act (n+1) x y) :
    ∀ x y, indistDepth obs act n x y ↔ allDepth obs act x y := by
  intro x y
  refine ⟨?_,fun he => he n⟩
  intro he k
  by_cases hk : n ≤ k
  · obtain ⟨m,rfl⟩ := Nat.exists_eq_add_of_le hk
    exact stable_all obs act n h m x y he
  · have hle : k ≤ n := by omega
    apply (depth_word_iff obs act k x y).mpr
    intro w hw
    exact (depth_word_iff obs act n x y).mp he w (le_trans hw hle)

theorem finite_stabilization {X A Y : Type*} [Finite X]
    (obs : X → Y) (act : A → X → X) :
    ∃ n ≤ Nat.card X - classCount obs act 0,
      ∀ x y, indistDepth obs act n x y ↔ allDepth obs act x y := by
  classical
  let B := Nat.card X - classCount obs act 0
  by_contra hn
  have hs : ∀ n ≤ B, classCount obs act n < classCount obs act (n+1) := by
    intro n hnb
    have hm := classes_mono obs act n
    by_contra hnot
    have he : classCount obs act n = classCount obs act (n+1) := by omega
    exact hn ⟨n,hnb,stable_depth_complete obs act n (equal_count_stable obs act n he)⟩
  have hg : ∀ n ≤ B+1, classCount obs act 0 + n ≤ classCount obs act n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      intro hnb
      have hnB : n ≤ B := by omega
      have h1 := ih (by omega)
      have h2 := hs n hnB
      omega
  have h1 := hg (B+1) le_rfl
  have h2 := classes_bounded obs act (B+1)
  have h0 := classes_bounded obs act 0
  dsimp [B] at *
  omega

-- Tuva's partial repertoire: failure of an operation is represented by
-- none. Availability is assumed an observable distinction in this model.
def partialWord {X A : Type*} (act : A → X → Option X) :
    List A → X → Option X
  | [], x => some x
  | a::w, x => (act a x).bind (partialWord act w)

def partialRead {X A Y : Type*} (obs : X → Y) (act : A → X → Option X)
    (x : X) (w : List A) : Option Y := (partialWord act w x).map obs

def partialEq {X A Y : Type*} (obs : X → Y) (act : A → X → Option X)
    (x y : X) : Prop := ∀ w, partialRead obs act x w = partialRead obs act y w

theorem partial_same_availability {X A Y : Type*} (obs : X → Y)
    (act : A → X → Option X) (x y : X) (h : partialEq obs act x y) (a : A) :
    act a x = none ↔ act a y = none := by
  have he := h [a]
  cases hx : act a x <;> cases hy : act a y <;>
    simp [partialRead,partialWord,hx,hy] at he ⊢

theorem partial_successors {X A Y : Type*} (obs : X → Y)
    (act : A → X → Option X) (x y u v : X) (a : A)
    (h : partialEq obs act x y) (hx : act a x = some u) (hy : act a y = some v) :
    partialEq obs act u v := by
  intro w
  simpa [partialRead,partialWord,hx,hy] using h (a::w)

-- Partial experiments can be encoded by total actions on Option X,
-- with a single absorbing undefined marker. No physical void is implied.
def totalize {X A : Type*} (act : A → X → Option X) (a : A) (x : Option X) :
    Option X := x.bind (act a)

theorem totalized_word {X A : Type*} (act : A → X → Option X)
    (x : Option X) (w : List A) :
    performWord (totalize act) w x = x.bind (partialWord act w) := by
  induction w generalizing x with
  | nil => cases x <;> rfl
  | cons a w ih =>
    change performWord (totalize act) w (totalize act a x) = _
    rw [ih]
    cases x <;> rfl

theorem partial_eq_total {X A Y : Type*} (obs : X → Y)
    (act : A → X → Option X) (x y : X) :
    partialEq obs act x y ↔ allDepth (Option.map obs) (totalize act) (some x) (some y) := by
  rw [← Compression.behaviour_eq_iff]
  constructor
  · intro h
    funext w
    simpa [Compression.behaviour,totalized_word,partialRead] using h w
  · intro h w
    simpa [Compression.behaviour,totalized_word,partialRead] using congrFun h w

#print axioms finite_stabilization
#print axioms partial_same_availability
#print axioms partial_successors
#print axioms partial_eq_total
-- The totalized finite stabilization theorem also covers partial action
-- systems when failed availability is itself a distinguished output.
theorem partial_finite_stabilization {X A Y : Type*} [Finite X]
    (obs : X → Y) (act : A → X → Option X) :
    ∃ n ≤ Nat.card (Option X) - classCount (Option.map obs) (totalize act) 0,
      ∀ x y, indistDepth (Option.map obs) (totalize act) n (some x) (some y)
        ↔ partialEq obs act x y := by
  letI := Fintype.ofFinite X
  obtain ⟨n,hn,hs⟩ := finite_stabilization (Option.map obs) (totalize act)
  exact ⟨n,hn,fun x y => (hs (some x) (some y)).trans (partial_eq_total obs act x y).symm⟩

-- Existing action semantics must actually be preserved for a repertoire
-- enlargement to refine the old equivalence.
theorem partial_word_embedding {X A B : Type*}
    (old : A → X → Option X) (new : B → X → Option X)
    (embed : A → B) (h : ∀ a x, new (embed a) x = old a x)
    (w : List A) (x : X) :
    partialWord new (w.map embed) x = partialWord old w x := by
  induction w generalizing x with
  | nil => rfl
  | cons a w ih =>
    simp only [List.map_cons,partialWord,h]
    cases ha : old a x <;> simp [ha,ih]

theorem repertoire_refinement {X A B Y : Type*} (obs : X → Y)
    (old : A → X → Option X) (new : B → X → Option X)
    (embed : A → B) (h : ∀ a x, new (embed a) x = old a x)
    (x y : X) (he : partialEq obs new x y) :
    partialEq obs old x y := by
  intro w
  have hh := he (w.map embed)
  simpa only [partialRead,partial_word_embedding old new embed h] using hh

-- Agreement only on the common executable experiments need not be
-- transitive. Example: two incompatible reads bridged by unavailability.
def overlapAgree {A Y : Type*} (f g : A → Option Y) : Prop :=
    ∀ a u v, f a = some u → g a = some v → u = v

theorem overlap_agreement_not_transitive :
    ∃ f g h : Unit → Option Bool,
      overlapAgree f g ∧ overlapAgree g h ∧ ¬ overlapAgree f h := by
  refine ⟨fun _ => some false,fun _ => none,fun _ => some true,?_,?_,?_⟩
  · intro a u v hu hv
    contradiction
  · intro a u v hu hv
    contradiction
  · intro he
    have hh := he () false true rfl rfl
    contradiction

-- Nothing about the ontological absence of a distinction follows from
-- partialEq. It only constrains the specified read/action implementation.
theorem partial_eq_now {X A Y : Type*} (obs : X → Y)
    (act : A → X → Option X) (x y : X) (h : partialEq obs act x y) :
    obs x = obs y := by
  exact Option.some.inj (h [])

#print axioms partial_finite_stabilization
#print axioms partial_word_embedding
#print axioms repertoire_refinement
#print axioms overlap_agreement_not_transitive
#print axioms partial_eq_now

-- A fixed closed partial equivalence cannot be broken by a jointly
-- available finite continuation of that same repertoire.
theorem partial_continuation_preserves {X A Y : Type*} (obs : X → Y)
    (act : A → X → Option X) (x y u v : X) (w : List A)
    (h : partialEq obs act x y)
    (hx : partialWord act w x = some u) (hy : partialWord act w y = some v) :
    partialEq obs act u v := by
  induction w generalizing x y with
  | nil =>
    simp only [partialWord,Option.some.injEq] at hx hy
    subst x
    subst y
    exact h
  | cons a w ih =>
    cases hax : act a x with
    | none => simp [partialWord,hax] at hx
    | some x' =>
      cases hay : act a y with
      | none => simp [partialWord,hay] at hy
      | some y' =>
        apply ih x' y' (partial_successors obs act x y x' y' a h hax hay)
        · simpa [partialWord,hax] using hx
        · simpa [partialWord,hay] using hy

#print axioms partial_continuation_preserves

end AccessRevision
end GTRCM
