import GTRCM.ExcitationStress

namespace GTRCM
namespace ContactDirection

-- Separate the availability of a contact from its represented update.
def guarded {X : Type*} (g : X → Bool) (f : X → X) (x : X) : Option X :=
  if g x then some (f x) else none

def twoStep {X : Type*} (g h : X → Bool) (f k : X → X) (x : X) : Option X :=
  (guarded g f x).bind (guarded h k)

def allowedTwo {X : Type*} (g h : X → Bool) (f : X → X) (x : X) : Bool :=
  g x && h (f x)

theorem twoStep_eq {X : Type*} (g h : X → Bool) (f k : X → X) (x : X) :
    twoStep g h f k x =
      if allowedTwo g h f x then some (k (f x)) else none := by
  cases hg : g x <;> cases hh : h (f x) <;> simp [twoStep,guarded,allowedTwo,hg,hh]

theorem both_orders_same_endpoint {X : Type*} (g h : X → Bool) (f k : X → X)
    (x u v : X) (hc : k (f x)=f (k x))
    (hu : twoStep g h f k x=some u) (hv : twoStep h g k f x=some v) : u=v := by
  rw [twoStep_eq] at hu hv
  split at hu <;> split at hv <;> simp_all

theorem order_difference_iff_access {X : Type*} (g h : X → Bool)
    (f k : X → X) (x : X) (hc : k (f x)=f (k x)) :
    twoStep g h f k x ≠ twoStep h g k f x ↔
      allowedTwo g h f x ≠ allowedTwo h g k x := by
  rw [twoStep_eq,twoStep_eq,hc]
  cases ha : allowedTwo g h f x <;> cases hb : allowedTwo h g k x <;> simp

-- Binary asynchronous update, arbitrary guard. This theorem covers
-- the exact AB6 family without assuming its particular totalistic rule.
def flip {I : Type*} [DecidableEq I] (i : I) (x : I → Bool) : I → Bool :=
  fun j => if j=i then !x j else x j

theorem flip_involution {I : Type*} [DecidableEq I] (i : I) (x : I → Bool) :
    flip i (flip i x)=x := by
  funext j
  by_cases h : j=i <;> simp [flip,h]

theorem flips_commute {I : Type*} [DecidableEq I] (i j : I) (x : I → Bool) :
    flip j (flip i x)=flip i (flip j x) := by
  funext a
  by_cases h : i=j
  · subst j
    rfl
  · have hn : j≠i := Ne.symm h
    by_cases ha : a=i
    · subst a
      simp [flip,h]
    · by_cases hb : a=j
      · subst a
        simp [flip,hn]
      · simp [flip,ha,hb]

theorem guarded_flips_order_iff {I : Type*} [DecidableEq I]
    (g : I → (I → Bool) → Bool) (i j : I) (x : I → Bool) :
    twoStep (g i) (g j) (flip i) (flip j) x ≠
      twoStep (g j) (g i) (flip j) (flip i) x ↔
    allowedTwo (g i) (g j) (flip i) x ≠ allowedTwo (g j) (g i) (flip j) x :=
  order_difference_iff_access _ _ _ _ _ (flips_commute i j x)

theorem guarded_flips_same_endpoint {I : Type*} [DecidableEq I]
    (g : I → (I → Bool) → Bool) (i j : I) (x u v : I → Bool)
    (hu : twoStep (g i) (g j) (flip i) (flip j) x=some u)
    (hv : twoStep (g j) (g i) (flip j) (flip i) x=some v) : u=v :=
  both_orders_same_endpoint _ _ _ _ _ _ _ (flips_commute i j x) hu hv

-- Kime R71: exact contact flows in an already represented 3-coordinate
-- carrier. The coefficient may depend on a held-fixed preparation s.
abbrev Point := ℝ × ℝ × ℝ

noncomputable def A (k a : ℝ) (p : Point) : Point :=
  (p.1+a,p.2.1,p.2.2-k*a*p.2.1/2)
noncomputable def B (k b : ℝ) (p : Point) : Point :=
  (p.1,p.2.1+b,p.2.2+k*b*p.1/2)

theorem A_inverse (k a : ℝ) (p : Point) : A k (-a) (A k a p)=p := by
  rcases p with ⟨x,y,z⟩
  simp [A,Prod.mk.injEq]
  ring

theorem B_inverse (k b : ℝ) (p : Point) : B k (-b) (B k b p)=p := by
  rcases p with ⟨x,y,z⟩
  simp [B,Prod.mk.injEq]
  ring

theorem contact_order (k a b : ℝ) (p : Point) :
    (B k b (A k a p)).2.2-(A k a (B k b p)).2.2=k*a*b := by
  simp [A,B]
  ring

noncomputable def loop (k a b : ℝ) (p : Point) : Point :=
  B k (-b) (A k (-a) (B k b (A k a p)))

theorem contact_loop (k a b : ℝ) (p : Point) :
    loop k a b p=(p.1,p.2.1,p.2.2+k*a*b) := by
  simp [loop,A,B,Prod.mk.injEq]
  ring

theorem loop_fixed_iff (k a b : ℝ) (p : Point) :
    loop k a b p=p ↔ k*a*b=0 := by
  rw [contact_loop]
  constructor
  · intro h
    have he := congrArg (fun q : Point => q.2.2) h
    change p.2.2+k*a*b=p.2.2 at he
    linarith
  · intro h
    rw [h,add_zero]

theorem reverse_loop_shift (k a b : ℝ) (p : Point) :
    loop k (-a) b (loop k a b p)=p := by
  rw [contact_loop,contact_loop]
  simp [Prod.mk.injEq]

-- New algebraic direction relative to the direct tangent span.
-- The bracket vector is (0,0,k), and the first two components of
-- the two direct directions are independent by construction.
theorem bracket_outside_direct_span (k x y : ℝ) (hk : k≠0) :
    ¬ ∃ u v : ℝ, u=0 ∧ v=0 ∧
      u*(-k*y/2)+v*(k*x/2)=k := by
  rintro ⟨u,v,hu,hv,h⟩
  rw [hu,hv] at h
  simp at h
  exact hk h.symm

-- The coarse observation of a loop returns, yet a calibrated linear
-- read of the fibre can register it. Its physical existence is extra.
theorem loop_observation (k a b c : ℝ) (p : Point) :
    (loop k a b p).1=p.1 ∧ (loop k a b p).2.1=p.2.1 ∧
      c*(loop k a b p).2.2-c*p.2.2=c*k*a*b := by
  rw [contact_loop]
  refine ⟨rfl,rfl,?_⟩
  ring

theorem closed_state_no_new_guard {X I : Type*} (g : X → I → Bool)
    (x y : X) (h : y=x) : g y=g x := by rw [h]

-- A phase-dependent coefficient only gives a conditional change of
-- access: it is not a derivation of the phase law or carrier.
theorem held_phase_comparison (κ : ℝ → ℝ) (s₀ s₁ a b : ℝ) (p : Point)
    (h₀ : κ s₀=0) (h₁ : κ s₁≠0) (ha : a≠0) (hb : b≠0) :
    loop (κ s₀) a b p=p ∧ loop (κ s₁) a b p≠p := by
  constructor
  · rw [loop_fixed_iff,h₀]
    simp
  · intro h
    exact (mul_ne_zero (mul_ne_zero h₁ ha) hb) ((loop_fixed_iff _ _ _ _).mp h)

#print axioms guarded_flips_order_iff
#print axioms contact_loop
#print axioms held_phase_comparison
end ContactDirection
end GTRCM
