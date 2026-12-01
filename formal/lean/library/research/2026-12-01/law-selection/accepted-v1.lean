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
end LawSelection
end GTRCM
