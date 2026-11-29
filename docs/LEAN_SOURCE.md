# The Lean statements behind the paper

Every link below opens a file of the original release of Levent Alpöge and Claude's Lean proof, pinned at revision [`40e56bab`](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005). The release does not include a license file, so this page links to the source and does not copy it. Section 2 of the [paper](../paper/main.pdf) states each declaration in ordinary mathematics.

Write `SCN` for the directory `src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers` of the release.

## The bound

| Declaration | Where | What it says |
| --- | --- | --- |
| `len` | [`SCN/ClassNumberThree.lean`, line 13](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/ClassNumberThree.lean#L13) | The length of the Selmer group $\mathrm{Sel}_\ell(e)$ of the paper, with coefficients in a finite extension of $\mathbb{Z}_\ell$ |
| `Bound` | [`SCN/ClassNumberThree.lean`, line 16](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/ClassNumberThree.lean#L16) | The statement of Theorem 1.1 of the paper |
| `bound_of` | [`SCN/ClassNumberThree.lean`, line 88](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/ClassNumberThree.lean#L88) | `CorGK` implies `Bound`, by specializing to $K=\mathbb{Q}(\sqrt{-3})$, $N=2$, $p=7$ and $p'=11$ |
| `bound` | [`SCN/CorGKOf.lean`, line 27](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/CorGKOf.lean#L27) | The proof of `Bound`, which is Theorem 1.1 |
| `corGK` | [`SCN/CorGKOf.lean`, line 25](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/CorGKOf.lean#L25) | The proof of `CorGK` |

## The local conditions and the vanishing statement

| Declaration | Where | What it says |
| --- | --- | --- |
| `Vanish` | [`SCN/LenEqZeroIff.lean`, line 19](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/LenEqZeroIff.lean#L19) | The local conditions of the Selmer group, written out in terms of cocycles |
| `len_eq_zero_iff` | [`SCN/LenEqZeroIff.lean`, line 33](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/LenEqZeroIff.lean#L33) | The length is zero exactly when `Vanish` holds |
| `Large` | [`SCN/LenEqZeroIff.lean`, line 65](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/LenEqZeroIff.lean#L65) | $\mathrm{Sel}_\ell(e)=0$ when $\log\ell > B(e+1)^A$ |
| `large_of` | [`SCN/LenEqZeroIff.lean`, line 70](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/LenEqZeroIff.lean#L70) | `Bound` implies `Large` |

## The statements behind the bound

| Declaration | Where | What it says |
| --- | --- | --- |
| `PropGK` | [`UnitaryThreeGroups/KatoUse.lean`, line 36](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean#L36) | One auxiliary prime $p$ and a nonzero integer whose $\ell$-adic valuations bound the Selmer lengths |
| `CorGK` | [`UnitaryThreeGroups/KatoUse.lean`, line 44](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean#L44) | The weighted sum of Selmer lengths over an imaginary quadratic field, polynomial in $N(e+1)$ |
| `OneChar` | [`UnitaryThreeGroups/KatoUse.lean`, line 54](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean#L54) | Congruences between traces of three-dimensional representations and a reducible trace bound a Selmer length |
| `CountK` | [`AutomorphicForms/CongruenceNumberRankThree.lean`, line 78](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/CongruenceNumberRankThree.lean#L78) | The number of the relevant automorphic eigensystems is polynomial in the level and the weight |
| `Adm3`, `Adm2` | [`AutomorphicForms/CongruenceNumberRankThree.lean`, lines 107 and 112](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/CongruenceNumberRankThree.lean#L107) | The two kinds of three-dimensional representations in `OneChar` |
| `CongruenceNumberRankThree` | [`AutomorphicForms/CongruenceNumberRankThree.lean`, line 125](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/CongruenceNumberRankThree.lean#L125) | One nonzero integer of polynomial size controls all the congruences at once |
| `CorG` | [`HeightAndVanishing/Counts.lean`, line 24](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L24) | A variant of `CorGK` with dependence $e^7$, stated as a hypothesis and not proved in the release |

The paths in the table above are relative to `src/Development/AutomorphicArithmetic/AutomorphicVarieties`.

## Where the release uses the bound

[`src/Main.lean`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean) states `riemannHypothesis` and imports [`Supplements/Kernels/MainTheoremsAll.lean`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Supplements/Kernels/MainTheoremsAll.lean), which imports `CorGKOf.lean`. Lean therefore checks `bound` whenever it builds the main theorem. The proof of `riemannHypothesis` does not call `bound`.
