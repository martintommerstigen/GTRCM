import GTRCM.RetainedContact
namespace GTRCM
namespace RenewedProtection
open BigOperators

-- Distinguish the energy on each side of the contact, instead of
-- spending the entire budget twice.
theorem split_flux_square (p delta k C R : ℝ) (hk : 0 ≤ k)
    (hC : 0 ≤ C) (hp : p^2/2 ≤ C) (hd : k*delta^2/2 ≤ R) :
    (p*(k*delta))^2 ≤ 4*k*C*R := by
  have h1 : p^2 ≤ 2*C := by linarith
  have h2 : k*delta^2 ≤ 2*R := by linarith
  have h3 := mul_le_mul h1 h2 (by positivity : 0 ≤ k*delta^2) (by positivity : 0 ≤ 2*C)
  have h4 := mul_le_mul_of_nonneg_left h3 hk
  nlinarith only [h4]

theorem split_flux_envelope (p delta k C R H : ℝ) (hk : 0 ≤ k)
    (hC : 0 ≤ C) (hR : 0 ≤ R) (he : C+R ≤ H)
    (hp : p^2/2 ≤ C) (hd : k*delta^2/2 ≤ R) :
    (p*(k*delta))^2 ≤ 4*k*(H-R)*R := by
  exact (split_flux_square p delta k C R hk hC hp hd).trans
    (by have h := mul_le_mul_of_nonneg_right (show C ≤ H-R by linarith) (show 0 ≤ 4*k*R by positivity)
        nlinarith only [h])

theorem chain_split_budget (n : ℕ) (k X z v u : ℝ) (q p : ℕ → ℝ)
    (hn : 0 < n) (hk : 0 ≤ k) :
    (p 0*(k*(q 1-q 0)))^2 ≤
      4*k*RetainedContact.core X (q 0) z v (p 0) u*PhaseTransport.chainEnergy n k q p := by
  have hp := RetainedContact.core_gate_kinetic_le X (q 0) z v (p 0) u
  have hc : 0 ≤ RetainedContact.core X (q 0) z v (p 0) u := (by positivity : 0 ≤ (p 0)^2/2).trans hp
  have h2 : PhaseTransport.edgeEnergy k (q 0) (q 1) (p 1) ≤ PhaseTransport.chainEnergy n k q p := by
    unfold PhaseTransport.chainEnergy
    exact Finset.single_le_sum (f := fun i => PhaseTransport.edgeEnergy k (q i) (q (i+1)) (p (i+1)))
      (fun i _ => PhaseTransport.edge_nonnegative k _ _ _ hk) (Finset.mem_range.mpr hn)
  unfold PhaseTransport.edgeEnergy at h2
  apply split_flux_square _ _ _ _ _ hk hc hp
  linarith [sq_nonneg (p 1)]

-- Either endpoint supplies a rigorous lower bound on an interval.
theorem two_endpoint_floor (R : ℝ → ℝ) (s t a C : ℝ)
    (_ha : s ≤ a) (_hat : a ≤ t)
    (hl : R s-C*(a-s) ≤ R a) (hr : R t-C*(t-a) ≤ R a) :
    (R s+R t-C*(t-s))/2 ≤ R a := by linarith

theorem abs_change_bound (R J : ℝ → ℝ) (s t C : ℝ)
    (hst : s ≤ t)
    (hR : ∀ a ∈ Set.Icc s t,HasDerivAt R (J a) a)
    (hJ : ∀ a ∈ Set.Icc s t,|J a| ≤ C) :
    |R t-R s| ≤ C*(t-s) := by
  have h := norm_image_sub_le_of_norm_deriv_le_segment'
    (fun x hx => (hR x hx).hasDerivWithinAt)
    (fun x hx => by simpa [Real.norm_eq_abs] using hJ x ⟨hx.1,hx.2.le⟩) t (Set.right_mem_Icc.mpr hst)
  simpa [Real.norm_eq_abs] using h

