import GTRCM.NegativeSelection
namespace GTRCM
namespace IndifferenceCalculus

-- Comparison domains and available contacts are represented, not
-- fundamental things or a universal physical state space.
structure Regime (X A T : Type*) where
  next : A → X → X → Prop
  test : T → X → Prop

def Match {X Y A T : Type*} (M : Regime X A T) (N : Regime Y A T)
    (B : X → Y → Prop) : Prop :=
  ∀ x y, B x y →
    (∀ t, M.test t x ↔ N.test t y) ∧
    (∀ a u, M.next a x u → ∃ v, N.next a y v ∧ B u v) ∧
    (∀ a v, N.next a y v → ∃ u, M.next a x u ∧ B u v)

def Same {X Y A T : Type*} (M : Regime X A T) (N : Regime Y A T)
    (x : X) (y : Y) : Prop := ∃ B, Match M N B ∧ B x y

theorem identity_match {X A T : Type*} (M : Regime X A T) :
    Match M M Eq := by
  intro x y h
  subst y
  exact ⟨fun _ => Iff.rfl,fun _ u hu => ⟨u,hu,rfl⟩,fun _ v hv => ⟨v,hv,rfl⟩⟩

theorem reverse_match {X Y A T : Type*} (M : Regime X A T) (N : Regime Y A T)
    (B : X → Y → Prop) (h : Match M N B) :
    Match N M (fun y x => B x y) := by
  intro y x hb
  obtain ⟨ht,hf,hr⟩ := h x y hb
  exact ⟨fun t => (ht t).symm,hr,hf⟩

theorem compose_match {X Y Z A T : Type*}
    (M : Regime X A T) (N : Regime Y A T) (L : Regime Z A T)
    (B : X → Y → Prop) (C : Y → Z → Prop)
    (hb : Match M N B) (hc : Match N L C) :
    Match M L (fun x z => ∃ y,B x y ∧ C y z) := by
  rintro x z ⟨y,hxy,hyz⟩
  obtain ⟨ht,hf,hr⟩ := hb x y hxy
  obtain ⟨kt,kf,kr⟩ := hc y z hyz
  refine ⟨fun t => (ht t).trans (kt t),?_,?_⟩
  · intro a u hu
    obtain ⟨v,hv,hbuv⟩ := hf a u hu
    obtain ⟨w,hw,hcvw⟩ := kf a v hv
    exact ⟨w,hw,v,hbuv,hcvw⟩
  · intro a w hw
    obtain ⟨v,hv,hcvw⟩ := kr a w hw
    obtain ⟨u,hu,hbuv⟩ := hr a v hv
    exact ⟨u,hu,v,hbuv,hcvw⟩

theorem same_refl {X A T : Type*} (M : Regime X A T) (x : X) :
    Same M M x x := ⟨Eq,identity_match M,rfl⟩

theorem same_symm {X Y A T : Type*} (M : Regime X A T) (N : Regime Y A T)
    (x : X) (y : Y) (h : Same M N x y) : Same N M y x := by
  obtain ⟨B,hB,hxy⟩ := h
  exact ⟨fun y x => B x y,reverse_match M N B hB,hxy⟩

theorem same_trans {X Y Z A T : Type*}
    (M : Regime X A T) (N : Regime Y A T) (L : Regime Z A T)
    (x : X) (y : Y) (z : Z) (h : Same M N x y) (k : Same N L y z) :
    Same M L x z := by
  obtain ⟨B,hB,hxy⟩ := h
  obtain ⟨C,hC,hyz⟩ := k
  exact ⟨_,compose_match M N L B C hB hC,y,hxy,hyz⟩

