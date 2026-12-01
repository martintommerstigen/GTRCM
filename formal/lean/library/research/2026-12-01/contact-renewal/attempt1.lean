import GTRCM.CapacityGeneralization
namespace GTRCM
namespace ContactRenewal

-- Stipulated local wedge. The two support phases are unchanged.
-- An inactive register carries an oriented gauge-invariant offset;
-- an active register carries a comparison phase. Fuel is local to
-- the represented mobile contact token. Not a physical GEN.
def gate {A : Type*} [AddCommGroup A] (p : A) :
    Bool × ℕ × A → Bool × ℕ × A
  | (true,f,a) => (false,f+1,a-p)
  | (false,0,a) => (false,0,a)
  | (false,f+1,a) => (true,f,a+p)

def gauge {A : Type*} [AddCommGroup A] (g : A) :
    Bool × ℕ × A → Bool × ℕ × A
  | (true,f,a) => (true,f,a+g)
  | (false,f,a) => (false,f,a)

def ledger {A : Type*} (s : Bool × ℕ × A) : ℕ :=
  s.2.1 + if s.1 then 1 else 0

theorem gate_inverse {A : Type*} [AddCommGroup A] (p : A)
    (s : Bool × ℕ × A) : gate p (gate p s)=s := by
  rcases s with ⟨e,f,a⟩
  cases e
  · cases f <;> simp [gate]
  · simp [gate]

theorem gate_ledger {A : Type*} [AddCommGroup A] (p : A)
    (s : Bool × ℕ × A) : ledger (gate p s)=ledger s := by
  rcases s with ⟨e,f,a⟩
  cases e
  · cases f <;> simp [gate,ledger]
  · simp [gate,ledger]

theorem gate_covariant {A : Type*} [AddCommGroup A] (p g : A)
    (s : Bool × ℕ × A) :
    gate (p+g) (gauge g s)=gauge g (gate p s) := by
  rcases s with ⟨e,f,a⟩
  cases e
  · cases f <;> simp [gate,gauge,add_assoc]
  · simp [gate,gauge]
    abel

theorem support_gauge {A : Type*} [AddCommGroup A] (a b i j k : A) :
    (a+i-j)+(b+j-k)=(a+b)+(i-k) := by abel

theorem different_paths {A : Type*} [AddCommGroup A] (a p q : A) :
    (a+p)-(a+q)=p-q := by abel

theorem path_change_after_release {A : Type*} [AddCommGroup A] (p q a : A)
    (f : ℕ) :
    gate q (gate p (true,f,a))=(true,f,a+(q-p)) := by
  simp [gate]
  abel

theorem no_fuel_no_birth {A : Type*} [AddCommGroup A] (p a : A) :
    gate p (false,0,a)=(false,0,a) := rfl

theorem recycled_fuel_birth {A : Type*} [AddCommGroup A] (p q a b : A) :
    gate q (false,(gate p (true,0,a)).2.1,b)=(true,0,b+q) := rfl

-- On a finite closed ledger, net accumulation is bounded, not
-- cumulative event count. This does not prove resource transport.
theorem net_contact_bound (H C F : ℕ) (h : C+F=H) : C≤H := by omega

#print axioms gate_inverse
#print axioms gate_ledger
#print axioms gate_covariant
#print axioms path_change_after_release
end ContactRenewal
end GTRCM
