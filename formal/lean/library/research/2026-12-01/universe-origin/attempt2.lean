import GTRCM.LawSelection

namespace GTRCM
namespace UniverseOrigin

-- All quantities describe a chosen effective regime; no state of all reality.
-- Vanja 26 Oct: thin-wall energy divided by 4*pi.
noncomputable def bubbleEnergy (σ Δ R : ℝ) : ℝ := σ*R^2-Δ*R^3/3

theorem bubble_derivative (σ Δ R : ℝ) :
    HasDerivAt (bubbleEnergy σ Δ) (R*(2*σ-Δ*R)) R := by
  unfold bubbleEnergy
  convert (((hasDerivAt_id R).pow 2).const_mul σ).sub
    ((((hasDerivAt_id R).pow 3).const_mul Δ).div_const 3) using 1 <;> simp only [id_eq] <;> ring

theorem bubble_critical_threshold (σ Δ R : ℝ) (hΔ : 0 < Δ) (hR : 0 < R) :
    R*(2*σ-Δ*R) < 0 ↔ 2*σ/Δ < R := by
  rw [div_lt_iff₀ hΔ]
  constructor
  · intro h
    have hh : 2*σ-Δ*R < 0 := by
      by_contra hn
      exact (not_lt_of_ge (mul_nonneg hR.le (le_of_not_gt hn))) h
    linarith [mul_comm Δ R]
  · intro h
    apply mul_neg_of_pos_of_neg hR
    linarith [mul_comm Δ R]

-- Vanja H3, no shell, comoving flat FLRW / positive Schwarzschild mass.
theorem flat_junction_no_turn (M R v : ℝ)
    (hM : 0 < M) (hR : 0 < R) (hj : v^2 = 2*M/R) : v ≠ 0 := by
  intro hz
  rw [hz,zero_pow (by decide : 2 ≠ 0)] at hj
  have hp : 0 < 2*M/R := div_pos (by positivity) hR
  linarith

-- Standard flat radiation GR cannot turn contraction into expansion
-- at positive density; the modified bounce uses a different constraint.
theorem flat_radiation_no_zero (C ρ H : ℝ)
    (hC : 0 < C) (hρ : 0 < ρ) (h : H^2=C*ρ) : H ≠ 0 := by
  intro hzero
  have hp : 0 < C*ρ := mul_pos hC hρ
  rw [hzero] at h
  norm_num at h
  rcases h with h | h <;> linarith

-- Teresa Oct 14: sign of the specified Fourier growth rate.
noncomputable def growthRate (D α l p : ℝ) : ℝ :=
  D * Real.exp (-α) * p^2 * (α * Real.exp (-(l^2*p^2/2)) - 1)

theorem instability_sign (D α l p : ℝ) (hD : 0 < D) (hp : p ≠ 0) :
    0 < growthRate D α l p ↔ 1 < α * Real.exp (-(l^2*p^2/2)) := by
  unfold growthRate
  have hpos : 0 < D * Real.exp (-α) * p^2 :=
    mul_pos (mul_pos hD (Real.exp_pos _)) (sq_pos_of_ne_zero hp)
  rw [mul_pos_iff_of_pos_left hpos, sub_pos]

-- n=2 early-time running-vacuum model (EPJC 76, 2016,
-- doi:10.1140/epjc/s10052-016-4060-6), normalized by rho_I.
-- x=(a/a_eq)^4, with a a chosen effective scale factor.
noncomputable def vac (x : ℝ) : ℝ := 1/(1+x)^2
noncomputable def rad (x : ℝ) : ℝ := x/(1+x)^2
noncomputable def transfer (x : ℝ) : ℝ := 8*x/(1+x)^3

theorem vacuum_derivative (x : ℝ) (hx : 0 ≤ x) :
    HasDerivAt vac (-2/(1+x)^3) x := by
  unfold vac
  have h : 1+x ≠ 0 := by linarith
  convert (hasDerivAt_const x (1:ℝ)).div (((hasDerivAt_const x (1:ℝ)).add (hasDerivAt_id x)).pow 2) (pow_ne_zero _ h) using 1
  simp
  field_simp
  ring

theorem radiation_derivative (x : ℝ) (hx : 0 ≤ x) :
    HasDerivAt rad ((1-x)/(1+x)^3) x := by
  unfold rad
  have h : 1+x ≠ 0 := by linarith
  convert (hasDerivAt_id x).div (((hasDerivAt_const x (1:ℝ)).add (hasDerivAt_id x)).pow 2) (pow_ne_zero _ h) using 1
  simp
  field_simp
  ring

theorem total_density (x : ℝ) (hx : 0 ≤ x) :
    vac x + rad x = 1/(1+x) := by
  unfold vac rad
  have h : 1+x ≠ 0 := by linarith
  field_simp
  ring

-- d/dN = 4*x*d/dx, N=log(a/a_eq); Q/H normalized by rho_I.
theorem vacuum_balance (x : ℝ) (hx : 0 ≤ x) :
    4*x*deriv vac x = -transfer x := by
  rw [(vacuum_derivative x hx).deriv]
  unfold transfer
  ring

theorem radiation_balance (x : ℝ) (hx : 0 ≤ x) :
    4*x*deriv rad x + 4*rad x = transfer x := by
  rw [(radiation_derivative x hx).deriv]
  unfold rad transfer
  have h : 1+x ≠ 0 := by linarith
  field_simp
  ring

theorem positive_transfer (x : ℝ) (hx : 0 < x) : 0 < transfer x := by
  unfold transfer
  positivity

theorem radiation_peak (x : ℝ) (hx : 0 ≤ x) :
    rad x ≤ 1/4 := by
  unfold rad
  have hp : 0 < (1+x)^2 := by positivity
  apply (div_le_iff₀ hp).mpr
  nlinarith [sq_nonneg (x-1)]

theorem equality_at_transition : rad 1 = 1/4 ∧ vac 1 = 1/4 := by
  norm_num [rad,vac]

theorem acceleration_sign_change (x : ℝ) (hx : 0 ≤ x) :
    (rad x < vac x ↔ x < 1) ∧ (vac x < rad x ↔ 1 < x) := by
  unfold rad vac
  have hp : 0 < (1+x)^2 := by positivity
  exact ⟨div_lt_div_iff_of_pos_right hp,div_lt_div_iff_of_pos_right hp⟩

-- For constant radiation degrees of freedom, comoving entropy^4
-- is proportional to (a^4*rho_r)^3. This proxy increases monotonically.
theorem radiation_comoving_proxy_derivative (x : ℝ) (hx : 0 ≤ x) :
    HasDerivAt (fun y => y*rad y) (2*x/(1+x)^3) x := by
  convert (hasDerivAt_id x).mul (radiation_derivative x hx) using 1
  unfold rad
  have h : 1+x ≠ 0 := by linarith
  field_simp
  ring

#print axioms bubble_derivative
#print axioms bubble_critical_threshold
#print axioms flat_junction_no_turn
#print axioms flat_radiation_no_zero
#print axioms instability_sign
#print axioms vacuum_derivative
#print axioms radiation_derivative
#print axioms total_density
#print axioms vacuum_balance
#print axioms radiation_balance
#print axioms positive_transfer
#print axioms radiation_peak
#print axioms equality_at_transition
#print axioms acceleration_sign_change
#print axioms radiation_comoving_proxy_derivative

end UniverseOrigin
end GTRCM
