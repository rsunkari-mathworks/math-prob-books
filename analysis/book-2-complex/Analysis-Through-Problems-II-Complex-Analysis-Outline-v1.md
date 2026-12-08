# *Analysis Through Problems II: Complex Analysis*: outline and drafting brief (v1)

*For the agents drafting Book II of the analysis series. This file fixes the scope, every chapter and problem, the imported results, the exports promised to Books III–IV, and the book-specific drafting notes. The series conventions, labels, pattern names and **standing instructions** are in the Book I outline,* `analysis/book-1-metric-measure/Analysis-Through-Problems-I-Metric-Spaces-and-Measure-Outline-v3.md`*, sections 2, 3 and 9; they apply here unchanged. Format follows the* Category Theory Through Problems *Style Guide (v3), sections 3–10. Agent prompts are in* `analysis/Analysis-Agent-Prompts-v1.md`.

---

## 1. What the book is

**Title:** *Analysis Through Problems II: Complex Analysis*. **Subtitle:** *A problem book for advanced undergraduates and beginning graduate students*. **Edition:** first edition (v1).

**Role in the series.** Book II covers Chapters 7–11 of the series. It is the canonical home of complex analysis for the analysis books and the geometry book. It takes over Parts 0–2 of the author's *Road to Modular Forms* problem list (`analysis/sources/Road-to-Modular-Forms.pdf`, problems R1–R48), so that list becomes a route through this book (section 7). The road continues in Book IV, Chapters 19–22.

**Thesis.** Complex analysis is where the four ideas of the series are most tightly bound together:
- **Connectedness** makes a holomorphic function determined by its germ (the identity theorem, the open-closed pattern).
- **Compactness** makes bounded families normal (Montel = Ascoli + the Cauchy estimates).
- **Completeness** makes limits of holomorphic functions holomorphic (Weierstrass).
- **Linearity** is built into the Cauchy integral, which reconstructs a function from its boundary values.

Every chapter asks which of the four a theorem used. The topology of the plane (winding numbers, logarithms, simple connectivity) is imported from Topology II and compared with its analytic counterpart in Two proofs problems.

**Signature device: Two proofs**, as in the series: (a) concrete or classical, (b) structural or from another subject, (c) Compare. Several pairs are deliberately topology against analysis, for example the winding number and logarithms. Be honest when the topological proof is longer.

**Reader and background.** As in Book I, section 1, plus Book I, Part A. Chapter 10 also uses five results from Book I, Part B (the convergence theorems, differentiation under the integral, Fubini, the Gaussian integral). A reader without Part B may take them as imported (section 7) or replace them with Riemann integrals over compact intervals, as noted in each problem. Everything else is built as problems.

**Size target.** 62 numbered problems (Chapters 7–11: 13, 13, 10, 15, 11), 3 planned prerequisite problems, 7 Two proofs problems, 5 exit problems. About 1,300–1,600 lines of markdown.

## 2. Conventions

These are the series conventions (Book I outline, section 2), plus:
- **Paths and integrals.** Paths are piecewise $C^1$ maps $[a,b]\to\mathbb C$. $\int_\gamma f\,dz=\int_a^bf(\gamma(t))\gamma'(t)\,dt$, and $L(\gamma)$ is the length.
- **Cycles and winding numbers.** A cycle is a formal integer combination of closed paths. $n(\gamma,a)=\frac1{2\pi i}\int_\gamma\frac{dz}{z-a}$ is the analytic winding number; Topology II, 3.8 (E19) gives the topological one.
- **Spaces of holomorphic functions.** $H(\Omega)$ is the holomorphic functions on an open $\Omega\subseteq\mathbb C$, with the topology of compact convergence. A **region** is a nonempty connected open set.
- **The principal branch** $\operatorname{Log}$ is defined on $\mathbb C\setminus(-\infty,0]$. Logarithms on other sets are always "a branch of", never "the".
- **The Riemann sphere** $\widehat{\mathbb C}=\mathbb C\cup\{\infty\}$ is the one-point compactification (Topology I, E7).

## 3. Labels, numbering, anchors

As in the Book I outline, section 3: the series labels including **Exit**; anchors `problem-C-N`, `prep-<slug>`, `toolkit-t1` (and so on), `chapter-C`, and `section-7a`, …. Every problem has a star rating. Book II has its own opening toolkit (T1–T2, below).

## 4. Structure

**Front matter:**
- **Introduction:** goal; role in the series; Two proofs with a miniature example (the fundamental theorem of algebra, 7.9); labels; difficulty; roadmap; running examples; strand table; prerequisite index.
- **A mapping table from the *Road to Modular Forms* list** (section 7) to this book and Book IV.
- **Imported results:** from Book I and from Topology I and II, with exact statements and confirmed numbers.
- **How to use this book.**
- **Reading routes:**
  - the full course;
  - the "road to modular forms" route (Chapter 7, then 8.1–8.11 and 8.13, Chapter 10, then Book IV, Chapters 19–22);
  - the route to Book III (7.6, 7.7, 9.1–9.3, 11.3–11.4);
  - a route for readers without Topology II (who take its results as imported).
- **Contents.**

**Back matter:** Cited theorems, Pattern atlas, Notation index, Exports (pointing to `Analysis-II-Exports-v1.md`), Further reading:
- Ahlfors;
- Remmert, *Theory of Complex Functions* and *Classical Topics in Complex Function Theory*;
- Stein and Shakarchi, *Complex Analysis*;
- Conway;
- Whittaker and Watson;
- Apostol, *Modular Functions and Dirichlet Series*.

**Running examples** (traced in the introduction):
1. **$1/z$ on $\mathbb C\setminus\{0\}$:** no primitive (7.2); winding number (8.1); no logarithm (8.4); the residue $1$ (8.6).
2. **The exponential and the logarithm:** a covering map (Topology II, 3.1), logarithms along paths (8.4), the Riemann mapping square-root trick (9.5).
3. **$\pi\cot\pi z$:** partial fractions (10.3), $\zeta(2k)$ (10.4), Eisenstein series (10.5), the sine product (10.8), $\Gamma$ reflection (10.11), Book IV, 19.2(b).
4. **The upper half-plane:** $\operatorname{Aut}(\mathbb H)=PSL_2(\mathbb R)$ (8.11), the modular group (8.13), the hyperbolic metric (9.9), Eisenstein series (10.5), $\eta$ (10.14).

