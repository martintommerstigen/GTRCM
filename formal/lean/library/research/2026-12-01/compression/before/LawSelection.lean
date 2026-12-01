import GTRCM.Partness

open BigOperators
namespace GTRCM
namespace LawSelection

-- R40: pointwise coefficients acting on a represented first/second jet.
-- No topology, stochastic process, or existence theorem is smuggled in.
noncomputable def jetAction {I : Type*} [Fintype I]
    (b : I → ℝ) (a : I → I → ℝ) (g : I → ℝ) (H : I → I → ℝ) : ℝ :=
  (∑ i, b i * g i) + (∑ i, ∑ j, a i j * H i j) / 2

def coordJet {I : Type*} [DecidableEq I] (i : I) : I → ℝ :=
  fun j => if j = i then 1 else 0

def pairGrad {I : Type*} [DecidableEq I] (x : I → ℝ) (i j : I) : I → ℝ :=
  fun k => coordJet i k * x j + coordJet j k * x i

def pairHess {I : Type*} [DecidableEq I] (i j : I) : I → I → ℝ :=
  fun k l => coordJet i k * coordJet j l + coordJet j k * coordJet i l

theorem coord_read {I : Type*} [Fintype I] [DecidableEq I]
    (b : I → ℝ) (a : I → I → ℝ) (i : I) :
    jetAction b a (coordJet i) (fun _ _ => 0) = b i := by
  simp [jetAction, coordJet, mul_ite]

theorem pair_read {I : Type*} [Fintype I] [DecidableEq I]
    (b : I → ℝ) (a : I → I → ℝ) (x : I → ℝ) (i j : I) :
    jetAction b a (pairGrad x i j) (pairHess i j) =
    b i * x j + b j * x i + (a i j + a j i)/2 := by
  simp [jetAction, pairGrad, pairHess, coordJet, mul_add, mul_ite,
    Finset.sum_add_distrib, ite_mul, mul_assoc]

theorem covariance_read {I : Type*} [Fintype I] [DecidableEq I]
    (b : I → ℝ) (a : I → I → ℝ) (x : I → ℝ)
    (hs : ∀ i j, a i j = a j i) (i j : I) :
    jetAction b a (pairGrad x i j) (pairHess i j) -
    x i * jetAction b a (coordJet j) (fun _ _ => 0) -
    x j * jetAction b a (coordJet i) (fun _ _ => 0) = a i j := by
  rw [pair_read, coord_read, coord_read, hs j i]
  ring

theorem second_order_identified {I : Type*} [Fintype I] [DecidableEq I]
    (b c : I → ℝ) (a d : I → I → ℝ) (x : I → ℝ)
    (ha : ∀ i j, a i j = a j i) (hd : ∀ i j, d i j = d j i)
    (h1 : ∀ i, jetAction b a (coordJet i) (fun _ _ => 0) =
      jetAction c d (coordJet i) (fun _ _ => 0))
    (h2 : ∀ i j, jetAction b a (pairGrad x i j) (pairHess i j) =
      jetAction c d (pairGrad x i j) (pairHess i j)) :
    b = c ∧ a = d := by
  constructor
  · funext i
    simpa only [coord_read] using h1 i
  · funext i j
    have h := covariance_read b a x ha i j
    rw [h2 i j,h1 i,h1 j,covariance_read c d x hd i j] at h
    exact h.symm

-- R69: exact loss of directional Fisher information in a single block.
-- u denotes the local score dp/p, m any comparison score.
theorem weighted_variance_identity {I : Type*} [Fintype I]
    (p u : I → ℝ) (m : ℝ) :
    (∑ i, p i * (u i - m)^2) =
    (∑ i, p i * (u i)^2) - 2*m*(∑ i, p i*u i) + m^2*(∑ i, p i) := by
  calc
    _ = ∑ i, (p i * (u i)^2 - 2*m*(p i*u i) + m^2*p i) := by
      apply Finset.sum_congr rfl
      intro i hi
      ring
    _ = _ := by rw [Finset.sum_add_distrib, Finset.sum_sub_distrib,
        ← Finset.mul_sum, ← Finset.mul_sum]

