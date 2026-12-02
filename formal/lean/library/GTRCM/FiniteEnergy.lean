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
    simp only [hr0,hu0,zero_mul,mul_zero,sub_zero] at h
    rw [← h, ← intervalIntegral.integral_const_mul]
    congr 1
    funext t
    ring

-- Given an independently established squared amplitude bound, sum with
-- nonnegative weights; no distribution or number of modes prescribed.
theorem spectral_energy_bound {I : Type*} [Fintype I]
    (a A B q : I → ℝ) (L : ℝ)
    (ha : ∀ i, 0 ≤ a i) 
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


theorem quadrature_bound (v : ℝ → ℝ) (w T : ℝ) (hT : 0 ≤ T)
    (hv : Continuous v) :
    (∫ t in (0:ℝ)..T,v t*Real.cos (w*(T-t)))^2+
    (∫ t in (0:ℝ)..T,v t*Real.sin (w*(T-t)))^2 ≤
    (∫ t in (0:ℝ)..T,|v t|)^2 := by
  let C : ℝ → ℝ := fun t => Real.cos (w*(T-t))
  let D : ℝ → ℝ := fun t => Real.sin (w*(T-t))
  let A := ∫ t in (0:ℝ)..T,v t*C t
  let B := ∫ t in (0:ℝ)..T,v t*D t
  let L := ∫ t in (0:ℝ)..T,|v t|
  let q := Real.sqrt (A^2+B^2)
  have hq : 0 ≤ q := Real.sqrt_nonneg _
  have hq2 : q^2=A^2+B^2 := Real.sq_sqrt (by positivity)
  have hL : 0 ≤ L := intervalIntegral.integral_nonneg_of_forall hT (fun _ => abs_nonneg _)
  have hcd (t : ℝ) : C t^2+D t^2=1 := by
    dsimp [C,D]
    linarith [Real.sin_sq_add_cos_sq (w*(T-t))]
  have hdot (t : ℝ) : |A*C t+B*D t| ≤ q := by
    have he : (A*C t+B*D t)^2+(A*D t-B*C t)^2=(A^2+B^2)*(C t^2+D t^2) := by ring
    rw [hcd t,mul_one,← hq2] at he
    have hh : (A*C t+B*D t)^2 ≤ q^2 := by nlinarith [sq_nonneg (A*D t-B*C t)]
    simpa [abs_of_nonneg hq] using (sq_le_sq.mp hh)
  have hm (t : ℝ) : v t*(A*C t+B*D t) ≤ q*|v t| := by
    calc
      _ ≤ |v t*(A*C t+B*D t)| := le_abs_self _
      _ = |v t| *|A*C t+B*D t| := abs_mul _ _
      _ ≤ |v t| *q := mul_le_mul_of_nonneg_left (hdot t) (abs_nonneg _)
      _ = _ := mul_comm _ _
  have hc : Continuous C := by dsimp [C]; fun_prop
  have hd : Continuous D := by dsimp [D]; fun_prop
  have hleft : Continuous (fun t => v t*(A*C t+B*D t)) := by fun_prop
  have hright : Continuous (fun t => q*|v t|) := continuous_const.mul hv.abs
  have hi : (∫ t in (0:ℝ)..T,v t*(A*C t+B*D t)) ≤ (∫ t in (0:ℝ)..T,q*|v t|) := intervalIntegral.integral_mono_on hT (hleft.intervalIntegrable 0 T)
    (hright.intervalIntegrable 0 T) (fun t _ => hm t)
  have hsplit : (∫ t in (0:ℝ)..T,v t*(A*C t+B*D t)) = A^2+B^2 := by
    calc
      _ = ∫ t in (0:ℝ)..T, A*(v t*C t)+B*(v t*D t) := by
        congr 1
        funext t
        ring
      _ = _ := by
        rw [intervalIntegral.integral_add
          ((continuous_const.mul (hv.mul hc)).intervalIntegrable 0 T)
          ((continuous_const.mul (hv.mul hd)).intervalIntegrable 0 T),
          intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul]
        change A*A+B*B=A^2+B^2
        ring
  rw [hsplit,intervalIntegral.integral_const_mul] at hi
  change A^2+B^2 ≤ q*L at hi
  have hqL : q ≤ L := by
    by_contra! h
    have hp : 0 < q := lt_of_le_of_lt hL h
    have hh := mul_lt_mul_of_pos_left h hp
    nlinarith only [hh,hi,hq2]
  change A^2+B^2 ≤ L^2
  rw [← hq2]
  exact (sq_le_sq₀ hq hL).mpr hqL



