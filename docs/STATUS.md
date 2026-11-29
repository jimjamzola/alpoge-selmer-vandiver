# Status

## 29 November 2026

The paper is a working manuscript. A referee has not read it, and a number theorist has not yet checked Sections 3 and 4. Corrections are very welcome.

### What the paper proves and what it assumes

The paper assumes one statement, Theorem 1.1, which is the declaration `bound` of the original Lean release of Alpöge and Claude at revision `40e56bab`. The paper proves everything else or cites it from the published literature.

| Result | Input |
| --- | --- |
| Theorem 1.2 (vanishing and cyclicity of eigenspaces) | Theorem 1.1, class field theory for $\mathbb{Q}(\zeta_\ell)$, the Minkowski bound, Leopoldt's reflection theorem |
| Theorem 1.3 (the bound on $K_{4k}(\mathbb{Z})$) | Theorem 1.1, Poitou–Tate duality, the theorem of Rost and Voevodsky in the form of Weibel's Theorem 70, Weibel's Corollary 86, and Theorem 5.1 of Jordan, Klagsbrun, Poonen, Skinner and Zaytman |

### Provenance

The bound on $K_{4k}(\mathbb{Z})$ was first drawn from the release in [issue 80](https://github.com/1337isnot1337/solved-conjectures/issues/80) of `1337isnot1337/solved-conjectures`, and the [note at commit `19a0bfd`](https://github.com/1337isnot1337/solved-conjectures/blob/19a0bfd/research/rh-transfer/vandiver.md) of that repository writes out the derivation. Lemma 3.6 and Section 4 of the paper follow that note. Theorem 1.2 and the equivalence of Theorems 1.1 and 1.3 do not appear in it. I read the note on 29 November 2026 and revised the introduction of the paper to credit it.

### What I checked

- I read the statement of `bound`, and of the definitions it uses, at revision `40e56bab`. The files of the directory `SmallClassNumbers` are identical at that revision and in the public mirror `CocoSgt/riemann-hypothesis-lean`.
- A text search of all 174,793 Lean files at revision `40e56bab` for `axiom` declarations and for the words `sorry`, `admit`, `native_decide`, `sorryAx`, `ofReduceBool` and `implemented_by` returned an empty list for each. [`scripts/check_release.sh`](../scripts/check_release.sh) reproduces the search.
- `Main.lean` imports the file that proves `bound`, so Lean checks `bound` whenever it builds the main theorem. The proof of `riemannHypothesis` does not call `bound`.
- Sernau's condensed edition at revision `72fead1` does not contain a counterpart of `bound`.
- I checked the elementary inequalities of Lemma 3.6 numerically for every prime $\ell\equiv1\pmod 4$ below $200{,}000$. [`scripts/elementary_checks.py`](../scripts/elementary_checks.py) reproduces the checks.
- I compared the cited statements of Soulé, de la Torre Durán, Chen et al., Jordan–Klagsbrun–Poonen–Skinner–Zaytman (Theorem 5.1), Weibel (Theorem 70 and Corollary 86), Kurihara and Hart–Harvey–Ong with their sources.

### What I have not checked

- `#print axioms bound` in a build of the release. The text search above indicates the answer, and a build would confirm it directly.
- I confirmed the theorem numbers 6.17, 6.18 and 10.9 of Washington's book through other papers that cite them, and not against the book itself.
- The proofs behind `CorGK`, `OneChar`, `CountK` and `CongruenceNumberRankThree`. Section 2.3 of the paper records their statements and does not reconstruct their proofs.
- The explicit values of the constants $A$ and $B$. The Lean statement asserts that they exist.

### Next steps

1. Run `#print axioms bound` at revision `40e56bab`.
2. Formalize Sections 3 and 4 of the paper on top of the release, beginning with Theorem 1.2, which does not need the theorem of Rost and Voevodsky.
3. Read the proof of `CorGK` for $\mathbb{Q}(\sqrt{-3})$ and decide whether it gives explicit constants. Explicit constants would give the vanishing of $K_{4k}(\mathbb{Z})$ for every $k$ with $B(2k+1)^A < 31\log 2$.
