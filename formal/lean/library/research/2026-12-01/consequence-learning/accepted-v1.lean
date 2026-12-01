import GTRCM.HistoryGeneralization
open BigOperators
namespace GTRCM
namespace ConsequenceLearning
open PhysicalTranslation
open ReciprocalTranslation (tv push hidden)

-- A chosen two-action consequence comparison. d includes the
-- preparation weights and the difference in attainable consequences.
noncomputable def value {I : Type*} [Fintype I]
    (base d policy : I → ℝ) : ℝ := ∑ i, (base i+d i*policy i)

theorem policy_change {I : Type*} [Fintype I]
    (base d p q : I → ℝ) :
    value base d q-value base d p = ∑ i,d i*(q i-p i) := by
  unfold value
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem optimal_local (d p : ℝ) (hp : 0≤p) (hp1 : p≤1) :
    d * p ≤ max d 0 := by
  by_cases h : 0≤d
  · rw [max_eq_left h]
    nlinarith [mul_nonneg h (sub_nonneg.mpr hp1)]
  · rw [max_eq_right (le_of_not_ge h)]
    exact mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h) hp

theorem optimal_policy_bound {I : Type*} [Fintype I]
    (base d p : I → ℝ) (hp : ∀ i,0≤p i) (hp1 : ∀ i,p i≤1) :
    value base d p≤(∑ i,base i)+(∑ i,max (d i) 0) := by
  unfold value
  rw [Finset.sum_add_distrib]
  exact add_le_add_left (Finset.sum_le_sum (fun i _ => optimal_local _ _ (hp i) (hp1 i))) _

noncomputable def bestPolicy {I : Type*} (d : I → ℝ) : I → ℝ :=
  fun i => if 0≤d i then 1 else 0

theorem bestPolicy_exact {I : Type*} [Fintype I]
    (base d : I → ℝ) :
    value base d (bestPolicy d)=(∑ i,base i)+(∑ i,max (d i) 0) := by
  unfold value
  rw [Finset.sum_add_distrib]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  by_cases h : 0≤d i
  · simp [bestPolicy,h,max_eq_left h]
  · simp [bestPolicy,h,max_eq_right (le_of_not_ge h)]

-- A common readout K physically available to the policy.
noncomputable def readPolicy {I M : Type*} [Fintype M]
    (K : I → M → ℝ) (p : M → ℝ) : I → ℝ :=
  fun i => ∑ m,K i m*p m

theorem read_value {I M : Type*} [Fintype I] [Fintype M]
    (base d : I → ℝ) (K : I → M → ℝ) (p : M → ℝ) :
    value base d (readPolicy K p) = (∑ i,base i)+∑ m,ReciprocalTranslation.push K d m*p m := by
  unfold value readPolicy ReciprocalTranslation.push
  rw [Finset.sum_add_distrib]
  congr 1
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro m _
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem best_read_value {I M : Type*} [Fintype I] [Fintype M]
    (base d : I → ℝ) (K : I → M → ℝ) :
    value base d (readPolicy K (bestPolicy (ReciprocalTranslation.push K d))) =
      (∑ i,base i)+∑ m,max (ReciprocalTranslation.push K d m) 0 := by
  rw [read_value]
  congr 1
  apply Finset.sum_congr rfl
  intro m _
  by_cases h : 0≤ReciprocalTranslation.push K d m
  · simp [bestPolicy,h,max_eq_left h]
  · simp [bestPolicy,h,max_eq_right (le_of_not_ge h)]

theorem read_optimal_bound {I M : Type*} [Fintype I] [Fintype M]
    (base d : I → ℝ) (K : I → M → ℝ) (p : M → ℝ)
    (hp : ∀ m,0≤p m) (hp1 : ∀ m,p m≤1) :
    value base d (readPolicy K p)≤
      value base d (readPolicy K (bestPolicy (ReciprocalTranslation.push K d))) := by
  rw [read_value,best_read_value]
  exact add_le_add_left (Finset.sum_le_sum (fun m _ => optimal_local _ _ (hp m) (hp1 m))) _

theorem max_sum_identity {I : Type*} [Fintype I] (d : I → ℝ) :
    (∑ i,max (d i) 0)=ReciprocalTranslation.tv d+(∑ i,d i)/2 := by
  unfold ReciprocalTranslation.tv
  have h : (∑ i,max (d i) 0) = ∑ i,(|d i|+d i)/2 := by
    apply Finset.sum_congr rfl
    intro i _
    by_cases hs : 0≤d i
    · rw [max_eq_left hs,abs_of_nonneg hs]
      ring
    · have hs' := le_of_not_ge hs
      rw [max_eq_right hs',abs_of_nonpos hs']
      ring
  rw [h,← Finset.sum_div,Finset.sum_add_distrib]
  ring

theorem push_sum {I M : Type*} [Fintype I] [Fintype M]
    (d : I → ℝ) (K : I → M → ℝ) (hs : ∀ i,∑ m,K i m=1) :
    (∑ m,ReciprocalTranslation.push K d m)=∑ i,d i := by
  unfold ReciprocalTranslation.push
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_mul,hs i,one_mul]

-- Exact value of access, not a generic measure of learning.
-- d may have nonzero total mass; the previous signed loss applies.
theorem access_value_identity {I M : Type*} [Fintype I] [Fintype M]
    (base d : I → ℝ) (K : I → M → ℝ) (hs : ∀ i,∑ m,K i m=1) :
    value base d (bestPolicy d)-
      value base d (readPolicy K (bestPolicy (ReciprocalTranslation.push K d))) =
      ReciprocalTranslation.hidden K d := by
  rw [bestPolicy_exact,best_read_value,max_sum_identity,max_sum_identity,push_sum d K hs]
  unfold ReciprocalTranslation.hidden
  ring

theorem access_value_cancellation {I M : Type*} [Fintype I] [Fintype M]
    (base d : I → ℝ) (K : I → M → ℝ) (hs : ∀ i,∑ m,K i m=1) :
    value base d (bestPolicy d)-
      value base d (readPolicy K (bestPolicy (ReciprocalTranslation.push K d))) =
      ∑ m,min (posMass d (fun i => K i m)) (negMass d (fun i => K i m)) := by
  rw [access_value_identity base d K hs,ReciprocalTranslation.hidden_exact K d hs]

-- Improvement on a standardized task requires alignment with the
-- consequence advantage, not merely a changed response.
theorem positive_change_iff {I : Type*} [Fintype I]
    (base d p q : I → ℝ) :
    value base d p<value base d q ↔ 0<∑ i,d i*(q i-p i) := by
  have h := policy_change base d p q
  constructor <;> intro he <;> linarith

theorem reversed_consequence_change {I : Type*} [Fintype I]
    (base base' d p q : I → ℝ) :
    value base' (fun i => -d i) q-value base' (fun i => -d i) p =
      -(value base d q-value base d p) := by
  rw [policy_change,policy_change,← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

#print axioms access_value_identity
#print axioms access_value_cancellation
#print axioms reversed_consequence_change
end ConsequenceLearning
end GTRCM