theorem zero_endpoint_quadratures (v g : ℝ → ℝ) (w T : ℝ)
    (hv : Continuous v) (hg : Continuous g)
    (hvg : ∀ t,HasDerivAt v (g t) t)
    (h0 : v 0 = 0) (h1 : v T = 0) :
    w*(∫ t in (0:ℝ)..T,v t*Real.cos (w*(T-t))) =
      (∫ t in (0:ℝ)..T,g t*Real.sin (w*(T-t))) ∧
    w*(∫ t in (0:ℝ)..T,v t*Real.sin (w*(T-t))) =
      -(∫ t in (0:ℝ)..T,g t*Real.cos (w*(T-t))) := by
  let C : ℝ → ℝ := fun t => Real.cos (w*(T-t))
  let D : ℝ → ℝ := fun t => Real.sin (w*(T-t))
  have hc : Continuous C := by dsimp [C]; fun_prop
  have hd : Continuous D := by dsimp [D]; fun_prop
  have harg (t : ℝ) : HasDerivAt (fun x : ℝ => w*(T-x)) (-w) t := by
    convert (hasDerivAt_const t w).mul ((hasDerivAt_const t T).sub (hasDerivAt_id t)) using 1; simp
  have hc' (t : ℝ) : HasDerivAt C (w*D t) t := by
    convert (Real.hasDerivAt_cos (w*(T-t))).comp t (harg t) using 1
    simp [D]
    ring
  have hd' (t : ℝ) : HasDerivAt D (-w*C t) t := by
    convert (Real.hasDerivAt_sin (w*(T-t))).comp t (harg t) using 1
    simp [C]
    ring
  have hs (t : ℝ) : HasDerivAt (fun x => v x*D x) (g t*D t-w*(v t*C t)) t := by
    convert (hvg t).mul (hd' t) using 1
    ring
  have ht (t : ℝ) : HasDerivAt (fun x => v x*C x) (g t*C t+w*(v t*D t)) t := by
    convert (hvg t).mul (hc' t) using 1
    ring
  have es := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t _ => hs t)
    (((hg.mul hd).sub (continuous_const.mul (hv.mul hc))).intervalIntegrable 0 T)
  have et := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t _ => ht t)
    (((hg.mul hc).add (continuous_const.mul (hv.mul hd))).intervalIntegrable 0 T)
  rw [intervalIntegral.integral_sub ((hg.mul hd).intervalIntegrable 0 T)
    ((continuous_const.mul (hv.mul hc)).intervalIntegrable 0 T),
    intervalIntegral.integral_const_mul] at es
  rw [intervalIntegral.integral_add ((hg.mul hc).intervalIntegrable 0 T)
    ((continuous_const.mul (hv.mul hd)).intervalIntegrable 0 T),
    intervalIntegral.integral_const_mul] at et
  simp only [h0,h1,zero_mul,sub_zero] at es et
  change w*(∫ t in (0:ℝ)..T,v t*C t) = (∫ t in (0:ℝ)..T,g t*D t) ∧
    w*(∫ t in (0:ℝ)..T,v t*D t) = -(∫ t in (0:ℝ)..T,g t*C t)
  constructor <;> linarith only [es,et]

theorem acceleration_quadrature_bound (v g : ℝ → ℝ) (w T : ℝ)
    (hw : w ≠ 0) (hT : 0 ≤ T) (hv : Continuous v) (hg : Continuous g)
    (hvg : ∀ t,HasDerivAt v (g t) t) (h0 : v 0 = 0) (h1 : v T = 0) :
    (∫ t in (0:ℝ)..T,v t*Real.cos (w*(T-t)))^2+
    (∫ t in (0:ℝ)..T,v t*Real.sin (w*(T-t)))^2 ≤
    (1/w^2)*(∫ t in (0:ℝ)..T,|g t|)^2 := by
  obtain ⟨ha,hb⟩ := zero_endpoint_quadratures v g w T hv hg hvg h0 h1
  have he := quadrature_bound g w T hT hg
  have hA := congrArg (fun x : ℝ => x^2) ha
  have hB := congrArg (fun x : ℝ => x^2) hb
  simp only [mul_pow,neg_sq] at hA hB
  rw [one_div, mul_comm ((w^2)⁻¹), ← div_eq_mul_inv]
  -- multiply the original inequality by the positive squared frequency
  apply (le_div_iff₀ (sq_pos_of_ne_zero hw)).mpr
  nlinarith only [hA,hB,he]



