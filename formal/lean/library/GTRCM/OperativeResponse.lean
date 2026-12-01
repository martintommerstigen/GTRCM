import GTRCM.ContactDirection
namespace GTRCM
namespace OperativeResponse

-- Tuva's already derived SRG source responses, u = exp(-4t).
-- Algebra valid on 0 < u < 1, without choosing a calibrated time.
noncomputable def plusResp (a u : ℝ) : ℝ :=
  1/4+(1/2+a/2)*u+(5/4-a/2)*u^2
noncomputable def minusResp (a u : ℝ) : ℝ :=
  (1-a/2)*u+(1+a/2)*u^2

noncomputable def witness (P M : ℝ) : ℝ := 8*P-7*M-2

theorem common_sum (a u : ℝ) :
    plusResp a u + minusResp a u = 1/4+3*u/2+9*u^2/4 := by
  unfold plusResp minusResp
  ring

theorem witness_factor (a u : ℝ) :
    witness (plusResp a u) (minusResp a u) = (15*a/2-3)*u*(1-u) := by
  unfold witness plusResp minusResp
  ring

theorem shrikhande_negative (u : ℝ) (hu : 0<u) (hv : u<1) :
    witness (plusResp 0 u) (minusResp 0 u)<0 := by
  rw [witness_factor]
  have h : 0<u*(1-u) := mul_pos hu (sub_pos.mpr hv)
  nlinarith

theorem rook_positive (u : ℝ) (hu : 0<u) (hv : u<1) :
    0<witness (plusResp 1 u) (minusResp 1 u) := by
  rw [witness_factor]
  have h : 0<u*(1-u) := mul_pos hu (sub_pos.mpr hv)
  nlinarith

theorem uncalibrated_pair_distinct (u v : ℝ) (hu : 0<u) (hu1 : u<1)
    (hv : 0<v) (hv1 : v<1) :
    (plusResp 0 u,minusResp 0 u) ≠ (plusResp 1 v,minusResp 1 v) := by
  intro h
  have he := congrArg (fun p : ℝ × ℝ => witness p.1 p.2) h
  change witness (plusResp 0 u) (minusResp 0 u) = witness (plusResp 1 v) (minusResp 1 v) at he
  linarith [shrikhande_negative u hu hu1,rook_positive v hv hv1]

theorem endpoint_blind :
    (plusResp 0 0,minusResp 0 0)=(plusResp 1 0,minusResp 1 0) ∧
    (plusResp 0 1,minusResp 0 1)=(plusResp 1 1,minusResp 1 1) := by
  norm_num [plusResp,minusResp]

theorem asynchronous_false_signs :
    witness (plusResp 0 (9/10)) (minusResp 0 (1/10))>0 ∧
    witness (plusResp 1 (1/10)) (minusResp 1 (9/10))<0 := by
  norm_num [witness,plusResp,minusResp]

theorem measurement_error_guard (P M dP dM eP eM : ℝ)
    (hp : |dP|≤eP) (hm : |dM|≤eM) :
    |witness (P+dP) (M+dM)-witness P M|≤8*eP+7*eM := by
  have h1 := abs_le.mp hp
  have h2 := abs_le.mp hm
  rw [abs_le]
  unfold witness
  constructor <;> linarith

#print axioms uncalibrated_pair_distinct
#print axioms asynchronous_false_signs
#print axioms measurement_error_guard
end OperativeResponse
end GTRCM
