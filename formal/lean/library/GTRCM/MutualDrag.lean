import GTRCM.RetainedOperation

namespace GTRCM.MutualDrag

noncomputable def center (m n u v : ℝ) : ℝ := (m*u+n*v)/(m+n)
noncomputable def reduced (m n : ℝ) : ℝ := m*n/(m+n)
noncomputable def left (m n q u v : ℝ) : ℝ :=
  center m n u v+n/(m+n)*q*(u-v)
noncomputable def right (m n q u v : ℝ) : ℝ :=
  center m n u v-m/(m+n)*q*(u-v)

theorem momentum (m n q u v : ℝ) (h : m+n ≠ 0) :
    m*left m n q u v+n*right m n q u v=m*u+n*v := by
  unfold left right center
  field_simp
  ring

theorem difference (m n q u v : ℝ) (h : m+n ≠ 0) :
    left m n q u v-right m n q u v=q*(u-v) := by
  unfold left right center
  field_simp
  ring

theorem center_preserved (m n q u v : ℝ) (h : m+n ≠ 0) :
    center m n (left m n q u v) (right m n q u v)=center m n u v := by
  unfold center
  rw [momentum m n q u v h]

theorem left_initial (m n u v : ℝ) (h : m+n ≠ 0) :
    left m n 1 u v=u := by
  unfold left center
  field_simp
  ring

theorem right_initial (m n u v : ℝ) (h : m+n ≠ 0) :
    right m n 1 u v=v := by
  unfold right center
  field_simp
  ring

theorem left_compose (m n p q u v : ℝ) (h : m+n ≠ 0) :
    left m n p (left m n q u v) (right m n q u v)=left m n (p*q) u v := by
  unfold left at ⊢
  -- avoid unfolding the nested left occurrence
  change center m n (left m n q u v) (right m n q u v)+
    n/(m+n)*p*(left m n q u v-right m n q u v)=
    center m n u v+n/(m+n)*(p*q)*(u-v)
  rw [center_preserved m n q u v h,difference m n q u v h]
  ring

theorem right_compose (m n p q u v : ℝ) (h : m+n ≠ 0) :
    right m n p (left m n q u v) (right m n q u v)=right m n (p*q) u v := by
  change center m n (left m n q u v) (right m n q u v)-
    m/(m+n)*p*(left m n q u v-right m n q u v)=
    center m n u v-m/(m+n)*(p*q)*(u-v)
  rw [center_preserved m n q u v h,difference m n q u v h]
  ring

noncomputable def kinetic (m n u v : ℝ) : ℝ := (m*u^2+n*v^2)/2

theorem kinetic_split (m n u v : ℝ) (h : m+n ≠ 0) :
    kinetic m n u v=(m+n)*center m n u v^2/2+reduced m n*(u-v)^2/2 := by
  unfold kinetic center reduced
  field_simp
  ring

theorem heat_balance (m n q u v : ℝ) (h : m+n ≠ 0) :
    kinetic m n u v-kinetic m n (left m n q u v) (right m n q u v)=
    reduced m n*(1-q^2)*(u-v)^2/2 := by
  rw [kinetic_split m n u v h,kinetic_split m n (left m n q u v) (right m n q u v) h,
    center_preserved m n q u v h,difference m n q u v h]
  ring

theorem reduced_pos (m n : ℝ) (hm : 0 < m) (hn : 0 < n) :
    0 < reduced m n := by unfold reduced; positivity

theorem heat_nonneg (m n q u v : ℝ) (hm : 0 < m) (hn : 0 < n)
    (hq : 0 ≤ q) (hq1 : q ≤ 1) :
    0 ≤ kinetic m n u v-kinetic m n (left m n q u v) (right m n q u v) := by
  rw [heat_balance m n q u v (by positivity)]
  have hh : 0 ≤ 1-q^2 := by nlinarith [mul_nonneg hq (sub_nonneg.mpr hq1)]
  exact div_nonneg (mul_nonneg (mul_nonneg (reduced_pos m n hm hn).le hh) (sq_nonneg _)) (by norm_num)

