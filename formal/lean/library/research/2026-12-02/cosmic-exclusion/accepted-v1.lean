import GTRCM.RealizedHistory
namespace GTRCM
namespace CosmicExclusion
open BigOperators

-- Positive sums of separately conserved constant-w components
-- on equally spaced log-scale-factor cuts: M_k = sum p_i r_i^k.
-- The normalization and FLRW interpretation are additional premises.
noncomputable def moment {I : Type*} [Fintype I]
    (p r : I → ℝ) (k : ℕ) : ℝ := ∑ i,p i*(r i)^k

theorem moment_zero {I : Type*} [Fintype I] (p r : I → ℝ) :
    moment p r 0 = ∑ i,p i := by simp [moment]

theorem moment_gap {I : Type*} [Fintype I] (p r : I → ℝ)
    (k : ℕ) (m : ℝ) :
    (∑ i,(p i*(r i)^k)*(r i-m)^2) =
      moment p r (k+2)-2*m*moment p r (k+1)+m^2*moment p r k := by
  unfold moment
  calc
    _ = ∑ i,(p i*(r i)^(k+2)-2*m*(p i*(r i)^(k+1))+m^2*(p i*(r i)^k)) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [pow_add,pow_succ (r i) k]
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum]

theorem moment_nonneg {I : Type*} [Fintype I] (p r : I → ℝ)
    (hp : ∀ i,0≤p i) (hr : ∀ i,0≤r i) (k : ℕ) :
    0 ≤ moment p r k :=
  Finset.sum_nonneg (fun i _ => mul_nonneg (hp i) (pow_nonneg (hr i) _))

theorem logconvex {I : Type*} [Fintype I] (p r : I → ℝ)
    (hp : ∀ i,0≤p i) (hr : ∀ i,0≤r i) (k : ℕ)
    (h : 0 < moment p r k) :
    (moment p r (k+1))^2 ≤ moment p r k*moment p r (k+2) := by
  let m := moment p r (k+1)/moment p r k
  have hg := moment_gap p r k m
  have hn : 0≤∑ i,(p i*(r i)^k)*(r i-m)^2 :=
    Finset.sum_nonneg (fun i _ => mul_nonneg
      (mul_nonneg (hp i) (pow_nonneg (hr i) _)) (sq_nonneg _))
  have hm : m*moment p r k=moment p r (k+1) :=
    div_mul_cancel₀ _ (ne_of_gt h)
  rw [hg] at hn
  have hh := mul_nonneg h.le hn
  have he : moment p r k*(moment p r (k+2)-2*m*moment p r (k+1)+m^2*moment p r k) =
      moment p r k*moment p r (k+2)-(moment p r (k+1))^2 := by
    calc
      _ = moment p r k*moment p r (k+2)-2*(m*moment p r k)*moment p r (k+1)+(m*moment p r k)^2 := by ring
      _ = _ := by rw [hm]; ring
  rw [he] at hh
  exact sub_nonneg.mp hh

-- An entire model family is excluded by three incompatible cuts.
theorem three_cut_exclusion {I : Type*} [Fintype I]
    (p r : I → ℝ) (hp : ∀ i,0≤p i) (hr : ∀ i,0≤r i)
    (k : ℕ) (A B C : ℝ) (hA : 0<A)
    (hbad : A*C<B^2) :
    ¬ (moment p r k=A ∧ moment p r (k+1)=B ∧ moment p r (k+2)=C) := by
  rintro ⟨ha,hb,hc⟩
  have h := logconvex p r hp hr k (by rw [ha]; exact hA)
  rw [ha,hb,hc] at h
  exact (not_lt_of_ge h) hbad

-- Interval-valued independent constraints, not point-estimate tests.
theorem interval_exclusion {I : Type*} [Fintype I]
    (p r : I → ℝ) (hp : ∀ i,0≤p i) (hr : ∀ i,0≤r i)
    (k : ℕ) (U V L : ℝ) (h : 0 < moment p r k)
    (ha : moment p r k≤U) (hc : moment p r (k+2)≤V)
    (hb : L ≤ moment p r (k+1)) (hl : 0≤L) :
    L^2≤U*V := by
  have hcv := logconvex p r hp hr k h
  have h0 := moment_nonneg p r hp hr (k+2)
  have h1 := mul_le_mul ha hc h0 (h.le.trans ha)
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) (add_nonneg hl (hl.trans hb))]

