import GTRCM.MutualDrag
namespace GTRCM.DragTransfer

-- Dimensionless normalized coordinates of a chosen common interaction.
-- q,s are transfer coefficients, not masses.
def transfer (q s x y : ℝ) : ℝ × ℝ :=
  (q*x-s*y,s*x+q*y)

theorem norm_balance (q s x y : ℝ) (h : q^2+s^2=1) :
    (transfer q s x y).1^2+(transfer q s x y).2^2=x^2+y^2 := by
  change (q*x-s*y)^2+(s*x+q*y)^2=x^2+y^2
  nlinarith [congrArg (fun z : ℝ => z*(x^2+y^2)) h]

theorem inverse_transfer (q s x y : ℝ) (h : q^2+s^2=1) :
    transfer q (-s) (transfer q s x y).1 (transfer q s x y).2=(x,y) := by
  apply Prod.ext
  · change q*(q*x-s*y)-(-s)*(s*x+q*y)=x
    nlinarith [congrArg (fun z : ℝ => z*x) h]
  · change (-s)*(q*x-s*y)+q*(s*x+q*y)=y
    nlinarith [congrArg (fun z : ℝ => z*y) h]

theorem fresh_transfer (q s x : ℝ) :
    transfer q s x 0=(q*x,s*x) := by
  simp [transfer]

theorem fresh_loss (q s x : ℝ) (h : q^2+s^2=1) :
    x^2-(transfer q s x 0).1^2=(transfer q s x 0).2^2 := by
  have hh := norm_balance q s x 0 h
  nlinarith

theorem reused_difference (q s x : ℝ) :
    (transfer q s (transfer q s x 0).1 (transfer q s x 0).2).1 =
      (q^2-s^2)*x := by
  unfold transfer
  ring

theorem fresh_reused_gap (q s x : ℝ) :
    q*(transfer q s x 0).1 -
    (transfer q s (transfer q s x 0).1 (transfer q s x 0).2).1=s^2*x := by
  rw [reused_difference,fresh_transfer]
  ring

theorem hidden_feedback (q s x y z : ℝ) :
    (transfer q s x y).1-(transfer q s x z).1=-s*(y-z) := by
  unfold transfer
  ring

theorem hidden_distinguishes (q s x y z : ℝ) (hs : s ≠ 0) (hy : y ≠ z) :
    (transfer q s x y).1 ≠ (transfer q s x z).1 := by
  intro he
  have hh := hidden_feedback q s x y z
  rw [he,sub_self] at hh
  exact (mul_ne_zero (neg_ne_zero.mpr hs) (sub_ne_zero.mpr hy)) hh.symm

theorem fresh_contracts (q s x : ℝ) (hq : 0 ≤ q) (hq1 : q < 1) (hx : x ≠ 0) :
    |(transfer q s x 0).1| < |x| := by
  rw [fresh_transfer]
  simp only [abs_mul,abs_of_nonneg hq]
  exact mul_lt_of_lt_one_left (abs_pos.mpr hx) hq1

-- One reusable channel can give the contrast back in finitely many steps.
theorem quarter_turn_return (x : ℝ) :
    transfer 0 1 (transfer 0 1 x 0).1 (transfer 0 1 x 0).2=(-x,0) := by
  simp [transfer]

theorem full_transfer_not_erasure (x : ℝ) (hx : x ≠ 0) :
    (transfer 0 1 x 0).1=0 ∧ (transfer 0 1 x 0).2 ≠ 0 := by
  simp [transfer,hx]

-- Repeated encounters with independently initialized channels.
def fresh {α : Type*} (q : α → ℝ) : List α → ℝ → ℝ
  | [],x => x
  | a::w,x => fresh q w (q a*x)

def deposits {α : Type*} (q s : α → ℝ) : List α → ℝ → List ℝ
  | [],_ => []
  | a::w,x => s a*x :: deposits q s w (q a*x)

def squares : List ℝ → ℝ
  | [] => 0
  | x::w => x^2+squares w

theorem fresh_product {α : Type*} (q : α → ℝ) (w : List α) (x : ℝ) :
    fresh q w x=(w.map q).prod*x := by
  induction w generalizing x with
  | nil => simp [fresh]
  | cons a w ih =>
    simp only [fresh,List.map_cons,List.prod_cons,ih]
    ring

theorem exact_budget {α : Type*} (q s : α → ℝ) (w : List α) (x : ℝ)
    (h : ∀ a,q a ^ 2+s a ^ 2=1) :
    fresh q w x ^ 2+squares (deposits q s w x)=x^2 := by
  induction w generalizing x with
  | nil => simp [fresh,deposits,squares]
  | cons a w ih =>
    simp only [fresh,deposits,squares]
    have hh := ih (q a*x)
    have ha := fresh_loss (q a) (s a) x (h a)
    rw [fresh_transfer] at ha
    change x^2-(q a*x)^2=(s a*x)^2 at ha
    linarith

