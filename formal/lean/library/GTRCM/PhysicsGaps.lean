import GTRCM.AccessRevision

open BigOperators
namespace GTRCM
namespace PhysicsGaps

-- Eik R58: additive response on pre-given nonnegative rational weights.
-- No physical equivalence of preparations or Hilbert structure is derived.
theorem additive_nat_weight (f : ℚ → ℚ)
    (ha : ∀ x y : ℚ, 0 ≤ x → 0 ≤ y → f (x+y) = f x+f y)
    (x : ℚ) (hx : 0 ≤ x) (n : ℕ) :
    f ((n:ℚ)*x) = (n:ℚ)*f x := by
  induction n with
  | zero =>
    have h := ha 0 0 (by norm_num) (by norm_num)
    simp at h
    simpa using h
  | succ n ih =>
    rw [Nat.cast_succ,add_mul,one_mul,ha _ _ (by positivity) hx,ih,add_mul,one_mul]

theorem rational_refinement_linear (f : ℚ → ℚ)
    (ha : ∀ x y : ℚ, 0 ≤ x → 0 ≤ y → f (x+y) = f x+f y)
    (m n : ℕ) (hn : n ≠ 0) :
    f ((m:ℚ)/(n:ℚ)) = ((m:ℚ)/(n:ℚ))*f 1 := by
  have hnq : (n:ℚ) ≠ 0 := by exact_mod_cast hn
  have hm := additive_nat_weight f ha 1 (by norm_num) m
  have h := additive_nat_weight f ha ((m:ℚ)/(n:ℚ)) (by positivity) n
  have he : (n:ℚ)*((m:ℚ)/(n:ℚ)) = (m:ℚ)*1 := by field_simp
  rw [he,hm] at h
  rw [div_mul_eq_mul_div]
  apply (eq_div_iff hnq).mpr
  linarith only [h, mul_comm (n:ℚ) (f ((m:ℚ)/(n:ℚ)))]

-- Egil R7: affine preparation equivalence and perfect endpoint responses.
theorem mixture_forces_weight (t p q response : ℝ) (hp : p=1) (hq : q=0)
    (h : response=t*p+(1-t)*q) : response=t := by rw [h,hp,hq]; ring

theorem preparation_nonlinear_conflict :
    ((3/4:ℚ)^2)/((3/4:ℚ)^2+(1/4:ℚ)^2) - 3/4 = 3/20 := by norm_num

-- Kime R67: equal fixed-projector weights across a split context
-- imply the power-law exponent, after common numerator cancellation.
theorem power_exponent_unique (q : ℝ)
    (h : (2:ℝ) ^ (2*q) = (2:ℝ) ^ (1+3*q/2)) : q=2 := by
  have he : 2*q = 1+3*q/2 :=
    (Real.rpow_right_inj (by norm_num : 0 < (2:ℝ)) (by norm_num : (2:ℝ) ≠ 1)).mp h
  linarith

-- Truls and Egil R25: Bell inequality for local deterministic responses,
-- with a common nonnegative preparation distribution independent of settings.
def chsh (a0 a1 b0 b1 : ℝ) : ℝ :=
  a0*(b0+b1)+a1*(b0-b1)

theorem local_chsh_exact (a0 a1 b0 b1 : ℝ)
    (ha0 : a0 = -1 ∨ a0 = 1) (ha1 : a1 = -1 ∨ a1 = 1)
    (hb0 : b0 = -1 ∨ b0 = 1) (hb1 : b1 = -1 ∨ b1 = 1) :
    |chsh a0 a1 b0 b1| = 2 := by
  rcases ha0 with rfl|rfl <;> rcases ha1 with rfl|rfl <;>
    rcases hb0 with rfl|rfl <;> rcases hb1 with rfl|rfl <;> norm_num [chsh]

theorem local_chsh_mixture {I : Type*} [Fintype I]
    (p a0 a1 b0 b1 : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i,p i=1)
    (ha0 : ∀ i, a0 i = -1 ∨ a0 i = 1)
    (ha1 : ∀ i, a1 i = -1 ∨ a1 i = 1)
    (hb0 : ∀ i, b0 i = -1 ∨ b0 i = 1)
    (hb1 : ∀ i, b1 i = -1 ∨ b1 i = 1) :
    |∑ i,p i*chsh (a0 i) (a1 i) (b0 i) (b1 i)| ≤ 2 := by
  calc
    _ ≤ ∑ i,|p i*chsh (a0 i) (a1 i) (b0 i) (b1 i)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ = ∑ i,p i*2 := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [abs_mul,abs_of_nonneg (hp i),local_chsh_exact _ _ _ _ (ha0 i) (ha1 i) (hb0 i) (hb1 i)]
    _ = 2 := by rw [← Finset.sum_mul,hs,one_mul]

-- PR box is a conditional probability table, not a realizable device.
def prBox (x y a b : Bool) : ℚ :=
  if (a != b) = (x && y) then 1/2 else 0

theorem prBox_marginals (x y a b : Bool) :
    prBox x y a false+prBox x y a true=1/2 ∧
    prBox x y false b+prBox x y true b=1/2 := by
  cases x <;> cases y <;> cases a <;> cases b <;> norm_num [prBox]

def prCorr (x y : Bool) : ℚ :=
    prBox x y false false + prBox x y true true -
    prBox x y false true - prBox x y true false

theorem pr_chsh : prCorr false false+prCorr false true+
    prCorr true false-prCorr true true=4 := by norm_num [prCorr,prBox]

#print axioms additive_nat_weight
#print axioms rational_refinement_linear
#print axioms power_exponent_unique
#print axioms local_chsh_mixture
#print axioms prBox_marginals
#print axioms pr_chsh
end PhysicsGaps
end GTRCM
