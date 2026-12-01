import GTRCM.ScopeAudit

open BigOperators
namespace GTRCM
namespace Partness

-- Kime R37/R47: coordinates of a chosen finite contact regime.
-- r is a difference of two rate arrays on nonempty subset flips.
-- Its value on the empty set is irrelevant.
def Invisible {J : Type*} [DecidableEq J] (r : Finset J → ℝ) : Prop :=
  ∀ u v : Finset J, u.Nonempty → v.Nonempty → Disjoint u v →
    ∑ t ∈ v.powerset, r (u ∪ t) = 0

def PairCancel {J : Type*} [DecidableEq J] (r : Finset J → ℝ) : Prop :=
  ∀ s : Finset J, s.Nonempty → ∀ j, j ∉ s →
    r s + r (insert j s) = 0

theorem invisible_pair_iff {J : Type*} [DecidableEq J] (r : Finset J → ℝ) :
    Invisible r ↔ PairCancel r := by
  constructor
  · intro h s hs j hj
    have hh := h s {j} hs (Finset.singleton_nonempty j)
      (by simpa [Finset.disjoint_singleton_right] using hj)
    rw [show ({j} : Finset J) = insert j ∅ by simp, Finset.sum_powerset_insert (by simp)] at hh
    simpa [Finset.union_insert] using hh
  · intro h u v hu hv hd
    induction v using Finset.induction_on with
    | empty => simp at hv
    | insert j v hj ih =>
      rw [Finset.sum_powerset_insert hj, ← Finset.sum_add_distrib]
      apply Finset.sum_eq_zero
      intro t ht
      have hsub := Finset.mem_powerset.mp ht
      have hju : j ∉ u := by
        intro hmem
        exact (Finset.disjoint_left.mp hd hmem (Finset.mem_insert_self j v))
      have hjt : j ∉ t := fun hm => hj (hsub hm)
      have hnot : j ∉ u ∪ t := by simp [hju,hjt]
      have hn : (u ∪ t).Nonempty := hu.mono Finset.subset_union_left
      have hh := h (u ∪ t) hn j hnot
      rw [Finset.union_insert]
      exact hh

-- The sign is written relative to the maximal subset of this regime.
def parityDirection {J : Type*} [Fintype J] (s : Finset J) : ℝ :=
  (-1 : ℝ)^(Fintype.card J - s.card)

theorem parity_pair_cancel {J : Type*} [Fintype J] [DecidableEq J] (c : ℝ) :
    PairCancel (fun s : Finset J => parityDirection s * c) := by
  intro s hs j hj
  have hcard := Finset.card_insert_of_not_mem hj
  have hle := Finset.card_le_univ (insert j s)
  change parityDirection s * c + parityDirection (insert j s) * c = 0
  unfold parityDirection
  rw [show Fintype.card J - s.card =
    (Fintype.card J - (insert j s).card)+1 by omega, pow_succ]
  ring

-- Reverse induction via the cardinality deficit. Does not rely on a
-- numerical rank check or a fixed number of coordinates.
theorem pair_cancel_determined {J : Type*} [Fintype J] [DecidableEq J]
    (r : Finset J → ℝ) (h : PairCancel r) :
    ∀ s : Finset J, s.Nonempty →
      r s = parityDirection s * r Finset.univ := by
  have aux : ∀ k : ℕ, ∀ s : Finset J, s.Nonempty →
      Fintype.card J - s.card = k →
      r s = parityDirection s * r Finset.univ := by
    intro k
    induction k using Nat.strong_induction_on with
    | h k ih =>
      intro s hs hk
      by_cases he : s = Finset.univ
      · subst s
        simp [parityDirection]
      · have hex : ∃ j : J, j ∉ s := by
          by_contra hn
          push_neg at hn
          exact he (Finset.eq_univ_of_forall hn)
        obtain ⟨j,hj⟩ := hex
        have hc := Finset.card_insert_of_not_mem hj
        have hl := Finset.card_le_univ (insert j s)
        have hlt : Fintype.card J - (insert j s).card < k := by omega
        have hin : (insert j s).Nonempty := ⟨j,Finset.mem_insert_self j s⟩
        have hr := ih _ hlt (insert j s) hin rfl
        have hp := h s hs j hj
        unfold parityDirection at *
        rw [show Fintype.card J - s.card =
          (Fintype.card J - (insert j s).card)+1 by omega, pow_succ]
        rw [hr] at hp
        linarith
  intro s hs
  exact aux _ s hs rfl

theorem invisible_iff_parity {J : Type*} [Fintype J] [DecidableEq J]
    (r : Finset J → ℝ) :
    Invisible r ↔ ∀ s : Finset J, s.Nonempty →
      r s = parityDirection s * r Finset.univ := by
  constructor
  · intro h
    exact pair_cancel_determined r ((invisible_pair_iff r).mp h)
  · intro h
    apply (invisible_pair_iff r).mpr
    intro s hs j hj
    have hin : (insert j s).Nonempty := ⟨j,Finset.mem_insert_self j s⟩
    rw [h s hs,h (insert j s) hin]
    exact parity_pair_cancel (r Finset.univ) s hs j hj