theorem squares_nonneg (w : List ℝ) : 0 ≤ squares w := by
  induction w with
  | nil => simp [squares]
  | cons x w ih =>
    exact add_nonneg (sq_nonneg x) ih

theorem visible_budget {α : Type*} (q s : α → ℝ) (w : List α) (x : ℝ)
    (h : ∀ a,q a ^ 2+s a ^ 2=1) :
    fresh q w x ^ 2 ≤ x^2 := by
  linarith [exact_budget q s w x h,squares_nonneg (deposits q s w x)]

-- A common observed coordinate c survives while relative contrast
-- is redistributed. The transformation has no primitive mass weights.
def readLeft (c x : ℝ) : ℝ := c+x
def readRight (c x : ℝ) : ℝ := c-x

theorem common_preserved (c q s x y : ℝ) :
    readLeft c (transfer q s x y).1+readRight c (transfer q s x y).1=2*c := by
  unfold readLeft readRight
  ring

theorem relative_read (c x : ℝ) :
    readLeft c x-readRight c x=2*x := by
  unfold readLeft readRight
  ring

theorem no_fixed_visible_law (q s : ℝ) (hs : s ≠ 0) :
    ¬ ∃ f : ℝ → ℝ,∀ x y,(transfer q s x y).1=f x := by
  rintro ⟨f,h⟩
  apply hidden_distinguishes q s 0 0 1 hs (by norm_num)
  rw [h,h]

#print axioms norm_balance
#print axioms inverse_transfer
#print axioms fresh_transfer
#print axioms fresh_loss
#print axioms reused_difference
#print axioms fresh_reused_gap
#print axioms hidden_feedback
#print axioms hidden_distinguishes
#print axioms fresh_contracts
#print axioms quarter_turn_return
#print axioms full_transfer_not_erasure
#print axioms fresh_product
#print axioms exact_budget
#print axioms squares_nonneg
#print axioms visible_budget
#print axioms common_preserved
#print axioms relative_read
#print axioms no_fixed_visible_law
-- A projected response to a perturbation is determined by the
-- whole contact history, even with identical local transfer rules.
theorem fresh_two_response (q s x y delta : ℝ) :
    q*(transfer q s (x+delta) y).1-q*(transfer q s x y).1=q^2*delta := by
  unfold transfer
  ring

theorem reused_two_response (q s x y delta : ℝ) :
    (transfer q s (transfer q s (x+delta) y).1 (transfer q s (x+delta) y).2).1-
    (transfer q s (transfer q s x y).1 (transfer q s x y).2).1 =
    (q^2-s^2)*delta := by
  unfold transfer
  ring

theorem same_contact_distinct_response (q s delta : ℝ) (hs : s ≠ 0) (hd : delta ≠ 0) :
    q^2*delta ≠ (q^2-s^2)*delta := by
  intro he
  have hh : s^2*delta=0 := by linarith
  exact (mul_ne_zero (pow_ne_zero _ hs) hd) hh

theorem response_reversal (q s : ℝ) (h : q^2 < s^2) :
    q^2-s^2 < 0 := sub_neg.mpr h

-- One possible operational inverse-response coefficient for a
-- single initially unexcited encounter, not a fundamental mass.
theorem inverse_response_identified (q s x y delta w : ℝ)
    (hq : q ≠ 0) (hd : delta ≠ 0)
    (h : w*((transfer q s (x+delta) y).1-(transfer q s x y).1)=delta) :
    w=1/q := by
  have he : (transfer q s (x+delta) y).1-(transfer q s x y).1=q*delta := by
    unfold transfer
    ring
  rw [he] at h
  apply (eq_div_iff hq).mpr
  apply (mul_right_cancel₀ hd)
  calc
    w*q*delta=w*(q*delta) := by ring
    _=delta := h
    _=1*delta := by ring

theorem two_response_no_common_inverse (q s delta w : ℝ)
    (hs : s ≠ 0) (hd : delta ≠ 0)
    (hf : w*(q^2*delta)=delta) (hr : w*((q^2-s^2)*delta)=delta) :
    False := by
  have hw : w ≠ 0 := by
    intro h
    rw [h,zero_mul] at hf
    exact hd hf.symm
  apply same_contact_distinct_response q s delta hs hd
  apply mul_left_cancel₀ hw
  exact hf.trans hr.symm

#print axioms fresh_two_response
#print axioms reused_two_response
#print axioms same_contact_distinct_response
#print axioms response_reversal
#print axioms inverse_response_identified
#print axioms two_response_no_common_inverse

end GTRCM.DragTransfer