**Parts:**
- **Part C. The Cauchy theory:** the toolkit and Chapters 7–8.
- **Part D. Families, products, and harmonic functions:** Chapters 9–11.

## 5. Chapter-by-chapter outline

Notation: **[II-E*n*]** marks an export (section 8). Imports are cited as in section 7. *(R*n*)* names the problem of the *Road to Modular Forms* list that a problem takes over.

### Opening toolkit. Two arguments from Book I, made complex

- **T1 [Uniform limits and the ε/3 argument, recalled] ★** Recall Book I, T1 and 1.8 (I-E3): $C(K,\mathbb C)$ is complete. Under uniform limits, continuity survives and differentiability, in general, does not (Book I, 1.12). Ask which survives for holomorphic functions; 7.11 answers.
- **T2 [The open-closed argument] ★** In a connected space, a nonempty subset that is open and closed is everything (Topology I, 3.1). Use it to show that a locally constant function on a connected space is constant. Name the pattern **open-closed**; it returns in 7.8, 8.1, 8.4 and 9.7.

### Part C. The Cauchy theory

#### Chapter 7. The Cauchy chain

**Core proof path:** 7.3 → 7.5 → 7.6 → 7.7 → 7.8 → 7.11. **Two proofs:** 7.9. Every link is proved without assuming $f'$ continuous.

- **Prerequisite problem: contour integrals (★).**
  - (a) Piecewise $C^1$ paths, reparametrization, and reversal.
  - (b) The ML estimate $|\int_\gamma f|\le L(\gamma)\sup_\gamma|f|$.
  - (c) The fundamental theorem of calculus for contour integrals.
  - (d) Uniform limits pass through the integral.
- **7.1 [Core: the Cauchy–Riemann equations] ★** *(R1)*
  - (a) $f=u+iv$ is complex differentiable at a point iff $u,v$ are real differentiable there and satisfy the Cauchy–Riemann equations.
  - (b) The derivative is a rotation-dilation, so holomorphic maps are conformal where $f'\ne0$.
  - (c) $\bar z$ is nowhere complex differentiable, and $|z|^2$ only at $0$.
  - (d) A holomorphic function with real values on a region is constant.
- **7.2 [Core: primitives and closed paths] ★** *(R2)*
  - (a) If $f$ has a primitive, its integral over every closed path is $0$.
  - (b) $z^n$ has a primitive on $\mathbb C\setminus\{0\}$ for $n\ne-1$; $1/z$ does not (compute $\int_{|z|=1}dz/z$).
