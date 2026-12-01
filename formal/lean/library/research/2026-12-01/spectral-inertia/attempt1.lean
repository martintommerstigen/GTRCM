import GTRCM.CollectiveRate
namespace GTRCM
namespace SpectralInertia
open BigOperators

-- Spectral coordinates of a chosen positive linear Hamilton regime.
-- x is inverse squared internal frequency; p is normalized positive
-- spectral weight. s is the squared comparison frequency.
noncomputable def response (s x : ℝ) : ℝ := 1/(1-s*x)
noncomputable def variance {I : Type*} [Fintype I]
    (p x : I → ℝ) (a : ℝ) : ℝ := ∑ i,p i*(x i-a)^2

theorem response_remainder (s x a : ℝ)
    (hx : 1-s*x≠0) (ha : 1-s*a≠0) :
    response s x = response s a+s*(x-a)/(1-s*a)^2+
      s^2*(x-a)^2/((1-s*a)^2*(1-s*x)) := by
  unfold response
  field_simp
  ring

theorem weighted_variance_nonneg {I : Type*} [Fintype I]
    (p x : I → ℝ) (a : ℝ) (hp : ∀ i,0≤p i) :
    0≤variance p x a := by
  unfold variance
  exact Finset.sum_nonneg (fun i _ => mul_nonneg (hp i) (sq_nonneg _))

theorem variance_moment {I : Type*} [Fintype I]
    (p x : I → ℝ) (a : ℝ)
    (hs : ∑ i,p i=1) (hm : ∑ i,p i*x i=a) :
    variance p x a=(∑ i,p i*(x i)^2)-a^2 := by
  unfold variance
  have he : (∑ i,p i*(x i-a)^2)=
      ∑ i,(p i*(x i)^2-2*a*(p i*x i)+a^2*p i) := by
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [he,Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,
    ← Finset.mul_sum,hm,hs]
  ring

theorem exact_spectral_gap {I : Type*} [Fintype I]
    (p x : I → ℝ) (s a : ℝ)
    (hs : ∑ i,p i=1) (hm : ∑ i,p i*x i=a)
    (hx : ∀ i,1-s*x i≠0) (ha : 1-s*a≠0) :
    (∑ i,p i*response s (x i))-response s a=
      ∑ i,p i*(s^2*(x i-a)^2/((1-s*a)^2*(1-s*x i))) := by
  have he : (∑ i,p i*response s (x i))=
    ∑ i,(p i*response s a+(s/(1-s*a)^2)*(p i*x i-a*p i)+
       p i*(s^2*(x i-a)^2/((1-s*a)^2*(1-s*x i)))) := by
    apply Finset.sum_congr rfl
    intro i _
    rw [response_remainder s (x i) a (hx i) ha]
    ring
  rw [he,Finset.sum_add_distrib,Finset.sum_add_distrib,← Finset.sum_mul,
    ← Finset.mul_sum,Finset.sum_sub_distrib,← Finset.mul_sum,hm,hs]
  ring

theorem spectral_lower {I : Type*} [Fintype I]
    (p x : I → ℝ) (s a : ℝ)
    (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1) (hm : ∑ i,p i*x i=a)
    (hx : ∀ i,0<1-s*x i) (ha : 0<1-s*a) :
    response s a≤∑ i,p i*response s (x i) := by
  apply sub_nonneg.mp
  rw [exact_spectral_gap p x s a hs hm (fun i => ne_of_gt (hx i)) (ne_of_gt ha)]
  exact Finset.sum_nonneg (fun i _ => mul_nonneg (hp i)
    (div_nonneg (mul_nonneg (sq_nonneg _) (sq_nonneg _))
      (mul_nonneg (sq_nonneg _) (hx i).le)))

theorem spectral_strict {I : Type*} [Fintype I]
    (p x : I → ℝ) (s a : ℝ)
    (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1) (hm : ∑ i,p i*x i=a)
    (hx : ∀ i,0<1-s*x i) (ha : 0<1-s*a)
    (h0 : s≠0) (j : I) (hj : 0<p j) (hjx : x j≠a) :
    response s a<∑ i,p i*response s (x i) := by
  apply sub_pos.mp
  rw [exact_spectral_gap p x s a hs hm (fun i => ne_of_gt (hx i)) (ne_of_gt ha)]
  have hn : ∀ i,0≤p i*(s^2*(x i-a)^2/((1-s*a)^2*(1-s*x i))) :=
    fun i => mul_nonneg (hp i) (div_nonneg (mul_nonneg (sq_nonneg _) (sq_nonneg _))
      (mul_nonneg (sq_nonneg _) (hx i).le))
  have hpos : 0<p j*(s^2*(x j-a)^2/((1-s*a)^2*(1-s*x j))) :=
    mul_pos hj (div_pos (mul_pos (sq_pos_of_ne_zero h0) (sq_pos_of_ne_zero (sub_ne_zero.mpr hjx)))
      (mul_pos (sq_pos_of_pos ha) (hx j)))
  exact hpos.trans_le (Finset.single_le_sum (fun i _ => hn i) (Finset.mem_univ j))

