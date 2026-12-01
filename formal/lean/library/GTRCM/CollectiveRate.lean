import GTRCM.RelativeRatePath
namespace GTRCM
namespace CollectiveRate
open BigOperators

-- At an already represented reciprocal phase contact, d is the
-- rate absent the coupling term and m is a positive response factor.
-- No ontological collection of oscillators is implied.
theorem weighted_balance {I : Type*} [Fintype I]
    (d m v : I → ℝ) (J : I → I → ℝ)
    (hm : ∀ i, m i≠0)
    (hJ : ∀ i j,J i j= -J j i)
    (h : ∀ i,v i=d i+m i*(∑ j,J i j)) :
    (∑ i,v i/m i)=∑ i,d i/m i := by
  have he : ∀ i,v i/m i=d i/m i+∑ j,J i j := by
    intro i
    rw [h i,add_div,mul_comm (m i),mul_div_cancel_right₀ _ (hm i)]
  simp_rw [he]
  rw [Finset.sum_add_distrib,PhaseTransport.internal_flux_cancel J hJ,add_zero]

theorem locked_rate {I : Type*} [Fintype I] [Nonempty I]
    (d m : I → ℝ) (J : I → I → ℝ) (v : ℝ)
    (hm : ∀ i,0 < m i)
    (hJ : ∀ i j,J i j= -J j i)
    (h : ∀ i,v=d i+m i*(∑ j,J i j)) :
    v=(∑ i,d i/m i)/(∑ i,1/m i) := by
  have hp : (0 : ℝ) < ∑ i : I, (1/m i) :=
    Finset.sum_pos (fun i _ => one_div_pos.mpr (hm i)) Finset.univ_nonempty
  have he := weighted_balance d m (fun _ => v) J (fun i => ne_of_gt (hm i)) hJ h
  have hh : (∑ i,v/m i)=v*(∑ i,1/m i) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring
  change (∑ i,v/m i)=∑ i,d i/m i at he
  rw [hh] at he
  exact (eq_div_iff (ne_of_gt hp)).mpr he

-- The two sides are a selected cut. No internal flow contributes
-- to the sum of the rate differences on one side.
theorem cut_balance {I O : Type*} [Fintype I] [Fintype O]
    (d m : I → ℝ) (v : ℝ) (J : I → I → ℝ)
    (K : I → O → ℝ)
    (hm : ∀ i,m i≠0)
    (hJ : ∀ i j,J i j= -J j i)
    (h : ∀ i,v=d i+m i*((∑ j,J i j)+∑ o,K i o)) :
    (∑ i,(v-d i)/m i)=∑ i,∑ o,K i o := by
  have he : ∀ i,(v-d i)/m i=(∑ j,J i j)+∑ o,K i o := by
    intro i
    rw [h i]
    field_simp [hm i]
  simp_rw [he]
  rw [Finset.sum_add_distrib,PhaseTransport.internal_flux_cancel J hJ,zero_add]

theorem cut_bound {I O : Type*} [Fintype I] [Fintype O]
    (d m : I → ℝ) (v : ℝ) (J : I → I → ℝ)
    (K C : I → O → ℝ)
    (hm : ∀ i,m i≠0)
    (hJ : ∀ i j,J i j= -J j i)
    (h : ∀ i,v=d i+m i*((∑ j,J i j)+∑ o,K i o))
    (hc : ∀ i o,|K i o|≤C i o) :
    |∑ i,(v-d i)/m i|≤∑ i,∑ o,C i o := by
  rw [cut_balance d m v J K hm hJ h]
  calc
    _ ≤ ∑ i,|∑ o,K i o| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i,∑ o,C i o := by
      apply Finset.sum_le_sum
      intro i _
      exact (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum (fun o _ => hc i o))

theorem sine_contact_bound (c x : ℝ) (hc : 0 ≤ c) :
    |c*Real.sin x|≤c := by
  rw [abs_mul,abs_of_nonneg hc]
  simpa using mul_le_mul_of_nonneg_left (abs_le.mpr ⟨Real.neg_one_le_sin x,Real.sin_le_one x⟩) hc

theorem pair_rate (a b m n J v : ℝ) (hm : 0 < m) (hn : 0 < n)
    (ha : v=a+m*J) (hb : v=b-n*J) :
    v = (n*a+m*b)/(m+n) := by
  apply (eq_div_iff (ne_of_gt (by linarith : 0 < m+n))).mpr
  linear_combination n*ha+m*hb

theorem pair_required_transfer (a b m n J v : ℝ)
    (ha : v=a+m*J) (hb : v=b-n*J) :
    (m+n)*J=b-a := by
  linear_combination hb-ha

#print axioms locked_rate
#print axioms cut_bound
#print axioms pair_required_transfer
end CollectiveRate
end GTRCM
