import GTRCM.SpectralInertia
namespace GTRCM
namespace ScaleMemory

-- Chosen additive representations and comparison maps, not a finest
-- physical scale or universal carrier. Defect measures failed closure.
def defect {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (F : X →+ X) (G : Y →+ Y) (x : X) : Y :=
  P (F x) - G (P x)

theorem nested_defect {X Y Z : Type*}
    [AddCommGroup X] [AddCommGroup Y] [AddCommGroup Z]
    (P : X →+ Y) (Q : Y →+ Z) (F : X →+ X)
    (G : Y →+ Y) (H : Z →+ Z) (x : X) :
    defect (Q.comp P) F H x =
      Q (defect P F G x) + defect Q G H (P x) := by
  simp [defect, map_sub]
  abel

theorem defect_difference {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (F : X →+ X) (G : Y →+ Y) (x y : X) :
    defect P F G x - defect P F G y = defect P F G (x-y) := by
  simp [defect,map_sub]
  abel

-- Same accessible preparation, different continuation: independent
-- of which autonomous effective dynamics was proposed.
theorem hidden_witness {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (F : X →+ X) (G : Y →+ Y)
    (x y : X) (h : P x=P y) :
    defect P F G x-defect P F G y=P (F x)-P (F y) := by
  simp [defect,h]
  abel

theorem no_autonomous_step {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (F : X →+ X) (x y : X)
    (h : P x=P y) (hn : P (F x)≠P (F y)) :
    ¬ ∃ G : Y → Y, ∀ z,P (F z)=G (P z) := by
  rintro ⟨G,hG⟩
  exact hn (by rw [hG,hG,h])

-- A chosen lift of the retained comparison. The hidden component
-- is a difference in the current representation, not stored time.
def remainder {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (L : Y →+ X) (x : X) : X := x-L (P x)

theorem remainder_invisible {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (L : Y →+ X) (h : ∀ y,P (L y)=y) (x : X) :
    P (remainder P L x)=0 := by simp [remainder,map_sub,h]

theorem split_current {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (L : Y →+ X) (x : X) :
    L (P x)+remainder P L x=x := by unfold remainder; abel

theorem hidden_drives_defect {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (L : Y →+ X) (F : X →+ X) (x : X) :
    defect P F (P.comp (F.comp L)) x=P (F (remainder P L x)) := by
  simp [defect,remainder,map_sub]

-- Exact two-block recurrence, for an arbitrary represented additive
-- dynamics. Repeated application yields the discrete memory kernel.
theorem projected_step {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (L : Y →+ X) (F : X →+ X) (x : X) :
    P (F x)=P (F (L (P x)))+P (F (remainder P L x)) := by
  simp [remainder,map_sub]
  abel

theorem hidden_step {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (P : X →+ Y) (L : Y →+ X) (F : X →+ X) (x : X) :
    remainder P L (F x)=
      remainder P L (F (L (P x)))+remainder P L (F (remainder P L x)) := by
  simp [remainder,map_sub]
  abel

-- Exact cancellation can hide a finer closure defect at a coarser
-- scale. Conversely two exact local intertwining identities compose.
theorem exact_nested {X Y Z : Type*}
    [AddCommGroup X] [AddCommGroup Y] [AddCommGroup Z]
    (P : X →+ Y) (Q : Y →+ Z) (F : X →+ X)
    (G : Y →+ Y) (H : Z →+ Z)
    (hP : ∀ x,defect P F G x=0) (hQ : ∀ y,defect Q G H y=0) (x : X) :
    defect (Q.comp P) F H x=0 := by
  rw [nested_defect P Q F G H x,hP,hQ,map_zero,add_zero]

#print axioms nested_defect
#print axioms no_autonomous_step
#print axioms hidden_drives_defect
#print axioms hidden_step
end ScaleMemory
end GTRCM
