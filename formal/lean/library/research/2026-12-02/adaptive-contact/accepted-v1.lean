import GTRCM.ContactEnergy
namespace GTRCM
namespace AdaptiveContact
open BigOperators ContactEnergy

-- Fixed autonomous Hamiltonian, but the contact coefficients are state dependent.
-- Equilibrium of mode i: (a_i+d_i*q)*X. All masses normalized to one.
noncomputable def coupling (a d q : ℝ) : ℝ := a+d*q
noncomputable def residual (a d X q z : ℝ) : ℝ := z-coupling a d q*X

theorem residual_derivative (a d : ℝ) (X q z : ℝ → ℝ) (v p u t : ℝ)
    (hX : HasDerivAt X v t) (hq : HasDerivAt q p t) (hz : HasDerivAt z u t) :
    HasDerivAt (fun s => residual a d (X s) (q s) (z s))
      (u-coupling a d (q t)*v-d*X t*p) t := by
  unfold residual coupling
  convert hz.sub (((hasDerivAt_const t a).add (hq.const_mul d)).mul hX) using 1
  ring

theorem mode_power (w a d q X r u v p : ℝ) :
    u*(-w^2*r)+w^2*r*(u-coupling a d q*v-d*X*p) =
      -(w^2*r*coupling a d q)*v-(w^2*r*d*X)*p := by
  ring

theorem mode_energy_derivative (w a d : ℝ) (X q z u : ℝ → ℝ)
    (v p t : ℝ)
    (hX : HasDerivAt X v t) (hq : HasDerivAt q p t)
    (hz : HasDerivAt z (u t) t)
    (hu : HasDerivAt u (-w^2*residual a d (X t) (q t) (z t)) t) :
    HasDerivAt (fun s => ((u s)^2+w^2*(residual a d (X s) (q s) (z s))^2)/2)
      (-(w^2*residual a d (X t) (q t) (z t)*coupling a d (q t))*v-
       (w^2*residual a d (X t) (q t) (z t)*d*X t)*p) t := by
  have hr := residual_derivative a d X q z v p (u t) t hX hq hz
  convert ((hu.pow 2).add ((hr.pow 2).const_mul (w^2))).div_const 2 using 1
  ring

theorem two_port_balance {I : Type*} [Fintype I]
    (w a d r u : I → ℝ) (X q v p k : ℝ) :
    v*(∑ i,(w i)^2*r i*coupling (a i) (d i) q)+
    p*(-k*q+∑ i,(w i)^2*r i*d i*X)+k*q*p+
    ∑ i,(u i*(-(w i)^2*r i)+(w i)^2*r i*(u i-coupling (a i) (d i) q*v-d i*X*p))=0 := by
  simp_rw [mode_power,neg_mul]
  simp only [Finset.sum_sub_distrib,Finset.sum_neg_distrib, ← Finset.sum_mul]
  ring

-- The frozen coordinate response at fixed bath coordinates, not a dynamic probe.
theorem frozen_contact_response (w a d q z X h : ℝ) :
    w^2*coupling a d q*residual a d (X+h) q z-
    w^2*coupling a d q*residual a d X q z =
      -(w^2*(coupling a d q)^2)*h := by
  unfold residual
  ring

theorem frozen_total_response {I : Type*} [Fintype I]
    (w a d z : I → ℝ) (q X h : ℝ) :
    (∑ i,(w i)^2*coupling (a i) (d i) q*residual (a i) (d i) (X+h) q (z i))-
    (∑ i,(w i)^2*coupling (a i) (d i) q*residual (a i) (d i) X q (z i)) =
      -(∑ i,(w i)^2*(coupling (a i) (d i) q)^2)*h := by
  rw [← Finset.sum_sub_distrib]
  simp_rw [frozen_contact_response]
  rw [← Finset.sum_mul,Finset.sum_neg_distrib]

-- Reconfiguration opens an initially dark direction at a quantifiable cost
-- in contact displacement, holding the compared internal x fixed.
theorem contact_shift {I : Type*} [Fintype I] (b d x : I → ℝ) (q : ℝ) :
    dot (fun i => b i+q*d i) x-dot b x=q*dot d x := by
  unfold dot
  simp_rw [add_mul, mul_assoc, Finset.sum_add_distrib, ← Finset.mul_sum]
  ring

theorem dark_activation_bound {I : Type*} [Fintype I] (b d x : I → ℝ)
    (q : ℝ) (hd : 0 < sqNorm d) (hx : dot b x=0) :
    (dot (fun i => b i+q*d i) x)^2 ≤ q^2*sqNorm d*sqNorm x := by
  have h := contact_shift b d x q
  rw [hx,sub_zero] at h
  rw [h,mul_pow,mul_assoc]
  exact mul_le_mul_of_nonneg_left (sharp_force_bound d x hd) (sq_nonneg q)

