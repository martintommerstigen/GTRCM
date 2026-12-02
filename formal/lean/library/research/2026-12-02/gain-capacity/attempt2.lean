import GTRCM.AdaptiveExchange
import GTRCM.ContactEnergy
namespace GTRCM
namespace GainCapacity
open BigOperators

-- Chosen passive quadratic contact, with finite internal mode index.
-- x and y are local comparison coordinates; no ontological carrier.
noncomputable def cost {I : Type*} [Fintype I]
    (K : ℝ) (c b : I → ℝ) (x : ℝ) (y : I → ℝ) : ℝ :=
  K*x^2/2+∑ i,(c i*(y i)^2/2-b i*x*y i)

noncomputable def gain {I : Type*} (c b : I → ℝ) (i : I) : ℝ :=
  b i/c i

noncomputable def softening {I : Type*} [Fintype I] (c b : I → ℝ) : ℝ :=
  ∑ i,(b i)^2/c i

theorem square_completion {I : Type*} [Fintype I]
    (K : ℝ) (c b : I → ℝ) (x : ℝ) (y : I → ℝ)
    (hc : ∀ i,c i≠0) :
    cost K c b x y=(K-softening c b)*x^2/2+
      ∑ i,c i/2*(y i-gain c b i*x)^2 := by
  unfold cost softening gain
  have he : (∑ i,c i/2*(y i-b i/c i*x)^2)=
      ∑ i,(c i*(y i)^2/2-b i*x*y i+(b i)^2/c i*x^2/2) := by
    apply Finset.sum_congr rfl
    intro i _
    field_simp [hc i]
    ring
  rw [he,Finset.sum_add_distrib]
  have hs : (∑ i,b i^2/c i*x^2/2)=(∑ i,b i^2/c i)*x^2/2 := by
    simp_rw [div_eq_mul_inv]
    rw [Finset.sum_mul,Finset.sum_mul]
  rw [hs]
  ring

