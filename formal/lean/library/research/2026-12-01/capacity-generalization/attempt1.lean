import GTRCM.RegenerativeAccess
open BigOperators
namespace GTRCM
namespace CapacityGeneralization

-- Incidence weights B encode a chosen candidate graph, not ontology.
def Balanced {N E : Type*} [Fintype E]
    (B : N → E → ℝ) (x : E → ℝ) : Prop :=
  ∀ i, ∑ e, B i e*x e=0

noncomputable def demand {N E : Type*} [Fintype E]
    (B : N → E → ℝ) (w : E → ℝ) (i : N) : ℝ :=
  ∑ e,B i e*(w e)^2

-- Exact perturbation identity: the linear term in every nodal
-- demand vanishes, irrespective of the number of incident edges.
theorem balanced_demand {N E : Type*} [Fintype E]
    (B : N → E → ℝ) (x : E → ℝ) (w t : ℝ)
    (hb : Balanced B x) (i : N) :
    demand B (fun e => w+t*x e) i =
      demand B (fun _ => w) i+t^2*demand B x i := by
  unfold demand
  have hh : (∑ e,B i e*(w+t*x e)^2) =
      ∑ e,(B i e*w^2+2*w*t*(B i e*x e)+t^2*(B i e*(x e)^2)) := by
    apply Finset.sum_congr rfl
    intro e _
    ring
  rw [hh,Finset.sum_add_distrib,Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,hb i]
  ring

-- The exact scalar derivative of the local edge response at a
-- positive uniform equilibrium, holding endpoint availability fixed.
noncomputable def edgeDrift (h d u v w : ℝ) : ℝ :=
  w*(h-d+u*w^2-v*w^4)

theorem edge_derivative (h d u v w : ℝ)
    (he : h-d+u*w^2-v*w^4=0) :
    HasDerivAt (edgeDrift h d u v) (2*w^2*(u-2*v*w^2)) w := by
  unfold edgeDrift
  convert (hasDerivAt_id w).mul
    (((hasDerivAt_const w (h-d)).add ((hasDerivAt_id w).pow 2 |>.const_mul u)).sub
      ((hasDerivAt_id w).pow 4 |>.const_mul v)) using 1 <;> simp <;> nlinarith only [he]

-- First variation of the chosen dynamic-capacity model. The two nodal
-- channels are c and h; their coefficients are intentionally arbitrary.
noncomputable def linearized {N E : Type*} [Fintype N] [Fintype E]
    (B : N → E → ℝ) (lam w a b c d : ℝ)
    (x : E → ℝ) (y z : N → ℝ) :
    (E → ℝ) × (N → ℝ) × (N → ℝ) :=
  (fun e => lam*x e+w*(∑ i,B i e*z i),
   fun i => a*(∑ e,B i e*x e)-b*y i,
   fun i => y i-c*z i-d*(∑ e,B i e*x e))

theorem balanced_mode {N E : Type*} [Fintype N] [Fintype E]
    (B : N → E → ℝ) (lam w a b c d : ℝ)
    (x : E → ℝ) (hb : Balanced B x) :
    linearized B lam w a b c d x (fun _ => 0) (fun _ => 0) =
      (fun e => lam*x e,fun _ => 0,fun _ => 0) := by
  unfold linearized
  simp [hb]

theorem positive_mode {N E : Type*} [Fintype N] [Fintype E]
    (B : N → E → ℝ) (w u v a b c d : ℝ)
    (x : E → ℝ) (hb : Balanced B x)
    (hw : w≠0) (hu : 2*v*w^2<u) (e : E) (hx : x e≠0) :
    |x e|*0 < |(linearized B (2*w^2*(u-2*v*w^2)) (w/2) a b c d x (fun _ => 0) (fun _ => 0)).1 e| := by
  rw [balanced_mode B _ _ _ _ _ _ x hb]
  simp only [mul_zero]
  exact abs_pos.mpr (mul_ne_zero (ne_of_gt (mul_pos (by positivity : 0<2*w^2) (sub_pos.mpr hu))) hx)

-- A deterministic equivariant dynamics preserves exact symmetry.
-- No selected pattern, global state of nature or privileged clock.
theorem symmetry_preserved {X : Type*} (F g : X → X)
    (he : ∀ x, F (g x)=g (F x)) (x : X) (hx : g x=x) (n : ℕ) :
    g ((F^[n]) x)=(F^[n]) x := by
  induction n with
  | zero => simpa using hx
  | succ n ih =>
    rw [Function.iterate_succ_apply',← he,ih]

#print axioms balanced_demand
#print axioms edge_derivative
#print axioms balanced_mode
#print axioms symmetry_preserved
end CapacityGeneralization
end GTRCM
