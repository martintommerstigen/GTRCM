import GTRCM.AdaptiveContact
namespace GTRCM
namespace RetainedContact
open BigOperators

noncomputable def gate (q : ℝ) : ℝ := (q^2-1)^2/4
noncomputable def r (X q z : ℝ) : ℝ := z-(2+q)*X
noncomputable def core (X q z v p u : ℝ) : ℝ :=
  (v^2+p^2+u^2+X^2+(r X q z)^2)/2+gate q
noncomputable def stiffness (q : ℝ) : ℝ := 1+(2+q)^2

theorem gate_nonneg (q : ℝ) : 0 ≤ gate q := by unfold gate; positivity
theorem gate_le_core (X q z v p u : ℝ) : gate q ≤ core X q z v p u := by
  unfold core
  nlinarith [sq_nonneg v,sq_nonneg p,sq_nonneg u,sq_nonneg X,sq_nonneg (r X q z)]
theorem separator_energy (X z v p u : ℝ) : 1/4 ≤ core X 0 z v p u := by
  have h := gate_le_core X 0 z v p u
  norm_num [gate] at h
  exact h

theorem remote_excludes_separator (X q z v p u R H : ℝ)
    (he : core X q z v p u+R ≤ H) (hR : H-1/4 < R) : q ≠ 0 := by
  intro h
  subst q
  linarith [separator_energy X z v p u]

theorem no_crossing (q E : ℝ → ℝ) (s t : ℝ) (hst : s ≤ t)
    (hc : Continuous q) (hE : ∀ a ∈ Set.Icc s t, gate (q a) ≤ E a)
    (hB : ∀ a ∈ Set.Icc s t, E a < 1/4) (hs : q s < 0) : q t < 0 := by
  by_contra! ht
  obtain ⟨a,ha,hqa⟩ := intermediate_value_Icc hst hc.continuousOn ⟨hs.le,ht⟩
  have h := hE a ha
  rw [hqa] at h
  norm_num [gate] at h
  linarith [hB a ha]

theorem remote_no_crossing (X q z v p u R : ℝ → ℝ) (H s t : ℝ) (hst : s ≤ t)
    (hc : Continuous q)
    (he : ∀ a ∈ Set.Icc s t, core (X a) (q a) (z a) (v a) (p a) (u a)+R a ≤ H)
    (hR : ∀ a ∈ Set.Icc s t,H-1/4 < R a) (hs : q s < 0) : q t < 0 := by
  apply no_crossing q (fun a => core (X a) (q a) (z a) (v a) (p a) (u a)) s t hst hc
  · intro a _
    exact gate_le_core _ _ _ _ _ _
  · intro a ha
    linarith [he a ha,hR a ha]
  · exact hs

theorem gate_band (q : ℝ) (h : gate q ≤ 1/16) :
    1/2 ≤ q^2 ∧ q^2 ≤ 3/2 := by
  unfold gate at h
  have hh : (q^2-1)^2 ≤ (1/2:ℝ)^2 := by nlinarith only [h]
  have ha := sq_le_sq.mp hh
  rw [abs_of_nonneg (by norm_num : (0:ℝ) ≤ 1/2)] at ha
  have hb := abs_le.mp ha
  constructor <;> linarith only [hb.1,hb.2]

theorem negative_well_range (q : ℝ) (h : gate q ≤ 1/16) (hn : q < 0) :
    -3/2 ≤ q ∧ q ≤ -1/2 := by
  obtain ⟨hl,hu⟩ := gate_band q h
  have h1 : q^2 ≤ (3/2:ℝ)^2 := by nlinarith only [hu]
  have ha := sq_le_sq.mp h1
  rw [abs_of_neg hn,abs_of_nonneg (by norm_num : (0:ℝ) ≤ 3/2)] at ha
  constructor
  · linarith
  · by_contra! hc
    have hh : (-q)^2 ≤ (1/2:ℝ)^2 := (sq_le_sq₀ (by linarith) (by norm_num)).mpr (by linarith [lt_of_not_ge hc])
    nlinarith only [hl,hh]

