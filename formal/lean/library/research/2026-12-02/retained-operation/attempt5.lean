import GTRCM.SharedOperation

namespace GTRCM.RetainedOperation
open OperativeMathematics

inductive Instr (I : Type*) where
  | push : I → Instr I
  | join : Instr I

def code {I : Type*} : Expr I → List (Instr I)
  | .atom i => [.push i]
  | .join p q => code p ++ code q ++ [.join]

def abstractStep {I A : Type*} (op : A → A → A) (v : I → A) :
    Instr I → List A → Option (List A)
  | .push i, s => some (v i :: s)
  | .join, y::x::s => some (op x y :: s)
  | .join, _ => none

def run {I S : Type*} (step : Instr I → S → Option S) :
    List (Instr I) → S → Option S
  | [], s => some s
  | i::w, s => (step i s).bind (run step w)

theorem run_append {I S : Type*} (step : Instr I → S → Option S)
    (u w : List (Instr I)) (s : S) :
    run step (u++w) s = (run step u s).bind (run step w) := by
  induction u generalizing s with
  | nil => rfl
  | cons i u ih =>
    simp only [List.cons_append,run]
    cases hs : step i s with
    | none => rfl
    | some t => exact ih t

theorem abstract_code {I A : Type*} (op : A → A → A) (v : I → A)
    (e : Expr I) (s : List A) :
    run (abstractStep op v) (code e) s=some (eval op v e::s) := by
  induction e generalizing s with
  | atom i => rfl
  | join p q ihp ihq =>
    simp only [code,run_append,ihp,Option.bind_some,ihq,run,abstractStep,eval]
    rfl

-- Decode the entire retained configuration, not merely the last result.
def Exact {I S A : Type*} (step : Instr I → S → Option S)
    (r : S → List A) (op : A → A → A) (v : I → A) : Prop :=
  ∀ i s, (step i s).map r=abstractStep op v i (r s)

theorem exact_word {I S A : Type*} (step : Instr I → S → Option S)
    (r : S → List A) (op : A → A → A) (v : I → A)
    (h : Exact step r op v) (w : List (Instr I)) (s : S) :
    (run step w s).map r=run (abstractStep op v) w (r s) := by
  induction w generalizing s with
  | nil => rfl
  | cons i w ih =>
    have hi := h i s
    simp only [run]
    cases hs : step i s with
    | none =>
      rw [hs] at hi
      rw [← hi]
      rfl
    | some t =>
      rw [hs] at hi
      rw [← hi]
      exact ih t

theorem exact_iff_words {I S A : Type*} (step : Instr I → S → Option S)
    (r : S → List A) (op : A → A → A) (v : I → A) :
    Exact step r op v ↔ ∀ w s,
      (run step w s).map r=run (abstractStep op v) w (r s) := by
  constructor
  · exact exact_word step r op v
  · intro h i s
    have hh := h [i] s
    cases hs : step i s <;> cases ha : abstractStep op v i (r s) <;>
      simp [run,hs,ha] at hh ⊢; exact hh

theorem exact_expression {I S A : Type*} (step : Instr I → S → Option S)
    (r : S → List A) (op : A → A → A) (v : I → A)
    (h : Exact step r op v) (e : Expr I) (s : S) :
    ∃ t,run step (code e) s=some t ∧ r t=eval op v e::r s := by
  have he := exact_word step r op v h (code e) s
  rw [abstract_code] at he
  cases hs : run step (code e) s with
  | none => simp [hs] at he
  | some t =>
    exact ⟨t,rfl,Option.some.inj (by simpa only [hs,Option.map_some] using he)⟩

-- A local retained discrepancy cannot be repaired by asserting
-- equality of the newest result alone.
theorem word_obstruction {I S A : Type*} (step : Instr I → S → Option S)
    (r : S → List A) (op : A → A → A) (v : I → A)
    (i : Instr I) (s : S)
    (h : (step i s).map r ≠ abstractStep op v i (r s)) :
    ¬ Exact step r op v := fun he => h (he i s)

abbrev State := Bool × List Bool
abbrev xor (a b : Bool) : Bool := a != b

-- Encoding/read are relative to a frame. At each join the frame
-- flips. A compensated operation transports the old retained bits.
def decode (s : State) : List Bool := s.2.map (xor s.1)

