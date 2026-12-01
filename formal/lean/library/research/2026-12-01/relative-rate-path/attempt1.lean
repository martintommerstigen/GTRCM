import GTRCM.EndogenousContact
namespace GTRCM
namespace RelativeRatePath
open BigOperators

-- Conditional probability of an ordinary attempt before a competing
-- reference mark in the represented local race.
noncomputable def keep (r b : ℝ) : ℝ := r/(r+b)

theorem keep_nonneg (r b : ℝ) (hr : 0≤r) (hb : 0<b) :
    0≤keep r b := div_nonneg hr (by linarith)

theorem keep_le_one (r b : ℝ) (hr : 0≤r) (hb : 0<b) :
    keep r b≤1 := by
  unfold keep
  apply (div_le_iff₀ (by linarith : 0<r+b)).mpr
  linarith

theorem keep_order (r s b : ℝ) (hr : 0≤r) (hrs : r≤s) (hb : 0<b) :
    keep r b≤keep s b := by
  unfold keep
  apply (div_le_div_iff₀ (by linarith : 0<r+b) (by linarith : 0<s+b)).mpr
  nlinarith [mul_nonneg (sub_nonneg.mpr hrs) hb.le]

theorem keep_strict (r s b : ℝ) (hr : 0≤r) (hrs : r<s) (hb : 0<b) :
    keep r b<keep s b := by
  unfold keep
  apply (div_lt_div_iff₀ (by linarith : 0<r+b) (by linarith : 0<s+b)).mpr
  nlinarith [mul_pos (sub_pos.mpr hrs) hb]

theorem keep_coscale (r b c : ℝ) (hr : 0≤r) (hb : 0<b) (hc : 0<c) :
    keep (c*r) (c*b)=keep r b := by
  unfold keep
  rw [← mul_add]
  exact EndogenousContact.common_scale_fraction r (r+b) (ne_of_gt (by linarith)) (ne_of_gt hc)

-- Product along an attempted path up to its first selected outcome.
noncomputable def pathWeight {X : Type*} (k : X → ℝ) (xs : List X) : ℝ :=
  (xs.map k).prod

theorem path_nonneg {X : Type*} (k : X → ℝ)
    (hk : ∀ x,0≤k x) (xs : List X) : 0≤pathWeight k xs := by
  induction xs with
  | nil => simp [pathWeight]
  | cons x xs ih =>
    exact mul_nonneg (hk x) ih

theorem path_order {X : Type*} (k l : X → ℝ)
    (hk : ∀ x,0≤k x) (hkl : ∀ x,k x≤l x)
    (xs : List X) : pathWeight k xs≤pathWeight l xs := by
  induction xs with
  | nil => simp [pathWeight]
  | cons x xs ih =>
    change k x*pathWeight k xs≤l x*pathWeight l xs
    exact mul_le_mul (hkl x) ih (path_nonneg k hk xs) (le_trans (hk x) (hkl x))

theorem path_survival_bound {X : Type*} (k : X → ℝ)
    (hk : ∀ x,0≤k x) (h : ℝ) (hh : ∀ x,k x≤h) (xs : List X) :
    pathWeight k xs≤h^xs.length := by
  have he := path_order k (fun _ => h) hk hh xs
  have eq : pathWeight (fun _ : X => h) xs=h^xs.length := by
    induction xs with
    | nil => simp [pathWeight]
    | cons x xs ih =>
      change h*pathWeight (fun _ : X => h) xs=h^(xs.length+1)
      rw [ih,pow_succ]
      ring
  simpa only [eq] using he

-- A common distribution of target-reaching paths. The clock stops
-- the measured protocol on its first mark; no assumption about a
-- fundamental time or a clock outside the represented process.
theorem reference_window_order {X W : Type*} [Fintype W]
    (r s b : X → ℝ) (hr : ∀ x,0≤r x)
    (hrs : ∀ x,r x≤s x) (hb : ∀ x,0<b x)
    (paths : W → List X) (p : W → ℝ) (hp : ∀ w,0≤p w) :
    (∑ w,p w*pathWeight (fun x => keep (r x) (b x)) (paths w)) ≤
      ∑ w,p w*pathWeight (fun x => keep (s x) (b x)) (paths w) := by
  apply Finset.sum_le_sum
  intro w _
  apply mul_le_mul_of_nonneg_left _ (hp w)
  exact path_order _ _ (fun x => keep_nonneg _ _ (hr x) (hb x))
    (fun x => keep_order _ _ _ (hr x) (hrs x) (hb x)) (paths w)

theorem reference_window_coscale {X W : Type*} [Fintype W]
    (r b c : X → ℝ) (hr : ∀ x,0≤r x) (hb : ∀ x,0<b x)
    (hc : ∀ x,0<c x) (paths : W → List X) (p : W → ℝ) :
    (∑ w,p w*pathWeight (fun x => keep (c x*r x) (c x*b x)) (paths w)) =
      ∑ w,p w*pathWeight (fun x => keep (r x) (b x)) (paths w) := by
  have h : (fun x => keep (c x*r x) (c x*b x)) = fun x => keep (r x) (b x) := by
    funext x
    exact keep_coscale _ _ _ (hr x) (hb x) (hc x)
  rw [h]

#print axioms reference_window_order
#print axioms reference_window_coscale
#print axioms path_survival_bound
end RelativeRatePath
end GTRCM
