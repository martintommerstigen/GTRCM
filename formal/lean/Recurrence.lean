import Lean

namespace GTRCM

-- Counts, not primitive physical quantities.
def spectralBound (a b : Int) : Prop :=
  (a - b)^2 ≤ a + b

theorem systemA : spectralBound 3 2 := by
  unfold spectralBound
  decide

theorem systemB : ¬ spectralBound 4 1 := by
  unfold spectralBound
  decide

theorem equalBranching : (3 : Int) + 2 = 4 + 1 := by
  decide

-- b: edges leaving a ball; v: new vertices; d: maximal degree.
-- q and p: positive rational gap certificate p/q, with the
-- factor 2*d absorbed into q in the recurrence below.
theorem boundary_to_growth (g d s b v : Nat)
    (hb : g * s ≤ 2 * b)
    (hd : b ≤ d * v) :
    g * s ≤ 2 * (d * v) := by
  omega

-- The expansion inequality without division or rounding.
theorem one_step (p q s v : Nat)
    (h : p * s ≤ q * v) :
    (q + p) * s ≤ q * (s + v) := by
  rw [Nat.add_mul, Nat.mul_add]
  omega

-- A finite-horizon multiplicative lower bound. The hypothesis is
-- intentionally restricted to the steps for which it is justified.
theorem finite_growth (V : Nat → Nat) (p q n : Nat)
    (h : ∀ k, k < n → (q + p) * V k ≤ q * V (k+1)) :
    (q + p)^n * V 0 ≤ q^n * V n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hp : ∀ k, k < n → (q + p) * V k ≤ q * V (k+1) := by
      intro k hk
      exact h k (by omega)
    have hh := ih hp
    calc
      (q + p)^(n+1) * V 0 =
          (q + p) * ((q + p)^n * V 0) := by
            simp [Nat.pow_succ, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
      _ ≤ (q + p) * (q^n * V n) := Nat.mul_le_mul_left _ hh
      _ = q^n * ((q + p) * V n) := by
            simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
      _ ≤ q^n * (q * V (n+1)) :=
            Nat.mul_le_mul_left _ (h n (by omega))
      _ = q^(n+1) * V (n+1) := by
            simp [Nat.pow_succ, Nat.mul_assoc]

-- If the gap assumption stops at half the graph, it must not be
-- reused outside that range. This lemma exposes that obligation.
theorem finite_growth_below_half (V : Nat → Nat) (p q N n : Nat)
    (half : ∀ k, k < n → 2 * V k ≤ N)
    (localStep : ∀ k, 2 * V k ≤ N →
        (q + p) * V k ≤ q * V (k+1)) :
    (q + p)^n * V 0 ≤ q^n * V n := by
  apply finite_growth
  intro k hk
  exact localStep k (half k hk)

-- A lower bound for six-regular graphs from a rational certificate.
-- Ramanujan bound 6 - 2√5 > 3/2, since 5 < (9/4)^2.
theorem rational_gap_certificate : (5 : Nat) * 16 < 81 := by decide

#print axioms systemA
#print axioms systemB
#print axioms equalBranching
#print axioms boundary_to_growth
#print axioms one_step
#print axioms finite_growth
#print axioms finite_growth_below_half
#print axioms rational_gap_certificate

-- Matrix action is represented explicitly, not assumed by naming.
def symAction (a b : Int) (v : Int × Int) : Int × Int :=
  (a * v.1 + b * v.2, b * v.1 + a * v.2)

theorem eigenPlus (a b : Int) :
    symAction a b (1, 1) = (a + b, a + b) := by
  apply Prod.ext <;> simp [symAction] <;> omega

theorem eigenMinus (a b : Int) :
    symAction a b (1, -1) = (a - b, -(a - b)) := by
  apply Prod.ext <;> simp [symAction, Int.sub_eq_add_neg] <;> omega

-- A finite volume sequence saturating at N = 2.
def saturatedVolume : Nat → Nat
  | 0 => 1
  | _ + 1 => 2

theorem saturated_local :
    ∀ k : Nat, 2 * saturatedVolume k ≤ 2 →
      (1 + 1) * saturatedVolume k ≤ 1 * saturatedVolume (k+1) := by
  intro k hk
  cases k with
  | zero => decide
  | succ k => simp [saturatedVolume] at hk

theorem saturated_no_unconditional_growth :
    ¬ ((1 + 1 : Nat)^2 * saturatedVolume 0 ≤
      1^2 * saturatedVolume 2) := by
  decide

#print axioms eigenPlus
#print axioms eigenMinus
#print axioms saturated_local
#print axioms saturated_no_unconditional_growth

end GTRCM