theorem endpoint_floor (R J : ℝ → ℝ) (s t C : ℝ)
    (hR : ∀ a ∈ Set.Icc s t,HasDerivAt R (J a) a)
    (hJ : ∀ a ∈ Set.Icc s t,|J a| ≤ C) :
    ∀ a ∈ Set.Icc s t,(R s+R t-C*(t-s))/2 ≤ R a := by
  intro a ha
  have hl := abs_change_bound R J s a C ha.1
    (fun x hx => hR x ⟨hx.1,hx.2.trans ha.2⟩)
    (fun x hx => hJ x ⟨hx.1,hx.2.trans ha.2⟩)
  have hr := abs_change_bound R J a t C ha.2
    (fun x hx => hR x ⟨ha.1.trans hx.1,hx.2⟩)
    (fun x hx => hJ x ⟨ha.1.trans hx.1,hx.2⟩)
  linarith only [(abs_le.mp hl).1,(abs_le.mp hr).2]

theorem endpoint_exclusion (q R J : ℝ → ℝ) (s t C H B : ℝ)
    (hR : ∀ a ∈ Set.Icc s t,HasDerivAt R (J a) a)
    (hJ : ∀ a ∈ Set.Icc s t,|J a| ≤ C)
    (hbarrier : ∀ a ∈ Set.Icc s t,q a=0 → R a ≤ H-B)
    (hm : 2*(H-B)+C*(t-s) < R s+R t) :
    ∀ a ∈ Set.Icc s t,q a ≠ 0 := by
  intro a ha hzero
  have h := endpoint_floor R J s t C hR hJ a ha
  linarith [hbarrier a ha hzero]

-- At a single point a positive coordinate can itself certify a
-- neighborhood, even when the energy-barrier test is inconclusive.
theorem local_speed_bound (p C : ℝ) (h : p^2/2 ≤ C) :
    |p| ≤ Real.sqrt (2*C) := by
  have hc : 0 ≤ 2*C := by nlinarith [sq_nonneg p]
  apply (sq_le_sq₀ (abs_nonneg _) (Real.sqrt_nonneg _)).mp
  rw [sq_abs,Real.sq_sqrt hc]
  linarith

theorem coordinate_exclusion (q p : ℝ → ℝ) (s t C : ℝ)
    (hq : ∀ a ∈ Set.Icc s t,HasDerivAt q (p a) a)
    (hp : ∀ a ∈ Set.Icc s t,|p a| ≤ C)
    (hm : C*(t-s) < q s+q t) :
    ∀ a ∈ Set.Icc s t,0 < q a := by
  intro a ha
  have h := endpoint_floor q p s t C hq hp a ha
  linarith

-- Each interval can be justified by a different mechanism. Repeated
-- certification does not assert that the mechanism renews itself.
theorem exclusion_positive (q : ℝ → ℝ) (s t : ℝ) (_hst : s ≤ t)
    (hc : Continuous q) (hs : 0 < q s)
    (hne : ∀ a ∈ Set.Icc s t,q a ≠ 0) :
    ∀ a ∈ Set.Icc s t,0 < q a := by
  intro a ha
  by_contra! hn
  obtain ⟨b,hb,hzero⟩ := intermediate_value_Icc' ha.1 hc.continuousOn ⟨hn,hs.le⟩
  exact hne b ⟨hb.1,hb.2.trans ha.2⟩ hzero

theorem renewed_intervals (q : ℝ → ℝ) (t : ℕ → ℝ) (ht : Monotone t)
    (hc : Continuous q) (h0 : 0 < q (t 0))
    (hstep : ∀ n a, a ∈ Set.Icc (t n) (t (n+1)) → q a ≠ 0) :
    ∀ n a, a ∈ Set.Icc (t 0) (t n) → 0 < q a := by
  intro n
  induction n with
  | zero =>
    intro a ha
    have he : a=t 0 := le_antisymm ha.2 ha.1
    simpa [he] using h0
  | succ n ih =>
    intro a ha
    by_cases h : a ≤ t n
    · exact ih a ⟨ha.1,h⟩
    · have hn : 0 < q (t n) := ih (t n) ⟨ht (Nat.zero_le n),le_rfl⟩
      exact exclusion_positive q (t n) (t (n+1)) (ht (Nat.le_succ n)) hc hn
        (hstep n) a ⟨le_of_not_ge h,ha.2⟩

