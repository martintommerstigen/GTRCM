import GTRCM.MutualCalibration
namespace GTRCM.KilogramComparison
-- Values in tenths of a microgram, from BIPM 2026 Tables 1–3.
-- This verifies arithmetic and conditional interval tests, NOT the measurements.
theorem nrc_ptb_gaps :
    (-34:ℤ)-(-399)=365 ∧ (38:ℤ)-(-463)=501 ∧ (95:ℤ)-(-185)=280 := by norm_num
theorem zero_covariance_two_sigma :
    (365:ℤ)^2 > 4*(118^2+128^2) ∧
    (501:ℤ)^2 > 4*(112^2+142^2) ∧
    (280:ℤ)^2 < 4*(118^2+137^2) := by norm_num
theorem no_covariance_independent_two_sigma_exclusion :
    (365:ℤ) ≤ 2*(118+128) ∧ (501:ℤ) ≤ 2*(112+142) ∧
    (280:ℤ) ≤ 2*(118+137) := by norm_num
theorem covariance_bound (u v c : ℝ) (h : -u*v ≤ c) :
    u^2+v^2-2*c ≤ (u+v)^2 := by nlinarith
theorem mean_reference :
    ((-188:ℚ)-152-107)/3 = -149 := by norm_num
theorem consensus_adjustment :
    (-70:ℤ)-50 = -120 ∧ (-149:ℤ)-(-120) = -29 := by norm_num
#print axioms nrc_ptb_gaps
#print axioms zero_covariance_two_sigma
#print axioms no_covariance_independent_two_sigma_exclusion
#print axioms covariance_bound
#print axioms mean_reference
#print axioms consensus_adjustment
end GTRCM.KilogramComparison
