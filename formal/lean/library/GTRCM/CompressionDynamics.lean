import GTRCM.GravityClock
open BigOperators

namespace GTRCM
namespace Compression

-- The observation of every finite experiment is a single behavioural read.
def behaviour {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (x : X) : List A → Y := fun w => obs (performWord act w x)

theorem behaviour_eq_iff {X A Y : Type*} (obs : X → Y) (act : A → X → X)
    (x y : X) : behaviour obs act x = behaviour obs act y ↔ allDepth obs act x y := by
  constructor
  · intro h n
    apply (depth_word_iff obs act n x y).mpr
    intro w hw
    exact congrFun h w
  · intro h
    funext w
    exact (depth_word_iff obs act w.length x y).mp (h w.length) w le_rfl

-- Any exact autonomous represented model with the same reads refines the
-- operational quotient; only physically attained model states are needed.
theorem autonomous_model_minimal {X A Y M : Type*}
    (obs : X → Y) (act : A → X → X) (model : X → M)
    (read : M → Y) (step : A → M → M)
    (ho : ∀ x, read (model x) = obs x)
    (ha : ∀ a x, model (act a x) = step a (model x)) :
    ∃! f : Set.range model → Quotient (operationalSetoid obs act),
      ∀ x, f ⟨model x,⟨x,rfl⟩⟩ =
        Quotient.mk (operationalSetoid obs act) x := by
  apply (range_factor_unique model (Quotient.mk (operationalSetoid obs act))).mp
  intro x y h
  apply Quotient.sound
  exact allDepth_maximal obs act (fun x y => model x = model y)
    (fun x y he => by rw [← ho x,← ho y,he])
    (fun x y he a => by
      change model (act a x) = model (act a y)
      rw [ha a x,ha a y,he]) x y h

-- A common rate scale cannot be inferred from the normalized menu.
-- Vega 28 Oct: converse as well as invariance, at one chosen preparation.
theorem rate_scale_iff {I : Type*} [Fintype I]
    (p q : I → ℝ) (hp : 0 < ∑ i,p i) (hq : 0 < ∑ i,q i) :
    (∀ i, p i / (∑ j,p j) = q i / (∑ j,q j)) ↔
    ∃ c : ℝ, 0 < c ∧ ∀ i, q i = c*p i := by
  constructor
  · intro h
    refine ⟨(∑ j,q j)/(∑ j,p j), div_pos hq hp,?_⟩
    intro i
    have he := (div_eq_div_iff hp.ne' hq.ne').mp (h i)
    rw [div_mul_eq_mul_div]
    exact (eq_div_iff hp.ne').mpr (by linarith only [he, mul_comm (p i) (∑ j,q j),mul_comm (q i) (∑ j,p j)])
  · rintro ⟨c,hc,h⟩ i
    have hs : (∑ j,q j) = c*(∑ j,p j) := by rw [Finset.mul_sum]; exact Finset.sum_congr rfl (fun j _ => h j)
    rw [h i,hs]
    exact (GravityClock.ratio_reparam (∑ j,p j) (p i) c hc.ne').symm

#print axioms behaviour_eq_iff
#print axioms autonomous_model_minimal
#print axioms rate_scale_iff
-- Arbitrarily heterogeneous periodic projections share a return on any
-- finite chosen window. No common rate or periodic full state assumed.
theorem return_multiple {X : Type*} (F : X → X) (x : X) (m n : ℕ)
    (h : F^[m] x = x) : F^[m*n] x = x := by
  rw [Function.iterate_mul]
  induction n with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply',ih,h]

theorem finite_window_common_return {X J : Type*} {Y : J → Type*}
    (F : X → X) (G : ∀ j, Y j → Y j) (p : ∀ j, X → Y j)
    (h : ∀ j, Function.Semiconj (p j) F (G j))
    (x : X) (S : Finset J)
    (hl : ∀ j ∈ S, ∃ m : ℕ, 0 < m ∧ (G j)^[m] (p j x) = p j x) :
    ∃ n : ℕ, 0 < n ∧ ∀ j ∈ S, p j (F^[n] x) = p j x := by
  classical
  let m : J → ℕ := fun j => if hj : j ∈ S then Classical.choose (hl j hj) else 1
  have hm : ∀ j ∈ S, 0 < m j ∧ (G j)^[m j] (p j x) = p j x := by
    intro j hj
    simpa only [m,dif_pos hj] using Classical.choose_spec (hl j hj)
  let n := ∏ j ∈ S,m j
  refine ⟨n,Finset.prod_pos (fun j hj => (hm j hj).1),?_⟩
  intro j hj
  obtain ⟨k,hk⟩ := Finset.dvd_prod_of_mem m hj
  rw [(h j).iterate_right n x]
  have he : n = m j*k := hk
  rw [he]
  exact return_multiple (G j) (p j x) (m j) k (hm j hj).2

-- The earlier specific ring-product result now follows from the common
-- return theorem, not a separate argument about casts and divisibility.
theorem historical_window_corollary {J : Type*} (m : J → ℕ)
    (S : Finset J) (positive : ∀ j ∈ S, 0 < m j)
    (x : Bool × ((j : J) → ZMod (m j))) :
    ∃ t : ℕ, 0 < t ∧ ∀ j ∈ S,
      Historical.project m j ((Historical.jointStep m)^[t] x) =
      Historical.project m j x := by
  apply finite_window_common_return (Historical.jointStep m)
    (fun j => Historical.localStep (m j)) (Historical.project m)
    (Historical.joint_projects m) x S
  intro j hj
  exact ⟨m j+m j,by have hp := positive j hj; omega,
    Historical.local_returns (m j) (Historical.project m j x)⟩

-- The discrete stencil loss is the two-point weighted variance.
theorem stencil_from_variance {K : Type*}
    [Field K] [LinearOrder K] [IsStrictOrderedRing K] (a b c : K) :
    ((b-a)^2+(c-b)^2)/2-((c-a)/2)^2 = (c-2*b+a)^2/4 := by
  let p : Fin 2 → K := fun _ => 1/2
  let u : Fin 2 → K := ![b-a,c-b]
  have hm : ∑ i,p i*u i = ((c-a)/2)*(∑ i,p i) := by
    simp [Fin.sum_univ_two,p,u]
    ring
  have h := variance_loss p u ((c-a)/2) hm
  simp [Fin.sum_univ_two,p,u] at h
  linear_combination h

#print axioms return_multiple
#print axioms finite_window_common_return
#print axioms historical_window_corollary
#print axioms stencil_from_variance

end Compression
end GTRCM