theorem no_renewal_from_bounded_reserve (gain loss : ℕ → ℝ) (R : ℕ → ℝ)
    (hstep : ∀ n,R (n+1)=R n+gain n-loss n) (n : ℕ) :
    R n=R 0+∑ i ∈ Finset.range n,(gain i-loss i) := by
  induction n with
  | zero => simp
  | succ n ih => rw [hstep,ih,Finset.sum_range_succ]; ring


-- Direct specialization to a physical finite chain, not an assumed
-- generic measurement error or externally imposed repair schedule.
theorem actual_chain_endpoint_exclusion (n : ℕ) (k H s t : ℝ)
    (q p : ℕ → ℝ → ℝ) (X z v u : ℝ → ℝ)
    (hn : 0 < n) (hk : 0 ≤ k)
    (hq : ∀ a ∈ Set.Icc s t,∀ i ≤ n,HasDerivAt (q i) (p i a) a)
    (hp : ∀ a ∈ Set.Icc s t,∀ i < n,HasDerivAt (p (i+1))
      (PhaseTransport.tension k (fun j => q j a) (i+1)-
       PhaseTransport.tension k (fun j => q j a) i) a)
    (hend : ∀ a ∈ Set.Icc s t,q (n+1) a=q n a)
    (he : ∀ a ∈ Set.Icc s t,RetainedContact.core (X a) (q 0 a) (z a) (v a) (p 0 a) (u a)+
       PhaseTransport.chainEnergy n k (fun i => q i a) (fun i => p i a) ≤ H)
    (hm : 2*(H-1/4)+Real.sqrt k*H*(t-s) <
       PhaseTransport.chainEnergy n k (fun i => q i s) (fun i => p i s)+
       PhaseTransport.chainEnergy n k (fun i => q i t) (fun i => p i t)) :
    ∀ a ∈ Set.Icc s t,q 0 a ≠ 0 := by
  let R : ℝ → ℝ := fun a => PhaseTransport.chainEnergy n k (fun i => q i a) (fun i => p i a)
  apply endpoint_exclusion (q 0) R (fun a => -(p 0 a*(k*(q 1 a-q 0 a)))) s t
    (Real.sqrt k*H) H (1/4) _ _ _ hm
  · intro a ha
    have h := PhaseTransport.chain_derivative n k q p a (hq a ha) (hp a ha)
    rw [PhaseTransport.closed_flux_zero k (fun i => q i a) (fun i => p i a) n (hend a ha),sub_zero] at h
    simpa [R,PhaseTransport.flux,PhaseTransport.tension,neg_mul] using h
  · intro a ha
    rw [abs_neg]
    exact RetainedContact.flux_budget (p 0 a) (q 1 a-q 0 a) k H hk
      (RetainedContact.chain_contact_budget n k H (X a) (z a) (v a) (u a)
        (fun i => q i a) (fun i => p i a) hn hk (he a ha))
  · intro a ha hz
    have h := he a ha
    rw [hz] at h
    have hb := RetainedContact.separator_energy (X a) (z a) (v a) (p 0 a) (u a)
    change PhaseTransport.chainEnergy n k (fun i => q i a) (fun i => p i a) ≤ H-1/4
    linarith

theorem actual_coordinate_exclusion (X q z v p u R : ℝ → ℝ) (H s t : ℝ)
    (hq : ∀ a ∈ Set.Icc s t,HasDerivAt q (p a) a)
    (he : ∀ a ∈ Set.Icc s t,RetainedContact.core (X a) (q a) (z a) (v a) (p a) (u a)+R a ≤ H)
    (hR : ∀ a ∈ Set.Icc s t,0 ≤ R a)
    (hm : Real.sqrt (2*H)*(t-s) < q s+q t) :
    ∀ a ∈ Set.Icc s t,0 < q a := by
  apply coordinate_exclusion q p s t (Real.sqrt (2*H)) hq _ hm
  intro a ha
  apply local_speed_bound
  linarith [RetainedContact.core_gate_kinetic_le (X a) (q a) (z a) (v a) (p a) (u a),he a ha,hR a ha]

theorem net_withdrawal_bounded (gain loss R : ℕ → ℝ)
    (hstep : ∀ n,R (n+1)=R n+gain n-loss n) (n : ℕ) (hn : 0 ≤ R n) :
    (∑ i ∈ Finset.range n,loss i)-(∑ i ∈ Finset.range n,gain i) ≤ R 0 := by
  have h := no_renewal_from_bounded_reserve gain loss R hstep n
  rw [Finset.sum_sub_distrib] at h
  linarith

