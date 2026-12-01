# Q4751 — Quantified disjunction of two affine systems is in P

**Source and exact target.** Eriksson, Lagerkvist, Ordyniak, Osipov, Panolan and Rychlicki, [*Backdoors for Quantified Boolean Formulas*, arXiv:2604.15927v1, §8, printed p. 58, PDF p. 61](https://arxiv.org/pdf/2604.15927v1#page=61). The source asks about “the polynomial-time complexity of 2-Disjunct-QBF(C)” with C=2-CNF or AFF. This note answers AFF only: the matrix is the disjunction of two explicit systems of affine linear equations over F₂, and the Boolean quantifier prefix is unrestricted. The question is also restated in Rychlicki’s [Leeds thesis, §6.1.2](https://etheses.whiterose.ac.uk/id/eprint/39058/).

## Quantifier elimination

Maintain the set of assignments satisfying the remaining suffix as the union of at most two affine sets, where an inconsistent system denotes the empty set. At the next inner quantifier write x for the quantified coordinate and u for all earlier coordinates. Using any equation with nonzero x coefficient as pivot, an affine set is one of three forms:

1. Empty.
2. Free in x: u∈D and x is arbitrary. The projection domain D is affine.
3. Forced in x: u∈D and x=f(u), with affine f:D→F₂. Reduce all other rows with the pivot to get the equations of D and read f off the pivot.

Existential elimination retains the two projection domains, dropping x constraints in both free and forced cases. For universal elimination we need both values of x above u covered. Any free component contributes exactly its domain. If there are zero or one forced components, there is no way to fill both values outside the free domains: return precisely the union of those free domains. If both components are forced there are no free domains, and the surviving set of u is exactly
```
D₁ ∩ D₂ ∩ {u : f₁(u) + f₂(u) = 1}.
```
This is one affine system. Empty components supply no values. This proves the at-most-two invariant for every step; in particular it is not necessary to expand the powerset of disjuncts.

Repeat from the last variable to the first. At arity zero return true exactly if one remaining system is consistent. Induction on the number of eliminated variables proves the answer correct for the full arbitrary prefix. The proof includes empty, repeated or identical disjuncts, tautological systems, unrelated variables and zero-variable instances.

Gaussian elimination compresses each system in k variables to at most k independent equations or one contradictory row after each step. With n variables and m original rows, elementary bit operations over F₂ give O(m n²+n⁴) as a simple upper bound, with linear-factor overhead for reading the original encoding. No alternation parameter is needed. By the paper's backdoor reduction, this yields polynomial evaluation of QBF given a strong AFF backdoor of size one in its setting. No result for the 2-CNF disjunction is asserted.

## Prior-art comparison (2026-11-30)

The current author preprint is v1; the institutional thesis and its backdoor lemmas were also checked. Searched for newer original-paper versions, exact 2-Disjunct-QBF(AFF), one-variable strong affine backdoors and quantified unions of two affine solution spaces. No later resolution was located in the sources checked. Ordinary quantified AFF tractability handles a single system; the union need not be affine (three points in F₂² already suffice). The source's fixed-quantifier-structure algorithms and four-disjunct hardness do not give the unrestricted two-disjunct upper bound. [Clausal Deletion Backdoors, 2605.12073](https://arxiv.org/abs/2605.12073) concerns a different parameter. The needed step here is the forced-fiber XOR merge, not simply applying Gaussian elimination to an affine matrix. This is a literature screen, not a priority or external-referee claim.

## Replay

Run python replay.py (standard library). It exhausts all pairs of affine sets in F₂^n for n≤3 and all quantifier prefixes, and tests seeded redundant and inconsistent systems through n=8 against direct branching.
