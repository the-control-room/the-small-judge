/-
2. Two ways to cheat, and why both show up.

"Could they have just assumed the answer?" There are two ways to try.
Both leave a name in the axiom report.
-/

-- Cheat one: leave a hole. Lean compiles it with a warning.
theorem every_number_is_zero : ∀ n : Nat, n = 0 := sorry

-- Cheat two: declare the answer as a new axiom, then "prove" it.
axiom the_answer_is_true : ∀ n : Nat, n < 5

theorem all_numbers_are_small : ∀ n : Nat, n < 5 := the_answer_is_true

#print axioms every_number_is_zero     -- reports sorryAx
#print axioms all_numbers_are_small    -- reports the_answer_is_true
