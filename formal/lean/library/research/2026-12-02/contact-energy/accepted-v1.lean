import GTRCM.FiniteEnergy

namespace GTRCM
namespace ContactEnergy
open BigOperators

noncomputable def dot {I : Type*} [Fintype I] (b x : I → ℝ) : ℝ := ∑ i, b i*x i
noncomputable def sqNorm {I : Type*} [Fintype I] (x : I → ℝ) : ℝ := ∑ i, (x i)^2

theorem sqNorm_nonneg {I : Type*} [Fintype I] (x : I → ℝ) : 0 ≤ sqNorm x := by
  unfold sqNorm
  exact Finset.sum_nonneg (fun i _ => sq_nonneg (x i))

theorem residual_square {I : Type*} [Fintype I] (b x : I → ℝ) (k : ℝ) :
    sqNorm (fun i => x i-k*b i) = sqNorm x-2*k*dot b x+k^2*sqNorm b := by
  unfold sqNorm dot
  simp_rw [show ∀ i, (x i-k*b i)^2=(x i)^2-(2*k)*(b i*x i)+k^2*(b i)^2 by intro i; ring]
  simp only [Finset.sum_add_distrib,Finset.sum_sub_distrib,Finset.mul_sum]

theorem projection_residual {I : Type*} [Fintype I] (b x : I → ℝ) (h : 0 < sqNorm b) :
    sqNorm (fun i => x i-(dot b x/sqNorm b)*b i) =
      sqNorm x-(dot b x)^2/sqNorm b := by
  rw [residual_square]
  field_simp [ne_of_gt h]
  ring

theorem sharp_force_bound {I : Type*} [Fintype I] (b x : I → ℝ) (h : 0 < sqNorm b) :
    (dot b x)^2 ≤ sqNorm b*sqNorm x := by
  have hh := sqNorm_nonneg (fun i => x i-(dot b x/sqNorm b)*b i)
  rw [projection_residual b x h] at hh
  have e := (div_le_iff₀ h).mp (sub_nonneg.mp hh)
  simpa [mul_comm] using e

theorem projection_orthogonal {I : Type*} [Fintype I] (b x : I → ℝ) (h : 0 < sqNorm b) :
    dot b (fun i => x i-(dot b x/sqNorm b)*b i) = 0 := by
  unfold dot sqNorm at *
  simp_rw [mul_sub,show ∀ i, b i*((∑ j,b j*x j)/(∑ j,(b j)^2)*b i) =
    ((∑ j,b j*x j)/(∑ j,(b j)^2))*(b i)^2 by intro i; ring]
  rw [Finset.sum_sub_distrib,← Finset.mul_sum]
  field_simp [ne_of_gt h]

theorem energy_partition {I : Type*} [Fintype I] (b x y : I → ℝ) (h : 0 < sqNorm b) :
    (sqNorm x+sqNorm y)/2 =
      ((dot b x)^2+(dot b y)^2)/(2*sqNorm b)+
      (sqNorm (fun i => x i-(dot b x/sqNorm b)*b i)+
       sqNorm (fun i => y i-(dot b y/sqNorm b)*b i))/2 := by
  rw [projection_residual b x h,projection_residual b y h]
  field_simp [ne_of_gt h]
  ring

theorem energy_contact_bound {I : Type*} [Fintype I] (b x y : I → ℝ) (h : 0 < sqNorm b) :
    (dot b x)^2+(dot b y)^2 ≤ sqNorm b*(sqNorm x+sqNorm y) := by
  have hx := sharp_force_bound b x h
  have hy := sharp_force_bound b y h
  linarith only [hx,hy,mul_add (sqNorm b) (sqNorm x) (sqNorm y)]

-- All modes in a group have the same nonzero frequency. x=w*r,y=u,b=c/w.
-- Derivatives are named dx,dy, with the original common scalar contact v.
theorem common_frequency_port {I : Type*} [Fintype I]
    (b x y dx dy : I → ℝ) (w v : ℝ)
    (hx : ∀ i,dx i=w*y i-b i*v) (hy : ∀ i,dy i=-w*x i) :
    dot b dx=w*dot b y-sqNorm b*v ∧ dot b dy=-w*dot b x := by
  unfold dot sqNorm
  constructor
  · simp_rw [hx,mul_sub,show ∀ i,b i*(w*y i)=w*(b i*y i) by intro i; ring,
      show ∀ i,b i*(b i*v)=(b i)^2*v by intro i; ring]
    rw [Finset.sum_sub_distrib,Finset.mul_sum,Finset.sum_mul]
  · simp_rw [hy,show ∀ i,b i*(-w*x i)=(-w)*(b i*x i) by intro i; ring]
    rw [Finset.mul_sum]

