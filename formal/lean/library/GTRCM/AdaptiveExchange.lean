import GTRCM.ExchangeConstraint
namespace GTRCM
namespace AdaptiveExchange
open ExchangeConstraint

-- Chosen normalized two-sector energy partition z, total fixed.
-- Contact fractions P,Q may themselves depend on z.
def next (P Q : ℝ → ℝ) (z : ℝ) : ℝ :=
  (1-Q z)*z+P z*(1-z)

theorem partition_bounds (P Q : ℝ → ℝ) (z : ℝ)
    (hz : 0≤z) (hz1 : z≤1) (hp : 0≤P z) (hp1 : P z≤1)
    (hq : 0≤Q z) (hq1 : Q z≤1) :
    0≤next P Q z ∧ next P Q z≤1 := by
  unfold next
  constructor
  · exact add_nonneg (mul_nonneg (sub_nonneg.mpr hq1) hz)
      (mul_nonneg hp (sub_nonneg.mpr hz1))
  · have h1 := mul_le_mul_of_nonneg_right (show 1-Q z≤1 by linarith) hz
    have h2 := mul_le_mul_of_nonneg_right hp1 (sub_nonneg.mpr hz1)
    linarith

theorem adaptive_derivative (P Q : ℝ → ℝ) (z p q : ℝ)
    (hp : HasDerivAt P p z) (hq : HasDerivAt Q q z) :
    HasDerivAt (next P Q)
      (1-P z-Q z+(1-z)*p-z*q) z := by
  unfold next
  convert (((hasDerivAt_const z (1:ℝ)).sub hq).mul (hasDerivAt_id z)).add
    (hp.mul ((hasDerivAt_const z (1:ℝ)).sub (hasDerivAt_id z))) using 1
  simp
  ring

theorem full_mixing_adaptive (P : ℝ → ℝ) (z : ℝ) :
    next P (fun x => 1-P x) z=P z := by
  unfold next
  ring

-- Exact bound on the modulation term, given derivative bounds.
theorem modulation_bound (z p q L M : ℝ)
    (hz : 0≤z) (hz1 : z≤1) (hp : |p|≤L) (hq : |q|≤M) :
    |(1-z)*p-z*q|≤(1-z)*L+z*M := by
  calc
    _ ≤ |(1-z)*p|+|z*q| := abs_sub _ _
    _ = (1-z)*|p|+z*|q| := by rw [abs_mul,abs_mul,abs_of_nonneg (sub_nonneg.mpr hz1),abs_of_nonneg hz]
    _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_left hp (sub_nonneg.mpr hz1))
      (mul_le_mul_of_nonneg_left hq hz)

-- Bounded contact fractions need not bound differential response.
noncomputable def gate (k z : ℝ) : ℝ :=
  1/2+k*(z-1/2)/(1+(k*(z-1/2))^2)

theorem gate_bounds (k z : ℝ) : 0≤gate k z ∧ gate k z≤1 := by
  let s := k*(z-1/2)
  have hd : 0<1+s^2 := by positivity
  have hl : -(1+s^2)/2≤s := by nlinarith [sq_nonneg (s+1)]
  have hu : s≤(1+s^2)/2 := by nlinarith [sq_nonneg (s-1)]
  change 0≤1/2+s/(1+s^2) ∧ 1/2+s/(1+s^2)≤1
  constructor
  · have h := (le_div_iff₀ hd).mpr (show (-1/2)*(1+s^2)≤s by linarith)
    linarith
  · have h := (div_le_iff₀ hd).mpr (show s≤(1/2)*(1+s^2) by linarith)
    linarith

theorem gate_fixed (k : ℝ) : gate k (1/2)=1/2 := by simp [gate]

theorem gate_slope (k : ℝ) : HasDerivAt (gate k) k (1/2) := by
  have h : HasDerivAt (fun z : ℝ => k*(z-1/2)) k (1/2) := by
    convert ((hasDerivAt_id (1/2:ℝ)).sub_const (1/2)).const_mul k using 1; ring
  unfold gate
  convert (hasDerivAt_const (1/2:ℝ) (1/2:ℝ)).add
    (h.div ((hasDerivAt_const (1/2:ℝ) (1:ℝ)).add (h.pow 2)) (by norm_num)) using 1
  simp

theorem arbitrary_gain (k : ℝ) :
    ∃ P Q : ℝ→ℝ,
      (∀ z,0≤P z ∧ P z≤1 ∧ 0≤Q z ∧ Q z≤1) ∧
      (∀ z,P z+Q z=1) ∧ next P Q (1/2)=1/2 ∧
      HasDerivAt (next P Q) k (1/2) := by
  refine ⟨gate k,fun z => 1-gate k z,?_,?_,?_,?_⟩
  · intro z
    have h := gate_bounds k z
    exact ⟨h.1,h.2,sub_nonneg.mpr h.2,by change 1-gate k z≤1; linarith [h.1]⟩
  · intro z
    ring
  · rw [full_mixing_adaptive,gate_fixed]
  · have h : next (gate k) (fun z => 1-gate k z)=gate k :=
      funext (full_mixing_adaptive (gate k))
    rw [h]
    exact gate_slope k

-- Modulation redistributes, not creates, total energy.
theorem adaptive_total (a b A B p q P Q : ℝ) (h : a+b=A+B) :
    left a b p q+right a b p q=left A B P Q+right A B P Q := by
  rw [exchange_total,exchange_total,h]

-- Unequal subsequent dilution makes a formerly compensated
-- redistribution visible in the total. No claim of GR curvature here.
def diluted (r s total z : ℝ) : ℝ := total*(r*(1-z)+s*z)

theorem diluted_difference (r s total x y : ℝ) :
    diluted r s total y-diluted r s total x=total*(s-r)*(y-x) := by
  unfold diluted
  ring

theorem equal_dilution_blind (r total x y : ℝ) :
    diluted r r total x=diluted r r total y := by
  unfold diluted
  ring

theorem unequal_dilution_separates (r s total x y : ℝ)
    (ht : total≠0) (hr : s≠r) (hx : y≠x) :
    diluted r s total y≠diluted r s total x := by
  intro he
  have h := diluted_difference r s total x y
  rw [he,sub_self] at h
  exact (mul_ne_zero (mul_ne_zero ht (sub_ne_zero.mpr hr)) (sub_ne_zero.mpr hx)) h.symm

theorem adaptive_dilution_derivative (P Q : ℝ → ℝ)
    (r s total z p q : ℝ) (hp : HasDerivAt P p z) (hq : HasDerivAt Q q z) :
    HasDerivAt (fun x => diluted r s total (next P Q x))
      (total*(s-r)*(1-P z-Q z+(1-z)*p-z*q)) z := by
  have h := adaptive_derivative P Q z p q hp hq
  unfold diluted
  convert ((((hasDerivAt_const z (1:ℝ)).sub h).const_mul r).add (h.const_mul s)).const_mul total using 1
  ring

#print axioms partition_bounds
#print axioms adaptive_derivative
#print axioms full_mixing_adaptive
#print axioms modulation_bound
#print axioms gate_bounds
#print axioms gate_fixed
#print axioms gate_slope
#print axioms arbitrary_gain
#print axioms adaptive_total
#print axioms diluted_difference
#print axioms equal_dilution_blind
#print axioms unequal_dilution_separates
#print axioms adaptive_dilution_derivative

end AdaptiveExchange
end GTRCM
