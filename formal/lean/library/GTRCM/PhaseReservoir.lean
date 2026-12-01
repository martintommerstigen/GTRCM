import GTRCM.AutonomousPhase

open BigOperators
namespace GTRCM
namespace PhaseReservoir

-- The additional finite coordinates are participating oscillators.
-- The shifted spring preserves the reduced static potential.
noncomputable def bathTerm (w c s q p : ℝ) : ℝ :=
  (p^2+w^2*(q-c*s)^2)/2

noncomputable def bathEnergy {J : Type*} [Fintype J]
    (w c : J → ℝ) (s : ℝ) (q p : J → ℝ) : ℝ :=
  ∑ j, bathTerm (w j) (c j) s (q j) (p j)

noncomputable def fullEnergy {J : Type*} [Fintype J]
    (w c : J → ℝ) (d s z x vs vz vx : ℝ) (q p : J → ℝ) : ℝ :=
  AutonomousPhase.energy d s z x vs vz vx + bathEnergy w c s q p

theorem bath_nonnegative {J : Type*} [Fintype J]
    (w c : J → ℝ) (s : ℝ) (q p : J → ℝ) :
    0 ≤ bathEnergy w c s q p := by
  unfold bathEnergy bathTerm
  exact Finset.sum_nonneg (fun j _ => by positivity)

theorem bath_min_attained {J : Type*} [Fintype J]
    (w c : J → ℝ) (s : ℝ) :
    bathEnergy w c s (fun j => c j*s) (fun _ => 0)=0 := by
  simp [bathEnergy,bathTerm]

theorem full_barrier {J : Type*} [Fintype J]
    (w c : J → ℝ) (s z x vs vz vx : ℝ) (q p : J → ℝ)
    (hs : s^2=1/6) :
    7/1296 ≤ fullEnergy w c (5/36) s z x vs vz vx q p := by
  unfold fullEnergy
  linarith [AutonomousPhase.barrier_obstruction s z x vs vz vx hs,
    bath_nonnegative w c s q p]

-- On an interval, sufficient reservoir energy excludes return through
-- the separator. This is conditional retention, not monotonic transfer.
theorem retained_above_separator {J : Type*} [Fintype J]
    (w c : J → ℝ) (s z x vs vz vx : ℝ → ℝ) (q p : ℝ → J → ℝ)
    (hs : Continuous s) (t₀ t₁ E : ℝ) (ht : t₀ ≤ t₁)
    (h₀ : 1/6 < (s t₀)^2)
    (hc : ∀ t ∈ Set.Icc t₀ t₁,
      fullEnergy w c (5/36) (s t) (z t) (x t) (vs t) (vz t) (vx t) (q t) (p t)=E)
    (hb : ∀ t ∈ Set.Icc t₀ t₁, E-7/1296 < bathEnergy w c (s t) (q t) (p t)) :
    1/6 < (s t₁)^2 := by
  by_contra h
  have hcont : Continuous (fun t => (s t)^2) := hs.pow 2
  obtain ⟨t,hm,he⟩ := intermediate_value_Icc' ht hcont.continuousOn
    ⟨le_of_not_gt h,h₀.le⟩
  have hbar := AutonomousPhase.barrier_obstruction (s t) (z t) (x t)
    (vs t) (vz t) (vx t) he
  have htotal := hc t hm
  unfold fullEnergy at htotal
  linarith [hb t hm]

noncomputable def force {J : Type*} [Fintype J]
    (w c : J → ℝ) (s : ℝ) (q : J → ℝ) : ℝ :=
  ∑ j, c j*(w j)^2*(q j-c j*s)

theorem bath_term_derivative (w c : ℝ) (s q p : ℝ → ℝ) (t v : ℝ)
    (hs : HasDerivAt s v t) (hq : HasDerivAt q (p t) t)
    (hp : HasDerivAt p (-w^2*(q t-c*s t)) t) :
    HasDerivAt (fun r => bathTerm w c (s r) (q r) (p r))
      (-(c*w^2*(q t-c*s t))*v) t := by
  unfold bathTerm
  convert ((hp.pow 2).add (((hq.sub (hs.const_mul c)).pow 2).const_mul (w^2))).div_const 2 using 1
  ring

theorem bath_derivative {J : Type*} [Fintype J]
    (w c : J → ℝ) (s : ℝ → ℝ) (q p : J → ℝ → ℝ) (t v : ℝ)
    (hs : HasDerivAt s v t)
    (hq : ∀ j, HasDerivAt (q j) (p j t) t)
    (hp : ∀ j, HasDerivAt (p j) (-(w j)^2*(q j t-c j*s t)) t) :
    HasDerivAt (fun r => bathEnergy w c (s r) (fun j => q j r) (fun j => p j r))
      (-(force w c (s t) (fun j => q j t))*v) t := by
  unfold bathEnergy force
  convert HasDerivAt.sum (u := Finset.univ) (fun j _ =>
    bath_term_derivative (w j) (c j) s (q j) (p j) t v hs (hq j) (hp j)) using 1
  rw [← Finset.sum_neg_distrib,← Finset.sum_mul]