-- Largest bisimulation, no finite-carrier or finite-depth assumption.
theorem greatest_match {X Y A T : Type*} (M : Regime X A T) (N : Regime Y A T) :
    Match M N (Same M N) := by
  rintro x y ⟨B,hB,hxy⟩
  obtain ⟨ht,hf,hr⟩ := hB x y hxy
  refine ⟨ht,?_,?_⟩
  · intro a u hu
    obtain ⟨v,hv,huv⟩ := hf a u hu
    exact ⟨v,hv,B,hB,huv⟩
  · intro a v hv
    obtain ⟨u,hu,huv⟩ := hr a v hv
    exact ⟨u,hu,B,hB,huv⟩

theorem match_le_greatest {X Y A T : Type*} (M : Regime X A T) (N : Regime Y A T)
    (B : X → Y → Prop) (h : Match M N B) (x : X) (y : Y) :
    B x y → Same M N x y := fun he => ⟨B,h,he⟩

theorem greatest_unfold {X Y A T : Type*} (M : Regime X A T) (N : Regime Y A T)
    (x : X) (y : Y) :
    Same M N x y ↔
    (∀ t,M.test t x ↔ N.test t y) ∧
    (∀ a u,M.next a x u → ∃ v,N.next a y v ∧ Same M N u v) ∧
    (∀ a v,N.next a y v → ∃ u,M.next a x u ∧ Same M N u v) := by
  refine ⟨greatest_match M N x y,?_⟩
  intro h
  let B : X → Y → Prop := fun u v => Same M N u v ∨ (u=x ∧ v=y)
  have hb : Match M N B := by
    intro u v he
    have hh := greatest_match M N u v
    have H : (∀ t,M.test t u ↔ N.test t v) ∧
      (∀ a w,M.next a u w → ∃ z,N.next a v z ∧ Same M N w z) ∧
      (∀ a z,N.next a v z → ∃ w,M.next a u w ∧ Same M N w z) := by
      rcases he with he|⟨rfl,rfl⟩
      · exact hh he
      · exact h
    refine ⟨H.1,?_,?_⟩
    · intro a w hw
      obtain ⟨z,hz,hwz⟩ := H.2.1 a w hw
      exact ⟨z,hz,Or.inl hwz⟩
    · intro a z hz
      obtain ⟨w,hw,hwz⟩ := H.2.2 a z hz
      exact ⟨w,hw,Or.inl hwz⟩
  exact ⟨B,hb,Or.inr ⟨rfl,rfl⟩⟩

-- Arbitrarily branching tests are allowed through a chosen index type.
-- Finitary language here; no converse asserted for infinite branching.
inductive Probe (A T : Type*) where
  | atom : T → Probe A T
  | both : Probe A T → Probe A T → Probe A T
  | either : Probe A T → Probe A T → Probe A T
  | deny : Probe A T → Probe A T
  | may : A → Probe A T → Probe A T
  | must : A → Probe A T → Probe A T

def Holds {X A T : Type*} (M : Regime X A T) : Probe A T → X → Prop
  | .atom t,x => M.test t x
  | .both p q,x => Holds M p x ∧ Holds M q x
  | .either p q,x => Holds M p x ∨ Holds M q x
  | .deny p,x => ¬ Holds M p x
  | .may a p,x => ∃ u,M.next a x u ∧ Holds M p u
  | .must a p,x => ∀ u,M.next a x u → Holds M p u

theorem probe_invariance {X Y A T : Type*} (M : Regime X A T) (N : Regime Y A T)
    (B : X → Y → Prop) (h : Match M N B) (p : Probe A T)
    (x : X) (y : Y) (hb : B x y) : Holds M p x ↔ Holds N p y := by
  induction p generalizing x y with
  | atom t => exact (h x y hb).1 t
  | both p q ihp ihq => exact and_congr (ihp x y hb) (ihq x y hb)
  | either p q ihp ihq => exact or_congr (ihp x y hb) (ihq x y hb)
  | deny p ih => exact not_congr (ih x y hb)
  | may a p ih =>
    constructor
    · rintro ⟨u,hu,hp⟩
      obtain ⟨v,hv,huv⟩ := (h x y hb).2.1 a u hu
      exact ⟨v,hv,(ih u v huv).mp hp⟩
    · rintro ⟨v,hv,hp⟩
      obtain ⟨u,hu,huv⟩ := (h x y hb).2.2 a v hv
      exact ⟨u,hu,(ih u v huv).mpr hp⟩
  | must a p ih =>
    constructor
    · intro hp v hv
      obtain ⟨u,hu,huv⟩ := (h x y hb).2.2 a v hv
      exact (ih u v huv).mp (hp u hu)
    · intro hp u hu
      obtain ⟨v,hv,huv⟩ := (h x y hb).2.1 a u hu
      exact (ih u v huv).mpr (hp v hv)