theorem strict_heat (m n q u v : ℝ) (hm : 0 < m) (hn : 0 < n)
    (hq : 0 ≤ q) (hq1 : q < 1) (huv : u ≠ v) :
    0 < kinetic m n u v-kinetic m n (left m n q u v) (right m n q u v) := by
  rw [heat_balance m n q u v (by positivity)]
  have hh : 0 < 1-q^2 := by nlinarith [mul_nonneg hq (sub_nonneg.mpr hq1.le)]
  have hd : 0 < (u-v)^2 := sq_pos_of_ne_zero (sub_ne_zero.mpr huv)
  exact div_pos (mul_pos (mul_pos (reduced_pos m n hm hn) hh) hd) (by norm_num)

noncomputable def rate (m n k : ℝ) : ℝ := k*(1/m+1/n)
noncomputable def factor (m n k t : ℝ) : ℝ := Real.exp (-(rate m n k)*t)

theorem rate_pos (m n k : ℝ) (hm : 0 < m) (hn : 0 < n) (hk : 0 < k) :
    0 < rate m n k := by unfold rate; positivity

theorem factor_positive (m n k t : ℝ) : 0 < factor m n k t := Real.exp_pos _

theorem factor_add (m n k s t : ℝ) :
    factor m n k (s+t)=factor m n k s*factor m n k t := by
  unfold factor
  rw [mul_add,Real.exp_add]

theorem factor_deriv (m n k t : ℝ) :
    HasDerivAt (factor m n k) (-(rate m n k)*factor m n k t) t := by
  unfold factor
  rw [mul_comm (-(rate m n k))]
  simpa only [id_eq,mul_one] using ((hasDerivAt_id t).const_mul (-(rate m n k))).exp

theorem left_drag (m n k u v t : ℝ) (hm : 0 < m) (hn : 0 < n) :
    HasDerivAt (fun t => left m n (factor m n k t) u v)
      (-k/m*(left m n (factor m n k t) u v-right m n (factor m n k t) u v)) t := by
  have h := (hasDerivAt_const t (center m n u v)).add
    (((factor_deriv m n k t).const_mul (n/(m+n))).mul_const (u-v))
  rw [difference m n _ u v (by positivity)]
  convert h using 1
  unfold rate
  field_simp
  ring

theorem right_drag (m n k u v t : ℝ) (hm : 0 < m) (hn : 0 < n) :
    HasDerivAt (fun t => right m n (factor m n k t) u v)
      (k/n*(left m n (factor m n k t) u v-right m n (factor m n k t) u v)) t := by
  have h := (hasDerivAt_const t (center m n u v)).sub
    (((factor_deriv m n k t).const_mul (m/(m+n))).mul_const (u-v))
  rw [difference m n _ u v (by positivity)]
  convert h using 1
  unfold rate
  field_simp
  ring

