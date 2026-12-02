import GTRCM.MutualCalibration
namespace GTRCM
namespace PhysicalContrast

-- Elastic reciprocal contact, expressed in a common inertial chart.
noncomputable def left (m n u v : ℝ) : ℝ :=
  ((m-n)*u+2*n*v)/(m+n)
noncomputable def right (m n u v : ℝ) : ℝ :=
  (2*m*u+(n-m)*v)/(m+n)
noncomputable def transfer (m n : ℝ) : ℝ := 4*m*n/(m+n)^2

theorem momentum (m n u v : ℝ) (h : m+n ≠ 0) :
    m*left m n u v+n*right m n u v=m*u+n*v := by
  unfold left right
  field_simp
  ring

theorem norm_energy (m n u v : ℝ) (h : m+n ≠ 0) :
    m*(left m n u v)^2+n*(right m n u v)^2=m*u^2+n*v^2 := by
  unfold left right
  field_simp
  ring

theorem relative_reversal (m n u v : ℝ) (h : m+n ≠ 0) :
    left m n u v-right m n u v=v-u := by
  unfold left right
  field_simp
  ring

theorem left_difference (m n u v a b : ℝ) :
    left m n u v-left m n a b=left m n (u-a) (v-b) := by
  unfold left
  ring

theorem right_difference (m n u v a b : ℝ) :
    right m n u v-right m n a b=right m n (u-a) (v-b) := by
  unfold right
  ring

theorem contrast_conservation (m n u v a b : ℝ) (h : m+n ≠ 0) :
    m*(left m n u v-left m n a b)^2+
    n*(right m n u v-right m n a b)^2=m*(u-a)^2+n*(v-b)^2 := by
  rw [left_difference,right_difference,norm_energy _ _ _ _ h]

theorem common_shift (m n u v c : ℝ) (h : m+n ≠ 0) :
    left m n (u+c) (v+c)=left m n u v+c ∧
    right m n (u+c) (v+c)=right m n u v+c := by
  unfold left right
  constructor <;> field_simp <;> ring

theorem transfer_deficit (m n : ℝ) (h : m+n ≠ 0) :
    1-transfer m n=(m-n)^2/(m+n)^2 := by
  unfold transfer
  field_simp
  ring

theorem transfer_range (m n : ℝ) (hm : 0 < m) (hn : 0 < n) :
    0 < transfer m n ∧ transfer m n ≤ 1 := by
  have h : m+n ≠ 0 := by positivity
  constructor
  · unfold transfer
    positivity
  · have he := transfer_deficit m n h
    have hh : 0 ≤ (m-n)^2/(m+n)^2 := by positivity
    linarith

theorem transfer_full_iff (m n : ℝ) (h : m+n ≠ 0) :
    transfer m n=1 ↔ m=n := by
  have he := transfer_deficit m n h
  constructor
  · intro hh
    rw [hh,sub_self] at he
    have hz := (div_eq_zero_iff.mp he.symm).resolve_right (pow_ne_zero _ h)
    nlinarith
  · intro hh
    subst m
    simp at he
    linarith

theorem receiver_contrast (m n u a v : ℝ) (h : m+n ≠ 0) :
    n*(right m n u v-right m n a v)^2 =
      transfer m n*(m*(u-a)^2) := by
  rw [right_difference,sub_self]
  unfold right transfer
  field_simp
  ring

theorem source_contrast (m n u a v : ℝ) (h : m+n ≠ 0) :
    m*(left m n u v-left m n a v)^2 =
      (1-transfer m n)*(m*(u-a)^2) := by
  have he := contrast_conservation m n u v a v h
  rw [receiver_contrast m n u a v h,sub_self] at he
  simp only [zero_pow (by norm_num : (2:ℕ)≠0),mul_zero,add_zero] at he
  linarith only [he,show (1-transfer m n)*(m*(u-a)^2)=m*(u-a)^2-transfer m n*(m*(u-a)^2) by ring]

theorem indistinction_iff (m n u v a b : ℝ) (h : m+n ≠ 0) :
    right m n u v=right m n a b ↔ 2*m*(u-a)+(n-m)*(v-b)=0 := by
  rw [← sub_eq_zero,right_difference]
  unfold right
  exact div_eq_zero_iff.trans (or_iff_left h)

-- A second physical receiver can distinguish the first receiver's
-- velocity only relative to its own preparation.
theorem two_contacts (m n l u a v w : ℝ) (h1 : m+n ≠ 0) (h2 : n+l ≠ 0) :
    l*(right n l (right m n u v) w-right n l (right m n a v) w)^2 =
      transfer n l*transfer m n*(m*(u-a)^2) := by
  rw [receiver_contrast n l _ _ w h2,receiver_contrast m n u a v h1]
  ring

theorem matched_swap (m u v : ℝ) (hm : m ≠ 0) :
    left m m u v=v ∧ right m m u v=u := by
  unfold left right
  constructor <;> field_simp [hm] <;> ring

-- This is a quadratic distance between two preparations, not
-- the actual energy deposited in one receiver.
theorem equal_energy_distinct_direction (m u : ℝ) (hm : m ≠ 0) (hu : u ≠ 0) :
    m*u^2=m*(-u)^2 ∧ right m m u 0≠right m m (-u) 0 := by
  constructor
  · ring
  · rw [(matched_swap m u 0 hm).2,(matched_swap m (-u) 0 hm).2]
    intro h
    apply hu
    linarith


