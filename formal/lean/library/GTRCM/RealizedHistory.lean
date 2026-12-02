import GTRCM.OriginOrder
namespace GTRCM
namespace RealizedHistory
open ConsequenceExclusion

-- A list is a representation of a local witnessed segment, not
-- an archive stored in nature or a global chronology of existence.
inductive Runs {X E : Type*} (R : E → X → X → Prop) : X → List E → X → Prop
  | nil (x : X) : Runs R x [] x
  | cons {x y z : X} {e : E} {w : List E} :
      R e x y → Runs R y w z → Runs R x (e::w) z

theorem runs_append {X E : Type*} (R : E → X → X → Prop)
    {x y z : X} {u v : List E}
    (hu : Runs R x u y) (hv : Runs R y v z) :
    Runs R x (u++v) z := by
  induction hu with
  | nil => exact hv
  | cons hr _ ih => exact Runs.cons hr (ih hv)

theorem occurs_in_extension {E : Type*} (e : E) (u v : List E)
    (h : e∈u) : e∈u++v := List.mem_append.mpr (Or.inl h)

theorem actual_segment_excludes_no_event {X E : Type*}
    (R : E → X → X → Prop) (e : E) {x y z : X} {u v : List E}
    (hu : Runs R x u y) (hv : Runs R y v z) (he : e∈u) :
    Runs R x (u++v) z ∧ ¬ (e∉u++v) :=
  ⟨runs_append R hu hv,fun h => h (occurs_in_extension e u v he)⟩

def AnyReach {X E : Type*} (R : E → X → X → Prop) (x y : X) : Prop :=
  ∃ w,Runs R x w y

def EventReach {X E : Type*} (R : E → X → X → Prop) (e : E) (x y : X) : Prop :=
  ∃ w,Runs R x w y ∧ e∈w

def AvoidReach {X E : Type*} (R : E → X → X → Prop) (e : E) (x y : X) : Prop :=
  ∃ w,Runs R x w y ∧ e∉w

theorem event_reach_factor {X E : Type*} (R : E → X → X → Prop)
    (e : E) (x z : X) :
    EventReach R e x z ↔
      ∃ a b,AnyReach R x a ∧ R e a b ∧ AnyReach R b z := by
  constructor
  · rintro ⟨w,hw,he⟩
    induction hw with
    | nil => simp at he
    | @cons x y z d w hr ht ih =>
      rw [List.mem_cons] at he
      rcases he with h|h
      · subst d
        exact ⟨x,y,⟨[],Runs.nil x⟩,hr,⟨w,ht⟩⟩
      · obtain ⟨a,b,⟨u,hu⟩,hab,hbz⟩ := ih h
        exact ⟨a,b,⟨d::u,Runs.cons hr hu⟩,hab,hbz⟩
  · rintro ⟨a,b,⟨u,hu⟩,hr,⟨v,hv⟩⟩
    exact ⟨u++e::v,runs_append R hu (Runs.cons hr hv),
      List.mem_append.mpr (Or.inr (List.mem_cons_self ..))⟩

theorem event_reach_closed {X E : Type*} (R : E → X → X → Prop)
    (e : E) {x y z : X} (h : EventReach R e x y) (k : AnyReach R y z) :
    EventReach R e x z := by
  obtain ⟨u,hu,he⟩ := h
  obtain ⟨v,hv⟩ := k
  exact ⟨u++v,runs_append R hu hv,occurs_in_extension e u v he⟩

-- A known event is an independently justified reconstruction condition.
-- Avoiding the event and satisfying the endpoint are not sufficient.
theorem event_condition_excludes_avoidance {E : Type*} (e : E)
    (C : List E → Prop) (h : ∀ w,C w → e∈w) :
    ¬ ∃ w,C w ∧ e∉w := by
  rintro ⟨w,hw,hn⟩
  exact hn (h w hw)

-- Exact present-endpoint discrimination criterion; not a proof of
-- historical occurrence from mere present observation.
theorem endpoint_separates_iff {X E : Type*}
    (R : E → X → X → Prop) (e : E) (x : X) :
    (∃ P : X → Prop, (∀ y,EventReach R e x y → P y) ∧
      (∀ y,AvoidReach R e x y → ¬ P y)) ↔
    ¬ ∃ y,EventReach R e x y ∧ AvoidReach R e x y := by
  constructor
  · rintro ⟨P,hp,hq⟩ ⟨y,hy,hz⟩
    exact hq y hz (hp y hy)
  · intro h
    exact ⟨EventReach R e x,fun _ he => he,fun y ha he => h ⟨y,he,ha⟩⟩

-- If a sound event-conditioned consequence is invariant, every
-- continuation is subject to it, independent of a retained record.
theorem invariant_along_runs {X E : Type*} (R : E → X → X → Prop)
    (P : X → Prop) (h : ∀ e x y,R e x y → P x → P y)
    {x y : X} {w : List E} (hr : Runs R x w y) (hp : P x) : P y := by
  induction hr with
  | nil => exact hp
  | cons he _ ih => exact ih (h _ _ _ he hp)

theorem event_forces_invariant {X E : Type*} (R : E → X → X → Prop)
    (e : E) (P : X → Prop)
    (he : ∀ x y,R e x y → P y)
    (hi : ∀ d x y,R d x y → P x → P y)
    {x y : X} (hr : EventReach R e x y) : P y := by
  obtain ⟨a,b,_,hab,⟨w,hw⟩⟩ := (event_reach_factor R e x y).mp hr
  exact invariant_along_runs R P hi hw (he a b hab)

-- Independent physical consequence premises needed to exclude a
-- future continuation, not just membership of a historical event.
theorem event_excludes_future {X E : Type*} (R : E → X → X → Prop)
    (e : E) (P : X → Prop)
    (he : ∀ x y,R e x y → P y)
    (hi : ∀ d x y,R d x y → P x → P y)
    {x y : X} (hr : EventReach R e x y) : ¬ ¬ P y :=
  fun hn => hn (event_forces_invariant R e P he hi hr)

-- Reversible return example: the event was part of the witnessed
-- segment, even though the endpoint is the same as an empty segment.
def toggle (_ : Unit) (x y : Bool) : Prop := y=(!x)

theorem return_with_event :
    EventReach toggle () false false ∧ AvoidReach toggle () false false := by
  exact ⟨⟨[(),()],Runs.cons (y:=true) rfl (Runs.cons rfl (Runs.nil false)),
    List.mem_cons_self ..⟩,⟨[],Runs.nil false,by simp⟩⟩

theorem no_endpoint_reconstruction :
    ¬ ∃ P : Bool → Prop,(∀ y,EventReach toggle () false y → P y) ∧
      (∀ y,AvoidReach toggle () false y → ¬ P y) := by
  intro h
  exact (endpoint_separates_iff toggle () false).mp h
    ⟨false,return_with_event⟩

#print axioms runs_append
#print axioms occurs_in_extension
#print axioms actual_segment_excludes_no_event
#print axioms event_reach_factor
#print axioms event_reach_closed
#print axioms event_condition_excludes_avoidance
#print axioms endpoint_separates_iff
#print axioms invariant_along_runs
#print axioms event_forces_invariant
#print axioms event_excludes_future
#print axioms return_with_event
#print axioms no_endpoint_reconstruction

end RealizedHistory
end GTRCM
