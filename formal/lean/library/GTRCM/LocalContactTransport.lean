import GTRCM.ContactRenewal
namespace GTRCM
namespace LocalContactTransport
open ContactRenewal

-- Two actually available local resource registers. No assumption
-- that these registers exist as fundamental objects.
def exchange (s : ℕ × ℕ) : ℕ × ℕ := (s.2,s.1)
def pairMass (s : ℕ × ℕ) : ℕ := s.1+s.2

theorem exchange_inverse (s : ℕ × ℕ) :
    exchange (exchange s)=s := by cases s; rfl

theorem exchange_mass (s : ℕ × ℕ) :
    pairMass (exchange s)=pairMass s := by
  simp [exchange,pairMass,Nat.add_comm]

-- The third reserve is unchanged by this particular contact.
theorem local_exchange_preserves_total (x y z : ℕ) :
    y+x+z=x+y+z := by omega

def controlledExchange {A : Type*} [Zero A] [DecidableEq A]
    (flux : A) (s : ℕ × ℕ) : ℕ × ℕ :=
  if flux=0 then s else exchange s

theorem controlled_inverse {A : Type*} [Zero A] [DecidableEq A]
    (flux : A) (s : ℕ × ℕ) :
    controlledExchange flux (controlledExchange flux s)=s := by
  by_cases h : flux=0 <;> simp [controlledExchange,h,exchange_inverse]

theorem controlled_mass {A : Type*} [Zero A] [DecidableEq A]
    (flux : A) (s : ℕ × ℕ) :
    pairMass (controlledExchange flux s)=pairMass s := by
  by_cases h : flux=0 <;> simp [controlledExchange,h,exchange_mass]

theorem triangle_flux_gauge {A : Type*} [AddCommGroup A]
    (a b c i j k : A) :
    (a+i-j)-((b+i-k)+(c+k-j))=a-(b+c) := by abel

-- Birth through one support, release through another. The two
-- reserves are now at different local participants.
def bornReleased {A : Type*} [AddCommGroup A] (a p q : A)
    (x y : ℕ) : A × ℕ × ℕ :=
  let born := gate p (false,x+1,a)
  let released := gate q (true,y,born.2.2)
  (released.2.2,born.2.1,released.2.1)

theorem born_released_exact {A : Type*} [AddCommGroup A]
    (a p q : A) (x y : ℕ) :
    bornReleased a p q x y=(a+p-q,x,y+1) := by rfl

theorem transferred_budget {A : Type*} [AddCommGroup A]
    (a p q : A) (x y : ℕ) :
    (bornReleased a p q x y).2.1+(bornReleased a p q x y).2.2=x+1+y := by
  rw [born_released_exact]
  change x+(y+1)=x+1+y
  omega

theorem rebirth_flux {A : Type*} [AddCommGroup A] (a p q : A) (f : ℕ) :
    (gate p (false,f+1,a+p-q)).2.2-p=a+p-q := by
  simp [gate]

theorem historical_response {A : Type*} [AddCommGroup A] [DecidableEq A]
    (p q : A) (h : p≠q) :
    controlledExchange (p-q) (1,0) ≠ controlledExchange (0 : A) (1,0) := by
  have hn : p-q≠0 := sub_ne_zero.mpr h
  simp [controlledExchange,hn,exchange]

-- Resource at the wrong location is not enough for this local gate.
theorem unavailable_locally {A : Type*} [AddCommGroup A] (p a : A)
    (remote : ℕ) :
    (gate p (false,0,a),remote) = ((false,0,a),remote) := rfl

#print axioms controlled_inverse
#print axioms triangle_flux_gauge
#print axioms born_released_exact
#print axioms historical_response
-- The entire prescribed local comparison after restoration of
-- reserves (1,0,1,0). The first birth consumes the reserve at 2.
-- The triangle comparison controls exchange at 0 and 1, then
-- a second wedge can consume the reserve at 1.
def continuation {A : Type*} [AddCommGroup A] [DecidableEq A]
    (a p r b : A) : Bool × ℕ × A :=
  let first := gate p (false,1,a)
  let flux := first.2.2-p
  let resources := controlledExchange flux (1,0)
  gate r (false,resources.2,b)

theorem continuation_zero {A : Type*} [AddCommGroup A] [DecidableEq A]
    (p r b : A) : continuation 0 p r b=(false,0,b) := by
  simp [continuation,gate,controlledExchange]

theorem continuation_nonzero {A : Type*} [AddCommGroup A] [DecidableEq A]
    (a p r b : A) (h : a≠0) :
    continuation a p r b=(true,0,b+r) := by
  simp [continuation,gate,controlledExchange,exchange,h]

-- Earlier paths, current equal local reserves, different actual
-- availability of the next contact, for any additive phase group.
theorem history_opens_contact {A : Type*} [AddCommGroup A] [DecidableEq A]
    (p q r b : A) (h : p≠q) :
    (continuation ((bornReleased 0 p p 0 0).1) p r b).1=false ∧
    (continuation ((bornReleased 0 p q 0 0).1) p r b).1=true := by
  rw [born_released_exact,born_released_exact]
  simp only [zero_add,sub_self]
  rw [continuation_zero,continuation_nonzero _ _ _ _ (sub_ne_zero.mpr h)]
  exact ⟨rfl,rfl⟩

#print axioms history_opens_contact

end LocalContactTransport
end GTRCM
