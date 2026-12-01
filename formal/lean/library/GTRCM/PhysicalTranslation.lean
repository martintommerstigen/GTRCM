import GTRCM.OperativeResponse
open BigOperators
namespace GTRCM
namespace PhysicalTranslation

-- Finite signed response contrast, with a common nonnegative normalized
-- transition kernel. Not a universal physical state space.
noncomputable def posMass {I : Type*} [Fintype I]
    (d : I → ℝ) (k : I → ℝ) : ℝ := ∑ i, k i * max (d i) 0
noncomputable def negMass {I : Type*} [Fintype I]
    (d : I → ℝ) (k : I → ℝ) : ℝ := ∑ i, k i * max (-d i) 0

theorem signed_split (x : ℝ) :
    x = max x 0 - max (-x) 0 ∧ |x| = max x 0 + max (-x) 0 := by
  by_cases h : 0 ≤ x
  · rw [max_eq_left h, max_eq_right (by linarith : -x ≤ 0),abs_of_nonneg h]
    constructor <;> ring
  · have hn : x ≤ 0 := le_of_not_ge h
    rw [max_eq_right hn, max_eq_left (by linarith : 0 ≤ -x),abs_of_nonpos hn]
    constructor <;> ring

theorem scalar_cancellation (p n : ℝ) :
    p+n-|p-n| = 2*min p n := by
  by_cases h : p ≤ n
  · rw [min_eq_left h,abs_of_nonpos (sub_nonpos.mpr h)]
    ring
  · have h' : n ≤ p := le_of_not_ge h
    rw [min_eq_right h',abs_of_nonneg (sub_nonneg.mpr h')]
    ring

theorem masses_nonneg {I : Type*} [Fintype I]
    (d k : I → ℝ) (hk : ∀ i, 0 ≤ k i) :
    0 ≤ posMass d k ∧ 0 ≤ negMass d k := by
  constructor
  · exact Finset.sum_nonneg (fun i _ => mul_nonneg (hk i) (le_max_right _ _))
  · exact Finset.sum_nonneg (fun i _ => mul_nonneg (hk i) (le_max_right _ _))

theorem weighted_split {I : Type*} [Fintype I] (d k : I → ℝ) :
    (∑ i,k i*d i) = posMass d k-negMass d k ∧
    (∑ i,k i*|d i|) = posMass d k+negMass d k := by
  unfold posMass negMass
  constructor
  · rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    calc
      k i*d i = k i*(max (d i) 0-max (-d i) 0) :=
        congrArg (fun x => k i*x) (signed_split (d i)).1
      _ = _ := by ring
  · rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [(signed_split (d i)).2]
    ring

theorem local_loss {I : Type*} [Fintype I] (d k : I → ℝ) :
    (∑ i,k i*|d i|)-|(∑ i,k i*d i)| =
      2*min (posMass d k) (negMass d k) := by
  rw [(weighted_split d k).1,(weighted_split d k).2]
  exact scalar_cancellation _ _

theorem normalized_mass {I J : Type*} [Fintype I] [Fintype J]
    (d : I → ℝ) (K : I → J → ℝ)
    (hs : ∀ i, ∑ j,K i j=1) :
    (∑ j, ∑ i,K i j*|d i|) = ∑ i,|d i| := by
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_mul,hs i,one_mul]

-- Exact loss of total variation when a common channel is used.
theorem total_loss {I J : Type*} [Fintype I] [Fintype J]
    (d : I → ℝ) (K : I → J → ℝ)
    (hs : ∀ i, ∑ j,K i j=1) :
    (∑ i,|d i|)/2-(∑ j,|(∑ i,K i j*d i)|)/2 =
      ∑ j,min (posMass d (fun i => K i j)) (negMass d (fun i => K i j)) := by
  rw [← normalized_mass d K hs,← sub_div,← Finset.sum_sub_distrib]
  simp_rw [local_loss d]
  rw [← Finset.mul_sum]
  ring

theorem contraction {I J : Type*} [Fintype I] [Fintype J]
    (d : I → ℝ) (K : I → J → ℝ)
    (hk : ∀ i j, 0 ≤ K i j) (hs : ∀ i, ∑ j,K i j=1) :
    (∑ j,|(∑ i,K i j*d i)|)/2 ≤ (∑ i,|d i|)/2 := by
  have h := total_loss d K hs
  have hn : 0 ≤ ∑ j,min (posMass d (fun i => K i j)) (negMass d (fun i => K i j)) := by
    apply Finset.sum_nonneg
    intro j _
    exact le_min (masses_nonneg d _ (fun i => hk i j)).1
      (masses_nonneg d _ (fun i => hk i j)).2
  linarith

