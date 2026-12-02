import GTRCM.ConsequenceExclusion
open BigOperators
namespace GTRCM
namespace ShearExclusion

-- Chosen continuum chart, not derived space or material ontology.
noncomputable def dot {I : Type*} [Fintype I] (n t : I → ℝ) : ℝ :=
  ∑ i,n i*t i

-- Contraction of hydrostatic stress with normal and tangent.
noncomputable def isotropic {I : Type*} [Fintype I] (p : ℝ)
    (n t : I → ℝ) : ℝ := p*dot n t

-- Contraction of added shear stress G*gamma*(n ⊗ t + t ⊗ n).
noncomputable def shearPart {I : Type*} [Fintype I] (g gamma : ℝ)
    (n t u v : I → ℝ) : ℝ :=
  ∑ i,∑ j, u i*(g*gamma*(n i*t j+t i*n j))*v j

theorem dot_symm {I : Type*} [Fintype I] (n t : I → ℝ) :
    dot n t=dot t n := by
  unfold dot
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem shear_factor {I : Type*} [Fintype I] (g gamma : ℝ)
    (n t u v : I → ℝ) :
    shearPart g gamma n t u v =
      g*gamma*(dot u n*dot t v+dot u t*dot n v) := by
  unfold shearPart dot
  calc
    _ = ∑ i, g*gamma*(u i*n i*(∑ j,t j*v j)+u i*t i*(∑ j,n j*v j)) := by
      apply Finset.sum_congr rfl
      intro i _
      simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro j _
      ring
    _ = _ := by
      rw [← Finset.mul_sum,Finset.sum_add_distrib,← Finset.sum_mul,← Finset.sum_mul]

theorem isotropic_no_shear {I : Type*} [Fintype I] (p : ℝ)
    (n t : I → ℝ) (h : dot n t=0) :
    isotropic p n t=0 := by simp [isotropic,h]

theorem shear_traction {I : Type*} [Fintype I] (g gamma : ℝ)
    (n t : I → ℝ) (hn : dot n n=1) (ht : dot t t=1)
    (ho : dot n t=0) :
    shearPart g gamma n t n t=g*gamma := by
  rw [shear_factor,hn,ht,ho]
  ring

theorem shear_incompatible {I : Type*} [Fintype I]
    (p q g gamma : ℝ) (n t : I → ℝ)
    (hn : dot n n=1) (ht : dot t t=1) (ho : dot n t=0)
    (hg : g>0) (hgamma : gamma≠0) :
    isotropic p n t ≠ isotropic q n t+shearPart g gamma n t n t := by
  rw [isotropic_no_shear p n t ho,isotropic_no_shear q n t ho,
    shear_traction g gamma n t hn ht ho,zero_add]
  exact Ne.symm (mul_ne_zero (ne_of_gt hg) hgamma)

-- At zero strain this comparison does NOT distinguish the regimes.
theorem zero_strain_alias {I : Type*} [Fintype I] (p q g : ℝ)
    (n t : I → ℝ) (ho : dot n t=0) :
    isotropic p n t=isotropic q n t+shearPart g 0 n t n t := by
  rw [isotropic_no_shear p n t ho,isotropic_no_shear q n t ho,shear_factor]
  ring

-- Isotropy of the unstrained state is not absence of elastic response.
theorem same_base_different_constraint (g h gamma : ℝ)
    (hg : g≠h) (hc : gamma≠0) :
    g*0=h*0 ∧ g*gamma≠h*gamma := by
  refine ⟨by ring,?_⟩
  intro he
  apply hg
  exact mul_right_cancel₀ hc he

-- Energy-density budget in an already chosen elastic regime.
noncomputable def strainEnergy (g gamma : ℝ) : ℝ := g*gamma^2/2

theorem strain_energy_positive (g gamma : ℝ) (hg : 0<g) (hc : gamma≠0) :
    0<strainEnergy g gamma := by
  unfold strainEnergy
  positivity

theorem no_shear_without_budget (g gamma budget : ℝ)
    (hg : 0<g) (hb : strainEnergy g gamma≤budget) (hz : budget≤0) :
    gamma=0 := by
  by_contra hc
  linarith [strain_energy_positive g gamma hg hc]

theorem excluded_strain (g gamma budget : ℝ)
    (hb : strainEnergy g gamma≤budget) :
    g*gamma^2≤2*budget := by
  unfold strainEnergy at hb
  linarith

theorem stress_budget (g gamma budget : ℝ) (hg : 0≤g)
    (hb : strainEnergy g gamma≤budget) :
    (g*gamma)^2≤2*g*budget := by
  have h := mul_le_mul_of_nonneg_left (excluded_strain g gamma budget hb) hg
  nlinarith only [h]

-- Same stress at one deformation cannot determine a modulus if strain=0.
theorem stiffness_alias_iff (g h gamma : ℝ) :
    g*gamma=h*gamma ↔ g=h ∨ gamma=0 := by
  constructor
  · intro he
    by_cases hc : gamma=0
    · exact Or.inr hc
    · exact Or.inl (mul_right_cancel₀ hc he)
  · rintro (rfl|rfl) <;> ring

#print axioms dot_symm
#print axioms shear_factor
#print axioms isotropic_no_shear
#print axioms shear_traction
#print axioms shear_incompatible
#print axioms zero_strain_alias
#print axioms same_base_different_constraint
#print axioms strain_energy_positive
#print axioms no_shear_without_budget
#print axioms excluded_strain
#print axioms stress_budget
#print axioms stiffness_alias_iff

end ShearExclusion
end GTRCM
