# The proof of Alpöge's Selmer bound

Levent Alpöge's proof of the generalized Riemann hypothesis, found with Claude and certified in Lean, contains more than the Riemann hypothesis. The release proves a bound on Selmer groups over $\mathbb{Q}$ that Alpöge describes as "a significant weakening of Vandiver." The paper here reconstructs the proof of that bound from the Lean source as ordinary mathematics, and it proves the consequences of the bound for the class groups of cyclotomic fields and for the $K$-theory of the integers.

All priority for the bound and its proof belongs to Levent and Claude. The bound on $K_{4k}(\mathbb{Z})$ was first drawn from the release in [issue 80](https://github.com/1337isnot1337/solved-conjectures/issues/80) of the `solved-conjectures` project, and a [note in that project](https://github.com/1337isnot1337/solved-conjectures/blob/19a0bfd/research/rh-transfer/vandiver.md) writes out the derivation. A referee has not read the paper, a number theorist has not checked it, and I cannot guarantee that everything in it is correct.

**[Read the paper](paper/main.pdf)** · *The proof of Alpöge's Selmer bound* · Jimmie Adriazola · 31 pages · 30 November 2026 · [LaTeX source](paper/main.tex) · [Status](docs/STATUS.md) · [The Lean statements](docs/LEAN_SOURCE.md)

## The bound

For an odd prime $\ell$ and an even integer $e\ge2$, let $\mathrm{Sel}_\ell(e)$ be the group of classes in $H^1(G_{\mathbb{Q}},\mathbb{Q}_\ell/\mathbb{Z}_\ell(-e))$ that are unramified everywhere and locally trivial at $2$ and $\ell$. The declaration `bound` of the release proves that there are natural numbers $A$ and $B$ with

$$\sum_{\ell\in S}\log\ell\cdot\mathrm{length}\,\mathrm{Sel}_\ell(e)\ \le\ B\,(e+1)^{A}$$

for every finite set $S$ of primes $\ell\ge5$ with $(\ell-1)\nmid2e$.

## What the paper does

- **The chain (Section 2).** The release reduces the bound to two theorems about Galois representations of rank three over $\mathbb{Q}(\sqrt{-3})$. The paper states both theorems and proves the three implications that lead from them to the bound.
- **The counting half (Section 3), proved.** A Selmer class forces a congruence between $\kappa^{e}\oplus1\oplus\kappa^{-e}$ and automorphic representations, and all such congruences divide one nonzero integer $\mathcal N$. The paper constructs $\mathcal N$ and bounds $\log|\mathcal N|$ from theorems of Weyl, Borel, Clozel, and Jacquet and Shalika. The count does not need the Ramanujan conjecture.
- **The exponent.** Following the witnesses through the Lean proofs gives $A=133$. The constant $B$ involves the dimension of the cohomology of level-$3$ congruence subgroups of $\mathrm{GL}_3$ over the Eisenstein integers, which the proof shows to be finite and does not compute.
- **The lifting half (Section 4), reduced.** The paper proves one of the two lemmas of commutative algebra in this half, states the other exactly, and pins the arithmetic inputs to their Lean declarations. One of them, the automorphy statement `GdEndAlt` for a residually reducible representation, lies outside the published theorems of Thorne and of Allen, Newton and Thorne. It is the new theorem in the proof.
- **The consequences (Sections 5 and 6), proved.** For odd $n\ge3$, the eigenspace $C_\ell^{(\ell-n)}$ of the class group of $\mathbb{Q}(\zeta_\ell)$ vanishes once $\log\ell>Bn^{A}$, the odd eigenspace $C_\ell^{(n)}$ is cyclic in the same range, and $\log|K_{4k}(\mathbb{Z})|\le B(2k+1)^{A}$. Soulé's threshold for the same eigenspaces is $n^{224n^4}$.

## A finding about the Riemann hypothesis

A trace of names through the release ([`scripts/trace_dependencies.py`](scripts/trace_dependencies.py)) finds that all but twelve of the about 239,000 declarations reached from `bound` are also reached from `riemannHypothesis`. The proof of the Riemann hypothesis in the original release uses the declaration `corGK`, the twisted form of the Selmer bound, through the bound for Selmer groups on windows of scales described in Section 17 of the [297-page reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction). The paper therefore reconstructs a component of the original proof of the Riemann hypothesis, and the Vandiver bound is a second consequence of that component. Sernau's condensed edition arranges the proof without it.

## Where this came from

This work came from mining the Lean source of Alpöge's proof while I reconstructed it as human-readable mathematics in **[RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction)**. The first version of this repository, a 13-page paper on the consequences of the bound, is kept in [`archive/2026-11-29-consequences-paper`](archive/2026-11-29-consequences-paper). The current paper contains it as Sections 5 and 6 and corrects three errors in it (see [Status](docs/STATUS.md)).

## Files

| Material | Where to find it |
| --- | --- |
| The paper | [PDF](paper/main.pdf) · [LaTeX](paper/main.tex) |
| The Lean declarations, with links into the pinned release | [`docs/LEAN_SOURCE.md`](docs/LEAN_SOURCE.md) |
| What is proved, what is cited, what I have not checked | [`docs/STATUS.md`](docs/STATUS.md) |
| Search the release for `axiom`, `sorry` and related words | [`scripts/check_release.sh`](scripts/check_release.sh) |
| Trace the declarations that `bound` and `riemannHypothesis` reach | [`scripts/trace_dependencies.py`](scripts/trace_dependencies.py) |
| Numerical checks of the elementary inequalities | [`scripts/elementary_checks.py`](scripts/elementary_checks.py) |
| The first version (29 November 2026) | [`archive/2026-11-29-consequences-paper`](archive/2026-11-29-consequences-paper) |
| Citation and reuse | [Citation](CITATION.cff) · [License](LICENSE) |

## How to help

I am looking for a specialist in automorphy lifting for residually reducible representations who would like to finish this work with me and submit it to a journal. Corrections and comments are very welcome, especially on Sections 3 and 4. Please name the section and the first inference in question, and use the [issue tracker](https://github.com/jimjamzola/alpoge-selmer-vandiver/issues/new). Five tasks are open, and [`STATUS.md`](docs/STATUS.md) describes each of them.

1. Run `#print axioms bound` in a build of the release, and prove the version of `Bound` with exponent $133$ in Lean.
2. Write out the proof of the intersection inequality, Theorem 4.2 (`LemmaM`, about 6,600 lines of Lean).
3. Write out the cohomology bound and the count over $\mathbb{Q}$ (Propositions 3.6 and 3.10), and compute the constant for $\mathrm{GL}_3$ over $\mathbb{Q}(\sqrt{-3})$.
4. Reconstruct the deformation-ring model and the rigidity inputs, and compare them with Newton and Thorne and with Kato hypothesis by hypothesis.
5. Reconstruct the proof of `GdEndAlt`.

## Related work

- [Levent Alpöge's note](https://alpo.ge/remark.pdf) and the [Lean community statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) certifying the release.
- [Frank Calegari, *Bounds on K-groups and reducible modularity lifting*](https://galoisrepresentations.org/), on why bounds of this kind enter the proof.
- [Issue 80 of `1337isnot1337/solved-conjectures`](https://github.com/1337isnot1337/solved-conjectures/issues/80) and the [note](https://github.com/1337isnot1337/solved-conjectures/blob/19a0bfd/research/rh-transfer/vandiver.md) from the same project.
- [Michael Rubinstein's exposition of the proof for the Riemann zeta function](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf).
- [RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction), the reconstruction this work came from.

I used Claude to read the Lean release, to trace the dependencies of `bound`, to work out the arguments of Sections 3, 5 and 6, and to prepare the paper.

<details>
<summary>Building the paper and running the checks</summary>

The paper builds with a standard TeX Live installation (`mathpazo`, `natbib`, `fancyhdr`), and its bibliography is inline.

```sh
cd paper
latexmk -pdf main.tex
```

The search of the release needs `git` and downloads about 300 MB.

```sh
scripts/check_release.sh
```

The dependency trace reads a checkout of the release, takes a few minutes per run and uses about 3 GB of memory.

```sh
python3 scripts/trace_dependencies.py release/src UpperTheory.V.SmallClassNumbers.bound
python3 scripts/trace_dependencies.py release/src UpperTheory.FinalTheorems.riemannHypothesis
```

The numerical checks need Python 3 and `sympy`.

```sh
python3 scripts/elementary_checks.py
```

</details>