theorem no_probe_distinction {X Y A T : Type*}
    (M : Regime X A T) (N : Regime Y A T) (x : X) (y : Y)
    (h : Same M N x y) :
    ¬ ∃ p : Probe A T,Holds M p x ∧ ¬ Holds N p y := by
  rintro ⟨p,hp,hn⟩
  exact hn ((probe_invariance M N _ (greatest_match M N) p x y h).mp hp)

-- Restricting the contact and test repertoires cannot split a pair
-- which was already bisimilar.
def restrict {X A T I J : Type*} (M : Regime X A T)
    (a : I → A) (t : J → T) : Regime X I J :=
  ⟨fun i => M.next (a i),fun j => M.test (t j)⟩

theorem restrict_match {X Y A T I J : Type*}
    (M : Regime X A T) (N : Regime Y A T) (a : I → A) (t : J → T)
    (B : X → Y → Prop) (h : Match M N B) :
    Match (restrict M a t) (restrict N a t) B := by
  intro x y hb
  exact ⟨fun j => (h x y hb).1 (t j),
    fun i => (h x y hb).2.1 (a i),
    fun i => (h x y hb).2.2 (a i)⟩

theorem restriction_preserves_same {X Y A T I J : Type*}
    (M : Regime X A T) (N : Regime Y A T) (a : I → A) (t : J → T)
    (x : X) (y : Y) (h : Same M N x y) :
    Same (restrict M a t) (restrict N a t) x y := by
  obtain ⟨B,hB,hxy⟩ := h
  exact ⟨B,restrict_match M N a t B hB,hxy⟩

theorem extension_preserves_distinction {X Y A T I J : Type*}
    (M : Regime X A T) (N : Regime Y A T) (a : I → A) (t : J → T)
    (x : X) (y : Y) (h : ¬ Same (restrict M a t) (restrict N a t) x y) :
    ¬ Same M N x y := fun he => h (restriction_preserves_same M N a t x y he)

-- Relational transition invariance generalizes symmetry preservation.
theorem map_match {X Y A T : Type*}
    (M : Regime X A T) (N : Regime Y A T) (f : X → Y)
    (ht : ∀ k x,M.test k x ↔ N.test k (f x))
    (hf : ∀ a x u,M.next a x u → N.next a (f x) (f u))
    (hb : ∀ a x v,N.next a (f x) v → ∃ u,M.next a x u ∧ f u=v) :
    Match M N (fun x y => f x=y) := by
  intro x y h
  subst y
  exact ⟨fun k => ht k x,fun a u hu => ⟨f u,hf a x u hu,rfl⟩,
    fun a v hv => hb a x v hv⟩

theorem map_preserves_probes {X Y A T : Type*}
    (M : Regime X A T) (N : Regime Y A T) (f : X → Y)
    (ht : ∀ k x,M.test k x ↔ N.test k (f x))
    (hf : ∀ a x u,M.next a x u → N.next a (f x) (f u))
    (hb : ∀ a x v,N.next a (f x) v → ∃ u,M.next a x u ∧ f u=v)
    (p : Probe A T) (x : X) : Holds M p x ↔ Holds N p (f x) :=
  probe_invariance M N _ (map_match M N f ht hf hb) p x (f x) rfl


-- The deterministic all-depth quotient already in the library is a
-- special case (without finite assumptions).
def deterministic {X A Y : Type*} (obs : X → Y) (act : A → X → X) :
    Regime X A Y := ⟨fun a x u => act a x=u,fun y x => obs x=y⟩

