import GTRCM.CompressionCore

open BigOperators
namespace GTRCM

-- A finite represented observation space, not an ontological primitive.
def L1 {X : Type*} [Fintype X] (p q : X → ℝ) : ℝ :=
  ∑ x, |p x - q x|

def joint {X Y : Type*} (p : X → ℝ) (K : X → Y → ℝ) (x : X) (y : Y) : ℝ :=
  p x * K x y

def push {X Y : Type*} [Fintype X] (p : X → ℝ) (K : X → Y → ℝ) (y : Y) : ℝ :=
  ∑ x, p x * K x y

-- No independence assumption: conditional law must be shared.
theorem shared_kernel_joint {X Y : Type*} [Fintype X] [Fintype Y]
    (p q : X → ℝ) (K : X → Y → ℝ)
    (hn : ∀ x y, 0 ≤ K x y)
    (hr : ∀ x, ∑ y, K x y = 1) :
    (∑ x, ∑ y, |joint p K x y - joint q K x y|) = L1 p q := by
  unfold L1 joint
  apply Finset.sum_congr rfl
  intro x hx
  simp_rw [← sub_mul, abs_mul, abs_of_nonneg (hn x _)]
  rw [← Finset.mul_sum, hr x, mul_one]

theorem shared_kernel_contraction {X Y : Type*} [Fintype X] [Fintype Y]
    (p q : X → ℝ) (K : X → Y → ℝ)
    (hn : ∀ x y, 0 ≤ K x y)
    (hr : ∀ x, ∑ y, K x y = 1) :
    L1 (push p K) (push q K) ≤ L1 p q := by
  unfold L1 push
  simp_rw [← Finset.sum_sub_distrib]
  calc
    (∑ y, |∑ x, (p x * K x y - q x * K x y)|)
        ≤ ∑ y, ∑ x, |p x * K x y - q x * K x y| := by
          apply Finset.sum_le_sum
          intro y hy
          exact Finset.abs_sum_le_sum_abs _ _
    _ = ∑ x, ∑ y, |p x * K x y - q x * K x y| := Finset.sum_comm
    _ = L1 p q := shared_kernel_joint p q K hn hr

-- If a projection keeps the initial distinguishability and its history
-- has no extra hypothesis information, the upper and lower bounds coincide.
theorem retained_distinguishability (initial projected history full : ℝ)
    (hproj : projected = initial) (hfull : full = initial)
    (hlow : projected ≤ history) (hhigh : history ≤ full) :
    history = initial := by linarith

-- A separate representation of the previous finite-difference inertia protocol.
def density {X : Type*} [Fintype X] (f : X → ℚ) : ℚ :=
  ∑ x, f x ^ 2

def centralInertia {X : Type*} [Fintype X] (next prev : X → X) (f : X → ℚ) : ℚ :=
  ∑ x, ((f (next x) - f (prev x)) / 2) ^ 2

def edgeEnergy {X : Type*} [Fintype X] (next : X → X) (f : X → ℚ) : ℚ :=
  ∑ x, (f (next x) - f x) ^ 2

theorem central_offset_invariance {X : Type*} [Fintype X]
    (next prev : X → X) (f : X → ℚ) (c : ℚ) :
    centralInertia next prev (fun x => f x + c) = centralInertia next prev f := by
  unfold centralInertia
  apply Finset.sum_congr rfl
  intro x hx
  congr 1
  ring

def next4 (i : Fin 4) : Fin 4 := i + 1
def prev4 (i : Fin 4) : Fin 4 := i - 1
def plateauA : Fin 4 → ℚ := ![0, 1, 1, 0]
def plateauB : Fin 4 → ℚ := ![1, 2, 2, 1]
def alternating : Fin 4 → ℚ := ![1, 2, 1, 2]

