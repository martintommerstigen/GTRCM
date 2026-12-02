import GTRCM.JointExclusion
namespace GTRCM
namespace OriginOrder
open ContactScope

-- P,Q are predicates of a chosen local regime, not objects or all
-- existence. R is a specified local transition relation.
def RequiresBefore {X : Type*} (R : X → X → Prop) (P Q : X → Prop) : Prop :=
  ∀ x y,Entry R P x y → Q x

def RequiresTogether {X : Type*} (R : X → X → Prop) (P Q : X → Prop) : Prop :=
  ∀ x y,Entry R P x y → Q y

theorem before_iff_exclusion {X : Type*} (R : X → X → Prop)
    (P Q : X → Prop) (h : ∀ x,Decidable (Q x)) :
    RequiresBefore R P Q ↔
      ∀ x y,R x y → ¬ P x → ¬ Q x → ¬ P y := by
  constructor
  · intro hb x y hr hp hq hpy
    exact hq (hb x y ⟨hr,hp,hpy⟩)
  · intro he x y he'
    exact (h x).byCases (fun hq => hq)
      (fun hq => (he x y he'.1 he'.2.1 hq he'.2.2).elim)

theorem before_excludes_joint_entry {X : Type*} (R : X → X → Prop)
    (P Q : X → Prop) (h : RequiresBefore R P Q) (x y : X)
    (hp : Entry R P x y) (hq : Entry R Q x y) : False :=
  hq.2.1 (h x y hp)

theorem mutual_before_preserves_absence {X : Type*} (R : X → X → Prop)
    (P Q : X → Prop) (hp : RequiresBefore R P Q)
    (hq : RequiresBefore R Q P) (x y : X) (hr : R x y)
    (hn : ¬ P x ∧ ¬ Q x) : ¬ P y ∧ ¬ Q y :=
  ⟨fun h => hn.2 (hp x y ⟨hr,hn.1,h⟩),
   fun h => hn.1 (hq x y ⟨hr,hn.2,h⟩)⟩

theorem mutual_together_joint_entry {X : Type*} (R : X → X → Prop)
    (P Q : X → Prop) (hp : RequiresTogether R P Q)
    (hq : RequiresTogether R Q P) (x y : X) (hr : R x y)
    (hn : ¬ P x ∧ ¬ Q x) :
    (Entry R P x y ↔ Entry R Q x y) := by
  exact ⟨fun h => ⟨hr,hn.2,hp x y h⟩,fun h => ⟨hr,hn.1,hq x y h⟩⟩

inductive Segment {X : Type*} (R : X → X → Prop) : X → X → Prop
  | refl (x : X) : Segment R x x
  | extend {x y z : X} : Segment R x y → R y z → Segment R x z

theorem mutual_before_segment {X : Type*} (R : X → X → Prop)
    (P Q : X → Prop) (hp : RequiresBefore R P Q)
    (hq : RequiresBefore R Q P) {x y : X}
    (hs : Segment R x y) (hn : ¬ P x ∧ ¬ Q x) : ¬ P y ∧ ¬ Q y := by
  induction hs with
  | refl => exact hn
  | extend _ hr ih => exact mutual_before_preserves_absence R P Q hp hq _ _ hr ih

-- An actual entry witnessed in a local segment cannot be obtained
-- from two strict mutual prerequisites if both were absent there.
theorem mutual_before_no_local_formation {X : Type*} (R : X → X → Prop)
    (P Q : X → Prop) (hp : RequiresBefore R P Q)
    (hq : RequiresBefore R Q P) {x y : X}
    (hs : Segment R x y) (hn : ¬ P x ∧ ¬ Q x) :
    ¬ (P y ∨ Q y) := by
  have h := mutual_before_segment R P Q hp hq hs hn
  exact fun he => he.elim h.1 h.2

theorem entry_transport {X Y : Type*} (R : X → X → Prop)
    (S : Y → Y → Prop) (P : X → Prop) (Q : Y → Prop) (f : X → Y)
    (hr : ∀ x y,R x y → S (f x) (f y)) (h : ∀ x,P x ↔ Q (f x))
    (x y : X) (he : Entry R P x y) : Entry S Q (f x) (f y) :=
  ⟨hr x y he.1,fun hq => he.2.1 ((h x).mpr hq),(h y).mp he.2.2⟩

theorem entry_cannot_be_collapsed {X Y : Type*} (R : X → X → Prop)
    (P : X → Prop) (Q : Y → Prop) (f : X → Y) (h : ∀ x,P x ↔ Q (f x))
    (x y : X) (he : Entry R P x y) : f x ≠ f y := by
  intro heq
  apply he.2.1
  apply (h x).mpr
  rw [heq]
  exact (h y).mp he.2.2

-- Same reversible cyclic comparison rule, different entry orders.
def step (x y : Fin 4) : Prop := y=x+1
def early (x : Fin 4) : Prop := x=1 ∨ x=2
def late (x : Fin 4) : Prop := x=2

theorem cycle_no_first : NoFirst step := by
  intro x
  exact ⟨x-1,by unfold step; omega⟩

theorem early_before_late :
    Entry step early 0 1 ∧ ¬ late 1 ∧ Entry step late 1 2 ∧ early 2 := by
  unfold Entry step early late
  decide

theorem late_requires_early : RequiresBefore step late early := by
  intro x y h
  have hx := h.1
  have hy := h.2.2
  unfold late at hy
  unfold step at hx
  rw [hy] at hx
  unfold early
  left
  omega

theorem early_not_requires_late : ¬ RequiresBefore step early late := by
  intro h
  have hh := h 0 1 early_before_late.1
  unfold late at hh
  exact (by decide : (0:Fin 4) ≠ 2) hh

theorem coentry_without_first :
    NoFirst step ∧ Entry step early 0 1 ∧ Entry step (fun x => x=1 ∨ x=3) 0 1 := by
  refine ⟨cycle_no_first,early_before_late.1,?_⟩
  unfold Entry step
  decide

-- A conditional thin-wall model in any chosen spatial dimension d=n+2.
-- Normalize by the unit-sphere area. No actual cosmological nucleation
-- is asserted, and radius is not fundamental.
noncomputable def wallEnergy (n : ℕ) (sigma delta r : ℝ) : ℝ :=
  sigma*r^(n+1)-delta*r^(n+2)/(n+2)

theorem wall_deriv (n : ℕ) (sigma delta r : ℝ) :
    HasDerivAt (wallEnergy n sigma delta)
      (r^n*((n+1:ℝ)*sigma-delta*r)) r := by
  unfold wallEnergy
  convert (((hasDerivAt_id r).pow (n+1)).const_mul sigma).sub
    ((((hasDerivAt_id r).pow (n+2)).const_mul delta).div_const (n+2:ℝ)) using 1
  simp only [id_eq,Nat.add_sub_cancel,Nat.cast_add,Nat.cast_one,Nat.cast_ofNat,one_mul]
  rw [show n+2-1=n+1 by omega,pow_succ]
  field_simp
  ring

private theorem mul_neg_iff_of_pos_left_local {a b : ℝ} (ha : 0<a) :
    a*b<0 ↔ b<0 := by
  constructor
  · intro h
    by_contra hn
    exact (not_lt_of_ge (mul_nonneg ha.le (le_of_not_gt hn))) h
  · exact mul_neg_of_pos_of_neg ha

theorem growth_requires_drive (n : ℕ) (sigma delta r : ℝ)
    (hs : 0<sigma) (hr : 0<r)
    (hg : r^n*((n+1:ℝ)*sigma-delta*r)<0) : 0<delta := by
  have h := (mul_neg_iff_of_pos_left_local (pow_pos hr n)).mp hg
  by_contra hn
  have h1 : 0 ≤ (n+1:ℝ)*sigma := by positivity
  have h2 := mul_nonpos_of_nonpos_of_nonneg (le_of_not_gt hn) hr.le
  linarith

theorem growth_threshold (n : ℕ) (sigma delta r : ℝ)
    (hd : 0<delta) (hr : 0<r) :
    r^n*((n+1:ℝ)*sigma-delta*r)<0 ↔ (n+1:ℝ)*sigma/delta<r := by
  rw [mul_neg_iff_of_pos_left_local (pow_pos hr n),div_lt_iff₀ hd]
  rw [mul_comm r delta]
  exact sub_neg

theorem wall_scale_invariant (n : ℕ) (sigma delta r c : ℝ) (hc : 0<c) :
    r^n*((n+1:ℝ)*sigma-delta*r)<0 ↔
    (c*r)^n*((n+1:ℝ)*(c*sigma)-delta*(c*r))<0 := by
  rw [mul_pow]
  have he : (c^n*r^n)*((n+1:ℝ)*(c*sigma)-delta*(c*r)) =
      (c^n*c)*(r^n*((n+1:ℝ)*sigma-delta*r)) := by ring
  rw [he,mul_neg_iff_of_pos_left_local (mul_pos (pow_pos hc n) hc)]

theorem normalized_threshold (n : ℕ) (sigma delta r : ℝ)
    (hs : 0<sigma) (hr : 0<r) :
    r^n*((n+1:ℝ)*sigma-delta*r)<0 ↔
      1<delta*r/((n+1:ℝ)*sigma) := by
  rw [mul_neg_iff_of_pos_left_local (pow_pos hr n),lt_div_iff₀ (by positivity : 0<(n+1:ℝ)*sigma),one_mul]
  exact sub_neg

#print axioms before_iff_exclusion
#print axioms before_excludes_joint_entry
#print axioms mutual_before_preserves_absence
#print axioms mutual_together_joint_entry
#print axioms mutual_before_segment
#print axioms mutual_before_no_local_formation
#print axioms entry_transport
#print axioms entry_cannot_be_collapsed
#print axioms cycle_no_first
#print axioms early_before_late
#print axioms late_requires_early
#print axioms early_not_requires_late
#print axioms coentry_without_first
#print axioms wall_deriv
#print axioms growth_requires_drive
#print axioms growth_threshold
#print axioms wall_scale_invariant
#print axioms normalized_threshold

end OriginOrder
end GTRCM