-- Passive post-processing of an identical record cannot differentiate it.
-- A joint comparison can carry a distinction that neither marginal carries.
theorem same_record_same_translation {A B : Type*} (f : A → B)
    (x y : A) (h : x=y) : f x=f y := congrArg f h

theorem pair_translation_can_distinguish :
    ∃ x y : Bool × Bool, x.1=y.1 ∧ x≠y ∧
      (x.1 != x.2) ≠ (y.1 != y.2) := by
  exact ⟨(false,false),(false,true),rfl,by decide,by decide⟩

#print axioms total_loss
#print axioms contraction
theorem preservation_iff {I J : Type*} [Fintype I] [Fintype J]
    (d : I → ℝ) (K : I → J → ℝ)
    (hk : ∀ i j, 0 ≤ K i j) (hs : ∀ i, ∑ j,K i j=1) :
    (∑ j,|(∑ i,K i j*d i)|)/2 = (∑ i,|d i|)/2 ↔
      ∀ j, posMass d (fun i => K i j)=0 ∨ negMass d (fun i => K i j)=0 := by
  have h := total_loss d K hs
  have hn : ∀ j ∈ (Finset.univ : Finset J),
    0 ≤ min (posMass d (fun i => K i j)) (negMass d (fun i => K i j)) :=
    fun j _ => le_min (masses_nonneg d _ (fun i => hk i j)).1
      (masses_nonneg d _ (fun i => hk i j)).2
  have hz := Finset.sum_eq_zero_iff_of_nonneg hn
  constructor
  · intro he j
    have hsum : (∑ j,min (posMass d (fun i => K i j)) (negMass d (fun i => K i j)))=0 := by linarith
    have hj := hz.mp hsum j (Finset.mem_univ j)
    by_cases hh : posMass d (fun i => K i j) ≤ negMass d (fun i => K i j)
    · exact Or.inl ((min_eq_left hh) ▸ hj)
    · exact Or.inr ((min_eq_right (le_of_not_ge hh)) ▸ hj)
  · intro he
    have hsum : (∑ j,min (posMass d (fun i => K i j)) (negMass d (fun i => K i j)))=0 := by
      apply hz.mpr
      intro j _
      rcases he j with hp | hm
      · rw [hp,min_eq_left (masses_nonneg d _ (fun i => hk i j)).2]
      · rw [hm,min_eq_right (masses_nonneg d _ (fun i => hk i j)).1]
    linarith

theorem strict_cancellation {I J : Type*} [Fintype I] [Fintype J]
    (d : I → ℝ) (K : I → J → ℝ)
    (hk : ∀ i j, 0 ≤ K i j) (hs : ∀ i, ∑ j,K i j=1)
    (j : J) (hp : 0 < posMass d (fun i => K i j))
    (hm : 0 < negMass d (fun i => K i j)) :
    (∑ j,|(∑ i,K i j*d i)|)/2 < (∑ i,|d i|)/2 := by
  apply lt_of_le_of_ne (contraction d K hk hs)
  intro he
  rcases (preservation_iff d K hk hs).mp he j with hz | hz <;> linarith

-- Loss telescopes through two common channels. Each stage has its own
-- contrast, rather than referring every translation to the original d.
theorem two_stage_loss {I J L : Type*} [Fintype I] [Fintype J] [Fintype L]
    (d : I → ℝ) (K : I → J → ℝ) (H : J → L → ℝ)
    (hs : ∀ i, ∑ j,K i j=1) (ht : ∀ j, ∑ l,H j l=1) :
    (∑ i,|d i|)/2-(∑ l,|(∑ j,H j l*(∑ i,K i j*d i))|)/2 =
      (∑ j,min (posMass d (fun i => K i j)) (negMass d (fun i => K i j)))+
      (∑ l,min (posMass (fun j => ∑ i,K i j*d i) (fun j => H j l))
        (negMass (fun j => ∑ i,K i j*d i) (fun j => H j l))) := by
  have h1 := total_loss d K hs
  have h2 := total_loss (fun j => ∑ i,K i j*d i) H ht
  linarith

#print axioms preservation_iff
#print axioms strict_cancellation
#print axioms two_stage_loss

end PhysicalTranslation
end GTRCM
