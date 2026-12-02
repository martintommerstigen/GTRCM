import GTRCM.CosmicExclusion
namespace GTRCM
namespace PerturbationExclusion

-- Chosen linear two-mode covariance representation at a fixed k.
-- a,c are auto-powers; b is cross-power. R=X+tY, S=uY.
def Positive (a b c : ℝ) : Prop := 0≤a ∧ 0≤c ∧ b^2≤a*c

def powerR (a b c t : ℝ) : ℝ := a+2*t*b+t^2*c
def powerS (c u : ℝ) : ℝ := u^2*c
def cross (b c t u : ℝ) : ℝ := u*(b+t*c)

theorem determinant_transport (a b c t u : ℝ) :
    powerR a b c t * powerS c u - (cross b c t u)^2 =
      u^2*(a*c-b^2) := by
  unfold powerR powerS cross
  ring

theorem zero_seed_cross (a b c : ℝ) (h : Positive a b c)
    (ha : a=0) : b=0 := by
  have hb := h.2.2
  rw [ha,zero_mul] at hb
  nlinarith [sq_nonneg b]

theorem zero_entropy_cross (a b c : ℝ) (h : Positive a b c)
    (hc : c=0) : b=0 := by
  have hb := h.2.2
  rw [hc,mul_zero] at hb
  nlinarith [sq_nonneg b]

theorem powerR_nonneg (a b c t : ℝ) (h : Positive a b c) :
    0≤powerR a b c t := by
  by_cases hc : c=0
  · rw [zero_entropy_cross a b c h hc,hc]
    simpa [powerR] using h.1
  · have hc' : 0<c := lt_of_le_of_ne h.2.1 (Ne.symm hc)
    have he : c*powerR a b c t = a*c-b^2+(b+t*c)^2 := by unfold powerR; ring
    have hh : 0≤c*powerR a b c t := by
      rw [he]
      exact add_nonneg (sub_nonneg.mpr h.2.2) (sq_nonneg _)
    exact nonneg_of_mul_nonneg_right hh hc'

theorem positive_transport (a b c t u : ℝ) (h : Positive a b c) :
    Positive (powerR a b c t) (cross b c t u) (powerS c u) := by
  refine ⟨powerR_nonneg a b c t h,mul_nonneg (sq_nonneg u) h.2.1,?_⟩
  apply sub_nonneg.mp
  rw [determinant_transport]
  exact mul_nonneg (sq_nonneg u) (sub_nonneg.mpr h.2.2)

theorem pure_conversion_rank_one (a b c t u : ℝ) (h : Positive a b c)
    (ha : a=0) :
    (cross b c t u)^2=powerR a b c t * powerS c u := by
  have hb := zero_seed_cross a b c h ha
  rw [ha,hb]
  unfold cross powerR powerS
  ring

theorem positive_determinant_excludes_pure_conversion (a b c t u : ℝ)
    (h : Positive a b c)
    (hd : 0<powerR a b c t*powerS c u-(cross b c t u)^2) : a≠0 := by
  intro ha
  rw [pure_conversion_rank_one a b c t u h ha,sub_self] at hd
  exact (lt_irrefl 0) hd

-- A bound on residual entropy fraction is conditional on the specified
-- normalization of S and on the same physical transfer.
theorem fraction_iff (A C eps : ℝ) (h : 0<A+C) :
    C/(A+C)≤eps ↔ (1-eps)*C≤eps*A := by
  rw [div_le_iff₀ h]
  constructor <;> intro he <;> linarith

theorem pure_conversion_requires_ratio (a b c t u eps : ℝ)
    (h : Positive a b c) (ha : a=0) (hc : 0<c)
    (htot : 0<powerR a b c t+powerS c u)
    (hf : powerS c u/(powerR a b c t+powerS c u)≤eps) :
    (1-eps)*u^2≤eps*t^2 := by
  have hh := (fraction_iff _ _ _ htot).mp hf
  rw [ha,zero_seed_cross a b c h ha] at hh
  unfold powerR powerS at hh
  have he : ((1-eps)*u^2-eps*t^2)*c≤0 := by nlinarith only [hh]
  exact sub_nonpos.mp (nonpos_of_mul_nonpos_left he hc)

