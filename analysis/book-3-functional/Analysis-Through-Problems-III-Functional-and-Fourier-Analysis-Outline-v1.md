# *Analysis Through Problems III: Functional Analysis and Fourier Analysis*: outline and drafting brief (v1)

*For the agents drafting Book III of the analysis series. This file fixes the scope, every chapter and problem, the imported results, the exports promised to Book IV, and the book-specific drafting notes. The series conventions, labels, pattern names and **standing instructions** are in the Book I outline,* `analysis/book-1-metric-measure/Analysis-Through-Problems-I-Metric-Spaces-and-Measure-Outline-v3.md`*, sections 2, 3 and 9; they apply here unchanged. Format follows the* Category Theory Through Problems *Style Guide (v3), sections 3–10. Agent prompts are in* `analysis/Analysis-Agent-Prompts-v1.md`.

---

## 1. What the book is

**Title:** *Analysis Through Problems III: Functional Analysis and Fourier Analysis*. **Subtitle:** *A problem book for advanced undergraduates and beginning graduate students*. **Edition:** first edition (v1).

**Role in the series.** Book III covers Chapters 12–18. It turns the function spaces of Book I into the objects of study: Banach and Hilbert spaces, their duals, and operators on them. It ends with Fourier analysis, where all three earlier strands meet.

**Thesis.** Functional analysis is the four ideas of the series, made linear:
- **Completeness** gives the Baire theorems (Chapter 13).
- **Compactness** survives in infinite dimensions only in weak forms: Banach–Alaoglu and compact operators (Chapters 16–17).
- **Linearity** turns approximation into duality: Hahn–Banach and Riesz representation (Chapters 14–16).
- **Connectedness** appears through the spectrum, where Liouville's theorem forces it to be nonempty (17.4).

Fourier analysis (Chapter 18) is the test case: every theorem in it uses at least two of the four.

**Signature device: Two proofs**, as in the series. Several pairs show that a "big theorem" proof can be replaced by a hands-on one: uniform boundedness without Baire (13.1), and Banach limits by ultrafilters (14.5). Others show the reverse: Radon–Nikodym by Hilbert space (15.6), and Poisson summation by contour integration (18.7).

**Reader and background.** As in Book I, section 1, plus Books I and II (imported by number, section 7) and Topology I (E3, E5–E7, E11, E12, E14). Linear algebra at the level of finite-dimensional inner product spaces is assumed. Everything else is built as problems.

**Size target.** 63 numbered problems (Chapters 12–18: 8, 7, 8, 9, 10, 10, 11), 2 planned prerequisite problems, 6 Two proofs problems, 7 exit problems. About 1,400–1,700 lines of markdown.

## 2. Conventions

These are the series conventions (Book I outline, section 2), plus:
- Normed spaces are over $\mathbb K=\mathbb R$ or $\mathbb C$, stated in each chapter. Inner products are **linear in the first variable** and conjugate-linear in the second.
- $B(X,Y)$ is the space of bounded linear operators, with $B(X)=B(X,X)$. $X^*$ is the dual, with $\langle x,x^*\rangle$ or $x^*(x)$ for the pairing. $T^*$ is the Banach-space adjoint, and $T^\dagger$ the Hilbert-space adjoint, when both appear in one problem; otherwise $T^*$.
- $\sigma(T)$ is the spectrum, $\rho(T)$ the resolvent set, $R_\lambda=(\lambda-T)^{-1}$, and $r(T)$ the spectral radius.
- **Weak** convergence is written $x_n\rightharpoonup x$, and **weak-*** convergence $x_n^*\overset{*}{\rightharpoonup}x^*$.
- Fourier conventions as in the series: $\hat f(n)$ on $\mathbb T$ with the factor $\frac1{2\pi}$, and $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$ on $\mathbb R$.

## 3. Labels, numbering, anchors

As in the Book I outline, section 3, including **Exit**. Book III has its own opening toolkit (T1–T2).

## 4. Structure

**Front matter:**
- **Introduction:** goal; role in the series; Two proofs with a miniature example (uniform boundedness two ways, 13.1); labels; difficulty; roadmap; running examples; strand table; prerequisite index.
- **Imported results:** from Books I–II and Topology I.
- **How to use this book.**
- **Reading routes:**
  - the full course;
  - a Hilbert-space route (12, 15, 17, 18);
  - the route to Book IV (12.6, 13.1, 14.1–14.3, 15.2–15.5, 16.3, 16.7, 17.1–17.4, 17.7, 18.5–18.7, 18.10).
- **Contents.**

**Back matter:** Cited theorems, Pattern atlas, Notation index, Exports (pointing to `Analysis-III-Exports-v1.md`), Further reading:
- Brezis;
- Kreyszig;
- Rudin, *Real and Complex Analysis* and *Functional Analysis*;
- Conway, *A Course in Functional Analysis*;
- Katznelson, *An Introduction to Harmonic Analysis*;
- Stein and Shakarchi, *Fourier Analysis* and *Functional Analysis*.

