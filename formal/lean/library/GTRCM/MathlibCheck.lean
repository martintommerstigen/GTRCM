import Mathlib

namespace GTRCM

theorem real_volume_growth (d g s b v : ℝ)
    (hboundary : g * s ≤ 2 * b)
    (hdegree : b ≤ d * v) :
    g * s ≤ 2 * d * v := by
  linarith

#print axioms real_volume_growth

end GTRCM