theorem fisher_block_loss {I : Type*} [Fintype I]
    (p u : I → ℝ) (m : ℝ)
    (hm : ∑ i, p i*u i = m*(∑ i, p i)) :
    (∑ i, p i*(u i)^2) - m^2*(∑ i, p i) =
    ∑ i, p i*(u i-m)^2 := by
  rw [weighted_variance_identity,hm]
  ring

theorem fisher_block_monotone {I : Type*} [Fintype I]
    (p u : I → ℝ) (m : ℝ) (hp : ∀ i, 0 ≤ p i)
    (hm : ∑ i, p i*u i = m*(∑ i, p i)) :
    m^2*(∑ i, p i) ≤ ∑ i, p i*(u i)^2 := by
  have h := fisher_block_loss p u m hm
  have hn : 0 ≤ ∑ i, p i*(u i-m)^2 :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (hp i) (sq_nonneg _))
  linarith

theorem fisher_block_equality {I : Type*} [Fintype I]
    (p u : I → ℝ) (m : ℝ) (hp : ∀ i, 0 < p i)
    (hm : ∑ i, p i*u i = m*(∑ i, p i)) :
    m^2*(∑ i, p i) = (∑ i, p i*(u i)^2) ↔ ∀ i, u i = m := by
  have h := fisher_block_loss p u m hm
  constructor
  · intro he
    have hz : ∑ i, p i*(u i-m)^2 = 0 := by linarith
    have hall := (Finset.sum_eq_zero_iff_of_nonneg
      (s := (Finset.univ : Finset I))
      (fun i _ => mul_nonneg (le_of_lt (hp i)) (sq_nonneg (u i-m)))).mp hz
    intro i
    have hi := hall i (Finset.mem_univ i)
    have hz2 := (mul_eq_zero.mp hi).resolve_left (ne_of_gt (hp i))
    nlinarith
  · intro he
    have hz : ∑ i, p i*(u i-m)^2 = 0 := by simp [he]
    linarith

-- R65: no uniform label selector coherent with the 3-to-2 collapse.
theorem uniform_refinement_impossible (a b c d e : ℝ)
    (h1 : a=b) (h2 : b=c) (h3 : a+b+c=1)
    (h4 : d=e) (h5 : d+e=1) :
    ¬ (a+b=d ∧ c=e) := by
  intro h
  linarith [h.1,h.2]

-- R70: the failed ternary counterexample is an identity, not evidence
-- of two inequivalent directions.
theorem ternary_cubic_identity (a b c : ℝ) (h : a+b+c=0) :
    a^3 = ((a^2+b^2+c^2)/2)*a + (a^3+b^3+c^3)/3 := by
  have hc : c = -a-b := by linarith
  rw [hc]
  ring

theorem four_outcome_noncollinear :
    ¬ ∃ k : ℝ, (-47/50000 : ℝ) = k*(-1/25) ∧
      (27/100000 : ℝ) = k*0 := by
  rintro ⟨k,_,h⟩
  norm_num at h

#print axioms coord_read
#print axioms pair_read
#print axioms covariance_read
#print axioms second_order_identified
#print axioms weighted_variance_identity
#print axioms fisher_block_loss
#print axioms fisher_block_monotone
#print axioms fisher_block_equality
#print axioms uniform_refinement_impossible
#print axioms ternary_cubic_identity
#print axioms four_outcome_noncollinear
-- Common stochastic kernel: exact weighted score-variance decomposition.
-- Inputs p are weights, u is a directional score, m the conditional mean.
-- No physical clock, metric of space, or JA law is inferred.
theorem fisher_kernel_loss {I J : Type*} [Fintype I] [Fintype J]
    (p u : I → ℝ) (K : I → J → ℝ) (m : J → ℝ)
    (hr : ∀ i, ∑ j, K i j = 1)
    (hm : ∀ j, ∑ i, (p i * K i j)*u i =
      m j*(∑ i, p i*K i j)) :
    (∑ i, p i*(u i)^2) -
      (∑ j, (m j)^2*(∑ i,p i*K i j)) =
      ∑ j, ∑ i, p i*K i j*(u i-m j)^2 := by
  have h := fun j => fisher_block_loss (fun i => p i*K i j) u (m j) (hm j)
  have hs : (∑ j, ∑ i, p i*K i j*(u i)^2) = ∑ i,p i*(u i)^2 := by
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i hi
    calc
      _ = ∑ j, (p i*(u i)^2)*K i j := by
        apply Finset.sum_congr rfl
        intro j hj
        ring
      _ = _ := by rw [← Finset.mul_sum,hr i,mul_one]
  rw [← hs, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun j _ => h j)