theorem invisible_and_full_zero {J : Type*} [Fintype J] [DecidableEq J]
    (r : Finset J → ℝ) (h : Invisible r) (hzero : r Finset.univ = 0)
    (s : Finset J) (hs : s.Nonempty) : r s = 0 := by
  rw [(invisible_iff_parity r).mp h s hs,hzero,mul_zero]

-- Kime R63: equality extends from a dense comparison domain to its
-- specified Hausdorff completion for continuous response functionals.
theorem dense_comparison_unique {X Y : Type*} [TopologicalSpace X]
    [TopologicalSpace Y] [T2Space Y] (D : Set X) (f g : X → Y)
    (hd : Dense D) (hf : Continuous f) (hg : Continuous g)
    (he : Set.EqOn f g D) : f = g :=
  Continuous.ext_on hd hf hg he

#print axioms invisible_pair_iff
#print axioms parity_pair_cancel
#print axioms pair_cancel_determined
#print axioms invisible_iff_parity
#print axioms invisible_and_full_zero
#print axioms dense_comparison_unique

-- Two rate arrays are indistinguishable on all nonempty proper
-- projections exactly when their difference lies along the parity direction.
def projectedRate {J : Type*} [DecidableEq J]
    (r : Finset J → ℝ) (u v : Finset J) : ℝ :=
  ∑ t ∈ v.powerset, r (u ∪ t)

theorem projected_rates_iff {J : Type*} [Fintype J] [DecidableEq J]
    (r q : Finset J → ℝ) :
    (∀ u v : Finset J, u.Nonempty → v.Nonempty → Disjoint u v →
        projectedRate r u v = projectedRate q u v) ↔
    (∀ s : Finset J, s.Nonempty →
        r s - q s = parityDirection s * (r Finset.univ - q Finset.univ)) := by
  rw [← invisible_iff_parity (fun s => r s - q s)]
  constructor
  · intro h u v hu hv hd
    have he := h u v hu hv hd
    unfold projectedRate at he
    rw [Finset.sum_sub_distrib,he,sub_self]
  · intro h u v hu hv hd
    have he := h u v hu hv hd
    rw [Finset.sum_sub_distrib] at he
    exact sub_eq_zero.mp he

theorem parity_abs {J : Type*} [Fintype J] (s : Finset J) :
    |parityDirection s| = 1 := by
  simp [parityDirection, abs_pow]

theorem one_resolved_rate_suffices {J : Type*} [Fintype J] [DecidableEq J]
    (r q : Finset J → ℝ)
    (h : Invisible (fun s => r s - q s))
    (u : Finset J) (hu : u.Nonempty) (he : r u = q u) :
    ∀ s : Finset J, s.Nonempty → r s = q s := by
  have hp := (invisible_iff_parity (fun s => r s - q s)).mp h u hu
  have hne : parityDirection u ≠ 0 := by
    intro hz
    have ha := parity_abs u
    rw [hz,abs_zero] at ha
    norm_num at ha
  have hz : r Finset.univ - q Finset.univ = 0 := by
    apply (mul_eq_zero.mp (show parityDirection u * (r Finset.univ - q Finset.univ) = 0 by
      rw [← hp,he,sub_self])).resolve_left hne
  intro s hs
  exact sub_eq_zero.mp (invisible_and_full_zero (fun s => r s - q s) h hz s hs)

theorem positive_parity_family {J : Type*} [Fintype J] [DecidableEq J]
    (c : ℝ) (hc : |c| < 1) (s : Finset J) :
    0 < 1 + parityDirection s * c := by
  have h : |parityDirection s * c| < 1 := by
    rw [abs_mul,parity_abs,one_mul]
    exact hc
  have hn := (abs_lt.mp h).1
  linarith

theorem parity_family_same_projections {J : Type*} [Fintype J] [DecidableEq J]
    (a b : ℝ) (u v : Finset J) (hu : u.Nonempty) (hv : v.Nonempty) (hd : Disjoint u v) :
    projectedRate (fun s => 1 + parityDirection s * a) u v =
    projectedRate (fun s => 1 + parityDirection s * b) u v := by
  have h : Invisible (fun s : Finset J => parityDirection s * (a-b)) :=
    (invisible_pair_iff _).mpr (parity_pair_cancel (a-b))
  have he := h u v hu hv hd
  unfold projectedRate
  apply sub_eq_zero.mp
  rw [← Finset.sum_sub_distrib]
  convert he using 1
  apply Finset.sum_congr rfl
  intro t ht
  ring

-- Exact partial trace of a two-factor matrix in the represented tensor basis.
noncomputable def partialTraceRight {I J : Type*} [Fintype J]
    (M : Matrix (I × J) (I × J) ℂ) : Matrix I I ℂ :=
  fun i k => ∑ j, M (i,j) (k,j)

