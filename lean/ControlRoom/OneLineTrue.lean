/-
4. One line that says True: where it matters and where it does not.

This is the mechanism behind the dispute over line 19 of OverIx.lean,
`def anyGeometry : GeoP := fun _ _ _ => True`, shown in miniature.
It says nothing about whether that line is harmless in the real proof.
-/

-- A predicate that accepts everything.
def anyShape : Nat → Prop := fun _ => True

-- LEFT: the predicate is in the statement. The theorem is empty:
-- it claims something about every number and says nothing.
theorem every_number_has_the_shape : ∀ n : Nat, anyShape n :=
  fun _ => True.intro

-- RIGHT: the predicate is used only inside the proof. The statement is
-- closed: no hypotheses, no mention of anyShape. What is proved is
-- exactly 2 + 2 = 4, whatever the proof carried along the way.
theorem two_add_two' : 2 + 2 = 4 := by
  have _unused : anyShape 7 := True.intro
  rfl

#print axioms every_number_has_the_shape
#print axioms two_add_two'
#check @two_add_two'    -- the statement the kernel accepted: 2 + 2 = 4