theorem no_finite_lock (m n k u v t : ℝ) (h : m+n ≠ 0) :
    left m n (factor m n k t) u v=right m n (factor m n k t) u v ↔ u=v := by
  rw [← sub_eq_zero,difference m n _ u v h,mul_eq_zero]
  simp only [(factor_positive m n k t).ne',false_or,sub_eq_zero]

theorem finite_contraction (m n k u v t : ℝ)
    (hm : 0 < m) (hn : 0 < n) (hk : 0 < k) (ht : 0 < t) (hd : u ≠ v) :
    |left m n (factor m n k t) u v-right m n (factor m n k t) u v| < |u-v| := by
  rw [difference m n _ u v (by positivity),abs_mul,abs_of_pos (factor_positive m n k t)]
  have hf : factor m n k t < 1 := by
    unfold factor
    rw [← Real.exp_zero]
    exact Real.exp_lt_exp.mpr (by nlinarith [mul_pos (rate_pos m n k hm hn hk) ht])
  have hp : 0 < |u-v| := abs_pos.mpr (sub_ne_zero.mpr hd)
  nlinarith [mul_pos (sub_pos.mpr hf) hp]

-- Constant differential force can sustain nonzero relative motion.
theorem driven_slip (a b k m n d : ℝ) (hm : 0 < m) (hn : 0 < n) (hk : 0 < k)
    (h : a-b=rate m n k*d) :
    d=(a-b)/rate m n k := by
  rw [h]
  field_simp [(rate_pos m n k hm hn hk).ne']

theorem common_acceleration_not_equal_velocity (a b k m n : ℝ)
    (hm : 0 < m) (hn : 0 < n) (hk : 0 < k) (hab : a ≠ b) :
    (a-b)/rate m n k ≠ 0 := div_ne_zero (sub_ne_zero.mpr hab) (rate_pos m n k hm hn hk).ne'

#print axioms momentum
#print axioms difference
#print axioms center_preserved
#print axioms left_initial
#print axioms right_initial
#print axioms left_compose
#print axioms right_compose
#print axioms kinetic_split
#print axioms heat_balance
#print axioms reduced_pos
#print axioms heat_nonneg
#print axioms strict_heat
#print axioms rate_pos
#print axioms factor_positive
#print axioms factor_add
#print axioms factor_deriv
#print axioms left_drag
#print axioms right_drag
#print axioms no_finite_lock
#print axioms finite_contraction
#print axioms driven_slip
#print axioms common_acceleration_not_equal_velocity
-- Relative position retains a history even when relative velocity
-- decays. These functions solve the chosen continuous drag equations.
noncomputable def separation (m n k d0 u v t : ℝ) : ℝ :=
  d0+(u-v)*(1-factor m n k t)/rate m n k

theorem separation_initial (m n k d0 u v : ℝ) :
    separation m n k d0 u v 0=d0 := by
  simp [separation,factor]

theorem separation_deriv (m n k d0 u v t : ℝ)
    (hm : 0 < m) (hn : 0 < n) (hk : 0 < k) :
    HasDerivAt (separation m n k d0 u v)
      (left m n (factor m n k t) u v-right m n (factor m n k t) u v) t := by
  rw [difference m n _ u v (by positivity)]
  have h := (hasDerivAt_const t d0).add
    ((((hasDerivAt_const t (1:ℝ)).sub (factor_deriv m n k t)).const_mul (u-v)).div_const (rate m n k))
  convert h using 1
  field_simp [(rate_pos m n k hm hn hk).ne']
  ring

theorem different_initial_separation (m n k d e u v t : ℝ) :
    separation m n k d u v t-separation m n k e u v t=d-e := by
  unfold separation
  ring

-- No relative velocity is generated from co-motion by internal drag.
theorem equal_velocity_no_change (m n q u : ℝ) (h : m+n ≠ 0) :
    left m n q u u=u ∧ right m n q u u=u := by
  have hc : center m n u u=u := by
    unfold center
    field_simp
    ring
  simp [left,right,hc]

theorem heat_composes (m n p q u v : ℝ) (h : m+n ≠ 0) :
    reduced m n*(1-q^2)*(u-v)^2/2+
      reduced m n*(1-p^2)*(left m n q u v-right m n q u v)^2/2 =
    reduced m n*(1-(p*q)^2)*(u-v)^2/2 := by
  rw [difference m n q u v h]
  ring

-- Same common velocity does not identify history: the two initial
-- preparations have different relative kinetic energy.
theorem common_read_distinct_heat :
    center 1 1 1 (-1)=center 1 1 0 0 ∧
      kinetic 1 1 1 (-1)-kinetic 1 1 (left 1 1 (1/2) 1 (-1)) (right 1 1 (1/2) 1 (-1)) >
      kinetic 1 1 0 0-kinetic 1 1 (left 1 1 (1/2) 0 0) (right 1 1 (1/2) 0 0) := by
  norm_num [center,kinetic,left,right]

-- Differential external accelerations drive the relative mode.
noncomputable def drivenDifference (m n k a b d t : ℝ) : ℝ :=
  (a-b)/rate m n k+(d-(a-b)/rate m n k)*factor m n k t

theorem driven_initial (m n k a b d : ℝ) :
    drivenDifference m n k a b d 0=d := by
  simp [drivenDifference,factor]

theorem driven_deriv (m n k a b d t : ℝ)
    (hm : 0 < m) (hn : 0 < n) (hk : 0 < k) :
    HasDerivAt (drivenDifference m n k a b d)
      (a-b-rate m n k*drivenDifference m n k a b d t) t := by
  have h := (hasDerivAt_const t ((a-b)/rate m n k)).add
    ((factor_deriv m n k t).const_mul (d-(a-b)/rate m n k))
  convert h using 1
  unfold drivenDifference
  field_simp [(rate_pos m n k hm hn hk).ne']
  ring

#print axioms separation_initial
#print axioms separation_deriv
#print axioms different_initial_separation
#print axioms equal_velocity_no_change
#print axioms heat_composes
#print axioms common_read_distinct_heat
#print axioms driven_initial
#print axioms driven_deriv

end GTRCM.MutualDrag
