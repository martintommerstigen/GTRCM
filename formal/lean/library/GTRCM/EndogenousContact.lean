import GTRCM.LocalContactTransport
namespace GTRCM
namespace EndogenousContact
open BigOperators

-- A finite word of locally attempted operations. This is a
-- representation of possible continuations, not a global clock.
def runWord {X E : Type*} (F : E → X → X) : List E → X → X
  | [], x => x
  | e::es, x => runWord F es (F e x)

theorem project_word {X Y E : Type*} (F : E → X → X)
    (G : E → Y → Y) (P : X → Y)
    (h : ∀ e x, P (F e x)=G e (P x)) (es : List E) (x : X) :
    P (runWord F es x)=runWord G es (P x) := by
  induction es generalizing x with
  | nil => rfl
  | cons e es ih => simp only [runWord,ih,h]

theorem same_projected_history {X Y E : Type*} (F : E → X → X)
    (G : E → Y → Y) (P : X → Y)
    (h : ∀ e x, P (F e x)=G e (P x))
    (es : List E) (x y : X) (he : P x=P y) :
    P (runWord F es x)=P (runWord F es y) := by
  rw [project_word F G P h,project_word F G P h,he]

-- Any common distribution of event words (not necessarily IID)
-- cannot distinguish identical projected responses.
theorem same_weighted_readout {X Y E W : Type*} [Fintype W]
    (F : E → X → X) (G : E → Y → Y) (P : X → Y)
    (h : ∀ e x, P (F e x)=G e (P x))
    (words : W → List E) (weight : W → ℝ) (read : Y → ℝ)
    (x y : X) (he : P x=P y) :
    (∑ w,weight w*read (P (runWord F (words w) x))) =
      ∑ w,weight w*read (P (runWord F (words w) y)) := by
  apply Finset.sum_congr rfl
  intro w _
  rw [same_projected_history F G P h (words w) x y he]

-- For a given local rate r, unrelated rate b alters its fraction
-- among global next events, without altering r.
theorem competitor_reduces_fraction (r a b : ℝ)
    (hr : 0<r) (ha : 0≤a) (hb : 0<b) :
    r/(r+a+b)<r/(r+a) := by
  apply (div_lt_div_iff₀ (by linarith) (by linarith)).mpr
  nlinarith [mul_pos hr hb]

theorem common_scale_fraction (r s c : ℝ) (hs : s≠0) (hc : c≠0) :
    (c*r)/(c*s)=r/s := by
  field_simp
  ring

-- Marked routes can change in opposite directions, even if the
-- aggregate event is counted as a single outcome.
theorem route_tradeoff (a b da db : ℝ) :
    (a+da)+(b+db)-(a+b)=da+db := by ring

theorem route_improves_total_declines (da db : ℝ)
    (ha : 0<da) (hb : db < -da) :
    0<da ∧ da+db<0 := by exact ⟨ha,by linarith⟩

-- Exact arithmetic for the audited finite race. The counts are
-- input to this arithmetic lemma, not derived by Lean here.
theorem third_attempt_tradeoff :
    (89:ℚ)/27000 > 11/3375 ∧
    (89:ℚ)/27000+629/6750 < 11/3375+1259/13500 := by norm_num

#print axioms same_weighted_readout
#print axioms competitor_reduces_fraction
#print axioms third_attempt_tradeoff
end EndogenousContact
end GTRCM
