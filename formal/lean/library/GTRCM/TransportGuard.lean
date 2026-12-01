import GTRCM.PhaseTransport
namespace GTRCM
namespace TransportGuard

-- The flux bound uses the sum of the adjacent kinetic and spring
-- energies, not a postulated one-way transfer law.
theorem flux_bound (w a b v : ℝ) (hw : 0 ≤ w) :
    |v * (w^2 * (b-a))| ≤ w*((v^2+w^2*(b-a)^2)/2) := by
  rw [abs_le]
  constructor
  · nlinarith [mul_nonneg hw (sq_nonneg (v+w*(b-a)))]
  · nlinarith [mul_nonneg hw (sq_nonneg (v-w*(b-a)))]

theorem budget_flux_bound (w a b v E : ℝ) (hw : 0 ≤ w)
    (h : (v^2+w^2*(b-a)^2)/2 ≤ E+25/1296) :
    |v*(w^2*(b-a))| ≤ w*(E+25/1296) :=
  le_trans (flux_bound w a b v hw) (mul_le_mul_of_nonneg_left h hw)

-- Split a finite model energy into the completed-square lower bound,
-- one local kinetic term, one spring term and other nonnegative terms.
theorem available_budget (s v w d R E : ℝ) (hR : 0 ≤ R)
    (he : AutonomousPhase.reduced (5/36) s+
      (v^2+w^2*d^2)/2+R=E) :
    (v^2+w^2*d^2)/2 ≤ E+25/1296 := by
  have hf := AutonomousPhase.lower_factor s
  have hn : 0 ≤ (s^2-5/6)^2*(s^2+1/6)/6 := by positivity
  linarith

-- A sampling guard, conditional on actual endpoint values or rigorous
-- endpoint error bounds and a valid Lipschitz estimate.
theorem endpoint_guard (R : ℝ → ℝ) (a b t L B : ℝ)
    (ha : a ≤ t) (hb : t ≤ b) (hL : 0 ≤ L)
    (hl : ∀ u v : ℝ, |R u-R v| ≤ L*|u-v|)
    (h₁ : B+L*(b-a)/2 < R a)
    (h₂ : B+L*(b-a)/2 < R b) : B < R t := by
  by_cases h : t-a ≤ (b-a)/2
  · have he := (abs_le.mp (hl a t)).2
    rw [abs_of_nonpos (by linarith : a-t ≤ 0)] at he
    have hh := mul_le_mul_of_nonneg_left h hL
    linarith
  · have he := (abs_le.mp (hl b t)).2
    rw [abs_of_nonneg (by linarith : 0 ≤ b-t)] at he
    have hh := mul_le_mul_of_nonneg_left (show b-t ≤ (b-a)/2 by linarith) hL
    linarith

theorem endpoint_error_guard (R : ℝ → ℝ) (a b t L B ra rb eps : ℝ)
    (ha : a ≤ t) (hb : t ≤ b) (hL : 0 ≤ L)
    (hl : ∀ u v : ℝ, |R u-R v| ≤ L*|u-v|)
    (hea : |ra-R a| ≤ eps) (heb : |rb-R b| ≤ eps)
    (h₁ : B+L*(b-a)/2+eps < ra)
    (h₂ : B+L*(b-a)/2+eps < rb) : B < R t := by
  apply endpoint_guard R a b t L B ha hb hL hl
  · have he := (abs_le.mp hea).2
    linarith
  · have he := (abs_le.mp heb).2
    linarith

-- Sigrid's and Ronja's stress bookkeeping, in an ALREADY chosen
-- canonical scalar field representation and local orthonormal frame.
noncomputable def density (K G U : ℝ) := K+G+U
noncomputable def meanPressure (K G U : ℝ) := K-G/3-U

theorem scalar_active_combination (K G U : ℝ) :
    density K G U+3*meanPressure K G U=4*K-2*U := by
  unfold density meanPressure
  ring

theorem radiation_iff (K G U : ℝ) :
    meanPressure K G U=density K G U/3 ↔ K=G+2*U := by
  unfold density meanPressure
  constructor <;> intro h <;> linarith

