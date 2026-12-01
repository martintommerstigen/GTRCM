import Mathlib

open BigOperators
namespace GTRCM
namespace Compression

-- Identifiability concerns the range of a read, not unrealizable labels.
def Refines {X A B : Type*} (a : X → A) (b : X → B) : Prop :=
  ∀ x y, a x = a y → b x = b y

theorem refines_trans {X A B C : Type*} (a : X → A) (b : X → B) (c : X → C)
    (h : Refines a b) (k : Refines b c) : Refines a c :=
  fun x y he => k x y (h x y he)

theorem range_factor_unique {X A B : Type*} (a : X → A) (b : X → B) :
    Refines a b ↔ ∃! f : Set.range a → B,
      ∀ x, f ⟨a x, ⟨x,rfl⟩⟩ = b x := by
  classical
  constructor
  · intro h
    let f : Set.range a → B := fun z => b (Classical.choose z.property)
    have hf : ∀ x, f ⟨a x, ⟨x,rfl⟩⟩ = b x :=
      fun x => h _ x (Classical.choose_spec (show ∃ y, a y = a x from ⟨x,rfl⟩))
    refine ⟨f,hf,?_⟩
    intro g hg
    funext z
    obtain ⟨x,hx⟩ := z.property
    have he : z = ⟨a x, ⟨x,rfl⟩⟩ := Subtype.ext hx.symm
    rw [he,hg,hf]
  · rintro ⟨f,hf,_⟩ x y he
    rw [← hf x,← hf y]
    exact congrArg f (Subtype.ext he)

theorem total_factor_iff {X A B : Type*} [Nonempty B] (a : X → A) (b : X → B) :
    (∃ f : A → B, ∀ x, f (a x) = b x) ↔ Refines a b := by
  classical
  constructor
  · rintro ⟨f,hf⟩ x y h
    rw [← hf x,← hf y,h]
  · intro h
    obtain ⟨g,hg,_⟩ := (range_factor_unique a b).mp h
    let f : A → B := fun z => if hz : z ∈ Set.range a then g ⟨z,hz⟩
      else Classical.choice inferInstance
    exact ⟨f,fun x => by simpa only [f,dif_pos (Set.mem_range_self x)] using hg x⟩

theorem nonfactor_witness {X A B : Type*} (a : X → A) (b : X → B)
    (x y : X) (ha : a x = a y) (hb : b x ≠ b y) :
    ¬ ∃ f : A → B, ∀ z, f (a z) = b z := by
  rintro ⟨f,hf⟩
  exact hb (by rw [← hf x,← hf y,ha])

theorem joint_refinement {X A B C : Type*} (a : X → A) (b : X → B) (c : X → C) :
    Refines c (fun x => (a x,b x)) ↔ Refines c a ∧ Refines c b := by
  constructor
  · intro h
    exact ⟨fun x y he => congrArg Prod.fst (h x y he),
      fun x y he => congrArg Prod.snd (h x y he)⟩
  · rintro ⟨h,k⟩ x y he
    exact Prod.ext (h x y he) (k x y he)

-- General recurrence criterion. A family need not be finite or uniform.
theorem projected_return {X J : Type*} {Y : J → Type*}
    (F : X → X) (G : ∀ j, Y j → Y j) (p : ∀ j, X → Y j)
    (h : ∀ j, Function.Semiconj (p j) F (G j))
    (x : X) (n : ℕ) (hr : F^[n] x = x) :
    ∀ j, (G j)^[n] (p j x) = p j x := by
  intro j
  rw [← (h j).iterate_right n x,hr]

theorem separated_return_iff {X J : Type*} {Y : J → Type*}
    (F : X → X) (G : ∀ j, Y j → Y j) (p : ∀ j, X → Y j)
    (h : ∀ j, Function.Semiconj (p j) F (G j))
    (sep : ∀ x y, (∀ j, p j x = p j y) → x = y)
    (x : X) (n : ℕ) :
    F^[n] x = x ↔ ∀ j, (G j)^[n] (p j x) = p j x := by
  refine ⟨projected_return F G p h x n,?_⟩
  intro hr
  apply sep
  intro j
  rw [(h j).iterate_right n x,hr j]

