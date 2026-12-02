import GTRCM.MutualCalibration
namespace GTRCM.QuantumComparison

-- j,r,q: normalized actual Josephson, Hall, charge-transfer factors.
-- P is an independent electrical triangle residual plus one.
-- B is the normalized product of squared Josephson and Hall factors.
-- S is a separately established charge transfer factor.
-- These are algebraic identifiability statements, not natural laws.

theorem qmt_only_alias (a : ℝ) (ha : a ≠ 0) :
    a * (1/a) * 1 = 1 := by
  field_simp

theorem two_products_alias (a : ℝ) (ha : a ≠ 0) :
    a * (1/a^2) * a = 1 ∧ a^2 * (1/a^2) = 1 := by
  constructor
  · field_simp
    ring
  · field_simp

theorem independent_recovery (j r q P B S : ℝ)
    (hj : j ≠ 0) (hr : r ≠ 0) (hq : q ≠ 0)
    (hP : P = j*r*q) (hB : B = j^2*r) (hS : S = q) :
    j = B*S/P ∧ r = P^2/(B*S^2) := by
  rw [hP,hB,hS]
  constructor
  · field_simp
    ring
  · field_simp
    ring

-- Kibble's force and velocity modes require matched coupling.
-- If the coupling changes, the inferred weight is biased by the ratio.
theorem two_mode (Gf Gv I v U W : ℝ)
    (hv : v ≠ 0) (hG : Gf ≠ 0)
    (hf : W = Gf*I) (hu : U = Gv*v) :
    U*I/v = (Gv/Gf)*W := by
  rw [hf,hu]
  field_simp
  ring

-- NIST 2022 reported deviations in tenths of parts per billion.
theorem nist_deviations :
    (215:ℤ)^2 < 4*128^2 ∧
    (26:ℤ)^2 < 4*200^2 ∧
    (37:ℤ)^2 < 4*144^2 := by norm_num

#print axioms qmt_only_alias
#print axioms two_products_alias
#print axioms independent_recovery
#print axioms two_mode
#print axioms nist_deviations
end GTRCM.QuantumComparison
