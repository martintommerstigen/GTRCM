import GTRCM.DissipationScale
namespace GTRCM
namespace InertialBudget
open BigOperators Filter

-- x = inverse squared internal frequency, p = nonnegative weight.
-- These are coordinates in the represented positive harmonic regime.
noncomputable def massTerm (s x : ℝ) : ℝ := x/(1+s*x)

theorem term_nonneg (s x : ℝ) (hs : 0≤s) (hx : 0≤x) :
    0≤ massTerm s x := div_nonneg hx (by positivity)

theorem term_le_static (s x : ℝ) (hs : 0≤s) (hx : 0≤x) :
    massTerm s x≤x := by
  unfold massTerm
  apply (div_le_iff₀ (by positivity : 0<1+s*x)).mpr
  nlinarith [mul_nonneg hs (sq_nonneg x)]

theorem term_monotone_scale (s t x : ℝ) (hs : 0≤s) (hst : s≤t) (hx : 0≤x) :
    massTerm t x≤ massTerm s x := by
  unfold massTerm
  apply div_le_div_of_nonneg_left hx (by positivity)
  nlinarith [mul_nonneg (sub_nonneg.mpr hst) hx]

theorem term_tangent_gap (s x a : ℝ) (hs : 0≤s) (hx : 0≤x) (ha : 0≤a) :
    massTerm s a+(x-a)/(1+s*a)^2-massTerm s x =
      s*(x-a)^2/((1+s*a)^2*(1+s*x)) := by
  unfold massTerm
  have h1 : 1+s*a≠0 := ne_of_gt (by positivity)
  have h2 : 1+s*x≠0 := ne_of_gt (by positivity)
  field_simp
  ring

theorem weighted_tangent_gap {I : Type*} [Fintype I]
    (p x : I → ℝ) (s a : ℝ)
    (hs : 0≤s) (hx : ∀ i,0≤x i) (ha : 0≤a)
    (hp : ∑ i,p i=1) (hm : ∑ i,p i*x i=a) :
    massTerm s a-(∑ i,p i*massTerm s (x i)) =
      ∑ i,p i*(s*(x i-a)^2/((1+s*a)^2*(1+s*x i))) := by
  have he : (∑ i,p i*(massTerm s a+(x i-a)/(1+s*a)^2-massTerm s (x i))) =
      ∑ i,p i*(s*(x i-a)^2/((1+s*a)^2*(1+s*x i))) := by
    apply Finset.sum_congr rfl
    intro i _
    rw [term_tangent_gap s (x i) a hs (hx i) ha]
  have h : (∑ i,p i*(massTerm s a+(x i-a)/(1+s*a)^2-massTerm s (x i))) =
      massTerm s a-(∑ i,p i*massTerm s (x i)) := by
    have h1 : (∑ i,p i*(massTerm s a+(x i-a)/(1+s*a)^2-massTerm s (x i))) =
      ∑ i,(p i*massTerm s a+(p i*x i-a*p i)/(1+s*a)^2-p i*massTerm s (x i)) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    rw [h1,Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.sum_mul,← Finset.sum_div,
      Finset.sum_sub_distrib,← Finset.mul_sum,hp,hm]
    ring
  rw [← h,he]

theorem sharp_mass_envelope {I : Type*} [Fintype I]
    (p x : I → ℝ) (s a : ℝ)
    (hs : 0≤s) (hx : ∀ i,0≤x i) (ha : 0≤a)
    (hp : ∀ i,0≤p i) (hn : ∑ i,p i=1) (hm : ∑ i,p i*x i=a) :
    (∑ i,p i*massTerm s (x i))≤ massTerm s a := by
  apply sub_nonneg.mp
  rw [weighted_tangent_gap p x s a hs hx ha hn hm]
  exact Finset.sum_nonneg (fun i _ => mul_nonneg (hp i)
    (div_nonneg (mul_nonneg hs (sq_nonneg _))
      (mul_nonneg (sq_nonneg _) (by linarith [mul_nonneg hs (hx i)]))))

