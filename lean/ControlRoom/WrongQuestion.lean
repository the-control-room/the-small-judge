/-
3. The judge checks the answer, not the question.

Both statements below compile. Neither says what its name promises.

The first is Kevin Buzzard's example (Xena Project, 12 November 2026):
Fermat's Last Theorem written over Lean's natural numbers, which include 0.
-/

def FermatAsTyped : Prop :=
  ∀ a b c n : Nat, n > 2 → a ^ n + b ^ n ≠ c ^ n

-- 0³ + 0³ = 0³, so the statement as typed is false, and provably so.
theorem fermatAsTyped_is_false : ¬FermatAsTyped :=
  fun h => h 0 0 0 3 (by decide) rfl

-- The second: a "hard conjecture" whose key definition is empty.
def IsMysteryZero (_ : Nat) : Prop := False

-- Reads like a deep claim about every mystery zero. There are none.
theorem every_mystery_zero_is_42 : ∀ s : Nat, IsMysteryZero s → s = 42 :=
  fun _ h => h.elim

#print axioms fermatAsTyped_is_false
#print axioms every_mystery_zero_is_42   -- no axioms, no sorry, and no content
