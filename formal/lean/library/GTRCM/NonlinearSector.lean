import GTRCM.PhysicsGaps
open BigOperators
namespace GTRCM
namespace NonlinearSector

-- Sigrid's local potential with an explicitly chosen nonlinear strain cost.
noncomputable def V4 (κ K g u s z : ℝ) : ℝ :=
  κ*s^2/2+K*z^2/2-g*s*z+u*s^4/4
noncomputable def V6 (κ K g u s z : ℝ) : ℝ :=
  κ*s^2/2+K*z^2/2-g*s*z+u*s^6/6

theorem quartic_square (κ K g u s z a : ℝ) (hK : K ≠ 0)
    (h : g^2/K-κ=u*a^2) :
    V4 κ K g u s z+u*a^4/4 =
      K/2*(z-g*s/K)^2+u/4*(s^2-a^2)^2 := by
  unfold V4
  have hk : κ = g^2/K-u*a^2 := by linarith
  rw [hk]
  field_simp
  ring

theorem sextic_square (κ K g u s z a : ℝ) (hK : K ≠ 0)
    (h : g^2/K-κ=u*a^4) :
    V6 κ K g u s z+u*a^6/3 =
      K/2*(z-g*s/K)^2+u/6*(s^2-a^2)^2*(s^2+2*a^2) := by
  unfold V6
  have hk : κ = g^2/K-u*a^4 := by linarith
  rw [hk]
  field_simp
  ring

theorem quartic_lower (κ K g u s z a : ℝ) (hK : 0<K) (hu : 0<u)
    (h : g^2/K-κ=u*a^2) : -(u*a^4/4) ≤ V4 κ K g u s z := by
  have he := quartic_square κ K g u s z a hK.ne' h
  have hn : 0 ≤ K/2*(z-g*s/K)^2+u/4*(s^2-a^2)^2 := by positivity
  linarith

theorem sextic_lower (κ K g u s z a : ℝ) (hK : 0<K) (hu : 0<u)
    (h : g^2/K-κ=u*a^4) : -(u*a^6/3) ≤ V6 κ K g u s z := by
  have he := sextic_square κ K g u s z a hK.ne' h
  have hn : 0 ≤ K/2*(z-g*s/K)^2+u/6*(s^2-a^2)^2*(s^2+2*a^2) := by positivity
  linarith

theorem quartic_minimizer (κ K g u s a : ℝ) (hK : K ≠ 0)
    (h : g^2/K-κ=u*a^2) (hs : s^2=a^2) :
    V4 κ K g u s (g*s/K) = -(u*a^4/4) := by
  have he := quartic_square κ K g u s (g*s/K) a hK h
  simp [hs] at he
  linarith

theorem sextic_minimizer (κ K g u s a : ℝ) (hK : K ≠ 0)
    (h : g^2/K-κ=u*a^4) (hs : s^2=a^2) :
    V6 κ K g u s (g*s/K) = -(u*a^6/3) := by
  have he := sextic_square κ K g u s (g*s/K) a hK h
  simp [hs] at he
  linarith

-- Two local stabilizations share the entire unbroken quadratic response.
theorem unbroken_same_curvature (κ u v : ℝ) :
    κ+3*u*0^2 = κ+5*v*0^4 := by ring

-- Derivatives of the chosen local strain potentials: tangent coefficients.
theorem quartic_curvature (κ K g u a : ℝ)
    (h : g^2/K-κ=u*a^2) :
    κ+3*u*a^2-g^2/K=2*(g^2/K-κ) := by linarith
theorem sextic_curvature (κ K g u a : ℝ)
    (h : g^2/K-κ=u*a^4) :
    κ+5*u*a^4-g^2/K=4*(g^2/K-κ) := by linarith

theorem curvature_ratio (δ : ℝ) (hd : δ ≠ 0) :
    (4*δ)/(2*δ)=2 := by field_simp; ring

-- Exact normal-mode characteristic polynomial of the two-field Hessian.
theorem mode_polynomial (k K g m ell x : ℝ) :
    (k*ell-x)*(K-m*x)-g^2*ell =
      m*x^2-(m*k*ell+K)*x+(k*K-g^2)*ell := by ring

-- Gauge-free comparison with an internal optical mode K/m.
theorem relative_slope_ratios (δ K m : ℝ) (hd : δ ≠ 0)
    (hK : K ≠ 0) (hm : m ≠ 0) :
    (2*δ/(K/m))/(δ/(K/m))=2 ∧
    (4*δ/(K/m))/(δ/(K/m))=4 := by
  constructor <;> field_simp <;> ring

-- A finite compatible strain pattern attains the local lower bound.
-- This is a two-edge witness, not a generated spatial substrate.
theorem opposite_strains (a : ℝ) :
    (∑ i : Fin 2, (![a,-a] : Fin 2 → ℝ) i)=0 ∧
    ∀ i : Fin 2, ((![a,-a] : Fin 2 → ℝ) i)^2=a^2 := by
  constructor
  · simp [Fin.sum_univ_two]
  · intro i
    fin_cases i <;> simp

-- All finite compatible patterns with each local square fixed minimize the
-- potential, regardless of the order of signs. Degeneracy is not selection.
theorem quartic_pattern_minimum {I : Type*} [Fintype I]
    (κ K g u a : ℝ) (hK : 0<K) (hu : 0<u)
    (h : g^2/K-κ=u*a^2) (s : I → ℝ) (hs : ∀ i, (s i)^2=a^2)
    (t z : I → ℝ) :
    (∑ i,V4 κ K g u (s i) (g*s i/K)) ≤ ∑ i,V4 κ K g u (t i) (z i) := by
  apply Finset.sum_le_sum
  intro i hi
  rw [quartic_minimizer κ K g u (s i) a hK.ne' h (hs i)]
  exact quartic_lower κ K g u (t i) (z i) a hK hu h

#print axioms quartic_pattern_minimum
#print axioms sextic_minimizer
#print axioms relative_slope_ratios
-- Rationalized acoustic eigenvalue divided by the Laplacian eigenvalue.
-- Continuation to ell=0, with no division by ell itself.
noncomputable def softSlope (k K g m ell : ℝ) : ℝ :=
  2*(k*K-g^2)/(m*k*ell+K+Real.sqrt ((m*k*ell-K)^2+4*m*g^2*ell))

theorem softSlope_zero (k K g m : ℝ) (hK : 0<K) :
    softSlope k K g m 0 = k-g^2/K := by
  unfold softSlope
  simp only [mul_zero,zero_add,zero_sub,neg_sq,add_zero,Real.sqrt_sq_eq_abs,
    abs_of_pos hK]
  field_simp
  ring

theorem softSlope_continuous (k K g m : ℝ) (hK : 0<K) :
    ContinuousAt (softSlope k K g m) 0 := by
  unfold softSlope
  apply ContinuousAt.div
  · exact continuousAt_const
  · fun_prop
  · simp only [mul_zero,zero_add,zero_sub,neg_sq,add_zero,Real.sqrt_sq_eq_abs,
      abs_of_pos hK]
    positivity

theorem softSlope_limit (k K g m : ℝ) (hK : 0<K) :
    Filter.Tendsto (softSlope k K g m) (nhds 0) (nhds (k-g^2/K)) := by
  have h := softSlope_continuous k K g m hK
  rw [← softSlope_zero k K g m hK]
  exact h

#print axioms softSlope_limit

end NonlinearSector
end GTRCM