theorem fisher_kernel_monotone {I J : Type*} [Fintype I] [Fintype J]
    (p u : I → ℝ) (K : I → J → ℝ) (m : J → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hk : ∀ i j, 0 ≤ K i j)
    (hr : ∀ i, ∑ j, K i j = 1)
    (hm : ∀ j, ∑ i, (p i * K i j)*u i =
      m j*(∑ i,p i*K i j)) :
    (∑ j,(m j)^2*(∑ i,p i*K i j)) ≤ ∑ i,p i*(u i)^2 := by
  have h := fisher_kernel_loss p u K m hr hm
  have hn : 0 ≤ ∑ j, ∑ i, p i*K i j*(u i-m j)^2 :=
    Finset.sum_nonneg (fun j _ => Finset.sum_nonneg
      (fun i _ => mul_nonneg (mul_nonneg (hp i) (hk i j)) (sq_nonneg _)))
  linarith

theorem fisher_kernel_equality {I J : Type*} [Fintype I] [Fintype J]
    (p u : I → ℝ) (K : I → J → ℝ) (m : J → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hk : ∀ i j, 0 ≤ K i j)
    (hr : ∀ i, ∑ j, K i j = 1)
    (hm : ∀ j, ∑ i, (p i * K i j)*u i =
      m j*(∑ i,p i*K i j)) :
    (∑ j,(m j)^2*(∑ i,p i*K i j)) = (∑ i,p i*(u i)^2) ↔
    ∀ i j, 0 < p i*K i j → u i = m j := by
  have h := fisher_kernel_loss p u K m hr hm
  have hn : ∀ (j : J), 0 ≤ ∑ i, p i*K i j*(u i-m j)^2 := fun j =>
    Finset.sum_nonneg (fun i _ => mul_nonneg (mul_nonneg (hp i) (hk i j)) (sq_nonneg _))
  constructor
  · intro he
    have hz : ∑ j, ∑ i, p i*K i j*(u i-m j)^2 = 0 := by linarith
    have houter := (Finset.sum_eq_zero_iff_of_nonneg
      (s := (Finset.univ : Finset J)) (fun j _ => hn j)).mp hz
    intro i j hij
    have hj := houter j (Finset.mem_univ j)
    have hinner := (Finset.sum_eq_zero_iff_of_nonneg
      (s := (Finset.univ : Finset I))
      (fun i _ => mul_nonneg (mul_nonneg (hp i) (hk i j)) (sq_nonneg (u i-m j)))).mp hj
    have hi := hinner i (Finset.mem_univ i)
    have heq := (mul_eq_zero.mp hi).resolve_left (ne_of_gt hij)
    nlinarith
  · intro he
    have hz : ∑ j, ∑ i, p i*K i j*(u i-m j)^2 = 0 := by
      apply Finset.sum_eq_zero
      intro j hj
      apply Finset.sum_eq_zero
      intro i hi
      by_cases hij : 0 < p i*K i j
      · rw [he i j hij,sub_self,zero_pow (by decide : 2 ≠ 0),mul_zero]
      · have h0 : p i*K i j = 0 := le_antisymm (le_of_not_gt hij) (mul_nonneg (hp i) (hk i j))
        rw [h0,zero_mul]
    linarith

