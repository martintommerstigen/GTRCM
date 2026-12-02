import GTRCM.ConstraintCochange

namespace GTRCM.OperativeMathematics

section General
variable {X A : Type*}

def Sound (T : X → X → X → Prop) (read : X → A) (op : A → A → A) : Prop :=
  ∀ x y z, T x y z → read z = op (read x) (read y)

def Available (T : X → X → X → Prop) (read : X → A) (a b c : A) : Prop :=
  ∃ x y z, T x y z ∧ read x=a ∧ read y=b ∧ read z=c

def Left (T : X → X → X → Prop) (x y z w : X) : Prop :=
  ∃ u, T x y u ∧ T u z w

def Right (T : X → X → X → Prop) (x y z w : X) : Prop :=
  ∃ u, T y z u ∧ T x u w

-- Mathematical equality is a consequence of sound realized comparisons.
theorem left_sound (T : X → X → X → Prop) (read : X → A) (op : A → A → A)
    (hs : Sound T read op) (x y z w : X) (h : Left T x y z w) :
    read w=op (op (read x) (read y)) (read z) := by
  obtain ⟨u,hu,hw⟩ := h
  rw [hs _ _ _ hw,hs _ _ _ hu]

theorem right_sound (T : X → X → X → Prop) (read : X → A) (op : A → A → A)
    (hs : Sound T read op) (x y z w : X) (h : Right T x y z w) :
    read w=op (read x) (op (read y) (read z)) := by
  obtain ⟨u,hu,hw⟩ := h
  rw [hs _ _ _ hw,hs _ _ _ hu]

theorem associative_read (T : X → X → X → Prop) (read : X → A) (op : A → A → A)
    (hs : Sound T read op) (ha : ∀ a b c,op (op a b) c=op a (op b c))
    (x y z w v : X) (hl : Left T x y z w) (hr : Right T x y z v) :
    read w=read v := by
  rw [left_sound T read op hs x y z w hl,right_sound T read op hs x y z v hr,ha]

-- The actual intermediate outcome must also be a possible next input.
theorem left_exists_iff (T : X → X → X → Prop) (x y z : X) :
    (∃ w,Left T x y z w) ↔ ∃ u,T x y u ∧ ∃ w,T u z w := by
  constructor
  · rintro ⟨w,u,hu,hw⟩
    exact ⟨u,hu,w,hw⟩
  · rintro ⟨u,hu,w,hw⟩
    exact ⟨w,u,hu,hw⟩

theorem right_exists_iff (T : X → X → X → Prop) (x y z : X) :
    (∃ w,Right T x y z w) ↔ ∃ u,T y z u ∧ ∃ w,T x u w := by
  constructor
  · rintro ⟨w,u,hu,hw⟩
    exact ⟨u,hu,w,hw⟩
  · rintro ⟨u,hu,w,hw⟩
    exact ⟨w,u,hu,hw⟩

theorem left_obstruction (T : X → X → X → Prop) (x y z : X)
    (h : ∀ u,T x y u → ¬ ∃ w,T u z w) : ¬ ∃ w,Left T x y z w := by
  rintro ⟨w,u,hu,hw⟩
  exact h u hu ⟨w,hw⟩

-- Exact semantic composition with independently chosen witnesses
-- may splice physically incompatible representatives of a single label.
def SemLeft (T : X → X → X → Prop) (read : X → A) (a b c d : A) : Prop :=
  ∃ e, Available T read a b e ∧ Available T read e c d

def RealLeft (T : X → X → X → Prop) (read : X → A) (a b c d : A) : Prop :=
  ∃ x y z w, Left T x y z w ∧ read x=a ∧ read y=b ∧ read z=c ∧ read w=d

theorem realized_implies_semantic (T : X → X → X → Prop) (read : X → A)
    (a b c d : A) (h : RealLeft T read a b c d) : SemLeft T read a b c d := by
  obtain ⟨x,y,z,w,⟨u,hu,hw⟩,hx,hy,hz,hv⟩ := h
  exact ⟨read u,⟨x,y,u,hu,hx,hy,rfl⟩,⟨u,z,w,hw,rfl,hz,hv⟩⟩

