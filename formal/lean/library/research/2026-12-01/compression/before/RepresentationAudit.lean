import GTRCM.FoundationsAudit

open BigOperators
namespace GTRCM

-- General criterion: the measured quantity must be constant on every
-- fibre of the observation, even when the observation is not injective.
theorem reconstruction_iff {X A B : Type*} [Nonempty B]
    (observe : X → A) (target : X → B) :
    (∃ F : A → B, ∀ x, F (observe x) = target x) ↔
      (∀ x y, observe x = observe y → target x = target y) := by
  classical
  constructor
  · rintro ⟨F, h⟩ x y hxy
    rw [← h x, ← h y, hxy]
  · intro h
    let F : A → B := fun a =>
      if ha : ∃ x, observe x = a then target (Classical.choose ha)
      else Classical.choice inferInstance
    refine ⟨F, ?_⟩
    intro x
    have hx : ∃ y, observe y = observe x := ⟨x, rfl⟩
    simp only [F, dif_pos hx]
    exact h _ _ (Classical.choose_spec hx)

theorem edge_offset_invariance {X : Type*} [Fintype X]
    (next : X → X) (f : X → ℚ) (c : ℚ) :
    edgeEnergy next (fun x => f x + c) = edgeEnergy next f := by
  unfold edgeEnergy
  apply Finset.sum_congr rfl
  intro x hx
  congr 1
  ring

theorem edge_plateau_exact :
    edgeEnergy next4 plateauA = 2 ∧ edgeEnergy next4 plateauB = 2 := by
  simp only [edgeEnergy, Fin.sum_univ_succ, Fin.sum_univ_zero, add_zero]
  change ((1-0:ℚ)^2 + ((1-1:ℚ)^2 + ((0-1:ℚ)^2 + (0-0:ℚ)^2)) = 2) ∧
    ((2-1:ℚ)^2 + ((2-2:ℚ)^2 + ((1-2:ℚ)^2 + (1-1:ℚ)^2)) = 2)
  norm_num

theorem no_density_from_edge :
    ¬ ∃ F : ℚ → ℚ, ∀ f : Fin 4 → ℚ, F (edgeEnergy next4 f) = density f := by
  intro h
  have hf := (reconstruction_iff (edgeEnergy next4) density).mp h
  obtain ⟨ha,hb,_,_⟩ := plateau_exact
  obtain ⟨he1,he2⟩ := edge_plateau_exact
  have hh := hf plateauA plateauB (he1.trans he2.symm)
  rw [ha,hb] at hh
  norm_num at hh

theorem no_edge_from_density :
    ¬ ∃ F : ℚ → ℚ, ∀ f : Fin 4 → ℚ, F (density f) = edgeEnergy next4 f := by
  intro h
  have hf := (reconstruction_iff density (edgeEnergy next4)).mp h
  obtain ⟨_,hb,_,_⟩ := plateau_exact
  obtain ⟨ha,_,he⟩ := central_blind_mode
  have hh := hf plateauB alternating (hb.trans ha.symm)
  rw [edge_plateau_exact.2,he] at hh
  norm_num at hh

-- Stronger no-go even when both derivative energies are available.
theorem no_density_from_both :
    ¬ ∃ F : ℚ × ℚ → ℚ, ∀ f : Fin 4 → ℚ,
      F (centralInertia next4 prev4 f, edgeEnergy next4 f) = density f := by
  intro h
  have hf := (reconstruction_iff
    (fun f : Fin 4 → ℚ => (centralInertia next4 prev4 f, edgeEnergy next4 f)) density).mp h
  obtain ⟨ha,hb,hc,hd⟩ := plateau_exact
  obtain ⟨he1,he2⟩ := edge_plateau_exact
  have hh := hf plateauA plateauB (by rw [hc,hd,he1,he2])
  rw [ha,hb] at hh
  norm_num at hh

-- Discrete gradient energies: the central stencil is the average of
-- two neighboring edge differences. Its missing energy is exact.
theorem local_stencil_identity (a b c : ℚ) :
    ((b-a)^2 + (c-b)^2)/2 - ((c-a)/2)^2 = (c-2*b+a)^2/4 := by ring

theorem central_le_edge_local (a b c : ℚ) :
    ((c-a)/2)^2 ≤ ((b-a)^2 + (c-b)^2)/2 := by
  have h := local_stencil_identity a b c
  nlinarith [sq_nonneg (c-2*b+a)]

#print axioms reconstruction_iff
#print axioms edge_offset_invariance
#print axioms edge_plateau_exact
#print axioms no_density_from_edge
#print axioms no_edge_from_density
#print axioms no_density_from_both
#print axioms local_stencil_identity
#print axioms central_le_edge_local

-- The forward and central energies are now linked for ANY finite
-- permutation of the represented sites, not only a four-cycle.
def secondEnergy {X : Type*} [Fintype X] (e : X ≃ X) (f : X → ℚ) : ℚ :=
  ∑ x, (f (e x) - 2 * f x + f (e.symm x))^2

theorem stencil_global {X : Type*} [Fintype X] (e : X ≃ X) (f : X → ℚ) :
    edgeEnergy e f - centralInertia e e.symm f = secondEnergy e f / 4 := by
  have hshift : (∑ x, (f x - f (e.symm x))^2) = edgeEnergy e f := by
    unfold edgeEnergy
    calc
      (∑ x, (f x - f (e.symm x))^2) =
        ∑ x, (f (e x) - f (e.symm (e x)))^2 :=
          (e.sum_comp (fun x => (f x - f (e.symm x))^2)).symm
      _ = ∑ x, (f (e x) - f x)^2 := by simp
  have hsum := Finset.sum_congr (s₁ := (Finset.univ : Finset X)) rfl
    (fun x _ => local_stencil_identity (f (e.symm x)) (f x) (f (e x)))
  simp only [Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_add_distrib] at hsum
  rw [hshift] at hsum
  unfold edgeEnergy centralInertia secondEnergy
  unfold edgeEnergy at hsum
  linarith

theorem central_le_edge {X : Type*} [Fintype X] (e : X ≃ X) (f : X → ℚ) :
    centralInertia e e.symm f ≤ edgeEnergy e f := by
  have h := stencil_global e f
  have hn : 0 ≤ secondEnergy e f := by
    unfold secondEnergy
    exact Finset.sum_nonneg (fun _ _ => sq_nonneg _)
  linarith

-- At each site equality between the two energies forces the second
-- difference to vanish; there is no cancellation of positive errors.
theorem stencil_equality_iff {X : Type*} [Fintype X] (e : X ≃ X) (f : X → ℚ) :
    edgeEnergy e f = centralInertia e e.symm f ↔
      ∀ x, f (e x) - 2 * f x + f (e.symm x) = 0 := by
  have h := stencil_global e f
  constructor
  · intro he
    have hz : secondEnergy e f = 0 := by linarith
    unfold secondEnergy at hz
    have hall := (Finset.sum_eq_zero_iff_of_nonneg
      (s := (Finset.univ : Finset X)) (fun x _ => sq_nonneg (f (e x) - 2 * f x + f (e.symm x)))).mp hz
    intro x
    have hx := hall x (Finset.mem_univ x)
    nlinarith
  · intro he
    have hz : secondEnergy e f = 0 := by
      unfold secondEnergy
      simp [he]
    linarith

#print axioms stencil_global
#print axioms central_le_edge
#print axioms stencil_equality_iff
end GTRCM
