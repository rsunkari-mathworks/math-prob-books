# *Analysis Through Problems IV: Where the Analyses Meet*: outline and drafting brief (v1)

*For the agents drafting Book IV of the analysis series. This file fixes the scope, every chapter and problem, the imported results, and the book-specific drafting notes. The series conventions, labels, pattern names and **standing instructions** are in the Book I outline,* `analysis/book-1-metric-measure/Analysis-Through-Problems-I-Metric-Spaces-and-Measure-Outline-v3.md`*, sections 2, 3 and 9; they apply here unchanged. Format follows the* Category Theory Through Problems *Style Guide (v3), sections 3–10, with capstones as in its §3. Agent prompts are in* `analysis/Analysis-Agent-Prompts-v1.md`.

---

## 1. What the book is

**Title:** *Analysis Through Problems IV: Where the Analyses Meet*. **Subtitle:** *Capstone projects in analysis and number theory*. **Edition:** first edition (v1).

**Role in the series.** Book IV covers Chapters 19–26 of the series. Each chapter is an **independent capstone**, in the style of the category theory book's Chapter 12. Each one uses results from at least two of Books I–III, and shows the series' thesis at work: real, complex and functional analysis are one subject. Chapters 19–22 complete the author's *Road to Modular Forms* (`analysis/sources/Road-to-Modular-Forms.pdf`, milestones 3–6) and end at the door of modular forms. Chapters 23–26 complete the operator-theory thread.

**Thesis.** The deepest classical theorems of analysis are proved by combining the four ideas, often in two different ways:
- the theta transformation by Fourier analysis or by contour integration (19.2);
- the prime number theorem by a contour argument or by a Tauberian theorem (20.4);
- Wiener's $1/f$ theorem by hand or by Gelfand theory (24.4).

Each capstone ends by saying which of the four ideas each step used.

**Signature device: Two proofs.** It is used heavily here: 11 of the 50 problems.

**Reader and background.** Books I–III (imported by number; section 7), Topology II, 7.8 (Brouwer, E21), and elementary number theory: primes, congruences, the group $(\mathbb Z/q)^\times$. Everything else is built as problems.

**Size target.** 50 numbered problems (Chapters 19–26: 7, 5, 6, 8, 6, 7, 5, 6), 1 planned prerequisite problem, 11 Two proofs problems, 8 exit problems. About 1,200–1,500 lines of markdown.

**Chapter numbering and the topology books.** Topology II's outline lists the consumer of E21 (Brouwer) as "IV.19E". That was the planned label of the fixed-point capstone, when Book IV was planned as one chapter with sections 19A–19H. Each capstone is now its own chapter, so that every chapter file can be checked and drafted in one session. **"IV.19E" means Chapter 23.** The ledger records this.

## 2. Conventions

These are the series conventions (Book I outline, section 2), plus:
- **Number theory notation:**
  - $p$ always denotes a prime;
  - $\pi(x)$ counts primes $\le x$;
  - $\theta(x)=\sum_{p\le x}\log p$, $\psi(x)=\sum_{p^k\le x}\log p$, and $\Lambda$ is the von Mangoldt function;
  - $\chi$ is a Dirichlet character mod $q$, and $\varphi$ is Euler's function;
  - $\sigma_k(n)=\sum_{d\mid n}d^k$.
- **Modular forms:**
  - $\Gamma(1)=SL_2(\mathbb Z)$, $\rho=e^{2\pi i/3}$;
  - $G_k$ is the Eisenstein series of Book II, 10.5, and $E_k=G_k/2\zeta(k)$ the normalized one;
  - $M_k$ and $S_k$ are the spaces of modular and cusp forms of weight $k$; $\Delta$ is the discriminant.
- **Banach algebras** are complex and unital unless stated. A *character* is a nonzero multiplicative linear functional.

## 3. Labels, numbering, anchors

As in the Book I outline, section 3, including **Exit**. Each chapter opens, before its Core proof path, with a **Prerequisites:** line naming the chapters and problems of Books I–III and Topology I–II it uses, and stating exactly what outside knowledge is assumed (style guide §3, capstones). Book IV has no opening toolkit.

## 4. Structure

**Front matter:**
- **Introduction:** goal; role in the series; Two proofs with a miniature example (Peano two ways, 23.3); labels; difficulty; a dependency chart showing which earlier books each capstone uses; the strand table; prerequisite index.
- **Imported results:** from Books I–III and Topology II.
- **How to use this book**, including "each chapter can be read alone after its Prerequisites line".
- **Reading routes:**
  - the road to modular forms (19 → 22, with 20–21 optional);
  - analytic number theory (19 → 20 → 21);
  - operators (24 → 25 → 26);
  - fixed points (23).
- **Contents.**

