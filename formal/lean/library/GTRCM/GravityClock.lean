import GTRCM.UniverseOrigin
open BigOperators
namespace GTRCM
namespace GravityClock

-- Vilde H2, Egil R28: ratios of represented derivatives on overlapping
-- regular comparison patches, not a universal clock.
theorem ratio_reparam (a b k : ℝ) (hk : k ≠ 0) :
    (k*b)/(k*a) = b/a := by
  by_cases ha : a = 0
  · simp [ha]
  · field_simp
    ring

theorem ratio_compose (a b c : ℝ) (hb : b ≠ 0) :
    (a/b)*(b/c) = a/c := by
  by_cases hc : c = 0
  · simp [hc]
  · field_simp

theorem nonfactor_at_equal_read {X Y Z : Type*} (A : X → Y) (B : X → Z)
    (x y : X) (ha : A x = A y) (hb : B x ≠ B y) :
    ¬ ∃ f : Y → Z, ∀ z, B z = f (A z) := by
  rintro ⟨f,hf⟩
  exact Compression.nonfactor_witness A B x y ha hb ⟨f,fun z => (hf z).symm⟩

-- Vera: if a single scalar clock assignment is used, closed comparison
-- products must be one. This is only the triangle necessity.
theorem triangle_clock_closure (a b c : ℝ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    (a/b)*(b/c)*(c/a) = 1 := by field_simp

-- Kaja/Tuva: fixed positive residence factors and symmetric conductances
-- give detailed balance, independent of the conductance choice.
theorem residence_balance (ki kj w S : ℝ) (hi : ki ≠ 0) (hj : kj ≠ 0) :
    (ki/S)*(w/ki) = (kj/S)*(w/kj) := by
  by_cases hs : S = 0
  · simp [hs]
  · field_simp
    ring

theorem ring_first_jump_contrast :
    (1-(3/5 : ℝ))/2 = 1/5 ∧ (1-(-3/5 : ℝ))/2 = 4/5 ∧
    1-(3/5 : ℝ)^2 = 1-(-3/5 : ℝ)^2 := by norm_num

-- Tuva kinetic model: equal stationary log-density gradient but
-- different positive transport speeds imply different flux response.
theorem kinetic_response_distinct (v w q : ℝ) (hv : 0 < v) (hw : 0 < w)
    (hvw : v ≠ w) (hq : q ≠ 0) :
    v^2*q ≠ w^2*q := by
  intro he
  have hs : v^2 = w^2 := mul_right_cancel₀ hq he
  have hfac : (v-w)*(v+w) = 0 := by nlinarith
  rcases mul_eq_zero.mp hfac with h | h
  · exact hvw (sub_eq_zero.mp h)
  · linarith

-- Tuva's static metric, after the differential geometric derivation
-- in the source: same lapse and q' but different proper-distance factors.
theorem hold_accel_distinct (c q beta gamma : ℝ) (hc : c ≠ 0) (hq : q ≠ 0)
    (hb : beta ≠ 0) (hg : gamma ≠ 0) (hbg : beta ≠ gamma) :
    -c^2*q/beta ≠ -c^2*q/gamma := by
  intro h
  have hn : -c^2*q ≠ 0 := mul_ne_zero (neg_ne_zero.mpr (pow_ne_zero _ hc)) hq
  have he := (div_eq_div_iff hb hg).mp h
  exact hbg (mul_left_cancel₀ hn he).symm

-- Sigrid: the trace-free tensor residual is not selected by a scalar trace.
theorem trace_free_residual (r a b : ℝ) :
    2*(a+b)/(r*(r+a)^2) +
    2*(-(a+b)/(r*(r+a)^2)) = 0 := by ring

theorem tensor_selects_gamma (r a b : ℝ) (hr : r ≠ 0) (hra : r+a ≠ 0)
    (hA : a-b ≠ 0) (h : 2*(a+b)/(r*(r+a)^2) = 0) :
    2*a/(a-b) = 1 := by
  have hz := (div_eq_zero_iff).mp h
  have hd : r*(r+a)^2 ≠ 0 := mul_ne_zero hr (pow_ne_zero _ hra)
  have hab : 2*(a+b)=0 := hz.resolve_right hd
  apply (div_eq_iff hA).mpr
  linarith

-- Sigrid closed incidence sector: net source is zero, not proof that
-- physical gravitation must have zero total mass-energy.
theorem balanced_incidence_source {I E : Type*} [Fintype I] [Fintype E]
    (B : I → E → ℝ) (z : E → ℝ) (g : ℝ)
    (hB : ∀ e, ∑ i, B i e = 0) :
    (∑ i, ∑ e, g*B i e*z e) = 0 := by
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro e he
  calc
    _ = ∑ i, (g*z e)*B i e := by
      apply Finset.sum_congr rfl
      intro i hi
      ring
    _ = 0 := by rw [← Finset.mul_sum,hB e,mul_zero]

-- Ronja: a traceless radiation stress need not have zero energy or
-- zero active acceleration source in the assumed FLRW regime.
theorem radiation_trace_not_source (rho : ℝ) (h : 0 < rho) :
    -rho + 3*(rho/3) = 0 ∧ 0 < rho+3*(rho/3) := by constructor <;> linarith

#print axioms ratio_reparam
#print axioms ratio_compose
#print axioms nonfactor_at_equal_read
#print axioms triangle_clock_closure
#print axioms residence_balance
#print axioms ring_first_jump_contrast
#print axioms kinetic_response_distinct
#print axioms hold_accel_distinct
#print axioms trace_free_residual
#print axioms tensor_selects_gamma
#print axioms balanced_incidence_source
#print axioms radiation_trace_not_source
end GravityClock
end GTRCM