def operate (compensate : Bool) : Instr Bool → State → Option State
  | .push i, (h,s) => some (h,xor h i::s)
  | .join, (h,y::x::s) =>
      some (!h, xor (!h) (xor (xor h x) (xor h y)) ::
        if compensate then s.map Bool.not else s)
  | .join, _ => none

theorem xor_cancel (h x : Bool) : xor h (xor h x)=x := by
  cases h <;> cases x <;> decide

theorem transported_read (h x : Bool) : xor (!h) (!x)=xor h x := by
  cases h <;> cases x <;> decide

theorem untransported_read (h x : Bool) : xor (!h) x= !(xor h x) := by
  cases h <;> cases x <;> decide

theorem transport_tail (h : Bool) (s : List Bool) :
    (s.map Bool.not).map (xor (!h))=s.map (xor h) := by
  induction s with
  | nil => rfl
  | cons x s ih => simp only [List.map_cons,transported_read,ih]

theorem uncompensated_tail (h : Bool) (s : List Bool) :
    s.map (xor (!h))=(s.map (xor h)).map Bool.not := by
  induction s with
  | nil => rfl
  | cons x s ih => simp only [List.map_cons,untransported_read,ih]

theorem compensated_exact : Exact (operate true) decode xor id := by
  intro i s
  rcases s with ⟨h,s⟩
  cases i with
  | push i => simp [operate,decode,abstractStep,xor_cancel]
  | join =>
    cases s with
    | nil => rfl
    | cons y s =>
      cases s with
      | nil => rfl
      | cons x s =>
        change some (xor (!h) (xor (!h) (xor (xor h x) (xor h y))) ::
          (s.map Bool.not).map (xor (!h))) =
          some (xor (xor h x) (xor h y) :: s.map (xor h))
        rw [xor_cancel,transport_tail]

-- Both modes return the correct newly computed value; in the
-- uncompensated mode the old retained abstract values are flipped.
theorem uncompensated_join (h x y : Bool) (s : List Bool) :
    (operate false .join (h,y::x::s)).map decode =
    some (xor (xor h x) (xor h y) :: (decode (h,s)).map Bool.not) := by
  change some (xor (!h) (xor (!h) (xor (xor h x) (xor h y))) ::
    s.map (xor (!h))) = some (xor (xor h x) (xor h y) :: (s.map (xor h)).map Bool.not)
  rw [xor_cancel,uncompensated_tail]

theorem isolated_join_agrees (h x y : Bool) :
    (operate false .join (h,[y,x])).map decode =
    (operate true .join (h,[y,x])).map decode := by
  cases h <;> cases x <;> cases y <;> rfl

theorem uncompensated_not_exact : ¬ Exact (operate false) decode xor id := by
  apply word_obstruction (operate false) decode xor id .join (false,[false,false,false])
  decide

def leftTree : Expr Bool := .join (.join (.atom false) (.atom false)) (.atom false)
def rightTree : Expr Bool := .join (.atom false) (.join (.atom false) (.atom false))

theorem left_correct : (run (operate false) (code leftTree) (false,[])).map decode =
    some [false] := by rfl

theorem right_wrong : (run (operate false) (code rightTree) (false,[])).map decode =
    some [true] := by rfl

theorem abstract_agreement : eval xor id leftTree=eval xor id rightTree := by rfl

theorem compensated_both :
    (run (operate true) (code leftTree) (false,[])).map decode=some [false] ∧
    (run (operate true) (code rightTree) (false,[])).map decode=some [false] := by
  exact ⟨rfl,rfl⟩

#print axioms run_append
#print axioms abstract_code
#print axioms exact_word
#print axioms exact_iff_words
#print axioms exact_expression
#print axioms word_obstruction
#print axioms xor_cancel
#print axioms transported_read
#print axioms untransported_read
#print axioms transport_tail
#print axioms uncompensated_tail
#print axioms compensated_exact
#print axioms uncompensated_join
#print axioms isolated_join_agrees
#print axioms uncompensated_not_exact
#print axioms left_correct
#print axioms right_wrong
#print axioms abstract_agreement
#print axioms compensated_both
-- A representation of the uncompensated effect in the abstract stack.
def damagedStep : Instr Bool → List Bool → Option (List Bool)
  | .push i, s => some (i::s)
  | .join, y::x::s => some (xor x y::s.map Bool.not)
  | .join, _ => none

