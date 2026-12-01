import GTRCM.TransportGuard
namespace GTRCM
namespace ExcitationStress

-- Vanja H4's potential, kept unchanged. These are represented fields,
-- not a generated spacetime or a generated particle spectrum.
noncomputable def U (g phi chi : ℝ) : ℝ :=
  (phi^2-1)^2/4+(1+g*phi)*chi^2/2+chi^4/4
noncomputable def forcePhi (g phi chi : ℝ) :=
  -(phi*(phi^2-1)+g*chi^2/2)
noncomputable def forceChi (g phi chi : ℝ) :=
  -((1+g*phi)*chi+chi^3)
noncomputable def chiEnergy (g phi chi v : ℝ) :=
  v^2/2+(1+g*phi)*chi^2/2+chi^4/4

theorem absent_sector_invariant_force (g phi : ℝ) :
    forceChi g phi 0=0 := by simp [forceChi]

theorem sector_gap_difference (g : ℝ) :
    (1+g*(1:ℝ))-(1+g*(-1))=2*g := by ring

theorem sector_gap_H4 :
    (1+(2/5:ℝ)*(-1))=3/5 ∧ (1+(2/5:ℝ)*1)=7/5 := by norm_num

theorem same_frequency_distinct_channels (g omega kL kR : ℝ)
    (hL : omega^2=kL^2+1-g) (hR : omega^2=kR^2+1+g) :
    kL^2-kR^2=2*g := by linarith

theorem below_gap_no_real_wave (omega k m : ℝ) (h : omega^2 < m) :
    omega^2 ≠ k^2+m := by nlinarith [sq_nonneg k]

-- The exchange is not necessarily positive. The interaction energy is
-- assigned to chi in this accounting convention, as in H4.
theorem chi_energy_derivative (g : ℝ) (phi chi v : ℝ → ℝ) (t vp : ℝ)
    (hp : HasDerivAt phi vp t) (hc : HasDerivAt chi (v t) t)
    (hv : HasDerivAt v (forceChi g (phi t) (chi t)) t) :
    HasDerivAt (fun r => chiEnergy g (phi r) (chi r) (v r))
      (g*vp*(chi t)^2/2) t := by
  unfold chiEnergy forceChi at *
  convert (((hv.pow 2).div_const 2).add
    ((((hp.const_mul g).const_add 1).mul (hc.pow 2)).div_const 2)).add
    ((hc.pow 4).div_const 4) using 1
  ring

-- Exact decomposition of the potential of the homogeneous sector.
theorem potential_split (g p c v w : ℝ) :
    (v^2+w^2)/2+U g p c =
      v^2/2+(p^2-1)^2/4+chiEnergy g p c w := by
  unfold U chiEnergy
  ring

theorem exchange_sign (g v c : ℝ) (hg : 0<g) (hc : c ≠ 0) :
    (0 < g*v*c^2/2 ↔ 0<v) := by
  have h : 0 < g*c^2 := mul_pos hg (sq_pos_of_ne_zero hc)
  rw [show g*v*c^2/2=v*(g*c^2)/2 by ring]
  rw [div_pos_iff_of_pos_right (by norm_num : (0:ℝ)<2)]
  exact mul_pos_iff_of_pos_right h

-- Stress of a represented canonical field: directional gradient powers.
-- These algebraic identities do not derive isotropy from a micro-law.
noncomputable def anisSq (a b c : ℝ) :=
  (a-(a+b+c)/3)^2+(b-(a+b+c)/3)^2+(c-(a+b+c)/3)^2

theorem anis_pairwise (a b c : ℝ) :
    anisSq a b c=((a-b)^2+(b-c)^2+(c-a)^2)/3 := by
  unfold anisSq
  ring

theorem anis_zero_iff (a b c : ℝ) :
    anisSq a b c=0 ↔ a=b ∧ b=c := by
  rw [anis_pairwise]
  constructor
  · intro h
    have h1 : (a-b)^2=0 := by nlinarith [sq_nonneg (b-c),sq_nonneg (c-a)]
    have h2 : (b-c)^2=0 := by nlinarith [sq_nonneg (a-b),sq_nonneg (c-a)]
    exact ⟨by nlinarith,by nlinarith⟩
  · rintro ⟨h1,h2⟩
    rw [h1,h2]
    ring

theorem axis_anisotropy (a : ℝ) :
    anisSq a 0 0=2*a^2/3 := by unfold anisSq; ring

