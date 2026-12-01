import GTRCM.PhaseReservoir
open BigOperators
namespace GTRCM
namespace PhaseTransport

-- Chosen finite nearest-neighbour chain. Index 0 is the core attachment.
noncomputable def tension (k : ℝ) (q : ℕ → ℝ) (i : ℕ) : ℝ :=
  k*(q (i+1)-q i)

noncomputable def edgeEnergy (k a b v : ℝ) : ℝ :=
  (v^2+k*(b-a)^2)/2

noncomputable def flux (k : ℝ) (q v : ℕ → ℝ) (i : ℕ) : ℝ :=
  -v i*tension k q i

noncomputable def chainEnergy (n : ℕ) (k : ℝ) (q v : ℕ → ℝ) : ℝ :=
  ∑ i ∈ Finset.range n, edgeEnergy k (q i) (q (i+1)) (v (i+1))

theorem edge_nonnegative (k a b v : ℝ) (hk : 0 ≤ k) :
    0 ≤ edgeEnergy k a b v := by
  unfold edgeEnergy
  positivity

theorem chain_nonnegative (n : ℕ) (k : ℝ) (q v : ℕ → ℝ) (hk : 0 ≤ k) :
    0 ≤ chainEnergy n k q v := by
  unfold chainEnergy
  exact Finset.sum_nonneg (fun i _ => edge_nonnegative k _ _ _ hk)

theorem chain_minimum (n : ℕ) (k s : ℝ) :
    chainEnergy n k (fun _ => s) (fun _ => 0)=0 := by
  simp [chainEnergy,edgeEnergy]

-- Power balance at a single site, including the left spring in its energy.
theorem edge_derivative (k : ℝ) (q v : ℕ → ℝ → ℝ) (i : ℕ) (t : ℝ)
    (ha : HasDerivAt (q i) (v i t) t)
    (hb : HasDerivAt (q (i+1)) (v (i+1) t) t)
    (hv : HasDerivAt (v (i+1))
       (tension k (fun j => q j t) (i+1)-tension k (fun j => q j t) i) t) :
    HasDerivAt (fun r => edgeEnergy k (q i r) (q (i+1) r) (v (i+1) r))
      (flux k (fun j => q j t) (fun j => v j t) i -
       flux k (fun j => q j t) (fun j => v j t) (i+1)) t := by
  unfold edgeEnergy flux tension
  convert ((hv.pow 2).add (((hb.sub ha).pow 2).const_mul k)).div_const 2 using 1
  unfold tension
  ring

-- Telescope the exact balance over any finite prefix.
theorem telescope_flux (J : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ Finset.range n, (J i-J (i+1)))=J 0-J n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,ih]
    ring

theorem chain_derivative (n : ℕ) (k : ℝ) (q v : ℕ → ℝ → ℝ) (t : ℝ)
    (hq : ∀ i ≤ n, HasDerivAt (q i) (v i t) t)
    (hv : ∀ i < n, HasDerivAt (v (i+1))
       (tension k (fun j => q j t) (i+1)-tension k (fun j => q j t) i) t) :
    HasDerivAt (fun r => chainEnergy n k (fun j => q j r) (fun j => v j r))
      (flux k (fun j => q j t) (fun j => v j t) 0 -
       flux k (fun j => q j t) (fun j => v j t) n) t := by
  unfold chainEnergy
  rw [← telescope_flux (flux k (fun j => q j t) (fun j => v j t)) n]
  exact HasDerivAt.sum (fun i hi =>
    edge_derivative k q v i t (hq i (by have := Finset.mem_range.mp hi; omega))
      (hq (i+1) (by have := Finset.mem_range.mp hi; omega)) (hv i (Finset.mem_range.mp hi)))

-- The same autonomous core is coupled to the first link.
theorem core_derivative (k d : ℝ) (q v : ℕ → ℝ → ℝ)
    (z x vz vx : ℝ → ℝ) (t : ℝ)
    (hs : HasDerivAt (q 0) (v 0 t) t)
    (hz : HasDerivAt z (vz t) t) (hx : HasDerivAt x (vx t) t)
    (hvs : HasDerivAt (v 0) (-AutonomousPhase.gradS d (q 0 t) (z t) (x t)+
      tension k (fun j => q j t) 0) t)
    (hvz : HasDerivAt vz (-AutonomousPhase.gradZ (q 0 t) (z t)) t)
    (hvx : HasDerivAt vx (-AutonomousPhase.gradX (q 0 t) (x t)) t) :
    HasDerivAt (fun r => AutonomousPhase.energy d (q 0 r) (z r) (x r) (v 0 r) (vz r) (vx r))
      (-flux k (fun j => q j t) (fun j => v j t) 0) t := by
  unfold AutonomousPhase.energy flux
  convert ((((hvs.pow 2).add (hvz.pow 2)).add (hvx.pow 2)).div_const 2).add
    (AutonomousPhase.potential_derivative d (q 0) z x t (v 0 t) (vz t) (vx t) hs hz hx) using 1
  ring