theorem obstructed_return {X J : Type*} {Y : J → Type*}
    (F : X → X) (G : ∀ j, Y j → Y j) (p : ∀ j, X → Y j)
    (h : ∀ j, Function.Semiconj (p j) F (G j))
    (x : X) (n : ℕ) (j : J) (hn : (G j)^[n] (p j x) ≠ p j x) :
    F^[n] x ≠ x := fun hr => hn (projected_return F G p h x n hr j)

-- One variance law over any linear ordered field: rationals and reals.
theorem variance_identity {I K : Type*} [Fintype I] [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (p u : I → K) (m : K) :
    (∑ i, p i*(u i-m)^2) =
    (∑ i,p i*(u i)^2)-2*m*(∑ i,p i*u i)+m^2*(∑ i,p i) := by
  calc
    _ = ∑ i, (p i*(u i)^2-2*m*(p i*u i)+m^2*p i) := by
      apply Finset.sum_congr rfl
      intro i hi
      ring
    _ = _ := by rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,
      ← Finset.mul_sum,← Finset.mul_sum]

theorem variance_loss {I K : Type*} [Fintype I] [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (p u : I → K) (m : K)
    (hm : ∑ i,p i*u i = m*(∑ i,p i)) :
    (∑ i,p i*(u i)^2)-m^2*(∑ i,p i) = ∑ i,p i*(u i-m)^2 := by
  rw [variance_identity,hm]
  ring

theorem variance_zero_iff {I K : Type*} [Fintype I] [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (p u : I → K) (m : K) (hp : ∀ i, 0 ≤ p i) :
    (∑ i,p i*(u i-m)^2) = 0 ↔ ∀ i, 0 < p i → u i = m := by
  constructor
  · intro hz
    have hall := (Finset.sum_eq_zero_iff_of_nonneg
      (s := (Finset.univ : Finset I))
      (fun i _ => mul_nonneg (hp i) (sq_nonneg (u i-m)))).mp hz
    intro i hi
    have h := (mul_eq_zero.mp (hall i (Finset.mem_univ i))).resolve_left (ne_of_gt hi)
    nlinarith
  · intro h
    apply Finset.sum_eq_zero
    intro i hi
    by_cases hpos : 0 < p i
    · simp [h i hpos]
    · have he : p i = 0 := le_antisymm (le_of_not_gt hpos) (hp i)
      simp [he]

theorem variance_comparison {I K : Type*} [Fintype I] [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (p u : I → K) (m : K) (hp : ∀ i, 0 ≤ p i)
    (hm : ∑ i,p i*u i = m*(∑ i,p i)) :
    m^2*(∑ i,p i) ≤ ∑ i,p i*(u i)^2 ∧
    (m^2*(∑ i,p i) = ∑ i,p i*(u i)^2 ↔ ∀ i, 0 < p i → u i = m) := by
  have h := variance_loss p u m hm
  have hn : 0 ≤ ∑ i,p i*(u i-m)^2 :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (hp i) (sq_nonneg _))
  refine ⟨by linarith,?_⟩
  rw [← variance_zero_iff p u m hp]
  constructor <;> intro he <;> linarith

#print axioms range_factor_unique
#print axioms separated_return_iff
#print axioms variance_comparison

-- General coefficient support: d admissible nonzero labels per coordinate.
def supportKernel (n d : ℕ) :
    Submodule ℝ ((Fin n → Fin (d+1)) → ℝ) where
  carrier := {a | ∀ (v : Fin n → Fin (d+1)) j, v j = 0 → a v = 0}
  zero_mem' := by simp
  add_mem' := by
    intro a b ha hb v j hj
    change a v + b v = 0
    rw [ha v j hj,hb v j hj,add_zero]
  smul_mem' := by
    intro c a ha v j hj
    change c * a v = 0
    rw [ha v j hj,mul_zero]

noncomputable def supportEquiv (n d : ℕ) :
    supportKernel n d ≃ₗ[ℝ] ((Fin n → Fin d) → ℝ) := by
  classical
  refine {
    toFun := fun a w => a.val (fun j => (w j).succ)
    invFun := fun b => ⟨fun v =>
      if h : ∀ j, v j ≠ 0 then b (fun j => (v j).pred (h j)) else 0, ?_⟩
    left_inv := ?_
    right_inv := ?_
    map_add' := ?_
    map_smul' := ?_ }
  · intro a b
    rfl
  · intro c a
    rfl
  · intro v j hj
    dsimp
    rw [dif_neg]
    intro h
    exact h j hj
  · intro a
    apply Subtype.ext
    funext v
    change (if h : ∀ j, v j ≠ 0 then
      a.val (fun j => ((v j).pred (h j)).succ) else 0) = a.val v
    by_cases h : ∀ j, v j ≠ 0
    · rw [dif_pos h]
      apply congrArg a.val
      funext j
      exact Fin.succ_pred (v j) (h j)
    · rw [dif_neg h]
      push_neg at h
      obtain ⟨j,hj⟩ := h
      exact (a.property v j hj).symm
  · intro b
    funext w
    change (if h : ∀ j, (w j).succ ≠ 0 then
      b (fun j => (w j).succ.pred (h j)) else 0) = b w
    rw [dif_pos (fun j => Fin.succ_ne_zero (w j))]
    apply congrArg b
    funext j
    exact Fin.pred_succ (w j)

theorem support_finrank (n d : ℕ) :
    Module.finrank ℝ (supportKernel n d) = d^n := by
  rw [(supportEquiv n d).finrank_eq,Module.finrank_fintype_fun_eq_card,
    Fintype.card_fun]
  simp

#print axioms support_finrank
-- A single comparison law for arbitrary finite stochastic kernels.
theorem kernel_variance_loss {I J K : Type*} [Fintype I] [Fintype J]
    [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (p u : I → K) (W : I → J → K) (m : J → K)
    (hr : ∀ i, ∑ j, W i j = 1)
    (hm : ∀ j, ∑ i, (p i*W i j)*u i = m j*(∑ i,p i*W i j)) :
    (∑ i,p i*(u i)^2) - (∑ j,(m j)^2*(∑ i,p i*W i j)) =
    ∑ j, ∑ i,p i*W i j*(u i-m j)^2 := by
  have h := fun j => variance_loss (fun i => p i*W i j) u (m j) (hm j)
  have hs : (∑ j, ∑ i,p i*W i j*(u i)^2) = ∑ i,p i*(u i)^2 := by
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i hi
    calc
      _ = ∑ j, (p i*(u i)^2)*W i j := by
        apply Finset.sum_congr rfl
        intro j hj
        ring
      _ = _ := by rw [← Finset.mul_sum,hr i,mul_one]
  rw [← hs, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun j _ => h j)

theorem kernel_variance_comparison {I J K : Type*} [Fintype I] [Fintype J]
    [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (p u : I → K) (W : I → J → K) (m : J → K)
    (hp : ∀ i, 0 ≤ p i) (hw : ∀ i j, 0 ≤ W i j)
    (hr : ∀ i, ∑ j, W i j = 1)
    (hm : ∀ j, ∑ i, (p i*W i j)*u i = m j*(∑ i,p i*W i j)) :
    (∑ j,(m j)^2*(∑ i,p i*W i j)) ≤ ∑ i,p i*(u i)^2 ∧
    ((∑ j,(m j)^2*(∑ i,p i*W i j)) = (∑ i,p i*(u i)^2) ↔
      ∀ i j, 0 < p i*W i j → u i = m j) := by
  have h := kernel_variance_loss p u W m hr hm
  have hn : ∀ j, 0 ≤ ∑ i,p i*W i j*(u i-m j)^2 := fun j =>
    Finset.sum_nonneg (fun i _ => mul_nonneg (mul_nonneg (hp i) (hw i j)) (sq_nonneg _))
  have hs := Finset.sum_nonneg (s := (Finset.univ : Finset J)) (fun j _ => hn j)
  refine ⟨by linarith,?_⟩
  constructor
  · intro he
    have hz : ∑ j,∑ i,p i*W i j*(u i-m j)^2 = 0 := by linarith
    have hall := (Finset.sum_eq_zero_iff_of_nonneg
      (s := (Finset.univ : Finset J)) (fun j _ => hn j)).mp hz
    intro i j hij
    exact (variance_zero_iff (fun i => p i*W i j) u (m j)
      (fun i => mul_nonneg (hp i) (hw i j))).mp (hall j (Finset.mem_univ j)) i hij
  · intro he
    have hz : ∑ j,∑ i,p i*W i j*(u i-m j)^2 = 0 := by
      apply Finset.sum_eq_zero
      intro j hj
      exact (variance_zero_iff (fun i => p i*W i j) u (m j)
        (fun i => mul_nonneg (hp i) (hw i j))).mpr (fun i => he i j)
    linarith

#print axioms kernel_variance_loss
#print axioms kernel_variance_comparison

end Compression
end GTRCM