**Running examples** (traced in the introduction):
1. **The shift on $\ell^2$:** bounded, with norm $1$ (12.2); not compact (17.1); no eigenvalues, while its adjoint has many (17.9); a model for $H^2$ (Book IV, 26.2).
2. **The Volterra operator $Vf(x)=\int_0^xf$:** compact by Ascoli (17.2); spectrum $\{0\}$ with no eigenvalues (17.9); compare Book I, 1.7.
3. **The Dirichlet and Fejér kernels:** the uniform boundedness principle (13.2); an approximate identity against a kernel that is not one (18.2–18.3).
4. **$C[0,1]$ and $L^2[0,1]$:** completeness depends on the norm (Book I, 1.9; 12.1); the dual of $C(K)$ is measures (16.7) while the dual of $L^2$ is $L^2$ (15.3).

**Parts:**
- **Part E. Banach and Hilbert spaces:** the toolkit and Chapters 12–15.
- **Part F. Duality, operators, and Fourier analysis:** Chapters 16–18.

## 5. Chapter-by-chapter outline

Notation: **[III-E*n*]** marks an export (section 8). Imports are cited as in section 7.

### Opening toolkit. Two arguments from Books I and II, made linear

- **T1 [The summable series test, recalled] ★** Recall Book I, 5.2(a) (I-E20): a normed space is complete iff every absolutely summable series converges. Use it to show $B(X,Y)$ is complete when $Y$ is (forward to 12.2).
- **T2 [Density plus estimate, recalled] ★** Recall Book I, 5.5 and 6.3. State the pattern abstractly: if $T_n$ are linear with $\sup\|T_n\|<\infty$ and $T_nx\to Tx$ on a dense set, then on the whole space. Then ask what happens without the uniform bound; 13.1 and 13.2 answer.

### Part E. Banach and Hilbert spaces

#### Chapter 12. Normed and Banach spaces

**Core proof path:** 12.2 → 12.3 → 12.4 → 12.5 → 12.6. **Two proofs:** none. 12.4 settles Book I, 2.15.

- **12.1 [Core: examples of Banach spaces] ★** $\ell^p$, $c_0$, $C(K)$, $L^p$ and $C^k[0,1]$, with their norms; completeness by T1 (Book I, 1.9 and 5.2). Which pairs are the same space with different norms?
- **12.2 [Core: bounded operators] ★** **[III-E1]**
  - (a) Continuity is equivalent to boundedness; the operator norm.
  - (b) $B(X,Y)$ is complete when $Y$ is (T1).
  - (c) Examples: the shift, multiplication operators, integral operators.
  - (d) Differentiation on $C^1\subseteq C$ is unbounded.
- **12.3 [Core: finite-dimensional spaces] ★★**
  - (a) All norms on $\mathbb K^n$ are equivalent (compactness of the sphere).
  - (b) Finite-dimensional subspaces are closed; linear maps out of finite-dimensional spaces are bounded.
  - (c) Where it breaks: two inequivalent norms on $C[0,1]$.