theorem common_frequency_dark {I : Type*} [Fintype I]
    (b x y dx dy : I → ℝ) (w v : ℝ) (h : 0 < sqNorm b)
    (hx : ∀ i,dx i=w*y i-b i*v) (hy : ∀ i,dy i=-w*x i) :
    (∀ i,dx i-(dot b dx/sqNorm b)*b i=w*(y i-(dot b y/sqNorm b)*b i)) ∧
    (∀ i,dy i-(dot b dy/sqNorm b)*b i=-w*(x i-(dot b x/sqNorm b)*b i)) := by
  obtain ⟨h1,h2⟩ := common_frequency_port b x y dx dy w v hx hy
  constructor <;> intro i
  · rw [hx,h1]
    field_simp [ne_of_gt h]
    ring
  · rw [hy,h2]
    field_simp [ne_of_gt h]
    ring

theorem dark_power_zero (w x y : ℝ) :
    x*(w*y)+y*(-w*x)=0 := by ring

-- Two equal-weight modes: a purely antisymmetric state stores energy but
-- supplies no net force at either quadrature.
theorem dark_pair (p q : ℝ) :
    p+(-p)=0 ∧ q+(-q)=0 ∧ (p^2+(-p)^2+q^2+(-q)^2)/2=p^2+q^2 := by
  constructor
  · ring
  constructor <;> ring

-- Small detuning is not exact darkness: port acceleration depends on frequency.
theorem detuned_pair (w1 w2 p : ℝ) :
    -w1*p+(-w2)*(-p)=(w2-w1)*p := by ring


theorem dot_derivative {I : Type*} [Fintype I]
    (b : I → ℝ) (x : I → ℝ → ℝ) (dx : I → ℝ) (t : ℝ)
    (hx : ∀ i,HasDerivAt (x i) (dx i) t) :
    HasDerivAt (fun s => dot b (fun i => x i s)) (dot b dx) t := by
  unfold dot
  exact HasDerivAt.sum (u := Finset.univ) (fun i _ => (hx i).const_mul (b i))

theorem dark_derivative {I : Type*} [Fintype I]
    (b : I → ℝ) (x y : I → ℝ → ℝ) (v : ℝ → ℝ) (w t : ℝ)
    (h : 0 < sqNorm b)
    (hx : ∀ i,HasDerivAt (x i) (w*y i t-b i*v t) t)
    (hy : ∀ i,HasDerivAt (y i) (-w*x i t) t) (j : I) :
    HasDerivAt (fun s => x j s-(dot b (fun i => x i s)/sqNorm b)*b j)
      (w*(y j t-(dot b (fun i => y i t)/sqNorm b)*b j)) t ∧
    HasDerivAt (fun s => y j s-(dot b (fun i => y i s)/sqNorm b)*b j)
      (-w*(x j t-(dot b (fun i => x i t)/sqNorm b)*b j)) t := by
  let dx : I → ℝ := fun i => w*y i t-b i*v t
  let dy : I → ℝ := fun i => -w*x i t
  obtain ⟨h1,h2⟩ := common_frequency_dark b (fun i => x i t) (fun i => y i t)
    dx dy w (v t) h (fun _ => rfl) (fun _ => rfl)
  constructor
  · have he := (hx j).sub (((dot_derivative b x dx t hx).div_const (sqNorm b)).mul_const (b j))
    exact h1 j ▸ he
  · have he := (hy j).sub (((dot_derivative b y dy t hy).div_const (sqNorm b)).mul_const (b j))
    exact h2 j ▸ he

theorem oscillator_energy_derivative (x y : ℝ → ℝ) (w t : ℝ)
    (hx : HasDerivAt x (w*y t) t) (hy : HasDerivAt y (-w*x t) t) :
    HasDerivAt (fun s => (x s)^2+(y s)^2) 0 t := by
  convert (hx.pow 2).add (hy.pow 2) using 1
  ring

theorem dark_energy_const {I : Type*} [Fintype I]
    (b : I → ℝ) (x y : I → ℝ → ℝ) (v : ℝ → ℝ) (w : ℝ)
    (h : 0 < sqNorm b)
    (hx : ∀ i t,HasDerivAt (x i) (w*y i t-b i*v t) t)
    (hy : ∀ i t,HasDerivAt (y i) (-w*x i t) t) (s t : ℝ) (j : I) :
    (x j s-(dot b (fun i => x i s)/sqNorm b)*b j)^2+
    (y j s-(dot b (fun i => y i s)/sqNorm b)*b j)^2 =
    (x j t-(dot b (fun i => x i t)/sqNorm b)*b j)^2+
    (y j t-(dot b (fun i => y i t)/sqNorm b)*b j)^2 := by
  let X : ℝ → ℝ := fun q => x j q-(dot b (fun i => x i q)/sqNorm b)*b j
  let Y : ℝ → ℝ := fun q => y j q-(dot b (fun i => y i q)/sqNorm b)*b j
  have he (q : ℝ) : HasDerivAt (fun p => (X p)^2+(Y p)^2) 0 q := by
    obtain ⟨h1,h2⟩ := dark_derivative b x y v w q h (fun i => hx i q) (fun i => hy i q) j
    exact oscillator_energy_derivative X Y w q h1 h2
  exact is_const_of_deriv_eq_zero (fun q => (he q).differentiableAt) (fun q => (he q).deriv) s t

