# Topology Book: Requirements from the Analysis Series (v1)

*Handoff note for the agent writing the topology book (point-set and algebraic topology). It records what the four analysis books (I. Metric Spaces and Measure; II. Complex Analysis; III. Functional Analysis and Fourier Analysis; IV. Where the Analyses Meet) will import from the topology book, which topics each book owns, and the conventions both sides must share. Format, labels, stars, solutions file, workbook and build pipeline follow* Category Theory Through Problems *Style Guide v2, sections 3–10.*

---

## 1. Role of the topology book in the series

- It is the **canonical home** for point-set and algebraic topology. The analysis books do not re-prove its results; they list them in an *Imported results* section (exact statement plus problem number in the topology book), so each analysis book stays readable on its own.
- **Reader's background:** much of Munkres chapters 1–4 (topological spaces, continuity, connectedness, compactness, countability). The reader has **forgotten Urysohn's lemma, the metrization theorem, and most of Munkres chapter 6** (metrization and paracompactness), so these must be built as problems from scratch. The reader has proved Arzelà–Ascoli for C(K, Y) with K compact metric (three proofs) and knows the compact-open topology for compact X.
- **Related books already written** (cross-reference, do not duplicate without saying so):
  - *Nets and Filters* (v2): nets, filters, subnets, ultrafilters, Tychonoff four ways (6.1–6.4), Kelley's Tychonoff ⇒ choice (6.5), βD for discrete D (6B), Cauchy filters, convergence spaces.
  - *Category Theory Through Problems* (v2): Urysohn and the cube embedding (Challenge prerequisite in 12E), Stone–Čech, fundamental groupoids and van Kampen (12B), covering spaces, π₁(S¹) ≅ ℤ two ways and the universal cover (12H), partitions of unity and manifolds (12I).
  - Decide explicitly, in the topology book's introduction, whether it re-proves these (recommended: yes, it becomes their canonical home) and give a short table mapping its problems to the corresponding problems in those two books.

## 2. Ownership: which book proves what

| Topic | Owner | Notes |
|---|---|---|
| Separation axioms, Urysohn, Tietze, metrization, partitions of unity | **Topology** | Analysis books import |
| Locally compact Hausdorff spaces, one-point compactification, exhaustion by compacts | **Topology** | |
| Tychonoff, Stone–Čech for general spaces | **Topology** (citing Nets and Filters) | |
| Initial and final topologies, product topology | **Topology** | Book III builds weak and weak-* topologies on top of these |
| Compact-open topology, compact convergence, general Ascoli (Munkres 47.1) | **Topology** | Book I keeps the metric Ascoli on C(K, Y), K compact |
| Uniform spaces (entourages, uniform continuity, completion) | **Topology** | Optional but wanted; the reader listed it as a next step |
| Completeness, completion of metric spaces, contraction mapping, Baire for complete metric spaces | **Analysis Book I** | Topology may add Baire for LCH spaces |
| Measure theory, L^p, Riesz–Markov | **Analysis Books I and III** | |
| Fundamental group, covering spaces, lifting, winding number (topological definition), degree on S¹ | **Topology** | Book II imports and proves the integral formula for winding number |
| Brouwer fixed point theorem in all dimensions | **Topology** | Book IV uses it for Schauder |
| Cauchy's theorem (homotopy and homology versions), logarithms on simply connected domains via integrals | **Analysis Book II** | |
| Topological vector spaces, Banach–Alaoglu | **Analysis Book III** | Imports Tychonoff and initial topologies |

## 3. Required exports

Each item below must be proved as a numbered or prerequisite problem, with **exactly this statement or a stronger one**. List them all in an **Exports** table (section 5) with their final problem numbers.

### 3.1 Point-set topology