-- Input replacement is a sufficient *extra* operational hypothesis.
theorem semantic_lifts (T : X → X → X → Prop) (read : X → A)
    (replaceLeft : ∀ x x' y z,read x=read x' → T x y z →
      ∃ z',T x' y z' ∧ read z'=read z)
    (a b c d : A) (h : SemLeft T read a b c d) : RealLeft T read a b c d := by
  obtain ⟨e,⟨x,y,u,hu,hx,hy,he⟩,⟨v,z,w,hw,hv,hz,hd⟩⟩ := h
  obtain ⟨w',hw',hread⟩ := replaceLeft v u z w (hv.trans he.symm) hw
  exact ⟨x,y,z,w',⟨u,hu,hw'⟩,hx,hy,hz,hread.trans hd⟩

-- Semantic associativity can be established from all represented triples
-- only if both bracketings have actual witnesses and soundness holds.
theorem infer_associative (T : X → X → X → Prop) (read : X → A) (op : A → A → A)
    (hs : Sound T read op)
    (h : ∀ a b c,∃ x y z w v,read x=a ∧ read y=b ∧ read z=c ∧
      Left T x y z w ∧ Right T x y z v ∧ read w=read v) :
    ∀ a b c, op (op a b) c=op a (op b c) := by
  intro a b c
  obtain ⟨x,y,z,w,v,hx,hy,hz,hl,hr,he⟩ := h a b c
  rw [← hx,← hy,← hz,← left_sound T read op hs x y z w hl,
    ← right_sound T read op hs x y z v hr]
  exact he
end General

-- General expression trees: the chosen actual intermediate consequences
-- must be usable throughout the whole expression, not just pairwise.
inductive Expr (I : Type*) where
  | atom : I → Expr I
  | join : Expr I → Expr I → Expr I

def eval {I A : Type*} (op : A → A → A) (v : I → A) : Expr I → A
  | .atom i => v i
  | .join p q => op (eval op v p) (eval op v q)

inductive Realizes {I X : Type*} (T : X → X → X → Prop) (v : I → X) : Expr I → X → Prop
  | atom (i : I) : Realizes T v (.atom i) (v i)
  | join {p q : Expr I} {x y z : X} :
      Realizes T v p x → Realizes T v q y → T x y z → Realizes T v (.join p q) z

theorem expression_sound {I X A : Type*} (T : X → X → X → Prop)
    (read : X → A) (op : A → A → A) (hs : Sound T read op)
    (v : I → X) (e : Expr I) (z : X) (h : Realizes T v e z) :
    read z=eval op (read ∘ v) e := by
  induction h with
  | atom i => rfl
  | join hp hq ht ihp ihq =>
    exact (hs _ _ _ ht).trans (congrArg₂ op ihp ihq)

theorem expression_closed {I X : Type*} (T : X → X → X → Prop)
    (D : X → Prop) (v : I → X) (hv : ∀ i,D (v i))
    (h : ∀ x y,D x → D y → ∃ z,T x y z ∧ D z)
    (e : Expr I) : ∃ z,Realizes T v e z ∧ D z := by
  induction e with
  | atom i => exact ⟨v i,Realizes.atom i,hv i⟩
  | join p q ihp ihq =>
    obtain ⟨x,hx,dx⟩ := ihp
    obtain ⟨y,hy,dy⟩ := ihq
    obtain ⟨z,hz,dz⟩ := h x y dx dy
    exact ⟨z,Realizes.join hx hy hz,dz⟩

theorem expression_correct_closed {I X A : Type*} (T : X → X → X → Prop)
    (read : X → A) (op : A → A → A) (hs : Sound T read op)
    (D : X → Prop) (v : I → X) (hv : ∀ i,D (v i))
    (h : ∀ x y,D x → D y → ∃ z,T x y z ∧ D z) (e : Expr I) :
    ∃ z,Realizes T v e z ∧ D z ∧ read z=eval op (read ∘ v) e := by
  obtain ⟨z,hz,dz⟩ := expression_closed T D v hv h e
  exact ⟨z,hz,dz,expression_sound T read op hs v e z hz⟩