theorem passive_iff {I : Type*} [Fintype I] (K : ℝ) (c b : I → ℝ)
    (hc : ∀ i,0<c i) :
    (∀ x y,0≤cost K c b x y) ↔ softening c b ≤ K := by
  constructor
  · intro h
    have hh := h 1 (gain c b)
    rw [square_completion K c b 1 (gain c b) (fun i => (hc i).ne')] at hh
    simp at hh
    linarith
  · intro h x y
    rw [square_completion K c b x y (fun i => (hc i).ne')]
    exact add_nonneg (div_nonneg (mul_nonneg (sub_nonneg.mpr h) (sq_nonneg x)) (by norm_num))
      (Finset.sum_nonneg (fun i _ => mul_nonneg (div_nonneg (hc i).le (by norm_num)) (sq_nonneg _)))

theorem gain_budget {I : Type*} [Fintype I] (K : ℝ) (c b : I → ℝ)
    (hc : ∀ i,0<c i) (h : ∀ x y,0≤cost K c b x y) :
    (∑ i,c i*(gain c b i)^2) ≤ K := by
  have he : (∑ i,c i*(gain c b i)^2)=softening c b := by
    unfold softening gain
    apply Finset.sum_congr rfl
    intro i _
    field_simp [(hc i).ne']
    ring
  rw [he]
  exact (passive_iff K c b hc).mp h

-- c_i=m_i*omega_i^2 in the clamped input oscillator.
theorem frequency_budget {I : Type*} [Fintype I]
    (K : ℝ) (m w c b : I → ℝ)
    (hc : ∀ i,0<c i) (hw : ∀ i,c i=m i*(w i)^2)
    (h : ∀ x y,0≤cost K c b x y) :
    (∑ i,m i*(w i)^2*(gain c b i)^2) ≤ K := by
  simp_rw [← hw]
  exact gain_budget K c b hc h

theorem weighted_gain_bound {I : Type*} [Fintype I]
    (K W : ℝ) (m w c b : I → ℝ)
    (hc : ∀ i,0<c i) (hm : ∀ i,0 ≤ m i)
    (hw : ∀ i,c i=m i*(w i)^2) (hW : 0<W)
    (hmin : ∀ i,W^2≤(w i)^2)
    (h : ∀ x y,0≤cost K c b x y) :
    (∑ i,m i*(gain c b i)^2) ≤ K/W^2 := by
  apply (le_div_iff₀ (sq_pos_of_pos hW)).mpr
  have hb := frequency_budget K m w c b hc hw h
  calc
    _ = ∑ i,m i*(gain c b i)^2*W^2 := by rw [Finset.sum_mul]
    _ ≤ ∑ i,m i*(w i)^2*(gain c b i)^2 := by
      apply Finset.sum_le_sum
      intro i _
      calc
        _ = (m i*(gain c b i)^2)*W^2 := rfl
        _ ≤ (m i*(gain c b i)^2)*(w i)^2 :=
          mul_le_mul_of_nonneg_left (hmin i) (mul_nonneg (hm i) (sq_nonneg _))
        _ = _ := by ring
    _ ≤ K := hb

-- Fixed clamped and relaxed stiffness, but arbitrary static gain.
-- Positivity alone cannot exclude soft internal modes.
theorem same_stiffness_arbitrary_gain (g : ℝ) (hg : g≠0) :
    ∃ c b : ℝ,0<c ∧ b/c=g ∧ b^2/c=1 ∧
      ∀ x y : ℝ,0≤(2:ℝ)*x^2/2+c*y^2/2-b*x*y := by
  refine ⟨1/g^2,1/g,by positivity,?_,?_,?_⟩
  · field_simp; ring
  · field_simp
  · intro x y
    have he : (2:ℝ)*x^2/2+(1/g^2)*y^2/2-(1/g)*x*y =
        x^2/2+(y/g-x)^2/2 := by field_simp; ring
    rw [he]
    positivity

-- Exact clamped harmonic step response, not a globally timed law.
-- x is held fixed and the internal mode starts at rest at zero.
noncomputable def stepResponse (g w x t : ℝ) : ℝ :=
  g*x*(1-Real.cos (w*t))

theorem cosine_step_bound (z : ℝ) : (1-Real.cos z)^2≤z^2 := by
  have hs := Real.abs_sin_le_abs (x:=z/2)
  have hb := Real.abs_sin_le_one (z/2)
  have he := Real.sin_sq_eq_half_sub (z/2)
  rw [show 2*(z/2)=z by ring] at he
  have h1 : (Real.sin (z/2))^2≤|Real.sin (z/2)| := by
    rw [← sq_abs]
    nlinarith [mul_nonneg (abs_nonneg (Real.sin (z/2))) (sub_nonneg.mpr hb)]
  have h2 : 0 ≤ 1-Real.cos z := sub_nonneg.mpr (Real.cos_le_one z)
  rw [abs_div,abs_of_pos (by norm_num : (0:ℝ) < 2)] at hs
  have h3 : 1-Real.cos z≤|z| := by linarith
  calc
    _ ≤ |z|^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr h3) (add_nonneg h2 (abs_nonneg z))]
    _ = _ := sq_abs z

theorem step_bound (K m w g x t : ℝ) (hm : 0 < m)
    (h : m*w^2*g^2 ≤ K) :
    (stepResponse g w x t)^2≤(K/m)*x^2*t^2 := by
  have hb := cosine_step_bound (w*t)
  have hg := mul_le_mul_of_nonneg_left hb (sq_nonneg (g*x))
  have hk := (le_div_iff₀ hm).mpr (show w^2*g^2*m ≤ K by linarith only [h,show w^2*g^2*m=m*w^2*g^2 by ring])
  calc
    _ = (g*x)^2*(1-Real.cos (w*t))^2 := by unfold stepResponse; ring
    _ ≤ (g*x)^2*(w*t)^2 := hg
    _ = (w^2*g^2)*(x^2*t^2) := by ring
    _ ≤ (K/m)*(x^2*t^2) := mul_le_mul_of_nonneg_right hk (mul_nonneg (sq_nonneg _) (sq_nonneg _))
    _ = _ := by ring

end GainCapacity
end GTRCM
