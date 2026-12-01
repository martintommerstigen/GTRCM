import GTRCM.ScaleMemory
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace GTRCM
namespace MemoryInertia
open BigOperators

-- One normal coordinate of the same stable linear Hamiltonian.
-- r = internal coordinate minus its relaxed value at the collective
-- coordinate. v is collective velocity, u is internal velocity.
-- w > 0 is the chosen internal frequency, c its coupling.

theorem mode_energy_exchange (w c r u v : ℝ) (hw : w ≠ 0) :
    u*(-w^2*r)+w^2*r*(u-c/w^2*v) = -c*r*v := by
  field_simp
  ring

theorem total_power_balance {I : Type*} [Fintype I]
    (w c r u : I → ℝ) (M τ X v a : ℝ)
    (hw : ∀ i,w i ≠ 0)
    (ha : M*a = -τ*X+∑ i,c i*r i) :
    M*v*a+τ*X*v+
      ∑ i,(u i*(-(w i)^2*r i)+(w i)^2*r i*(u i-c i/(w i)^2*v))=0 := by
  simp_rw [mode_energy_exchange _ _ _ _ _ (hw _)]
  rw [show M*v*a=(M*a)*v by ring,ha,add_mul,Finset.sum_mul]
  have h : (∑ i,c i*r i*v)+(∑ i,-c i*r i*v)=0 := by
    rw [← Finset.sum_add_distrib]
    calc
      _ = ∑ _ : I,(0 : ℝ) := Finset.sum_congr rfl (fun _ _ => by ring)
      _ = 0 := by simp
  linarith

-- Exact Duhamel identity: the history integral is just an expansion
-- of the current coupled coordinate. No independent archive assumed.
theorem backward_mode_derivative (w c T t : ℝ)
    (r u v : ℝ → ℝ) (hw : w ≠ 0)
    (hr : HasDerivAt r (u t-c/w^2*v t) t)
    (hu : HasDerivAt u (-w^2*r t) t) :
    HasDerivAt
      (fun x => r x*Real.cos (w*(T-x)) +
        (u x/w)*Real.sin (w*(T-x)))
      (-(c/w^2)*v t*Real.cos (w*(T-t))) t := by
  have harg : HasDerivAt (fun x : ℝ => w*(T-x)) (-w) t := by
    convert (hasDerivAt_const t w).mul ((hasDerivAt_const t T).sub (hasDerivAt_id t)) using 1; simp
  have hc := (Real.hasDerivAt_cos (w*(T-t))).comp t harg
  have hs := (Real.hasDerivAt_sin (w*(T-t))).comp t harg
  convert (hr.mul hc).add ((hu.div_const w).mul hs) using 1
  simp only [Function.comp_apply,mul_one]
  field_simp
  ring

theorem mode_memory_integral (w c T : ℝ)
    (r u v : ℝ → ℝ) (hw : w ≠ 0)
    (hr : ∀ t,HasDerivAt r (u t-c/w^2*v t) t)
    (hu : ∀ t,HasDerivAt u (-w^2*r t) t)
    (hv : Continuous v) :
    (∫ t in (0:ℝ)..T, -(c/w^2)*v t*Real.cos (w*(T-t))) =
      r T-(r 0*Real.cos (w*T)+u 0/w*Real.sin (w*T)) := by
  have he := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t _ => backward_mode_derivative w c T t r u v hw (hr t) (hu t))
    ((by fun_prop : Continuous (fun t : ℝ => -(c/w^2)*v t*Real.cos (w*(T-t)))).intervalIntegrable 0 T)
  simpa using he

-- The impulse response of the velocity-coupled mode has precisely
-- the positive spectral weight c^2/w^2 times cos(w t).
noncomputable def primitive (z w t : ℝ) : ℝ :=
  Real.exp (-z*t)*(-z*Real.cos (w*t)+w*Real.sin (w*t))/(z^2+w^2)

theorem primitive_derivative (z w t : ℝ) (hd : z^2+w^2 ≠ 0) :
    HasDerivAt (primitive z w) (Real.exp (-z*t)*Real.cos (w*t)) t := by
  have h1 := (Real.hasDerivAt_exp (-z*t)).comp t ((hasDerivAt_id t).const_mul (-z))
  have h2 := (Real.hasDerivAt_cos (w*t)).comp t ((hasDerivAt_id t).const_mul w)
  have h3 := (Real.hasDerivAt_sin (w*t)).comp t ((hasDerivAt_id t).const_mul w)
  unfold primitive
  convert (h1.mul ((h2.const_mul (-z)).add (h3.const_mul w))).div_const (z^2+w^2) using 1
  simp only [Function.comp_apply,mul_one]
  field_simp
  ring