theorem two_mode_budget (q : ℝ) : 1+q^2 ≥ 1 := by nlinarith [sq_nonneg q]

theorem different_budget (q : ℝ) (h : q ≠ 0) : 1+q^2 > 1 := by
  nlinarith [sq_pos_of_ne_zero h]

-- Explicit phase-dependent gate force in the selected two-mode example.
theorem gate_force (X q z : ℝ) : X*(z-q*X)=X*z-q*X^2 := by ring

theorem initial_gate_difference (X : ℝ) :
    X*(1-0*X)-X*(0-0*X)=X := by ring


theorem effective_drive_energy (w a d T : ℝ) (X q z u v p : ℝ → ℝ)
    (hw : w ≠ 0)
    (hX : ∀ t, HasDerivAt X (v t) t) (hq : ∀ t, HasDerivAt q (p t) t)
    (hz : ∀ t, HasDerivAt z (u t) t)
    (hu : ∀ t, HasDerivAt u (-w^2*residual a d (X t) (q t) (z t)) t)
    (hv : Continuous v) (hp : Continuous p)
    (hr0 : residual a d (X 0) (q 0) (z 0)=0) (hu0 : u 0=0) :
    ((u T)^2+w^2*(residual a d (X T) (q T) (z T))^2)/2 =
      w^2*((∫ t in (0:ℝ)..T,(coupling a d (q t)*v t+d*X t*p t)*Real.cos (w*(T-t)))^2+
           (∫ t in (0:ℝ)..T,(coupling a d (q t)*v t+d*X t*p t)*Real.sin (w*(T-t)))^2)/2 := by
  let r : ℝ → ℝ := fun t => residual a d (X t) (q t) (z t)
  let V : ℝ → ℝ := fun t => coupling a d (q t)*v t+d*X t*p t
  have hxc : Continuous X := continuous_iff_continuousAt.mpr (fun t => (hX t).continuousAt)
  have hqc : Continuous q := continuous_iff_continuousAt.mpr (fun t => (hq t).continuousAt)
  have hVc : Continuous V := by dsimp [V,coupling]; fun_prop
  have he := FiniteEnergy.relaxed_mode_energy w (w^2) T r u V hw
    (fun t => by
      have h := residual_derivative a d X q z (v t) (p t) (u t) t (hX t) (hq t) (hz t)
      have hww : w^2/w^2=1 := div_self (pow_ne_zero _ hw)
      rw [hww,one_mul]
      convert h using 1; dsimp [r,V]; ring)
    hu hVc hr0 hu0
  have hww : (w^2)^2/w^2=w^2 := by field_simp; ring
  rw [hww] at he
  exact he

theorem effective_drive_bound (w a d T : ℝ) (X q z u v p : ℝ → ℝ)
    (hw : w ≠ 0) (hT : 0 ≤ T)
    (hX : ∀ t, HasDerivAt X (v t) t) (hq : ∀ t, HasDerivAt q (p t) t)
    (hz : ∀ t, HasDerivAt z (u t) t)
    (hu : ∀ t, HasDerivAt u (-w^2*residual a d (X t) (q t) (z t)) t)
    (hv : Continuous v) (hp : Continuous p)
    (hr0 : residual a d (X 0) (q 0) (z 0)=0) (hu0 : u 0=0) :
    ((u T)^2+w^2*(residual a d (X T) (q T) (z T))^2)/2 ≤
      w^2*(∫ t in (0:ℝ)..T,|coupling a d (q t)*v t+d*X t*p t|)^2/2 := by
  rw [effective_drive_energy w a d T X q z u v p hw hX hq hz hu hv hp hr0 hu0]
  have hxc : Continuous X := continuous_iff_continuousAt.mpr (fun t => (hX t).continuousAt)
  have hqc : Continuous q := continuous_iff_continuousAt.mpr (fun t => (hq t).continuousAt)
  have hV : Continuous (fun t => coupling a d (q t)*v t+d*X t*p t) := by unfold coupling; fun_prop
  exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left
    (FiniteEnergy.quadrature_bound _ w T hT hV) (sq_nonneg w)) (by norm_num)



