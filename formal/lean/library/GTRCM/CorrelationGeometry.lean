import GTRCM.ContactEnergy
import GTRCM.PhysicsGaps
namespace GTRCM
namespace CorrelationGeometry
open BigOperators ContactEnergy

noncomputable def chshVec {I : Type*} [Fintype I] (a b c d : I → ℝ) : ℝ :=
  dot a c+dot a d+dot b c-dot b d

noncomputable def mismatch {I : Type*} [Fintype I] (a b c d : I → ℝ) (t : ℝ) : ℝ :=
  sqNorm (fun i => t*a i-c i-d i)+sqNorm (fun i => t*b i-c i+d i)

-- The quadratic geometry assumption is explicit.
theorem mismatch_identity {I : Type*} [Fintype I] (a b c d : I → ℝ) (t : ℝ) :
    mismatch a b c d t =
      t^2*(sqNorm a+sqNorm b)+2*(sqNorm c+sqNorm d)-2*t*chshVec a b c d := by
  unfold mismatch chshVec sqNorm dot
  simp only [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem mismatch_nonneg {I : Type*} [Fintype I] (a b c d : I → ℝ) (t : ℝ) :
    0 ≤ mismatch a b c d t := by
  unfold mismatch
  exact add_nonneg (sqNorm_nonneg _) (sqNorm_nonneg _)

theorem normalized_mismatch {I : Type*} [Fintype I] (a b c d : I → ℝ)
    (ha : sqNorm a=1) (hb : sqNorm b=1) (hc : sqNorm c=1) (hd : sqNorm d=1) :
    mismatch a b c d (Real.sqrt 2)=8-2*Real.sqrt 2*chshVec a b c d := by
  rw [mismatch_identity,ha,hb,hc,hd,Real.sq_sqrt (by norm_num : (0:ℝ)≤2)]
  ring

theorem normalized_bound {I : Type*} [Fintype I] (a b c d : I → ℝ)
    (ha : sqNorm a=1) (hb : sqNorm b=1) (hc : sqNorm c=1) (hd : sqNorm d=1) :
    chshVec a b c d ≤ 2*Real.sqrt 2 := by
  have h := mismatch_nonneg a b c d (Real.sqrt 2)
  rw [normalized_mismatch a b c d ha hb hc hd] at h
  have ht : 0 < Real.sqrt 2 := Real.sqrt_pos.2 (by norm_num)
  have h2 : (Real.sqrt 2)^2=2 := Real.sq_sqrt (by norm_num)
  by_contra! hn
  have hh := mul_lt_mul_of_pos_left hn ht
  nlinarith only [h,h2,hh]

theorem neg_sqNorm {I : Type*} [Fintype I] (a : I → ℝ) :
    sqNorm (fun i => -a i)=sqNorm a := by simp [sqNorm]

theorem neg_chsh {I : Type*} [Fintype I] (a b c d : I → ℝ) :
    chshVec (fun i => -a i) (fun i => -b i) c d= -chshVec a b c d := by
  unfold chshVec dot
  simp only [neg_mul,Finset.sum_neg_distrib]
  ring

theorem tsirelson_vector_bound {I : Type*} [Fintype I] (a b c d : I → ℝ)
    (ha : sqNorm a=1) (hb : sqNorm b=1) (hc : sqNorm c=1) (hd : sqNorm d=1) :
    |chshVec a b c d| ≤ 2*Real.sqrt 2 := by
  have h := normalized_bound a b c d ha hb hc hd
  have hn := normalized_bound (fun i => -a i) (fun i => -b i) c d
    (by rw [neg_sqNorm,ha]) (by rw [neg_sqNorm,hb]) hc hd
  rw [neg_chsh] at hn
  exact abs_le.mpr ⟨by linarith only [hn],h⟩

theorem deficit_identity {I : Type*} [Fintype I] (a b c d : I → ℝ)
    (ha : sqNorm a=1) (hb : sqNorm b=1) (hc : sqNorm c=1) (hd : sqNorm d=1) :
    mismatch a b c d (Real.sqrt 2) =
      2*Real.sqrt 2*(2*Real.sqrt 2-chshVec a b c d) := by
  rw [normalized_mismatch a b c d ha hb hc hd]
  nlinarith only [Real.sq_sqrt (by norm_num : (0:ℝ)≤2)]

theorem near_saturation {I : Type*} [Fintype I] (a b c d : I → ℝ)
    (ha : sqNorm a=1) (hb : sqNorm b=1) (hc : sqNorm c=1) (hd : sqNorm d=1)
    (e : ℝ) (he : 2*Real.sqrt 2-e ≤ chshVec a b c d) :
    mismatch a b c d (Real.sqrt 2) ≤ 2*Real.sqrt 2*e := by
  rw [deficit_identity a b c d ha hb hc hd]
  exact mul_le_mul_of_nonneg_left (by linarith only [he]) (by positivity)

theorem sqNorm_zero_iff {I : Type*} [Fintype I] (a : I → ℝ) :
    sqNorm a=0 ↔ ∀ i,a i=0 := by
  constructor
  · intro h i
    have hh : (a i)^2 ≤ sqNorm a := by
      unfold sqNorm
      exact Finset.single_le_sum (f := fun j => (a j)^2) (fun j _ => sq_nonneg (a j)) (Finset.mem_univ i)
    rw [h] at hh
    nlinarith [sq_nonneg (a i)]
  · intro h
    simp [sqNorm,h]

theorem saturation_alignment {I : Type*} [Fintype I] (a b c d : I → ℝ)
    (ha : sqNorm a=1) (hb : sqNorm b=1) (hc : sqNorm c=1) (hd : sqNorm d=1) :
    chshVec a b c d=2*Real.sqrt 2 ↔
      (∀ i,Real.sqrt 2*a i=c i+d i) ∧ (∀ i,Real.sqrt 2*b i=c i-d i) := by
  have h := deficit_identity a b c d ha hb hc hd
  constructor
  · intro he
    rw [he,sub_self,mul_zero] at h
    unfold mismatch at h
    have h1 : sqNorm (fun i => Real.sqrt 2*a i-c i-d i)=0 := by
      linarith only [h,sqNorm_nonneg (fun i => Real.sqrt 2*a i-c i-d i),
        sqNorm_nonneg (fun i => Real.sqrt 2*b i-c i+d i)]
    have h2 : sqNorm (fun i => Real.sqrt 2*b i-c i+d i)=0 := by linarith only [h,h1]
    exact ⟨fun i => by linarith only [(sqNorm_zero_iff _).mp h1 i],
      fun i => by linarith only [(sqNorm_zero_iff _).mp h2 i]⟩
  · rintro ⟨h1,h2⟩
    have hz1 : sqNorm (fun i => Real.sqrt 2*a i-c i-d i)=0 :=
      (sqNorm_zero_iff _).mpr (fun i => by linarith only [h1 i])
    have hz2 : sqNorm (fun i => Real.sqrt 2*b i-c i+d i)=0 :=
      (sqNorm_zero_iff _).mpr (fun i => by linarith only [h2 i])
    unfold mismatch at h
    rw [hz1,hz2,add_zero] at h
    have ht : 0 < Real.sqrt 2 := Real.sqrt_pos.2 (by norm_num)
    have hz : 2*Real.sqrt 2*(2*Real.sqrt 2-chshVec a b c d)=0 := h.symm
    rcases mul_eq_zero.mp hz with hn|hn
    · linarith
    · linarith

-- A PR correlation with CHSH=4 cannot have this normalized vector representation.
theorem no_pr_vectors {I : Type*} [Fintype I] (a b c d : I → ℝ)
    (ha : sqNorm a=1) (hb : sqNorm b=1) (hc : sqNorm c=1) (hd : sqNorm d=1) :
    chshVec a b c d ≠ 4 := by
  intro h
  have hh := normalized_bound a b c d ha hb hc hd
  rw [h] at hh
  have ht : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg _
  have hs : (Real.sqrt 2)^2=2 := Real.sq_sqrt (by norm_num)
  nlinarith [sq_nonneg (Real.sqrt 2-2)]


theorem weighted_sign_unit {I : Type*} [Fintype I] (p a : I → ℝ)
    (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1)
    (ha : ∀ i,(a i)^2=1) :
    sqNorm (fun i => Real.sqrt (p i)*a i)=1 := by
  unfold sqNorm
  simp_rw [mul_pow,ha,mul_one,Real.sq_sqrt (hp _)]
  exact hs

theorem weighted_sign_corr {I : Type*} [Fintype I] (p a b : I → ℝ)
    (hp : ∀ i,0≤p i) :
    dot (fun i => Real.sqrt (p i)*a i) (fun i => Real.sqrt (p i)*b i) =
      ∑ i,p i*a i*b i := by
  unfold dot
  apply Finset.sum_congr rfl
  intro i _
  have h := Real.sq_sqrt (hp i)
  calc
    _ = (Real.sqrt (p i))^2*a i*b i := by ring
    _ = _ := by rw [h]

theorem classical_gram_bound {I : Type*} [Fintype I] (p a b c d : I → ℝ)
    (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1)
    (ha : ∀ i,a i = -1 ∨ a i=1) (hb : ∀ i,b i = -1 ∨ b i=1)
    (hc : ∀ i,c i = -1 ∨ c i=1) (hd : ∀ i,d i = -1 ∨ d i=1) :
    |chshVec (fun i => Real.sqrt (p i)*a i) (fun i => Real.sqrt (p i)*b i)
      (fun i => Real.sqrt (p i)*c i) (fun i => Real.sqrt (p i)*d i)| ≤ 2 := by
  unfold chshVec
  rw [weighted_sign_corr p a c hp,weighted_sign_corr p a d hp,
      weighted_sign_corr p b c hp,weighted_sign_corr p b d hp]
  have he : (∑ i,p i*a i*c i)+(∑ i,p i*a i*d i)+(∑ i,p i*b i*c i)-
    (∑ i,p i*b i*d i) = ∑ i,p i*PhysicsGaps.chsh (a i) (b i) (c i) (d i) := by
    rw [← Finset.sum_add_distrib,← Finset.sum_add_distrib,← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    unfold PhysicsGaps.chsh
    ring
  rw [he]
  exact PhysicsGaps.local_chsh_mixture p a b c d hp hs ha hb hc hd

noncomputable def witnessA : Fin 2 → ℝ := ![Real.sqrt 2/2,Real.sqrt 2/2]
noncomputable def witnessB : Fin 2 → ℝ := ![Real.sqrt 2/2,-Real.sqrt 2/2]
def witnessC : Fin 2 → ℝ := ![1,0]
def witnessD : Fin 2 → ℝ := ![0,1]

theorem witness_units : sqNorm witnessA=1 ∧ sqNorm witnessB=1 ∧
    sqNorm witnessC=1 ∧ sqNorm witnessD=1 := by
  simp [sqNorm,witnessA,witnessB,witnessC,witnessD,Fin.sum_univ_two]
  have h := Real.sq_sqrt (by norm_num : (0:ℝ)≤2)
  constructor <;> nlinarith only [h]

theorem witness_saturates : chshVec witnessA witnessB witnessC witnessD=2*Real.sqrt 2 := by
  simp [chshVec,dot,witnessA,witnessB,witnessC,witnessD,Fin.sum_univ_two]
  ring

theorem witness_nonclassical : 2 < chshVec witnessA witnessB witnessC witnessD := by
  rw [witness_saturates]
  have h := Real.sq_sqrt (by norm_num : (0:ℝ)≤2)
  have hh := Real.sqrt_nonneg 2
  nlinarith [sq_nonneg (Real.sqrt 2-1)]

#print axioms mismatch_identity
#print axioms mismatch_nonneg
#print axioms normalized_mismatch
#print axioms normalized_bound
#print axioms neg_sqNorm
#print axioms neg_chsh
#print axioms tsirelson_vector_bound
#print axioms deficit_identity
#print axioms near_saturation
#print axioms sqNorm_zero_iff
#print axioms saturation_alignment
#print axioms no_pr_vectors
#print axioms weighted_sign_unit
#print axioms weighted_sign_corr
#print axioms classical_gram_bound
#print axioms witness_units
#print axioms witness_saturates
#print axioms witness_nonclassical

end CorrelationGeometry
end GTRCM

