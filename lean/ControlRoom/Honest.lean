/-
1. An honest theorem and its axiom report.

`#print axioms` lists every axiom a finished proof rests on. The Riemann
checks report exactly three: propext, Classical.choice, Quot.sound.
A theorem this small needs none.
-/

theorem two_add_two : 2 + 2 = 4 := rfl

theorem add_swap (a b : Nat) : a + b = b + a := Nat.add_comm a b

-- Uses classical logic, so the report is no longer empty.
theorem even_or_odd (p : Prop) : p ∨ ¬p := Classical.em p

#print axioms two_add_two
#print axioms add_swap
#print axioms even_or_odd