-- A region consisting of the core plus the first n links: energy
-- change is boundary flux, not a postulated dissipation term.
theorem region_derivative (n : ℕ) (k d : ℝ) (q v : ℕ → ℝ → ℝ)
    (z x vz vx : ℝ → ℝ) (t : ℝ)
    (hq : ∀ i ≤ n, HasDerivAt (q i) (v i t) t)
    (hz : HasDerivAt z (vz t) t) (hx : HasDerivAt x (vx t) t)
    (hvs : HasDerivAt (v 0) (-AutonomousPhase.gradS d (q 0 t) (z t) (x t)+
      tension k (fun j => q j t) 0) t)
    (hvz : HasDerivAt vz (-AutonomousPhase.gradZ (q 0 t) (z t)) t)
    (hvx : HasDerivAt vx (-AutonomousPhase.gradX (q 0 t) (x t)) t)
    (hv : ∀ i < n, HasDerivAt (v (i+1))
       (tension k (fun j => q j t) (i+1)-tension k (fun j => q j t) i) t) :
    HasDerivAt (fun r =>
      AutonomousPhase.energy d (q 0 r) (z r) (x r) (v 0 r) (vz r) (vx r) +
      chainEnergy n k (fun j => q j r) (fun j => v j r))
      (-flux k (fun j => q j t) (fun j => v j t) n) t := by
  convert (core_derivative k d q v z x vz vx t (hq 0 (Nat.zero_le n)) hz hx hvs hvz hvx).add
    (chain_derivative n k q v t hq hv) using 1
  ring

theorem closed_flux_zero (k : ℝ) (q v : ℕ → ℝ) (n : ℕ)
    (h : q (n+1)=q n) : flux k q v n=0 := by
  simp [flux,tension,h]

-- Same energy-barrier lemma now independent of the specific mechanism
-- of energy storage or transport. E_remote may be only part of a region.
theorem crossing_requires_available_energy (s z x vs vz vx E R : ℝ)
    (hs : s^2=1/6)
    (he : AutonomousPhase.energy (5/36) s z x vs vz vx+R ≤ E) :
    R ≤ E-7/1296 := by
  linarith [AutonomousPhase.barrier_obstruction s z x vs vz vx hs]

theorem no_cross_with_remote_energy
    (s z x vs vz vx remote : ℝ → ℝ) (hs : Continuous s)
    (t₀ t₁ E : ℝ) (ht : t₀ ≤ t₁)
    (hside : (s t₀)^2 < 1/6)
    (he : ∀ t ∈ Set.Icc t₀ t₁,
      AutonomousPhase.energy (5/36) (s t) (z t) (x t) (vs t) (vz t) (vx t)+remote t ≤ E)
    (hr : ∀ t ∈ Set.Icc t₀ t₁, E-7/1296 < remote t) :
    (s t₁)^2 < 1/6 := by
  by_contra hn
  obtain ⟨t,hm,h⟩ := AutonomousPhase.continuous_subbarrier_no_crossing s hs t₀ t₁ ht hside (le_of_not_gt hn)
  have hbound := crossing_requires_available_energy (s t) (z t) (x t) (vs t) (vz t) (vx t) E (remote t) h (he t hm)
  linarith [hr t hm]

theorem no_return_with_remote_energy
    (s z x vs vz vx remote : ℝ → ℝ) (hs : Continuous s)
    (t₀ t₁ E : ℝ) (ht : t₀ ≤ t₁)
    (hside : 1/6 < (s t₀)^2)
    (he : ∀ t ∈ Set.Icc t₀ t₁,
      AutonomousPhase.energy (5/36) (s t) (z t) (x t) (vs t) (vz t) (vx t)+remote t ≤ E)
    (hr : ∀ t ∈ Set.Icc t₀ t₁, E-7/1296 < remote t) :
    1/6 < (s t₁)^2 := by
  by_contra hn
  obtain ⟨t,hm,h⟩ := intermediate_value_Icc' ht (hs.pow 2).continuousOn
    ⟨le_of_not_gt hn,hside.le⟩
  have hbound := crossing_requires_available_energy (s t) (z t) (x t) (vs t) (vz t) (vx t) E (remote t) h (he t hm)
  linarith [hr t hm]

#print axioms region_derivative
#print axioms no_cross_with_remote_energy
#print axioms no_return_with_remote_energy
-- Conservation by antisymmetric pair fluxes works for any finite
-- chosen comparison region, not merely the preceding chain.
theorem internal_flux_cancel {I : Type*} [Fintype I]
    (J : I → I → ℝ) (h : ∀ i j, J i j = -J j i) :
    (∑ i, ∑ j, J i j)=0 := by
  have he : (∑ i, ∑ j, J i j) = -(∑ i, ∑ j, J i j) := by
    calc
      _ = ∑ i, ∑ j, -J j i := by simp_rw [← h]
      _ = -(∑ i, ∑ j, J j i) := by simp only [Finset.sum_neg_distrib]
      _ = _ := by rw [Finset.sum_comm]
  linarith

theorem region_boundary_balance {I O : Type*} [Fintype I] [Fintype O]
    (internal : I → I → ℝ) (outgoing : I → O → ℝ)
    (source : I → ℝ) (h : ∀ i j, internal i j = -internal j i) :
    (∑ i, (source i - (∑ j, internal i j) - ∑ o, outgoing i o)) =
      (∑ i, source i) - ∑ i, ∑ o, outgoing i o := by
  simp only [Finset.sum_sub_distrib,internal_flux_cancel internal h,sub_zero]

#print axioms region_boundary_balance

end PhaseTransport
end GTRCM
