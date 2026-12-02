import GTRCM.OperativeEquivalence
namespace GTRCM.SharedOperation
open OperativeMathematics

section General
variable {H K X Y A I : Type*}

-- The same condition passes through both branches. This is a chosen
-- local evaluation order, not a global time or physically isolated leaves.
inductive Run (T : H → X → X → H → X → Prop) (v : I → X) :
    Expr I → H → H → X → Prop
  | atom (i : I) (h : H) : Run T v (.atom i) h h (v i)
  | join {p q : Expr I} {h k l m : H} {x y z : X} :
      Run T v p h k x → Run T v q k l y → T l x y m z →
      Run T v (.join p q) h m z

def Erased (T : H → X → X → H → X → Prop) (x y z : X) : Prop :=
  ∃ h k, T h x y k z

theorem erase_run (T : H → X → X → H → X → Prop) (v : I → X)
    (e : Expr I) (h k : H) (z : X) (he : Run T v e h k z) :
    Realizes (Erased T) v e z := by
  induction he with
  | atom i h => exact Realizes.atom i
  | join hp hq ht ihp ihq => exact Realizes.join ihp ihq ⟨_,_,ht⟩

theorem sound_run (T : H → X → X → H → X → Prop) (v : I → X)
    (r : X → A) (op : A → A → A)
    (hs : ∀ h x y k z,T h x y k z → r z=op (r x) (r y))
    (e : Expr I) (h k : H) (z : X) (he : Run T v e h k z) :
    r z=eval op (r ∘ v) e := by
  induction he with
  | atom i h => rfl
  | join hp hq ht ihp ihq =>
    exact (hs _ _ _ _ _ ht).trans (congrArg₂ op ihp ihq)

-- Match the shared condition too, rather than merely the local output.
def Match (T : H → X → X → H → X → Prop)
    (U : K → Y → Y → K → Y → Prop)
    (R : X → Y → Prop) (Q : H → K → Prop) : Prop :=
  ∀ h j x a y b, Q h j → R x a → R y b →
    (∀ k z,T h x y k z → ∃ l c,U j a b l c ∧ Q k l ∧ R z c) ∧
    (∀ l c,U j a b l c → ∃ k z,T h x y k z ∧ Q k l ∧ R z c)

theorem match_reverse (T : H → X → X → H → X → Prop)
    (U : K → Y → Y → K → Y → Prop)
    (R : X → Y → Prop) (Q : H → K → Prop) (hm : Match T U R Q) :
    Match U T (fun a x => R x a) (fun j h => Q h j) := by
  intro j h a x b y hh hx hy
  exact ⟨(hm h j x a y b hh hx hy).2,(hm h j x a y b hh hx hy).1⟩

theorem match_run (T : H → X → X → H → X → Prop)
    (U : K → Y → Y → K → Y → Prop)
    (R : X → Y → Prop) (Q : H → K → Prop) (hm : Match T U R Q)
    (v : I → X) (w : I → Y) (hv : ∀ i,R (v i) (w i))
    (e : Expr I) (h k : H) (z : X) (he : Run T v e h k z)
    (j : K) (hj : Q h j) : ∃ l c,Run U w e j l c ∧ Q k l ∧ R z c := by
  induction he generalizing j with
  | atom i h => exact ⟨j,w i,Run.atom i j,hj,hv i⟩
  | @join p q h k l m x y z hp hq ht ihp ihq =>
    obtain ⟨a,u,ha,hka,hxu⟩ := ihp j hj
    obtain ⟨b,v',hb,hlb,hyv⟩ := ihq a hka
    obtain ⟨c,w',hc,hmc,hzw⟩ := (hm l b x u y v' hlb hxu hyv).1 m z ht
    exact ⟨c,w',Run.join ha hb hc,hmc,hzw⟩