**Back matter:** Cited theorems, Pattern atlas, Notation index, Further reading:
- Apostol, *Introduction to Analytic Number Theory* and *Modular Functions and Dirichlet Series*;
- Serre, *A Course in Arithmetic*;
- Titchmarsh, *The Theory of the Riemann Zeta-Function*;
- Andrews, Askey and Roy;
- Zagier, "Newman's short proof of the prime number theorem";
- Rudin, *Functional Analysis*;
- Conway;
- Nikolski, *Operators, Functions, and Systems*.

**Parts:**
- **Part G. Number theory:** Chapters 19–22.
- **Part H. Operators and fixed points:** Chapters 23–26.

## 5. Chapter-by-chapter outline

Imports are cited as in section 7. Each chapter's **Prerequisites:** line must list exactly what it uses.

### Part G. Number theory

#### Chapter 19. Theta and zeta

**Prerequisites:** Book I, 4.12 (Fubini), 4.14 (Gaussian); Book II, 7.10, 10.2, 10.4, 10.9, 10.11, 10.13, 11.10; Book III, 18.5, 18.7. **Core proof path:** 19.1 → 19.2 → 19.3 → 19.4. **Two proofs:** 19.2, 19.5.

- **19.1 [Core: the theta function] ★★** $\vartheta(t)=\sum_{n\in\mathbb Z}e^{-\pi n^2t}$ for $t>0$, and $\vartheta(\tau)=\sum e^{\pi in^2\tau}$ on $\mathbb H$.
  - (a) Holomorphy, by the M-test and Book II, 7.11.
  - (b) $\vartheta(t)-1=O(e^{-\pi t})$ as $t\to\infty$.
- **19.2 [Two proofs: the theta transformation] ★★★** $\vartheta(1/t)=\sqrt t\,\vartheta(t)$, and $\vartheta(-1/\tau)=\sqrt{\tau/i}\,\vartheta(\tau)$.
  - (a) Poisson summation (Book III, 18.7 (III-E15)) applied to the Gaussian (Book III, 18.5(c)).
  - (b) Contour integration: write $\vartheta$ as a residue sum against $\pi\cot\pi z$ (Book II, 10.3), or use Mordell's integral. Give a fully guided route.
  - (c) Compare: which proof extends to $\vartheta$ with characters (21.6) and to two variables (22.3). Extend from $t>0$ to $\mathbb H$ by the identity theorem.
- **19.3 [Core: the Mellin transform of theta] ★★** For $\operatorname{Re}s>1$: $\pi^{-s/2}\Gamma(s/2)\zeta(s)=\int_0^\infty\frac{\vartheta(t)-1}2t^{s/2}\frac{dt}t$. Justify the interchange by Tonelli (Book I, 4.12).
- **19.4 [Core: analytic continuation and the functional equation] ★★★**
  - (a) Split the integral at $t=1$ and use 19.2, to get $\xi(s)=\xi(1-s)$ for $\xi(s)=\tfrac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)$.
  - (b) $\zeta$ is meromorphic on $\mathbb C$, with a simple pole at $1$ of residue $1$.
  - (c) The trivial zeros; $\zeta(0)=-\tfrac12$; $\zeta(1-2k)=-B_{2k}/2k$ (Book II, 10.4).
- **19.5 [Two proofs: continuing ζ to the left] ★★**
  - (a) Theta (19.4).
  - (b) Repeated partial summation (Euler–Maclaurin) from Book II, 10.2(d), continuing to $\operatorname{Re}s>-N$.
  - (c) Compare: which proof gives the functional equation, which gives growth bounds in vertical strips, and which needs Fourier analysis.
- **19.6 [Extension: the Hadamard product for ξ] ★★★**
  - (a) $\xi$ is entire of order $1$, by Stirling (Book II, 10.13 (II-E17)) and bounds for $\zeta$ in strips.
  - (b) $\xi(s)=e^{A+Bs}\prod_\rho(1-s/\rho)e^{s/\rho}$ (Book II, 11.10 (II-E21)).
  - (c) $\sum_\rho|\rho|^{-1-\varepsilon}<\infty$, and there are infinitely many zeros in the critical strip.
- **19.7 [Exit: the zeros of ζ] ★★**
  - (a) Symmetry of the nontrivial zeros under $s\mapsto1-s$ and $s\mapsto\bar s$.
  - (b) The critical strip.
  - (c) State the Riemann hypothesis (a conjecture, not a cited theorem).
  - (d) Why the prime number theorem needs only $\zeta(1+it)\ne0$ (20.2).

#### Chapter 20. The prime number theorem

**Prerequisites:** Book II, 7.6, 8.6, 10.2, 10.9; Book III, 18.1, 18.5, 18.6; Chapter 19 not required. **Core proof path:** 20.1 → 20.2 → 20.3 → 20.4. **Two proofs:** 20.4.