- **Bridge (before 7.3):** subdivide a triangle into four, and track how diameter and perimeter halve.
- **7.3 [Core: Goursat's theorem] ★★★** *(R3)* If $f$ is holomorphic on an open set containing a closed triangle $T$, then $\int_{\partial T}f=0$.
  - (a) Choose the worst subtriangle, and iterate (**nested sets**).
  - (b) Use differentiability only at the limit point.
  - (c) Locate exactly where continuity of $f'$ would have been used in the Green's theorem proof, and why it is not needed here.
- **7.4 [Core: Goursat with an exceptional point] ★★** *(R4)*
  - (a) Goursat for rectangles.
  - (b) The conclusion still holds if $f$ is continuous on the triangle and holomorphic except at one point.
- **7.5 [Core: primitives on convex sets; Cauchy's theorem for a disc] ★★** *(R5)*
  - (a) A holomorphic function on an open disc, or on a convex open set, has a primitive there: integrate along segments from the center, and use 7.3.
  - (b) Cauchy's theorem for such sets.
  - (c) The same for functions holomorphic except at one point, where they are continuous (7.4).
- **Bridge (before 7.6):** the keyhole contour *(R6)*, and the alternative through the difference quotient $g(z)=\frac{f(z)-f(a)}{z-a}$ and 7.5(c).
- **7.6 [Core: the Cauchy integral formula] ★★★** **[II-E1]** *(R6, R7)*
  - (a) $f(a)=\frac1{2\pi i}\int_{|z-z_0|=r}\frac{f(z)}{z-a}dz$ for $|a-z_0|<r$, with the closed disc inside the domain.
  - (b) The formula for $f^{(n)}$, by differentiating under the integral sign (uniform convergence of difference quotients on the circle).
  - (c) Holomorphic functions are infinitely differentiable.
- **Prerequisite problem: power series (★★).** *(R21)*
  - (a) The Cauchy–Hadamard formula.
  - (b) A power series is holomorphic inside its disc of convergence, with termwise derivative (**ε/3**).
  - (c) Uniqueness of coefficients.
- **7.7 [Core: Cauchy estimates, Taylor series and Liouville] ★★** **[II-E1, II-E2]** *(R8, R9, R10)*
  - (a) Cauchy inequalities $|f^{(n)}(z_0)|\le n!M/R^n$.
  - (b) $f$ equals its Taylor series on every disc contained in its domain, so the radius of convergence is at least the distance to the boundary.
  - (c) Liouville's theorem.
  - (d) An entire function with $|f(z)|\le C(1+|z|)^k$ is a polynomial of degree at most $k$.
- **7.8 [Core: the identity theorem] ★★** **[II-E3]** *(R11)*
  - (a) On a region, the set where all derivatives of $f$ vanish is open and closed (**open-closed**).
  - (b) If $f$ vanishes on a set with a limit point in the region, then $f\equiv0$.
  - (c) Zeros are isolated and have finite order.
  - (d) The real contrast: $e^{-1/x^2}$ is smooth and not analytic. Which hypothesis does $\mathbb R$ lack?
- **7.9 [Two proofs: the fundamental theorem of algebra] ★★** *(R10)*
  - (a) Liouville (7.7) applied to $1/p$.
  - (b) Winding numbers on large and small circles (Topology II, 3.10 (E20)).
  - (c) Compare: which proof used completeness or compactness, and which used connectedness; what each says about roots of nearby polynomials.
- **7.10 [Core: Morera's theorem and parameter integrals] ★★** **[II-E4]** *(R12)*
  - (a) Morera's theorem.
  - (b) If $\varphi(t,z)$ is continuous on $[a,b]\times\Omega$ and holomorphic in $z$, then $\int_a^b\varphi(t,z)\,dt$ is holomorphic: Morera, and Fubini for continuous functions on compact rectangles.
  - (c) The same over $(0,\infty)$ under locally uniform domination (Book I, 4.5 (I-E14)).
- **7.11 [Core: Weierstrass's convergence theorem] ★★★** **[II-E5]** *(R13)*
  - (a) If $f_n\to f$ uniformly on compact subsets of $\Omega$, with each $f_n$ holomorphic, then $f$ is holomorphic (Morera), and $f_n'\to f'$ uniformly on compacts (Cauchy formula).
  - (b) Honest transfer: the real analogue fails, since uniform limits of polynomials can be nowhere differentiable (Book I, 1.12).
  - (c) Series of holomorphic functions converging normally can be differentiated termwise.
- **7.12 [Core: the mean value property and maximum modulus] ★★** **[II-E6]** *(R17, part)*
  - (a) $f(a)$ is the average of $f$ over circles centered at $a$.
  - (b) The maximum modulus principle on regions (**open-closed**), and its form on bounded regions with continuous boundary values.
  - (c) The minimum modulus principle for nonvanishing $f$.
- **7.13 [Exit: what Cauchy's theorem on a disc cannot see] ★★**
  - (a) $\int_{|z|=1}dz/z\ne0$, although $1/z$ is holomorphic on the annulus $1/2<|z|<2$.
  - (b) What property of the disc did 7.5 use? Chapter 8 replaces it by a condition on the path (the winding number), not on the set.

#### Chapter 8. Global Cauchy theory and residues

**Core proof path:** 8.1 → 8.2 → 8.5 → 8.6 → 8.8 → 8.10. **Two proofs:** 8.1, 8.4.

- **8.1 [Two proofs: the winding number] ★★** *(Analytic against topological; with Topology II, 3.8 (E19).)*
  - (a) Analytic: $n(\gamma,a)$ is an integer, since $t\mapsto e^{-\int_{\gamma|[a,t]}dz/(z-a)}(\gamma(t)-a)$ is constant.
  - (b) Topological: the lift of $(\gamma-a)/|\gamma-a|$ (Topology II, 3.8 (E19)). Prove the two definitions agree for piecewise $C^1$ paths.
  - (c) Compare: which proof gives local constancy in $a$ (**open-closed**) and vanishing on the unbounded component more easily; which extends to merely continuous paths.
- **Bridge (before 8.2):** chains and cycles; $n(\Gamma,a)$ for a cycle; "$\Gamma$ is homologous to zero in $\Omega$" means $n(\Gamma,a)=0$ for every $a\notin\Omega$.
- **8.2 [Core: Cauchy's theorem, homology version] ★★★** **[II-E7]** If $\Gamma$ is a cycle in $\Omega$ homologous to zero, then $\int_\Gamma f=0$ and $n(\Gamma,a)f(a)=\frac1{2\pi i}\int_\Gamma\frac{f(z)}{z-a}dz$ for every $f\in H(\Omega)$. Use Dixon's proof:
  - (a) The difference quotient $g(z,w)$ is continuous.
  - (b) $h(z)=\int_\Gamma g(z,w)\,dw$ extends to an entire function.
  - (c) That entire function is bounded and tends to $0$, so it is $0$ (Liouville).
- **8.3 [Core: Cauchy's theorem, homotopy version] ★★**
  - (a) If two closed paths are homotopic through closed paths in $\Omega$, their integrals of $f\in H(\Omega)$ agree. Use a grid fine enough (Lebesgue number, Topology I, 3.6) that each small square lies in a disc where $f$ has a primitive.
  - (b) On a simply connected region (Topology II, 2.1–2.3 (E16)), every integral over a closed path is $0$.
  - (c) Homotopic to a constant implies homologous to zero, but not conversely. Give the commutator loop around two points (forward to 9.7).
- **8.4 [Two proofs: logarithms and roots on simply connected regions] ★★** Let $f\in H(\Omega)$ be nonvanishing, with $\Omega$ simply connected.
  - (a) Analytic: $\log f=\int f'/f$, adjusted by a constant.
  - (b) Topological: a continuous logarithm exists by lifting along $\exp$ (Topology II, 3.5 (E18)), and it is automatically holomorphic, since $\exp$ is a local biholomorphism.
  - (c) Compare: (b) needs only continuity, and holomorphy comes free. What does each need of $\Omega$? Also derive $n$-th roots, and the square-root map used in 9.5.
- **8.5 [Core: Laurent series and isolated singularities] ★★** *(R14)*
  - (a) The Laurent expansion on an annulus, by the Cauchy formula on two circles.
  - (b) Classification of isolated singularities. Riemann's removable singularity theorem.
  - (c) Poles, by the behavior of $|f|$.
  - (d) Casorati–Weierstrass, for essential singularities.
- **8.6 [Core: the residue theorem] ★★** **[II-E7]** *(R15)*
  - (a) For $f$ holomorphic on $\Omega$ minus a finite set $S$ and $\Gamma$ homologous to zero in $\Omega$: $\int_\Gamma f=2\pi i\sum_{s\in S}n(\Gamma,s)\operatorname{Res}_sf$.
  - (b) Residues at simple and higher poles.
- **8.7 [Application: real integrals by residues] ★★**
  - (a) $\int_{\mathbb R}\frac{dx}{1+x^4}$.
  - (b) $\int_{\mathbb R}\frac{\cos x}{1+x^2}dx$, with Jordan's lemma.
  - (c) $\int_0^\infty\frac{\sin x}xdx$ by an indented contour. Compare with Book I, 4.7(a).
  - (d) $\int_0^{2\pi}\frac{d\theta}{a+\cos\theta}$ for $a>1$.
  - (e) $\int_0^\infty\frac{x^{\alpha-1}}{1+x}dx=\frac{\pi}{\sin\pi\alpha}$ by a keyhole contour, with a branch of $\log$ (forward to 10.11).
- **8.8 [Core: the argument principle] ★★** **[II-E7]** *(R15)*
  - (a) $\frac1{2\pi i}\int_\Gamma\frac{f'}{f}=\sum n(\Gamma,a)\operatorname{ord}_a f$, counting zeros and poles with multiplicity.
  - (b) The weighted form $\frac1{2\pi i}\int_\Gamma g\frac{f'}{f}$.
- **8.9 [Core: Rouché's theorem] ★★** **[II-E7]** *(R16)*
  - (a) The symmetric form: $|f-g|<|f|+|g|$ on the contour.
  - (b) Count the zeros of $z^5+3z+1$ in $|z|<1$ and in $1<|z|<2$.
  - (c) The zeros of a polynomial depend continuously on its coefficients.
- **8.10 [Core: local behavior and the open mapping theorem] ★★** **[II-E6]** *(R17)*
  - (a) Near a zero of order $m$ of $f-f(a)$, $f$ is $m$-to-$1$.
  - (b) The holomorphic inverse function theorem.
  - (c) The open mapping theorem.
  - (d) Maximum modulus again, as a corollary.
- **8.11 [Core: the Schwarz lemma and automorphisms] ★★** **[II-E8]** *(R18)*
  - (a) The Schwarz lemma.
  - (b) $\operatorname{Aut}(\mathbb D)$ consists of the maps $e^{i\theta}\frac{z-a}{1-\bar az}$.
  - (c) The Cayley transform $\mathbb H\to\mathbb D$, and $\operatorname{Aut}(\mathbb H)=PSL_2(\mathbb R)$.
- **8.12 [Transfer: Möbius transformations and the Riemann sphere] ★★**
  - (a) $\widehat{\mathbb C}$ as a compact space (Topology I, 13.2 (E7)); meromorphic functions on it are rational.
  - (b) $\operatorname{Aut}(\widehat{\mathbb C})=PSL_2(\mathbb C)$.
  - (c) Cross-ratio; circles go to circles.
  - (d) Where the analogy with $\operatorname{Aut}(\mathbb D)$ breaks: a holomorphic map of the sphere need not be an automorphism.
- **8.13 [Exit: the modular group acts on the upper half-plane] ★★** **[II-E8]**
  - (a) $SL_2(\mathbb Z)$ acts on $\mathbb H$, and $\operatorname{Im}(g\tau)=\operatorname{Im}\tau/|c\tau+d|^2$.
  - (b) Every orbit meets $\{|\operatorname{Re}\tau|\le\tfrac12,\ |\tau|\ge1\}$; maximize $\operatorname{Im}$ over the orbit.
  - (c) Book IV, Chapter 22 proves that this is a fundamental domain, and uses it to count zeros of modular forms (the valence formula).

### Part D. Families, products, and harmonic functions

#### Chapter 9. Families of holomorphic functions and conformal maps

**Core proof path:** 9.1 → 9.2 → 9.3 → 9.5 → 9.7. **Two proofs:** 9.6.

- **9.1 [Core: the space $H(\Omega)$] ★★** **[II-E9]**
  - (a) The metric of compact convergence (Topology I, 14.1–14.2 (E9)), with the exhaustion of Topology I, 13.5(c) (E8).
  - (b) $H(\Omega)$ is closed in $C(\Omega)$ (7.11), hence complete.
  - (c) $f\mapsto f'$ is continuous on $H(\Omega)$.
- **9.2 [Core: Hurwitz's theorem] ★★**
  - (a) A compact-convergence limit of nonvanishing holomorphic functions on a region is nonvanishing or identically zero (8.8).
  - (b) A limit of injective holomorphic functions is injective or constant.
- **Bridge (before 9.3):** the Cauchy estimates (7.7) give a local Lipschitz bound, uniform over a locally bounded family.
- **9.3 [Core: Montel's theorem] ★★★** **[II-E9]**
  - (a) A locally bounded family in $H(\Omega)$ is normal: by the bridge it is equicontinuous on compact sets, and Book I, 2.5 (I-E8) applies (**exhaustion**).
  - (b) Name the compactness idea, and compare with Book I, 2.2.
- **9.4 [Transfer: where Montel fails, and Vitali's theorem] ★★**
  - (a) $\{\sin nx\}$ is bounded and smooth on $[0,\pi]$ but not normal. Which step of 9.3 has no real analogue?
  - (b) $\{z^n\}$ on $\mathbb D$, and on $|z|>1$ with values in $\widehat{\mathbb C}$.
  - (c) Vitali–Porter: a locally bounded sequence converging on a set with a limit point converges uniformly on compacts.
- **Bridge (before 9.5):** the square-root trick. If $\Omega\subsetneq\mathbb D$ is simply connected, contains $0$, and $f(\Omega)\subseteq\mathbb D$ with $f(0)=0$ is not onto, then composing with a square root (8.4) and two automorphisms (8.11) produces a map with larger $|f'(0)|$ (Schwarz).
- **9.5 [Core: the Riemann mapping theorem] ★★★** Every simply connected region $\Omega\ne\mathbb C$ is conformally equivalent to $\mathbb D$.
  - (a) The family of injective $f:\Omega\to\mathbb D$ with $f(a)=0$ is nonempty: use a square root to move off a disc.
  - (b) Maximize $|f'(a)|$: Montel (9.3) and Hurwitz (9.2) give an injective extremal map.
  - (c) The bridge shows the extremal map is onto.
- **9.6 [Two proofs: the Riemann mapping theorem] ★★★**
  - (a) The extremal argument (9.5).
  - (b) Koebe's construction: iterate square-root maps and automorphisms to push the image outward, and prove convergence.
  - (c) Compare: existence by compactness against an algorithm; where each uses the Schwarz lemma; what each needs of $\Omega$.
- **9.7 [Application: simple connectivity in the plane] ★★** For a region $\Omega\subseteq\mathbb C$, prove the following are equivalent:
  - (i) $\pi_1(\Omega)=1$;
  - (ii) every cycle in $\Omega$ is homologous to zero;
  - (iii) every $f\in H(\Omega)$ has a primitive;
  - (iv) every nonvanishing $f$ has a logarithm;
  - (v) every nonvanishing $f$ has a square root;
  - (vi) $\Omega$ is conformally equivalent to $\mathbb D$ or to $\mathbb C$.

  Which implications are topological and which analytic? The circle (i) ⇒ (ii) ⇒ … ⇒ (vi) ⇒ (i) uses 8.2–8.4 and 9.5; (vi) ⇒ (i) is the convexity of $\mathbb D$.
- **9.8 [Application: uniqueness and normalization] ★** The Riemann map is unique once $f(a)=0$ and $f'(a)>0$ are fixed; $\operatorname{Aut}(\Omega)\cong\operatorname{Aut}(\mathbb D)$.
- **9.9 [Extension: Schwarz–Pick and the hyperbolic metric] ★★**
  - (a) Pick's lemma.
  - (b) The hyperbolic metric on $\mathbb D$ and on $\mathbb H$; holomorphic self-maps are contractions, and automorphisms are isometries.
  - (c) $SL_2(\mathbb Z)$ acts by isometries of $\mathbb H$ (8.13).
- **9.10 [Exit: compact sets in $H(\Omega)$] ★★**
  - (a) A subset of $H(\Omega)$ is relatively compact iff it is locally bounded (Montel, with the converse).
  - (b) Hence closed bounded sets in $H(\Omega)$ are compact, so no norm induces its topology. Book III, 12.4 (Riesz's lemma) and 12.8 make this precise.

#### Chapter 10. Series and products

**Core proof path:** 10.1 → 10.3 → 10.6 → 10.7 → 10.10 → 10.11. **Two proofs:** 10.3, 10.12. This chapter takes over *Road to Modular Forms* Parts 1–2.

- **Prerequisite problem: rearranging series (★).** *(R19)*
  - (a) Absolute convergence implies convergence, and absolutely convergent series can be rearranged freely (Book I prerequisite before 3.1).
  - (b) Riemann's rearrangement theorem, with a guided proof.
- **10.1 [Core: the M-test and normal convergence] ★** *(R20)* The Weierstrass M-test; normal convergence of series of holomorphic functions; termwise differentiation (7.11).
- **10.2 [Core: Dirichlet series] ★★** **[II-E10]** *(R22, R23)*
  - (a) $\sum n^{-s}$ converges absolutely and uniformly on $\operatorname{Re}s\ge\sigma_0>1$, so $\zeta$ is holomorphic on $\operatorname{Re}s>1$.
  - (b) Abel summation.
  - (c) A Dirichlet series convergent at $s_0$ converges uniformly on each sector $|\arg(s-s_0)|\le\theta<\pi/2$, and has an abscissa of convergence.
  - (d) $\zeta(s)-\frac1{s-1}=\sum_n\int_n^{n+1}(n^{-s}-x^{-s})\,dx$ continues $\zeta$ to $\operatorname{Re}s>0$, with a simple pole of residue $1$ at $s=1$.
- **10.3 [Two proofs: the partial fractions of π cot πz] ★★★** **[II-E11]** *(R24)* $\pi\cot\pi z=\frac1z+\sum_{n\ne0}\left(\frac1{z-n}+\frac1n\right)$, uniformly on compact sets away from $\mathbb Z$.
  - (a) Residues, integrated over squares of side $2N+1$.
  - (b) The Herglotz trick: the difference satisfies $f(z/2)+f((z+1)/2)=2f(z)$, is entire, and so is constant by maximum modulus.
  - (c) Compare: which proof uses a global contour and which a functional equation; which generalizes to the Eisenstein series of 10.5.
- **10.4 [Application: ζ(2k) and Bernoulli numbers] ★★** **[II-E11]** *(R25)* $\zeta(2)$, $\zeta(4)$, and $\zeta(2k)=\frac{(-1)^{k+1}(2\pi)^{2k}B_{2k}}{2(2k)!}$, by expanding $z\cot z$.
- **10.5 [Application: Eisenstein series] ★★** **[II-E12]** *(R26, R27)*
  - (a) $\frac{\pi^2}{\sin^2\pi z}=\sum_n\frac1{(z-n)^2}$.
  - (b) $\sum'(m+n\tau)^{-k}$ converges absolutely for $k\ge3$ and $\operatorname{Im}\tau>0$, and not for $k=2$.
  - (c) $G_k$ is holomorphic on $\mathbb H$, with $G_k(\tau+1)=G_k(\tau)$ and $G_k(-1/\tau)=\tau^kG_k(\tau)$ for even $k\ge4$.
  - (d) The Lipschitz formula $\sum_n(\tau+n)^{-k}=\frac{(-2\pi i)^k}{(k-1)!}\sum_{r\ge1}r^{k-1}q^r$, by differentiating 10.3. Forward to Book IV, 22.5.
- **10.6 [Core: infinite products] ★★** **[II-E13]** *(R28–R31)*
  - (a) Convergence of $\prod(1+a_n)$, and why a limit of $0$ is excluded.
  - (b) For $a_n\ge0$, the product converges iff $\sum a_n$ does.
  - (c) If $\sum|a_n|<\infty$, the product converges, and it is $0$ iff some factor is $0$.
  - (d) Absolute convergence allows the factors to be rearranged.
  - (e) Counterexamples both ways: the product converges while the sum diverges, and conversely.
- **10.7 [Core: products of holomorphic functions] ★★** **[II-E13]** *(R32, R33)*
  - (a) If $\sum|f_n-1|$ converges uniformly on compact sets, then $\prod f_n$ is holomorphic, and its zeros are those of the factors, with multiplicity.
  - (b) The logarithmic derivative $(\prod f_n)'/\prod f_n=\sum f_n'/f_n$, uniformly on compact sets away from the zeros.
- **10.8 [Core: the sine product and Wallis] ★★** *(R34, R35)*
  - (a) $\sin\pi z=\pi z\prod_{n\ge1}(1-z^2/n^2)$: compare logarithmic derivatives with 10.3.
  - (b) Wallis's product for $\pi/2$.
- **10.9 [Core: the Euler product] ★★** **[II-E14]** *(R36, R37)*
  - (a) $\zeta(s)=\prod_p(1-p^{-s})^{-1}$ for $\operatorname{Re}s>1$, with full justification of the rearrangement.
  - (b) $\zeta(s)\ne0$ there.
  - (c) $\sum1/p$ diverges.
- **10.10 [Core: Weierstrass factorization and Mittag-Leffler] ★★★** **[II-E15]** *(R38, R39)*
  - (a) The elementary factors $E_k$, with $|1-E_k(z)|\le|z|^{k+1}$ for $|z|\le1$.
  - (b) Every sequence with no finite limit point is the zero set of an entire function, with prescribed multiplicities.
  - (c) Every entire function factors as $e^{g}z^m\prod E_{k_n}(z/a_n)$.
  - (d) Mittag-Leffler: prescribed principal parts.
- **10.11 [Core: the Gamma function] ★★★** **[II-E16]** *(R40–R42)*
  - (a) $1/\Gamma(z)=ze^{\gamma z}\prod(1+z/n)e^{-z/n}$ is entire, and $\Gamma(z+1)=z\Gamma(z)$.
  - (b) The reflection formula $\Gamma(z)\Gamma(1-z)=\pi/\sin\pi z$ (10.8).
  - (c) Gauss's limit formula, and Legendre's duplication formula.
  - (d) Agreement with Euler's integral on $\operatorname{Re}z>0$: Book I, 4.7(b) (I-E16), 7.10(c) and the identity theorem.
  - (e) Compare 8.7(e).
- **10.12 [Two proofs: characterizing Gamma] ★★★** *(R43)*
  - (a) Bohr–Mollerup: $\Gamma$ is the only log-convex $f$ on $(0,\infty)$ with $f(1)=1$ and $f(x+1)=xf(x)$.
  - (b) Wielandt: $\Gamma$ is the only holomorphic $F$ on $\operatorname{Re}z>0$ that is bounded on $1\le\operatorname{Re}z<2$, with $F(1)=1$ and $F(z+1)=zF(z)$. Use Liouville.
  - (c) Compare: real convexity against complex boundedness. Re-derive the duplication formula from each.
- **10.13 [Extension: Stirling's formula] ★★★** **[II-E17]**
  - (a) $\log\Gamma(z)=(z-\tfrac12)\log z-z+\tfrac12\log2\pi+O(1/|z|)$ uniformly in sectors $|\arg z|\le\pi-\delta$, via Binet's integral or Euler–Maclaurin. Give a guided route, and a Challenge part for the uniform error term.
  - (b) $|\Gamma(\sigma+it)|$ decays like $|t|^{\sigma-1/2}e^{-\pi|t|/2}$ (needed in Book IV, 19.6).
- **10.14 [Core: the Euler function and Dedekind's eta] ★★** **[II-E18]** *(R44–R46)*
  - (a) $\prod_{n\ge1}(1-q^n)$ converges absolutely, is holomorphic and nonzero for $|q|<1$.
  - (b) $\eta(\tau)=q^{1/24}\prod(1-q^n)$ is holomorphic and nonvanishing on $\mathbb H$.
  - (c) $\prod1/(1-q^n)=\sum p(n)q^n$, with the formal manipulation justified analytically for $|q|<1$.
- **10.15 [Exit: the goals of Book IV] ★★**
  - (a) State the functional equation $\pi^{-s/2}\Gamma(s/2)\zeta(s)=\pi^{-(1-s)/2}\Gamma((1-s)/2)\zeta(1-s)$, and check its consistency with 10.4 and the poles of $\Gamma$.
  - (b) State the eta transformation $\eta(-1/\tau)=\sqrt{\tau/i}\,\eta(\tau)$, and check it numerically at $\tau=i$.
  - (c) Book IV, 19.4 and 22.4 prove these. Which earlier problems will each proof need?

#### Chapter 11. Harmonic functions

**Core proof path:** 11.2 → 11.3 → 11.4 → 11.5 → 11.7. **Two proofs:** 11.8.

- **11.1 [Core: harmonic functions and conjugates] ★**
  - (a) Real parts of holomorphic functions are harmonic.
  - (b) On a simply connected region, every harmonic function is a real part (8.4).
  - (c) $\log|z|$ has no harmonic conjugate on $\mathbb C\setminus\{0\}$. Compute the obstruction as a period.
- **11.2 [Core: the mean value property and the maximum principle] ★★** For harmonic $u$: the mean value property; the strong and weak maximum principles (**open-closed**); uniqueness for the Dirichlet problem on bounded regions.
- **11.3 [Core: the Poisson integral formula] ★★** **[II-E19]**
  - (a) For $u$ harmonic on a neighborhood of $\overline{\mathbb D}$: $u(re^{i\theta})=\frac1{2\pi}\int P_r(\theta-t)u(e^{it})\,dt$, with $P_r(\theta)=\frac{1-r^2}{1-2r\cos\theta+r^2}$.
  - (b) $P_r>0$, $\frac1{2\pi}\int P_r=1$, and $P_r$ concentrates at $0$: the Poisson kernel is an **approximate identity** (Book I, 5.6).
- **Bridge (before 11.4):** an approximate identity on the circle, in the uniform norm, for continuous functions (**ε/3**).
- **11.4 [Core: the Dirichlet problem on the disc] ★★★** **[II-E19]**
  - (a) For $f\in C(\partial\mathbb D)$, $P[f]$ is harmonic in $\mathbb D$ and extends continuously to $f$ on the boundary.
  - (b) For $f\in L^1$, $P_r*f\to f$ in $L^1$ (Book I, 5.6 (I-E21)).
- **11.5 [Core: the mean value property characterizes harmonicity] ★★** A continuous function with the mean value property is harmonic: compare it with the Poisson integral of its boundary values, using 11.2.
- **11.6 [Core: Harnack's inequality and principle] ★★**
  - (a) Harnack's inequality on discs.
  - (b) An increasing sequence of harmonic functions on a region converges locally uniformly, or diverges to $+\infty$ everywhere (**open-closed**).
- **11.7 [Core: the Schwarz reflection principle] ★★** The reflection principle for harmonic functions, then for holomorphic functions real on a segment. Application: a holomorphic map between half-discs that is real on the diameter.
- **11.8 [Two proofs: the Poisson kernel] ★★**
  - (a) From the Cauchy formula and the Möbius invariance of 8.11.
  - (b) From the series $P_r(\theta)=\sum_{n\in\mathbb Z}r^{|n|}e^{in\theta}$, giving Abel summation of Fourier series.
  - (c) Compare. Which proof explains positivity, and which suggests Fejér's theorem (Book III, 18.3)?
- **11.9 [Application: Jensen's formula] ★★** **[II-E20]**
  - (a) $\log|f(0)|=\frac1{2\pi}\int\log|f(Re^{it})|\,dt-\sum_{|a_k|<R}\log\frac R{|a_k|}$.
  - (b) Counting zeros: $n(r)$ is controlled by $\max_{|z|=2r}\log|f|$.
  - (c) $\log|f|$ is subharmonic.
- **11.10 [Extension: Hadamard's factorization theorem] ★★★** **[II-E21]**
  - (a) The order of an entire function; Jensen's formula bounds the zeros.
  - (b) For finite order $\rho$, $f=e^{P}z^m\prod E_p(z/a_n)$ with $\deg P\le\rho$ and $p=\lfloor\rho\rfloor$. Mark the estimate of the canonical product as a Challenge part.
  - (c) The sine product again, from (b).
- **11.11 [Exit: the Dirichlet problem elsewhere] ★★**
  - (a) Solve it on any simply connected region with a Riemann map that extends to the boundary.
  - (b) It fails on the punctured disc.
  - (c) Where the reader meets the Dirichlet problem again: Book III, 17.8 (Sturm–Liouville), and Book IV, 26.1 (boundary values in $H^2$).

## 6. Cited theorems (target list; keep it short)

| Theorem | Used in | Reference |
|---|---|---|
| Carathéodory's boundary extension for Jordan domains (mentioned only) | 11.11(a) discussion | Remmert, *Classical Topics*, Ch. 13 |
| Picard's theorems (mentioned only, in Further reading) | none | Conway, Ch. XII |

Before publishing, check the section numbers in these references against the actual books and correct them if needed.

## 7. Imported results and mapping tables

**Imported from Book I.** These numbers are provisional until `analysis/book-1-metric-measure/Analysis-I-Exports-v1.md` is published: I-E1 to I-E12 after session AI-3, and the rest after AI-8. Read that file when it exists.

| Import | Statement (short) | Book I (provisional) | Used in |
|---|---|---|---|
| I-E3 | $C_b(X,Y)$ complete | 1.8 | T1, 9.1 |
| I-E7 | Metric Arzelà–Ascoli and its converse | 2.2–2.4 | 9.3, 9.10 |
| I-E8 | Ascoli by exhaustion on open $\Omega\subseteq\mathbb R^d$ | 2.5 | 9.3 |
| I-E14 | Monotone and dominated convergence | 4.3–4.5 | 7.10(c), 10.11(d) |
| I-E15 | Differentiation under the integral sign | 4.6 | 10.11(d), 10.13 |
| I-E16 | $\Gamma$ on $(0,\infty)$ | 4.7(b) | 10.11(d) |
| I-E17 | Tonelli and Fubini | 4.12 | 10.11, 10.13 |
| I-E18 | Gaussian integral; Beta–Gamma | 4.14 | 10.11 |
| I-E21 | Approximate identities | 5.6 | 11.3, 11.4(b) |

**Imported from Topology I** (provisional until `topology-1-general/Topology-I-Exports-v1.md` is published; see section 8 of the Topology I outline):

| Import | Statement (short) | Topology I (provisional) | Used in |
|---|---|---|---|
| Topology I, E7 | One-point compactification of an LCH space is compact Hausdorff | 13.2(a) | 8.12 |
| Topology I, E8 | Explicit exhaustion of open $\Omega\subseteq\mathbb C$ | 13.5(c) | 9.1 |
| Topology I, E9 | Compact convergence metrizable on hemicompact spaces; equals compact-open | 14.1, 14.2 | 9.1 |
| Topology I, E10 | General Ascoli (mention only) | 14.5 | 9.3(b) |
| Topology I, E13 | Open connected subsets of $\mathbb R^n$ are polygonally connected; components in locally path-connected spaces | 3.3, 3.2(c) | 7.5, 9.7 |
| (Lebesgue number lemma) | background, also Topology I, 3.6 | 3.6 | 8.3 |

**Imported from Topology II** (provisional until `topology-2-algebraic/Topology-II-Exports-v1.md` is published; see section 8 of the Topology II outline):

| Import | Statement (short) | Topology II (provisional) | Used in |
|---|---|---|---|
| Topology II, E16 | Path homotopy, $\pi_1$, change of base point; star-shaped sets simply connected | 2.1–2.3 | 8.3, 9.7 |
| Topology II, E17 | Path lifting, homotopy lifting, lifting criterion | 3.2–3.4 | 8.4(b) |
| Topology II, E18 | $\exp$ is a covering; logarithms along paths and on simply connected, locally path-connected spaces; $n$-th roots | 3.1, 3.5 | 8.4(b) |
| Topology II, E19 | Topological winding number and its four properties | 3.8 | 8.1(b) |
| Topology II, E20 | $\pi_1(S^1)\cong\mathbb Z$; degree; topological FTA | 3.6, 3.7, 3.10 | 7.9(b) |
| Topology II, E22 | $H_1\cong\pi_1^{ab}$ (optional) | 9.5 | 8.3(c) discussion |

**Mapping from the *Road to Modular Forms* list** (`analysis/sources/Road-to-Modular-Forms.pdf`) to this book and Book IV:

| Road | Here | Road | Here | Road | Here |
|---|---|---|---|---|---|
| R1 | 7.1 | R17 | 7.12, 8.10 | R33 | 10.7(b) |
| R2 | 7.2 | R18 | 8.11 | R34, R35 | 10.8 |
| R3 | 7.3 | R19 | prerequisite before 10.1 | R36, R37 | 10.9 |
| R4 | 7.4 | R20 | 10.1 | R38, R39 | 10.10 |
| R5 | 7.5 | R21 | prerequisite before 7.7 | R40–R42 | 10.11 |
| R6, R7 | 7.6 | R22, R23 | 10.2 | R43 | 10.12 |
| R8, R9 | 7.7 | R24 | 10.3 | R44, R45 | 10.14(a), (b) |
| R10 | 7.7(c), 7.9 | R25 | 10.4 | R46 | 10.14(c) |
| R11 | 7.8 | R26, R27 | 10.5 | R47 | Book IV, 22.2 |
| R12 | 7.10 | R28–R31 | 10.6 | R48 | Book IV, 22.1 |
| R13 | 7.11 | R32 | 10.7(a) | Milestones 3–6 | Book IV, 19–22 |
| R14 | 8.5 | R15 | 8.6, 8.8 | R16 | 8.9 |

## 8. Exports to the later analysis books (provisional problem numbers)

**Session AII-3** (the Part C editor) publishes the first version of `Analysis-II-Exports-v1.md` with II-E1 to II-E8. **Session AII-7** (the Part D editor) extends it with II-E9 to II-E21. The format is: Export, Exact statement as proved, Problem number, Hypotheses actually used, Consumed by. After publication the numbers stay stable.

| Export | Provisional location | Consumed by |
|---|---|---|
| II-E1 Cauchy integral formula and derivatives; Cauchy estimates; Taylor series | 7.6, 7.7 | III.17, IV.24 |
| II-E2 Liouville's theorem | 7.7(c) | III.17, IV.24 |
| II-E3 Identity theorem | 7.8 | IV.19, IV.22 |
| II-E4 Morera; holomorphic parameter integrals | 7.10 | IV.19 |
| II-E5 Weierstrass convergence theorem | 7.11 | IV.19, IV.22 |
| II-E6 Maximum modulus; open mapping | 7.12, 8.10 | IV.26 |
| II-E7 Homology Cauchy theorem; residue theorem; argument principle; Rouché | 8.2, 8.6, 8.8, 8.9 | IV.19, IV.20, IV.22 |
| II-E8 Schwarz lemma; $\operatorname{Aut}(\mathbb D)$, $\operatorname{Aut}(\mathbb H)$; $SL_2(\mathbb Z)$ on $\mathbb H$ | 8.11, 8.13 | IV.22, IV.26 |
| II-E9 $H(\Omega)$ and Montel | 9.1, 9.3 | III.12, III.16 |
| II-E10 Dirichlet series; Abel summation; $\zeta$ on $\operatorname{Re}s>0$ | 10.2 | IV.19, IV.20, IV.21 |
| II-E11 Cotangent expansion; $\zeta(2k)$ | 10.3, 10.4 | IV.19, IV.22 |
| II-E12 Eisenstein series $G_k$; Lipschitz formula | 10.5 | IV.22 |
| II-E13 Infinite products; logarithmic derivatives | 10.6, 10.7 | IV.22 |
| II-E14 Euler product; $\zeta\ne0$ on $\operatorname{Re}s>1$ | 10.9 | IV.19, IV.20, IV.21 |
| II-E15 Weierstrass factorization; Mittag-Leffler | 10.10 | IV.26 |
| II-E16 $\Gamma$: product, reflection, Gauss, duplication, Euler integral | 10.11, 10.12 | IV.19 |
| II-E17 Stirling's formula, with vertical decay | 10.13 | IV.19 |
| II-E18 $\prod(1-q^n)$, $\eta$, partitions | 10.14 | IV.22 |
| II-E19 Poisson integral; Dirichlet problem on the disc | 11.3, 11.4 | III.18, IV.26 |
| II-E20 Jensen's formula | 11.9 | IV.26 |
| II-E21 Hadamard factorization | 11.10 | IV.19 |

## 9. Drafting procedure

Follow section 9 of the Book I outline, with these differences:
- **One chapter per session, in order:** Chapters 7 through 11. The toolkit is drafted with Chapter 7.
- **Editor passes:** after Part C (Chapters 7–8) and after Part D (Chapters 9–11).
- **The ledger** is `Analysis-Through-Problems-II-Ledger-v1.md`.
- **Start condition:** Book II may start once Book I, Part A is edited (AI-3). Chapter 10 uses Book I, Part B numbers, which stay provisional until AI-8.
- **Each drafting agent also reads the *Road to Modular Forms* list** (`analysis/sources/Road-to-Modular-Forms.pdf`) for the problems its chapter takes over, so that the author recognizes them.

## 10. Solutions

As in the Book I outline, section 10. Batches: S1 (toolkit, Chapters 7–8), S2 (Chapters 9–11).

## 11. Decisions (settled with the author)

1. **Book II takes over Parts 0–2 of the *Road to Modular Forms* list**, keeping its "prove everything without assuming $f'$ continuous" thread. The list's later milestones (Gamma, zeta, q-series, modular forms) are split: the analytic preparation is here, and the capstones are in Book IV.
2. **Topology of the plane** (homotopy, lifting, topological winding number) is imported from Topology II and compared with its analytic counterpart, not re-proved.
3. **Two proofs pairs** in this book: 7.9, 8.1, 8.4, 9.6, 10.3, 10.12, 11.8.