theorem match_run_backward (T : H → X → X → H → X → Prop)
    (U : K → Y → Y → K → Y → Prop)
    (R : X → Y → Prop) (Q : H → K → Prop) (hm : Match T U R Q)
    (v : I → X) (w : I → Y) (hv : ∀ i,R (v i) (w i))
    (e : Expr I) (j l : K) (c : Y) (he : Run U w e j l c)
    (h : H) (hj : Q h j) : ∃ k z,Run T v e h k z ∧ Q k l ∧ R z c :=
  match_run U T _ _ (match_reverse T U R Q hm) w v hv e j l c he h hj

theorem matched_observed (T : H → X → X → H → X → Prop)
    (U : K → Y → Y → K → Y → Prop) (r : X → A) (s : Y → A)
    (R : X → Y → Prop) (Q : H → K → Prop) (hm : Match T U R Q)
    (hr : ∀ x y,R x y → r x=s y)
    (v : I → X) (w : I → Y) (hv : ∀ i,R (v i) (w i))
    (e : Expr I) (h : H) (j : K) (hj : Q h j) (a : A) :
    (∃ k z,Run T v e h k z ∧ r z=a) ↔
    (∃ l c,Run U w e j l c ∧ s c=a) := by
  constructor
  · rintro ⟨k,z,he,hz⟩
    obtain ⟨l,c,hc,_,hrc⟩ := match_run T U R Q hm v w hv e h k z he j hj
    exact ⟨l,c,hc,(hr z c hrc).symm.trans hz⟩
  · rintro ⟨l,c,he,hc⟩
    obtain ⟨k,z,hz,_,hrz⟩ := match_run_backward T U R Q hm v w hv e j l c he h hj
    exact ⟨k,z,hz,(hr z c hrz).trans hc⟩
end General

def joins {I : Type*} : Expr I → Nat
  | .atom _ => 0
  | .join p q => joins p + joins q + 1

def spend {X : Type*} (op : X → X → X) (h : Nat) (x y : X) (k : Nat) (z : X) : Prop :=
  h=k+1 ∧ z=op x y

theorem spend_balance {I X : Type*} (op : X → X → X) (v : I → X)
    (e : Expr I) (h k : Nat) (z : X) (he : Run (spend op) v e h k z) :
    h=k+joins e := by
  induction he with
  | atom i h => simp [joins]
  | join hp hq ht ihp ihq =>
    have hh := ht.1
    simp only [joins]
    omega

theorem spend_complete {I X : Type*} (op : X → X → X) (v : I → X)
    (e : Expr I) (k : Nat) :
    Run (spend op) v e (k+joins e) k (eval op v e) := by
  induction e generalizing k with
  | atom i => exact Run.atom i k
  | join p q ihp ihq =>
    have hp := ihp (k+1+joins q)
    have hq := ihq (k+1)
    have ht : spend op (k+1) (eval op v p) (eval op v q) k
        (op (eval op v p) (eval op v q)) := ⟨rfl,rfl⟩
    have h := Run.join hp hq ht
    have he : k+1+joins q+joins p=k+joins (.join p q) := by
      simp only [joins]
      omega
    rw [he] at h
    exact h

theorem spend_iff {I X : Type*} (op : X → X → X) (v : I → X)
    (e : Expr I) (h k : Nat) (z : X) :
    Run (spend op) v e h k z ↔ h=k+joins e ∧ z=eval op v e := by
  constructor
  · intro he
    refine ⟨spend_balance op v e h k z he,?_⟩
    induction he with
    | atom i h => rfl
    | join hp hq ht ihp ihq =>
      exact ht.2.trans (congrArg₂ op ihp ihq)
  · rintro ⟨rfl,rfl⟩
    exact spend_complete op v e k

theorem budget_iff {I X : Type*} (op : X → X → X) (v : I → X)
    (e : Expr I) (h : Nat) : (∃ k z,Run (spend op) v e h k z) ↔ joins e≤h := by
  constructor
  · rintro ⟨k,z,he⟩
    have hh := spend_balance op v e h k z he
    omega
  · intro hh
    refine ⟨h-joins e,eval op v e,(spend_iff op v e h _ _).mpr ⟨?_,rfl⟩⟩
    omega