- **20.1 [Core: Chebyshev's estimates] ★★**
  - (a) $\theta(x)=O(x)$, from $\prod_{n<p\le2n}p\mid\binom{2n}n\le4^n$.
  - (b) $\psi(x)-\theta(x)=O(\sqrt x\log x)$.
  - (c) The prime number theorem is equivalent to $\theta(x)\sim x$, and to $\psi(x)\sim x$.
- **20.2 [Core: ζ has no zeros on Re s = 1] ★★**
  - (a) $3+4\cos\phi+\cos2\phi\ge0$.
  - (b) $|\zeta(\sigma)^3\zeta(\sigma+it)^4\zeta(\sigma+2it)|\ge1$ for $\sigma>1$ (Mertens).
  - (c) A zero at $1+it$ would contradict (b) as $\sigma\to1^+$.
  - (d) $-\zeta'/\zeta$ is the Dirichlet series of $\Lambda$, and $\Phi(s)=\sum_p\frac{\log p}{p^s}$ differs from it by a function holomorphic on $\operatorname{Re}s>1/2$.
- **Bridge (before 20.3):** a bounded $f$ on $[0,\infty)$ has a Laplace transform $g(z)=\int_0^\infty f(t)e^{-zt}dt$, holomorphic on $\operatorname{Re}z>0$. When does $\int_0^\infty f$ exist?
- **20.3 [Core: Newman's analytic theorem] ★★★** If $f$ is bounded and locally integrable, and $g$ extends holomorphically to a neighborhood of $\operatorname{Re}z\ge0$, then $\int_0^\infty f(t)\,dt$ exists and equals $g(0)$. Use Newman's contour, with the factor $e^{zT}(1+z^2/R^2)$; follow Zagier's exposition.
- **20.4 [Two proofs: the prime number theorem] ★★★** $\pi(x)\sim x/\log x$.
  - (a) Newman: apply 20.3 to $f(t)=\theta(e^t)e^{-t}-1$, so that $\int_1^\infty\frac{\theta(x)-x}{x^2}dx$ converges, and deduce $\theta(x)\sim x$.
  - (b) Wiener–Ikehara: prove the Tauberian theorem for Dirichlet series with nonnegative coefficients, through the Fejér kernel on $\mathbb R$ and Riemann–Lebesgue (Book III, 18.1, 18.5, 18.6). Apply it to $-\zeta'/\zeta$.
  - (c) Compare: what each proof uses about $\zeta$ on the line $\operatorname{Re}s=1$; which generalizes (Wiener's Tauberian theory, 24.5); which is shorter. Name the four ideas in each.
- **20.5 [Exit: error terms and zeros] ★★**
  - (a) *(Discussion.)* Why a zero-free region gives an error term.
  - (b) The explicit formula for $\psi$ as a sum over zeros (statement only), and what the Riemann hypothesis would give.
  - (c) Forward to Dirichlet's theorem (Chapter 21).

#### Chapter 21. Dirichlet's theorem on primes in progressions

**Prerequisites:** Book II, 10.2, 10.9; Book III, 18.10; for 21.6 also Book III, 18.7 and 19.2. **Core proof path:** 21.1 → 21.2 → 21.3 → 21.4 → 21.5. **Two proofs:** 21.4.

- **21.1 [Core: Dirichlet characters] ★★**
  - (a) The characters of $(\mathbb Z/q)^\times$, extended to $\mathbb Z$.
  - (b) Orthogonality (Book III, 18.10 (III-E16)).
  - (c) $\frac1{\varphi(q)}\sum_\chi\bar\chi(a)\chi(n)$ detects $n\equiv a$.
  - (d) Real, nonreal and principal characters.
- **21.2 [Core: Dirichlet L-functions] ★★**
  - (a) $L(s,\chi)=\sum\chi(n)n^{-s}$ has an Euler product for $\operatorname{Re}s>1$.
  - (b) For nonprincipal $\chi$, it is holomorphic on $\operatorname{Re}s>0$ (Abel summation, Book II, 10.2).
  - (c) $L(s,\chi_0)$ is $\zeta(s)$ times finitely many Euler factors.
  - (d) $\log L(s,\chi)$ for real $s>1$.
- **21.3 [Core: L(1,χ) ≠ 0 for nonreal χ] ★★**
  - (a) $\prod_\chi L(s,\chi)$ is a Dirichlet series with nonnegative coefficients, and is $\ge1$ for real $s>1$.
  - (b) Hence at most one $\chi$ has $L(1,\chi)=0$, and it must be real.
- **21.4 [Two proofs: L(1,χ) ≠ 0 for real χ] ★★★**
  - (a) Landau's theorem: a Dirichlet series with nonnegative coefficients has a singularity at its real abscissa of convergence. Apply it to $\zeta(s)L(s,\chi)$.
  - (b) Elementary: $r=1*\chi\ge0$, with $r(m^2)\ge1$. Estimate $\sum_{n\le x}r(n)/\sqrt n$ two ways.
  - (c) Compare: complex analysis against counting. Which proof gives a lower bound for $L(1,\chi)$?
- **21.5 [Core: Dirichlet's theorem] ★★**
  - (a) $\sum_{p\equiv a\ (q)}p^{-s}=\frac1{\varphi(q)}\log\frac1{s-1}+O(1)$ as $s\to1^+$.
  - (b) There are infinitely many primes $\equiv a\pmod q$ when $\gcd(a,q)=1$.
  - (c) Their Dirichlet density is $1/\varphi(q)$.
- **21.6 [Exit: the functional equation of L(s,χ)] ★★**
  - (a) Gauss sums: $|\tau(\chi)|=\sqrt q$ for primitive $\chi$.
  - (b) *(Challenge ★★★.)* The theta series with character $\vartheta_\chi$ and its transformation, by Poisson summation (Book III, 18.7). Deduce the functional equation for even primitive $\chi$.
  - (c) *(Discussion.)* This is the first appearance of modular forms of level $q$.

#### Chapter 22. q-series and the door to modular forms

**Prerequisites:** Book II, 8.8, 8.11, 8.13, 10.3, 10.5, 10.6, 10.7, 10.14; Book III, 18.7; Chapter 19 (19.2). **Core proof path:** 22.1 → 22.3 → 22.4 → 22.5 → 22.6 → 22.7. **Two proofs:** 22.2, 22.4. This chapter completes *Road to Modular Forms* R47, R48 and milestones 5–6.

- **22.1 [Core: the Jacobi triple product] ★★★** *(R48)* For $|q|<1$ and $z\ne0$: $\prod_{n\ge1}(1-q^{2n})(1+q^{2n-1}z)(1+q^{2n-1}z^{-1})=\sum_{n\in\mathbb Z}q^{n^2}z^n$.
  - (a) Both sides are holomorphic in $z\in\mathbb C\setminus\{0\}$ (Book II, 10.7).
  - (b) Both satisfy $F(q^2z)=q^{-1}z^{-1}F(z)$, so they agree up to a factor $c(q)$, by comparing Laurent coefficients.
  - (c) Determine $c(q)=1$, by specializing $z$ and using a second functional equation (Gauss's or Andrews's argument).
- **22.2 [Two proofs: the pentagonal number theorem] ★★★** *(R47)* $\prod_{n\ge1}(1-q^n)=\sum_{k\in\mathbb Z}(-1)^kq^{k(3k-1)/2}$.
  - (a) Franklin's involution on partitions into distinct parts.
  - (b) A specialization of 22.1.
  - (c) Compare: a bijection against an identity of analytic functions. Derive Euler's recurrence for $p(n)$ (Book II, 10.14(c)).
- **22.3 [Core: theta functions in two variables] ★★**
  - (a) $\vartheta(z,\tau)=\sum e^{\pi in^2\tau+2\pi inz}$; quasi-periodicity in $z$.
  - (b) Its zeros, by the argument principle on a period parallelogram.
  - (c) The product formula (22.1); the heat equation (Book III, 18.8).
- **22.4 [Two proofs: the eta transformation] ★★★** $\eta(-1/\tau)=\sqrt{\tau/i}\,\eta(\tau)$.
  - (a) Siegel's proof: integrate $\cot(\pi z)\cot(\pi z/\tau)/z$ over a parallelogram, and let the size grow (Book II, 8.6).
  - (b) From 22.2: $\eta(\tau)=\sum_n\chi_{12}(n)q^{n^2/24}$, then Poisson summation with a character (Book III, 18.7; compare 19.2).
  - (c) Compare: which proof generalizes to all of $SL_2(\mathbb Z)$ (Dedekind sums), and which to other theta series.
- **Prerequisite problem: the fundamental domain of SL₂(ℤ) (★★).**
  - (a) $SL_2(\mathbb Z)$ is generated by $S$ and $T$.
  - (b) $\mathcal F=\{|\operatorname{Re}\tau|\le\tfrac12,\ |\tau|\ge1\}$ is a fundamental domain, completing Book II, 8.13 (II-E8).
  - (c) The stabilizers of $i$ and $\rho$.
- **22.5 [Core: modular forms and Eisenstein series] ★★**
  - (a) Modular forms of weight $k$, holomorphic at $\infty$ by $q$-expansion.
  - (b) $G_k$ is modular of weight $k$ for even $k\ge4$ (Book II, 10.5 (II-E12)), with $G_k=2\zeta(k)+\frac{2(2\pi i)^k}{(k-1)!}\sum\sigma_{k-1}(n)q^n$ (the Lipschitz formula).
  - (c) $E_2$ is quasi-modular: $E_2(-1/\tau)=\tau^2E_2(\tau)+\frac{12\tau}{2\pi i}$, by the logarithmic derivative of 22.4.
- **Bridge (before 22.6):** integrate $f'/f$ around the boundary of $\mathcal F$ truncated at height $T$, with small arcs around $i$ and $\rho$. Compute the contribution of each arc.
- **22.6 [Core: the valence formula] ★★★** For a nonzero $f\in M_k$: $v_\infty(f)+\tfrac12v_i(f)+\tfrac13v_\rho(f)+\sum_{\text{other }p\in\Gamma\backslash\mathbb H}v_p(f)=\frac k{12}$. Use the argument principle (Book II, 8.8 (II-E7)).
- **22.7 [Application: dimensions and the discriminant] ★★**
  - (a) $\dim M_k$ for all even $k$; $M_k=\mathbb CE_k\oplus S_k$.
  - (b) $\Delta=\frac{E_4^3-E_6^2}{1728}$ (normalized) spans $S_{12}$ and does not vanish on $\mathbb H$.
  - (c) $\Delta=\eta^{24}$: both are nonvanishing cusp forms of weight 12, so compare leading coefficients (22.4, 22.5, 22.6).
  - (d) The $j$-invariant.
- **22.8 [Exit: Ramanujan's τ function] ★**
  - (a) $\Delta=\sum\tau(n)q^n$. Compute $\tau(2),\tau(3)$ from the product.
  - (b) *(Discussion.)* Multiplicativity (Hecke) and the Ramanujan–Petersson bound (Deligne), both **Theorems (cited)**, mentioned only. Further reading: Serre, Apostol.

### Part H. Operators and fixed points

#### Chapter 23. Fixed points and differential equations

**Prerequisites:** Topology II, 7.8 (E21); Book I, 2.2–2.4, 2.8, 2.12; Book III, 14.5. **Core proof path:** 23.1 → 23.2 → 23.3. **Two proofs:** 23.1, 23.3. This is the capstone Topology II calls "IV.19E".

- **23.1 [Two proofs: Brouwer's fixed point theorem] ★★★**
  - (a) Imported: Topology II, 7.8 (E21), via homology or Sperner. Recall exactly what it assumes.
  - (b) Analytic (Milnor and Rogers): there is no $C^1$ retraction $\overline B^n\to S^{n-1}$. For a retraction $r$, set $f_t=x+t(r(x)-x)$; the volume of $f_t(\overline B^n)$ is a polynomial in $t$, constant near $0$, and $0$ at $t=1$. Reduce continuous maps to smooth ones by Stone–Weierstrass (Book I, 2.12 (I-E11)).
  - (c) Compare: what each proof uses (homology or combinatorics, against the change of variables formula and approximation), and which generalizes to Lefschetz.
- **23.2 [Core: Schauder's fixed point theorem] ★★★** A continuous map of a compact convex subset of a normed space into itself has a fixed point.
  - (a) The Schauder projection onto the convex hull of a finite ε-net.
  - (b) Brouwer in finite dimensions.
  - (c) Pass to the limit by compactness.
  - (d) The version for a continuous $T$ with relatively compact image of a closed convex set.
- **23.3 [Two proofs: Peano's theorem] ★★**
  - (a) Euler polygons and Ascoli (Book I, 2.8 (I-E10)).
  - (b) Schauder (23.2) applied to the integral operator, which is compact by Ascoli.
  - (c) Compare: which proof is constructive, and what each says about uniqueness.
- **23.4 [Application: nonlinear integral equations] ★★** Existence for $u(x)=\int_0^1k(x,y)g(y,u(y))\,dy$ under growth bounds, by 23.2. Compare with the contraction mapping route (Book I, 1.5): what Lipschitz bounds would add.
- **23.5 [Transfer: compactness is essential] ★★** Kakutani's example: a continuous map of the closed unit ball of $\ell^2$ into itself with no fixed point. Which hypothesis of 23.2 fails? Relate it to Riesz's lemma (Book III, 12.4).
- **23.6 [Exit: the Markov–Kakutani theorem] ★★**
  - (a) A commuting family of continuous affine maps of a compact convex set has a common fixed point.
  - (b) Invariant means on $\mathbb Z$, compared with Banach limits (Book III, 14.5 (III-E5)).
  - (c) *(Discussion.)* Amenability.

#### Chapter 24. Banach algebras and Wiener's theorem

**Prerequisites:** Book I, 2.12; Book II, 7.6, 7.7; Book III, 12.6, 13.1, 14.2, 15.5, 16.3, 17.4, 18.1, 18.5. **Core proof path:** 24.1 → 24.2 → 24.3 → 24.6. **Two proofs:** 24.4.

- **24.1 [Core: Banach algebras and the spectrum] ★★**
  - (a) Unital Banach algebras; the invertible elements form an open set.
  - (b) The spectrum is nonempty and compact (Book III, 17.4 (III-E11): the same Liouville argument).
  - (c) Gelfand–Mazur: a Banach division algebra is $\mathbb C$.
- **24.2 [Core: the spectral radius formula] ★★★** $r(a)=\lim\|a^n\|^{1/n}=\inf\|a^n\|^{1/n}$.
  - (a) The resolvent has a Laurent series on $|\lambda|>r(a)$ (Book II, 7.7, via functionals).
  - (b) Uniform boundedness (Book III, 13.1 (III-E2)) bounds $\|a^n\|/R^n$ for $R>r(a)$.
  - (c) Name the three analyses in this proof.
- **24.3 [Core: the Gelfand transform] ★★★**
  - (a) Characters correspond to maximal ideals, which are closed of codimension $1$ (24.1(c)).
  - (b) The character space is weak-* compact (Book III, 16.3 (III-E9)).
  - (c) $a\mapsto\hat a$ is a contractive homomorphism into $C(\Delta)$, and $\sigma(a)=\hat a(\Delta)$.
- **24.4 [Two proofs: Wiener's 1/f theorem] ★★★** If $f$ has an absolutely convergent Fourier series and never vanishes on $\mathbb T$, then so does $1/f$.
  - (a) Wiener's original argument: invert locally by a geometric series, and patch with a partition of unity in $A(\mathbb T)$.
  - (b) Gelfand: $A(\mathbb T)\cong\ell^1(\mathbb Z)$, whose characters are the points of $\mathbb T$ (24.3).
  - (c) Compare: a calculation against an existence proof. What generalizes to $\ell^1(G)$?
- **24.5 [Extension: Wiener's Tauberian theorem] ★★★**
  - (a) For $f\in L^1(\mathbb R)$, the translates of $f$ span a dense subspace iff $\hat f$ never vanishes. Use the ideal theory of $L^1(\mathbb R)$, Book III, 18.5–18.6, and 24.4.
  - (b) Relate this to 20.4(b): which Tauberian theorem did Wiener–Ikehara really use?
- **24.6 [Core: commutative C*-algebras] ★★★** The commutative Gelfand–Naimark theorem: for a commutative unital C*-algebra, the Gelfand transform is an isometric $*$-isomorphism onto $C(\Delta)$.
  - (a) Self-adjoint elements have real spectrum.
  - (b) $r(a)=\|a\|$ for normal $a$ (24.2).
  - (c) Surjectivity by Stone–Weierstrass (Book I, 2.12 (I-E11)).
- **24.7 [Exit: noncommutative spectra] ★** For a self-adjoint operator $T$, the C*-algebra generated by $T$ is commutative, so 24.6 applies. This is the starting point of Chapter 25.

#### Chapter 25. The spectral theorem

**Prerequisites:** Book I, 2.12; Book III, 13.4, 15.3, 15.4, 15.5, 16.7, 17.7; Chapter 24 (24.6) recommended. **Core proof path:** 25.1 → 25.2 → 25.3. **Two proofs:** 25.3.

- **25.1 [Core: the continuous functional calculus] ★★★** For self-adjoint $T\in B(H)$:
  - (a) $\sigma(T)\subseteq[-\|T\|,\|T\|]$.
  - (b) $\|p(T)\|=\sup_{\sigma(T)}|p|$ for polynomials $p$ (via 24.6, or directly from $r=\|\cdot\|$ for self-adjoint operators).
  - (c) $f\mapsto f(T)$ extends to an isometric $*$-homomorphism $C(\sigma(T))\to B(H)$, by Stone–Weierstrass and **density plus estimate**.
- **25.2 [Core: spectral measures] ★★★**
  - (a) For each $x$, $f\mapsto\langle f(T)x,x\rangle$ is a positive functional, so there is a measure $\mu_x$ (Book III, 16.7 (III-E10)).
  - (b) Polarization; the Borel functional calculus.
  - (c) The spectral projections $E(B)$.
- **25.3 [Two proofs: the spectral theorem for bounded self-adjoint operators] ★★★**
  - (a) Projection-valued measure: $T=\int\lambda\,dE(\lambda)$.
  - (b) Multiplication operator: $T$ is unitarily equivalent to multiplication by $x$ on $\bigoplus L^2(\mu_k)$, by a cyclic decomposition (**maximality**).
  - (c) Compare: which form makes functional calculus obvious, and which makes unitary invariants visible.
- **25.4 [Application: examples] ★★**
  - (a) Multiplication operators on $L^2$.
  - (b) Compact self-adjoint operators recovered (Book III, 17.7 (III-E12)).
  - (c) The discrete Laplacian on $\ell^2(\mathbb Z)$ is unitarily equivalent, through Fourier series (Book III, 15.5), to multiplication by $2-2\cos t$, with spectrum $[0,4]$ and no eigenvalues.
- **25.5 [Exit: unbounded self-adjoint operators] ★★**
  - (a) The Cayley transform turns a self-adjoint unbounded operator into a unitary one.
  - (b) $-d^2/dx^2$ (Book III, 17.10).
  - (c) *(Discussion.)* Stone's theorem (**Theorem (cited)**, mentioned only).

#### Chapter 26. The Hardy space and the shift

**Prerequisites:** Book II, 7.10, 10.6, 10.7, 11.3, 11.9; Book III, 15.2, 15.5, 17.9, 18.5, 18.6. **Core proof path:** 26.1 → 26.2 → 26.4. **Two proofs:** 26.3.

- **26.1 [Core: the Hardy space $H^2$] ★★**
  - (a) $H^2(\mathbb D)$ is the space of $\sum a_nz^n$ with $\sum|a_n|^2<\infty$, a Hilbert space.
  - (b) $\sup_r\|f_r\|_{L^2(\mathbb T)}=\|f\|_{H^2}$.
  - (c) Boundary values: $f_r\to f^*$ in $L^2(\mathbb T)$, with $f$ the Poisson integral of $f^*$ (Book II, 11.3 (II-E19)).
  - (d) $H^2$ is the closed subspace of $L^2(\mathbb T)$ with $\hat f(n)=0$ for $n<0$ (Book III, 15.5).
- **Bridge (before 26.2):** the Wold decomposition of an isometry.
- **26.2 [Core: Beurling's theorem] ★★★** The closed shift-invariant subspaces of $H^2$ are $\{0\}$ and $\theta H^2$ with $\theta$ inner. Compare Book III, 17.9: the shift has no eigenvalues, but many invariant subspaces.
- **26.3 [Two proofs: the Blaschke condition] ★★** The zeros $a_n$ of a nonzero $f\in H^2$ satisfy $\sum(1-|a_n|)<\infty$.
  - (a) Jensen's formula (Book II, 11.9 (II-E20)).
  - (b) The subspace of functions vanishing at the $a_n$ is invariant, hence $\theta H^2$ (26.2), and $\theta$ vanishes there.
  - (c) Compare.
- **26.4 [Core: Blaschke products and inner–outer factorization] ★★★**
  - (a) Blaschke products converge (Book II, 10.6–10.7) and are inner.
  - (b) Outer functions, built from $\log|f^*|\in L^1$.
  - (c) *(Challenge ★★★.)* $f=B\,S\,F$, with $B$ Blaschke, $S$ singular inner and $F$ outer.
- **26.5 [Application: the Paley–Wiener theorem] ★★★** $f\in L^2(\mathbb R)$ has $\hat f$ supported in $[0,\infty)$ iff $f$ is the boundary value of a function in the Hardy space of the upper half-plane. Use Book III, 18.5–18.6 and Book II, 7.10.
- **26.6 [Exit: where to go next] ★**
  - (a) Toeplitz operators $T_\varphi=P_+M_\varphi$; the shift is $T_z$.
  - (b) $H^p$ spaces.
  - (c) *(Discussion.)* The invariant subspace problem for Hilbert spaces is open; Beurling settles it for the shift.

## 6. Cited theorems (target list; keep it short)

| Theorem | Used in | Reference |
|---|---|---|
| Multiplicativity of $\tau$ (Hecke); the Ramanujan–Petersson bound (Deligne) | 22.8(b), mentioned only | Serre, *A Course in Arithmetic*, Ch. VII; Apostol, *Modular Functions*, Ch. 6 |
| Stone's theorem on one-parameter unitary groups | 25.5(c), mentioned only | Reed and Simon, Vol. I, VIII.4 |

Before publishing, check the section numbers in these references against the actual books and correct them if needed.

## 7. Imported results

All numbers are **provisional until the exports tables are published**:
- `analysis/book-1-metric-measure/Analysis-I-Exports-v1.md`;
- `analysis/book-2-complex/Analysis-II-Exports-v1.md`;
- `analysis/book-3-functional/Analysis-III-Exports-v1.md`;
- `topology-2-algebraic/Topology-II-Exports-v1.md`.

Read each when it exists. Imports are listed by export label; the problem numbers are the provisional ones from each outline's section 8.

| Import | Statement (short) | Source (provisional) | Used in |
|---|---|---|---|
| I-E2 | Contraction mapping theorem | Book I, 1.5 | 23.4 |
| I-E7 | Metric Arzelà–Ascoli | Book I, 2.2–2.4 | 23.2, 23.3 |
| I-E10 | Peano | Book I, 2.8 | 23.3 |
| I-E11 | Stone–Weierstrass | Book I, 2.12 | 23.1, 24.6, 25.1 |
| I-E15, I-E17, I-E18 | Differentiation under the integral; Fubini; Gaussian | Book I, 4.6, 4.12, 4.14 | 19.1–19.3 |
| II-E1, II-E2 | Cauchy formula and estimates; Liouville | Book II, 7.6, 7.7 | 24.1, 24.2 |
| II-E3, II-E4, II-E5 | Identity theorem; Morera and parameter integrals; Weierstrass convergence | Book II, 7.8, 7.10, 7.11 | 19, 22, 26.5 |
| II-E7 | Residues; argument principle | Book II, 8.6, 8.8 | 20.3, 22.4, 22.6 |
| II-E8 | $SL_2(\mathbb Z)$ on $\mathbb H$ | Book II, 8.13 | 22 prerequisite |
| II-E10, II-E14 | Dirichlet series; Euler product | Book II, 10.2, 10.9 | 19, 20, 21 |
| II-E11, II-E12 | Cotangent; $\zeta(2k)$; Eisenstein series | Book II, 10.3–10.5 | 19.2(b), 19.4(c), 22.5 |
| II-E13, II-E18 | Products; $\eta$ and partitions | Book II, 10.6, 10.7, 10.14 | 22, 26.4 |
| II-E16, II-E17 | $\Gamma$; Stirling | Book II, 10.11–10.13 | 19.3–19.6 |
| II-E19, II-E20, II-E21 | Poisson integral; Jensen; Hadamard | Book II, 11.3, 11.9, 11.10 | 19.6, 26 |
| III-E1, III-E2 | Neumann series; uniform boundedness | Book III, 12.6, 13.1 | 24.1, 24.2 |
| III-E4, III-E5 | Hahn–Banach; Banach limits | Book III, 14.1–14.3, 14.5 | 23.6, 24 |
| III-E6, III-E7 | Hilbert-space structure; $L^2$ Fourier series | Book III, 15.2–15.5 | 25, 26 |
| III-E9, III-E10 | Banach–Alaoglu; Riesz–Markov | Book III, 16.3, 16.7 | 24.3, 25.2 |
| III-E11, III-E12 | Spectrum nonempty; compact self-adjoint spectral theorem | Book III, 17.4, 17.7 | 24.1, 25.4 |
| III-E13, III-E14 | Fejér; Riemann–Lebesgue; Fourier transform, Plancherel | Book III, 18.1–18.6 | 20.4(b), 24.4, 24.5, 26.5 |
| III-E15 | Poisson summation | Book III, 18.7 | 19.2, 21.6, 22.4 |
| III-E16 | Fourier analysis on finite abelian groups | Book III, 18.10 | 21.1 |
| Topology II, E21 | Brouwer in every dimension | Topology II, 7.8 | 23.1, 23.2 |

**Mapping from the *Road to Modular Forms* milestones:**
- milestone 3 (Gamma) is Book II, 10.11–10.13;
- milestone 4 (zeta) is Chapter 19, with the Hadamard product in 19.6;
- milestone 5 (q-series) is 22.1–22.3;
- milestone 6 (modular forms) is 22.4–22.8;
- R47 is 22.2 and R48 is 22.1.

## 8. Exports

Book IV is the end of the analysis series and has no exports table. Its final assembly lists, in the back matter, the problems that the geometry book or the topology volumes cross-reference (for example 23.1, against Topology II, 7.8).

## 9. Drafting procedure

Follow section 9 of the Book I outline, with these differences:
- **One chapter (capstone) per session, in order:** Chapters 19 through 26. Each chapter is independent mathematically, but the order keeps the ledger consistent.
- **Editor passes:** after Part G (19–22) and after Part H (23–26).
- **The ledger** is `Analysis-Through-Problems-IV-Ledger-v1.md`.
- **Start condition:**
  - Part G may start once Books II and III are fully edited (AII-7, AIII-9).
  - Part H also needs the Topology II exports E21; use the provisional number 7.8 if they are not yet published.
- **Each chapter opens with a Prerequisites line**, before the Core proof path, listing exactly the imports it uses, from the table in section 7.
- **Chapters 19–22:** the drafting agent also reads the *Road to Modular Forms* list (`analysis/sources/Road-to-Modular-Forms.pdf`).

## 10. Solutions

As in the Book I outline, section 10. Batches: S1 (19–20), S2 (21–22), S3 (23–24), S4 (25–26).

## 11. Decisions (settled with the author)

1. **Book IV consists of eight independent capstones**, one chapter each, numbered 19–26. Topology II's "IV.19E" is Chapter 23.
2. **The road to modular forms ends at the door:** modular forms of level one, the valence formula and $\Delta=\eta^{24}$. Hecke theory is left to Serre and Apostol.
3. **The prime number theorem is proved twice** (20.4), as the clearest example of the series' thesis.