theorem deterministic_same_iff {X A Y : Type*}
    (obs : X → Y) (act : A → X → X) (x y : X) :
    Same (deterministic obs act) (deterministic obs act) x y ↔
      allDepth obs act x y := by
  constructor
  · intro h
    apply allDepth_maximal obs act (Same (deterministic obs act) (deterministic obs act)) _ _ x y h
    · intro u v hv
      exact ((greatest_match _ _ u v hv).1 (obs u)).mp rfl |>.symm
    · intro u v hv a
      obtain ⟨w,hw,he⟩ := (greatest_match _ _ u v hv).2.1 a (act a u) rfl
      change act a v=w at hw
      rwa [← hw] at he
  · intro h
    refine ⟨allDepth obs act,?_,h⟩
    intro u v he
    obtain ⟨ho,ha⟩ := allDepth_congruence obs act u v he
    refine ⟨fun k => ?_,?_,?_⟩
    · change (obs u=k ↔ obs v=k)
      rw [ho]
    · intro a w hw
      change act a u=w at hw
      exact ⟨act a v,rfl,hw ▸ ha a⟩
    · intro a w hw
      change act a v=w at hw
      exact ⟨act a u,rfl,hw ▸ ha a⟩

-- A family closed under arbitrary conjunctions, complements and
-- relational existential preimages. This is logical expressivity,
-- not a claim all such physical probes are realizable.
def FamilyClosed {X A T : Type*} (M : Regime X A T) (C : (X → Prop) → Prop) : Prop :=
    (∀ t,C (M.test t)) ∧
    (∀ P, C P → C (fun x => ¬ P x)) ∧
    (∀ S : (X → Prop) → Prop, (∀ P,S P → C P) →
       C (fun x => ∀ P,S P → P x)) ∧
    (∀ a P,C P → C (fun x => ∃ u,M.next a x u ∧ P u))

def Generated {X A T : Type*} (M : Regime X A T) (P : X → Prop) : Prop :=
  ∀ C,FamilyClosed M C → C P

theorem generated_closed {X A T : Type*} (M : Regime X A T) :
    FamilyClosed M (Generated M) := by
  refine ⟨?_,?_,?_,?_⟩
  · intro t C hC
    exact hC.1 t
  · intro P hP C hC
    exact hC.2.1 P (hP C hC)
  · intro S hS C hC
    exact hC.2.2.1 S (fun P h => hS P h C hC)
  · intro a P hP C hC
    exact hC.2.2.2 a P (hP C hC)

def FamilySame {X : Type*} (C : (X → Prop) → Prop) (x y : X) : Prop :=
    ∀ P,C P → (P x ↔ P y)

theorem family_profile_closed {X A T : Type*} (M : Regime X A T)
    (C : (X → Prop) → Prop) (h : FamilyClosed M C) (u : X) :
    C (FamilySame C u) := by
  classical
  let S : (X → Prop) → Prop := fun Q => ∃ P,C P ∧
    ((P u ∧ Q=P) ∨ (¬ P u ∧ Q=(fun x => ¬ P x)))
  have hS : ∀ Q,S Q → C Q := by
    rintro Q ⟨P,hP,hq|hq⟩
    · rw [hq.2]; exact hP
    · rw [hq.2]; exact h.2.1 P hP
  have he : (fun x => ∀ Q,S Q → Q x)=FamilySame C u := by
    funext x
    apply propext
    constructor
    · intro hx P hp
      by_cases hu : P u
      · exact ⟨fun _ => hx P ⟨P,hp,Or.inl ⟨hu,rfl⟩⟩,fun _ => hu⟩
      · have hn := hx (fun z => ¬ P z) ⟨P,hp,Or.inr ⟨hu,rfl⟩⟩
        exact ⟨fun hpu => (hu hpu).elim,fun hpx => (hn hpx).elim⟩
    · intro hx Q hq
      obtain ⟨P,hP,hq|hq⟩ := hq
      · rw [hq.2]; exact (hx P hP).mp hq.1
      · rw [hq.2]; exact fun hp => hq.1 ((hx P hP).mpr hp)
  rw [← he]
  exact h.2.2.1 S hS

