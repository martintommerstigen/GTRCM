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
-- The hidden response evolves with the same dynamics, coupled to the
-- retained comparison. The following is the exact driven recurrence.
open BigOperators
theorem driven_recurrence {X Y : Type*} [AddCommGroup X]
    (D : X →+ X) (C : Y → X) (u : ℕ → X) (y : ℕ → Y)
    (h : ∀ n,u (n+1)=D (u n)+C (y n)) (n : ℕ) :
    u n = (D^[n]) (u 0) +
      ∑ k ∈ Finset.range n,(D^[n-1-k]) (C (y k)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [h n,ih,map_add,map_sum,Finset.sum_range_succ]
    rw [Function.iterate_succ_apply']
    have he : (∑ k ∈ Finset.range n,D ((D^[n-1-k]) (C (y k)))) =
        ∑ k ∈ Finset.range n,(D^[n+1-1-k]) (C (y k)) := by
      apply Finset.sum_congr rfl
      intro k hk
      have hkn := Finset.mem_range.mp hk
      have eq : n+1-1-k=(n-1-k)+1 := by omega
      rw [eq,Function.iterate_succ_apply']
    rw [he]
    simp
    abel

-- Exact finite memory kernel for a coupled two-block linear law.
-- u(0) is present preparation; terms involving y(k) are an analytic
-- expansion, not a second physical storage of the historical states.
theorem projected_memory {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (A : Y →+ Y) (B : X →+ Y) (C : Y →+ X) (D : X →+ X)
    (u : ℕ → X) (y : ℕ → Y)
    (hy : ∀ n,y (n+1)=A (y n)+B (u n))
    (hu : ∀ n,u (n+1)=D (u n)+C (y n)) (n : ℕ) :
    y (n+1)=A (y n)+B ((D^[n]) (u 0))+
      ∑ k ∈ Finset.range n,B ((D^[n-1-k]) (C (y k))) := by
  rw [hy n,driven_recurrence D C u y hu n,map_add,map_sum]
  abel

#print axioms driven_recurrence
#print axioms projected_memory

end ScaleMemory
end GTRCM
