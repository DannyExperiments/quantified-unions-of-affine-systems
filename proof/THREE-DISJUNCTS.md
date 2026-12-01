# Q4751 companion: the sharp threshold for disjunctions of affine systems

**Theorem.** Truth of a closed prenex Boolean QBF whose matrix is the disjunction of at most three explicitly supplied systems of linear equations over F₂ is decidable in deterministic polynomial time, without any limit on quantifier alternations. For each fixed width bound at least four the problem is PSPACE-complete.

## Source and scope

Eriksson, Lagerkvist, Ordyniak, Osipov, Panolan and Rychlicki, *Backdoors for Quantified Boolean Formulas*, [arXiv v1](https://arxiv.org/abs/2604.15927v1), §8, printed p. 58 / [PDF p. 61](https://arxiv.org/pdf/2604.15927v1#page=61), asks about backdoors of size one, equivalently the two-disjunct case, for AFF and separately 2-CNF. The source refers to “the polynomial-time complexity” of that two-disjunct problem. This companion strengthens the affirmative affine answer of #148 to three. It does not address the separate 2-CNF question. Author record inspected December 1, 2026, showed v1 only; no later version of this paper was located in the bounded search.

## Polynomial algorithm through width three

Write the innermost quantified bit as x and the remaining variables as y. For each current component, write its equations in the form Aᵢy+cᵢx=bᵢ. All arithmetic is over F₂.

- When cᵢ=0, the fiber consists of both choices of x on the affine domain Dᵢ={y:Aᵢy=bᵢ} and is empty elsewhere. Call the component free.
- When cᵢ≠0, a row with x-coefficient 1 solves x=fᵢ(y), where fᵢ is an affine linear function. Substituting into all other rows gives an affine domain Dᵢ. Over Dᵢ the fiber is the one bit fᵢ(y), and is empty elsewhere. Call the component forced.
- Discard inconsistent systems, recording the empty union as false. These descriptions are algebraic and do not enumerate y.

For ∃x, the new matrix is the union of all Dᵢ. This has no more than three components.

For ∀x, a point y survives exactly when both bits are in the union of the original fibers. This holds either because one free component covers y, or because two forced components cover y and give opposite bits. Thus the surviving set is the union of the free Dᵢ and, for each unordered pair of forced terms, the set
`Dᵢ ∩ Dⱼ ∩ {y : fᵢ(y)+fⱼ(y)=1}`.
Each new term is an affine system, including the possible empty case. If there are c free and f forced terms, the count is at most c+binom(f,2)≤3 because c+f≤3 and binom(f,2)≤f for f≤3. This also handles a variable absent from the matrix.

At each stage normalize by Gaussian elimination, detecting inconsistency and keeping at most the number of remaining variables many independent equations per consistent component. The input is explicit, each elimination uses at most three original components and new systems with O(n) equations, and there are n variable eliminations. Ordinary row reduction makes the total work polynomial in the explicit input and prefix length. Pointwise equivalence for every remaining assignment justifies iterating from the inside out under any prefix. With zero variables, the matrix is true precisely when at least one consistent component remains.

## Matching known lower bound and audit limits

The PSPACE lower bound is not new: [Eriksson et al., Corollary 4.4, printed p. 24 / PDF p. 27](https://arxiv.org/pdf/2604.15927v1#page=27) proves hardness for four disjuncts over their affine equality/pinning basis. Each basis atom is an explicit linear equation over F₂; the bound transfers by rewriting atoms. Any larger fixed upper bound includes those instances. PSPACE membership follows by recursive depth-first QBF evaluation with polynomial matrix evaluation at the leaves. If the width is defined as the exact syntactic count rather than an upper bound, duplicating one disjunct pads the reduction without changing truth.

The source’s bounded-alternation tractability does not give this arbitrary-prefix result as stated. Generic dispersal of the two universal-bit slices may square the number of disjuncts; the single-bit free/forced pairing is what avoids growth up to width three. The checked sources and a focused search did not establish priority. The algorithm was independently rederived and checked internally; no outside review or Lean certification. Keep as an uncounted companion to #148, not a new catalog entry.