theorem positive_well_range (q : ℝ) (h : gate q ≤ 1/16) (hp : 0 < q) :
    1/2 ≤ q ∧ q ≤ 3/2 := by
  have hn : gate (-q) ≤ 1/16 := by simpa [gate] using h
  obtain ⟨hl,hu⟩ := negative_well_range (-q) hn (by linarith)
  constructor <;> linarith

theorem robust_response_gap (qL qR : ℝ) (hL : gate qL ≤ 1/16)
    (hR : gate qR ≤ 1/16) (hl : qL < 0) (hr : 0 < qR) :
    4 ≤ stiffness qR-stiffness qL := by
  obtain ⟨a,b⟩ := negative_well_range qL hL hl
  obtain ⟨c,d⟩ := positive_well_range qR hR hr
  have h1 : (2+qL)^2 ≤ (3/2:ℝ)^2 := (sq_le_sq₀ (by linarith) (by norm_num)).mpr (by linarith)
  have h2 : (5/2:ℝ)^2 ≤ (2+qR)^2 := (sq_le_sq₀ (by norm_num) (by linarith)).mpr (by linarith)
  unfold stiffness
  linarith only [h1,h2]

theorem exact_well_responses : stiffness (-1)=2 ∧ stiffness 1=10 := by norm_num [stiffness]

theorem same_relaxed_potential (X q : ℝ) (hq : q^2=1) :
    core X q ((2+q)*X) 0 0 0 = X^2/2 := by
  unfold core r gate
  rw [hq]
  ring

theorem frozen_force_shift (X q z h : ℝ) :
    (-(X+h)+(2+q)*r (X+h) q z)-(-X+(2+q)*r X q z) = -stiffness q*h := by
  unfold r stiffness
  ring

theorem probe_jerk (X q z : ℝ → ℝ) (v p u t : ℝ)
    (hX : HasDerivAt X v t) (hq : HasDerivAt q p t) (hz : HasDerivAt z u t)
    (hX0 : X t=0) (hz0 : z t=0) (hu : u=0) :
    HasDerivAt (fun s => -X s+(2+q s)*r (X s) (q s) (z s))
      (-stiffness (q t)*v) t := by
  have h := hX.neg.add (((hasDerivAt_const t (2:ℝ)).add hq).mul
    (hz.sub (((hasDerivAt_const t (2:ℝ)).add hq).mul hX)))
  convert h using 1
  simp [stiffness,hX0,hz0,hu]
  ring

theorem core_power (X q z v p u f : ℝ) :
    v*(-X+(2+q)*r X q z)+p*(-q*(q^2-1)+X*r X q z+f)+u*(-r X q z)+
    X*v+q*(q^2-1)*p+r X q z*(u-(2+q)*v-X*p)=p*f := by ring

theorem core_derivative (X q z v p u : ℝ → ℝ) (f t : ℝ)
    (hX : HasDerivAt X (v t) t) (hq : HasDerivAt q (p t) t)
    (hz : HasDerivAt z (u t) t)
    (hv : HasDerivAt v (-X t+(2+q t)*r (X t) (q t) (z t)) t)
    (hp : HasDerivAt p (-q t*((q t)^2-1)+X t*r (X t) (q t) (z t)+f) t)
    (hu : HasDerivAt u (-r (X t) (q t) (z t)) t) :
    HasDerivAt (fun s => core (X s) (q s) (z s) (v s) (p s) (u s)) (p t*f) t := by
  have hr := hz.sub (((hasDerivAt_const t (2:ℝ)).add hq).mul hX)
  have hg := (((hq.pow 2).sub_const 1).pow 2).div_const 4
  unfold core gate r
  convert (((((hv.pow 2).add (hp.pow 2)).add (hu.pow 2)).add (hX.pow 2)).add (hr.pow 2)).div_const 2 |>.add hg using 1
  simp [r]
  ring

theorem total_derivative (C R : ℝ → ℝ) (p f t : ℝ)
    (hc : HasDerivAt C (p*f) t) (hr : HasDerivAt R (-p*f) t) :
    HasDerivAt (fun s => C s+R s) 0 t := by simpa using hc.add hr

#print axioms robust_response_gap
#print axioms remote_no_crossing
#print axioms probe_jerk
#print axioms core_derivative
end RetainedContact
end GTRCM
