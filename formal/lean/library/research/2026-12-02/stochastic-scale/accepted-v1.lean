import GTRCM.ReciprocalTranslation
namespace GTRCM
namespace StochasticScale
open BigOperators ReciprocalTranslation

noncomputable def compose {I J L : Type*} [Fintype J]
    (K : I → J → ℝ) (P : J → L → ℝ) : I → L → ℝ :=
  fun i l => ∑ j,K i j*P j l

theorem push_compose {I J L : Type*} [Fintype I] [Fintype J]
    (K : I → J → ℝ) (P : J → L → ℝ) (p : I → ℝ) :
    ReciprocalTranslation.push P (ReciprocalTranslation.push K p)=ReciprocalTranslation.push (compose K P) p := by
  funext l
  unfold ReciprocalTranslation.push compose
  simp only [Finset.mul_sum,Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem weighted_tv_bound {I J : Type*} [Fintype I] [Fintype J]
    (D : I → J → ℝ) (p : I → ℝ) (hp : ∀ i,0≤p i) :
    tv (ReciprocalTranslation.push D p) ≤ ∑ i,p i*tv (D i) := by
  unfold tv ReciprocalTranslation.push
  have h : (∑ j,|∑ i,D i j*p i|) ≤ ∑ j,∑ i,|D i j*p i| :=
    Finset.sum_le_sum (fun j _ => Finset.abs_sum_le_sum_abs _ _)
  simp_rw [abs_mul,abs_of_nonneg (hp _)] at h
  rw [Finset.sum_comm] at h
  simp_rw [← Finset.sum_mul] at h
  simp_rw [← mul_div_assoc]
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
    tv (ReciprocalTranslation.push D p)≤e := by
  calc
    _ ≤ ∑ i,p i*tv (D i) := weighted_tv_bound D p hp
    _ ≤ ∑ i,p i*e := Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (he i) (hp i))
    _ = e := by rw [← Finset.sum_mul,hs,one_mul]

theorem projected_step_defect {I J : Type*} [Fintype I] [Fintype J]
    (K : I → I → ℝ) (P : I → J → ℝ) (G : J → J → ℝ) (p : I → ℝ) :
    (fun j => ReciprocalTranslation.push P (ReciprocalTranslation.push K p) j-ReciprocalTranslation.push G (ReciprocalTranslation.push P p) j)=
      ReciprocalTranslation.push (fun i j => compose K P i j-compose P G i j) p := by
  rw [push_compose,push_compose]
  funext j
  unfold ReciprocalTranslation.push
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem exact_commutation {I J : Type*} [Fintype I] [Fintype J]
    (K : I → I → ℝ) (P : I → J → ℝ) (G : J → J → ℝ)
    (h : ∀ i j,compose K P i j=compose P G i j) (p : I → ℝ) :
    ReciprocalTranslation.push P (ReciprocalTranslation.push K p)=ReciprocalTranslation.push G (ReciprocalTranslation.push P p) := by
  rw [push_compose,push_compose]
  funext j
  unfold ReciprocalTranslation.push
  apply Finset.sum_congr rfl
  intro i _
  rw [h i j]