-- Relabeling concrete witnesses exactly preserves realizability.
theorem transport_expr {I X Y : Type*} (T : X → X → X → Prop)
    (U : Y → Y → Y → Prop) (f : X → Y)
    (hf : ∀ x y z,T x y z → U (f x) (f y) (f z))
    (v : I → X) (e : Expr I) (z : X) (h : Realizes T v e z) :
    Realizes U (f ∘ v) e (f z) := by
  induction h with
  | atom i => exact Realizes.atom i
  | join hp hq ht ihp ihq => exact Realizes.join ihp ihq (hf _ _ _ ht)

theorem transport_expr_exact {I X Y : Type*} (T : X → X → X → Prop)
    (U : Y → Y → Y → Prop) (f : X ≃ Y)
    (hf : ∀ x y z,T x y z ↔ U (f x) (f y) (f z))
    (v : I → X) (e : Expr I) (z : X) :
    Realizes T v e z ↔ Realizes U (f ∘ v) e (f z) := by
  constructor
  · exact transport_expr T U f (fun x y z => (hf x y z).mp) v e z
  · intro h
    have hb : ∀ x y z,U x y z → T (f.symm x) (f.symm y) (f.symm z) := by
      intro x y z hh
      apply (hf _ _ _).mpr
      simpa only [Equiv.apply_symm_apply] using hh
    have he := transport_expr U T f.symm hb (f ∘ v) e (f z) h
    have hv : (f.symm ∘ (f ∘ v))=v := by
      funext i
      exact f.symm_apply_apply (v i)
    rw [hv,Equiv.symm_apply_apply] at he
    exact he

#print axioms expression_sound
#print axioms expression_closed
#print axioms expression_correct_closed
#print axioms transport_expr
#print axioms transport_expr_exact

abbrev Carrier := Bool × Bool
abbrev xor (a b : Bool) : Bool := a != b
def gate (x y z : Carrier) : Prop :=
  x.2=true ∧ z=(xor x.1 y.1,false)

theorem gate_sound : Sound gate Prod.fst xor := by
  intro x y z h
  exact congrArg Prod.fst h.2

theorem xor_associative (a b c : Bool) : xor (xor a b) c=xor a (xor b c) := by
  cases a <;> cases b <;> cases c <;> decide

theorem gate_all_pairs (a b : Bool) : Available gate Prod.fst a b (xor a b) :=
  ⟨(a,true),(b,true),(xor a b,false),⟨rfl,rfl⟩,rfl,rfl,rfl⟩

theorem gate_no_left (x y z : Carrier) : ¬ ∃ w,Left gate x y z w := by
  apply left_obstruction
  intro u hu h
  obtain ⟨w,hw⟩ := h
  have e := congrArg Prod.snd hu.2
  exact Bool.noConfusion (e.symm.trans hw.1)

theorem gate_right (a b c : Bool) :
    Right gate (a,true) (b,true) (c,true) (xor a (xor b c),false) :=
  ⟨(xor b c,false),⟨rfl,rfl⟩,⟨rfl,rfl⟩⟩

theorem gate_sem_left (a b c : Bool) : SemLeft gate Prod.fst a b c (xor (xor a b) c) :=
  ⟨xor a b,gate_all_pairs a b,gate_all_pairs (xor a b) c⟩

theorem gate_real_left_impossible (a b c d : Bool) :
    ¬ RealLeft gate Prod.fst a b c d := by
  rintro ⟨x,y,z,w,h,_,_,_,_⟩
  exact gate_no_left x y z ⟨w,h⟩

theorem same_label_different_access (a b : Bool) :
    (∃ z,gate (a,true) (b,true) z) ∧ ¬ ∃ z,gate (a,false) (b,true) z := by
  refine ⟨⟨(xor a b,false),rfl,rfl⟩,?_⟩
  rintro ⟨z,h⟩
  exact Bool.noConfusion h.1

#print axioms left_sound
#print axioms right_sound
#print axioms associative_read
#print axioms left_exists_iff
#print axioms right_exists_iff
#print axioms left_obstruction
#print axioms realized_implies_semantic
#print axioms semantic_lifts
#print axioms infer_associative
#print axioms gate_sound
#print axioms xor_associative
#print axioms gate_all_pairs
#print axioms gate_no_left
#print axioms gate_right
#print axioms gate_sem_left
#print axioms gate_real_left_impossible
#print axioms same_label_different_access
end GTRCM.OperativeMathematics