noncomputable def cm (m n u v : ℝ) : ℝ := (m*u+n*v)/(m+n)
noncomputable def compression (w u v t : ℝ) : ℝ :=
  (u-v)/w*Real.sin (w*t)
noncomputable def velL (m n w u v t : ℝ) : ℝ :=
  cm m n u v+n/(m+n)*(u-v)*Real.cos (w*t)
noncomputable def velR (m n w u v t : ℝ) : ℝ :=
  cm m n u v-m/(m+n)*(u-v)*Real.cos (w*t)

theorem compression_derivative (m n w u v t : ℝ) (hs : m+n ≠ 0) (hw : w ≠ 0) :
    HasDerivAt (compression w u v)
      (velL m n w u v t-velR m n w u v t) t := by
  have hd := ((Real.hasDerivAt_sin (w*t)).comp t ((hasDerivAt_id t).const_mul w)).const_mul ((u-v)/w)
  convert hd using 1
  unfold velL velR cm
  field_simp
  ring

theorem spring_left_derivative (m n w u v k t : ℝ)
    (hm : m ≠ 0) (hs : m+n ≠ 0) (hw : w ≠ 0)
    (hk : m*n*w^2=k*(m+n)) :
    HasDerivAt (velL m n w u v) (-k*compression w u v t/m) t := by
  have hd := (hasDerivAt_const t (cm m n u v)).add
    (((Real.hasDerivAt_cos (w*t)).comp t ((hasDerivAt_id t).const_mul w)).const_mul
      (n/(m+n)*(u-v)))
  convert hd using 1
  unfold compression
  field_simp
  linear_combination (-(u-v)*Real.sin (w*t))*hk

theorem spring_right_derivative (m n w u v k t : ℝ)
    (hn : n ≠ 0) (hs : m+n ≠ 0) (hw : w ≠ 0)
    (hk : m*n*w^2=k*(m+n)) :
    HasDerivAt (velR m n w u v) (k*compression w u v t/n) t := by
  have hd := (hasDerivAt_const t (cm m n u v)).sub
    (((Real.hasDerivAt_cos (w*t)).comp t ((hasDerivAt_id t).const_mul w)).const_mul
      (m/(m+n)*(u-v)))
  convert hd using 1
  unfold compression
  field_simp
  linear_combination (-(u-v)*Real.sin (w*t))*hk

theorem spring_initial (m n w u v : ℝ) (hs : m+n ≠ 0) :
    compression w u v 0=0 ∧ velL m n w u v 0=u ∧ velR m n w u v 0=v := by
  unfold compression velL velR cm
  simp
  constructor <;> field_simp <;> ring

theorem spring_exit (m n w u v : ℝ) (hs : m+n ≠ 0) (hw : w ≠ 0) :
    compression w u v (Real.pi/w)=0 ∧
    velL m n w u v (Real.pi/w)=left m n u v ∧
    velR m n w u v (Real.pi/w)=right m n u v := by
  have ht : w*(Real.pi/w)=Real.pi := by field_simp
  unfold compression velL velR cm left right
  rw [ht,Real.sin_pi,Real.cos_pi]
  simp only [mul_zero,true_and]
  constructor <;> field_simp <;> ring

theorem compression_positive (w u v t : ℝ) (hw : 0 < w) (hu : v < u)
    (ht : 0 < t) (hT : t < Real.pi/w) :
    0 < compression w u v t := by
  unfold compression
  apply mul_pos (div_pos (sub_pos.mpr hu) hw)
  apply Real.sin_pos_of_pos_of_lt_pi (mul_pos hw ht)
  have hh := (lt_div_iff₀ hw).mp hT
  simpa [mul_comm] using hh

-- With an arbitrary physical comparison participant whose velocity is
-- unchanged by this isolated contact, common boosts still disappear.
theorem relative_read_shift (m n u v r c : ℝ) (hs : m+n ≠ 0) :
    right m n (u+c) (v+c)-(r+c)=right m n u v-r := by
  rw [(common_shift m n u v c hs).2]
  ring

theorem common_drift_unobservable (m n u v r c : ℝ) (hs : m+n ≠ 0) :
    (u+c)-(r+c)=u-r ∧ (v+c)-(r+c)=v-r ∧
    right m n (u+c) (v+c)-(r+c)=right m n u v-r := by
  exact ⟨by ring,by ring,relative_read_shift m n u v r c hs⟩

#print axioms momentum
#print axioms norm_energy
#print axioms relative_reversal
#print axioms left_difference
#print axioms right_difference
#print axioms contrast_conservation
#print axioms common_shift
#print axioms transfer_deficit
#print axioms transfer_range
#print axioms transfer_full_iff
#print axioms receiver_contrast
#print axioms source_contrast
#print axioms indistinction_iff
#print axioms two_contacts
#print axioms matched_swap
#print axioms equal_energy_distinct_direction
#print axioms compression_derivative
#print axioms spring_left_derivative
#print axioms spring_right_derivative
#print axioms spring_initial
#print axioms spring_exit
#print axioms compression_positive
#print axioms relative_read_shift
#print axioms common_drift_unobservable

end PhysicalContrast
end GTRCM

