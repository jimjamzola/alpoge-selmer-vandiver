# Status

## 30 November 2026

The paper is a working draft. A referee has not read it, and a number theorist has not checked it. Corrections are very welcome.

### What the paper proves

| Result | Inputs |
| --- | --- |
| Theorem 1.1 from Theorems 2.4 and 2.5 | Propositions 2.6 and 2.7 |
| Proposition 3.4, the integer $\mathcal N$ | Lemmas 3.1 and 3.2 |
| Proposition 3.7, the count of cuspidal representations | Weyl, Clozel, Borel, Proposition 3.6 |
| Proposition 3.9, trace data of the first kind | Proposition 3.7, properties (S1) to (S3), `levelKA_alt` |
| Theorem 2.4, the congruence number | Propositions 3.4, 3.9 and 3.10 |
| Lemma 4.1 (`LemmaM'`) | none |
| Theorem 2.5, assembled in Section 4.3 | Theorem 4.2 and the statements (D1) to (D4), (A1) to (A6) |
| Theorems 1.2 and 1.3, the class groups and $K$-groups | Theorem 1.1, class field theory, Poitou–Tate duality, Rost–Voevodsky in the form of Weibel's Theorem 70, Weibel's Corollary 86, Jordan–Klagsbrun–Poonen–Skinner–Zaytman Theorem 5.1 |

### What the paper states and cites without reconstructing

- Proposition 3.6, the bound on the cohomology of congruence subgroups (`cohBoundFree`).
- Properties (S1) to (S3) of Satake parameters (`win_algSat`, `conjK_alt`, `intK_holds`), with published counterparts in Jacquet–Shalika and Clozel.
- Proposition 3.10, the count over $\mathbb{Q}$ through base change to six imaginary quadratic fields (`countQ_alt`).
- Theorem 4.2, the intersection inequality (`main_holds`).
- The deformation ring, its graded model and the arithmetic inputs (D1) to (D4), (A1) to (A6) of Section 4.2, including the automorphy statement `GdEndAlt`.

### What I checked

- I read the statements of the declarations that the paper names, at revision `40e56bab`. [`docs/LEAN_SOURCE.md`](LEAN_SOURCE.md) links each one.
- I followed the existence witnesses through the Lean proofs of `bound_of`, `corGK`, `propGK_of_numberU3U_of_oneCharU`, `numberU3U_of_adm2A_imp_adm2B`, `countK_alt`, `countQ_alt`, `card_k_of_printed_results`, `weyl_complex_of_printed_results` and `cohBoundFree`. They give the exponent $A=133$ and $B=180\cdot2^{133}(c_1+3^{96}c_2)$. Lean does not expose the witness of an existence theorem, so the Lean kernel has not checked these values.
- A text search of all 175,187 Lean files at revision `40e56bab` for `axiom` declarations and for the words `sorry`, `admit`, `native_decide`, `sorryAx`, `ofReduceBool` and `implemented_by` returned an empty list for each. [`scripts/check_release.sh`](../scripts/check_release.sh) reproduces the search.
- A trace of names through the release finds about 239,000 declarations reached from `bound` and about 744,000 from `riemannHypothesis`, and all but twelve of the first set lie in the second. [`scripts/trace_dependencies.py`](../scripts/trace_dependencies.py) reproduces the trace. It reads text and does not build the release, so its figures are estimates.
- [`scripts/elementary_checks.py`](../scripts/elementary_checks.py) checks numerically the elementary inequalities of Lemmas 3.2, 3.8 and 5.6, inequality (3.1), the estimates of Sections 2.6 and 3.5, and the threshold comparison of Section 7.3.

### What I have not checked

- `#print axioms bound` in a build of the release.
- The proofs of the declarations listed under "states and cites" above.
- The hypotheses of the published theorems of Newton–Thorne, Kato, Allen–Newton–Thorne and Thorne against the Lean statements, line by line. Section 4.4 repeats the comparisons of Section 17 of the 297-page reconstruction.
- The theorem numbers 6.17, 6.18 and 10.9 of Washington's book, which I confirmed through other papers that cite them and not against the book itself.
- The bibliographic details of the references added on 30 November (Allen–Newton–Thorne, Borel, Clozel, Jacquet–Shalika, Kato, Newton–Thorne, Ribet, Thorne).

### Corrections to the first version (29 November 2026)

The first version is kept in [`archive/2026-11-29-consequences-paper`](../archive/2026-11-29-consequences-paper).

1. Its Section 5.1 and its README claimed that explicit constants would give $K_{4k}(\mathbb{Z})=0$ whenever $B(2k+1)^A<31\log2$. The proof gives $B\ge36$ whenever $B\ne0$, and $31\log2<22$, so that condition never holds. The verification of Vandiver's conjecture below $2^{31}$ does not combine with the bound to give the vanishing of any $K_{4k}(\mathbb{Z})$.
2. Its Section 2.3 described the proof of `bound` through `CongruenceNumberRankThree`, `CountK` and `OneChar`. The proof uses the variants `NumberU3U_s`, `countK_alt` and `OneCharU_s`.
3. It reported 174,793 Lean files at revision `40e56bab`. The release has 175,187. The count missed 394 files with non-ASCII names, which `git ls-tree` quotes. The text search covered all of them.
4. It said that the proof of the Riemann hypothesis in the release does not use `bound`. That remains true of the declaration `bound`, but the proof uses `corGK`, from which `bound` follows in one step.

### Next steps

1. Run `#print axioms bound` at revision `40e56bab`, and prove the version of `Bound` with exponent $133$ in Lean.
2. Write out the proof of Theorem 4.2 (`LemmaM`).
3. Write out Propositions 3.6 and 3.10, the second preferably by the classical dimension formula of Remark 3.11, and compute the constant $c_0$ for $\mathrm{GL}_3$ over $\mathbb{Q}(\sqrt{-3})$ at level $3$.
4. Write out the model (D4) and the derivation of (M1), (M3), (M4) from (A4), (A5).
5. Reconstruct the proof of `GdEndAlt`, the new theorem in Alpöge's proof.
