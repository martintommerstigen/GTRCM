import GTRCM.StochasticScale
namespace GTRCM
namespace MutualCalibration
open BigOperators

-- A represented reciprocal mechanical network, not pre-individuated ontology.
noncomputable def accel {I : Type*} [Fintype I]
    (m : I → ℝ) (k : I → I → ℝ) (x : I → ℝ) (i : I) : ℝ :=
  (∑ j,k i j*(x j-x i))/m i

noncomputable def response {I : Type*} (m : I → ℝ) (k : I → I → ℝ)
    (i j : I) : ℝ := k i j/m i

theorem reciprocal_balance {I : Type*} (m : I → ℝ) (k : I → I → ℝ)
    (i j : I) (hi : m i ≠ 0) (hj : m j ≠ 0) (hk : k i j=k j i) :
    m i*response m k i j=m j*response m k j i := by
  unfold response
  field_simp
  exact hk

theorem pair_mass_ratio {I : Type*} (m : I → ℝ) (k : I → I → ℝ)
    (i j : I) (_hi : m i ≠ 0) (hj : m j ≠ 0) (hk : k i j=k j i)
    (h : k i j ≠ 0) :
    response m k j i/response m k i j=m i/m j := by
  unfold response
  rw [← hk]
  field_simp
  ring

theorem relative_impulse (m n f : ℝ) (hm : m ≠ 0) (hn : n ≠ 0) :
    m*(f/m)+n*(-f/n)=0 := by
  field_simp
  ring

theorem scale_response {I : Type*} (m : I → ℝ) (k : I → I → ℝ)
    (c : ℝ) (hc : c ≠ 0) (i j : I) :
    response (fun i => c*m i) (fun i j => c*k i j) i j=response m k i j := by
  unfold response
  exact mul_div_mul_left _ _ hc

theorem scale_accel {I : Type*} [Fintype I] (m : I → ℝ) (k : I → I → ℝ)
    (c : ℝ) (hc : c ≠ 0) (x : I → ℝ) (i : I) :
    accel (fun i => c*m i) (fun i j => c*k i j) x i=accel m k x i := by
  unfold accel
  simp_rw [mul_assoc,← Finset.mul_sum]
  exact mul_div_mul_left _ _ hc

theorem common_response_edge {I : Type*} (m n : I → ℝ) (A : I → I → ℝ)
    (hm : ∀ i, 0 < m i) (_hn : ∀ i, 0 < n i)
    (h1 : ∀ i j,m i*A i j=m j*A j i)
    (h2 : ∀ i j,n i*A i j=n j*A j i)
    (i j : I) (hij : A i j ≠ 0) :
    n i/m i=n j/m j := by
  have hh : (n i*m j-n j*m i)*A i j=0 := by
    calc
      _ = m j*(n i*A i j)-n j*(m i*A i j) := by ring
      _ = _ := by rw [h2 i j,h1 i j]; ring
  have hz := (mul_eq_zero.mp hh).resolve_right hij
  apply (div_eq_div_iff (ne_of_gt (hm i)) (ne_of_gt (hm j))).mpr
  linarith

theorem common_response_path {I : Type*} (m n : I → ℝ) (A : I → I → ℝ)
    (hm : ∀ i, 0 < m i) (hn : ∀ i, 0 < n i)
    (h1 : ∀ i j,m i*A i j=m j*A j i)
    (h2 : ∀ i j,n i*A i j=n j*A j i)
    (x : ℕ → I) (N : ℕ) (hx : ∀ t<N,A (x t) (x (t+1)) ≠ 0) :
    n (x N)/m (x N)=n (x 0)/m (x 0) := by
  induction N with
  | zero => rfl
  | succ N ih =>
    exact (common_response_edge m n A hm hn h1 h2 (x N) (x (N+1))
      (hx N (Nat.lt_succ_self N))).symm.trans
      (ih (fun t ht => hx t (Nat.lt_trans ht (Nat.lt_succ_self N))))

theorem triangle_consistency {I : Type*} (m : I → ℝ) (A : I → I → ℝ)
    (hm : ∀ i,m i ≠ 0) (h : ∀ i j,m i*A i j=m j*A j i) (i j l : I) :
    A i j*A j l*A l i=A j i*A l j*A i l := by
  have he : (m i*m j*m l)*(A i j*A j l*A l i) =
      (m i*m j*m l)*(A j i*A l j*A i l) := by
    calc
      _ = (m i*A i j)*(m j*A j l)*(m l*A l i) := by ring
      _ = _ := by rw [h i j,h j l,h l i]; ring
  exact mul_left_cancel₀ (mul_ne_zero (mul_ne_zero (hm i) (hm j)) (hm l)) he