theorem one_step_error {I J : Type*} [Fintype I] [Fintype J]
    (K : I → I → ℝ) (P : I → J → ℝ) (G : J → J → ℝ) (p : I → ℝ) (q : J → ℝ)
    (e : ℝ) (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1)
    (hg : ∀ i j,0≤G i j) (hgs : ∀ i,∑ j,G i j=1)
    (he : ∀ i,tv (fun j => compose K P i j-compose P G i j)≤e) :
    tv (fun j => ReciprocalTranslation.push P (ReciprocalTranslation.push K p) j-ReciprocalTranslation.push G q j)≤
      e+tv (fun j => ReciprocalTranslation.push P p j-q j) := by
  have h : (fun j => ReciprocalTranslation.push P (ReciprocalTranslation.push K p) j-ReciprocalTranslation.push G q j)=
    fun j => (ReciprocalTranslation.push P (ReciprocalTranslation.push K p) j-ReciprocalTranslation.push G (ReciprocalTranslation.push P p) j)+
      (ReciprocalTranslation.push G (ReciprocalTranslation.push P p) j-ReciprocalTranslation.push G q j) := by funext j; ring
  rw [h]
  apply (tv_add_le _ _).trans
  apply add_le_add
  · rw [projected_step_defect]
    exact row_error_bound _ p e hp hs he
  · have hh : (fun j => ReciprocalTranslation.push G (ReciprocalTranslation.push P p) j-ReciprocalTranslation.push G q j)=
      ReciprocalTranslation.push G (fun j => ReciprocalTranslation.push P p j-q j) := by
        funext j
        unfold ReciprocalTranslation.push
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
    (hstep : ∀ n,p (n+1)=ReciprocalTranslation.push (K n) (p n))
    (hqstep : ∀ n,q (n+1)=ReciprocalTranslation.push (G n) (q n)) (n : ℕ) :
    tv (fun j => ReciprocalTranslation.push P (p n) j-q n j)≤
      tv (fun j => ReciprocalTranslation.push P (p 0) j-q 0 j)+∑ i ∈ Finset.range n,e i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [hstep,hqstep,Finset.sum_range_succ]
    have h := one_step_error (K n) P (G n) (p n) (q n) (e n) (hp n) (hs n) (hg n) (hgs n) (he n)
    linarith only [h,ih]


noncomputable def point {I : Type*} (i : I) : I → ℝ := by
  classical
  exact
  fun j => if j=i then 1 else 0

theorem push_point {I J : Type*} [Fintype I] (K : I → J → ℝ) (i : I) :
    ReciprocalTranslation.push K (point i)=K i := by
  classical
  funext j
  unfold ReciprocalTranslation.push point
  simp

theorem exact_closure_iff {I J : Type*} [Fintype I] [Fintype J]
    (K : I → I → ℝ) (P : I → J → ℝ) (G : J → J → ℝ) :
    (∀ p : I → ℝ,ReciprocalTranslation.push P (ReciprocalTranslation.push K p)=
      ReciprocalTranslation.push G (ReciprocalTranslation.push P p)) ↔
      ∀ i j,compose K P i j=compose P G i j := by
  constructor
  · intro h i j
    have he := h (point i)
    rw [push_compose,push_compose,push_point,push_point] at he
    exact congrFun he j
  · intro h p
    exact exact_commutation K P G h p

theorem same_record_obstruction {I J : Type*} [Fintype I] [Fintype J]
    (K : I → I → ℝ) (P : I → J → ℝ) (i i' : I)
    (he : P i=P i') (hd : compose K P i≠compose K P i') :
    ¬ ∃ G : J → J → ℝ,∀ p : I → ℝ,
      ReciprocalTranslation.push P (ReciprocalTranslation.push K p)=
      ReciprocalTranslation.push G (ReciprocalTranslation.push P p) := by
  rintro ⟨G,h⟩
  have h1 := h (point i)
  have h2 := h (point i')
  rw [push_compose,push_point,push_point] at h1 h2
  rw [he] at h1
  exact hd (h1.trans h2.symm)

theorem row_error_attained {I J : Type*} [Fintype I] [Fintype J]
    (D : I → J → ℝ) (i : I) :
    tv (ReciprocalTranslation.push D (point i))=tv (D i) := by
  rw [push_point]

#print axioms push_compose
#print axioms weighted_tv_bound
#print axioms row_error_bound
#print axioms projected_step_defect
#print axioms exact_commutation
#print axioms one_step_error
#print axioms accumulated_error
#print axioms push_point
#print axioms exact_closure_iff
#print axioms same_record_obstruction
#print axioms row_error_attained

end StochasticScale
end GTRCM