- **E1. Normality.** Metric spaces are normal; compact Hausdorff spaces are normal.
- **E2. Urysohn's lemma.** In a normal space, disjoint closed sets A, B have a continuous f : X → [0,1] with f = 0 on A and f = 1 on B.
- **E3. Urysohn's lemma, LCH form.** If X is locally compact Hausdorff, K ⊂ U with K compact and U open, there is f ∈ C_c(X) with 0 ≤ f ≤ 1, f = 1 on K, and supp f ⊂ U compact. *(Used by Lusin's theorem, density of C_c in L^p, and Riesz–Markov.)* Include the lemma it needs: in an LCH space, K ⊂ U has an open V with compact closure and K ⊂ V ⊂ V̄ ⊂ U.
- **E4. Tietze extension.** A continuous bounded real function on a closed subset of a normal space extends to the whole space with the same bound; also the unbounded version.
- **E5. Partitions of unity, LCH form.** If K is compact in an LCH space and K ⊂ U₁ ∪ … ∪ Uₙ with each Uᵢ open, there are hᵢ ∈ C_c(X) with 0 ≤ hᵢ ≤ 1, supp hᵢ ⊂ Uᵢ, and Σ hᵢ = 1 on K. *(Riesz–Markov.)* Paracompactness is not needed by the analysis books; include it only if the topology book wants it for its own sake.
- **E6. Urysohn metrization.** A second countable regular space is metrizable. Corollary needed explicitly: **a compact Hausdorff space is metrizable iff it is second countable.** *(Book III: the weak-* unit ball of the dual of a separable space is metrizable.)*
- **E7. LCH spaces.** The one-point compactification of an LCH space is compact Hausdorff. An open subset of an LCH space is LCH.
- **E8. Exhaustion by compacts.** A σ-compact LCH space (for example an open subset of ℝⁿ or ℂ) has compact sets K₁ ⊂ int K₂ ⊂ K₂ ⊂ int K₃ ⊂ … with union X, and every compact subset lies in some Kₙ. Give the explicit construction for open Ω ⊂ ℂ: Kₙ = {z ∈ Ω : |z| ≤ n, dist(z, ℂ∖Ω) ≥ 1/n}.
- **E9. Compact convergence is metrizable on hemicompact spaces.** With E8, the topology of compact convergence on C(Ω, ℂ) comes from the metric Σ 2⁻ⁿ min(1, sup over Kₙ of |f − g|), and it equals the compact-open topology. *(Book II: Montel and normal families.)*
- **E10. General Ascoli** in the compact convergence topology (Munkres Theorem 47.1), including where the converse needs X locally compact Hausdorff. The reader left Lemmas A and B (the pointwise closure of an equicontinuous family is equicontinuous; on an equicontinuous family, pointwise convergence equals compact convergence) as open exercises: make them problems.
- **E11. Tychonoff's theorem** for arbitrary products (cite or reprove Nets and Filters 6.3).
- **E12. Initial topologies.** Universal property: g into X is continuous iff each fᵢ ∘ g is; nets and filters converge iff their images do. Product and subspace topologies as special cases. *(Book III defines the weak and weak-* topologies as initial topologies.)*
- **E13. Connectedness in ℝⁿ.** An open connected subset of ℝⁿ is polygonally path-connected. In a locally path-connected space, the components are open and equal the path components.
- **E14 (wanted, optional). Stone–Čech for Tychonoff spaces**, and C(βℕ) ≅ ℓ^∞ as rings. *(Book III: Banach limits, Two proofs with Hahn–Banach.)*
- **E15 (wanted, optional). Uniform spaces:** entourages, uniform continuity, uniform equicontinuity, Cauchy filters, completion, and the uniform-space form of "A compact, A ⊂ U open ⇒ an entourage-neighborhood of A lies in U" (the reader's doubled-radius proof, Munkres Exercise 27.2).

### 3.2 Algebraic topology

- **E16. Path homotopy and the fundamental group.** Path homotopy as an equivalence relation; π₁(X, x) as a group; change of base point along a path; convex and star-shaped subsets of ℝⁿ are simply connected.
- **E17. Covering maps and lifting.** Path lifting and homotopy lifting for covering maps; the lifting criterion for maps from simply connected, locally path-connected spaces.
- **E18. The exponential covering.** exp : ℂ → ℂ∖{0} is a covering map. Corollaries needed explicitly:
  - every path in ℂ∖{0} has a continuous logarithm (and argument) along it, unique up to 2πik;
  - a continuous map from a simply connected, locally path-connected space into ℂ∖{0} has a continuous logarithm and continuous n-th roots.
  *(Book II proves the holomorphic version via integrals and compares the two: a Two proofs pair.)*
- **E19. Winding number, topological definition.** For a closed path γ in ℂ and a ∉ γ, define n(γ, a) by lifting (γ − a)/|γ − a|. Prove: it is an integer; it is invariant under homotopy of closed paths in ℂ∖{a}; it is locally constant in a on ℂ∖γ; it is 0 on the unbounded component. *(Book II proves n(γ, a) = (1/2πi) ∫_γ dz/(z − a) for piecewise C¹ γ.)*
- **E20. π₁(S¹) ≅ ℤ and degree.** Degree of maps S¹ → S¹, its homotopy invariance, and the no-retraction theorem D² → S¹. Include the topological proof of the fundamental theorem of algebra. *(Book II gives the Liouville proof; Book IV may compare the two.)*
- **E21. Brouwer fixed point theorem in every dimension n.** Any method (singular homology, or an analytic or differential-forms proof of no-retraction). State which method is used and what it assumes. *(Book IV: Schauder's fixed point theorem and Peano.)*
- **E22 (optional). Homology.** If the book develops singular homology, include H₁ ≅ π₁^ab for path-connected spaces. Book II's homology version of Cauchy's theorem uses only integer combinations of closed curves and the integral winding number, so it does not depend on this; a cross-reference is welcome but not required.
- **Not needed by the analysis books:** the Jordan curve theorem, invariance of domain, paracompactness. Include them only if the topology book wants them for its own sake.

## 4. Conventions both sides must share

- **Path composition.** State the convention once and use it everywhere. The Category Theory book writes composition right to left (gf means f first). For paths, recommend writing concatenation as α · β with **α traversed first**, and say explicitly how this relates to the Category Theory book's Π₁ convention.
- **Compact** does not include Hausdorff. **Neighborhood** of x: any set containing an open set containing x (as in Nets and Filters). **ℕ = {1, 2, 3, …}**. **LCH** = locally compact Hausdorff, with locally compact meaning every point has a compact neighborhood.
- **Closed ball** B̄(x, r) = {d ≤ r} (not the closure of the open ball; the reader studied where these differ).
- US spelling (neighborhood, generalize), matching the other books.
- Choice is assumed; flag where it is used, as Nets and Filters does.
- Mathematics in LaTeX with `$...$`, standard amsmath/amssymb only.

## 5. Interface deliverable

In addition to the book, its solutions file and its workbook, please produce **`Topology-Exports-v1.md`**: one table with a row for each of E1–E22 giving

| Export | Exact statement as proved | Problem number | Hypotheses actually used | Consumed by |
|---|---|---|---|---|

Keep problem numbers stable once the exports table is published. If anything is renumbered, add a concordance (previous → current), as the Category Theory solutions file does. The analysis books will cite these numbers in their *Imported results* sections.

## 6. Outline of the analysis series

This outline is at chapter level and may still change. Problem numbers are not yet fixed. Square brackets show which exports from section 3 each chapter imports.

**Series thesis.** Real, complex and functional analysis are one subject, built on four ideas: **completeness, compactness, connectedness and linearity**. The same few arguments keep returning: the ε/3 estimate, the diagonal argument, nested sets and Baire, and Zorn's lemma through Hahn–Banach. Each book has a Pattern atlas listing them. The signature device is **Two proofs** (a concrete proof against a structural one, then a comparison), as in the Category Theory book.

**Dependencies.** Topology book ⇢ I ⇢ II ⇢ III ⇢ IV. Book II needs only Part A of Book I. All imports from earlier books are listed in each book's *Imported results* section.

### Book I. Metric Spaces and Measure

*Opening toolkit:* the ε/3 argument, the diagonal argument, nested sets.

**Part A. Metric foundations**
1. **Completeness.** Completion of a metric space, and ℝ from ℚ; the contraction mapping theorem and Picard–Lindelöf; completeness of C(X, Y) in the sup metric; the Baire category theorem; Cantor's intersection theorem. *Two proofs:* nowhere-differentiable continuous functions, by an explicit series against Baire. Plus: a pointwise limit of continuous functions is continuous on a residual set.
2. **Compactness in function spaces.** A short review of metric Arzelà–Ascoli with a proof ledger (total boundedness, diagonal, Tychonoff); the non-complete codomain case; Dini's theorem; Peano's existence theorem, contrasted with Picard–Lindelöf; Stone–Weierstrass. *Two proofs:* Weierstrass approximation, by Bernstein polynomials against the lattice/Stone argument. [E1, E4, E10, E11]

**Part B. Measure and integration**

3. **Measures.** Algebras and σ-algebras; outer measure and Carathéodory's construction; Lebesgue measure and its regularity; the Cantor set; Vitali's non-measurable set; Borel–Cantelli.
4. **Integration.** Measurable functions and simple approximation; the monotone convergence theorem, Fatou's lemma and dominated convergence; Riemann against Lebesgue (Lebesgue's criterion, Volterra's function); product measures and Fubini–Tonelli, with counterexamples when the hypotheses fail.
5. **L^p spaces.** Hölder and Minkowski; Riesz–Fischer; density of C_c and of step functions; modes of convergence (the typewriter sequence, cross-referenced to Nets and Filters 7.5); Egorov; Lusin. [E3, E4, E8]
6. **Differentiation.** The Vitali covering lemma; the Hardy–Littlewood maximal function; Lebesgue differentiation; bounded variation and absolute continuity; the fundamental theorem of calculus for the Lebesgue integral; signed measures and the Hahn decomposition.

### Book II. Complex Analysis

This book takes over Parts 0–2 of the reader's *Road to Modular Forms* problem list.

7. **The Cauchy chain.** Cauchy–Riemann; primitives; Goursat; Cauchy's theorem for a disc; the Cauchy integral formula and all derivatives; Cauchy inequalities; Taylor series; Liouville and the fundamental theorem of algebra; the identity theorem; Morera. *Two proofs:* the fundamental theorem of algebra, by Liouville against degree theory. [E13, E20]
8. **Global Cauchy and residues.** The winding number as an integral; Cauchy's theorem in homotopy and homology forms (Dixon); logarithms and roots on simply connected domains; isolated singularities, Riemann's removable singularity theorem, Casorati–Weierstrass; the residue theorem and contour integrals; the argument principle; Rouché; the open mapping theorem; maximum modulus; Schwarz's lemma and the automorphisms of the disc. *Two proofs:* existence of logarithms, by covering-space lifting against integration. [E16–E19]
9. **Families of holomorphic functions.** Weierstrass convergence; Hurwitz; Montel's theorem (Ascoli plus the Cauchy estimates) in the topology of compact convergence; the Riemann mapping theorem. *Two proofs:* Riemann mapping, by an extremal problem through Montel against Koebe's square-root construction. [E8, E9, E10]
10. **Series and products.** Series: absolute convergence, the M-test, Cauchy–Hadamard; Dirichlet series and Abel summation; π cot πz and ζ(2k); Eisenstein-type double series. Products: convergence and logarithmic derivatives; the sine product and Wallis; the Euler product for ζ and divergence of Σ1/p; Weierstrass factorization and Mittag-Leffler; Gamma (Weierstrass product, reflection, Gauss's formula, duplication, Bohr–Mollerup, Stirling); the products ∏(1 − qⁿ) and η, and the partition generating function. *Extension:* Hadamard factorization.
11. **Harmonic functions.** The mean value property; the Poisson kernel; the Dirichlet problem on the disc; Harnack; the reflection principle.

### Book III. Functional Analysis and Fourier Analysis

12. **Normed and Banach spaces.** Examples (ℓ^p, C(K), L^p); bounded operators; quotients; finite-dimensional spaces; Riesz's lemma, and why Ascoli is needed at all.
13. **The Baire theorems.** Uniform boundedness, open mapping, closed graph; a continuous function whose Fourier series diverges at a point; no countable Hamel basis. *Two proofs:* uniform boundedness, by Baire against the gliding hump.
14. **Hahn–Banach.** Analytic and geometric forms; separation of convex sets; Banach limits. *Two proofs:* Banach limits, by Hahn–Banach against ultrafilters. [E14]
15. **Hilbert spaces.** Projection onto closed convex sets; the Riesz representation theorem; orthonormal bases; Bessel and Parseval; L² Fourier series. *Two proofs:* Radon–Nikodym, by von Neumann's Hilbert-space proof against the Hahn decomposition.
16. **Weak topologies and duality.** Locally convex spaces; weak and weak-* topologies as initial topologies; Banach–Alaoglu; metrizability of the weak-* ball for separable spaces; reflexivity; the duals of L^p; the Riesz–Markov theorem C(K)* = M(K). [E3, E5, E6, E7, E11, E12]
17. **Compact operators.** Integral operators are compact (Ascoli); the Fredholm alternative; the spectral theorem for compact self-adjoint operators; Sturm–Liouville problems.
18. **Fourier analysis.** Fejér; Riemann–Lebesgue; L¹ and L² Fourier transforms; Plancherel; Poisson summation. *Two proofs:* Weierstrass approximation, by Fejér against Bernstein (cross-referenced to Book I).

### Book IV. Where the Analyses Meet

These are independent capstone projects, each opening with a Prerequisites line.

- **19A. Theta and zeta.** The theta transformation; the analytic continuation and functional equation of ζ; the completed function ξ. *Two proofs:* the theta transformation, by Poisson summation against contour integration.
- **19B. The prime number theorem.** *Two proofs:* Newman's contour argument against Wiener–Ikehara (a Fourier/Tauberian proof).
- **19C. q-series and the door to modular forms.** Euler's pentagonal number theorem; the Jacobi triple product; the η transformation law; Eisenstein series; Δ = η²⁴.
- **19D. Banach algebras.** The spectrum is nonempty (by Liouville); Gelfand theory; Wiener's 1/f theorem. *Two proofs:* Wiener's 1/f theorem, by Wiener's original argument against Gelfand theory.
- **19E. Fixed points and ODEs.** Brouwer's theorem leads to Schauder's, which gives a second proof of Peano's theorem. [E21]
- **19F. The spectral theorem for bounded self-adjoint operators.** Continuous functional calculus (Stone–Weierstrass) and spectral measures (Riesz–Markov).
