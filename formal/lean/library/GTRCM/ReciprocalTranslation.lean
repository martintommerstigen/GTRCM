import GTRCM.PhysicalTranslation
open BigOperators
namespace GTRCM
namespace ReciprocalTranslation

open PhysicalTranslation

-- All spaces and comparisons are stipulated representations, not a
-- globally available physical state or an ontological partition.
noncomputable def tv {I : Type*} [Fintype I] (d : I → ℝ) : ℝ :=
  (∑ i, |d i|)/2

noncomputable def push {I J : Type*} [Fintype I]
    (K : I → J → ℝ) (d : I → ℝ) : J → ℝ :=
  fun j => ∑ i, K i j*d i

noncomputable def hidden {I J : Type*} [Fintype I] [Fintype J]
    (R : I → J → ℝ) (d : I → ℝ) : ℝ :=
  tv d-tv (push R d)

theorem hidden_exact {I J : Type*} [Fintype I] [Fintype J]
    (R : I → J → ℝ) (d : I → ℝ) (hs : ∀ i, ∑ j,R i j=1) :
    hidden R d =
      ∑ j,min (posMass d (fun i => R i j)) (negMass d (fun i => R i j)) := by
  exact total_loss d R hs

theorem hidden_nonneg {I J : Type*} [Fintype I] [Fintype J]
    (R : I → J → ℝ) (d : I → ℝ)
    (hn : ∀ i j, 0 ≤ R i j) (hs : ∀ i, ∑ j,R i j=1) :
    0 ≤ hidden R d := by
  unfold hidden tv push
  exact sub_nonneg.mpr (contraction d R hn hs)

-- This budget applies even when the next measurement has changed,
-- and even when the two candidate preparations evolve differently.
theorem visible_change_identity {I J M N : Type*}
    [Fintype I] [Fintype J] [Fintype M] [Fintype N]
    (d : I → ℝ) (e : J → ℝ) (R : I → M → ℝ) (S : J → N → ℝ) :
    tv (push S e)-tv (push R d) =
      hidden R d-hidden S e+(tv e-tv d) := by
  unfold hidden
  ring

-- Common joint dynamics may exchange distinguishability between the
-- accessible response and the distinctions lost by that response.
theorem common_budget {I J M N : Type*}
    [Fintype I] [Fintype J] [Fintype M] [Fintype N]
    (d : I → ℝ) (K : I → J → ℝ) (R : I → M → ℝ) (S : J → N → ℝ) :
    tv (push S (push K d))-tv (push R d) =
      hidden R d-hidden S (push K d)-hidden K d := by
  unfold hidden
  ring

theorem gain_le_hidden {I J M N : Type*}
    [Fintype I] [Fintype J] [Fintype M] [Fintype N]
    (d : I → ℝ) (K : I → J → ℝ) (R : I → M → ℝ) (S : J → N → ℝ)
    (hk : ∀ i j,0 ≤ K i j) (hks : ∀ i,∑ j,K i j=1)
    (hs : ∀ j n,0 ≤ S j n) (hss : ∀ j,∑ n,S j n=1) :
    tv (push S (push K d))-tv (push R d) ≤ hidden R d := by
  rw [common_budget]
  linarith [hidden_nonneg K d hk hks,hidden_nonneg S (push K d) hs hss]

theorem gain_iff {I J M N : Type*}
    [Fintype I] [Fintype J] [Fintype M] [Fintype N]
    (d : I → ℝ) (K : I → J → ℝ) (R : I → M → ℝ) (S : J → N → ℝ) :
    tv (push R d)<tv (push S (push K d)) ↔
      hidden S (push K d)+hidden K d<hidden R d := by
  have h := common_budget d K R S
  constructor <;> intro he <;> linarith

theorem tv_relabel {I J : Type*} [Fintype I] [Fintype J]
    (e : I ≃ J) (d : I → ℝ) : tv (fun j => d (e.symm j))=tv d := by
  unfold tv
  rw [e.symm.sum_comp (fun i => |d i|)]

theorem reversible_budget {I J M N : Type*}
    [Fintype I] [Fintype J] [Fintype M] [Fintype N]
    (e : I ≃ J) (d : I → ℝ) (R : I → M → ℝ) (S : J → N → ℝ) :
    tv (push S (fun j => d (e.symm j)))-tv (push R d) =
      hidden R d-hidden S (fun j => d (e.symm j)) := by
  rw [visible_change_identity,tv_relabel]
  ring

theorem no_new_contrast_from_equal_joint {I J : Type*} [Fintype I]
    (K : I → J → ℝ) (d : I → ℝ) (h : ∀ i,d i=0) :
    push K d = fun _ => 0 := by
  funext j
  simp [push,h]

-- Distinct laws need not have a common reduced channel. The split
-- below makes the extra contribution explicit (not a new source law).
theorem different_law_split {I J : Type*} [Fintype I]
    (p q : I → ℝ) (K L : I → J → ℝ) (j : J) :
    push K p j-push L q j =
      push K (fun i => p i-q i) j+push (fun i j => K i j-L i j) q j := by
  unfold push
  rw [← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem tv_add_le {I : Type*} [Fintype I] (a b : I → ℝ) :
    tv (fun i => a i+b i) ≤ tv a+tv b := by
  unfold tv
  have h : (∑ i,|a i+b i|) ≤ ∑ i,(|a i|+|b i|) :=
    Finset.sum_le_sum (fun i _ => abs_add_le _ _)
  rw [Finset.sum_add_distrib] at h
  linarith

theorem different_law_bound {I J : Type*} [Fintype I] [Fintype J]
    (p q : I → ℝ) (K L : I → J → ℝ)
    (hk : ∀ i j,0 ≤ K i j) (hks : ∀ i,∑ j,K i j=1) :
    tv (fun j => push K p j-push L q j) ≤
      tv (fun i => p i-q i)+tv (push (fun i j => K i j-L i j) q) := by
  simp_rw [different_law_split]
  apply le_trans (tv_add_le _ _)
  apply add_le_add_right
  exact contraction _ K hk hks

#print axioms common_budget
#print axioms gain_iff
#print axioms reversible_budget
#print axioms different_law_bound
end ReciprocalTranslation
end GTRCM