-- R41 fingerprint: only a fully resolved event contributes to the
-- selected full-support even-degree monomial at the origin.
theorem symmetric_fingerprint_scaling (h δ s : ℝ) (k : ℕ) (hh : h ≠ 0) :
    ((1+δ*s)/(2*h^2))* (2*h^(k+2)) -
      ((1-δ*s)/(2*h^2))* (2*h^(k+2)) = 2*δ*s*h^k := by
  rw [pow_add]
  field_simp
  ring

theorem fingerprint_halving (h δ s : ℝ) (k : ℕ) :
    2*δ*s*h^k = (2:ℝ)^k * (2*δ*s*(h/2)^k) := by
  rw [div_pow]
  have hn : (2:ℝ)^k ≠ 0 := pow_ne_zero _ (by norm_num)
  field_simp

#print axioms fisher_kernel_loss
#print axioms fisher_kernel_monotone
#print axioms fisher_kernel_equality
#print axioms symmetric_fingerprint_scaling
#print axioms fingerprint_halving

-- A shared affine change of a potential gradient preserves its
-- natural-gradient direction up to the multiplier, for normalized p.
noncomputable def natGrad {I : Type*} [Fintype I] (p g : I → ℝ) (i : I) : ℝ :=
  -p i * (g i - ∑ j, p j * g j)

theorem natGrad_affine {I : Type*} [Fintype I] (p g : I → ℝ)
    (a c : ℝ) (hp : ∑ i,p i = 1) (i : I) :
    natGrad p (fun j => a*g j+c) i = a*natGrad p g i := by
  have hs : (∑ j, p j*(a*g j+c)) = a*(∑ j,p j*g j)+c := by
    calc
      _ = ∑ j, (a*(p j*g j)+c*p j) := by
        apply Finset.sum_congr rfl
        intro j hj
        ring
      _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum,hp,mul_one]
  unfold natGrad
  simp only
  rw [hs]
  ring

theorem ternary_natGrad_collinear (p d : Fin 3 → ℝ)
    (hp : ∑ i,p i = 1) (hd : d 0+d 1+d 2=0) (i : Fin 3) :
    natGrad p (fun j => (d j)^3) i =
    ((d 0^2+d 1^2+d 2^2)/2)*natGrad p d i := by
  let a := (d 0^2+d 1^2+d 2^2)/2
  let c := (d 0^3+d 1^3+d 2^3)/3
  have he : (fun j => (d j)^3) = fun j => a*d j+c := by
    funext j
    fin_cases j
    · exact ternary_cubic_identity _ _ _ hd
    · dsimp [a,c]
      have hh := ternary_cubic_identity (d 1) (d 0) (d 2) (by linarith)
      linarith only [hh, show (d 1^2+d 0^2+d 2^2)/2*d 1 + (d 1^3+d 0^3+d 2^3)/3 =
        (d 0^2+d 1^2+d 2^2)/2*d 1 + (d 0^3+d 1^3+d 2^3)/3 by ring]
    · dsimp [a,c]
      have hh := ternary_cubic_identity (d 2) (d 0) (d 1) (by linarith)
      linarith only [hh, show (d 2^2+d 0^2+d 1^2)/2*d 2 + (d 2^3+d 0^3+d 1^3)/3 =
        (d 0^2+d 1^2+d 2^2)/2*d 2 + (d 0^3+d 1^3+d 2^3)/3 by ring]
  rw [he]
  exact natGrad_affine p d a c hp i

theorem fingerprint_vanishes (δ s : ℝ) (k : ℕ) (hk : k ≠ 0) :
    Filter.Tendsto (fun h : ℝ => 2*δ*s*h^k) (nhds 0) (nhds 0) := by
  have hc : Continuous (fun h : ℝ => 2*δ*s*h^k) := by fun_prop
  have ht := hc.continuousAt (x := (0:ℝ))
  simpa [ContinuousAt, zero_pow hk] using ht

#print axioms natGrad_affine
#print axioms ternary_natGrad_collinear
#print axioms fingerprint_vanishes

end LawSelection
end GTRCM
