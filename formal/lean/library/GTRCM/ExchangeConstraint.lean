import GTRCM.PerturbationExclusion
namespace GTRCM
namespace ExchangeConstraint

-- Two comoving energy contributions with the same dilution law.
-- A,b > 0 are background energies on a chosen cut; x,y are
-- fractional perturbations. p,q are fractions exchanged. Same
-- coefficients act on background and perturbations (no modulation).
def left (a b p q : ℝ) : ℝ := (1-p)*a+q*b
def right (a b p q : ℝ) : ℝ := p*a+(1-q)*b

theorem exchange_total (a b p q : ℝ) :
    left a b p q+right a b p q=a+b := by
  unfold left right
  ring

theorem exchange_nonneg (a b p q : ℝ)
    (ha : 0≤a) (hb : 0≤b) (hp : 0≤p) (hp1 : p≤1)
    (hq : 0≤q) (hq1 : q≤1) :
    0≤left a b p q ∧ 0≤right a b p q := by
  exact ⟨add_nonneg (mul_nonneg (sub_nonneg.mpr hp1) ha) (mul_nonneg hq hb),
    add_nonneg (mul_nonneg hp ha) (mul_nonneg (sub_nonneg.mpr hq1) hb)⟩

theorem total_contrast (a b p q x y : ℝ)
    (hl : left a b p q≠0) (hr : right a b p q≠0) :
    (left a b p q*(left (a*x) (b*y) p q/left a b p q)+
      right a b p q*(right (a*x) (b*y) p q/right a b p q))/(a+b) =
      (a*x+b*y)/(a+b) := by
  have h1 : left a b p q*(left (a*x) (b*y) p q/left a b p q) = left (a*x) (b*y) p q := by field_simp
  have h2 : right a b p q*(right (a*x) (b*y) p q/right a b p q) = right (a*x) (b*y) p q := by field_simp
  rw [h1,h2,exchange_total]

theorem difference_numerator (a b p q x y : ℝ) :
    right (a*x) (b*y) p q*left a b p q-
      left (a*x) (b*y) p q*right a b p q =
      a*b*(1-p-q)*(y-x) := by
  unfold left right
  ring

theorem difference_transport (a b p q x y : ℝ)
    (hl : left a b p q≠0) (hr : right a b p q≠0) :
    right (a*x) (b*y) p q/right a b p q -
      left (a*x) (b*y) p q/left a b p q =
      (a*b/(left a b p q*right a b p q))*(1-p-q)*(y-x) := by
  field_simp
  unfold left right
  ring

theorem stationary_background (a b p q : ℝ) (h : p*a=q*b) :
    left a b p q=a ∧ right a b p q=b := by
  unfold left right
  constructor <;> linarith

theorem stationary_difference (a b p q x y : ℝ)
    (ha : a≠0) (hb : b≠0) (h : p*a=q*b) :
    right (a*x) (b*y) p q/b-left (a*x) (b*y) p q/a =
      (1-p-q)*(y-x) := by
  obtain ⟨hl,hr⟩ := stationary_background a b p q h
  have he := difference_transport a b p q x y (hl.symm ▸ ha) (hr.symm ▸ hb)
  rw [hl,hr,div_self (mul_ne_zero ha hb),one_mul] at he
  exact he

-- If p+q=1, mixing eliminates relative contrast in one contact,
-- without eliminating the total perturbation.
theorem complete_mixing (a b p q x y : ℝ)
    (hl : left a b p q≠0) (hr : right a b p q≠0)
    (h : p+q=1) :
    right (a*x) (b*y) p q/right a b p q =
      left (a*x) (b*y) p q/left a b p q := by
  apply sub_eq_zero.mp
  rw [difference_transport a b p q x y hl hr]
  have he : 1-p-q=0 := by linarith
  rw [he,mul_zero,zero_mul]

-- Bound cumulative exchange in a local segment, not a global time.
def residual : List ℝ → ℝ
  | [] => 1
  | d::ds => (1-d)*residual ds

