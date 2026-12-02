import GTRCM.JointChange
namespace GTRCM.ConstraintCochange
open GTRCM.JointChange

-- h is a represented compatibility profile, not an external selector.
abbrev S := Bool × (Bool × Bool)
abbrev dx (p q : Bool × Bool) : Bool := p.1 != q.1
abbrev dr (p q : Bool × Bool) : Bool := rel p != rel q

def advance (mode : Bool) (s t : S) : Prop :=
  step s.1 s.2 t.2 ∧ t.1 = (dx s.2 t.2 != mode)

def One (mode : Bool) (s : S) (p : Bool × Bool) : Prop :=
  ∃ t : S, advance mode s t ∧ t.2 = p

def Two (mode : Bool) (s : S) (p q : Bool × Bool) : Prop :=
  ∃ t u : S, advance mode s t ∧ advance mode t u ∧ t.2=p ∧ u.2=q

theorem one_iff (mode : Bool) (s : S) (p : Bool × Bool) :
    One mode s p ↔ step s.1 s.2 p := by
  constructor
  · rintro ⟨t,ht,hp⟩
    simpa [← hp] using ht.1
  · intro h
    exact ⟨((dx s.2 p != mode),p),⟨h,rfl⟩,rfl⟩

theorem same_one (s : S) (p : Bool × Bool) :
    One false s p ↔ One true s p := by
  rw [one_iff,one_iff]

theorem two_iff (mode : Bool) (s : S) (p q : Bool × Bool) :
    Two mode s p q ↔ step s.1 s.2 p ∧ dr p q = (dx s.2 p != mode) := by
  constructor
  · rintro ⟨⟨h,t⟩,⟨k,u⟩,ht,hu,hp,hq⟩
    change t=p at hp
    change u=q at hq
    subst t
    subst u
    exact ⟨ht.1,hu.1.trans ht.2⟩
  · rintro ⟨hp,hq⟩
    exact ⟨((dx s.2 p != mode),p),((dx p q != mode),q),⟨hp,rfl⟩,⟨hq,rfl⟩,rfl,rfl⟩

theorem mode_identified (mode : Bool) (s : S) (p q : Bool × Bool)
    (h : Two mode s p q) : mode = (dx s.2 p != dr p q) := by
  have hh := ((two_iff mode s p q).mp h).2
  generalize dx s.2 p = a at *
  generalize dr p q = b at *
  cases mode <;> cases a <;> cases b <;> first | rfl | contradiction

theorem no_common_two (s : S) (p q : Bool × Bool) :
    ¬ (Two false s p q ∧ Two true s p q) := by
  rintro ⟨h,k⟩
  have hh := (mode_identified false s p q h).trans (mode_identified true s p q k).symm
  contradiction

theorem left_full (mode : Bool) (s : S) (a : Bool) :
    ∃ t : S, advance mode s t ∧ t.2.1=a := by
  obtain ⟨p,h,hp⟩ := JointChange.left_full s.1 s.2 a
  exact ⟨((dx s.2 p != mode),p),⟨h,rfl⟩,hp⟩

theorem right_full (mode : Bool) (s : S) (b : Bool) :
    ∃ t : S, advance mode s t ∧ t.2.2=b := by
  obtain ⟨p,h,hp⟩ := JointChange.right_full s.1 s.2 b
  exact ⟨((dx s.2 p != mode),p),⟨h,rfl⟩,hp⟩

theorem regime_full (mode : Bool) (s : S) (h : Bool) :
    ∃ t : S, advance mode s t ∧ t.1=h := by
  rcases s with ⟨k,a,b⟩
  cases mode <;> cases k <;> cases a <;> cases b <;> cases h <;>
    first
    | exact ⟨(_,false,false),by unfold advance; decide,rfl⟩
    | exact ⟨(_,false,true),by unfold advance; decide,rfl⟩
    | exact ⟨(_,true,false),by unfold advance; decide,rfl⟩
    | exact ⟨(_,true,true),by unfold advance; decide,rfl⟩

theorem left_traces (s : S) (w : List Bool) :
    Trace (advance false) (fun t => t.2.1) s w ↔
    Trace (advance true) (fun t => t.2.1) s w :=
  trace_blindness _ _ _ (left_full false) (left_full true) s w

theorem right_traces (s : S) (w : List Bool) :
    Trace (advance false) (fun t => t.2.2) s w ↔
    Trace (advance true) (fun t => t.2.2) s w :=
  trace_blindness _ _ _ (right_full false) (right_full true) s w

theorem regime_traces (s : S) (w : List Bool) :
    Trace (advance false) Prod.fst s w ↔
    Trace (advance true) Prod.fst s w :=
  trace_blindness _ _ _ (regime_full false) (regime_full true) s w

theorem regime_change_condition (mode : Bool) (s t : S)
    (h : advance mode s t) : (t.1 != s.1) = (dx s.2 t.2 != (mode != s.1)) := by
  rw [h.2]
  generalize dx s.2 t.2 = a
  cases a <;> cases mode <;> cases s.1 <;> decide

theorem actual_step_no_external_switch (mode : Bool) (s t u : S)
    (h : advance mode s t) (k : advance mode s u) (e : t.2=u.2) : t.1=u.1 := by
  rw [h.2,k.2,e]

theorem same_pair_different_profile (p : Bool × Bool) :
    ¬ (∀ q, One false (false,p) q ↔ One false (true,p) q) := by
  intro h
  have he := (h p).mp ((one_iff false (false,p) p).mpr (by
    rcases p with ⟨a,b⟩
    cases a <;> cases b <;> decide))
  have hn := (one_iff false (true,p) p).mp he
  rcases p with ⟨a,b⟩
  cases a <;> cases b <;> contradiction

#print axioms one_iff
#print axioms same_one
#print axioms two_iff
#print axioms mode_identified
#print axioms no_common_two
#print axioms left_full
#print axioms right_full
#print axioms regime_full
#print axioms left_traces
#print axioms right_traces
#print axioms regime_traces
#print axioms regime_change_condition
#print axioms actual_step_no_external_switch
#print axioms same_pair_different_profile
end GTRCM.ConstraintCochange
