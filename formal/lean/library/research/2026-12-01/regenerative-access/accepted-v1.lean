import GTRCM.ConsequenceLearning
open BigOperators
namespace GTRCM
namespace RegenerativeAccess
open ReciprocalTranslation (tv push)

-- Survival and readout on a stipulated finite comparison domain.
-- The terminal failure marker is a modelling/reporting choice.
noncomputable def killedTV {I : Type*} [Fintype I]
    (p q : I → ℝ) (s t : ℝ) : ℝ :=
  (∑ i,|p i-q i|)/2+|s-t|/2

theorem killed_scaled_upper {I : Type*} [Fintype I]
    (p q : I → ℝ) (s t : ℝ)
    (hp : ∀ i,0≤p i) (hpsum : ∑ i,p i=1)
    (ht : 0≤t) (hst : t≤s) :
    killedTV (fun i => s*p i) (fun i => t*q i) s t ≤
      t*tv (fun i => p i-q i)+(s-t) := by
  unfold killedTV ReciprocalTranslation.tv
  rw [abs_of_nonneg (sub_nonneg.mpr hst)]
  have h : (∑ i,|s*p i-t*q i|) ≤
      ∑ i,(t*|p i-q i|+(s-t)*p i) := by
    apply Finset.sum_le_sum
    intro i _
    rw [show s*p i-t*q i=t*(p i-q i)+(s-t)*p i by ring]
    exact (abs_add_le _ _).trans_eq (by
      rw [abs_mul,abs_of_nonneg ht,abs_of_nonneg (mul_nonneg (sub_nonneg.mpr hst) (hp i))])
  rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,hpsum,mul_one] at h
  linarith

theorem killed_scaled_lower {I : Type*} [Fintype I]
    (p q : I → ℝ) (s t : ℝ)
    (hp : ∀ i,0≤p i) (hpsum : ∑ i,p i=1)
    (ht : 0≤t) (hst : t≤s) :
    t*tv (fun i => p i-q i) ≤
      killedTV (fun i => s*p i) (fun i => t*q i) s t := by
  unfold killedTV ReciprocalTranslation.tv
  rw [abs_of_nonneg (sub_nonneg.mpr hst)]
  have h : (∑ i,t*|p i-q i|) ≤
      ∑ i,(|s*p i-t*q i|+(s-t)*p i) := by
    apply Finset.sum_le_sum
    intro i _
    calc
      t*|p i-q i| = |t*(p i-q i)| := by rw [abs_mul,abs_of_nonneg ht]
      _ = |(s*p i-t*q i)+(-(s-t)*p i)| := by congr 1; ring
      _ ≤ _ := ?_
    exact (abs_add_le _ _).trans_eq (by
      rw [abs_of_nonpos (mul_nonpos_of_nonpos_of_nonneg (by linarith) (hp i))]
      ring)
  rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,hpsum,mul_one] at h
  linarith

theorem killed_equal_mass {I : Type*} [Fintype I]
    (p q : I → ℝ) (s : ℝ) (hs : 0≤s) :
    killedTV (fun i => s*p i) (fun i => s*q i) s s =
      s*tv (fun i => p i-q i) := by
  unfold killedTV ReciprocalTranslation.tv
  simp only [sub_self,abs_zero,zero_div,add_zero]
  simp_rw [← mul_sub,abs_mul,abs_of_nonneg hs]
  rw [← Finset.mul_sum]
  ring

theorem killedTV_symm {I : Type*} [Fintype I]
    (p q : I → ℝ) (s t : ℝ) :
    killedTV p q s t=killedTV q p t s := by
  unfold killedTV
  simp_rw [abs_sub_comm]