theorem joint_power (f v w : ℝ) : f*v+(-f)*w=f*(v-w) := by ring

theorem pair_energy_derivative (m n k : ℝ) (x y v w : ℝ → ℝ) (t : ℝ)
    (hm : m ≠ 0) (hn : n ≠ 0)
    (hx : HasDerivAt x (v t) t) (hy : HasDerivAt y (w t) t)
    (hv : HasDerivAt v (k*(y t-x t)/m) t)
    (hw : HasDerivAt w (k*(x t-y t)/n) t) :
    HasDerivAt (fun s => (m*(v s)^2+n*(w s)^2+k*(x s-y s)^2)/2) 0 t := by
  convert (((hv.pow 2).const_mul m).add ((hw.pow 2).const_mul n) |>.add
    (((hx.sub hy).pow 2).const_mul k)).div_const 2 using 1
  field_simp
  ring


theorem physical_response_difference {I : Type*} [Fintype I] [DecidableEq I] (m : I → ℝ)
    (k : I → I → ℝ) (x x' : I → ℝ) (i j : I) (h : ℝ)
    (hij : i ≠ j) (hx : ∀ l, x' l-x l = if l=j then h else 0) :
    accel m k x' i-accel m k x i=response m k i j*h := by
  classical
  have hi : x' i=x i := by
    have hh := hx i
    simp [hij] at hh
    linarith
  unfold accel response
  rw [hi,← sub_div,← Finset.sum_sub_distrib]
  have he : (∑ l,(k i l*(x' l-x i)-k i l*(x l-x i)))=k i j*h := by
    calc
      _ = ∑ l,k i l*(x' l-x l) := by
        apply Finset.sum_congr rfl
        intro l _
        ring
      _ = _ := by simp_rw [hx,mul_ite,mul_zero]; simp
  rw [he]
  ring

theorem physical_pair_scale_energy (m n k x y v w c : ℝ) :
    (c*m*v^2+c*n*w^2+c*k*(x-y)^2)/2=c*((m*v^2+n*w^2+k*(x-y)^2)/2) := by ring


theorem pair_momentum_derivative (m n k : ℝ) (x y v w : ℝ → ℝ) (t : ℝ)
    (hm : m ≠ 0) (hn : n ≠ 0)
    (hv : HasDerivAt v (k*(y t-x t)/m) t)
    (hw : HasDerivAt w (k*(x t-y t)/n) t) :
    HasDerivAt (fun s => m*v s+n*w s) 0 t := by
  convert (hv.const_mul m).add (hw.const_mul n) using 1
  field_simp
  ring

theorem pair_momentum_const (m n k : ℝ) (x y v w : ℝ → ℝ)
    (hm : m ≠ 0) (hn : n ≠ 0)
    (hv : ∀ t,HasDerivAt v (k*(y t-x t)/m) t)
    (hw : ∀ t,HasDerivAt w (k*(x t-y t)/n) t) (s t : ℝ) :
    m*v s+n*w s=m*v t+n*w t := by
  have h (a : ℝ) := pair_momentum_derivative m n k x y v w a hm hn (hv a) (hw a)
  exact is_const_of_deriv_eq_zero (fun a => (h a).differentiableAt) (fun a => (h a).deriv) s t

theorem paired_change_ratio (m n v0 v1 w0 w1 : ℝ)
    (_hm : m ≠ 0) (hv : v1-v0 ≠ 0)
    (h : m*v0+n*w0=m*v1+n*w1) (hn : n ≠ 0) :
    -(w1-w0)/(v1-v0)=m/n := by
  apply (div_eq_div_iff hv hn).mpr
  linarith only [h,show -(w1-w0)*n=n*w0-n*w1 by ring,show m*(v1-v0)=m*v1-m*v0 by ring]

#print axioms reciprocal_balance
#print axioms pair_mass_ratio
#print axioms relative_impulse
#print axioms scale_response
#print axioms scale_accel
#print axioms common_response_edge
#print axioms common_response_path
#print axioms triangle_consistency
#print axioms joint_power
#print axioms pair_energy_derivative
#print axioms physical_response_difference
#print axioms physical_pair_scale_energy
#print axioms pair_momentum_derivative
#print axioms pair_momentum_const
#print axioms paired_change_ratio

end MutualCalibration
end GTRCM

