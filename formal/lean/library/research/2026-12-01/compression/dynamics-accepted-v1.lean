import GTRCM.GravityClock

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
end Compression
end GTRCM
