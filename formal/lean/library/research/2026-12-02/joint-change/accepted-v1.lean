import GTRCM.SituatedConstraint
namespace GTRCM
namespace JointChange

-- T is a stipulated relation of local comparisons, not a global
-- dynamics or an enumeration of physical reality. A,B are aspects.
def Joint {A B : Type*} (T : A × B → A × B → Prop)
    (u : A × A) (v : B × B) : Prop :=
  T (u.1,v.1) (u.2,v.2)

theorem joint_change_exclusion {A B : Type*}
    (T : A × B → A × B → Prop) (a a' c c' : A) (b b' d d' : B)
    (h : T (a,b) (a',b')) (k : T (c,d) (c',d'))
    (hn : ¬ T (a,d) (a',d')) :
    ¬ SituatedConstraint.Rectangular (Joint T) := by
  apply SituatedConstraint.obstruction_excludes_rectangle
  exact ⟨(a,a'),(c,c'),(b,b'),(d,d'),h,k,hn⟩

-- A joint invariant can force a change in one aspect whenever a
-- particular other aspect changes, without requiring either fixed.
theorem coupled_change {A B C : Type*}
    (f : A → C) (g : B → C) (a a' : A) (b b' : B)
    (h : f a=g b) (k : f a'=g b') :
    f a≠f a' ↔ g b≠g b' := by
  rw [h,k]

theorem unilateral_excluded {A B C : Type*}
    (f : A → C) (g : B → C) (a a' : A) (b b' : B)
    (h : f a=g b) (k : f a'=g b') (ha : f a≠f a') :
    b≠b' := by
  intro hb
  exact ((coupled_change f g a a' b b' h k).mp ha) (congrArg g hb)

-- Local traces of one represented aspect. No imposed action or
-- clock: each extension requires a common transition witness.
inductive Trace {X A : Type*} (T : X → X → Prop) (read : X → A) :
    X → List A → Prop
  | nil (s : X) : Trace T read s []
  | cons {s t : X} {w : List A} : T s t → Trace T read t w →
      Trace T read s (read t::w)

theorem full_trace {X A : Type*} (T : X → X → Prop) (read : X → A)
    (h : ∀ s a,∃ t,T s t ∧ read t=a) (s : X) (w : List A) :
    Trace T read s w := by
  induction w generalizing s with
  | nil => exact Trace.nil s
  | cons a w ih =>
    obtain ⟨t,ht,he⟩ := h s a
    rw [← he]
    exact Trace.cons ht (ih t)

theorem trace_blindness {X A : Type*} (T U : X → X → Prop) (read : X → A)
    (ht : ∀ s a,∃ t,T s t ∧ read t=a)
    (hu : ∀ s a,∃ t,U s t ∧ read t=a) (s : X) (w : List A) :
    Trace T read s w ↔ Trace U read s w :=
  ⟨fun _ => full_trace U read hu s w,fun _ => full_trace T read ht s w⟩

-- Relative parity is a chosen represented joint distinction.
abbrev rel (s : Bool × Bool) : Bool := s.1 != s.2
abbrev step (h : Bool) (s t : Bool × Bool) : Prop :=
  (rel s != rel t)=h

theorem reversible (h : Bool) (s t : Bool × Bool) :
    step h s t ↔ step h t s := by
  rcases s with ⟨a,b⟩
  rcases t with ⟨c,d⟩
  cases h <;> cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem left_full (h : Bool) (s : Bool × Bool) (x : Bool) :
    ∃ t,step h s t ∧ t.1=x := by
  rcases s with ⟨a,b⟩
  cases h <;> cases a <;> cases b <;> cases x <;>
    first | exact ⟨(_,false),by decide,rfl⟩ | exact ⟨(_,true),by decide,rfl⟩

theorem right_full (h : Bool) (s : Bool × Bool) (y : Bool) :
    ∃ t,step h s t ∧ t.2=y := by
  rcases s with ⟨a,b⟩
  cases h <;> cases a <;> cases b <;> cases y <;>
    first | exact ⟨(false,_),by decide,rfl⟩ | exact ⟨(true,_),by decide,rfl⟩

theorem no_first (h : Bool) (s : Bool × Bool) :
    ∃ t,step h t s := by
  obtain ⟨t,ht,_⟩ := left_full h s false
  exact ⟨t,(reversible h s t).mp ht⟩

theorem same_left_traces (s : Bool × Bool) (w : List Bool) :
    Trace (step false) Prod.fst s w ↔ Trace (step true) Prod.fst s w :=
  trace_blindness _ _ _ (left_full false) (left_full true) s w

theorem same_right_traces (s : Bool × Bool) (w : List Bool) :
    Trace (step false) Prod.snd s w ↔ Trace (step true) Prod.snd s w :=
  trace_blindness _ _ _ (right_full false) (right_full true) s w

theorem invariant_vs_change (s t : Bool × Bool) :
    (step false s t ↔ rel s=rel t) ∧
    (step true s t ↔ rel s≠rel t) := by
  rcases s with ⟨a,b⟩
  rcases t with ⟨c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem no_common_transition (s t : Bool × Bool) :
    ¬ (step false s t ∧ step true s t) := by
  rintro ⟨h,k⟩
  exact ((invariant_vs_change s t).2.mp k) ((invariant_vs_change s t).1.mp h)

theorem fixed_relative_excludes_single_change (a b c : Bool)
    (h : step false (a,b) (c,b)) : a=c := by
  cases a <;> cases b <;> cases c <;> simp_all [step,rel]

theorem change_relative_requires_single_change (a b c d : Bool)
    (h : step true (a,b) (c,d)) :
    (a≠c ∧ b=d) ∨ (a=c ∧ b≠d) := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp_all [step,rel]

-- Joint response of the two comparison aspects separates the
-- models in one transition despite all-depth single-aspect alias.
theorem singleton_trace {X : Type*} (T : X → X → Prop)
    (s t : X) (h : Trace T id s [t]) : T s t := by
  cases h with
  | cons ht _ => exact ht

theorem joint_distinguishes (s : Bool × Bool) :
    ∃ t,Trace (step false) id s [t] ∧ ¬ Trace (step true) id s [t] := by
  have hs : step false s s := by
    rcases s with ⟨a,b⟩
    cases a <;> cases b <;> decide
  refine ⟨s,Trace.cons hs (Trace.nil s),?_⟩
  intro h
  exact no_common_transition s s ⟨hs,singleton_trace _ _ _ h⟩

#print axioms joint_change_exclusion
#print axioms coupled_change
#print axioms unilateral_excluded
#print axioms full_trace
#print axioms trace_blindness
#print axioms reversible
#print axioms left_full
#print axioms right_full
#print axioms no_first
#print axioms same_left_traces
#print axioms same_right_traces
#print axioms invariant_vs_change
#print axioms no_common_transition
#print axioms fixed_relative_excludes_single_change
#print axioms change_relative_requires_single_change
#print axioms singleton_trace
#print axioms joint_distinguishes

end JointChange
end GTRCM