-- min(s,t) is the retained common mass, not physical substance.
theorem survival_weighted_bounds {I : Type*} [Fintype I]
    (p q : I → ℝ) (s t : ℝ)
    (hp : ∀ i,0≤p i) (hq : ∀ i,0≤q i)
    (hpsum : ∑ i,p i=1) (hqsum : ∑ i,q i=1)
    (hs : 0≤s) (ht : 0≤t) :
    min s t * tv (fun i => p i-q i) ≤ killedTV (fun i => s*p i) (fun i => t*q i) s t ∧
    killedTV (fun i => s*p i) (fun i => t*q i) s t ≤
      min s t * tv (fun i => p i-q i)+|s-t| := by
  by_cases h : t≤s
  · rw [min_eq_right h,abs_of_nonneg (sub_nonneg.mpr h)]
    exact ⟨killed_scaled_lower p q s t hp hpsum ht h,killed_scaled_upper p q s t hp hpsum ht h⟩
  · have h' : s≤t := le_of_not_ge h
    rw [min_eq_left h',killedTV_symm,abs_sub_comm s t,abs_of_nonneg (sub_nonneg.mpr h')]
    have he : tv (fun i => p i-q i)=tv (fun i => q i-p i) := by
      unfold ReciprocalTranslation.tv
      congr 1
      apply Finset.sum_congr rfl
      intro i _
      exact abs_sub_comm _ _
    rw [he]
    exact ⟨killed_scaled_lower q p t s hq hqsum hs h',killed_scaled_upper q p t s hq hqsum hs h'⟩

-- Including the failure record is just an ordinary finite channel.
theorem option_tv {I : Type*} [Fintype I] (d : I → ℝ) (f : ℝ) :
    tv (fun o : Option I => o.elim f d)=tv d+|f|/2 := by
  unfold ReciprocalTranslation.tv
  rw [Fintype.sum_option]
  simp
  ring

theorem survival_channel_budget {I J : Type*} [Fintype I] [Fintype J]
    (d : I → ℝ) (K : I → Option J → ℝ)
    (p q : J → ℝ) (s t : ℝ)
    (hp : ∀ j,0≤p j) (hq : ∀ j,0≤q j)
    (hpsum : ∑ j,p j=1) (hqsum : ∑ j,q j=1)
    (hs : 0≤s) (ht : 0≤t)
    (hk : ∀ i j,0≤K i j) (hks : ∀ i,∑ j,K i j=1)
    (hlive : ∀ j,ReciprocalTranslation.push K d (some j)=s*p j-t*q j)
    (hfail : ReciprocalTranslation.push K d none=t-s) :
    min s t * tv (fun j => p j-q j) ≤ tv d := by
  have he : ReciprocalTranslation.push K d =
      fun o : Option J => o.elim (t-s) (fun j => s*p j-t*q j) := by
    funext o
    cases o with
    | none => exact hfail
    | some j => exact hlive j
  have hc := PhysicalTranslation.contraction d K hk hks
  change tv (ReciprocalTranslation.push K d)≤tv d at hc
  rw [he,option_tv,abs_sub_comm t s] at hc
  have hh := (survival_weighted_bounds p q s t hp hq hpsum hqsum hs ht).1
  unfold killedTV at hh
  exact hh.trans hc

-- No normalization by the count of survivors can be interpreted
-- as creation of unrestricted common-channel distinguishability.
theorem equal_survival_amplification {I J : Type*} [Fintype I] [Fintype J]
    (d : I → ℝ) (K : I → Option J → ℝ)
    (p q : J → ℝ) (s : ℝ)
    (hp : ∀ j,0≤p j) (hq : ∀ j,0≤q j)
    (hpsum : ∑ j,p j=1) (hqsum : ∑ j,q j=1)
    (hs : 0<s)
    (hk : ∀ i j,0≤K i j) (hks : ∀ i,∑ j,K i j=1)
    (hlive : ∀ j,ReciprocalTranslation.push K d (some j)=s*p j-s*q j)
    (hfail : ReciprocalTranslation.push K d none=0) :
    tv (fun j => p j-q j) ≤ tv d/s := by
  apply (le_div_iff₀ hs).mpr
  rw [mul_comm]
  have h := survival_channel_budget d K p q s s hp hq hpsum hqsum hs.le hs.le hk hks hlive (by simpa using hfail)
  simpa using h

#print axioms survival_weighted_bounds
#print axioms survival_channel_budget
#print axioms equal_survival_amplification
end RegenerativeAccess
end GTRCM