theorem total_relaxed_velocity_bound {I : Type*} [Fintype I]
    (w c : I → ℝ) (r u : I → ℝ → ℝ) (v : ℝ → ℝ) (T : ℝ)
    (hT : 0 ≤ T) (hw : ∀ i,w i ≠ 0)
    (hr : ∀ i t,HasDerivAt (r i) (u i t-c i/(w i)^2*v t) t)
    (hu : ∀ i t,HasDerivAt (u i) (-(w i)^2*r i t) t)
    (hv : Continuous v) (hr0 : ∀ i,r i 0 = 0) (hu0 : ∀ i,u i 0 = 0) :
    (∑ i,((u i T)^2+(w i)^2*(r i T)^2)/2) ≤
    (∑ i,(c i)^2/(w i)^2)*(∫ t in (0:ℝ)..T,|v t|)^2/2 := by
  let A : I → ℝ := fun i => ∫ t in (0:ℝ)..T,v t*Real.cos (w i*(T-t))
  let B : I → ℝ := fun i => ∫ t in (0:ℝ)..T,v t*Real.sin (w i*(T-t))
  have he : (∑ i,((u i T)^2+(w i)^2*(r i T)^2)/2) =
      ∑ i,(c i)^2/(w i)^2*((A i)^2+(B i)^2)/2 := by
    apply Finset.sum_congr rfl
    intro i _
    exact relaxed_mode_energy (w i) (c i) T (r i) (u i) v (hw i) (hr i) (hu i) hv (hr0 i) (hu0 i)
  rw [he]
  have hb := spectral_energy_bound (fun i => (c i)^2/(w i)^2) A B (fun _ => 1)
    (∫ t in (0:ℝ)..T,|v t|) (fun _ => by positivity)
    (fun i => by simpa [A,B] using quadrature_bound v (w i) T hT hv)
  simpa only [mul_one] using hb

theorem total_relaxed_acceleration_bound {I : Type*} [Fintype I]
    (w c : I → ℝ) (r u : I → ℝ → ℝ) (v g : ℝ → ℝ) (T : ℝ)
    (hT : 0 ≤ T) (hw : ∀ i,w i ≠ 0)
    (hr : ∀ i t,HasDerivAt (r i) (u i t-c i/(w i)^2*v t) t)
    (hu : ∀ i t,HasDerivAt (u i) (-(w i)^2*r i t) t)
    (hv : Continuous v) (hg : Continuous g) (hvg : ∀ t,HasDerivAt v (g t) t)
    (hr0 : ∀ i,r i 0 = 0) (hu0 : ∀ i,u i 0 = 0)
    (h0 : v 0 = 0) (h1 : v T = 0) :
    (∑ i,((u i T)^2+(w i)^2*(r i T)^2)/2) ≤
    (∑ i,((c i)^2/(w i)^2)*(1/(w i)^2))*(∫ t in (0:ℝ)..T,|g t|)^2/2 := by
  let A : I → ℝ := fun i => ∫ t in (0:ℝ)..T,v t*Real.cos (w i*(T-t))
  let B : I → ℝ := fun i => ∫ t in (0:ℝ)..T,v t*Real.sin (w i*(T-t))
  have he : (∑ i,((u i T)^2+(w i)^2*(r i T)^2)/2) =
      ∑ i,(c i)^2/(w i)^2*((A i)^2+(B i)^2)/2 := by
    apply Finset.sum_congr rfl
    intro i _
    exact relaxed_mode_energy (w i) (c i) T (r i) (u i) v (hw i) (hr i) (hu i) hv (hr0 i) (hu0 i)
  rw [he]
  exact spectral_energy_bound (fun i => (c i)^2/(w i)^2) A B (fun i => 1/(w i)^2)
    (∫ t in (0:ℝ)..T,|g t|) (fun _ => by positivity)
    (fun i => acceleration_quadrature_bound v g (w i) T (hw i) hT hv hg hvg h0 h1)


#print axioms backward_sine_derivative
#print axioms mode_sine_integral
#print axioms mode_energy_identity
#print axioms relaxed_mode_energy
#print axioms spectral_energy_bound
#print axioms mode_energy_nonneg
#print axioms preparation_interference
#print axioms return_witness
#print axioms quadrature_bound
#print axioms zero_endpoint_quadratures
#print axioms acceleration_quadrature_bound
#print axioms total_relaxed_velocity_bound
#print axioms total_relaxed_acceleration_bound

end FiniteEnergy
end GTRCM