theorem spend_erased_total {X : Type*} (op : X → X → X) (x y z : X) :
    Erased (spend op) x y z ↔ z=op x y := by
  constructor
  · rintro ⟨h,k,he⟩
    exact he.2
  · intro he
    exact ⟨1,0,rfl,he⟩

theorem erased_exact {X : Type*} (op : X → X → X) :
    OperativeEquivalence.Exact (Erased (spend op)) id (fun a b c => c=op a b) := by
  intro x y a
  constructor
  · rintro ⟨z,hz,rfl⟩
    exact (spend_erased_total op x y z).mp hz
  · intro h
    exact ⟨a,(spend_erased_total op x y a).mpr h,rfl⟩

theorem local_exact_global_failure :
    let op := OperativeMathematics.xor
    let v : Unit → Bool := fun _ => false
    let e : Expr Unit := .join (.join (.atom ()) (.atom ())) (.atom ())
    Realizes (Erased (spend op)) v e false ∧
      ¬ ∃ k z,Run (spend op) v e 1 k z := by
  dsimp
  constructor
  · exact Realizes.join
      (Realizes.join (Realizes.atom ()) (Realizes.atom ()) ⟨1,0,rfl,rfl⟩)
      (Realizes.atom ()) ⟨1,0,rfl,rfl⟩
  · intro h
    have hh := (budget_iff _ _ _ _).mp h
    change 2≤1 at hh
    omega

#print axioms erase_run
#print axioms sound_run
#print axioms match_reverse
#print axioms match_run
#print axioms match_run_backward
#print axioms matched_observed
#print axioms spend_balance
#print axioms spend_complete
#print axioms spend_iff
#print axioms budget_iff
#print axioms spend_erased_total
#print axioms erased_exact
#print axioms local_exact_global_failure
-- A chosen asymmetric renewal/withdrawal example. The left input
-- determines the operation's effect on the shared reserve; XOR read remains.
def feedback (h : Nat) (x y : Bool) (k : Nat) (z : Bool) : Prop :=
  z=OperativeMathematics.xor x y ∧
    (if x then k=h+1 else h=k+1)

def renew : Expr Bool := .join (.atom true) (.atom false)
def consume : Expr Bool := .join (.atom false) (.atom true)
def valuation (b : Bool) : Bool := b

theorem renew_zero :
    Run feedback valuation renew 0 1 true := by
  exact Run.join (Run.atom true 0) (Run.atom false 0) ⟨rfl,rfl⟩

theorem consume_one :
    Run feedback valuation consume 1 0 true := by
  exact Run.join (Run.atom false 1) (Run.atom true 1) ⟨rfl,rfl⟩

theorem consume_zero_impossible : ¬ ∃ k z,Run feedback valuation consume 0 k z := by
  rintro ⟨k,z,he⟩
  unfold consume at he
  cases he with
  | join hp hq ht =>
    cases hp
    cases hq
    have hh := ht.2
    change 0=k+1 at hh
    omega

theorem renewal_first :
    Run feedback valuation (.join renew consume) 0 1 false := by
  exact Run.join renew_zero consume_one ⟨rfl,rfl⟩

theorem consumption_first_impossible :
    ¬ ∃ k z,Run feedback valuation (.join consume renew) 0 k z := by
  rintro ⟨k,z,he⟩
  cases he with
  | join hp hq ht =>
    exact consume_zero_impossible ⟨_,_,hp⟩

theorem same_abstract_value :
    eval OperativeMathematics.xor valuation (.join renew consume) =
    eval OperativeMathematics.xor valuation (.join consume renew) := by rfl

theorem feedback_erased (x y z : Bool) :
    Erased feedback x y z ↔ z=OperativeMathematics.xor x y := by
  constructor
  · rintro ⟨h,k,he⟩
    exact he.1
  · intro he
    cases x
    · exact ⟨1,0,he,rfl⟩
    · exact ⟨0,1,he,rfl⟩

#print axioms renew_zero
#print axioms consume_one
#print axioms consume_zero_impossible
#print axioms renewal_first
#print axioms consumption_first_impossible
#print axioms same_abstract_value
#print axioms feedback_erased

end GTRCM.SharedOperation
