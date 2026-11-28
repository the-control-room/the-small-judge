# The small judge

Video: [5 Checkers Said Yes. Why Is Riemann Still Unsolved?](https://youtu.be/93lJ5dYZyUE)

Code and outputs for that video (working title "The small judge") on the YouTube channel The Control Room, about the 17-million-line Lean proof of the Riemann Hypothesis announced on 20 November 2026 and how proof checkers judge it.

Nothing here checks the Riemann proof itself. A full check needs about 100 GB of memory (see Andrew Sutherland's verification page, math.mit.edu/~drew/grh). These are small, runnable demonstrations of the mechanisms the video talks about.

## Lean (`lean/ControlRoom/`)

Plain Lean 4, no Mathlib. The toolchain is pinned in `lean/lean-toolchain` to `leanprover/lean4:v4.33.1`, the version the Riemann proof was compiled with.

```
cd lean
lean ControlRoom/Honest.lean
lean ControlRoom/Hidden.lean
lean ControlRoom/WrongQuestion.lean
lean ControlRoom/OneLineTrue.lean
```

| File | What it shows |
| --- | --- |
| `Honest.lean` | `#print axioms` on honest theorems. A small classical theorem reports `[propext, Classical.choice, Quot.sound]`, the same three axioms the Riemann proof reports. |
| `Hidden.lean` | Two ways to cheat: a `sorry` (compiles with a warning) and a declared axiom. Both appear by name in the axiom report. |
| `WrongQuestion.lean` | Kevin Buzzard's example: Fermat's Last Theorem typed over Lean's natural numbers is false, because 0³ + 0³ = 0³. The kernel accepts the disproof. It also shows a "theorem" about an empty definition. |
| `OneLineTrue.lean` | A predicate that always says `True`: inside a statement it empties the statement; used only inside a proof it changes nothing about what is proved. A miniature of the mechanism behind the `anyGeometry` dispute; it says nothing about whether that line is harmless in the real proof. |

Output of our run on 26 November 2026 (Lean 4.33.1, commit 819816b2e0a3):

```
'two_add_two' does not depend on any axioms
'add_swap' does not depend on any axioms
'even_or_odd' depends on axioms: [propext, Classical.choice, Quot.sound]
Hidden.lean:9:8: warning: declaration uses `sorry`
'every_number_is_zero' depends on axioms: [sorryAx]
'all_numbers_are_small' depends on axioms: [the_answer_is_true]
'fermatAsTyped_is_false' does not depend on any axioms
'every_mystery_zero_is_42' does not depend on any axioms
'every_number_has_the_shape' does not depend on any axioms
'two_add_two'' does not depend on any axioms
two_add_two' : 2 + 2 = 4
```

## Python (`python/`), standard library only

- `scale.py`: every size figure in the video with its source, and the reading-time comparison (17,374,215 lines at 5 s a line, 8 h a day, 250 days a year: about 12 working years).
- `count_kernel.py <lean4 checkout>/src/kernel`: counts the lines of Lean's C++ kernel folder. On tag v4.33.1: 36 files, 8,071 lines (7,266 non-blank). This is one folder, not the whole trusted base: the compiler, the runtime and the big-number library sit under it.
- `lagarias.py [limit]`: checks Lagarias's inequality σ(n) ≤ H_n + exp(H_n)·log(H_n), which is equivalent to the Riemann Hypothesis (J. Lagarias, Amer. Math. Monthly 109, 2002), for every n up to the limit. For n ≤ 1,000,000: no violations; the tightest case after n = 1 (where the two sides are equal) is n = 12, σ = 28 against a bound of 28.322. A finite check proves nothing about the hypothesis. `lagarias.json` is the output of that run.

## Checking the `anyGeometry` line yourself

The file `OverIx.lean` from the published Lean archive is not included here: the archive carries no licence. To see line 19 yourself, download `alpo.ge/lean.tar.gz.part01` to `part14` (239,275,554 bytes in total) and run

```
cat lean.tar.gz.part* | sha256sum
cat lean.tar.gz.part* | tar -xzf - lean/src/Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/OverIx.lean
sed -n 14,19p lean/src/Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/OverIx.lean
```

On 26 November 2026 the joined archive had SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`, held 175,187 `.lean` files, and line 19 read `def anyGeometry : GeoP := fun _ _ _ => True`. The name occurs in 118 lines of 24 files. Do not build or run code from the archive outside a sandbox.

## Licence

MIT, see `LICENSE`. The figures quoted from other people's pages remain theirs and are named with their sources in the video description.
