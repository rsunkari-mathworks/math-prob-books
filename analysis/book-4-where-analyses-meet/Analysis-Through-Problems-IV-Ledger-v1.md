# *Analysis Through Problems IV: Where the Analyses Meet*: ledger (v1)

*The shared memory between agent sessions. Every drafting, editing and errata agent reads this file first and returns an updated copy before finishing. Solutions agents read it but do not return it. Keep the file name; the updated copy replaces the previous one. Do not delete rows: mark them as moved or removed, with a reason.*

**Last updated by:** (session code, date)

## 1. Status by chapter

| Chapter | Drafted | Edited (part pass) | Solutions written | Errata applied |
|---|---|---|---|---|
| 19 | | | | |
| 20 | | | | |
| 21 | | | | |
| 22 | | | | |
| 23 | | | | |
| 24 | | | | |
| 25 | | | | |
| 26 | | | | |

## 2. Problem register

Pre-filled from the outline with status *planned*. Prerequisite problems appear at the end; move each to its place when drafted. Status values: planned, drafted, edited, reviewed.

| Number | Anchor | Label: title | ★ | One-line statement | Status |
|---|---|---|---|---|---|
| 19.1 | problem-19-1 | Core: the theta function | ★★ | | planned |
| 19.2 | problem-19-2 | Two proofs: the theta transformation | ★★★ | | planned |
| 19.3 | problem-19-3 | Core: the Mellin transform of theta | ★★ | | planned |
| 19.4 | problem-19-4 | Core: analytic continuation and the functional equation | ★★★ | | planned |
| 19.5 | problem-19-5 | Two proofs: continuing ζ to the left | ★★ | | planned |
| 19.6 | problem-19-6 | Extension: the Hadamard product for ξ | ★★★ | | planned |
| 19.7 | problem-19-7 | Exit: the zeros of ζ | ★★ | | planned |
| 20.1 | problem-20-1 | Core: Chebyshev's estimates | ★★ | | planned |
| 20.2 | problem-20-2 | Core: ζ has no zeros on Re s = 1 | ★★ | | planned |
| 20.3 | problem-20-3 | Core: Newman's analytic theorem | ★★★ | | planned |
| 20.4 | problem-20-4 | Two proofs: the prime number theorem | ★★★ | | planned |
| 20.5 | problem-20-5 | Exit: error terms and zeros | ★★ | | planned |
| 21.1 | problem-21-1 | Core: Dirichlet characters | ★★ | | planned |
| 21.2 | problem-21-2 | Core: Dirichlet L-functions | ★★ | | planned |
| 21.3 | problem-21-3 | Core: L(1,χ) ≠ 0 for nonreal χ | ★★ | | planned |
| 21.4 | problem-21-4 | Two proofs: L(1,χ) ≠ 0 for real χ | ★★★ | | planned |
| 21.5 | problem-21-5 | Core: Dirichlet's theorem | ★★ | | planned |
| 21.6 | problem-21-6 | Exit: the functional equation of L(s,χ) | ★★ | | planned |
| 22.1 | problem-22-1 | Core: the Jacobi triple product | ★★★ | | planned |
| 22.2 | problem-22-2 | Two proofs: the pentagonal number theorem | ★★★ | | planned |
| 22.3 | problem-22-3 | Core: theta functions in two variables | ★★ | | planned |
| 22.4 | problem-22-4 | Two proofs: the eta transformation | ★★★ | | planned |
| 22.5 | problem-22-5 | Core: modular forms and Eisenstein series | ★★ | | planned |
| 22.6 | problem-22-6 | Core: the valence formula | ★★★ | | planned |
| 22.7 | problem-22-7 | Application: dimensions and the discriminant | ★★ | | planned |
| 22.8 | problem-22-8 | Exit: Ramanujan's τ function | ★ | | planned |
| 23.1 | problem-23-1 | Two proofs: Brouwer's fixed point theorem | ★★★ | | planned |
| 23.2 | problem-23-2 | Core: Schauder's fixed point theorem | ★★★ | | planned |
| 23.3 | problem-23-3 | Two proofs: Peano's theorem | ★★ | | planned |
| 23.4 | problem-23-4 | Application: nonlinear integral equations | ★★ | | planned |
| 23.5 | problem-23-5 | Transfer: compactness is essential | ★★ | | planned |
| 23.6 | problem-23-6 | Exit: the Markov–Kakutani theorem | ★★ | | planned |
| 24.1 | problem-24-1 | Core: Banach algebras and the spectrum | ★★ | | planned |
| 24.2 | problem-24-2 | Core: the spectral radius formula | ★★★ | | planned |
| 24.3 | problem-24-3 | Core: the Gelfand transform | ★★★ | | planned |
| 24.4 | problem-24-4 | Two proofs: Wiener's 1/f theorem | ★★★ | | planned |
| 24.5 | problem-24-5 | Extension: Wiener's Tauberian theorem | ★★★ | | planned |
| 24.6 | problem-24-6 | Core: commutative C*-algebras | ★★★ | | planned |
| 24.7 | problem-24-7 | Exit: noncommutative spectra | ★ | | planned |
| 25.1 | problem-25-1 | Core: the continuous functional calculus | ★★★ | | planned |
| 25.2 | problem-25-2 | Core: spectral measures | ★★★ | | planned |
| 25.3 | problem-25-3 | Two proofs: the spectral theorem for bounded self-adjoint operators | ★★★ | | planned |
| 25.4 | problem-25-4 | Application: examples | ★★ | | planned |
| 25.5 | problem-25-5 | Exit: unbounded self-adjoint operators | ★★ | | planned |
| 26.1 | problem-26-1 | Core: the Hardy space $H^2$ | ★★ | | planned |
| 26.2 | problem-26-2 | Core: Beurling's theorem | ★★★ | | planned |
| 26.3 | problem-26-3 | Two proofs: the Blaschke condition | ★★ | | planned |
| 26.4 | problem-26-4 | Core: Blaschke products and inner–outer factorization | ★★★ | | planned |
| 26.5 | problem-26-5 | Application: the Paley–Wiener theorem | ★★★ | | planned |
| 26.6 | problem-26-6 | Exit: where to go next | ★ | | planned |
| prep |  | Prerequisite: the fundamental domain of SL₂(ℤ) | ★★ | | planned |