theorem repeated_deficit_bound (gain loss R : ℕ → ℝ)
    (hstep : ∀ n,R (n+1)=R n+gain n-loss n) (n : ℕ) (d : ℝ)
    (hd : ∀ i < n,d ≤ loss i-gain i) (hn : 0 ≤ R n) :
    (n:ℝ)*d ≤ R 0 := by
  have h : (∑ i ∈ Finset.range n,d) ≤ ∑ i ∈ Finset.range n,(loss i-gain i) :=
    Finset.sum_le_sum (fun i hi => hd i (Finset.mem_range.mp hi))
  simp only [Finset.sum_const,Finset.card_range,nsmul_eq_mul] at h
  rw [Finset.sum_sub_distrib] at h
  exact h.trans (net_withdrawal_bounded gain loss R hstep n hn)

theorem cofinal_renewal (q : ℝ → ℝ) (t : ℕ → ℝ) (ht : Monotone t)
    (hc : Continuous q) (h0 : 0 < q (t 0))
    (hstep : ∀ n a, a ∈ Set.Icc (t n) (t (n+1)) → q a ≠ 0)
    (hcofinal : ∀ a,∃ n,a ≤ t n) :
    ∀ a, t 0 ≤ a → 0 < q a := by
  intro a ha
  obtain ⟨n,hn⟩ := hcofinal a
  exact renewed_intervals q t ht hc h0 hstep n a ⟨ha,hn⟩


-- Allow explicit errors of endpoint measurements; no assumption that
-- a floating point integrator actually satisfies these errors.
theorem uncertain_coordinate_exclusion (q p : ℝ → ℝ) (s t C m₀ m₁ e₀ e₁ : ℝ)
    (hq : ∀ a ∈ Set.Icc s t,HasDerivAt q (p a) a)
    (hp : ∀ a ∈ Set.Icc s t,|p a| ≤ C)
    (h₀ : |q s-m₀| ≤ e₀) (h₁ : |q t-m₁| ≤ e₁)
    (hm : C*(t-s)+e₀+e₁ < m₀+m₁) :
    ∀ a ∈ Set.Icc s t,0 < q a := by
  apply coordinate_exclusion q p s t C hq hp
  linarith only [(abs_le.mp h₀).1,(abs_le.mp h₁).1,hm]

theorem uncertain_energy_exclusion (q R J : ℝ → ℝ)
    (s t C H B m₀ m₁ e₀ e₁ : ℝ)
    (hR : ∀ a ∈ Set.Icc s t,HasDerivAt R (J a) a)
    (hJ : ∀ a ∈ Set.Icc s t,|J a| ≤ C)
    (hbarrier : ∀ a ∈ Set.Icc s t,q a=0 → R a ≤ H-B)
    (h₀ : |R s-m₀| ≤ e₀) (h₁ : |R t-m₁| ≤ e₁)
    (hm : 2*(H-B)+C*(t-s)+e₀+e₁ < m₀+m₁) :
    ∀ a ∈ Set.Icc s t,q a ≠ 0 := by
  apply endpoint_exclusion q R J s t C H B hR hJ hbarrier
  linarith only [(abs_le.mp h₀).1,(abs_le.mp h₁).1,hm]

#print axioms split_flux_square
#print axioms split_flux_envelope
#print axioms chain_split_budget
#print axioms two_endpoint_floor
#print axioms abs_change_bound
#print axioms endpoint_floor
#print axioms endpoint_exclusion
#print axioms local_speed_bound
#print axioms coordinate_exclusion
#print axioms exclusion_positive
#print axioms renewed_intervals
#print axioms no_renewal_from_bounded_reserve
#print axioms actual_chain_endpoint_exclusion
#print axioms actual_coordinate_exclusion
#print axioms net_withdrawal_bounded
#print axioms repeated_deficit_bound
#print axioms cofinal_renewal
#print axioms uncertain_coordinate_exclusion
#print axioms uncertain_energy_exclusion

end RenewedProtection
end GTRCM