theorem equal_energy_different_stress (e : ℝ) (he : 0 < e) :
    density e 0 0=density 0 e 0 ∧
    meanPressure e 0 0 ≠ meanPressure 0 e 0 := by
  unfold density meanPressure
  constructor
  · ring
  · intro h
    linarith

theorem balanced_massless_trace (K G : ℝ) (h : K=G) :
    -density K G 0+3*meanPressure K G 0=0 ∧
    density K G 0+3*meanPressure K G 0=2*density K G 0 := by
  unfold density meanPressure
  constructor <;> linarith

-- Mean pressure is not directional isotropy: the two transverse
-- stresses of a one-direction massless wave differ from longitudinal.
theorem directed_wave_not_isotropic (K : ℝ) (h : 0 < K) :
    K+K ≠ K-K := by linarith

#print axioms endpoint_error_guard
#print axioms available_budget
#print axioms radiation_iff
-- Exact real-variable calculus link: bounded derivative on an interval
-- controls the change between any two points of that interval.
theorem derivative_bound_interval (R D : ℝ → ℝ) (a b u v L : ℝ)
    (hu : u ∈ Set.Icc a b) (hv : v ∈ Set.Icc a b)
    (hd : ∀ t ∈ Set.Icc a b, HasDerivAt R (D t) t)
    (hD : ∀ t ∈ Set.Icc a b, |D t| ≤ L) :
    |R u-R v| ≤ L*|u-v| := by
  have h := Convex.norm_image_sub_le_of_norm_deriv_le
    (fun t ht => (hd t ht).differentiableAt)
    (fun t ht => by rw [(hd t ht).deriv,Real.norm_eq_abs]; exact hD t ht)
    (convex_Icc a b) hv hu
  simpa only [Real.norm_eq_abs] using h

theorem interval_derivative_guard (R D : ℝ → ℝ) (a b t L B ra rb eps : ℝ)
    (ha : a ≤ t) (hb : t ≤ b) (hL : 0 ≤ L)
    (hd : ∀ r ∈ Set.Icc a b, HasDerivAt R (D r) r)
    (hD : ∀ r ∈ Set.Icc a b, |D r| ≤ L)
    (hea : |ra-R a| ≤ eps) (heb : |rb-R b| ≤ eps)
    (h₁ : B+L*(b-a)/2+eps < ra)
    (h₂ : B+L*(b-a)/2+eps < rb) : B < R t := by
  have hle : a ≤ b := le_trans ha hb
  have hta : a ∈ Set.Icc a b := ⟨le_rfl,hle⟩
  have htb : b ∈ Set.Icc a b := ⟨hle,le_rfl⟩
  have ht : t ∈ Set.Icc a b := ⟨ha,hb⟩
  by_cases h : t-a ≤ (b-a)/2
  · have he := (abs_le.mp (derivative_bound_interval R D a b a t L hta ht hd hD)).2
    rw [abs_of_nonpos (by linarith : a-t ≤ 0)] at he
    have hh := mul_le_mul_of_nonneg_left h hL
    linarith [(abs_le.mp hea).2]
  · have he := (abs_le.mp (derivative_bound_interval R D a b b t L htb ht hd hD)).2
    rw [abs_of_nonneg (by linarith : 0 ≤ b-t)] at he
    have hh := mul_le_mul_of_nonneg_left (show b-t ≤ (b-a)/2 by linarith) hL
    linarith [(abs_le.mp heb).2]

theorem chain_flux_budget (k a b v E : ℝ) (hk : 0 ≤ k)
    (h : (v^2+k*(b-a)^2)/2 ≤ E+25/1296) :
    |v*(k*(b-a))| ≤ Real.sqrt k*(E+25/1296) := by
  have hw := Real.sqrt_nonneg k
  have he := Real.sq_sqrt hk
  have hp := budget_flux_bound (Real.sqrt k) a b v E hw (by rw [he]; exact h)
  simpa only [he] using hp

#print axioms interval_derivative_guard
#print axioms chain_flux_budget

end TransportGuard
end GTRCM