-- If a positive internal response has the same total weight and
-- first moment as a single mode, it cannot lie below that mode.
theorem mass_lower {I : Type*} [Fintype I]
    (p x : I → ℝ) (s a W M0 : ℝ)
    (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1) (hm : ∑ i,p i*x i=a)
    (hx : ∀ i,0<1-s*x i) (ha : 0<1-s*a) (hW : 0≤W) :
    M0+W*response s a≤M0+W*(∑ i,p i*response s (x i)) :=
  add_le_add_left (mul_le_mul_of_nonneg_left
    (spectral_lower p x s a hp hs hm hx ha) hW) M0

#print axioms exact_spectral_gap
#print axioms spectral_strict
#print axioms mass_lower
-- Quantitative variance bound on the excess response for x>=0.
theorem variance_gap_lower {I : Type*} [Fintype I]
    (p x : I → ℝ) (s a : ℝ)
    (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1) (hm : ∑ i,p i*x i=a)
    (hx : ∀ i,0<1-s*x i) (ha : 0<1-s*a)
    (h0 : 0≤s) (hx0 : ∀ i,0≤x i) :
    (s^2/(1-s*a)^2)*variance p x a ≤
      (∑ i,p i*response s (x i))-response s a := by
  rw [exact_spectral_gap p x s a hs hm (fun i => ne_of_gt (hx i)) (ne_of_gt ha)]
  unfold variance
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  calc
    _ = p i*(s^2*(x i-a)^2/(1-s*a)^2) := by ring
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (hp i)
      apply div_le_div_of_nonneg_left (mul_nonneg (sq_nonneg _) (sq_nonneg _))
        (mul_pos (sq_pos_of_pos ha) (hx i))
      nlinarith [mul_nonneg h0 (hx0 i),
        mul_nonneg (sq_nonneg (1-s*a)) (mul_nonneg h0 (hx0 i))]

-- A measured upper spectral scale gives a matching upper bound.
theorem variance_gap_upper {I : Type*} [Fintype I]
    (p x : I → ℝ) (s a L : ℝ)
    (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1) (hm : ∑ i,p i*x i=a)
    (hx : ∀ i,0<1-s*x i) (ha : 0<1-s*a)
    (h0 : 0≤s) (hL : 0<1-s*L) (hxL : ∀ i,x i≤L) :
    (∑ i,p i*response s (x i))-response s a ≤
      (s^2/((1-s*a)^2*(1-s*L)))*variance p x a := by
  rw [exact_spectral_gap p x s a hs hm (fun i => ne_of_gt (hx i)) (ne_of_gt ha)]
  unfold variance
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  calc
    _ ≤ p i*(s^2*(x i-a)^2/((1-s*a)^2*(1-s*L))) := by
      apply mul_le_mul_of_nonneg_left _ (hp i)
      apply div_le_div_of_nonneg_left (mul_nonneg (sq_nonneg _) (sq_nonneg _))
        (mul_pos (sq_pos_of_pos ha) hL)
      exact mul_le_mul_of_nonneg_left (by nlinarith [mul_nonneg h0 (sub_nonneg.mpr (hxL i))])
        (sq_nonneg _)
    _ = _ := by ring

theorem reference_response_monotone (x s t : ℝ)
    (hx : 0≤x) (hst : s≤t) (ht : 0<1-t*x) :
    response s x≤response t x := by
  unfold response
  apply div_le_div_of_nonneg_left (by norm_num) ht
  nlinarith [mul_nonneg hx (sub_nonneg.mpr hst)]

-- Positive monotonic effective response plus a nonnegative squared
-- frequency orders the soft roots under the same calibrated pinning.
theorem soft_root_order (M N : ℝ → ℝ) (s t τ : ℝ)
    (hs : 0≤s) (ht : 0≤t) (hM : 0<M t)
    (hmono : ∀ u v, u≤v → M u≤M v)
    (hcompare : M s≤N s)
    (he : s*N s=τ) (hf : t*M t=τ) : s≤t := by
  by_contra h
  have hst : t<s := lt_of_not_ge h
  have hh : M t≤N s := (hmono t s hst.le).trans hcompare
  have h1 : t*M t<s*M t := mul_lt_mul_of_pos_right hst hM
  have h2 : s*M t≤s*N s := mul_le_mul_of_nonneg_left hh hs
  linarith

#print axioms variance_gap_lower
#print axioms variance_gap_upper
#print axioms soft_root_order

end SpectralInertia
end GTRCM