theorem force_bound_attained {I : Type*} [Fintype I] (b : I → ℝ) (k : ℝ) :
    (dot b (fun i => k*b i))^2 = sqNorm b*sqNorm (fun i => k*b i) := by
  unfold dot sqNorm
  simp_rw [show ∀ i,b i*(k*b i)=k*(b i)^2 by intro i; ring,mul_pow]
  simp only [← Finset.mul_sum]
  ring



theorem dot_add {I : Type*} [Fintype I] (b x z : I → ℝ) :
    dot b (fun i => x i+z i)=dot b x+dot b z := by
  unfold dot
  simp_rw [mul_add]
  rw [Finset.sum_add_distrib]

-- A perturbation in the dark invariant sector changes no contact force.
theorem dark_addition_invisible {I : Type*} [Fintype I] (b x z : I → ℝ)
    (hz : dot b z=0) : dot b (fun i => x i+z i)=dot b x := by
  rw [dot_add,hz,add_zero]

theorem bright_power_balance (S w F G v : ℝ) (h : S ≠ 0) :
    (2*F*(w*G-S*v)+2*G*(-w*F))/(2*S) = -F*v := by
  field_simp
  ring

-- Same preparation difference is a solution of the homogeneous equations
-- for the same driving v. The coupling law is not changed by the state.
theorem same_drive_difference (w b x1 x2 y1 y2 v : ℝ) :
    (w*y1-b*v)-(w*y2-b*v)=w*(y1-y2) ∧
    (-w*x1)-(-w*x2)=-w*(x1-x2) := by constructor <;> ring

theorem drive_difference_derivative (w b : ℝ)
    (x1 x2 y1 y2 v : ℝ → ℝ) (t : ℝ)
    (hx1 : HasDerivAt x1 (w*y1 t-b*v t) t)
    (hx2 : HasDerivAt x2 (w*y2 t-b*v t) t)
    (hy1 : HasDerivAt y1 (-w*x1 t) t)
    (hy2 : HasDerivAt y2 (-w*x2 t) t) :
    HasDerivAt (fun s => x1 s-x2 s) (w*(y1 t-y2 t)) t ∧
    HasDerivAt (fun s => y1 s-y2 s) (-w*(x1 t-x2 t)) t := by
  obtain ⟨h1,h2⟩ := same_drive_difference w b (x1 t) (x2 t) (y1 t) (y2 t) (v t)
  exact ⟨h1 ▸ hx1.sub hx2,h2 ▸ hy1.sub hy2⟩

theorem same_drive_difference_energy_const (w b : ℝ)
    (x1 x2 y1 y2 v : ℝ → ℝ)
    (hx1 : ∀ t,HasDerivAt x1 (w*y1 t-b*v t) t)
    (hx2 : ∀ t,HasDerivAt x2 (w*y2 t-b*v t) t)
    (hy1 : ∀ t,HasDerivAt y1 (-w*x1 t) t)
    (hy2 : ∀ t,HasDerivAt y2 (-w*x2 t) t) (s t : ℝ) :
    (x1 s-x2 s)^2+(y1 s-y2 s)^2=(x1 t-x2 t)^2+(y1 t-y2 t)^2 := by
  have he (q : ℝ) : HasDerivAt (fun p => (x1 p-x2 p)^2+(y1 p-y2 p)^2) 0 q := by
    obtain ⟨h1,h2⟩ := drive_difference_derivative w b x1 x2 y1 y2 v q
      (hx1 q) (hx2 q) (hy1 q) (hy2 q)
    exact oscillator_energy_derivative (fun p => x1 p-x2 p) (fun p => y1 p-y2 p) w q h1 h2
  exact is_const_of_deriv_eq_zero (fun q => (he q).differentiableAt) (fun q => (he q).deriv) s t


#print axioms sqNorm_nonneg
#print axioms residual_square
#print axioms projection_residual
#print axioms sharp_force_bound
#print axioms projection_orthogonal
#print axioms energy_partition
#print axioms energy_contact_bound
#print axioms common_frequency_port
#print axioms common_frequency_dark
#print axioms dark_power_zero
#print axioms dark_pair
#print axioms detuned_pair
#print axioms dot_derivative
#print axioms dark_derivative
#print axioms oscillator_energy_derivative
#print axioms dark_energy_const
#print axioms force_bound_attained
#print axioms dot_add
#print axioms dark_addition_invisible
#print axioms bright_power_balance
#print axioms same_drive_difference
#print axioms drive_difference_derivative
#print axioms same_drive_difference_energy_const

end ContactEnergy
end GTRCM
