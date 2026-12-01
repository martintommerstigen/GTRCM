import GTRCM.DynamicAccess

open Function
namespace GTRCM
namespace Historical

-- Kaja, 18 October: fixed relation, not an ontological possibility space.
def reach {X : Type*} (r : X → X → Prop) (x : X) : Set X :=
  {y | Relation.ReflTransGen r x y}

theorem reach_contracts {X : Type*} (r : X → X → Prop) (x y : X)
    (h : y ∈ reach r x) : reach r y ⊆ reach r x := by
  intro z hz
  exact Relation.ReflTransGen.trans h hz

-- Egil R81. Use actual dependent infinite products, no finite cutoff.
-- m is a chosen family of moduli, not a generated physical law.
def jointStep {J : Type*} (m : J → ℕ)
    (x : Bool × ((j : J) → ZMod (m j))) : Bool × ((j : J) → ZMod (m j)) :=
  (!x.1, fun j => x.2 j + if x.1 then 2 else 1)

def localStep (p : ℕ) (x : Bool × ZMod p) : Bool × ZMod p :=
  (!x.1, x.2 + if x.1 then 2 else 1)

def project {J : Type*} (m : J → ℕ) (j : J)
    (x : Bool × ((j : J) → ZMod (m j))) : Bool × ZMod (m j) :=
  (x.1, x.2 j)

theorem joint_projects {J : Type*} (m : J → ℕ) (j : J) :
    Function.Semiconj (project m j) (jointStep m) (localStep (m j)) := by
  intro x
  rfl

theorem joint_projects_iterate {J : Type*} (m : J → ℕ) (j : J) (n : ℕ) :
    Function.Semiconj (project m j) (jointStep m)^[n] (localStep (m j))^[n] :=
  (joint_projects m j).iterate_right n

theorem joint_two {J : Type*} (m : J → ℕ)
    (x : Bool × ((j : J) → ZMod (m j))) :
    jointStep m (jointStep m x) = (x.1, fun j => x.2 j + 3) := by
  cases x with
  | mk w z =>
    cases w <;> apply Prod.ext
    · rfl
    · funext j
      simp [jointStep]
      ring
    · rfl
    · funext j
      simp [jointStep]
      ring

theorem joint_even {J : Type*} (m : J → ℕ)
    (x : Bool × ((j : J) → ZMod (m j))) (n : ℕ) :
    (jointStep m)^[n+n] x = (x.1, fun j => x.2 j + (3*n : ℕ)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show n.succ+n.succ = 2+(n+n) by omega, Function.iterate_add_apply]
    rw [ih]
    change jointStep m (jointStep m _) = _
    rw [joint_two]
    apply Prod.ext
    · rfl
    · funext j
      push_cast
      ring

-- Stronger form of R81: unbounded moduli suffice, primality is not needed.
theorem no_global_period {J : Type*} (m : J → ℕ)
    (unbounded : ∀ k : ℕ, ∃ j, k < m j)
    (x : Bool × ((j : J) → ZMod (m j))) (n : ℕ) (hn : 0 < n) :
    (jointStep m)^[n] x ≠ x := by
  intro h
  have hh : (jointStep m)^[n+n] x = x := by
    rw [Function.iterate_add_apply, h, h]
  rw [joint_even] at hh
  obtain ⟨j,hj⟩ := unbounded (3*n)
  have hz := congrFun (congrArg Prod.snd hh) j
  have hzero : ((3*n : ℕ) : ZMod (m j)) = 0 := by
    exact add_left_cancel (show x.2 j + ((3*n : ℕ) : ZMod (m j)) = x.2 j + 0 by simpa using hz)
  have hd := (ZMod.natCast_zmod_eq_zero_iff_dvd (3*n) (m j)).mp hzero
  have hle := Nat.le_of_dvd (show 0 < 3*n by omega) hd
  omega

-- Each finite coordinate returns after 2*p steps, not necessarily minimally.
theorem local_returns (p : ℕ) (x : Bool × ZMod p) :
    (localStep p)^[p+p] x = x := by
  let m : Unit → ℕ := fun _ => p
  let z : Bool × ((j : Unit) → ZMod (m j)) := (x.1, fun _ => x.2)
  have h := (joint_projects_iterate m () (p+p)) z
  rw [joint_even] at h
  have hz : ((3*p : ℕ) : ZMod p) = 0 :=
    (ZMod.natCast_zmod_eq_zero_iff_dvd (3*p) p).mpr (dvd_mul_left p 3)
  change (x.1, x.2 + ((3*p : ℕ) : ZMod p)) = (localStep p)^[p+p] x at h
  rw [hz, add_zero] at h
  exact h.symm