theorem equal_trace_different_anisotropy (e : ℝ) (he : 0<e) :
    e+0+0=e/3+e/3+e/3 ∧ anisSq e 0 0 ≠ anisSq (e/3) (e/3) (e/3) := by
  constructor
  · ring
  · rw [axis_anisotropy,(anis_zero_iff _ _ _).mpr ⟨rfl,rfl⟩]
    positivity

-- Off-diagonal stresses must also vanish. Equal diagonal powers alone
-- do not suffice for an isotropic second moment.
theorem equal_diagonals_not_isotropy :
    ∃ M : Fin 3 → Fin 3 → ℝ,
      (∀ i j, M i i=M j j) ∧ M 0 1 ≠ 0 := by
  exact ⟨fun _ _ => 1,fun _ _ => rfl,by norm_num⟩

#print axioms chi_energy_derivative
#print axioms anis_zero_iff
-- A product-indexed grid may have transverse neighbours without
-- producing transverse gradients from a lifted one-coordinate field.
noncomputable def lap1 {X : Type*} (l r : X → X) (q : X → ℝ) (x : X) : ℝ :=
  q (l x)+q (r x)-2*q x

noncomputable def lapProduct {X Y : Type*} (l r : X → X)
    (a b c d : Y → Y) (q : X × Y → ℝ) (p : X × Y) : ℝ :=
  q (l p.1,p.2)+q (r p.1,p.2)+q (p.1,a p.2)+q (p.1,b p.2)+
    q (p.1,c p.2)+q (p.1,d p.2)-6*q p

theorem lap_product_lift {X Y : Type*} (l r : X → X)
    (a b c d : Y → Y) (q : X → ℝ) :
    lapProduct l r a b c d (fun p => q p.1) =
      fun p => lap1 l r q p.1 := by
  funext p
  unfold lapProduct lap1
  ring

abbrev Grid (X : Type*) := X → ℝ × ℝ × ℝ × ℝ

noncomputable def kick {X : Type*} (L : (X → ℝ) → X → ℝ)
    (g h : ℝ) (q : Grid X) : Grid X :=
  fun i => ((q i).1,(q i).2.1,
    (q i).2.2.1+h*(L (fun j => (q j).1) i+forcePhi g (q i).1 (q i).2.1),
    (q i).2.2.2+h*(L (fun j => (q j).2.1) i+forceChi g (q i).1 (q i).2.1))

noncomputable def drift {X : Type*} (h : ℝ) (q : Grid X) : Grid X :=
  fun i => ((q i).1+h*(q i).2.2.1,(q i).2.1+h*(q i).2.2.2,
    (q i).2.2.1,(q i).2.2.2)

noncomputable def verlet {X : Type*} (L : (X → ℝ) → X → ℝ)
    (g h : ℝ) (q : Grid X) : Grid X :=
  kick L g (h/2) (drift h (kick L g (h/2) q))

def liftGrid {X Y : Type*} (q : Grid X) : Grid (X × Y) :=
  fun p => q p.1

theorem kick_lift {X Y : Type*} (L : (X → ℝ) → X → ℝ)
    (M : (X × Y → ℝ) → X × Y → ℝ)
    (hL : ∀ f : X → ℝ, M (fun p => f p.1) = fun p => L f p.1)
    (g h : ℝ) (q : Grid X) :
    kick M g h (liftGrid q) = liftGrid (kick L g h q) := by
  funext p
  unfold kick liftGrid
  rw [hL (fun j => (q j).1),hL (fun j => (q j).2.1)]

theorem verlet_lift {X Y : Type*} (L : (X → ℝ) → X → ℝ)
    (M : (X × Y → ℝ) → X × Y → ℝ)
    (hL : ∀ f : X → ℝ, M (fun p => f p.1) = fun p => L f p.1)
    (g h : ℝ) (q : Grid X) :
    verlet M g h (liftGrid q) = liftGrid (verlet L g h q) := by
  unfold verlet
  rw [kick_lift L M hL]
  change kick M g (h/2) (liftGrid (drift h (kick L g (h/2) q))) = _
  rw [kick_lift L M hL]

theorem verlet_lift_iterate {X Y : Type*} (L : (X → ℝ) → X → ℝ)
    (M : (X × Y → ℝ) → X × Y → ℝ)
    (hL : ∀ f : X → ℝ, M (fun p => f p.1) = fun p => L f p.1)
    (g h : ℝ) (q : Grid X) (n : ℕ) :
    (verlet M g h)^[n] (liftGrid q) = liftGrid ((verlet L g h)^[n] q) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply',Function.iterate_succ_apply',ih,verlet_lift L M hL]

#print axioms verlet_lift_iterate

end ExcitationStress
end GTRCM