-- A positive extra component cannot be hidden in a sum of
-- nonnegative energy densities under a common expansion bound.
theorem extra_component_bound {I : Type*} [Fintype I]
    (p : I → ℝ) (hp : ∀ i,0≤p i) (j : I) (s : ℝ)
    (h : 1+∑ i,p i≤s^2) : p j≤s^2-1 := by
  have hj := Finset.single_le_sum (fun i _ => hp i) (Finset.mem_univ j)
  linarith

-- Radiation-normalized stiff component scales with a^-2.
theorem stiff_ratio_transport (r q x eps : ℝ)
    (hx : 0<x) (h : q*x^2=r) (hr : r≤eps) :
    q≤eps/x^2 := by
  apply (le_div_iff₀ (sq_pos_of_pos hx)).mpr
  linarith

theorem stiff_excluded_example (q : ℝ)
    (h : q*(10:ℝ)^2≤1/10) : q≤1/1000 := by nlinarith

-- A classical linear zero-source evolution cannot make a nonzero
-- contrast from exact zero. Applies to any chosen additive module.
theorem zero_preserved {V : Type*} [AddCommMonoid V]
    (F : V →+ V) (n : ℕ) : F^[n] 0=0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply',ih,map_zero]

theorem nonzero_requires_nonzero {V : Type*} [AddCommMonoid V]
    (F : V →+ V) (v : V) (n : ℕ) (h : F^[n] v≠0) : v≠0 := by
  intro hv
  exact h (hv ▸ zero_preserved F n)

-- But a source can produce contrast without a pre-existing
-- contrast in the chosen sector.
theorem forced_contrast {V : Type*} [AddCommMonoid V]
    (F : V →+ V) (s : V) (hs : s≠0) : F 0+s≠0 := by
  simpa only [map_zero,zero_add] using hs

-- Any finite composition of changing homogeneous linear laws has
-- the same zero-preservation obstruction.
def evolve {V : Type*} [AddCommMonoid V] : List (V →+ V) → V → V
  | [],v => v
  | f::fs,v => evolve fs (f v)

theorem evolve_zero {V : Type*} [AddCommMonoid V]
    (fs : List (V →+ V)) : evolve fs 0=0 := by
  induction fs with
  | nil => rfl
  | cons f fs ih => simp only [evolve,map_zero,ih]

theorem evolve_nonzero_requires_nonzero {V : Type*} [AddCommMonoid V]
    (fs : List (V →+ V)) (v : V) (h : evolve fs v≠0) : v≠0 := by
  intro hv
  exact h (hv ▸ evolve_zero fs)

-- One interval can be matched by different positive mixtures.
-- At the next interval their predictions need not match.
theorem two_cuts_not_third :
    moment (fun _ : Fin 2 => (1:ℝ)/2) (fun _ => 2) 0 =
      moment (fun _ : Fin 2 => (1:ℝ)/2) (fun i => if i=0 then 1 else 3) 0 ∧
    moment (fun _ : Fin 2 => (1:ℝ)/2) (fun _ => 2) 1 =
      moment (fun _ : Fin 2 => (1:ℝ)/2) (fun i => if i=0 then 1 else 3) 1 ∧
    moment (fun _ : Fin 2 => (1:ℝ)/2) (fun _ => 2) 2 ≠
      moment (fun _ : Fin 2 => (1:ℝ)/2) (fun i => if i=0 then 1 else 3) 2 := by
  norm_num [moment,Fin.sum_univ_two]

#print axioms moment_zero
#print axioms moment_gap
#print axioms moment_nonneg
#print axioms logconvex
#print axioms three_cut_exclusion
#print axioms interval_exclusion
#print axioms extra_component_bound
#print axioms stiff_ratio_transport
#print axioms stiff_excluded_example
#print axioms zero_preserved
#print axioms nonzero_requires_nonzero
#print axioms forced_contrast
#print axioms evolve_zero
#print axioms evolve_nonzero_requires_nonzero
#print axioms two_cuts_not_third

end CosmicExclusion
end GTRCM
