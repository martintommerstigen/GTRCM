import GTRCM.InertialBudget
namespace GTRCM
namespace FiniteEnergy
open BigOperators

-- The complementary quadrature of the same oscillator trajectory.
theorem backward_sine_derivative (w c T t : ℝ)
    (r u v : ℝ → ℝ) (hw : w ≠ 0)
    (hr : HasDerivAt r (u t-c/w^2*v t) t)
    (hu : HasDerivAt u (-w^2*r t) t) :
    HasDerivAt
      (fun x => u x*Real.cos (w*(T-x))-w*r x*Real.sin (w*(T-x)))
      (c/w*v t*Real.sin (w*(T-t))) t := by
  have harg : HasDerivAt (fun x : ℝ => w*(T-x)) (-w) t := by
    convert (hasDerivAt_const t w).mul ((hasDerivAt_const t T).sub (hasDerivAt_id t)) using 1; simp
  have hc := (Real.hasDerivAt_cos (w*(T-t))).comp t harg
  have hs := (Real.hasDerivAt_sin (w*(T-t))).comp t harg
  convert (hu.mul hc).sub ((hr.const_mul w).mul hs) using 1
  simp only [Function.comp_apply,mul_one]
  field_simp
  ring

theorem mode_sine_integral (w c T : ℝ)
    (r u v : ℝ → ℝ) (hw : w ≠ 0)
    (hr : ∀ t,HasDerivAt r (u t-c/w^2*v t) t)
    (hu : ∀ t,HasDerivAt u (-w^2*r t) t)
    (hv : Continuous v) :
    (∫ t in (0:ℝ)..T, c/w*v t*Real.sin (w*(T-t))) =
      u T-(u 0*Real.cos (w*T)-w*r 0*Real.sin (w*T)) := by
  have he := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t _ => backward_sine_derivative w c T t r u v hw (hr t) (hu t))
    ((by fun_prop : Continuous (fun t : ℝ => c/w*v t*Real.sin (w*(T-t)))).intervalIntegrable 0 T)
  simpa using he

theorem mode_energy_identity (w c r u A B : ℝ) (hw : w ≠ 0)
    (hr : r = -(c/w^2)*A) (hu : u = c/w*B) :
    (u^2+w^2*r^2)/2 = c^2/w^2*(A^2+B^2)/2 := by
  rw [hr,hu]
  field_simp
  ring

theorem relaxed_mode_energy (w c T : ℝ)
    (r u v : ℝ → ℝ) (hw : w ≠ 0)
    (hr : ∀ t,HasDerivAt r (u t-c/w^2*v t) t)
    (hu : ∀ t,HasDerivAt u (-w^2*r t) t)
    (hv : Continuous v) (hr0 : r 0 = 0) (hu0 : u 0 = 0) :
    ((u T)^2+w^2*(r T)^2)/2 = c^2/w^2*
      ((∫ t in (0:ℝ)..T, v t*Real.cos (w*(T-t)))^2+
       (∫ t in (0:ℝ)..T, v t*Real.sin (w*(T-t)))^2)/2 := by
  apply mode_energy_identity w c _ _ _ _ hw
  · have h := MemoryInertia.mode_memory_integral w c T r u v hw hr hu hv
    simp only [hr0,hu0,zero_mul,zero_div,add_zero,sub_zero] at h
    rw [← h, ← intervalIntegral.integral_const_mul]
    congr 1
    funext t
    ring
  · have h := mode_sine_integral w c T r u v hw hr hu hv
    simp only [hr0,hu0,zero_mul,sub_zero] at h
    rw [← h, ← intervalIntegral.integral_const_mul]
    congr 1
    funext t
    ring

-- Given an independently established squared amplitude bound, sum with
-- nonnegative weights; no distribution or number of modes prescribed.
theorem spectral_energy_bound {I : Type*} [Fintype I]
    (a A B q : I → ℝ) (L : ℝ)
    (ha : ∀ i, 0 ≤ a i) (hq : ∀ i, 0 ≤ q i)
    (h : ∀ i, (A i)^2+(B i)^2 ≤ q i*L^2) :
    (∑ i,a i*((A i)^2+(B i)^2)/2) ≤ (∑ i,a i*q i)*L^2/2 := by
  rw [Finset.sum_mul,Finset.sum_div]
  apply Finset.sum_le_sum
  intro i _
  apply div_le_div_of_nonneg_right _ (by norm_num)
  have hh := mul_le_mul_of_nonneg_left (h i) (ha i)
  simpa [mul_assoc] using hh

theorem mode_energy_nonneg (w r u : ℝ) : 0 ≤ (u^2+w^2*r^2)/2 := by positivity

-- Non-relaxed preparation: same impulse can increase or decrease
-- stored energy by interference with the already present state.
theorem preparation_interference (x y a b : ℝ) :
    ((x+a)^2+(y+b)^2)/2-(x^2+y^2)/2 =
      x*a+y*b+(a^2+b^2)/2 := by ring

theorem return_witness (x y : ℝ) :
    ((x+(-x))^2+(y+(-y))^2)/2 = 0 := by ring

#print axioms backward_sine_derivative
#print axioms mode_sine_integral
#print axioms relaxed_mode_energy
#print axioms spectral_energy_bound
#print axioms preparation_interference
end FiniteEnergy
end GTRCM
