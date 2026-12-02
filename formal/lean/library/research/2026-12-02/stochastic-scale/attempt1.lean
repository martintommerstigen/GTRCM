import GTRCM.ReciprocalTranslation
namespace GTRCM
namespace StochasticScale
open BigOperators ReciprocalTranslation

noncomputable def compose {I J L : Type*} [Fintype J]
    (K : I → J → ℝ) (P : J → L → ℝ) : I → L → ℝ :=
  fun i l => ∑ j,K i j*P j l

theorem push_compose {I J L : Type*} [Fintype I] [Fintype J]
    (K : I → J → ℝ) (P : J → L → ℝ) (p : I → ℝ) :
    push P (push K p)=push (compose K P) p := by
  funext l
  unfold push compose
  simp only [Finset.mul_sum,Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem weighted_tv_bound {I J : Type*} [Fintype I] [Fintype J]
    (D : I → J → ℝ) (p : I → ℝ) (hp : ∀ i,0≤p i) :
    tv (push D p) ≤ ∑ i,p i*tv (D i) := by
  unfold tv push
  have h : (∑ j,|∑ i,D i j*p i|) ≤ ∑ j,∑ i,|D i j*p i| :=
    Finset.sum_le_sum (fun j _ => Finset.abs_sum_le_sum_abs _ _)
  simp_rw [abs_mul,abs_of_nonneg (hp _)] at h
  rw [Finset.sum_comm] at h
  simp_rw [← Finset.sum_mul] at h
  rw [← Finset.sum_div]
  apply div_le_div_of_nonneg_right _ (by norm_num)
  calc
    _ ≤ ∑ i,(∑ j,|D i j|)*p i := h
    _ = _ := by
      apply Finset.sum_congr rfl
      intro i _
      ring

theorem row_error_bound {I J : Type*} [Fintype I] [Fintype J]
    (D : I → J → ℝ) (p : I → ℝ) (e : ℝ)
    (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1) (he : ∀ i,tv (D i)≤e) :
    tv (push D p)≤e := by
  calc
    _ ≤ ∑ i,p i*tv (D i) := weighted_tv_bound D p hp
    _ ≤ ∑ i,p i*e := Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (he i) (hp i))
    _ = e := by rw [← Finset.sum_mul,hs,one_mul]

theorem projected_step_defect {I J : Type*} [Fintype I] [Fintype J]
    (K : I → I → ℝ) (P : I → J → ℝ) (G : J → J → ℝ) (p : I → ℝ) :
    (fun j => push P (push K p) j-push G (push P p) j)=
      push (fun i j => compose K P i j-compose P G i j) p := by
  rw [push_compose,push_compose]
  funext j
  unfold push
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem exact_commutation {I J : Type*} [Fintype I] [Fintype J]
    (K : I → I → ℝ) (P : I → J → ℝ) (G : J → J → ℝ)
    (h : ∀ i j,compose K P i j=compose P G i j) (p : I → ℝ) :
    push P (push K p)=push G (push P p) := by
  rw [push_compose,push_compose]
  congr 1
  funext i j
  exact h i j

theorem one_step_error {I J : Type*} [Fintype I] [Fintype J]
    (K : I → I → ℝ) (P : I → J → ℝ) (G : J → J → ℝ) (p : I → ℝ) (q : J → ℝ)
    (e : ℝ) (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1)
    (hg : ∀ i j,0≤G i j) (hgs : ∀ i,∑ j,G i j=1)
    (he : ∀ i,tv (fun j => compose K P i j-compose P G i j)≤e) :
    tv (fun j => push P (push K p) j-push G q j)≤
      e+tv (fun j => push P p j-q j) := by
  have h : (fun j => push P (push K p) j-push G q j)=
    fun j => (push P (push K p) j-push G (push P p) j)+
      (push G (push P p) j-push G q j) := by funext j; ring
  rw [h]
  apply (tv_add_le _ _).trans
  apply add_le_add
  · rw [projected_step_defect]
    exact row_error_bound _ p e hp hs he
  · have hh : (fun j => push G (push P p) j-push G q j)=
      push G (fun j => push P p j-q j) := by
        funext j
        unfold push
        rw [← Finset.sum_sub_distrib]
        apply Finset.sum_congr rfl
        intro i _
        ring
    rw [hh]
    exact PhysicalTranslation.contraction _ G hg hgs

theorem accumulated_error {I J : Type*} [Fintype I] [Fintype J]
    (K : ℕ → I → I → ℝ) (P : I → J → ℝ) (G : ℕ → J → J → ℝ)
    (p : ℕ → I → ℝ) (q : ℕ → J → ℝ) (e : ℕ → ℝ)
    (hp : ∀ n i,0≤p n i) (hs : ∀ n,∑ i,p n i=1)
    (hg : ∀ n i j,0≤G n i j) (hgs : ∀ n i,∑ j,G n i j=1)
    (he : ∀ n i,tv (fun j => compose (K n) P i j-compose P (G n) i j)≤e n)
    (hstep : ∀ n,p (n+1)=push (K n) (p n))
    (hqstep : ∀ n,q (n+1)=push (G n) (q n)) (n : ℕ) :
    tv (fun j => push P (p n) j-q n j)≤
      tv (fun j => push P (p 0) j-q 0 j)+∑ i ∈ Finset.range n,e i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [hstep,hqstep,Finset.sum_range_succ]
    have h := one_step_error (K n) P (G n) (p n) (q n) (e n) (hp n) (hs n) (hg n) (hgs n) (he n)
    linarith only [h,ih]

end StochasticScale
end GTRCM
