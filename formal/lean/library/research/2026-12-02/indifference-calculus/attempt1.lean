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

end IndifferenceCalculus
end GTRCM
