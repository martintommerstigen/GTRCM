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
    have hh : (-q)^2 ≤ (1/2:ℝ)^2 := (sq_le_sq₀ (by linarith) (by norm_num)).mpr (by linarith [hc])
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


theorem gate_even (q : ℝ) : gate (-q)=gate q := by simp [gate]

theorem remote_positive_no_return (X q z v p u R : ℝ → ℝ) (H s t : ℝ) (hst : s ≤ t)
    (hc : Continuous q)
    (he : ∀ a ∈ Set.Icc s t, core (X a) (q a) (z a) (v a) (p a) (u a)+R a ≤ H)
    (hR : ∀ a ∈ Set.Icc s t,H-1/4 < R a) (hs : 0 < q s) : 0 < q t := by
  have h := no_crossing (fun a => -q a)
    (fun a => core (X a) (q a) (z a) (v a) (p a) (u a)) s t hst hc.neg
    (fun a _ => by rw [gate_even]; exact gate_le_core _ _ _ _ _ _)
    (fun a ha => by linarith [he a ha,hR a ha]) (by change -q s < 0; linarith)
  change -q t < 0 at h
  linarith

theorem probe_jerk_gap (qL qR v : ℝ) (hL : gate qL ≤ 1/16)
    (hR : gate qR ≤ 1/16) (hl : qL < 0) (hr : 0 < qR) (hv : 0 ≤ v) :
    4*v ≤ (-stiffness qL*v)-(-stiffness qR*v) := by
  have h := mul_le_mul_of_nonneg_right (robust_response_gap qL qR hL hR hl hr) hv
  linarith only [h,mul_sub (stiffness qR) (stiffness qL) v,
    sub_mul (stiffness qR) (stiffness qL) v]

theorem region_derivative (n : ℕ) (k : ℝ) (q p : ℕ → ℝ → ℝ)
    (X z v u : ℝ → ℝ) (t : ℝ)
    (hq : ∀ i ≤ n,HasDerivAt (q i) (p i t) t)
    (hX : HasDerivAt X (v t) t) (hz : HasDerivAt z (u t) t)
    (hv : HasDerivAt v (-X t+(2+q 0 t)*r (X t) (q 0 t) (z t)) t)
    (hp0 : HasDerivAt (p 0) (-q 0 t*((q 0 t)^2-1)+X t*r (X t) (q 0 t) (z t)+
        PhaseTransport.tension k (fun j => q j t) 0) t)
    (hu : HasDerivAt u (-r (X t) (q 0 t) (z t)) t)
    (hp : ∀ i < n, HasDerivAt (p (i+1))
      (PhaseTransport.tension k (fun j => q j t) (i+1)-
       PhaseTransport.tension k (fun j => q j t) i) t) :
    HasDerivAt (fun s => core (X s) (q 0 s) (z s) (v s) (p 0 s) (u s)+
      PhaseTransport.chainEnergy n k (fun i => q i s) (fun i => p i s))
      (-PhaseTransport.flux k (fun i => q i t) (fun i => p i t) n) t := by
  convert (core_derivative X (q 0) z v (p 0) u
    (PhaseTransport.tension k (fun j => q j t) 0) t hX (hq 0 (Nat.zero_le n)) hz hv hp0 hu).add
    (PhaseTransport.chain_derivative n k q p t hq hp) using 1
  unfold PhaseTransport.flux
  ring

theorem closed_region_derivative (n : ℕ) (k : ℝ) (q p : ℕ → ℝ → ℝ)
    (X z v u : ℝ → ℝ) (t : ℝ)
    (hq : ∀ i ≤ n,HasDerivAt (q i) (p i t) t)
    (hX : HasDerivAt X (v t) t) (hz : HasDerivAt z (u t) t)
    (hv : HasDerivAt v (-X t+(2+q 0 t)*r (X t) (q 0 t) (z t)) t)
    (hp0 : HasDerivAt (p 0) (-q 0 t*((q 0 t)^2-1)+X t*r (X t) (q 0 t) (z t)+
        PhaseTransport.tension k (fun j => q j t) 0) t)
    (hu : HasDerivAt u (-r (X t) (q 0 t) (z t)) t)
    (hp : ∀ i < n, HasDerivAt (p (i+1))
      (PhaseTransport.tension k (fun j => q j t) (i+1)-
       PhaseTransport.tension k (fun j => q j t) i) t)
    (hend : q (n+1) t=q n t) :
    HasDerivAt (fun s => core (X s) (q 0 s) (z s) (v s) (p 0 s) (u s)+
      PhaseTransport.chainEnergy n k (fun i => q i s) (fun i => p i s)) 0 t := by
  have h := region_derivative n k q p X z v u t hq hX hz hv hp0 hu hp
  rw [PhaseTransport.closed_flux_zero k (fun i => q i t) (fun i => p i t) n hend,neg_zero] at h
  exact h

