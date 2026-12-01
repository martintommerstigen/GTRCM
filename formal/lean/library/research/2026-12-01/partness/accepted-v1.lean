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

end Partness
end GTRCM