theorem finite_transform (z w T : ℝ) (hd : z^2+w^2 ≠ 0) :
    (∫ t in (0:ℝ)..T,Real.exp (-z*t)*Real.cos (w*t)) =
      primitive z w T+z/(z^2+w^2) := by
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t _ => primitive_derivative z w t hd)
    ((by fun_prop : Continuous (fun t : ℝ => Real.exp (-z*t)*Real.cos (w*t))).intervalIntegrable 0 T)]
  simp [primitive]
  ring

-- Frequency-space elimination of the same mode, for a chosen
-- harmonic comparison of squared frequency s.
theorem harmonic_mode (w c s X y : ℝ)
    (hw : w ≠ 0) (hs : w^2-s ≠ 0)
    (hy : (w^2-s)*y=c*X) :
    c*(y-c/w^2*X)=s*(c^2/(w^2*(w^2-s)))*X := by
  have e : y=c*X/(w^2-s) := (eq_div_iff hs).mpr (by linarith only [hy,mul_comm (w^2-s) y])
  rw [e]
  field_simp
  ring

theorem harmonic_response {I : Type*} [Fintype I]
    (w c y : I → ℝ) (s X M τ : ℝ)
    (hw : ∀ i,w i ≠ 0) (hs : ∀ i,w i^2-s ≠ 0)
    (hy : ∀ i,(w i^2-s)*y i=c i*X)
    (hX : -s*M*X = -τ*X+∑ i,c i*(y i-c i/(w i)^2*X)) (hne : X ≠ 0) :
    s*(M+∑ i,c i^2/(w i^2*(w i^2-s)))=τ := by
  have h : (∑ i,c i*(y i-c i/(w i)^2*X)) =
      s*(∑ i,c i^2/(w i^2*(w i^2-s)))*X := by
    simp only [Finset.mul_sum,Finset.sum_mul]
    exact Finset.sum_congr rfl (fun i _ => harmonic_mode _ _ _ _ _ (hw i) (hs i) (hy i))
  rw [h] at hX
  apply mul_right_cancel₀ hne
  nlinarith only [hX]

-- The real positive-Laplace response and the below-pole harmonic
-- response are evaluations of the same rational spectral function.
theorem transform_mass_bridge (z w c : ℝ)
    (hz : z ≠ 0) (hw : w ≠ 0) :
    (c^2/w^2*(z/(z^2+w^2)))/z =
      c^2/(w^2*(w^2+z^2)) := by
  field_simp
  ring

theorem positive_laplace_decreases (z w c : ℝ)
    (hw : w ≠ 0) :
    c^2/(w^2*(w^2+z^2)) ≤ c^2/w^4 := by
  apply div_le_div_of_nonneg_left (sq_nonneg _)
    (by positivity : 0 < w^4)
  nlinarith [mul_nonneg (sq_nonneg w) (sq_nonneg z)]

#print axioms mode_memory_integral
#print axioms finite_transform
#print axioms harmonic_response
#print axioms transform_mass_bridge
open Filter

theorem primitive_bound (z w t : ℝ) (hz : 0 < z) :
    |primitive z w t| ≤
      Real.exp (-z*t)*(|z|+|w|)/(z^2+w^2) := by
  have hd : 0 < z^2+w^2 := add_pos_of_pos_of_nonneg (sq_pos_of_pos hz) (sq_nonneg _)
  rw [primitive,abs_div,abs_mul,abs_of_pos (Real.exp_pos _),abs_of_pos hd]
  apply div_le_div_of_nonneg_right _ hd.le
  apply mul_le_mul_of_nonneg_left _ (Real.exp_pos _).le
  calc
    _ ≤ abs (-z*Real.cos (w*t))+abs (w*Real.sin (w*t)) := abs_add_le _ _
    _ = abs z * abs (Real.cos (w*t)) + abs w * abs (Real.sin (w*t)) := by rw [abs_mul,abs_neg,abs_mul]
    _ ≤ |z|+|w| := by
      have h1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one (w*t)) (abs_nonneg z)
      have h2 := mul_le_mul_of_nonneg_left (Real.abs_sin_le_one (w*t)) (abs_nonneg w)
      linarith