theorem partial_trace_tensor {I J : Type*} [Fintype J]
    (A : Matrix I I ℂ) (B : Matrix J J ℂ) :
    partialTraceRight (Matrix.kronecker A B) = B.trace • A := by
  ext i k
  change (∑ j, A i k * B j j) = B.trace * A i k
  rw [← Finset.mul_sum]
  change A i k * B.trace = B.trace * A i k
  ring

theorem traceless_factor_invisible {I J : Type*} [Fintype J]
    (A : Matrix I I ℂ) (B : Matrix J J ℂ) (h : B.trace = 0) :
    partialTraceRight (Matrix.kronecker A B) = 0 := by
  rw [partial_trace_tensor,h,zero_smul]

-- R47's coefficient-space characterization, conditional on the
-- Pauli basis and its partial-trace rule. 0 = identity label.
def deleteTraceCoeff {n : ℕ} (a : (Fin (n+1) → Fin 4) → ℝ)
    (j : Fin (n+1)) (w : Fin n → Fin 4) : ℝ :=
  2 * a (j.insertNth 0 w)

theorem coefficient_kernel_iff {n : ℕ} (a : (Fin (n+1) → Fin 4) → ℝ) :
    (∀ j w, deleteTraceCoeff a j w = 0) ↔
    (∀ (v : Fin (n+1) → Fin 4) j, v j = 0 → a v = 0) := by
  constructor
  · intro h v j hj
    have he := h j (j.removeNth v)
    unfold deleteTraceCoeff at he
    rw [Fin.insertNth_removeNth, ← hj, Function.update_eq_self] at he
    linarith
  · intro h j w
    unfold deleteTraceCoeff
    have he : (Fin.insertNth (α := fun _ : Fin (n+1) => Fin 4) j 0 w) j = 0 := by simp
    rw [h _ j he,mul_zero]

#print axioms projected_rates_iff
#print axioms parity_abs
#print axioms one_resolved_rate_suffices
#print axioms positive_parity_family
#print axioms parity_family_same_projections
#print axioms partial_trace_tensor
#print axioms traceless_factor_invisible
#print axioms coefficient_kernel_iff

-- R47: exact dimension of the coefficient-space kernel, not a
-- numerical rank estimate. The physical Pauli basis is an extra premise.
def fullSupportKernel (n : ℕ) :
    Submodule ℝ ((Fin n → Fin 4) → ℝ) where
  carrier := {a | ∀ (v : Fin n → Fin 4) j, v j = 0 → a v = 0}
  zero_mem' := by simp
  add_mem' := by
    intro a b ha hb v j hj
    change a v + b v = 0
    rw [ha v j hj,hb v j hj,add_zero]
  smul_mem' := by
    intro c a ha v j hj
    change c * a v = 0
    rw [ha v j hj,mul_zero]

noncomputable def fullSupportEquiv (n : ℕ) :
    fullSupportKernel n ≃ₗ[ℝ] ((Fin n → Fin 3) → ℝ) := by
  classical
  refine {
    toFun := fun a w => a.val (fun j => (w j).succ)
    invFun := fun b => ⟨fun v =>
      if h : ∀ j, v j ≠ 0 then b (fun j => (v j).pred (h j)) else 0, ?_⟩
    left_inv := ?_
    right_inv := ?_
    map_add' := ?_
    map_smul' := ?_ }
  · intro a b
    rfl
  · intro c a
    rfl
  · intro v j hj
    dsimp
    rw [dif_neg]
    intro h
    exact h j hj
  · intro a
    apply Subtype.ext
    funext v
    change (if h : ∀ j, v j ≠ 0 then
      a.val (fun j => ((v j).pred (h j)).succ) else 0) = a.val v
    by_cases h : ∀ j, v j ≠ 0
    · rw [dif_pos h]
      apply congrArg a.val
      funext j
      exact Fin.succ_pred (v j) (h j)
    · rw [dif_neg h]
      push_neg at h
      obtain ⟨j,hj⟩ := h
      exact (a.property v j hj).symm
  · intro b
    funext w
    change (if h : ∀ j, (w j).succ ≠ 0 then
      b (fun j => (w j).succ.pred (h j)) else 0) = b w
    rw [dif_pos (fun j => Fin.succ_ne_zero (w j))]
    apply congrArg b
    funext j
    exact Fin.pred_succ (w j)

theorem fullSupport_finrank (n : ℕ) :
    Module.finrank ℝ (fullSupportKernel n) = 3^n := by
  rw [(fullSupportEquiv n).finrank_eq,Module.finrank_fintype_fun_eq_card,
    Fintype.card_fun]
  simp

theorem coefficient_kernel_membership {n : ℕ} (a : (Fin (n+1) → Fin 4) → ℝ) :
    (∀ j w, deleteTraceCoeff a j w = 0) ↔ a ∈ fullSupportKernel (n+1) :=
  coefficient_kernel_iff a

#print axioms fullSupport_finrank
#print axioms coefficient_kernel_membership

end Partness
end GTRCM