-- If the same physical model bounds conversion and residual transfer,
-- two independent constraints may exclude the whole pure-seed class.
theorem joint_transfer_exclusion (a b c t u eps T U : ℝ)
    (h : Positive a b c) (hc : 0<c)
    (he : 0≤eps) (he1 : eps≤1)
    (ht : t^2≤T) (hu : U≤u^2)
    (hbad : eps*T<(1-eps)*U)
    (htot : 0<powerR a b c t+powerS c u)
    (hf : powerS c u/(powerR a b c t+powerS c u)≤eps) : a≠0 := by
  intro ha
  have h1 := pure_conversion_requires_ratio a b c t u eps h ha hc htot hf
  have h2 := mul_le_mul_of_nonneg_left hu (sub_nonneg.mpr he1)
  have h3 := mul_le_mul_of_nonneg_left ht he
  linarith

-- An independently bounded positive component ratio q limits its
-- fraction of total density, provided the background model is shared.
theorem component_fraction_bound (q e : ℝ)
    (hq : 0≤q) (h : q≤e) : q/(1+q)≤e/(1+e) := by
  apply (div_le_div_iff₀ (by linarith : 0<1+q) (by linarith : 0<1+e)).mpr
  nlinarith only [h]

-- Explicit parameter family: pure conversion with no residual transfer.
-- No upper bound on hidden initial power from residual power alone.
theorem invisible_residual (c : ℝ) : powerS c 0=0 := by simp [powerS]

theorem pure_conversion_no_residual (c t : ℝ) (hc : 0<c) (ht : t≠0) :
    0<powerR 0 0 c t ∧ powerS c 0=0 ∧ cross 0 c t 0=0 := by
  refine ⟨?_,invisible_residual c,?_⟩
  · unfold powerR
    simpa using mul_pos (sq_pos_of_ne_zero ht) hc
  · simp [cross]

-- Same curvature power, arbitrarily different source power when the
-- transfer is uncalibrated; explicit positive family.
theorem unbounded_source_alias (A c : ℝ) (hA : 0<A) (hc : 0<c) :
    ∃ t : ℝ,powerR 0 0 c t=A ∧ powerS c 0=0 := by
  refine ⟨Real.sqrt (A/c),?_,invisible_residual c⟩
  unfold powerR
  rw [Real.sq_sqrt (div_nonneg hA.le hc.le)]
  field_simp

-- Two density sectors in a chosen slicing. S is their relative
-- fractional contrast, not automatically Planck's entropy variable.
theorem weighted_density_contrast (x y f : ℝ) :
    (1-f)*x+f*y=x+f*(y-x) := by ring

theorem fraction_nonneg (q : ℝ) (hq : 0≤q) : 0≤q/(1+q) :=
  div_nonneg hq (by linarith)

-- The extra-sector fraction and the residual-mode transfer must be
-- linked to one common physical model; this bridge is not derived.
theorem joint_background_exclusion (a b c q e u eps U : ℝ)
    (h : Positive a b c) (hc : 0<c) (hq : 0≤q) (hb : q≤e)
    (he : 0≤eps) (he1 : eps≤1) (hu : U≤u^2)
    (hbad : eps*(e/(1+e))^2<(1-eps)*U)
    (htot : 0<powerR a b c (q/(1+q))+powerS c u)
    (hf : powerS c u/(powerR a b c (q/(1+q))+powerS c u)≤eps) : a≠0 := by
  have hle := component_fraction_bound q e hq hb
  have hn := fraction_nonneg q hq
  have ht : (q/(1+q))^2≤(e/(1+e))^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hle) (add_nonneg hn (hn.trans hle))]
  exact joint_transfer_exclusion a b c _ u eps _ U h hc he he1 ht hu hbad htot hf

theorem illustrative_exclusion (a b c q u : ℝ)
    (h : Positive a b c) (hc : 0<c) (hq : 0≤q) (hb : q≤1/10)
    (hu : 1/4≤u^2)
    (htot : 0<powerR a b c (q/(1+q))+powerS c u)
    (hf : powerS c u/(powerR a b c (q/(1+q))+powerS c u)≤1/40) : a≠0 := by
  exact joint_background_exclusion a b c q (1/10) u (1/40) (1/4)
    h hc hq hb (by norm_num) (by norm_num) hu (by norm_num) htot hf

#print axioms determinant_transport
#print axioms zero_seed_cross
#print axioms zero_entropy_cross
#print axioms powerR_nonneg
#print axioms positive_transport
#print axioms pure_conversion_rank_one
#print axioms positive_determinant_excludes_pure_conversion
#print axioms fraction_iff
#print axioms pure_conversion_requires_ratio
#print axioms joint_transfer_exclusion
#print axioms component_fraction_bound
#print axioms invisible_residual
#print axioms pure_conversion_no_residual
#print axioms unbounded_source_alias
#print axioms weighted_density_contrast
#print axioms fraction_nonneg
#print axioms joint_background_exclusion
#print axioms illustrative_exclusion

end PerturbationExclusion
end GTRCM
