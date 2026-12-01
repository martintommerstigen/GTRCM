import GTRCM.NonlinearSector

namespace GTRCM
namespace AutonomousPhase

-- A local three-coordinate representation. x is a participating degree
-- of freedom, not a coefficient prescribed as a function of time.
noncomputable def potential (d s z x : ℝ) : ℝ :=
  (z-s)^2/2+d*s^2/2+s^4/4+s^6/6+x^2/2-x*s^2
noncomputable def reduced (d s : ℝ) : ℝ :=
  d*s^2/2-s^4/4+s^6/6
noncomputable def energy (d s z x vs vz vx : ℝ) : ℝ :=
  (vs^2+vz^2+vx^2)/2+potential d s z x

theorem square_completion (d s z x : ℝ) :
    potential d s z x = (z-s)^2/2+(x-s^2)^2/2+reduced d s := by
  unfold potential reduced
  ring

theorem reduced_lower (d s z x : ℝ) : reduced d s ≤ potential d s z x := by
  rw [square_completion]
  nlinarith [sq_nonneg (z-s),sq_nonneg (x-s^2)]

theorem reduced_attained (d s : ℝ) : potential d s s (s^2)=reduced d s := by
  rw [square_completion]
  ring

theorem lower_factor (s : ℝ) :
    reduced (5/36) s+25/1296=(s^2-5/6)^2*(s^2+1/6)/6 := by
  unfold reduced
  ring

theorem exact_lower (s z x : ℝ) :
    -(25/1296) ≤ potential (5/36) s z x := by
  have h := lower_factor s
  have hn : 0 ≤ (s^2-5/6)^2*(s^2+1/6)/6 := by positivity
  have hl := reduced_lower (5/36) s z x
  linarith

theorem broken_minimum (s : ℝ) (h : s^2=5/6) :
    potential (5/36) s s (s^2)= -(25/1296) := by
  rw [reduced_attained]
  unfold reduced
  rw [show s^4=(s^2)^2 by ring,show s^6=(s^2)^3 by ring,h]
  norm_num

theorem barrier_value (s : ℝ) (h : s^2=1/6) :
    reduced (5/36) s=7/1296 := by
  unfold reduced
  rw [show s^4=(s^2)^2 by ring,show s^6=(s^2)^3 by ring,h]
  norm_num

theorem barrier_obstruction (s z x vs vz vx : ℝ)
    (h : s^2=1/6) :
    7/1296 ≤ energy (5/36) s z x vs vz vx := by
  have hl := reduced_lower (5/36) s z x
  rw [barrier_value s h] at hl
  unfold energy
  nlinarith [sq_nonneg vs,sq_nonneg vz,sq_nonneg vx]

theorem subbarrier_excludes_separator (s z x vs vz vx : ℝ)
    (he : energy (5/36) s z x vs vz vx < 7/1296) :
    s^2 ≠ 1/6 := fun h => (not_lt_of_ge (barrier_obstruction s z x vs vz vx h)) he

-- Explicit continuity argument, independent of the detailed ODE.
theorem continuous_subbarrier_no_crossing (s : ℝ → ℝ)
    (hs : Continuous s) (t₀ t₁ : ℝ) (ht : t₀ ≤ t₁)
    (h₀ : (s t₀)^2 < 1/6) (h₁ : 1/6 ≤ (s t₁)^2) :
    ∃ t ∈ Set.Icc t₀ t₁, (s t)^2 = 1/6 := by
  have hcont : Continuous (fun t => (s t)^2) := hs.pow 2
  exact intermediate_value_Icc ht hcont.continuousOn ⟨h₀.le,h₁⟩

-- Gradient of the one potential, and opposite forces. The following
-- proves the algebraic energy derivative cancellation, not ODE existence.
noncomputable def gradS (d s z x : ℝ) := s-z+d*s+s^3+s^5-2*x*s
noncomputable def gradZ (s z : ℝ) := z-s
noncomputable def gradX (s x : ℝ) := x-s^2

theorem energy_rate_zero (d s z x vs vz vx : ℝ) :
    vs*(-gradS d s z x)+vz*(-gradZ s z)+vx*(-gradX s x)
    + gradS d s z x*vs+gradZ s z*vz+gradX s x*vx=0 := by ring

-- The three contributions to the energy bookkeeping are distinct.
theorem exchange_balance (s x vs vx : ℝ) :
    2*x*s*vs+vx*s^2+(-vx*s^2-2*x*s*vs)=0 := by ring