-- Finite energy bounds the boundary power even during reconfiguration.
theorem flux_budget (p d k H : ℝ) (hk : 0 ≤ k)
    (he : (p^2+k*d^2)/2 ≤ H) :
    |p*(k*d)| ≤ Real.sqrt k*H := by
  let a := Real.sqrt k
  have ha : 0 ≤ a := Real.sqrt_nonneg _
  have ha2 : a^2=k := Real.sq_sqrt hk
  have h : 2*|p| * |a*d| ≤ p^2+(a*d)^2 := by
    nlinarith [sq_nonneg (|p|-|a*d|),sq_abs p,sq_abs (a*d)]
  have hh : |p| * |a*d| ≤ H := by
    rw [mul_pow,ha2] at h
    linarith
  have hm := mul_le_mul_of_nonneg_left hh ha
  calc
    |p*(k*d)| = a*(|p| * |a*d|) := by
      rw [← ha2,abs_mul,abs_mul,abs_mul,abs_of_nonneg ha,abs_of_nonneg (sq_nonneg a)]
      ring
    _ ≤ _ := hm



-- A single measured energy margin plus a derivative bound suffices
-- for a whole interval; no assumption of monotonic outgoing energy.
theorem remote_energy_lower (R J : ℝ → ℝ) (s t C : ℝ)
    (hR : ∀ a ∈ Set.Icc s t,HasDerivAt R (J a) a)
    (hJ : ∀ a ∈ Set.Icc s t,|J a| ≤ C) :
    ∀ a ∈ Set.Icc s t,R s-C*(a-s) ≤ R a := by
  intro a ha
  have h := norm_image_sub_le_of_norm_deriv_le_segment'
    (fun x hx => (hR x hx).hasDerivWithinAt)
    (fun x hx => by simpa [Real.norm_eq_abs] using hJ x ⟨hx.1,hx.2.le⟩) a ha
  rw [Real.norm_eq_abs] at h
  have hh := (abs_le.mp h).1
  linarith only [hh]

theorem positive_retention_window (X q z v p u R J : ℝ → ℝ) (H C s t : ℝ)
    (hst : s ≤ t) (hC : 0 ≤ C) (hc : Continuous q)
    (he : ∀ a ∈ Set.Icc s t, core (X a) (q a) (z a) (v a) (p a) (u a)+R a ≤ H)
    (hR : ∀ a ∈ Set.Icc s t,HasDerivAt R (J a) a)
    (hJ : ∀ a ∈ Set.Icc s t,|J a| ≤ C)
    (hm : H-1/4+C*(t-s) < R s) (hs : 0 < q s) :
    0 < q t := by
  apply remote_positive_no_return X q z v p u R H s t hst hc he _ hs
  intro a ha
  have h := remote_energy_lower R J s t C hR hJ a ha
  have hh := mul_le_mul_of_nonneg_left (sub_le_sub_right ha.2 s) hC
  linarith only [h,hh,hm]

theorem chain_retention_window (X q z v p u R d : ℝ → ℝ) (H k s t : ℝ)
    (hst : s ≤ t) (hk : 0 ≤ k) (hH : 0 ≤ H) (hc : Continuous q)
    (he : ∀ a ∈ Set.Icc s t,core (X a) (q a) (z a) (v a) (p a) (u a)+R a ≤ H)
    (hR : ∀ a ∈ Set.Icc s t,HasDerivAt R (-(p a*(k*d a))) a)
    (hbudget : ∀ a ∈ Set.Icc s t,((p a)^2+k*(d a)^2)/2 ≤ H)
    (hm : H-1/4+Real.sqrt k*H*(t-s) < R s) (hs : 0 < q s) :
    0 < q t := by
  apply positive_retention_window X q z v p u R (fun a => -(p a*(k*d a))) H
    (Real.sqrt k*H) s t hst (mul_nonneg (Real.sqrt_nonneg _) hH) hc he hR _ hm hs
  intro a ha
  rw [abs_neg]
  exact flux_budget (p a) (d a) k H hk (hbudget a ha)



-- An operational infinitesimal-time probe at an arbitrary state.
-- The compared preparations have the same X,q,z,p,u, differing only in v.
noncomputable def jerk (X q z v p u : ℝ) : ℝ :=
  -stiffness q*v+(2+q)*u+p*(z-2*(2+q)*X)

theorem general_probe_jerk (X q z : ℝ → ℝ) (v p u t : ℝ)
    (hX : HasDerivAt X v t) (hq : HasDerivAt q p t) (hz : HasDerivAt z u t) :
    HasDerivAt (fun s => -X s+(2+q s)*r (X s) (q s) (z s))
      (jerk (X t) (q t) (z t) v p u) t := by
  have h := hX.neg.add (((hasDerivAt_const t (2:ℝ)).add hq).mul
    (hz.sub (((hasDerivAt_const t (2:ℝ)).add hq).mul hX)))
  convert h using 1
  simp [jerk,stiffness,r]
  ring

theorem differential_probe (X q z v p u h : ℝ) :
    jerk X q z (v+h) p u-jerk X q z v p u = -stiffness q*h := by
  unfold jerk
  ring

theorem probe_energy_cost (X q z v p u h : ℝ) :
    core X q z (v+h) p u-core X q z v p u=v*h+h^2/2 := by
  unfold core
  ring

