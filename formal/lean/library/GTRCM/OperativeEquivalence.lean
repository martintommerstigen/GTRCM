import GTRCM.OperativeMathematics
namespace GTRCM.OperativeEquivalence
open OperativeMathematics

section General
variable {X Y Z A I : Type*}

-- Two-way matching of realized binary consequences, not identical carriers.
def Match (T : X → X → X → Prop) (U : Y → Y → Y → Prop)
    (R : X → Y → Prop) : Prop :=
  ∀ x y a b, R x a → R y b →
    (∀ z,T x y z → ∃ c,U a b c ∧ R z c) ∧
    (∀ c,U a b c → ∃ z,T x y z ∧ R z c)

theorem match_reverse (T : X → X → X → Prop) (U : Y → Y → Y → Prop)
    (R : X → Y → Prop) (h : Match T U R) :
    Match U T (fun a x => R x a) := by
  intro a b x y hx hy
  exact ⟨(h x y a b hx hy).2,(h x y a b hx hy).1⟩

theorem match_compose (T : X → X → X → Prop) (U : Y → Y → Y → Prop)
    (V : Z → Z → Z → Prop) (R : X → Y → Prop) (S : Y → Z → Prop)
    (h : Match T U R) (k : Match U V S) :
    Match T V (fun x a => ∃ y,R x y ∧ S y a) := by
  rintro x y a b ⟨p,hxp,hpa⟩ ⟨q,hyq,hqb⟩
  constructor
  · intro z hz
    obtain ⟨r,hr,hzr⟩ := (h x y p q hxp hyq).1 z hz
    obtain ⟨c,hc,hrc⟩ := (k p q a b hpa hqb).1 r hr
    exact ⟨c,hc,r,hzr,hrc⟩
  · intro c hc
    obtain ⟨r,hr,hrc⟩ := (k p q a b hpa hqb).2 c hc
    obtain ⟨z,hz,hzr⟩ := (h x y p q hxp hyq).2 r hr
    exact ⟨z,hz,r,hzr,hrc⟩

theorem match_expr_forward (T : X → X → X → Prop) (U : Y → Y → Y → Prop)
    (R : X → Y → Prop) (h : Match T U R)
    (v : I → X) (w : I → Y) (hv : ∀ i,R (v i) (w i))
    (e : Expr I) (z : X) (hz : Realizes T v e z) :
    ∃ c,Realizes U w e c ∧ R z c := by
  induction hz with
  | atom i => exact ⟨w i,Realizes.atom i,hv i⟩
  | @join p q x y z hp hq ht ihp ihq =>
    obtain ⟨a,ha,hxa⟩ := ihp
    obtain ⟨b,hb,hyb⟩ := ihq
    obtain ⟨c,hc,hzc⟩ := (h x y a b hxa hyb).1 z ht
    exact ⟨c,Realizes.join ha hb hc,hzc⟩

theorem match_expr_backward (T : X → X → X → Prop) (U : Y → Y → Y → Prop)
    (R : X → Y → Prop) (h : Match T U R)
    (v : I → X) (w : I → Y) (hv : ∀ i,R (v i) (w i))
    (e : Expr I) (c : Y) (hc : Realizes U w e c) :
    ∃ z,Realizes T v e z ∧ R z c :=
  match_expr_forward U T _ (match_reverse T U R h) w v hv e c hc

def Observed (T : X → X → X → Prop) (r : X → A)
    (v : I → X) (e : Expr I) (a : A) : Prop :=
  ∃ z,Realizes T v e z ∧ r z=a

theorem match_observed (T : X → X → X → Prop) (U : Y → Y → Y → Prop)
    (r : X → A) (s : Y → A) (R : X → Y → Prop)
    (h : Match T U R) (hr : ∀ x y,R x y → r x=s y)
    (v : I → X) (w : I → Y) (hv : ∀ i,R (v i) (w i))
    (e : Expr I) (a : A) :
    Observed T r v e a ↔ Observed U s w e a := by
  constructor
  · rintro ⟨z,hz,he⟩
    obtain ⟨c,hc,hrc⟩ := match_expr_forward T U R h v w hv e z hz
    exact ⟨c,hc,(hr z c hrc).symm.trans he⟩
  · rintro ⟨c,hc,he⟩
    obtain ⟨z,hz,hrz⟩ := match_expr_backward T U R h v w hv e c hc
    exact ⟨z,hz,(hr z c hrz).trans he⟩

-- Exact local abstraction: not just existential availability over a fibre.
def Exact (T : X → X → X → Prop) (r : X → A)
    (C : A → A → A → Prop) : Prop :=
  ∀ x y a, (∃ z,T x y z ∧ r z=a) ↔ C (r x) (r y) a

theorem exact_match (T : X → X → X → Prop) (r : X → A)
    (C : A → A → A → Prop) (h : Exact T r C) :
    Match T C (fun x a => r x=a) := by
  intro x y a b hx hy
  subst a
  subst b
  constructor
  · intro z hz
    exact ⟨r z,(h x y (r z)).mp ⟨z,hz,rfl⟩,rfl⟩
  · intro c hc
    exact (h x y c).mpr hc

