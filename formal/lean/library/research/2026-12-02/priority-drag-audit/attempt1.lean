import GTRCM.MemoryInertia
namespace GTRCM.NoiseAlias

-- Difference of covariance kernels of two normalized harmonic modes.
noncomputable def defect (t u : ℝ) : ℝ :=
  Real.cos (t+u) - (Real.cos (t-3*u)+Real.cos (3*t-u))/2

noncomputable def equilibrium (t u : ℝ) : ℝ :=
  Real.cos (t-u)+Real.cos (3*(t-u))

noncomputable def alternative (e t u : ℝ) : ℝ :=
  equilibrium t u + e*defect t u

theorem diagonal_defect (t : ℝ) : defect t t=0 := by
  unfold defect
  rw [show t+t=2*t by ring,show t-3*t= -(2*t) by ring,
      show 3*t-t=2*t by ring,Real.cos_neg]
  ring

theorem equal_time (e t : ℝ) : alternative e t t=equilibrium t t := by
  simp [alternative,diagonal_defect]

theorem equilibrium_stationary (t u a : ℝ) :
    equilibrium (t+a) (u+a)=equilibrium t u := by
  unfold equilibrium
  rw [show t+a-(u+a)=t-u by ring]

-- H has diagonal (1,-1,0,0), off-diagonal H13=H31=H24=H42=-1/2.
-- I + H/2 is strictly positive definite, via squares.
theorem covariance_positive (a b c d : ℝ)
    (h : a ≠ 0 ∨ b ≠ 0 ∨ c ≠ 0 ∨ d ≠ 0) :
    0 < (3/2)*a^2+(1/2)*b^2+c^2+d^2-(a*c+b*d)/2 := by
  have hp : 0 < a^2+b^2+c^2+d^2 := by
    rcases h with h|h|h|h
    · nlinarith [sq_pos_of_ne_zero h,sq_nonneg b,sq_nonneg c,sq_nonneg d]
    · nlinarith [sq_nonneg a,sq_pos_of_ne_zero h,sq_nonneg c,sq_nonneg d]
    · nlinarith [sq_nonneg a,sq_nonneg b,sq_pos_of_ne_zero h,sq_nonneg d]
    · nlinarith [sq_nonneg a,sq_nonneg b,sq_nonneg c,sq_pos_of_ne_zero h]
  nlinarith [sq_nonneg (a-c),sq_nonneg (b-d)]

theorem covariance_trace : (3/2:ℝ)+1/2+1+1=1+1+1+1 := by norm_num

-- Direct bilinear readout from the covariance perturbation H.
theorem covariance_expansion (t u : ℝ) :
    defect t u =
      Real.cos t*Real.cos u-Real.sin t*Real.sin u-
      (Real.cos t*Real.cos (3*u)+Real.sin t*Real.sin (3*u)+
       Real.cos (3*t)*Real.cos u+Real.sin (3*t)*Real.sin u)/2 := by
  unfold defect
  rw [Real.cos_add,Real.cos_sub,Real.cos_sub]
  ring

theorem half_period_witness : defect 0 (Real.pi/3)=3/4 := by
  unfold defect
  rw [zero_add,zero_mul,zero_sub,Real.cos_neg,Real.cos_pi_div_three,
      show 3*(Real.pi/3)=Real.pi by ring,Real.cos_pi,
      show (0:ℝ)-Real.pi/3= -(Real.pi/3) by ring,
      Real.cos_neg,Real.cos_pi_div_three]
  norm_num

theorem alias_break :
    alternative (1/2) 0 (Real.pi/3)-equilibrium 0 (Real.pi/3)=3/8 := by
  unfold alternative
  rw [half_period_witness]
  ring

#print axioms diagonal_defect
#print axioms equal_time
#print axioms equilibrium_stationary
#print axioms covariance_positive
#print axioms covariance_trace
#print axioms covariance_expansion
#print axioms half_period_witness
#print axioms alias_break
end GTRCM.NoiseAlias