-- Actual infinite prime-indexed instance, matching R81 up to indexing.
def OddPrime := {p : ℕ // p.Prime ∧ p ≠ 2}

theorem oddPrime_unbounded : ∀ k : ℕ, ∃ j : OddPrime, k < j.val := by
  intro k
  obtain ⟨p,hp,hprime⟩ := Nat.exists_infinite_primes (k+3)
  refine ⟨⟨p,hprime,by omega⟩,?_⟩
  change k < p
  omega

theorem r81_global_nonrecurrence
    (x : Bool × ((j : OddPrime) → ZMod j.val)) (n : ℕ) (hn : 0 < n) :
    (jointStep (fun j : OddPrime => j.val))^[n] x ≠ x :=
  no_global_period _ oddPrime_unbounded x n hn

-- Knut R17: formalize the scalar decay and observable probability.
noncomputable def decay (g t : ℝ) : ℝ := Real.exp (-2*g*t)
noncomputable def flipProb (g t : ℝ) : ℝ := (1-decay g t)/2

theorem decay_composes (g t s : ℝ) :
    decay g (t+s) = decay g t * decay g s := by
  unfold decay
  rw [← Real.exp_add]
  congr 1
  ring

theorem flip_composes (g t s : ℝ) :
    flipProb g (t+s) = flipProb g t * (1-flipProb g s) +
      (1-flipProb g t)*flipProb g s := by
  unfold flipProb
  rw [decay_composes]
  ring

theorem calibrated_rate_distinct (g h t : ℝ) (hgh : g < h) (ht : 0 < t) :
    flipProb g t < flipProb h t := by
  have he : decay h t < decay g t := by
    unfold decay
    apply Real.exp_lt_exp.mpr
    nlinarith [mul_pos (sub_pos.mpr hgh) ht]
  unfold flipProb
  linarith

#print axioms reach_contracts
#print axioms joint_projects
#print axioms joint_projects_iterate
#print axioms joint_two
#print axioms joint_even
#print axioms no_global_period
#print axioms local_returns
#print axioms oddPrime_unbounded
#print axioms r81_global_nonrecurrence
#print axioms decay_composes
#print axioms flip_composes
#print axioms calibrated_rate_distinct

-- Riss R12: only the algebra of the imported Standard Model
-- anomaly and Yukawa constraints, not a derivation of those constraints.
theorem minimal_hypercharge (q u d l e h : ℝ)
    (hu : u = q+h) (hd : d = q-h) (he : e = l-h)
    (weak : 3*q+l=0) (grav : 6*q-3*u-3*d+2*l-e=0) :
    q=h/3 ∧ l= -h ∧ u=4*h/3 ∧ d= -2*h/3 ∧ e= -2*h := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem minimal_cubic_factor (q h : ℝ) :
    6*q^3-3*(q+h)^3-3*(q-h)^3+2*(-3*q)^3-(-3*q-h)^3 =
      (h-3*q)^3 := by ring

-- The extra right-handed neutrino permits a continuous B-L direction.
theorem dirac_anomaly_family (h δ : ℝ) :
    let q := h/3+δ
    let l := -h-3*δ
    let u := 4*h/3+δ
    let d := -2*h/3+δ
    let e := -2*h-3*δ
    let nu := -3*δ
    u=q+h ∧ d=q-h ∧ e=l-h ∧ nu=l+h ∧
    3*q+l=0 ∧ 2*q-u-d=0 ∧
    6*q-3*u-3*d+2*l-e-nu=0 ∧
    6*q^3-3*u^3-3*d^3+2*l^3-e^3-nu^3=0 := by
  dsimp
  repeat' constructor <;> ring

theorem majorana_removes_direction (δ : ℝ) (h : 2*(-3*δ)=0) : δ=0 := by
  linarith

#print axioms minimal_hypercharge
#print axioms minimal_cubic_factor
#print axioms dirac_anomaly_family
#print axioms majorana_removes_direction

-- Exact even-return criterion, and simultaneous return on every
-- finite observation window, even when the full product never returns.
theorem joint_even_return_iff {J : Type*} (m : J → ℕ)
    (x : Bool × ((j : J) → ZMod (m j))) (n : ℕ) :
    (jointStep m)^[n+n] x = x ↔ ∀ j, m j ∣ 3*n := by
  rw [joint_even]
  constructor
  · intro h j
    have hz := congrFun (congrArg Prod.snd h) j
    apply (ZMod.natCast_zmod_eq_zero_iff_dvd (3*n) (m j)).mp
    exact add_left_cancel (show x.2 j + ((3*n : ℕ) : ZMod (m j)) = x.2 j + 0 by simpa using hz)
  · intro h
    apply Prod.ext
    · rfl
    · funext j
      have hz := (ZMod.natCast_zmod_eq_zero_iff_dvd (3*n) (m j)).mpr (h j)
      change x.2 j + ((3*n : ℕ) : ZMod (m j)) = x.2 j
      rw [hz,add_zero]

theorem finite_window_returns {J : Type*} (m : J → ℕ)
    (S : Finset J) (positive : ∀ j ∈ S, 0 < m j)
    (x : Bool × ((j : J) → ZMod (m j))) :
    ∃ t : ℕ, 0 < t ∧ ∀ j ∈ S,
      project m j ((jointStep m)^[t] x) = project m j x := by
  let n := ∏ j ∈ S, m j
  have hn : 0 < n := Finset.prod_pos positive
  refine ⟨n+n, by omega, ?_⟩
  intro j hj
  rw [joint_even]
  have hd : m j ∣ n := Finset.dvd_prod_of_mem m hj
  have hz := (ZMod.natCast_zmod_eq_zero_iff_dvd (3*n) (m j)).mpr
    (Nat.dvd_trans hd (dvd_mul_left n 3))
  simp [project, hz]

#print axioms joint_even_return_iff
#print axioms finite_window_returns

end Historical
end GTRCM
