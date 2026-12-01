# #148 · Q4751 · Two quantified affine disjuncts

**Verdict and confidence.** High confidence in the AFF source match and the source's four-disjunct lower bound. Moderate confidence that the arbitrary-prefix width-two and width-three algorithms are distinct from previously published results in the bounded search on 1 December 2026.

## Exact statement

Leif Eriksson, Victor Lagerkvist, Sebastian Ordyniak, George Osipov, Fahad Panolan and Mateusz Rychlicki, *Backdoors for Quantified Boolean Formulas*, arXiv:2604.15927v1 (17 April 2026), §8, printed p. 58, PDF p. 61, pose the polynomial-time complexity of two-disjunct QBF for each of 2-CNF and AFF. The numbered packet covers AFF alone. It reads the matrix as two explicit affine equation systems over $\mathbb F_2$, with an arbitrary Boolean quantifier prefix. Their Section 3 establishes the equivalence to evaluation with a supplied strong AFF backdoor of size one. The same research program appears in Rychlicki’s 2026 University of Leeds dissertation §6.1.2. [§8 question](https://arxiv.org/pdf/2604.15927v1#page=61) · [§3 equivalence](https://arxiv.org/html/2604.15927v1#S3) · [Leeds dissertation](https://etheses.whiterose.ac.uk/id/eprint/39058/)

```text
Fiber over y            x = 0       x = 1       Universal elimination
Free component            ●           ●         Keep its affine domain.
One forced component      ●           ·         Pair it with an opposite forced fiber.
Opposite forced pair      ●           ●         Keep D_i ∩ D_j ∩ {f_i + f_j = 1}.
```

## Closest prior work

- Ordinary quantified affine tractability handles one affine conjunction (Börner–Bulatov–Jeavons–Krokhin, *Quantified constraints: algorithms and complexity*, CSL 2003, pp. 58–70, also cited in §1 of the original source). The union of two affine sets can fail to be affine, for example a line and an outside point in $\mathbb F_2^2$. The original paper's §5.2 bounds quantifier depth as an additional parameter. Neither approach establishes bounded representation size across an unrestricted prefix. [Oxford proceedings record](https://www.cs.ox.ac.uk/publications/publication1668-abstract.html) · [Original §5.2](https://arxiv.org/html/2604.15927v1#S5.SS2)
- Eriksson et al., *Clausal Deletion Backdoors for QBF: a Parameterized Complexity Approach*, arXiv:2605.12073 (May 2026), parameterize by the variables covered by the clauses removed to reach AFF. A single change-of-branch selector can occur with arbitrarily many other variables in those clauses. Its presence alone gives no constant bound for the newer parameter. The FPT result therefore supplies no general algorithm for two explicitly supplied affine disjuncts through that translation. [Later preprint](https://arxiv.org/abs/2605.12073)
- The companion keeps at most three affine disjuncts. A universal step produces at most $c+\binom{f}{2}\le3$ terms when the current union has $c$ free and $f$ forced terms with $c+f\le3$. The threshold's **hardness half is prior art**, explicitly in Eriksson et al., Corollary 4.4, printed p. 24, PDF p. 27, for four disjuncts over the equality/pinning affine basis, which embeds directly as linear equations. This leaves the companion's width-three unrestricted upper bound as its contribution. The companion strengthens the numbered AFF result and has no separate catalog count. [Corollary 4.4](https://arxiv.org/pdf/2604.15927v1#page=27)

Searches used the exact question, two- or three-term unions of affine systems, AFF backdoors of size one, and subsequent author work. The live arXiv record exposes v1 only. No exact earlier unrestricted width-two or width-three upper bound was identified. The source poses separate branches and the packet supplies a complete answer to the AFF branch. [Live arXiv version history](https://arxiv.org/abs/2604.15927)