- **12.4 [Core: Riesz's lemma] ★★**
  - (a) For a closed proper subspace $M$ and $\varepsilon>0$, there is a unit vector at distance $>1-\varepsilon$ from $M$.
  - (b) The closed unit ball is compact iff the dimension is finite.
  - (c) This answers Book I, 2.15, and explains Book I, 2.9.
- **12.5 [Core: quotients, completions and extension] ★★** **[III-E1]**
  - (a) $X/M$ is Banach for closed $M$.
  - (b) The completion of a normed space is a Banach space (Book I, 1.2 (I-E1)).
  - (c) **Extension by continuity (BLT):** a bounded operator on a dense subspace extends uniquely, with the same norm (**density plus estimate**).
- **12.6 [Core: Neumann series and invertibility] ★** **[III-E1]**
  - (a) If $\|T\|<1$ then $I-T$ is invertible, with inverse $\sum T^n$.
  - (b) The invertible operators form an open set, and inversion is continuous.
  - (c) Compare Book I, 1.7: the Volterra iteration as a Neumann series.
- **12.7 [Core: separability and Schauder bases] ★★**
  - (a) $\ell^p$ ($p<\infty$), $c_0$, $C[0,1]$ (Book I, 2.14 (I-E12)) and $L^p$ ($p<\infty$) are separable; $\ell^\infty$ is not.
  - (b) Schauder bases in $c_0$ and $\ell^p$; Hamel bases against Schauder bases.
- **12.8 [Exit: when bounded sets are compact] ★★**
  - (a) $H(\Omega)$ (Book II, 9.10 (II-E9)) has all closed bounded sets compact, so by 12.4 no norm induces its topology.
  - (b) What kind of space is it? Chapter 16 answers: a locally convex (Fréchet) space.

#### Chapter 13. The Baire theorems

**Core proof path:** 13.1 → 13.3 → 13.4. **Two proofs:** 13.1.

- **13.1 [Two proofs: the uniform boundedness principle] ★★★** **[III-E2]** A pointwise bounded family of bounded operators on a Banach space is uniformly bounded.
  - (a) Via Baire (Book I, 1.10 (I-E4) and 1.15 (I-E5)).
  - (b) Elementary, by Sokal's lemma, $\sup_{\|x-x_0\|<r}\|Tx\|\ge r\|T\|$, and a **gliding hump** sequence.
  - (c) Compare: how each uses completeness; Baire was not needed. What does (b) give that (a) does not?
- **13.2 [Application: a continuous function with divergent Fourier series] ★★**
  - (a) The Lebesgue constants $\|D_n\|_{L^1}\sim\frac4{\pi^2}\log n$.
  - (b) By 13.1, some $f\in C(\mathbb T)$ has $S_nf(0)$ unbounded.
  - (c) Indeed this holds for a residual set of $f$ (Book I, 1.10).
- **Bridge (before 13.3):** almost-open plus complete implies open. Successive approximation with an **ε 2⁻ⁿ** budget.
- **13.3 [Core: the open mapping theorem] ★★★** **[III-E3]** A bounded surjection between Banach spaces is open. Use Baire for the almost-open step, and the bridge for the rest.
- **13.4 [Core: inverse mapping and closed graph] ★★** **[III-E3]**
  - (a) The bounded inverse theorem.
  - (b) Comparable complete norms are equivalent.
  - (c) The closed graph theorem.
  - (d) Each fails without completeness: give an example.
- **13.5 [Application: what Baire forbids in Banach spaces] ★★**
  - (a) An infinite-dimensional Banach space has no countable Hamel basis.
  - (b) A closed subspace with a closed complement gives a bounded projection.
  - (c) $c_0$ is not complemented in $\ell^\infty$ *(Challenge ★★★; guided by Whitley's argument)*.
- **13.6 [Transfer: Banach–Steinhaus and equicontinuity] ★★**
  - (a) A pointwise limit of bounded operators on a Banach space is bounded.
  - (b) For linear maps, uniformly bounded is the same as equicontinuous.
  - (c) Compare with Ascoli (Book I, 2.2): equicontinuity is a conclusion here and a hypothesis there.
- **13.7 [Exit: closed but unbounded operators] ★★**
  - (a) $d/dx$ with domain $C^1[0,1]\subseteq C[0,1]$ is closed but unbounded. Which hypothesis of 13.4(c) fails?
  - (b) Forward to 17.10 and Book IV, 25.5.

#### Chapter 14. The Hahn–Banach theorems

**Core proof path:** 14.1 → 14.2 → 14.3 → 14.4. **Two proofs:** 14.5.

- **Prerequisite problem: Zorn's lemma in linear algebra (★).** Recall Topology I, T1 (every vector space has a basis). Then show that a maximal linearly independent subset of a subspace extends to one of the whole space. This is the model for 14.1.
- **14.1 [Core: the analytic Hahn–Banach theorem] ★★★** **[III-E4]**
  - Bridge: extending a functional by one dimension, under a sublinear bound.
  - (a) Extension to the whole space by **maximality** (Zorn); flag the use of choice.
  - (b) The complex version (Bohnenblust–Sobczyk).
- **14.2 [Core: consequences for normed spaces] ★★** **[III-E4]**
  - (a) Norming functionals, and $\|x\|=\sup_{\|x^*\|\le1}|x^*(x)|$.
  - (b) $X^*$ separates points.
  - (c) The canonical embedding $X\to X^{**}$ is isometric.
  - (d) The duals of subspaces and quotients.
- **14.3 [Core: the geometric Hahn–Banach theorem] ★★★** **[III-E4]**
  - (a) The Minkowski functional of an open convex set.
  - (b) Separation of an open convex set from a disjoint convex set.
  - (c) Strict separation of a closed convex set from a disjoint compact convex set.
- **14.4 [Application: closures and annihilators] ★★**
  - (a) The closure of a subspace is the intersection of the kernels of the functionals that vanish on it.
  - (b) The density test by **testing**: a subspace is dense iff only $0$ annihilates it. Use it to reprove the density of trigonometric polynomials in $C(\mathbb T)$ via 16.7 (forward).
- **14.5 [Two proofs: Banach limits] ★★** **[III-E5]** There is a shift-invariant positive functional on $\ell^\infty$ extending $\lim$.
  - (a) Hahn–Banach, with $p(x)=\limsup\frac1n\sum_{k<n}x_k$.
  - (b) Ultralimits of Cesàro means, via $C(\beta\mathbb N)\cong\ell^\infty$ (Topology I, 15.4 (E14)) or via ultrafilters (Topology I, 8.8).
  - (c) Compare: neither is constructive. Which uses less than full choice, and what does each make visible?
- **14.6 [Transfer: how much choice Hahn–Banach needs] ★★**
  - (a) For separable $X$, prove the analytic theorem by induction on a dense sequence, without Zorn.
  - (b) *(Discussion.)* Hahn–Banach follows from the ultrafilter lemma (**Theorem (cited)**, Łoś–Ryll-Nardzewski), and is strictly weaker than choice.
- **14.7 [Application: duals of sequence spaces] ★★**
  - (a) $c_0^*\cong\ell^1$ and $(\ell^1)^*\cong\ell^\infty$.
  - (b) $(\ell^\infty)^*\ne\ell^1$, by Banach limits.
  - (c) $\ell^p$ is reflexive for $1<p<\infty$.
- **14.8 [Exit: the weak topology] ★★**
  - (a) Define the weak topology as an initial topology (Topology I, 2.1 and 6.7 (E12)).
  - (b) Is the unit ball weakly compact? For $\ell^2$, compare 15.8; Chapter 16 answers in general.

#### Chapter 15. Hilbert spaces

**Core proof path:** 15.2 → 15.3 → 15.4 → 15.5. **Two proofs:** 15.6.

- **15.1 [Core: inner products] ★**
  - (a) Cauchy–Schwarz and polarization.
  - (b) The parallelogram law characterizes inner-product norms (Jordan–von Neumann; guided, ★★ part).
  - (c) $\ell^p$ and $C[0,1]$ fail it.
- **15.2 [Core: projection onto closed convex sets] ★★** **[III-E6]**
  - (a) A nearest point exists and is unique (parallelogram law plus completeness).
  - (b) Orthogonal complements: $H=M\oplus M^\perp$.
  - (c) Where it breaks: non-uniqueness in $\ell^\infty$, and non-existence for a closed subspace of $c_0$.
- **15.3 [Core: the Riesz representation theorem for Hilbert spaces] ★** **[III-E6]**
  - (a) $H^*\cong H$, conjugate-linearly.
  - (b) Adjoints.
  - (c) Hellinger–Toeplitz: an everywhere-defined symmetric operator is bounded (13.4).
- **15.4 [Core: orthonormal bases] ★★** **[III-E6]**
  - (a) Bessel's inequality; Gram–Schmidt.
  - (b) Existence of orthonormal bases by **maximality**.
  - (c) Parseval; $H$ is separable iff it has a countable orthonormal basis.
  - (d) Every separable infinite-dimensional Hilbert space is isometric to $\ell^2$.
- **15.5 [Core: Fourier series in $L^2$] ★★** **[III-E7]**
  - (a) $\{e^{int}\}$ is an orthonormal basis of $L^2(\mathbb T)$, by Book I, 2.14(a) (I-E12) and 5.4 (I-E21).
  - (b) Parseval; Riesz–Fischer reread.
  - (c) $\sum1/n^2=\pi^2/6$ from Parseval, compared with Book II, 10.4.
- **15.6 [Two proofs: the Radon–Nikodym theorem] ★★★** **[III-E8]** For σ-finite $\mu$ and $\nu\ll\mu$ finite, there is $f\in L^1(\mu)$ with $\nu=f\mu$.
  - (a) Von Neumann: apply 15.3 on $L^2(\mu+\nu)$.
  - (b) Via the Hahn decomposition (Book I, 6.11 (I-E26)): maximize $\int g\,d\mu$ over $\{g\ge0:\int_Eg\,d\mu\le\nu(E)\ \forall E\}$.
  - (c) Compare: what each uses; which gives the Lebesgue decomposition at the same time. Settle Book I, 6.13(c).
- **15.7 [Application: conditional expectation] ★★** Orthogonal projection $L^2(\mathcal F)\to L^2(\mathcal G)$ for a sub-σ-algebra $\mathcal G$. Extend it to $L^1$ by 15.6, and compute it for the dyadic σ-algebras (compare Book I, 6.3).
- **15.8 [Transfer: weak convergence in Hilbert space] ★★**
  - (a) An orthonormal sequence converges weakly to $0$.
  - (b) Every bounded sequence has a weakly convergent subsequence, by the diagonal argument on a countable dense set (Book I, T2 (I-E6)).
  - (c) Weak convergence plus convergence of norms gives norm convergence.
  - (d) The unit sphere is weakly dense in the ball.
- **15.9 [Exit: Hilbert–Schmidt integral operators] ★★**
  - (a) $Tf(x)=\int k(x,y)f(y)\,dy$ with $k\in L^2$ satisfies $\|T\|\le\|k\|_{L^2}$.
  - (b) Forward to 17.2(b): such $T$ is a limit of finite-rank operators.

### Part F. Duality, operators, and Fourier analysis

#### Chapter 16. Weak topologies and duality

**Core proof path:** 16.1 → 16.2 → 16.3 → 16.6 → 16.7. **Two proofs:** 16.4.

- **16.1 [Core: locally convex spaces] ★★**
  - (a) Topologies from families of seminorms; Hausdorff iff the seminorms separate points; metrizable with countably many.
  - (b) Examples: $H(\Omega)$, $C^\infty(\Omega)$, $C(\mathbb R)$ with compact convergence. Fréchet spaces.
- **16.2 [Core: weak and weak-* topologies] ★★**
  - (a) Both are initial topologies (Topology I, 2.1 and 6.7 (E12)).
  - (b) The weak-* continuous functionals on $X^*$ are the evaluations.
  - (c) In infinite dimensions the weak topology is not metrizable: no countable neighborhood base at $0$ (Topology I, 4.5).
- **Bridge (before 16.3):** $X^*$ ball as a closed subset of $\prod_{x\in X}\overline D(0,\|x\|)$.
- **16.3 [Core: the Banach–Alaoglu theorem] ★★★** **[III-E9]** The closed unit ball of $X^*$ is weak-* compact: Tychonoff (Topology I, 9.3 (E11)) and closedness in the product.
- **16.4 [Two proofs: sequential Banach–Alaoglu for separable spaces] ★★**
  - (a) The diagonal argument (Book I, T2 (I-E6)).
  - (b) The ball is metrizable (Topology I, 12.3(a) (E6), or an explicit metric) and compact (16.3).
  - (c) Compare: which proof needs Tychonoff and which needs separability; why (a) fails for $\ell^\infty$.
- **16.5 [Core: reflexivity and weak compactness] ★★**
  - (a) In a reflexive space, bounded sequences have weakly convergent subsequences (reduce to the separable case).
  - (b) Hilbert spaces and $L^p$ ($1<p<\infty$, after 16.6) are reflexive.
  - (c) Mazur: closed convex sets are weakly closed (14.3).
  - (d) Goldstine's theorem *(★★★ part)*.
- **16.6 [Core: the duals of $L^p$] ★★★**
  - (a) $(L^p)^*\cong L^q$ for $1\le p<\infty$ and σ-finite measures, via 15.6. Settle Book I, 5.12.
  - (b) $(L^\infty)^*$ is larger than $L^1$ (14.5).
- **Prerequisite problem: Radon measures (★★).** Regular Borel measures on an LCH space; finite on compacts; outer regular, and inner regular on open sets. Show that Lebesgue measure is one (Book I, 3.8 (I-E13)).
- **16.7 [Core: the Riesz–Markov theorem] ★★★** **[III-E10]**
  - (a) A positive linear functional on $C_c(X)$, for $X$ LCH, is integration against a unique Radon measure. Build the measure by Carathéodory (Book I, 3.6 (I-E13)), with Urysohn (Topology I, 13.3 (E3)) and partitions of unity (Topology I, 13.4 (E5)).
  - (b) $C(K)^*$ is the space of signed (or complex) regular measures, with the total variation norm (Book I, 6.12 (I-E26)).
- **16.8 [Application: weak-* compactness at work] ★★**
  - (a) The probability measures on a compact metric space form a weak-* compact, metrizable set (16.3, 16.4, Topology I, 12.3).
  - (b) Krylov–Bogolyubov: every continuous $T:K\to K$ has an invariant probability measure. Average the push-forwards of a point mass, and take a limit point.
- **16.9 [Extension: the Krein–Milman theorem] ★★★**
  - (a) Extreme points; Krein–Milman, by **maximality** and 14.3.
  - (b) The extreme points of the probability measures on $K$ are the point masses.
  - (c) Ergodic invariant measures exist (16.8).
- **16.10 [Exit: from functionals to operators] ★** The adjoint $T^*:Y^*\to X^*$, with $\|T^*\|=\|T\|$. Forward to 17.3.

#### Chapter 17. Compact operators and spectral theory

**Core proof path:** 17.1 → 17.3 → 17.4 → 17.5 → 17.6 → 17.7. **Two proofs:** 17.2.

- **17.1 [Core: compact operators] ★★** **[III-E11]**
  - (a) Definitions; compact operators form a closed two-sided ideal in $B(X)$.
  - (b) Norm limits of finite-rank operators are compact.
  - (c) The shift and the identity on an infinite-dimensional space are not compact (12.4).
- **17.2 [Two proofs: integral operators are compact] ★★**
  - (a) Continuous kernel on $C[0,1]$, by Ascoli (Book I, 2.4 and 2.6 (I-E7, I-E9)).
  - (b) $L^2$ kernel on $L^2$, by finite-rank approximation through an orthonormal expansion of the kernel (15.4, 15.9).
  - (c) Compare: which works on which space; where compactness comes from in each.
- **17.3 [Core: Schauder's theorem] ★★** $T$ is compact iff $T^*$ is. Prove it with Ascoli on the dual ball, viewed as functions on $\overline{T(B_X)}$.
- **17.4 [Core: the spectrum is compact and nonempty] ★★★** **[III-E11]**
  - (a) The resolvent set is open (12.6), and $\lambda\mapsto R_\lambda$ is holomorphic in the weak sense.
  - (b) $\sigma(T)$ is compact, and $r(T)\le\|T\|$.
  - (c) $\sigma(T)\ne\varnothing$ on a complex Banach space: if not, $\lambda\mapsto x^*(R_\lambda x)$ is entire and tends to $0$, so it is $0$ by Liouville (Book II, 7.7 (II-E2)), and then Hahn–Banach (14.2) gives $R_\lambda=0$.
  - (d) Name the meeting of complex analysis, linearity and completeness.
- **Bridge (before 17.5):** Riesz's lemma (12.4) shows that a compact operator cannot have an infinite-dimensional eigenspace for $\lambda\ne0$.
- **17.5 [Core: the Riesz–Schauder theory] ★★★** For compact $T$ and $\lambda\ne0$: $\lambda-T$ has finite-dimensional kernel and closed range. The nonzero spectrum consists of eigenvalues of finite multiplicity, which accumulate only at $0$.
- **17.6 [Core: the Fredholm alternative] ★★** For compact $T$, $I-T$ is injective iff it is surjective. Apply it to integral equations, and contrast with Book I, 1.7.
- **17.7 [Core: the spectral theorem for compact self-adjoint operators] ★★★** **[III-E12]**
  - (a) $\|T\|=\sup_{\|x\|=1}|\langle Tx,x\rangle|$.
  - (b) The supremum is attained, by weak compactness (15.8) and compactness of $T$.
  - (c) Induction on orthogonal complements gives an orthonormal eigenbasis of $\overline{\operatorname{ran}T}$.
  - (d) The min-max characterization of eigenvalues.
- **17.8 [Application: Sturm–Liouville problems] ★★★**
  - (a) $-u''+qu=\lambda u$ on $[0,1]$ with Dirichlet conditions and $q\ge0$ continuous: Green's function, and a compact self-adjoint integral inverse (17.2).
  - (b) The eigenfunctions form an orthonormal basis.
  - (c) For $q=0$, recover the sine series (15.5).
- **17.9 [Transfer: where finite-dimensional intuition breaks] ★★**
  - (a) The unilateral shift on $\ell^2$: its spectrum is the closed disc, it has no eigenvalues, and every point of the open disc is an eigenvalue of its adjoint.
  - (b) The Volterra operator is compact, with spectrum $\{0\}$ and no eigenvalues (compare Book I, 1.7).
- **17.10 [Exit: unbounded self-adjoint operators] ★★**
  - (a) $-d^2/dx^2$ with Dirichlet conditions as the inverse of a compact operator (17.8).
  - (b) Its spectral decomposition. Book IV, Chapter 25 proves the spectral theorem for bounded self-adjoint operators.

#### Chapter 18. Fourier analysis

**Core proof path:** 18.1 → 18.2 → 18.3 → 18.5 → 18.6 → 18.7. **Two proofs:** 18.7.

- **18.1 [Core: Fourier coefficients and Riemann–Lebesgue] ★★** **[III-E13]**
  - (a) For $f\in L^1(\mathbb T)$, $\hat f(n)\to0$: check it on step functions, then use **density plus estimate**.
  - (b) A second proof by continuity of translation (Book I, 5.5).
  - (c) Uniqueness is not yet available; 18.3(c) gives it.
- **18.2 [Core: the Dirichlet and Fejér kernels] ★★**
  - (a) Closed forms for $D_n$ and $F_n$.
  - (b) $F_n$ is an **approximate identity**; $D_n$ is not ($\|D_n\|_1\to\infty$; compare 13.2).
- **18.3 [Core: Fejér's theorem] ★★** **[III-E13]**
  - (a) $\sigma_nf\to f$ uniformly for $f\in C(\mathbb T)$, and in $L^p$ for $1\le p<\infty$.
  - (b) A third proof of Weierstrass approximation; settle Book I, 2.13(c).
  - (c) If $\hat f=0$ then $f=0$.
- **18.4 [Core: pointwise convergence criteria] ★★**
  - (a) The Riemann localization principle.
  - (b) Dini's test; Hölder functions.
  - (c) Jordan's test for BV functions (Book I, 6.6).
  - (d) *(Discussion.)* Carleson's theorem and Kolmogorov's divergent $L^1$ Fourier series (**Theorem (cited)**, mentioned only).
- **18.5 [Core: the Fourier transform on $L^1(\mathbb R)$] ★★** **[III-E14]**
  - (a) Linearity, Riemann–Lebesgue, and the convolution theorem (Book I, 4.15 (I-E19)).
  - (b) The behavior under translation, modulation and dilation.
  - (c) The Gaussian $e^{-\pi x^2}$ is its own transform: differentiate under the integral (Book I, 4.6) and solve an ODE, or complete the square with Book II, 7.5.
- **18.6 [Core: inversion and Plancherel] ★★★** **[III-E14]**
  - (a) The inversion formula, via the Gaussian approximate identity.
  - (b) Plancherel on $L^1\cap L^2$, extended to a unitary operator on $L^2$ by 12.5(c) (**density plus estimate**).
- **18.7 [Two proofs: Poisson summation] ★★★** **[III-E15]** For $f$ with $|f(x)|,|\hat f(x)|\le C(1+|x|)^{-1-\delta}$ and $f$ continuous: $\sum_nf(n)=\sum_n\hat f(n)$.
  - (a) Periodize $f$, and expand in a Fourier series with summable coefficients (18.3).
  - (b) For $f$ extending holomorphically to a strip with decay, integrate $f(z)\pi\cot\pi z$ around rectangles (Book II, 10.3 (II-E11) and 8.6 (II-E7)).
  - (c) Compare: hypotheses, and which proof generalizes to lattices in $\mathbb R^n$. Forward to Book IV, 19.2 (the theta transformation).
- **18.8 [Application: the heat equation] ★★**
  - (a) On $\mathbb R$: the solution by convolution with the Gaussian kernel, and uniqueness among bounded solutions.
  - (b) On the circle: the heat kernel as a periodized Gaussian and as a Fourier series. The two agree by 18.7.
- **18.9 [Transfer: Weyl equidistribution] ★★** For irrational $\alpha$, $\{n\alpha\}$ is equidistributed in $[0,1)$: check Weyl's criterion on trigonometric polynomials, then use density (**testing**). Where the argument breaks for rational $\alpha$.
- **18.10 [Transfer: Fourier analysis on finite abelian groups] ★★** **[III-E16]**
  - (a) Characters and orthogonality.
  - (b) The discrete Fourier transform and Plancherel.
  - (c) Inversion. Cross-reference CT 12.19–12.21 (Pontryagin duality for finite groups).
  - (d) Forward to Book IV, 21.1 (Dirichlet characters).
- **18.11 [Exit: the uncertainty principle] ★★**
  - (a) Heisenberg's inequality $\|xf\|_2\,\|\xi\hat f\|_2\ge\frac1{4\pi}\|f\|_2^2$, with equality for Gaussians.
  - (b) Where the four ideas each entered Chapter 18. Book IV uses all of them.

## 6. Cited theorems (target list; keep it short)

| Theorem | Used in | Reference |
|---|---|---|
| Hahn–Banach follows from the ultrafilter lemma (Łoś–Ryll-Nardzewski), and is weaker than choice | 14.6(b), discussion | Jech, *The Axiom of Choice*, Ch. 2 |
| Carleson's theorem; Kolmogorov's divergent $L^1$ Fourier series (mentioned only) | 18.4(d) | Katznelson, Ch. II |
| James's theorem (mentioned only, in Further reading) | none | Megginson, *An Introduction to Banach Space Theory* |

Before publishing, check the section numbers in these references against the actual books and correct them if needed.

## 7. Imported results

**From Book I** (provisional until `analysis/book-1-metric-measure/Analysis-I-Exports-v1.md` is published; read it when it exists):

| Import | Statement (short) | Book I (provisional) | Used in |
|---|---|---|---|
| I-E1 | Completion of a metric space | 1.2 | 12.5(b) |
| I-E4, I-E5 | Baire; Osgood | 1.10, 1.15 | 13.1(a), 13.2, 13.3 |
| I-E6 | Diagonal argument | T2 | 15.8, 16.4 |
| I-E7, I-E9 | Metric Ascoli; compact integral operators | 2.2–2.4, 2.6 | 17.2, 17.3 |
| I-E11, I-E12 | Stone–Weierstrass; trigonometric density; separability of $C(K)$ | 2.12–2.14 | 12.7, 15.5, 18.3 |
| I-E13 | Carathéodory; Lebesgue measure and regularity | 3.6–3.9 | 16.7 |
| I-E14, I-E17 | Convergence theorems; Fubini–Tonelli | 4.3–4.5, 4.12 | throughout |
| I-E15 | Differentiation under the integral | 4.6 | 18.5 |
| I-E18, I-E19 | Gaussian integral; convolution | 4.14, 4.15 | 18.5–18.8 |
| I-E20–I-E23 | Hölder, Riesz–Fischer, density, approximate identities, functionals | 5.1–5.6, 5.12 | T1, T2, 15.5, 16.6, 18.1–18.3 |
| I-E24–I-E26 | Lebesgue differentiation; FTC; Hahn and Jordan decompositions | 6.3, 6.9, 6.11–6.13 | 15.6, 15.7, 16.7, 18.4 |

**From Book II** (provisional until `analysis/book-2-complex/Analysis-II-Exports-v1.md` is published):

| Import | Statement (short) | Book II (provisional) | Used in |
|---|---|---|---|
| II-E2 | Liouville | 7.7(c) | 17.4 |
| II-E7 | Residue theorem | 8.6 | 18.7(b) |
| II-E9 | $H(\Omega)$ and Montel | 9.1, 9.3, 9.10 | 12.8, 16.1 |
| II-E11 | Cotangent expansion; $\zeta(2k)$ | 10.3, 10.4 | 15.5(c), 18.7(b) |
| II-E19 | Poisson kernel | 11.3 | 18.2 (comparison) |

**From Topology I** (provisional until `topology-1-general/Topology-I-Exports-v1.md` is published):

| Import | Statement (short) | Topology I (provisional) | Used in |
|---|---|---|---|
| Topology I, E3 | Urysohn, LCH form | 13.1(c), 13.3 | 16.7 |
| Topology I, E5 | Partitions of unity on compact sets, LCH | 13.4 | 16.7 |
| Topology I, E6 | Urysohn metrization; compact Hausdorff metrizable iff second countable | 12.2, 12.3(a) | 16.4, 16.8 |
| Topology I, E7 | One-point compactification; open subsets of LCH spaces | 13.2(a), 13.1(b) | 16.7 |
| Topology I, E11 | Tychonoff | 9.3 | 16.3 |
| Topology I, E12 | Initial topologies; nets and filters in them | 2.1, 6.7 | 14.8, 16.2 |
| Topology I, E14 | Stone–Čech; $C(\beta\mathbb N)\cong\ell^\infty$ | 15.2, 15.4 | 14.5(b) |
| (Zorn, ultralimits) | Topology I, T1 and 8.8 (not exports; background) | T1, 8.8 | 14.1 prerequisite, 14.5(b) |
| (first countability) | Topology I, 4.5 | 4.5 | 16.2(c) |

## 8. Exports to Book IV (provisional problem numbers)

**Session AIII-5** (the Part E editor) publishes the first version of `Analysis-III-Exports-v1.md` with III-E1 to III-E8. **Session AIII-9** (the Part F editor) extends it with III-E9 to III-E16. The format is as in the Book I outline, section 8.

| Export | Provisional location | Consumed by |
|---|---|---|
| III-E1 Bounded operators; BLT extension; Neumann series | 12.2, 12.5, 12.6 | IV.24, IV.25 |
| III-E2 Uniform boundedness principle | 13.1 | IV.24 |
| III-E3 Open mapping; closed graph | 13.3, 13.4 | IV.25 |
| III-E4 Hahn–Banach, analytic and geometric | 14.1–14.3 | IV.23, IV.24 |
| III-E5 Banach limits | 14.5 | IV.23 |
| III-E6 Projections; Riesz representation; orthonormal bases | 15.2–15.4 | IV.25, IV.26 |
| III-E7 $L^2$ Fourier series; Parseval | 15.5 | IV.24, IV.26 |
| III-E8 Radon–Nikodym | 15.6 | IV.25 (optional) |
| III-E9 Banach–Alaoglu | 16.3 | IV.24 |
| III-E10 Riesz–Markov | 16.7 | IV.25 |
| III-E11 Compact operators; spectrum compact and nonempty | 17.1, 17.4 | IV.24, IV.25 |
| III-E12 Spectral theorem, compact self-adjoint | 17.7 | IV.25 |
| III-E13 Riemann–Lebesgue; Fejér | 18.1–18.3 | IV.20, IV.24 |
| III-E14 Fourier transform; inversion; Plancherel | 18.5, 18.6 | IV.20, IV.26 |
| III-E15 Poisson summation | 18.7 | IV.19, IV.22 |
| III-E16 Fourier analysis on finite abelian groups | 18.10 | IV.21 |

## 9. Drafting procedure

Follow section 9 of the Book I outline, with these differences:
- **One chapter per session, in order:** Chapters 12 through 18. The toolkit is drafted with Chapter 12.
- **Editor passes:** after Part E (12–15) and after Part F (16–18).
- **The ledger** is `Analysis-Through-Problems-III-Ledger-v1.md`.
- **Start condition:** Book III starts after Book I is fully edited (AI-8) and Book II, Part C is edited (AII-3). Chapter 18.7(b) uses Book II, Part D numbers (10.3), which stay provisional until AII-7.

## 10. Solutions

As in the Book I outline, section 10. Batches: S1 (toolkit, Chapters 12–13), S2 (Chapters 14–15), S3 (Chapters 16–18).

## 11. Decisions (settled with the author)

1. **Uniform boundedness is proved both with and without Baire** (13.1), because the author's notes asked exactly where completeness enters.
2. **Banach limits are proved both by Hahn–Banach and by ultrafilters** (14.5), linking to *Nets and Filters* (Topology I, Part II).
3. **Radon–Nikodym lives here** (15.6), proved two ways, and settles the promise of Book I, 6.13.
4. **Fourier analysis closes the book** (Chapter 18), so that Book IV can use Poisson summation, Plancherel and Fejér.