theorem residual_bounds (ds : List ℝ)
    (h : ∀ d∈ds,0≤d ∧ d≤1) :
    0≤residual ds ∧ residual ds≤1 ∧ 1-ds.sum≤residual ds := by
  induction ds with
  | nil => simp [residual]
  | cons d ds ih =>
    have hd := h d (List.mem_cons_self ..)
    have ht := ih (fun v hv => h v (List.mem_cons_of_mem d hv))
    simp only [residual,List.sum_cons]
    refine ⟨mul_nonneg (sub_nonneg.mpr hd.2) ht.1,?_,?_⟩
    · have hh := mul_le_mul_of_nonneg_left ht.2.1 (sub_nonneg.mpr hd.2)
      linarith
    · have hh := mul_nonneg hd.1 (sub_nonneg.mpr ht.2.1)
      nlinarith only [hh,ht.2.2]

theorem residual_lower_sq (ds : List ℝ) (D : ℝ)
    (h : ∀ d∈ds,0≤d ∧ d≤1) (hb : ds.sum≤D) (hD : D≤1) :
    (1-D)^2≤(residual ds)^2 := by
  have hr := residual_bounds ds h
  have hl : 1-D≤residual ds := by linarith [hr.2.2]
  nlinarith [mul_nonneg (sub_nonneg.mpr hl) (add_nonneg hr.1 (sub_nonneg.mpr hD))]

-- The stationary exchange model supplies the former free u-bound.
-- t=f is the fixed-cut weighted total density contrast, NOT
-- automatically a gauge-invariant curvature transfer.
theorem finite_exchange_exclusion (a b c f eps D : ℝ) (ds : List ℝ)
    (h : PerturbationExclusion.Positive a b c) (hc : 0<c)
    (he : 0≤eps) (he1 : eps≤1)
    (hd : ∀ d∈ds,0≤d ∧ d≤1) (hb : ds.sum≤D) (hD : D≤1)
    (hbad : eps*f^2<(1-eps)*(1-D)^2)
    (htot : 0<PerturbationExclusion.powerR a b c f+
      PerturbationExclusion.powerS c (residual ds))
    (hf : PerturbationExclusion.powerS c (residual ds)/
      (PerturbationExclusion.powerR a b c f+
       PerturbationExclusion.powerS c (residual ds))≤eps) : a≠0 := by
  exact PerturbationExclusion.joint_transfer_exclusion a b c f (residual ds)
    eps (f^2) ((1-D)^2) h hc he he1 le_rfl
    (residual_lower_sq ds D hd hb hD) hbad htot hf

-- At a chosen uniform-total-density cut, barotropic equations of
-- state determine the pressure contrast of a compensated density mode.
theorem compensated_pressure (w v x y : ℝ) (h : x+y=0) :
    w*x+v*y=(v-w)*y := by linarith [congrArg (fun z => w*z) h]

theorem equal_eos_no_compensated_pressure (w x y : ℝ) (h : x+y=0) :
    w*x+w*y=0 := by rw [compensated_pressure w w x y h,sub_self,zero_mul]

-- The adiabatic pressure derivative is defined from background
-- derivatives, not from separate conservation of each component.
theorem nonadiabatic_identity (w v a b x y : ℝ) (h : a+b≠0) :
    w*x+v*y-((w*a+v*b)/(a+b))*(x+y) =
      (v-w)*(a*y-b*x)/(a+b) := by
  field_simp
  ring

theorem equal_eos_no_nonadiabatic (w a b x y : ℝ) (h : a+b≠0) :
    w*x+w*y-((w*a+w*b)/(a+b))*(x+y)=0 := by
  rw [nonadiabatic_identity w w a b x y h,sub_self,zero_mul,zero_div]

#print axioms exchange_total
#print axioms exchange_nonneg
#print axioms total_contrast
#print axioms difference_numerator
#print axioms difference_transport
#print axioms stationary_background
#print axioms stationary_difference
#print axioms complete_mixing
#print axioms residual_bounds
#print axioms residual_lower_sq
#print axioms finite_exchange_exclusion
#print axioms compensated_pressure
#print axioms equal_eos_no_compensated_pressure
#print axioms nonadiabatic_identity
#print axioms equal_eos_no_nonadiabatic

end ExchangeConstraint
end GTRCM