theorem closed_family_match {X A T : Type*} (M : Regime X A T)
    (C : (X → Prop) → Prop) (h : FamilyClosed M C) :
    Match M M (FamilySame C) := by
  intro x y he
  refine ⟨fun t => he _ (h.1 t),?_,?_⟩
  · intro a u hu
    have hp := family_profile_closed M C h u
    have hm := h.2.2.2 a (FamilySame C u) hp
    exact (he _ hm).mp ⟨u,hu,fun _ _ => Iff.rfl⟩
  · intro a v hv
    have hp := family_profile_closed M C h v
    have hm := h.2.2.2 a (FamilySame C v) hp
    obtain ⟨u,hu,huv⟩ := (he _ hm).mpr ⟨v,hv,fun _ _ => Iff.rfl⟩
    exact ⟨u,hu,fun P hP => (huv P hP).symm⟩

def Invariant {X A T : Type*} (M : Regime X A T) (P : X → Prop) : Prop :=
  ∀ x y, Same M M x y → (P x ↔ P y)

theorem invariant_closed {X A T : Type*} (M : Regime X A T) :
    FamilyClosed M (Invariant M) := by
  refine ⟨?_,?_,?_,?_⟩
  · intro t x y h
    exact (greatest_match M M x y h).1 t
  · intro P hp x y h
    exact not_congr (hp x y h)
  · intro S hs x y h
    exact ⟨fun hx P hP => (hs P hP x y h).mp (hx P hP),
      fun hy P hP => (hs P hP x y h).mpr (hy P hP)⟩
  · intro a P hp x y h
    constructor
    · rintro ⟨u,hu,huP⟩
      obtain ⟨v,hv,he⟩ := (greatest_match M M x y h).2.1 a u hu
      exact ⟨v,hv,(hp u v he).mp huP⟩
    · rintro ⟨v,hv,hvP⟩
      obtain ⟨u,hu,he⟩ := (greatest_match M M x y h).2.2 a v hv
      exact ⟨u,hu,(hp u v he).mpr hvP⟩

-- Exact, including infinitely branching systems, because the generated
-- logical family permits arbitrary conjunctions. Not finitary HML.
theorem generated_same_iff {X A T : Type*} (M : Regime X A T) (x y : X) :
    FamilySame (Generated M) x y ↔ Same M M x y := by
  constructor
  · exact match_le_greatest M M _ (closed_family_match M _ (generated_closed M)) x y
  · intro h P hp
    exact hp (Invariant M) (invariant_closed M) x y h

theorem negative_generated_separation {X A T : Type*} (M : Regime X A T)
    (x y : X) (h : ¬ Same M M x y) :
    ∃ P, Generated M P ∧ P x ∧ ¬ P y := by
  refine ⟨FamilySame (Generated M) x,
    family_profile_closed M _ (generated_closed M) x,fun _ _ => Iff.rfl,?_⟩
  exact fun he => h ((generated_same_iff M x y).mp he)

#print axioms identity_match
#print axioms reverse_match
#print axioms compose_match
#print axioms same_refl
#print axioms same_symm
#print axioms same_trans
#print axioms greatest_match
#print axioms match_le_greatest
#print axioms greatest_unfold
#print axioms probe_invariance
#print axioms no_probe_distinction
#print axioms restrict_match
#print axioms restriction_preserves_same
#print axioms extension_preserves_distinction
#print axioms map_match
#print axioms map_preserves_probes
#print axioms deterministic_same_iff
#print axioms generated_closed
#print axioms family_profile_closed
#print axioms closed_family_match
#print axioms invariant_closed
#print axioms generated_same_iff
#print axioms negative_generated_separation

end IndifferenceCalculus
end GTRCM