theorem primitive_limit (z w : ℝ) (hz : 0 < z) :
    Tendsto (primitive z w) atTop (nhds 0) := by
  have hn : Tendsto (fun t : ℝ => -z*t) atTop atBot := by
    apply tendsto_atBot.mpr
    intro b
    apply eventually_atTop.mpr
    refine ⟨-b/z,?_⟩
    intro t ht
    have h := (div_le_iff₀ hz).mp ht
    linarith only [h, mul_comm t z]
  have he : Tendsto (fun t : ℝ => Real.exp (-z*t)) atTop (nhds 0) :=
    Real.tendsto_exp_atBot.comp hn
  have hb : Tendsto (fun t : ℝ => Real.exp (-z*t)*(|z|+|w|)/(z^2+w^2)) atTop (nhds 0) := by
    simpa using (he.mul_const (|z|+|w|)).div_const (z^2+w^2)
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  simp only [Real.norm_eq_abs]
  exact squeeze_zero (fun _ => abs_nonneg _) (fun t => primitive_bound z w t hz) hb

theorem transform_limit (z w : ℝ) (hz : 0 < z) :
    Tendsto (fun T : ℝ => ∫ t in (0:ℝ)..T,Real.exp (-z*t)*Real.cos (w*t))
      atTop (nhds (z/(z^2+w^2))) := by
  have hd : z^2+w^2 ≠ 0 :=
    ne_of_gt (add_pos_of_pos_of_nonneg (sq_pos_of_pos hz) (sq_nonneg _))
  simp_rw [finite_transform z w _ hd]
  simpa using (primitive_limit z w hz).add_const (z/(z^2+w^2))

-- A nonzero conservative single-mode memory kernel is not pointwise
-- positive friction. It changes sign after a half period.
theorem kernel_negative (w c : ℝ) (hw : w ≠ 0) (hc : c ≠ 0) :
    c^2/w^2*Real.cos (w*(Real.pi/w)) < 0 := by
  rw [show w*(Real.pi/w)=Real.pi by field_simp,Real.cos_pi]
  have hp : 0 < c^2/w^2 := div_pos (sq_pos_of_ne_zero hc) (sq_pos_of_ne_zero hw)
  linarith

#print axioms transform_limit
#print axioms kernel_negative

-- Same collective acceleration, expressed only through present
-- preparation and a finite family of history integrals.
theorem collective_memory {I : Type*} [Fintype I]
    (w c : I → ℝ) (r u : I → ℝ → ℝ) (v : ℝ → ℝ)
    (M τ X a T : ℝ)
    (hw : ∀ i,w i≠0)
    (hr : ∀ i t,HasDerivAt (r i) (u i t-c i/(w i)^2*v t) t)
    (hu : ∀ i t,HasDerivAt (u i) (-(w i)^2*r i t) t)
    (hv : Continuous v) (ha : M*a = -τ*X+∑ i,c i*r i T) :
    M*a+τ*X = ∑ i,c i*(r i 0*Real.cos (w i*T)+u i 0/w i*Real.sin (w i*T)+
      ∫ t in (0:ℝ)..T, -(c i/(w i)^2)*v t*Real.cos (w i*(T-t))) := by
  have h : ∀ i,r i T = r i 0*Real.cos (w i*T)+u i 0/w i*Real.sin (w i*T)+
      ∫ t in (0:ℝ)..T, -(c i/(w i)^2)*v t*Real.cos (w i*(T-t)) := by
    intro i
    have he := mode_memory_integral (w i) (c i) T (r i) (u i) v (hw i) (hr i) (hu i) hv
    linarith only [he]
  rw [ha]
  simp_rw [h]
  ring

theorem spectral_kernel_transform {I : Type*} [Fintype I]
    (z : ℝ) (w c : I → ℝ) (hz : z≠0) (hw : ∀ i,w i≠0) :
    (∑ i,c i^2/(w i)^2*(z/(z^2+(w i)^2)))/z =
      ∑ i,c i^2/((w i)^2*((w i)^2+z^2)) := by
  rw [Finset.sum_div]
  exact Finset.sum_congr rfl (fun i _ => transform_mass_bridge z (w i) (c i) hz (hw i))

#print axioms collective_memory
#print axioms spectral_kernel_transform

end MemoryInertia
end GTRCM