theorem probe_preserves_low_gate_energy (X q z v p u R H h : ℝ)
    (hH : core X q z v p u+R ≤ H) (hR : 0 ≤ R)
    (hbudget : H+v*h+h^2/2 ≤ 1/16) :
    gate q ≤ 1/16 := by
  have hc := gate_le_core X q z (v+h) p u
  have hd := probe_energy_cost X q z v p u h
  linarith only [hc,hd,hH,hR,hbudget]



theorem core_gate_kinetic_le (X q z v p u : ℝ) :
    p^2/2 ≤ core X q z v p u := by
  unfold core
  linarith [sq_nonneg v,sq_nonneg u,sq_nonneg X,sq_nonneg (r X q z),gate_nonneg q]

theorem chain_contact_budget (n : ℕ) (k H X z v u : ℝ) (q p : ℕ → ℝ)
    (hn : 0 < n) (hk : 0 ≤ k)
    (he : core X (q 0) z v (p 0) u+PhaseTransport.chainEnergy n k q p ≤ H) :
    ((p 0)^2+k*(q 1-q 0)^2)/2 ≤ H := by
  have h1 := core_gate_kinetic_le X (q 0) z v (p 0) u
  have h2 : PhaseTransport.edgeEnergy k (q 0) (q 1) (p 1) ≤ PhaseTransport.chainEnergy n k q p := by
    unfold PhaseTransport.chainEnergy
    exact Finset.single_le_sum (f := fun i => PhaseTransport.edgeEnergy k (q i) (q (i+1)) (p (i+1)))
      (fun i _ => PhaseTransport.edge_nonnegative k _ _ _ hk) (Finset.mem_range.mpr hn)
  unfold PhaseTransport.edgeEnergy at h2
  linarith [sq_nonneg (p 1)]

-- Direct specialization to a closed finite chain. The boundary-power
-- assumption is now derived from the actual finite-chain equations.
theorem actual_chain_retention_window (n : ℕ) (k H s t : ℝ)
    (q p : ℕ → ℝ → ℝ) (X z v u : ℝ → ℝ)
    (hn : 0 < n) (hk : 0 ≤ k) (hH : 0 ≤ H) (hst : s ≤ t)
    (hc : Continuous (q 0))
    (hq : ∀ a ∈ Set.Icc s t,∀ i ≤ n,HasDerivAt (q i) (p i a) a)
    (hp : ∀ a ∈ Set.Icc s t,∀ i < n,HasDerivAt (p (i+1))
      (PhaseTransport.tension k (fun j => q j a) (i+1)-
       PhaseTransport.tension k (fun j => q j a) i) a)
    (hend : ∀ a ∈ Set.Icc s t,q (n+1) a=q n a)
    (he : ∀ a ∈ Set.Icc s t,core (X a) (q 0 a) (z a) (v a) (p 0 a) (u a)+
       PhaseTransport.chainEnergy n k (fun i => q i a) (fun i => p i a) ≤ H)
    (hm : H-1/4+Real.sqrt k*H*(t-s) <
       PhaseTransport.chainEnergy n k (fun i => q i s) (fun i => p i s))
    (hs : 0 < q 0 s) : 0 < q 0 t := by
  let R : ℝ → ℝ := fun a => PhaseTransport.chainEnergy n k (fun i => q i a) (fun i => p i a)
  apply chain_retention_window X (q 0) z v (p 0) u R (fun a => q 1 a-q 0 a)
    H k s t hst hk hH hc he _ _ hm hs
  · intro a ha
    have h := PhaseTransport.chain_derivative n k q p a (hq a ha) (hp a ha)
    rw [PhaseTransport.closed_flux_zero k (fun i => q i a) (fun i => p i a) n (hend a ha),sub_zero] at h
    simpa [R,PhaseTransport.flux,PhaseTransport.tension,neg_mul] using h
  · intro a ha
    exact chain_contact_budget n k H (X a) (z a) (v a) (u a)
      (fun i => q i a) (fun i => p i a) hn hk (he a ha)


#print axioms gate_nonneg
#print axioms gate_le_core
#print axioms separator_energy
#print axioms remote_excludes_separator
#print axioms no_crossing
#print axioms remote_no_crossing
#print axioms gate_band
#print axioms negative_well_range
#print axioms positive_well_range
#print axioms robust_response_gap
#print axioms exact_well_responses
#print axioms same_relaxed_potential
#print axioms frozen_force_shift
#print axioms probe_jerk
#print axioms core_power
#print axioms core_derivative
#print axioms total_derivative
#print axioms gate_even
#print axioms remote_positive_no_return
#print axioms probe_jerk_gap
#print axioms region_derivative
#print axioms closed_region_derivative
#print axioms flux_budget
#print axioms remote_energy_lower
#print axioms positive_retention_window
#print axioms chain_retention_window
#print axioms general_probe_jerk
#print axioms differential_probe
#print axioms probe_energy_cost
#print axioms probe_preserves_low_gate_energy
#print axioms core_gate_kinetic_le
#print axioms chain_contact_budget
#print axioms actual_chain_retention_window

end RetainedContact
end GTRCM
