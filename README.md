# On Alpöge's Selmer bound and Vandiver's conjecture

Levent Alpöge's proof of the generalized Riemann hypothesis, found with Claude and certified in Lean, contains more than the Riemann hypothesis. Next to the main theorems, the release proves a bound on Selmer groups over $\mathbb{Q}$ that Alpöge describes as "a significant weakening of Vandiver." In the short paper here I state that bound in ordinary mathematics and draw its consequences for the class groups of cyclotomic fields and for the $K$-theory of the integers.

All priority for the bound belongs to Levent and Claude. The bound on $K_{4k}(\mathbb{Z})$ was first drawn from their release in [issue 80](https://github.com/1337isnot1337/solved-conjectures/issues/80) of the `solved-conjectures` project, and a [note in that project](https://github.com/1337isnot1337/solved-conjectures/blob/19a0bfd/research/rh-transfer/vandiver.md) writes out the derivation, including the treatment of the excluded primes through the class number of $\mathbb{Q}(\sqrt{\ell})$. Section 4 of the paper follows that note. My contribution beyond it is small. The paper proves the vanishing and cyclicity statements for the eigenspaces below, which the note does not state, proves that Alpöge's bound and the bound on $K_{4k}(\mathbb{Z})$ are equivalent, and writes the whole passage from the Lean statement to the classical objects as a paper with every step proved or cited. A referee has not read it yet, and I cannot guarantee that everything in it is correct.

**[Read the paper](paper/main.pdf)** · *On Alpöge's Selmer bound and Vandiver's conjecture* · Jimmie Adriazola · 13 pages · 29 November 2026 · [LaTeX source](paper/main.tex) · [Status](docs/STATUS.md) · [The Lean statements](docs/LEAN_SOURCE.md)

## Where this came from

This paper came from mining the Lean source of Alpöge's proof while I reconstructed it as human-readable mathematics in **[RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction)**. That reconstruction traced the proof's bound on Galois cohomology to the declaration `bound` in the directory `SmallClassNumbers`, and noticed that it is far stronger than the published bounds of Soulé (1999) and de la Torre Durán (2026). Here I develop that finding into a paper of its own.

## The results

For an odd prime $\ell$, let $C_\ell$ be the $\ell$-Sylow subgroup of the class group of $\mathbb{Q}(\zeta_\ell)$, and let $C_\ell^{(i)}$ be the eigenspace on which $\mathrm{Gal}(\mathbb{Q}(\zeta_\ell)/\mathbb{Q})$ acts through the $i$-th power of the Teichmüller character. Vandiver's conjecture is the vanishing of $C_\ell^{(i)}$ for every even $i$. There are natural numbers $A$ and $B$, the constants of Alpöge's bound, such that the following hold for every prime $\ell\ge5$ and every odd integer $n\ge3$.

- **Vanishing.** If $\log\ell > B\,n^A$, then $C_\ell^{(\ell-n)} = 0$. Soulé proved this for $\log\ell > n^{224n^4}$.
- **Cyclicity.** If $\log\ell > B\,n^A$, then $C_\ell^{(n)}$ is cyclic.
- **Ranks.** The $\mathbb{F}_\ell$-ranks $r_\ell(n)$ of $C_\ell^{(\ell-n)}$ satisfy $\sum_{\ell\ge5} r_\ell(n)\log\ell \le B\,n^A$.
- **$K$-groups.** For every $k\ge1$, $\log\lvert K_{4k}(\mathbb{Z})\rvert \le B\,(2k+1)^A$.

The paper also proves that Alpöge's bound and the bound on $K_{4k}(\mathbb{Z})$ are equivalent, with the same constants. The Lean statement asserts that $A$ and $B$ exist and does not give their values. Explicit values would give $K_{4k}(\mathbb{Z}) = 0$ whenever $B(2k+1)^A < 31\log 2$, because Hart, Harvey and Ong verified Vandiver's conjecture for every prime below $2^{31}$.

## What the paper assumes and what I checked

The paper assumes one statement, the declaration `bound` of the original release at revision [`40e56bab`](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005). I searched the text of all 174,793 Lean files at that revision for `axiom`, `sorry`, `admit` and `native_decide`, the usual ways to accept a statement without a proof that the kernel checks, and none of them occurs. [`scripts/check_release.sh`](scripts/check_release.sh) reproduces the search. I have not yet run the direct check, `#print axioms bound` in a build of the release. The proof of the Riemann hypothesis in the release does not use `bound`, and Sernau's condensed edition does not contain it, so the original release is at present the one place that proves it. [`STATUS.md`](docs/STATUS.md) lists what I have and have not checked.

## Files

| Material | Where to find it |
| --- | --- |
| The paper | [PDF](paper/main.pdf) · [LaTeX](paper/main.tex) |
| The Lean declarations, with links into the pinned release | [`docs/LEAN_SOURCE.md`](docs/LEAN_SOURCE.md) |
| What I have and have not checked | [`docs/STATUS.md`](docs/STATUS.md) |
| Reproduce the search of the release | [`scripts/check_release.sh`](scripts/check_release.sh) |
| Numerical checks of the elementary inequalities | [`scripts/elementary_checks.py`](scripts/elementary_checks.py) |
| Citation and reuse | [Citation](CITATION.cff) · [License](LICENSE) |

## How to help

Corrections and comments from specialists are very welcome, especially on Sections 3 and 4 of the paper, where the Selmer group becomes a class group and a $K$-group. Please name the section and the first inference in question, and use the [issue tracker](https://github.com/jimjamzola/alpoge-selmer-vandiver/issues/new). Three tasks are open, and [`STATUS.md`](docs/STATUS.md) describes each of them.

1. Run `#print axioms bound` in a build of the release at revision `40e56bab`.
2. Formalize Sections 3 and 4 on top of the release.
3. Extract explicit values of $A$ and $B$ from the proof of `CorGK`.

## Related work

- [Levent Alpöge's note](https://alpo.ge/remark.pdf) and the [Lean community statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) certifying the release.
- [Frank Calegari, *Bounds on K-groups and reducible modularity lifting*](https://galoisrepresentations.org/), on why bounds of this kind enter the proof.
- [Issue 80 of `1337isnot1337/solved-conjectures`](https://github.com/1337isnot1337/solved-conjectures/issues/80), where the bound on $K_{4n}(\mathbb{Z})$ was first drawn from the release, on the day of its publication, and the [note](https://github.com/1337isnot1337/solved-conjectures/blob/19a0bfd/research/rh-transfer/vandiver.md) from the same project that writes out the derivation.
- [Michael Rubinstein's exposition of the proof for the Riemann zeta function](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf), which reports that the Lean proof uses the theorem of Ferrero and Washington.
- [RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction), the reconstruction from which this paper came.

I used Claude in reading the Lean release, in working out the arguments of Sections 3 and 4, and in preparing the paper.

<details>
<summary>Building the paper and running the checks</summary>

The paper builds with a standard TeX Live installation. It uses `amsart`, `lmodern` and `microtype`, and its bibliography is inline.

```sh
cd paper
latexmk -pdf main.tex
```

The search of the release needs `git` and downloads about 300 MB.

```sh
scripts/check_release.sh
```

The numerical checks need Python 3 and `sympy`.

```sh
python3 scripts/elementary_checks.py
```

</details>