theorem exact_expr (T : X → X → X → Prop) (r : X → A)
    (C : A → A → A → Prop) (h : Exact T r C)
    (v : I → X) (e : Expr I) (a : A) :
    Observed T r v e a ↔ Realizes C (r ∘ v) e a := by
  constructor
  · rintro ⟨z,hz,he⟩
    obtain ⟨c,hc,hr⟩ := match_expr_forward T C _ (exact_match T r C h)
      v (r ∘ v) (fun _ => rfl) e z hz
    have hc' : c=a := hr.symm.trans he
    simpa only [hc'] using hc
  · intro ha
    obtain ⟨z,hz,he⟩ := match_expr_backward T C _ (exact_match T r C h)
      v (r ∘ v) (fun _ => rfl) e a ha
    exact ⟨z,hz,he⟩

theorem atom_output (T : X → X → X → Prop) (v : I → X) (i : I) (z : X)
    (h : Realizes T v (.atom i) z) : z=v i := by
  cases h
  rfl

theorem pair_expr_iff (T : X → X → X → Prop) (v : I → X) (i j : I) (z : X) :
    Realizes T v (.join (.atom i) (.atom j)) z ↔ T (v i) (v j) z := by
  constructor
  · intro h
    cases h with
    | join hp hq ht =>
      rw [atom_output T v i _ hp,atom_output T v j _ hq] at ht
      exact ht
  · intro h
    exact Realizes.join (Realizes.atom i) (Realizes.atom j) h

theorem all_expressions_iff_exact (T : X → X → X → Prop) (r : X → A)
    (C : A → A → A → Prop) :
    (∀ (v : Bool → X) (e : Expr Bool) a,
      Observed T r v e a ↔ Realizes C (r ∘ v) e a) ↔ Exact T r C := by
  constructor
  · intro h x y a
    let v : Bool → X := fun b => if b then y else x
    have he := h v (.join (.atom false) (.atom true)) a
    constructor
    · rintro ⟨z,hz,hza⟩
      have ht : Realizes T v (.join (.atom false) (.atom true)) z :=
        (pair_expr_iff T v false true z).mpr hz
      exact (pair_expr_iff C (r ∘ v) false true a).mp (he.mp ⟨z,ht,hza⟩)
    · intro ha
      have ht := (pair_expr_iff C (r ∘ v) false true a).mpr ha
      obtain ⟨z,hz,hza⟩ := he.mpr ht
      exact ⟨z,(pair_expr_iff T v false true z).mp hz,hza⟩
  · intro h v e a
    exact exact_expr T r C h v e a

theorem cross_regime (T : X → X → X → Prop) (U : Y → Y → Y → Prop)
    (r : X → A) (s : Y → A) (C : A → A → A → Prop)
    (h : Exact T r C) (k : Exact U s C)
    (v : I → X) (w : I → Y) (hv : ∀ i,r (v i)=s (w i))
    (e : Expr I) (a : A) :
    Observed T r v e a ↔ Observed U s w e a := by
  have he : r ∘ v = s ∘ w := funext hv
  rw [exact_expr T r C h,exact_expr U s C k,he]

-- Local replacement across an entire fibre is necessary and sufficient
-- for the existentially projected operation to be exact.
theorem available_exact_iff (T : X → X → X → Prop) (r : X → A) :
    Exact T r (Available T r) ↔
    ∀ x y u v z,r x=r u → r y=r v → T x y z →
      ∃ w,T u v w ∧ r w=r z := by
  constructor
  · intro h x y u v z hx hy hz
    apply (h u v (r z)).mpr
    exact ⟨x,y,z,hz,hx,hy,rfl⟩
  · intro h x y a
    constructor
    · rintro ⟨z,hz,hza⟩
      exact ⟨x,y,z,hz,rfl,rfl,hza⟩
    · rintro ⟨u,v,z,hz,hu,hv,ha⟩
      obtain ⟨w,hw,he⟩ := h u v x y z hu hv hz
      exact ⟨w,hw,he.trans ha⟩

theorem local_obstruction (T : X → X → X → Prop) (r : X → A)
    (x y u v z : X) (hx : r x=r u) (hy : r y=r v)
    (hz : T x y z) (hn : ¬ ∃ w,T u v w ∧ r w=r z) :
    ¬ ∃ C : A → A → A → Prop,Exact T r C := by
  rintro ⟨C,h⟩
  apply hn
  apply (h u v (r z)).mpr
  rw [← hx,← hy]
  exact (h x y (r z)).mp ⟨z,hz,rfl⟩
end General

theorem gate_not_exact :
    ¬ ∃ C : Bool → Bool → Bool → Prop,Exact gate Prod.fst C := by
  apply local_obstruction gate Prod.fst (false,true) (false,true)
    (false,false) (false,true) (false,false) rfl rfl
  · exact ⟨rfl,rfl⟩
  · rintro ⟨w,h,_⟩
    exact Bool.noConfusion h.1

#print axioms match_reverse
#print axioms match_compose
#print axioms match_expr_forward
#print axioms match_expr_backward
#print axioms match_observed
#print axioms exact_match
#print axioms exact_expr
#print axioms atom_output
#print axioms pair_expr_iff
#print axioms all_expressions_iff_exact
#print axioms cross_regime
#print axioms available_exact_iff
#print axioms local_obstruction
#print axioms gate_not_exact
end GTRCM.OperativeEquivalence