theorem core_derivative {J : Type*} [Fintype J]
    (w c : J → ℝ) (d : ℝ) (s z x vs vz vx : ℝ → ℝ) (q : J → ℝ → ℝ) (t : ℝ)
    (hs : HasDerivAt s (vs t) t) (hz : HasDerivAt z (vz t) t)
    (hx : HasDerivAt x (vx t) t)
    (hvs : HasDerivAt vs (-AutonomousPhase.gradS d (s t) (z t) (x t)+
      force w c (s t) (fun j => q j t)) t)
    (hvz : HasDerivAt vz (-AutonomousPhase.gradZ (s t) (z t)) t)
    (hvx : HasDerivAt vx (-AutonomousPhase.gradX (s t) (x t)) t) :
    HasDerivAt (fun r => AutonomousPhase.energy d (s r) (z r) (x r) (vs r) (vz r) (vx r))
      (force w c (s t) (fun j => q j t)*vs t) t := by
  unfold AutonomousPhase.energy
  convert ((((hvs.pow 2).add (hvz.pow 2)).add (hvx.pow 2)).div_const 2).add
    (AutonomousPhase.potential_derivative d s z x t (vs t) (vz t) (vx t) hs hz hx) using 1
  ring

theorem full_energy_derivative_zero {J : Type*} [Fintype J]
    (w c : J → ℝ) (d : ℝ) (s z x vs vz vx : ℝ → ℝ) (q p : J → ℝ → ℝ) (t : ℝ)
    (hs : HasDerivAt s (vs t) t) (hz : HasDerivAt z (vz t) t)
    (hx : HasDerivAt x (vx t) t)
    (hvs : HasDerivAt vs (-AutonomousPhase.gradS d (s t) (z t) (x t)+
      force w c (s t) (fun j => q j t)) t)
    (hvz : HasDerivAt vz (-AutonomousPhase.gradZ (s t) (z t)) t)
    (hvx : HasDerivAt vx (-AutonomousPhase.gradX (s t) (x t)) t)
    (hq : ∀ j, HasDerivAt (q j) (p j t) t)
    (hp : ∀ j, HasDerivAt (p j) (-(w j)^2*(q j t-c j*s t)) t) :
    HasDerivAt (fun r => fullEnergy w c d (s r) (z r) (x r)
      (vs r) (vz r) (vx r) (fun j => q j r) (fun j => p j r)) 0 t := by
  unfold fullEnergy
  convert (core_derivative w c d s z x vs vz vx q t hs hz hx hvs hvz hvx).add
    (bath_derivative w c s q p t (vs t) hs hq hp) using 1
  ring

-- Degenerate frequency sector: the entire force depends on one
-- weighted collective coordinate and the squared coupling norm.
theorem degenerate_force {J : Type*} [Fintype J]
    (w s : ℝ) (c q : J → ℝ) :
    force (fun _ => w) c s q =
      w^2*((∑ j,c j*q j)-s*(∑ j,(c j)^2)) := by
  unfold force
  rw [mul_sub,Finset.mul_sum,Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem degenerate_acceleration {J : Type*} [Fintype J]
    (w s : ℝ) (c q : J → ℝ) :
    (∑ j,c j*(-w^2*(q j-c j*s))) =
      -w^2*((∑ j,c j*q j)-s*(∑ j,(c j)^2)) := by
  rw [mul_sub,Finset.mul_sum,Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem reversal_energy {J : Type*} [Fintype J]
    (w c : J → ℝ) (d s z x vs vz vx : ℝ) (q p : J → ℝ) :
    fullEnergy w c d s z x (-vs) (-vz) (-vx) q (fun j => -p j) =
      fullEnergy w c d s z x vs vz vx q p := by
  simp [fullEnergy,bathEnergy,bathTerm,AutonomousPhase.energy]

-- A finite confining model: at large strain, the reduced sextic
-- dominates. Bound all individual spring deviations by available energy.
theorem large_strain_bound (s : ℝ) (hs : 2 ≤ s^2) :
    s^6/24 ≤ AutonomousPhase.reduced (5/36) s := by
  unfold AutonomousPhase.reduced
  nlinarith [mul_nonneg (show 0 ≤ s^4 by positivity) (sub_nonneg.mpr hs),
    sq_nonneg s]

theorem single_bath_bound {J : Type*} [Fintype J]
    (w c : J → ℝ) (s : ℝ) (q p : J → ℝ) (j : J) :
    bathTerm (w j) (c j) s (q j) (p j) ≤ bathEnergy w c s q p := by
  unfold bathEnergy
  exact Finset.single_le_sum (f := fun i => bathTerm (w i) (c i) s (q i) (p i)) (fun i _ => by unfold bathTerm; positivity) (Finset.mem_univ j)

#print axioms retained_above_separator
#print axioms full_energy_derivative_zero
#print axioms degenerate_acceleration
end PhaseReservoir
end GTRCM
