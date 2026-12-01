import GTRCM.ReciprocalTranslation
open BigOperators
namespace GTRCM
namespace HistoryGeneralization
open PhysicalTranslation ReciprocalTranslation

-- All domains are chosen representations, not ontological carriers.
theorem finite_path_budget (D V : ℕ → ℝ) (n : ℕ) :
    V n-V 0 = (D 0-V 0)-(D n-V n) -
      ∑ k ∈ Finset.range n, (D k-D (k+1)) := by
  rw [Finset.sum_range_sub']
  ring

theorem arbitrary_path_budget {I M : Type*} [Fintype I] [Fintype M]
    (d : ℕ → I → ℝ) (K : ℕ → I → I → ℝ)
    (R : ℕ → I → M → ℝ) (n : ℕ)
    (h : ∀ k, d (k+1)=push (K k) (d k)) :
    tv (push (R n) (d n))-tv (push (R 0) (d 0)) =
      hidden (R 0) (d 0)-hidden (R n) (d n) -
      ∑ k ∈ Finset.range n, hidden (K k) (d k) := by
  have hs : (∑ k ∈ Finset.range n, hidden (K k) (d k)) =
      ∑ k ∈ Finset.range n, (tv (d k)-tv (d (k+1))) := by
    apply Finset.sum_congr rfl
    intro k _
    rw [h k]
    rfl
  rw [hs]
  exact finite_path_budget (fun k => tv (d k)) (fun k => tv (push (R k) (d k))) n

theorem arbitrary_path_gain_bound {I M : Type*} [Fintype I] [Fintype M]
    (d : ℕ → I → ℝ) (K : ℕ → I → I → ℝ)
    (R : ℕ → I → M → ℝ) (n : ℕ)
    (h : ∀ k, d (k+1)=push (K k) (d k))
    (hk : ∀ k i j,0 ≤ K k i j) (hks : ∀ k i,∑ j,K k i j=1)
    (hr : ∀ i m,0 ≤ R n i m) (hrs : ∀ i,∑ m,R n i m=1) :
    tv (push (R n) (d n))-tv (push (R 0) (d 0)) ≤ hidden (R 0) (d 0) := by
  rw [arbitrary_path_budget d K R n h]
  have hn : 0 ≤ ∑ k ∈ Finset.range n, hidden (K k) (d k) :=
    Finset.sum_nonneg (fun k _ => hidden_nonneg (K k) (d k) (hk k) (hks k))
  linarith [hidden_nonneg (R n) (d n) hr hrs]

-- A preselected contrast can be compressed to one sign bit, when
-- the comparator has access to the required classification.
noncomputable def signKernel {I : Type*} (d : I → ℝ) (i : I) (b : Bool) : ℝ :=
  if b = (if 0 ≤ d i then true else false) then 1 else 0

theorem signKernel_nonneg {I : Type*} (d : I → ℝ) (i : I) (b : Bool) :
    0 ≤ signKernel d i b := by unfold signKernel; split <;> norm_num

theorem signKernel_normalized {I : Type*} (d : I → ℝ) (i : I) :
    ∑ b,signKernel d i b=1 := by
  classical
  by_cases h : 0 ≤ d i <;> simp [Finset.sum_bool,signKernel,h]

theorem one_bit_preserves_chosen_contrast {I : Type*} [Fintype I] (d : I → ℝ) :
    tv (push (signKernel d) d)=tv d := by
  apply (preservation_iff d (signKernel d) (signKernel_nonneg d) (signKernel_normalized d)).mpr
  intro b
  cases b
  · left
    unfold posMass
    apply Finset.sum_eq_zero
    intro i _
    by_cases h : 0 ≤ d i
    · simp [signKernel,h]
    · simp [signKernel,h,max_eq_right (le_of_not_ge h)]
  · right
    unfold negMass
    apply Finset.sum_eq_zero
    intro i _
    by_cases h : 0 ≤ d i
    · simp [signKernel,h,max_eq_right (by linarith : -d i ≤ 0)]
    · simp [signKernel,h]

-- Deterministic exact memory for every possible distinction requires
-- enough distinct accessible states (not a bound on energy).
theorem universal_decoder_capacity {I M : Type*} [Fintype I] [Fintype M]
    (encode : I → M) (decode : M → I)
    (h : ∀ i,decode (encode i)=i) :
    Fintype.card I ≤ Fintype.card M :=
  Fintype.card_le_of_injective encode (fun x y e => by
    have he := congrArg decode e
    simpa only [h x,h y] using he)

-- Reset of a reversible joint preparation moves distinctions into
-- other accessible or inaccessible degrees of freedom.
theorem reset_capacity {M E : Type*} [Fintype M] [Fintype E]
    (F : M × E ≃ M × E) (e0 : E) (m0 : M)
    (h : ∀ m,(F (m,e0)).1=m0) :
    Fintype.card M ≤ Fintype.card E := by
  apply Fintype.card_le_of_injective (fun m => (F (m,e0)).2)
  intro x y he
  have hh : F (x,e0)=F (y,e0) := Prod.ext ((h x).trans (h y).symm) he
  exact congrArg Prod.fst (F.injective hh)

-- Common readout of a chosen contrast cannot exceed joint capacity.
theorem chosen_bit_optimal {I M : Type*} [Fintype I] [Fintype M]
    (d : I → ℝ) (K : I → M → ℝ)
    (hk : ∀ i m,0 ≤ K i m) (hs : ∀ i,∑ m,K i m=1) :
    tv (push K d) ≤ tv (push (signKernel d) d) := by
  rw [one_bit_preserves_chosen_contrast]
  exact contraction d K hk hs

#print axioms arbitrary_path_budget
#print axioms arbitrary_path_gain_bound
#print axioms one_bit_preserves_chosen_contrast
#print axioms reset_capacity
end HistoryGeneralization
end GTRCM