theorem total_energy_derivative {I : Type*} [Fintype I]
    (w a d : I → ℝ) (X q v p : ℝ → ℝ) (z u : I → ℝ → ℝ) (k t : ℝ)
    (hX : HasDerivAt X (v t) t) (hq : HasDerivAt q (p t) t)
    (hz : ∀ i,HasDerivAt (z i) (u i t) t)
    (hu : ∀ i,HasDerivAt (u i) (-(w i)^2*residual (a i) (d i) (X t) (q t) (z i t)) t)
    (hv : HasDerivAt v (∑ i,(w i)^2*residual (a i) (d i) (X t) (q t) (z i t)*coupling (a i) (d i) (q t)) t)
    (hp : HasDerivAt p (-k*q t+∑ i,(w i)^2*residual (a i) (d i) (X t) (q t) (z i t)*d i*X t) t) :
    HasDerivAt (fun s => ((v s)^2+(p s)^2+k*(q s)^2)/2+
      ∑ i,((u i s)^2+(w i)^2*(residual (a i) (d i) (X s) (q s) (z i s))^2)/2) 0 t := by
  have hb := HasDerivAt.sum (u := Finset.univ) (fun i _ =>
    mode_energy_derivative (w i) (a i) (d i) X q (z i) (u i) (v t) (p t) t hX hq (hz i) (hu i))
  convert (((hv.pow 2).add (hp.pow 2)).add ((hq.pow 2).const_mul k)).div_const 2 |>.add hb using 1
  have he := two_port_balance w a d
    (fun i => residual (a i) (d i) (X t) (q t) (z i t)) (fun i => u i t) (X t) (q t) (v t) (p t) k
  simp_rw [mode_power] at he
  linarith only [he, show (2*v t*(∑ i,(w i)^2*residual (a i) (d i) (X t) (q t) (z i t)*coupling (a i) (d i) (q t))+
    2*p t*(-k*q t+∑ i,(w i)^2*residual (a i) (d i) (X t) (q t) (z i t)*d i*X t)+
    k*(2*q t*p t))/2 = v t*(∑ i,(w i)^2*residual (a i) (d i) (X t) (q t) (z i t)*coupling (a i) (d i) (q t))+
    p t*(-k*q t+∑ i,(w i)^2*residual (a i) (d i) (X t) (q t) (z i t)*d i*X t)+k*q t*p t by ring]



-- A fixed energy budget bounds the change of this contact's local
-- frozen stiffness. No separate free reconfiguration resource.
theorem gate_budget_bound (k H q : ℝ) (hk : 0 < k) (he : k*q^2/2 ≤ H) :
    1+q^2 ≤ 1+2*H/k := by
  have h : q^2 ≤ 2*H/k := (le_div_iff₀ hk).mpr (by linarith only [he, mul_comm (q^2) k])
  linarith

theorem dark_force_energy_bound {I : Type*} [Fintype I] (b d x : I → ℝ)
    (q k H : ℝ) (hk : 0 < k) (he : k*q^2/2 ≤ H)
    (hd : 0 < sqNorm d) (hx : dot b x=0) :
    (dot (fun i => b i+q*d i) x)^2 ≤ (2*H/k)*sqNorm d*sqNorm x := by
  have hq : q^2 ≤ 2*H/k := (le_div_iff₀ hk).mpr (by linarith only [he, mul_comm (q^2) k])
  exact (dark_activation_bound b d x q hd hx).trans
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hq hd.le) (sqNorm_nonneg x))

-- In the two-mode experiment, gate acceleration is -k*q+X*(z-q*X).
-- At X=q=p=0 and Xdot=1, its initial derivative is exactly z.
theorem gate_initial_jerk (k : ℝ) (X q z : ℝ → ℝ) (u : ℝ)
    (hX : HasDerivAt X 1 0) (hq : HasDerivAt q 0 0) (hz : HasDerivAt z u 0)
    (hX0 : X 0=0) (hq0 : q 0=0) :
    HasDerivAt (fun t => -k*q t+X t*(z t-q t*X t)) (z 0) 0 := by
  have h := (hq.const_mul (-k)).add (hX.mul (hz.sub (hq.mul hX)))
  convert h using 1
  simp [hX0,hq0]


#print axioms residual_derivative
#print axioms mode_power
#print axioms mode_energy_derivative
#print axioms two_port_balance
#print axioms frozen_contact_response
#print axioms frozen_total_response
#print axioms contact_shift
#print axioms dark_activation_bound
#print axioms two_mode_budget
#print axioms different_budget
#print axioms gate_force
#print axioms initial_gate_difference
#print axioms effective_drive_energy
#print axioms effective_drive_bound
#print axioms total_energy_derivative
#print axioms gate_budget_bound
#print axioms dark_force_energy_bound
#print axioms gate_initial_jerk

end AdaptiveContact
end GTRCM