theorem strict_mass_envelope {I : Type*} [Fintype I]
    (p x : I → ℝ) (s a : ℝ)
    (hs : 0<s) (hx : ∀ i,0≤x i) (ha : 0≤a)
    (hp : ∀ i,0≤p i) (hn : ∑ i,p i=1) (hm : ∑ i,p i*x i=a)
    (j : I) (hj : 0<p j) (hja : x j≠a) :
    (∑ i,p i*massTerm s (x i))< massTerm s a := by
  apply sub_pos.mp
  rw [weighted_tangent_gap p x s a hs.le hx ha hn hm]
  have hpos : 0<p j*(s*(x j-a)^2/((1+s*a)^2*(1+s*x j))) :=
    mul_pos hj (div_pos (mul_pos hs (sq_pos_of_ne_zero (sub_ne_zero.mpr hja))) (mul_pos (sq_pos_of_pos (by linarith [mul_nonneg hs.le ha]))
      (by linarith [mul_nonneg hs.le (hx j)])))
  have hn' (i : I) : 0 ≤ p i*(s*(x i-a)^2/((1+s*a)^2*(1+s*x i))) :=
    mul_nonneg (hp i) (div_nonneg (mul_nonneg hs.le (sq_nonneg _))
      (mul_nonneg (sq_nonneg _) (by linarith [mul_nonneg hs.le (hx i)])))
  exact hpos.trans_le (Finset.single_le_sum (fun i _ => hn' i) (Finset.mem_univ j))

noncomputable def drag {I : Type*} [Fintype I] (p x : I → ℝ) (z : ℝ) : ℝ :=
    z*(∑ i,p i*massTerm (z^2) (x i))

theorem drag_budget {I : Type*} [Fintype I] (p x : I → ℝ) (z : ℝ)
    (hz : 0≤z) (hp : ∀ i,0≤p i) (hx : ∀ i,0≤x i) :
    0≤drag p x z ∧ drag p x z≤z*(∑ i,p i*x i) := by
  unfold drag
  exact ⟨mul_nonneg hz (Finset.sum_nonneg (fun i _ => mul_nonneg (hp i) (term_nonneg _ _ (sq_nonneg z) (hx i)))),
    mul_le_mul_of_nonneg_left (Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (term_le_static _ _ (sq_nonneg z) (hx i)) (hp i))) hz⟩

theorem drag_original_term (a w z : ℝ) (hw : w≠0) :
    z*(a*massTerm (z^2) (1/w^2))=a*DissipationScale.lorentz z w := by
  unfold massTerm DissipationScale.lorentz
  have h : z^2+w^2≠0 := ne_of_gt (add_pos_of_nonneg_of_pos (sq_nonneg z) (sq_pos_of_ne_zero hw))
  field_simp
  ring

-- A fixed budget across an arbitrary sequence of represented baths
-- (even with varying dimension) rules out nonzero limiting drag.
theorem uniform_budget_limit (z R W : ℕ → ℝ) (C : ℝ)
    (hz : ∀ n,0≤z n) (hR : ∀ n,0≤R n)
    (hB : ∀ n,R n≤z n*W n) (hW : ∀ n,W n≤C)
    (h : Tendsto z atTop (nhds 0)) : Tendsto R atTop (nhds 0) := by
  have he : Tendsto (fun n => z n*C) atTop (nhds 0) := by
    simpa using h.mul_const C
  exact squeeze_zero hR (fun n => (hB n).trans (mul_le_mul_of_nonneg_left (hW n) (hz n))) he

-- Invert the sharp envelope at a calibrated positive probe scale.
theorem necessary_mass (z S W R : ℝ)
    (hz : 0<z) (hS : 0<S) (hW : 0≤W)
    (h : R≤z*S*W/(S+z^2*W)) (hr : 0<S-z*R) :
    R*S/(z*(S-z*R))≤W := by
  have he := (le_div_iff₀ (by positivity : 0<S+z^2*W)).mp h
  apply (div_le_iff₀ (mul_pos hz hr)).mpr
  nlinarith only [he]

#print axioms weighted_tangent_gap
#print axioms strict_mass_envelope
#print axioms drag_budget
#print axioms uniform_budget_limit
#print axioms necessary_mass
-- General total weight S and inertial budget W, no chosen
-- uniform spectral grid. The envelope is attained by one mode.
theorem total_envelope {I : Type*} [Fintype I] (p x : I → ℝ)
    (z S W : ℝ) (hz : 0≤z) (hS : 0<S) (hW : 0≤W)
    (hp : ∀ i,0≤p i) (hx : ∀ i,0≤x i)
    (hS' : ∑ i,p i=S) (hW' : ∑ i,p i*x i=W) :
    drag p x z ≤ z*S*W/(S+z^2*W) := by
  have hs0 : S≠0 := ne_of_gt hS
  have hn : (∑ i,p i/S)=1 := by rw [← Finset.sum_div,hS',div_self hs0]
  have hm : (∑ i,(p i/S)*x i)=W/S := by
    rw [← hW',Finset.sum_div]
    apply Finset.sum_congr rfl
    intro i _
    ring
  have he := sharp_mass_envelope (fun i => p i/S) x (z^2) (W/S) (sq_nonneg z) hx
    (div_nonneg hW hS.le) (fun i => div_nonneg (hp i) hS.le) hn hm
  have h1 := mul_le_mul_of_nonneg_left he (mul_nonneg hz hS.le)
  have hl : z*S*(∑ i,p i/S*massTerm (z^2) (x i))=drag p x z := by
    unfold drag
    rw [Finset.mul_sum,Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    field_simp
    ring
  have hr : z*S*massTerm (z^2) (W/S)=z*S*W/(S+z^2*W) := by
    unfold massTerm
    have hd : S+z^2*W≠0 := ne_of_gt (by positivity)
    have hd' : 1+z^2*(W/S)≠0 := ne_of_gt (by positivity)
    field_simp
  rwa [hl,hr] at h1

theorem envelope_attained (z S W : ℝ) (hS : 0<S) (hW : 0≤W) :
    drag (fun _ : Unit => S) (fun _ => W/S) z =
      z*S*W/(S+z^2*W) := by
  unfold drag massTerm
  simp
  have hs : S≠0 := ne_of_gt hS
  have hd : S+z^2*W≠0 := ne_of_gt (by positivity)
  have hd' : 1+z^2*(W/S)≠0 := ne_of_gt (by positivity)
  field_simp
  ring

theorem response_cost {I : Type*} [Fintype I] (p x : I → ℝ)
    (z S W R : ℝ) (hz : 0<z) (hS : 0<S) (hW : 0≤W)
    (hp : ∀ i,0≤p i) (hx : ∀ i,0≤x i)
    (hS' : ∑ i,p i=S) (hW' : ∑ i,p i*x i=W)
    (hR : R≤drag p x z) :
    R ≤ z*W ∧ R*S/(z*(S-z*R))≤W := by
  have hb := total_envelope p x z S W hz.le hS hW hp hx hS' hW'
  have h := hR.trans hb
  have he := (le_div_iff₀ (by positivity : 0<S+z^2*W)).mp h
  have hpos : 0<S-z*R := by
    by_contra hn
    have hzR : S≤z*R := by linarith
    have hRpos : 0<R := by
      by_contra hh
      have hh' := mul_nonpos_of_nonneg_of_nonpos hz.le (le_of_not_gt hh)
      linarith
    have hh := mul_le_mul_of_nonneg_right hzR (z*W) (mul_nonneg hz.le hW)
    nlinarith [mul_pos hRpos hS]
  have hbound : drag p x z ≤ z*W := by
    simpa only [hW'] using (drag_budget p x z hz.le hp hx).2
  exact ⟨hR.trans hbound,
    necessary_mass z S W R hz hS hW h hpos⟩

#print axioms total_envelope
#print axioms envelope_attained
#print axioms response_cost

end InertialBudget
end GTRCM