## 3. Imports

Provisional numbers come from the outline (section 7). When the source's exports table is published in the repository (`…-Exports-v1.md`), an editor fills in the confirmed number and updates every citation in the book.

| Import | Statement (short) | Provisional | Confirmed | Used in |
|---|---|---|---|---|
| I-E2 | Contraction mapping theorem | Book I, 1.5 | | 23.4 |
| I-E7 | Metric Arzelà–Ascoli | Book I, 2.2–2.4 | | 23.2, 23.3 |
| I-E10 | Peano | Book I, 2.8 | | 23.3 |
| I-E11 | Stone–Weierstrass | Book I, 2.12 | | 23.1, 24.6, 25.1 |
| I-E15, I-E17, I-E18 | Differentiation under the integral; Fubini; Gaussian | Book I, 4.6, 4.12, 4.14 | | 19.1–19.3 |
| II-E1, II-E2 | Cauchy formula and estimates; Liouville | Book II, 7.6, 7.7 | | 24.1, 24.2 |
| II-E3, II-E4, II-E5 | Identity theorem; Morera and parameter integrals; Weierstrass convergence | Book II, 7.8, 7.10, 7.11 | | 19, 22, 26.5 |
| II-E7 | Residues; argument principle | Book II, 8.6, 8.8 | | 20.3, 22.4, 22.6 |
| II-E8 | $SL_2(\mathbb Z)$ on $\mathbb H$ | Book II, 8.13 | | 22 prerequisite |
| II-E10, II-E14 | Dirichlet series; Euler product | Book II, 10.2, 10.9 | | 19, 20, 21 |
| II-E11, II-E12 | Cotangent; $\zeta(2k)$; Eisenstein series | Book II, 10.3–10.5 | | 19.2(b), 19.4(c), 22.5 |
| II-E13, II-E18 | Products; $\eta$ and partitions | Book II, 10.6, 10.7, 10.14 | | 22, 26.4 |
| II-E16, II-E17 | $\Gamma$; Stirling | Book II, 10.11–10.13 | | 19.3–19.6 |
| II-E19, II-E20, II-E21 | Poisson integral; Jensen; Hadamard | Book II, 11.3, 11.9, 11.10 | | 19.6, 26 |
| III-E1, III-E2 | Neumann series; uniform boundedness | Book III, 12.6, 13.1 | | 24.1, 24.2 |
| III-E4, III-E5 | Hahn–Banach; Banach limits | Book III, 14.1–14.3, 14.5 | | 23.6, 24 |
| III-E6, III-E7 | Hilbert-space structure; $L^2$ Fourier series | Book III, 15.2–15.5 | | 25, 26 |
| III-E9, III-E10 | Banach–Alaoglu; Riesz–Markov | Book III, 16.3, 16.7 | | 24.3, 25.2 |
| III-E11, III-E12 | Spectrum nonempty; compact self-adjoint spectral theorem | Book III, 17.4, 17.7 | | 24.1, 25.4 |
| III-E13, III-E14 | Fejér; Riemann–Lebesgue; Fourier transform, Plancherel | Book III, 18.1–18.6 | | 20.4(b), 24.4, 24.5, 26.5 |
| III-E15 | Poisson summation | Book III, 18.7 | | 19.2, 21.6, 22.4 |
| III-E16 | Fourier analysis on finite abelian groups | Book III, 18.10 | | 21.1 |
| Topology II, E21 | Brouwer in every dimension | Topology II, 7.8 | | 23.1, 23.2 |

**Note on numbering.** Topology II's outline lists the consumer of E21 (Brouwer) as "IV.19E", the earlier label of the fixed-point capstone. It is now Chapter 23.

## 4. Definitions register

| Term | Defined in | Notes |
|---|---|---|

## 5. Notation register

| Symbol | Meaning | First used |
|---|---|---|

## 6. Forward references

| Promise (text) | Made in | To be delivered in | Delivered? |
|---|---|---|---|

## 7. Choice log

| Problem | Form of choice (Zorn, well-ordering, dependent or countable choice) |
|---|---|

## 8. Cited theorems

| Theorem | Used in | Reference |
|---|---|---|

## 9. Changes to the outline

| Session | Change | Reason |
|---|---|---|

## 10. Concordance (only if numbers moved after editing)

| Previous | Now | Reason |
|---|---|---|

## 11. Errata log

| Erratum | Found by | Decision | Fixed in | Statement changed? |
|---|---|---|---|---|

## 12. Open questions for the author

| Question | Raised by | Answer |
|---|---|---|