theorem positive_feedback_at_zero (s : ℝ) (h : s ≠ 0) :
    0 < -gradX s 0 := by
  unfold gradX
  simp
  exact sq_pos_of_ne_zero h

theorem frozen_stiffness_negative (x : ℝ) (h : 5/72 < x) :
    (5/36:ℝ)-2*x < 0 := by linarith

-- Both the original and broken organization are stationary in the full
-- model, not just in the reduced potential.
theorem origin_stationary (d : ℝ) :
    gradS d 0 0 0=0 ∧ gradZ 0 0=0 ∧ gradX 0 0=0 := by
  norm_num [gradS,gradZ,gradX]

theorem nonzero_stationary (s : ℝ) (h : s^2=5/6) :
    gradS (5/36) s s (s^2)=0 ∧ gradZ s s=0 ∧ gradX s (s^2)=0 := by
  refine ⟨?_,by simp [gradZ],by simp [gradX]⟩
  unfold gradS
  have he : s^4=25/36 := by rw [show s^4=(s^2)^2 by ring,h]; norm_num
  calc
    _ = s*(5/36 - s^2+s^4) := by ring
    _ = 0 := by rw [h,he]; ring

#print axioms continuous_subbarrier_no_crossing
#print axioms barrier_obstruction
#print axioms broken_minimum
-- A continuous valley connecting the two minima can attain the
-- barrier exactly. Energy allowance is not a proof of trajectory.
theorem barrier_factor (s : ℝ) :
    reduced (5/36) s-7/1296=(s^2-1/6)^2*(s^2-7/6)/6 := by
  unfold reduced
  ring

theorem valley_upper (s : ℝ) (h : s^2 ≤ 5/6) :
    potential (5/36) s s (s^2) ≤ 7/1296 := by
  rw [reduced_attained]
  have he := barrier_factor s
  have hn : (s^2-1/6)^2*(s^2-7/6)/6 ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _) (by linarith)) (by norm_num)
  linarith

theorem no_crossing_of_conserved_energy (s z x vs vz vx : ℝ → ℝ)
    (hs : Continuous s) (t₀ t₁ E : ℝ) (ht : t₀ ≤ t₁)
    (h₀ : (s t₀)^2 < 1/6) (hE : E < 7/1296)
    (hc : ∀ t ∈ Set.Icc t₀ t₁,
      energy (5/36) (s t) (z t) (x t) (vs t) (vz t) (vx t)=E) :
    (s t₁)^2 < 1/6 := by
  by_contra h
  obtain ⟨t,htm,he⟩ := continuous_subbarrier_no_crossing s hs t₀ t₁ ht h₀ (le_of_not_gt h)
  have hb := barrier_obstruction (s t) (z t) (x t) (vs t) (vz t) (vx t) he
  rw [hc t htm] at hb
  linarith

-- The pure x sector is invariant under the represented vector field.
-- It can hold arbitrary energy without a nonzero s,z drive.
theorem uncoupled_axis (d x : ℝ) :
    gradS d 0 0 x=0 ∧ gradZ 0 0=0 ∧ gradX 0 x=x := by
  simp [gradS,gradZ,gradX]

theorem pure_axis_energy (d x vx : ℝ) :
    energy d 0 0 x 0 0 vx=(x^2+vx^2)/2 := by
  unfold energy potential
  ring

theorem equal_energy_channels (d v : ℝ) :
    energy d 0 0 0 v 0 0=energy d 0 0 0 0 0 v := by
  unfold energy potential
  ring

-- In the region s=0 the loss of quadratic stiffness requires x>d/2.
-- It is a frozen-coordinate curvature, not a full trajectory criterion.
theorem threshold_not_sufficient_witness :
    ∃ x : ℝ, 5/72<x ∧
      gradS (5/36) 0 0 x=0 ∧ gradZ 0 0=0 ∧
      7/1296 < energy (5/36) 0 0 x 0 0 0 := by
  refine ⟨1,by norm_num,(uncoupled_axis (5/36) 1).1,
    (uncoupled_axis (5/36) 1).2.1,?_⟩
  rw [pure_axis_energy]
  norm_num

#print axioms no_crossing_of_conserved_energy
#print axioms valley_upper
#print axioms threshold_not_sufficient_witness

end AutonomousPhase
end GTRCM
