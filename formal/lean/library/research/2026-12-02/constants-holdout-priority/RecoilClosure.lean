import GTRCM.MutualCalibration
namespace GTRCM.RecoilClosure
-- Common factors cancel from the two CODATA observational equations.
theorem cross_closure (r c a b common : ℝ)
    (ha : a ≠ 0) (hb : b ≠ 0)
    (hr : r = common/a) (hc : c = common/b) :
    r*a = c*b := by
  rw [hr,hc]
  field_simp

-- Decimal input central values, with exact rational arithmetic.
def rb : ℚ := 459135925890 / 10^20
def cs : ℚ := 30023694721 / 10^19
def arRb : ℚ := 869091805291 / 10^10
def arCs : ℚ := 1329054519585 / 10^10
theorem residual_bounds :
    (-234:ℚ)/10^11 < rb*arRb/(cs*arCs)-1 ∧
    rb*arRb/(cs*arCs)-1 < (-232:ℚ)/10^11 := by
  norm_num [rb,cs,arRb,arCs]
#print axioms cross_closure
#print axioms residual_bounds
end GTRCM.RecoilClosure