theorem damaged_local (i : Instr Bool) (s : State) :
    (operate false i s).map decode=damagedStep i (decode s) := by
  rcases s with ⟨h,s⟩
  cases i with
  | push i => simp [operate,decode,damagedStep,xor_cancel]
  | join =>
    cases s with
    | nil => rfl
    | cons y s =>
      cases s with
      | nil => rfl
      | cons x s => exact uncompensated_join h x y s

theorem damaged_word (w : List (Instr Bool)) (s : State) :
    (run (operate false) w s).map decode=run damagedStep w (decode s) := by
  induction w generalizing s with
  | nil => rfl
  | cons i w ih =>
    have hi := damaged_local i s
    simp only [run]
    cases hs : operate false i s with
    | none =>
      rw [hs] at hi
      rw [← hi]
      rfl
    | some t =>
      rw [hs] at hi
      rw [← hi]
      exact ih t

def parity {I : Type*} : Expr I → Bool
  | .atom _ => false
  | .join p q => xor true (xor (parity p) (parity q))

def damagedEval : Expr Bool → Bool
  | .atom i => i
  | .join p q => xor (xor (parity q) (damagedEval p)) (damagedEval q)

theorem xor_mask_comp (a b : Bool) (s : List Bool) :
    (s.map (xor a)).map (xor b)=s.map (xor (xor a b)) := by
  induction s with
  | nil => rfl
  | cons x s ih =>
    have h : xor b (xor a x)=xor (xor a b) x := by
      cases a <;> cases b <;> cases x <;> decide
    simp only [List.map_cons,h,ih]

theorem not_is_mask (s : List Bool) : s.map Bool.not=s.map (xor true) := by
  induction s with
  | nil => rfl
  | cons x s ih =>
    have h : (!x) = xor true x := by cases x <;> rfl
    simp only [List.map_cons,h,ih]

theorem damaged_code (e : Expr Bool) (s : List Bool) :
    run damagedStep (code e) s=some (damagedEval e :: s.map (xor (parity e))) := by
  induction e generalizing s with
  | atom i =>
    change some (i::s)=some (i::s.map (xor false))
    have h : s.map (xor false)=s := by
      induction s with
      | nil => rfl
      | cons x s ih =>
        have hx : xor false x=x := by cases x <;> rfl
        simp only [List.map_cons,hx,ih]
    rw [h]
  | join p q ihp ihq =>
    simp only [code,run_append,ihp,Option.bind_some,ihq,run,List.map_cons,damagedStep,
      damagedEval,parity]
    change some (xor (xor (parity q) (damagedEval p)) (damagedEval q) ::
      ((s.map (xor (parity p))).map (xor (parity q))).map Bool.not) = _
    rw [not_is_mask,xor_mask_comp,xor_mask_comp]
    have h : xor (xor (parity p) (parity q)) true =
        xor true (xor (parity p) (parity q)) := by
      cases parity p <;> cases parity q <;> decide
    rw [h]

def defect {I : Type*} : Expr I → Bool
  | .atom _ => false
  | .join p q => xor (parity q) (xor (defect p) (defect q))

theorem damaged_value (e : Expr Bool) :
    damagedEval e=xor (defect e) (eval xor id e) := by
  induction e with
  | atom i => cases i <;> rfl
  | join p q ihp ihq =>
    simp only [damagedEval,defect,eval,ihp,ihq]
    cases parity q <;> cases defect p <;> cases defect q <;>
      cases eval xor id p <;> cases eval xor id q <;> decide

theorem exact_damage (e : Expr Bool) (s : State) :
    (run (operate false) (code e) s).map decode =
    some (xor (defect e) (eval xor id e) :: (decode s).map (xor (parity e))) := by
  rw [damaged_word,damaged_code,damaged_value]

theorem defect_iff_correct (e : Expr Bool) (s : State) :
    (∃ l, (run (operate false) (code e) s).map decode=some (eval xor id e::l))
      ↔ defect e=false := by
  rw [exact_damage]
  constructor
  · rintro ⟨l,h⟩
    have he := congrArg List.head? (Option.some.inj h)
    cases hd : defect e <;> cases hv : eval xor id e <;> simp_all [xor]
  · intro hd
    refine ⟨(decode s).map (xor (parity e)),?_⟩
    rw [hd]
    cases eval xor id e <;> rfl

#print axioms damaged_local
#print axioms damaged_word
#print axioms xor_mask_comp
#print axioms not_is_mask
#print axioms damaged_code
#print axioms damaged_value
#print axioms exact_damage
#print axioms defect_iff_correct

end GTRCM.RetainedOperation