theorem plateau_exact :
    density plateauA = 2 ∧ density plateauB = 10 ∧
    centralInertia next4 prev4 plateauA = 1 ∧
    centralInertia next4 prev4 plateauB = 1 := by
  simp only [density, centralInertia, Fin.sum_univ_succ, Fin.sum_univ_zero, add_zero]
  change ((0:ℚ)^2 + (1^2 + (1^2 + 0^2)) = 2) ∧
    ((1:ℚ)^2 + (2^2 + (2^2 + 1^2)) = 10) ∧
    (((1-0:ℚ)/2)^2 + (((1-0:ℚ)/2)^2 + (((0-1:ℚ)/2)^2 + ((0-1:ℚ)/2)^2)) = 1) ∧
    (((2-1:ℚ)/2)^2 + (((2-1:ℚ)/2)^2 + (((1-2:ℚ)/2)^2 + ((1-2:ℚ)/2)^2)) = 1)
  norm_num

theorem no_density_predictor :
    ¬ ∃ F : ℚ → ℚ, ∀ f : Fin 4 → ℚ,
      F (centralInertia next4 prev4 f) = density f := by
  rintro ⟨F, h⟩
  obtain ⟨ha, hb, hc, hd⟩ := plateau_exact
  have h1 := h plateauA
  have h2 := h plateauB
  rw [ha, hc] at h1
  rw [hb, hd] at h2
  linarith

-- Central differences have a checkerboard blind mode on an even cycle.
theorem central_blind_mode :
    density alternating = 10 ∧
    centralInertia next4 prev4 alternating = 0 ∧
    edgeEnergy next4 alternating = 4 := by
  simp only [density, centralInertia, edgeEnergy, Fin.sum_univ_succ, Fin.sum_univ_zero, add_zero]
  change ((1:ℚ)^2 + (2^2 + (1^2 + 2^2)) = 10) ∧
    (((2-2:ℚ)/2)^2 + (((1-1:ℚ)/2)^2 + (((2-2:ℚ)/2)^2 + ((1-1:ℚ)/2)^2)) = 0) ∧
    ((2-1:ℚ)^2 + ((1-2:ℚ)^2 + ((2-1:ℚ)^2 + (1-2:ℚ)^2)) = 4)
  norm_num

#print axioms shared_kernel_joint
#print axioms shared_kernel_contraction
#print axioms retained_distinguishability
#print axioms central_offset_invariance
#print axioms plateau_exact
#print axioms no_density_predictor
#print axioms central_blind_mode
-- The reverse functional dependence also fails: this is the direction
-- needed to refute a universal density-to-inertia law for all profiles.
theorem no_inertia_predictor :
    ¬ ∃ F : ℚ → ℚ, ∀ f : Fin 4 → ℚ,
      F (density f) = centralInertia next4 prev4 f := by
  rintro ⟨F, h⟩
  obtain ⟨_, hb, _, hi⟩ := plateau_exact
  obtain ⟨ha, hz, _⟩ := central_blind_mode
  have h1 := h plateauB
  have h2 := h alternating
  rw [hb, hi] at h1
  rw [ha, hz] at h2
  linarith

-- For a full observation of the input, two distinct conditional laws
-- can distinguish hypotheses even with identical input and output marginals.
-- Explicit binary joint arrays, with rational arithmetic.
-- State the witnesses directly as exact 2x2 arrays, not hidden names.
def jointA : Fin 2 → Fin 2 → ℚ := fun x y => if x = y then 1/2 else 0
def jointB : Fin 2 → Fin 2 → ℚ := fun x y => if x = y then 0 else 1/2

theorem binary_same_marginals :
    (∀ x : Fin 2, (∑ y, jointA x y) = 1/2 ∧ (∑ y, jointB x y) = 1/2) ∧
    (∀ y : Fin 2, (∑ x, jointA x y) = 1/2 ∧ (∑ x, jointB x y) = 1/2) := by
  constructor <;> intro i <;> fin_cases i <;>
    norm_num [jointA, jointB, Fin.sum_univ_two]

theorem binary_joint_disjoint :
    (∑ x : Fin 2, ∑ y : Fin 2, |jointA x y - jointB x y|) / 2 = 1 := by
  norm_num [jointA, jointB, Fin.sum_univ_two]
  norm_num [abs_of_nonneg (show (0:ℚ) ≤ 1/2 by norm_num)]

#print axioms no_inertia_predictor
#print axioms binary_same_marginals
#print axioms binary_joint_disjoint
end GTRCM
