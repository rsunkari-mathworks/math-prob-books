# *Analysis Through Problems I: Metric Spaces and Measure*: outline and drafting brief (v3)

*For the agents drafting Book I of the analysis series. This file fixes the scope, conventions, every chapter and problem, the results imported from the topology volumes, the exports promised to Books II–IV, and the drafting procedure. **Its section 9 holds the standing instructions for all four analysis books.** Format, labels, stars, anchors, workbook and build pipeline follow the* Category Theory Through Problems *Style Guide (v3), sections 3–10, except where this file says otherwise. Solutions are written by separate agents (section 10). Agent prompts and attachment lists are in* `analysis/Analysis-Agent-Prompts-v1.md`.

**What v3 changed.** v2 (outside the repository) had the same problems. v3 puts the outline into the series' outline-and-drafting-brief format. It folds the earlier *Analysis Series Guide* into sections 1–3 and 9. It gives the topology imports their provisional Topology I numbers, and it adds the exports table (section 8). Problem numbers are unchanged from v2.

---

## 1. What the book is

**Title:** *Analysis Through Problems I: Metric Spaces and Measure*. **Subtitle:** *A problem book for advanced undergraduates and beginning graduate students*. **Edition:** first edition (v1).

**The series.** *Analysis Through Problems* has four books, with chapters numbered continuously through the series, so that a number such as 9.3 names one problem anywhere in it:

| Book | Title | Chapters | Folder |
|---|---|---|---|
| I | *Metric Spaces and Measure* | 1–6 | `analysis/book-1-metric-measure/` |
| II | *Complex Analysis* | 7–11 | `analysis/book-2-complex/` |
| III | *Functional Analysis and Fourier Analysis* | 12–18 | `analysis/book-3-functional/` |
| IV | *Where the Analyses Meet* | 19–26 | `analysis/book-4-where-analyses-meet/` |

Point-set and algebraic topology come from *Topology Through Problems*, Volumes I and II ("Topology I", "Topology II"). The analysis books import topology results by problem number and do not re-prove them.

**Thesis (the series').** Real, complex and functional analysis are one subject, built on four ideas:

| Idea | What it provides | Typical theorems |
|---|---|---|
| **Completeness** | Limits exist; nested sets meet; Baire | Contraction mapping, Riesz–Fischer, the Baire theorems, Weierstrass convergence |
| **Compactness** | Finitely many points or sets control everything | Ascoli, Montel, Banach–Alaoglu, Peano, Fredholm |
| **Connectedness** | Local information propagates globally | Intermediate value theorem, identity theorem, logarithms, open mapping |
| **Linearity** | Test against functionals; approximate by a dense class; translate and scale | Hahn–Banach, Riesz representation, approximate identities, Fourier analysis |

Everything traces back to the completeness of $\mathbb R$ (the least upper bound property). Elementary bisection proofs are the same arguments made concrete: halving does the work of total boundedness, and nested intervals do the work of completeness.

**Book I's role.** Starting from the completeness of $\mathbb R$, it builds the two tools that the rest of the series stands on: complete and compact function spaces (Part A), and the Lebesgue integral with its $L^p$ spaces (Part B).

**Signature device: Two proofs.** A theorem is proved twice and the proofs compared, in the series format:
- (a) a concrete proof, (b) a structural proof, (c) Compare;
- or, where both proofs are classical, parts named by method, for example **(a) By Bernstein polynomials.**

The comparison says which hypotheses each proof used, which one transfers, and what each hides. Some pairs must be cases where the concrete proof wins.

**Reader and background.** The reader:
- knows much of Munkres, *Topology*, Chapters 1–4, but has **forgotten Urysohn's lemma, the metrization theorem and most of Munkres Chapter 6**;
- has already proved, for metric spaces: compact ⇔ sequentially compact ⇔ complete and totally bounded; the Lebesgue number lemma; Heine–Borel; Baire's theorem; the Baire proof that nowhere-differentiable functions exist; and Arzelà–Ascoli for $C(K,Y)$ with $K$ compact metric, by total boundedness and by the diagonal argument;
- is learning nets and filters from *Nets and Filters*, now Part II of Topology I.

The reader's own notes are in `analysis/sources/` (`Real-Analysis-Revision-Topology-Foundations.md`, `Real-Analysis-Revision-Arzela-Ascoli.md`). Chapters 1–2 pick up exactly where they stop, and close the open exercises they list. Everything else is built as problems; anything that cannot be is a **Theorem (cited)**.

**Size target.** 3 toolkit problems, 84 numbered problems (Chapters 1–6: 15, 15, 14, 15, 12, 13), 3 planned prerequisite problems, 8 Two proofs problems, 6 exit problems. About 1,600–1,900 lines of markdown.

## 2. Conventions (for the whole analysis series; state them in "How to use this book")

These agree with the topology volumes' conventions.
- $\mathbb N=\{1,2,3,\dots\}$. "Countable" includes finite. $\mathbb K$ is $\mathbb R$ or $\mathbb C$.
- A **neighborhood** of $x$ is any set containing an open set containing $x$. **Compact** does not include Hausdorff. **LCH** means locally compact Hausdorff.
- Open ball $B(x,r)=\{y:d(x,y)<r\}$. **Closed ball** $\overline B(x,r)=\{y:d(x,y)\le r\}$, which is not always the closure of the open ball.
- **Function spaces:**
  - $C(X,Y)$; $C_b(X)$ (bounded continuous); $C_c(X)$ (compactly supported); $C_0(X)$ (vanishing at infinity);
  - the sup norm is $\|f\|_u=\sup|f|$, with the subscript $u$ keeping it apart from the essential supremum $\|f\|_\infty$.
- **Measures:**
  - measure spaces $(X,\mathcal M,\mu)$; Lebesgue measure $m$ (or $m_n$ on $\mathbb R^n$); outer measure $m^*$;
  - arithmetic in $[0,\infty]$ uses $0\cdot\infty=0$, and "a.e." means almost everywhere;
  - $L^p$ consists of equivalence classes and $\mathcal L^p$ of functions. Say this once, then write $L^p$.
- **Fourier analysis:**
  - Fourier coefficients $\hat f(n)=\frac1{2\pi}\int_{-\pi}^{\pi}f(t)e^{-int}\,dt$ on $\mathbb T=\mathbb R/2\pi\mathbb Z$;
  - the Fourier transform $\hat f(\xi)=\int_{\mathbb R}f(x)e^{-2\pi ix\xi}\,dx$, the convention that makes Poisson summation and the theta transformation cleanest.
- **Complex analysis:** $D(a,r)$ is the open disc; $\mathbb D$ the unit disc; $\mathbb H$ the upper half-plane; $q=e^{2\pi i\tau}$.
- **Paths:** $\alpha\cdot\beta$ traverses $\alpha$ first (as in Topology II).
- **Choice** is assumed. **Flag every use**, as *Nets and Filters* does, and keep a choice log in the ledger.
- Universal properties are proved in both directions: existence and uniqueness.
- US spelling. Mathematics in LaTeX with `$...$` and `$$...$$`, standard amsmath/amssymb only.

## 3. Labels, numbering, anchors

As in the style guide, sections 4 and 10:
- problem headers `**Problem C.N [Label: title] ★★**`, followed by lettered parts as bullets `- **(a)** …`;
- unnumbered prerequisite problems, and Challenge tags as in the style guide;
- anchors `problem-C-N`, `prep-<slug>`, `toolkit-t1` (and so on), `chapter-N` (`chapter-0` for the toolkit), and `section-1a`, `section-1b`, … for lettered sections;
- **every problem gets a star rating.**

Chapter numbers are series-wide, so Book II's first chapter is Chapter 7. Each book has its own opening toolkit, numbered T1, T2, … and cited across books as "Book I, T2".

**Label vocabulary:** the style guide's labels (Core, Transfer, Two proofs, Application, Extension, unlabeled), plus:

| Label | Meaning |
|---|---|
| **Exit** | The last numbered problem of a chapter. It connects to a later chapter or book, and names the problem where the connection is completed |

**Chapter skeleton:**
1. `## Core proof path`: linked bullets, plus a **Two proofs:** bullet.
2. A **Definitions** paragraph, and a **Worked example** where useful.
3. The problems, with bridges, background and prerequisite problems.
4. Occasional **Checkpoints**.
5. The **Exit** problem.

Each Book IV chapter is a capstone, and also opens with a **Prerequisites:** line (style guide §3).

**Pattern atlas.** Use these canonical names for recurring arguments, in problem statements, hints and the atlas, so that each pattern can be traced across the four books:

| Pattern | Short name |
|---|---|
| The ε/3 argument | **ε/3** |
| The diagonal argument | **diagonal** |
| Nested intervals, nested balls, Cantor intersection | **nested sets** |
| Baire category | **Baire** |
| Prove it on a dense class, then pass to the limit with a uniform estimate (including maximal inequalities) | **density plus estimate** |
| ε 2⁻ⁿ budgets for countably many tasks | **ε 2⁻ⁿ** |
| Exhaustion by compact sets, then the diagonal | **exhaustion** |
| Finite subcover versus convergent subsequence | **two faces of compactness** |
| Zorn's lemma or another maximality argument | **maximality** |
| Testing against functionals or test functions | **testing** |
| Convolution with an approximate identity | **approximate identity** |
| An absolutely summable series converges | **summable series test** |
| Gliding hump | **gliding hump** |
| Lifting along a covering; logarithms along a path | **lifting** |
| A set that is open, closed and nonempty in a connected space is everything | **open-closed** |

**Cross-references between books** are plain text, because the books are separate documents:
- "Book I, Problem 5.4", or just "5.4", since numbers are unique in the series;
- "Topology I, Problem 13.3 (E3)". Always give the export label beside a topology number, so it can be checked against the exports table;
- "CT 12H" for the category theory book.

Inside one book, cross-references use anchor links.

## 4. Structure

**Front matter:**
- **Introduction:** goal; role in the series; Two proofs with a miniature example on page one (for example Dini's theorem, 2.10); labels; difficulty; roadmap by part; running examples; the strand table (chapters × the four ideas, with problem numbers in the cells); prerequisite index.
- **Imported results:** a table with the exact statement and source of every result used from the topology volumes, with the problems that use it. The reader may take these as given. This section keeps the book independently readable.
- **How to use this book:** background and conventions.
- **Reading routes:** a full course; Part A only; Part B only; a fast route to $L^p$ for readers heading to Book III; the route to Book II (Part A only).
- **Contents.**

**Back matter:** Cited theorems, Pattern atlas, Notation index, Exports (a short table pointing to `Analysis-I-Exports-v1.md`), Further reading:
- Munkres Chapters 7–8;
- Royden and Fitzpatrick;
- Folland, *Real Analysis*;
- Stein and Shakarchi, *Real Analysis*;
- Bass;
- Oxtoby, *Measure and Category*.

**Running examples** (traced in the introduction):
1. **$f_n(x)=x^n$ on $[0,1]$:** the ε/3 argument fails at one point (T1); equicontinuity fails at one point (2.1); dominated convergence applies (4.5); convergence in $L^p$ but not uniformly (5.7).
2. **The escaping bumps:** the tall spike $n\mathbf 1_{(0,1/n)}$, the sliding bump $\mathbf 1_{[n,n+1]}$, and the typewriter sequence. They are the counterexamples for dominated convergence (4.5), for the modes of convergence (5.7), and for a non-topological convergence (5.10; Topology I, 10.5).
3. **The Cantor set and the Cantor function:** null but uncountable (3.11); a Lebesgue but non-Borel set (3.13); continuous and increasing with derivative zero a.e., so not absolutely continuous (6.7).
4. **Integrals depending on a parameter:** $\int_0^\infty e^{-tx}\frac{\sin x}{x}dx$ and $\Gamma(s)$ (4.7), leading into Book II, Chapter 10.

**Parts:**
- **Part A. Metric foundations:** the toolkit and Chapters 1–2.
- **Part B. Measure and integration:** Chapters 3–6.

## 5. Chapter-by-chapter outline

Notation in the lists below: **[I-E*n*]** marks an export to later books (section 8); **[Topology I, E*n*]** marks an import (section 7). The statements here are the content each problem must carry. Wording, bridges and worked examples are for the drafting agent.

### Opening toolkit. Three arguments

- **T1 [The ε/3 argument] ★**
  - (a) A uniform limit of continuous functions is continuous.
  - (b) Label each of the three terms by what controls it: uniform convergence, or the continuity of one $f_N$.
  - (c) For $x^n$ on $[0,1]$, find which term is uncontrolled under pointwise convergence.
- **T2 [The diagonal argument] ★★** **[I-E6]**
  - (a) A sequence of functions bounded at each point of a countable set has a subsequence converging at every point of that set.
  - (b) Countable Tychonoff: $\prod_{j\in\mathbb N}[-M,M]$ is sequentially compact in the product topology (an open exercise in the reader's notes).
  - (c) Name the two places in Ascoli's proof where (a) is used.
- **T3 [Nested sets] ★★**
  - (a) Cantor's intersection theorem: nested nonempty closed sets with diameters tending to $0$ meet in exactly one point of a complete space.
  - (b) Conversely, the Cantor property implies completeness (an open exercise in the reader's notes).
  - (c) Bisection proofs (the IVT, Bolzano–Weierstrass) as instances of (a).
  - (d) The diameter hypothesis is needed: use $[n,\infty)$.

### Part A. Metric foundations

#### Chapter 1. Completeness

**Core proof path:** 1.2 → 1.5 → 1.8 → 1.10 → 1.13. **Two proofs:** 1.3, 1.12.

*1A. Completion*

- **1.1 [Core: completeness is metric, not topological] ★**
  - (a) $(0,1)\cong\mathbb R$ as spaces; one is complete and the other is not.
  - (b) Uniformly equivalent metrics have the same Cauchy sequences.
  - (c) Closed subsets of complete spaces are complete, and complete subspaces are closed.
  - (d) In a normed space or a length space, the closure of an open ball is the closed ball, but not in $\mathbb Z$. This is an open exercise from the reader's notes; give a hint for the length-space case.
- **1.2 [Core: the completion] ★★** **[I-E1]**
  - (a) Construct $\widehat X$ from Cauchy sequences.
  - (b) $X\to\widehat X$ is an isometric embedding with dense image.
  - (c) **Universal property:** a uniformly continuous map into a complete space extends uniquely along $X\to\widehat X$ (existence and uniqueness).
  - (d) Uniqueness of $\widehat X$ up to isometry.
- **Bridge (before 1.3):** the bounded functions $B(X)$ with the sup metric form a complete space. (1.8 generalizes this later.)
- **1.3 [Two proofs: the completion] ★★**
  - (a) Concrete: via Cauchy sequences (1.2).
  - (b) Structural: the Kuratowski embedding $x\mapsto d(x,\cdot)-d(x_0,\cdot)$ into $B(X)$, then the closure.
  - (c) Compare: which proof uses the completeness of $\mathbb R$, and where; which gives the universal property for free.
- **1.4 [Transfer: ℝ from ℚ] ★★**
  - (a) The completion of $\mathbb Q$ inherits addition, because addition is uniformly continuous (1.2).
  - (b) Multiplication is not uniformly continuous: find where the analogy breaks, and repair it on bounded sets.
  - (c) The order extends, and the least upper bound property holds.
  - (d) *(Discussion.)* Which construction, Dedekind cuts or Cauchy sequences, makes which axiom easy?

*1B. Contractions and differential equations*

- **1.5 [Core: the contraction mapping theorem] ★** **[I-E2]**
  - (a) Existence and uniqueness of the fixed point, with a priori and a posteriori error bounds.
  - (b) $x\mapsto x+1/x$ on $[1,\infty)$ satisfies $d(fx,fy)<d(x,y)$ but has no fixed point.
  - (c) On a compact space, that weaker condition suffices (Edelstein).
  - (d) If some iterate $T^k$ is a contraction, then $T$ has a unique fixed point.
- **1.6 [Application: Picard–Lindelöf] ★★★**
  - (a) Local existence and uniqueness for $y'=F(t,y)$ with $F$ Lipschitz in $y$: a contraction on a closed ball in $C([t_0-h,t_0+h])$.
  - (b) A separate part on the weighted norm $\sup_t e^{-L|t-t_0|}|y(t)|$ (Bielecki): existence on the whole interval, with no shrinking of $h$, and the reason why.
- **1.7 [Transfer: Volterra integral equations] ★★**
  - (a) $y(t)=g(t)+\int_a^tk(t,s)y(s)\,ds$ has a unique solution on $[a,b]$, because $T^n$ is a contraction with bound $\frac{(M(b-a))^n}{n!}$, although $T$ need not be.
  - (b) Contrast: for Fredholm equations, where the integral runs over the whole interval, existence can fail. Link forward to the Fredholm alternative (17.6).

*1C. Function spaces*

- **1.8 [Core: bounded continuous functions form a complete space] ★** **[I-E3]**
  - (a) $C_b(X,Y)$ in the sup metric is complete when $Y$ is; only the codomain matters.
  - (b) $C_0(X)$ and $C(K)$ are closed subspaces.
- **1.9 [Transfer: completeness depends on the norm] ★★**
  - (a) $C[0,1]$ with $\|f\|_1=\int|f|$ is not complete; give an explicit Cauchy sequence.
  - (b) $\ell^p$ is complete for $1\le p\le\infty$, and $c_0$ is closed in $\ell^\infty$.
  - (c) *(Discussion.)* The completion of $(C[0,1],\|\cdot\|_1)$ "should be" a space of functions. Forward to 5.2 and 5.4.

*1D. Baire category*

- **1.10 [Core: the Baire category theorem] ★★** **[I-E4]**
  - (a) Prove it with **nested sets**.
  - (b) The equivalent forms: countable intersections of dense open sets; countable unions of closed sets with empty interior; residual sets are dense.
  - (c) Openness is essential: contrast with $\mathbb Q$.
- **1.11 [Application: perfect complete spaces are uncountable] ★** A nonempty complete metric space with no isolated points is uncountable. Hence $\mathbb R$ and the Cantor set (3.11) are uncountable.
- **1.12 [Two proofs: continuous nowhere-differentiable functions] ★★★**
  - (a) Concrete: the Takagi function $\sum2^{-n}\operatorname{dist}(2^nx,\mathbb Z)$ is continuous (M-test) and differentiable nowhere, by difference quotients over dyadic intervals.
  - (b) Structural: the functions with a finite one-sided derivative somewhere form a meagre set in $C[0,1]$. The reader has done this; ask only for the outline and the two delicate points: $E_n$ is closed (use continuity of $f$, not of $f_k$), and it is nowhere dense (sawtooth).
  - (c) Compare: one example against "most functions"; which proof gives a quantitative modulus; where completeness enters.
- **1.13 [Core: points of continuity of a pointwise limit] ★★★** If $f_n\to f$ pointwise on a complete metric space, with each $f_n$ continuous, then $f$ is continuous on a residual set.
  - Bridge: $\{x:\operatorname{osc}_f(x)<\varepsilon\}$ is open, and for each $\varepsilon$ its complement is meagre.
- **1.14 [Transfer: what Baire forbids] ★★**
  - (a) No function is continuous exactly at the rationals; Thomae's function is continuous exactly at the irrationals.
  - (b) A derivative is continuous on a residual set (by 1.13).
  - (c) *(Challenge ★★★.)* If $f\in C^\infty(\mathbb R)$ and every $x$ has some $n$ with $f^{(n)}(x)=0$, then $f$ is a polynomial.
- **1.15 [Exit: Baire meets linearity] ★★** **[I-E5]**
  - (a) Osgood's theorem: a pointwise bounded family of continuous real functions on a complete metric space is uniformly bounded on some open ball.
  - (b) Ask: if the functions are linear and the space is a Banach space, what does one ball give everywhere? Book III, 13.1 answers this.

#### Chapter 2. Compactness in function spaces

**Core proof path:** 2.1 → 2.2 → 2.3 → 2.5 → 2.8 → 2.12. **Two proofs:** 2.2, 2.10, 2.13.

*2A. Arzelà–Ascoli, completed*

- **2.1 [Core: equicontinuity and its quantifiers] ★**
  - (a) Equicontinuity with explicit quantifiers. Swapping two of them gives "each $f$ is continuous".
  - (b) Where equicontinuity fails for $x^n$.
  - (c) On a compact space, equicontinuity at each point upgrades to uniform equicontinuity, through a Lebesgue number (and the reason to start with ε/2).
  - (d) A family with a common Lipschitz or Hölder bound is equicontinuous.
- **2.2 [Two proofs: Arzelà–Ascoli] ★★** **[I-E7]** *A review problem: the reader has done both proofs. Ask for the skeleton and the ledger, not every detail; keep it to one page.* Statement: $K$ compact metric, $Y$ complete metric; if $\mathcal F\subseteq C(K,Y)$ is equicontinuous and pointwise relatively compact, then $\mathcal F$ has compact closure.
  - (a) By total boundedness (Munkres 45.4).
  - (b) By the diagonal argument over a countable dense set (T2).
  - (c) Compare: what each proof needs of $K$; where each uses the completeness of $Y$; where the diagonal argument hides in (a). Mention the third route, Tychonoff plus Lemmas A and B (Topology I, 14.4–14.5 (E10); 9.3 (E11)).
- **2.3 [Core: a codomain that is not complete] ★★** The reader's open item. For $Y$ not complete, work in $C(K,\widehat Y)$ and show that the closure of $\mathcal F$ there lies in $C(K,Y)$, using pointwise relative compactness in $Y$. Deduce Ascoli for arbitrary metric $Y$.
  - Bridge: compactness of a subset does not depend on the ambient space.
- **2.4 [Core: the converse] ★★** A subset of $C(K,Y)$ with compact closure is equicontinuous and pointwise relatively compact. For $Y=\mathbb R^n$ the condition becomes "bounded and equicontinuous".
- **2.5 [Core: exhaustion and compact convergence] ★★** **[I-E8]** For open $\Omega\subseteq\mathbb R^d$, a sequence in $C(\Omega)$ that is pointwise bounded and equicontinuous on each compact set has a subsequence converging uniformly on compact sets.
  - Use the **exhaustion** of Topology I, 13.5(b) (E8), and the diagonal.
  - This is the form Montel's theorem (9.3) needs.
- **2.6 [Application: compact sets of functions] ★** **[I-E9]**
  - (a) $\{f:|f(0)|\le1,\ \operatorname{Lip}(f)\le1\}$ is compact in $C[0,1]$.
  - (b) $Vf(x)=\int_0^xf$ maps the unit ball of $C[0,1]$ to a relatively compact set.
  - (c) So does $Kf(x)=\int_0^1k(x,y)f(y)\,dy$ with $k$ continuous. This links forward to compact operators (17.2).

*2B. Peano's theorem*

- **2.7 [Core: Euler polygons] ★★** For continuous $F$ with $|F|\le M$ on a rectangle $R$: the Euler polygons with step $h$ stay in $R$ on a suitable interval, are $M$-Lipschitz, and satisfy the integral equation up to an error that tends to $0$ with $h$, uniformly.
- **2.8 [Core: Peano's existence theorem] ★★★** **[I-E10]**
  - (a) By Ascoli, some subsequence of the Euler polygons converges uniformly, and its limit solves the integral equation.
  - (b) $y'=\sqrt{|y|}$, $y(0)=0$ has infinitely many solutions; describe them all.
  - (c) Compare with 1.6: what Lipschitz continuity buys (uniqueness, convergence of the whole sequence, an error estimate), and what compactness cannot give.
- **2.9 [Extension: Peano fails in infinite dimensions] ★★★** In $c_0$, the equation $x_n'=\sqrt{|x_n|}+1/n$ with $x(0)=0$ has no solution (Dieudonné).
  - (a) Locate the step of 2.8 that breaks: the closed unit ball of $c_0$ is not compact. Link forward to Riesz's lemma (12.4).
  - (b) *(Challenge ★★★.)* The proof that no solution exists.

*2C. Dini and approximation*

- **2.10 [Two proofs: Dini's theorem] ★★** An increasing sequence of continuous functions on a compact space, converging pointwise to a continuous limit, converges uniformly.
  - (a) By a finite subcover.
  - (b) By the nested compact sets $\{f-f_n\ge\varepsilon\}$ and the finite intersection property.
  - (c) Compare, and give a counterexample for each dropped hypothesis: compactness, continuity of the limit, monotonicity.
- **2.11 [Core: √t by polynomials] ★★** The iteration $p_0=0$, $p_{n+1}=p_n+\tfrac12(t-p_n^2)$ increases to $\sqrt t$ on $[0,1]$, uniformly by Dini. Hence $|x|$ is a uniform limit of polynomials on $[-1,1]$, without the Weierstrass theorem.
- **2.12 [Core: Stone–Weierstrass] ★★★** **[I-E11]** For a compact Hausdorff space $K$, a subalgebra $A\subseteq C(K,\mathbb R)$ containing the constants and separating points is dense.
  - Bridge: the closure of $A$ is a lattice (by 2.11).
  - (a) Two-point interpolation.
  - (b) The lattice argument, approximating from above and below by finite subcovers.
  - (c) The complex version needs closure under conjugation. $\mathbb C[z]$ is not dense in $C(\overline{\mathbb D})$: for now use $\int_0^{2\pi}p(e^{it})e^{it}\,dt=0$ (Book II explains why).
- **2.13 [Two proofs: the Weierstrass approximation theorem] ★★★** **[I-E12]**
  - (a) By Bernstein polynomials. A separate part proves the variance identity $\sum(k/n-x)^2\binom nkx^k(1-x)^{n-k}=x(1-x)/n$; then use uniform continuity and a Chebyshev-type estimate.
  - (b) As a corollary of 2.12.
  - (c) Compare: an explicit approximant and a rate for Lipschitz $f$, against generality (several variables, compact Hausdorff $K$). Book III, 18.3 gives a third proof, by approximate identities.
- **2.14 [Transfer: approximation elsewhere] ★★** **[I-E12]**
  - (a) Trigonometric polynomials are dense in $C(\mathbb T)$.
  - (b) Sums $\sum f_i(x)g_i(y)$ are dense in $C(K\times L)$.
  - (c) $C(K)$ is separable for compact metric $K$.
  - (d) Where it breaks: polynomials are not dense in $C(\mathbb R)$ in the sup norm; the even functions do not separate points.
- **2.15 [Exit: closed and bounded is not compact] ★★**
  - (a) The closed unit ball of $C[0,1]$ is not compact. Exhibit $f_n$ with $\|f_n-f_m\|_u=1$ for $n\ne m$, and say which Ascoli hypothesis fails.
  - (b) Can any infinite-dimensional normed space have a compact unit ball? Riesz's lemma (12.4) answers this.

### Part B. Measure and integration

#### Chapter 3. Measures

**Core proof path:** 3.1 → 3.5 → 3.6 → 3.7 → 3.8 → 3.9. **Two proofs:** none. 3.12 compares two notions of a small set, as a Transfer problem.

This is the reader's first measure theory. Motivate each definition with a Background paragraph or a Bridge: why σ-algebras, why outer measure, why Carathéodory's criterion.

- **Prerequisite problem: sums in $[0,\infty]$ (★).**
  - (a) Sums of nonnegative terms over any index set.
  - (b) Rearrangement, and Fubini for double sums of nonnegative terms.
  - Cross-reference Topology I, 4.7 (*Nets and Filters* 1.7).

*3A. What a measure must be*

- **3.1 [Core: no measure on all subsets] ★★** There is no translation-invariant, countably additive $\mu:\mathcal P(\mathbb R)\to[0,\infty]$ with $\mu[0,1)=1$. Use the Vitali set, built by choosing coset representatives of $\mathbb R/\mathbb Q$. Flag the use of choice.
- **3.2 [Core: σ-algebras] ★**
  - (a) σ-algebras and the σ-algebra generated by a family.
  - (b) The Borel σ-algebra of $\mathbb R$ is generated by open intervals, by closed intervals, and by rays $(-\infty,a]$.
  - (c) Preimages of σ-algebras are σ-algebras, and so is $\{E:f^{-1}(E)\in\mathcal M\}$.
- **3.3 [Core: continuity of measures] ★** Monotonicity, countable subadditivity, continuity from below and from above. Continuity from above needs a finiteness hypothesis: give a counterexample with $[n,\infty)$.
- **3.4 [Application: Borel–Cantelli and Diophantine approximation] ★★**
  - (a) If $\sum\mu(E_n)<\infty$, almost every point lies in only finitely many $E_n$.
  - (b) For every $\varepsilon>0$, almost every $x\in[0,1]$ has only finitely many $q$ for which $|x-p/q|<q^{-2-\varepsilon}$ for some $p$.
  - (c) Contrast with Dirichlet's theorem, by pigeonhole: every irrational has infinitely many $q$ with exponent $2$.

*3B. Construction of Lebesgue measure*

- **3.5 [Core: outer measure] ★★**
  - (a) Outer measures in general, and Lebesgue outer measure via countable covers by intervals.
  - (b) $m^*([a,b])=b-a$. One inequality uses Heine–Borel to pass to a finite cover.
  - Use **ε 2⁻ⁿ** throughout. A Worked example showing $m^*(\mathbb Q)=0$ introduces it.
- **3.6 [Core: Carathéodory's theorem] ★★★** **[I-E13]** The $\mu^*$-measurable sets form a σ-algebra, on which $\mu^*$ is a complete measure.
  - Bridge: finite additivity on measurable sets first, then the countable step.
- **3.7 [Core: Lebesgue measure] ★★** **[I-E13]** Intervals are measurable, so Borel ⊆ Lebesgue. Lebesgue measure is translation invariant and scales by $|c|$ under $x\mapsto cx$.
- **3.8 [Core: regularity] ★★** **[I-E13]**
  - (a) $m(E)=\inf\{m(U):U\supseteq E\text{ open}\}=\sup\{m(K):K\subseteq E\text{ compact}\}$.
  - (b) A measurable set is a $G_\delta$ minus a null set, and an $F_\sigma$ plus a null set.
  - (c) A set of finite measure is approximated by finite unions of intervals.
- **Prerequisite problem: Dynkin's π–λ theorem (★★).** A λ-system containing a π-system contains the σ-algebra it generates.
- **3.9 [Core: uniqueness of measures] ★★★** **[I-E13]**
  - (a) Two finite measures that agree on a π-system agree on the σ-algebra it generates; extend this to σ-finite measures.
  - (b) Lebesgue measure is the only translation-invariant Borel measure with $m[0,1)=1$.
- **3.10 [Transfer: Lebesgue–Stieltjes measures] ★★** An increasing right-continuous $F$ gives a unique Borel measure with $\mu(a,b]=F(b)-F(a)$. Examples: the Dirac measure; an atom plus a density; the Cantor measure (3.11).

*3C. Small sets*

- **3.11 [Application: Cantor sets] ★★**
  - (a) The middle-thirds Cantor set $C$ is compact, perfect and null, and has the cardinality of $\mathbb R$.
  - (b) The Cantor function: its definition and continuity, and the fact that it is constant on each removed interval. Prove these here, for use in 3.13 and 6.7.
  - (c) Fat Cantor sets: nowhere dense with positive measure.
- **3.12 [Transfer: measure versus category] ★★★**
  - (a) $\mathbb R$ is the union of a meagre set and a null set (Oxtoby): build a dense $G_\delta$ of measure zero from small intervals around the rationals.
  - (b) Compare the closure properties of the two notions of "small".
  - (c) *(Discussion.)* Where the analogy breaks.
- **3.13 [Core: Lebesgue but not Borel] ★★★** With $c$ the Cantor function, $g(x)=x+c(x)$ maps $[0,1]$ homeomorphically onto $[0,2]$, and $m(g(C))=1$. A non-measurable $A\subseteq g(C)$ (3.1) gives $g^{-1}(A)\subseteq C$: null, so Lebesgue measurable, but not Borel. Deduce that composites of Lebesgue measurable functions can fail to be measurable (forward to 4.1).
- **3.14 [Exit: Lebesgue measure on ℝⁿ] ★★**
  - (a) Repeat 3.5–3.8 with boxes, saying which steps change.
  - (b) Translation invariance.
  - (c) State $m_n(T(E))=|\det T|\,m_n(E)$ for linear $T$; it is proved in 4.14(b).

#### Chapter 4. The integral

**Core proof path:** 4.2 → 4.3 → 4.5 → 4.9 → 4.12. **Two proofs:** 4.6.

*4A. Measurable functions*

- **4.1 [Core: measurable functions] ★**
  - (a) Measurability is preserved by sums, products, sup, inf, limsup and liminf, for extended-real functions.
  - (b) Compositions: continuous ∘ measurable is measurable; Lebesgue ∘ Lebesgue can fail (use 3.13).
- **4.2 [Core: simple approximation] ★** For measurable $f\ge0$ there are simple $0\le\varphi_n\uparrow f$, converging uniformly on any set where $f$ is bounded.

*4B. Convergence theorems*

- **4.3 [Core: the monotone convergence theorem] ★★** **[I-E14]**
  - (a) Define $\int f$ for $f\ge0$ as a supremum over simple functions below $f$.
  - (b) Prove monotone convergence.
  - (c) Deduce additivity, and term-by-term integration of nonnegative series.
- **4.4 [Core: Fatou's lemma and integrability] ★★** **[I-E14]**
  - (a) Fatou's lemma, with an example of strict inequality.
  - (b) Integrable functions; linearity; $|\int f|\le\int|f|$.
  - (c) $\int|f|=0$ iff $f=0$ a.e.
- **4.5 [Core: the dominated convergence theorem] ★★** **[I-E14]**
  - (a) Prove it from Fatou's lemma.
  - (b) Introduce the escaping bumps (running example 2) as the three ways mass escapes without a dominating function: the tall spike, the sliding bump, escape to infinity.
  - (c) For each one, find where the proof fails.
- **4.6 [Two proofs: differentiating under the integral sign] ★★** **[I-E15]**
  - (a) Classical: with $\partial_tf$ continuous on $[a,b]\times[c,d]$, by uniform continuity and the Riemann integral. Make the hypotheses precise.
  - (b) Lebesgue: with a dominating function for $\partial_tf$, by the mean value theorem and dominated convergence.
  - (c) Compare the hypotheses, and give an example that (b) handles and (a) does not, such as an improper integral on $(0,\infty)$.
- **4.7 [Application: integrals depending on a parameter] ★★** **[I-E16]**
  - (a) $I(t)=\int_0^\infty e^{-tx}\frac{\sin x}{x}dx$ satisfies $I'(t)=-1/(1+t^2)$. Deduce $\int_0^\infty\frac{\sin x}xdx=\frac\pi2$ as an improper integral; the integrand is not Lebesgue integrable (4.10(b)).
  - (b) $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}dx$ is continuous and infinitely differentiable on $(0,\infty)$, and $\Gamma(s+1)=s\Gamma(s)$.

*4C. Riemann and Lebesgue*

- **4.8 [Core: Riemann integrals are Lebesgue integrals] ★★** A Riemann integrable $f$ on $[a,b]$ is Lebesgue integrable, with the same integral: use the step functions from upper and lower sums, and monotone convergence.
- **4.9 [Core: Lebesgue's criterion] ★★★** A bounded $f$ is Riemann integrable iff its set of discontinuities is null.
  - Bridge: the sets $\{\operatorname{osc}_f\ge1/k\}$ are closed (compare 1.13).
  - Use compactness to pass to finite covers.
- **4.10 [Transfer: where Riemann breaks] ★★★**
  - (a) $\mathbf 1_{\mathbb Q\cap[0,1]}$.
  - (b) Improper Riemann integrals need not be Lebesgue integrals: $\frac{\sin x}{x}$ on $(0,\infty)$.
  - (c) *(Challenge ★★★.)* Volterra's function: a differentiable function on $[0,1]$ whose derivative is bounded but not Riemann integrable. Build it in guided steps on a fat Cantor set (3.11(c)). This closes the reader's remark in their Ascoli notes.

*4D. Products*

- **4.11 [Core: product measures] ★★★**
  - (a) The product σ-algebra; sections of measurable sets are measurable; $x\mapsto\nu(E_x)$ is measurable.
  - (b) For σ-finite spaces, $(\mu\times\nu)(E)=\int\nu(E_x)\,d\mu$ defines the unique product measure (π–λ).
- **4.12 [Core: Tonelli and Fubini] ★★** **[I-E17]** Tonelli for nonnegative measurable functions; Fubini for integrable ones.
- **4.13 [Transfer: where Fubini fails] ★★**
  - (a) Without σ-finiteness: Lebesgue measure times counting measure, on the diagonal.
  - (b) Without integrability: $\frac{x^2-y^2}{(x^2+y^2)^2}$ on $(0,1]^2$, and a double sequence.
  - (c) *(Discussion.)* Without measurability: Sierpiński's set under the continuum hypothesis (**Theorem (cited)**).
- **4.14 [Application: Fubini at work] ★★** **[I-E18]**
  - (a) $\int_{\mathbb R}e^{-x^2}dx=\sqrt\pi$ using only Tonelli and a one-dimensional substitution: compute $\int_0^\infty\int_0^\infty ye^{-(1+s^2)y^2}\,ds\,dy$ in both orders. No polar coordinates.
  - (b) $m_n(T(E))=|\det T|\,m_n(E)$ for linear $T$, by elementary matrices, Tonelli and 3.9.
  - (c) $B(a,b)=\Gamma(a)\Gamma(b)/\Gamma(a+b)$.
- **4.15 [Exit: convolution] ★★** **[I-E19]**
  - (a) For $f,g\in L^1(\mathbb R)$, $f*g$ is defined a.e., with $\|f*g\|_1\le\|f\|_1\|g\|_1$; it is commutative and associative.
  - (b) What does convolving with $\frac1{2\varepsilon}\mathbf 1_{[-\varepsilon,\varepsilon]}$ do as $\varepsilon\to0$? 5.6 and 6.3 answer this.

#### Chapter 5. $L^p$ spaces

**Core proof path:** 5.1 → 5.2 → 5.4 → 5.6 → 5.7. **Two proofs:** 5.9.

- **Prerequisite problem: convexity, Young and Jensen (★).** Convex functions have increasing difference quotients; Young's inequality $ab\le a^p/p+b^q/q$; Jensen's inequality for probability measures.
- **5.1 [Core: Hölder and Minkowski] ★★** **[I-E20]** Hölder's and Minkowski's inequalities for $1\le p\le\infty$, with equality cases; the essential supremum; $L^p$ as a normed space of equivalence classes.
- **5.2 [Core: Riesz–Fischer] ★★★** **[I-E20]**
  - (a) A separate part proves the **summable series test**: a normed space is complete iff every absolutely summable series converges.
  - (b) $L^p$ is complete for $1\le p\le\infty$, by monotone convergence on $\sum|f_n|$.
  - (c) Every convergent sequence in $L^p$ has an a.e. convergent subsequence.
- **5.3 [Transfer: which $L^p$ contains which] ★★**
  - (a) On a finite measure space, $L^q\subseteq L^p$ for $p<q$, and $\|f\|_p\to\|f\|_\infty$.
  - (b) For counting measure the inclusions reverse.
  - (c) On $\mathbb R$ there is no inclusion either way.
  - (d) $\log\|f\|_{1/t}$ is convex in $t$ (Lyapunov).
- **5.4 [Core: dense subspaces of $L^p$] ★★★** **[I-E21]**
  - (a) For $1\le p<\infty$, three classes are dense in $L^p(\mathbb R^n)$: simple functions with finite-measure support, step functions, and $C_c(\mathbb R^n)$.
  - (b) The proof uses regularity (3.8) and Urysohn's lemma in LCH form (Topology I, 13.3 (E3)). Also give an explicit piecewise-linear argument on $\mathbb R$, so that the line never truly depends on the topology book.
  - (c) None of these classes is dense in $L^\infty$: say why.
- **5.5 [Core: continuity of translation] ★★** **[I-E21]** For $1\le p<\infty$, $\|f(\cdot+h)-f\|_p\to0$ as $h\to0$. This is **density plus estimate**. It fails for $p=\infty$.
- **5.6 [Core: approximate identities] ★★★** **[I-E21]** Let $\varphi\ge0$ with $\int\varphi=1$, and put $\varphi_\varepsilon(x)=\varepsilon^{-n}\varphi(x/\varepsilon)$.
  - (a) $f*\varphi_\varepsilon\to f$ in $L^p$ for $1\le p<\infty$, by Minkowski's integral inequality and 5.5.
  - (b) With a smooth $\varphi$, $C_c^\infty$ is dense in $L^p$.
- **5.7 [Core: modes of convergence] ★★** Compare uniform, a.e., in-measure and $L^p$ convergence.
  - (a) The diagram of implications on finite and on infinite measure spaces.
  - (b) Justify every missing arrow with a named escaping bump, including the typewriter sequence.
- **5.8 [Core: Egorov's theorem] ★★** On a finite measure space, a.e. convergence is uniform off a set of arbitrarily small measure (**ε 2⁻ⁿ**). The finiteness hypothesis is needed.
- **5.9 [Two proofs: Lusin's theorem] ★★★** A measurable $f$ on $[a,b]$ agrees with a continuous function off a set of measure $<\varepsilon$.
  - (a) Via 5.4, 5.2(c) and Egorov.
  - (b) Via regularity: approximate by simple functions, make each continuous on a large compact set, and extend by Tietze (Topology I, 11.6 (E4)).
  - (c) Compare: which proof uses Urysohn or Tietze, and which uses completeness.
- **5.10 [Transfer: one convergence is metric, the other is not] ★★**
  - (a) On a finite measure space, convergence in measure comes from the metric $\int\min(1,|f-g|)$, and this space is complete.
  - (b) A.e. convergence comes from no topology: use the subsequence principle and the typewriter sequence. Give a self-contained proof, and cross-reference Topology I, 10.5 (*Nets and Filters* 7.5).
- **5.11 [Extension: uniform integrability and Vitali's convergence theorem] ★★★** On a finite measure space, $f_n\to f$ in $L^1$ iff $f_n\to f$ in measure and $(f_n)$ is uniformly integrable. Uniform integrability is exactly the hypothesis that blocks the escapes of 4.5.
- **5.12 [Exit: Hölder gives functionals] ★★** **[I-E23]**
  - (a) For $g\in L^q$, $f\mapsto\int fg$ is a bounded functional on $L^p$ of norm exactly $\|g\|_q$, for $1\le p<\infty$. Check the equality case.
  - (b) Does every bounded functional on $L^p$ arise this way? 16.6 answers this, using Radon–Nikodym (15.6).

#### Chapter 6. Differentiation

**Core proof path:** 6.1 → 6.2 → 6.3 → 6.6 → 6.9 → 6.11. **Two proofs:** 6.5.

*6A. Lebesgue differentiation*

- **6.1 [Core: the Vitali covering lemma] ★★** From finitely many balls, choose disjoint ones whose threefold enlargements cover the union. Why $3$ is natural and $2$ is not enough.
- **6.2 [Core: the Hardy–Littlewood maximal function] ★★★**
  - (a) The weak-type bound $m\{Mf>\lambda\}\le\frac{3^n}{\lambda}\|f\|_1$.
  - (b) $Mf\notin L^1$ unless $f=0$.
- **6.3 [Core: the Lebesgue differentiation theorem] ★★★** **[I-E24]** For $f\in L^1_{\mathrm{loc}}$, the averages of $|f-f(x)|$ over balls around $x$ tend to $0$ for a.e. $x$ (Lebesgue points). Prove it by **density plus estimate**: it holds for $C_c$, and the maximal inequality passes it to the limit. Name the pattern and compare with 5.5.
- **6.4 [Application: density points] ★★**
  - (a) A measurable set has density $1$ at almost every one of its points.
  - (b) No measurable set has density exactly $1/2$ at every point of an interval.
  - (c) There is a measurable $E\subseteq\mathbb R$ with $0<m(E\cap I)<m(I)$ for every interval $I$; build it from fat Cantor sets.

*6B. Monotone functions and bounded variation*

- **6.5 [Two proofs: monotone functions are differentiable almost everywhere] ★★★**
  - (a) Via the rising sun lemma (F. Riesz).
  - (b) Via the Vitali covering lemma applied to the Dini derivatives.
  - (c) Compare: which proof generalizes to $\mathbb R^n$, and which is one-dimensional.
  - Both proofs end with $\int_a^bf'\le f(b)-f(a)$.
- **6.6 [Core: bounded variation] ★★**
  - (a) Total variation, and the Jordan decomposition into a difference of increasing functions; hence BV functions are differentiable a.e.
  - (b) $x\sin(1/x)$ is not BV, and $x^2\sin(1/x)$ is.
- **6.7 [Application: the Cantor function, again] ★★** It is continuous and increasing, with derivative $0$ a.e., so $\int_0^1c'=0<1$. Locate exactly where the fundamental theorem of calculus fails.

*6C. Absolute continuity and the fundamental theorem*

- **6.8 [Core: absolute continuity] ★★** **[I-E25]**
  - (a) Absolute continuity with explicit quantifiers, compared with uniform continuity: which quantifier is added?
  - (b) AC implies BV, and indefinite integrals are AC.
- **6.9 [Core: the fundamental theorem of calculus for the Lebesgue integral] ★★★** **[I-E25]**
  - (a) For $f\in L^1$, $F(x)=\int_a^xf$ satisfies $F'=f$ a.e. (by 6.3).
  - (b) $F$ is AC iff $F(x)=F(a)+\int_a^xF'$. Show that an AC function with $F'=0$ a.e. is constant, by Vitali (6.1).
- **6.10 [Transfer: differentiable everywhere is not enough] ★★**
  - (a) $x^2\sin(1/x^2)$ is differentiable everywhere, but its derivative is not integrable.
  - (b) If $F$ is differentiable everywhere and $F'\in L^1$, then $F(b)-F(a)=\int_a^bF'$. This part is harder than it looks: the drafting agent rates it ★★★ or marks it Challenge if needed, and records the decision in the ledger.
  - (c) AC functions map null sets to null sets (Lusin's property N); the Cantor function does not.

*6D. Signed measures*

- **6.11 [Core: signed measures and the Hahn decomposition] ★★★** **[I-E26]**
  - (a) Positive, negative and null sets.
  - (b) The Hahn decomposition, by a maximality argument done by hand, with an explicit greedy choice.
  - (c) Uniqueness up to null sets.
- **6.12 [Core: the Jordan decomposition of a measure] ★★** **[I-E26]**
  - (a) $\nu=\nu^+-\nu^-$ with $\nu^\pm$ mutually singular; the total variation $|\nu|$.
  - (b) The relation to 6.6 for Lebesgue–Stieltjes measures.
- **6.13 [Exit: absolutely continuous measures] ★★** **[I-E26]**
  - (a) $\nu\ll\mu$, and the ε–δ form for finite $\nu$.
  - (b) $\nu(E)=\int_Ef\,d\mu$ gives $\nu\ll\mu$.
  - (c) State the Radon–Nikodym theorem precisely, without proof (15.6 proves it two ways), and relate it to 6.9.

## 6. Cited theorems (complete list; everything else is proved)

| Theorem | Used in | Reference |
|---|---|---|
| Zorn's lemma and the well-ordering theorem (as axioms; stated in Topology I's toolkit) | 3.1 (choice of representatives) | any set theory text |
| Sierpiński: under CH, a set $E\subseteq[0,1]^2$ whose iterated integrals both exist and differ | 4.13(c), discussion only | Folland, *Real Analysis*, notes to Ch. 2 |

Before publishing, check the section numbers in these references against the actual books and correct them if needed.

## 7. Imported results and mapping tables

**Imported from Topology I.** These numbers are **provisional** until `topology-1-general/Topology-I-Exports-v1.md` is published. Read that file when it exists; until then use section 8 of the Topology I outline, which gives the provisional numbers below.

| Import | Statement as Book I needs it | Topology I (provisional) | Used in |
|---|---|---|---|
| Topology I, E3 | Urysohn, LCH form: for $K\subseteq U$ ($K$ compact, $U$ open) there is $f\in C_c(X)$, $0\le f\le1$, $f=1$ on $K$, $\operatorname{supp}f\subseteq U$; with the $K\subseteq V\subseteq\overline V\subseteq U$ lemma | 13.1(c), 13.3 | 5.4 |
| Topology I, E4 | Tietze extension, bounded and unbounded | 11.6 | 5.9(b) |
| Topology I, E8 | Exhaustion $K_1\subseteq\operatorname{int}K_2\subseteq\cdots$ for open $\Omega\subseteq\mathbb R^d$, explicit, with every compact set in some $K_n$ | 13.5(b) | 2.5 |
| Topology I, E10 | General Ascoli (Munkres 47.1), with Lemmas A and B | 14.4, 14.5 | 2.2(c) (mention only) |
| Topology I, E11 | Tychonoff's theorem | 9.3 | 2.2(c) (mention only) |

**References to *Nets and Filters*** use its numbers in Topology I, Part II: NF 1.7 → Topology I, 4.7; NF 7.5 → Topology I, 10.5 (from Topology I's numbering map, provisional until published).

**Reader's background (no import needed):** see section 1.

**Mapping to the reader's notes** (for the introduction): open exercises closed here are T2(b), T3, 1.1(d), 2.3, 2.5. Peano is 2.8. Lemmas A and B and the uniform-space lemma are in Topology I.

## 8. Exports to the later analysis books (provisional problem numbers)

The numbers below are **provisional until each part is drafted and edited**. The part editor confirms them in the ledger. **Session AI-3** (the Part A editor) publishes the first version of `Analysis-I-Exports-v1.md` with I-E1 to I-E12. **Session AI-8** (the Part B editor) extends it with I-E13 to I-E26. The format is: Export, Exact statement as proved, Problem number, Hypotheses actually used, Consumed by. After publication the numbers stay stable; any move needs a concordance.

| Export | Provisional location | Consumed by |
|---|---|---|
| I-E1 Completion of a metric space, with its universal property | 1.2 | III.12 |
| I-E2 Contraction mapping theorem (with iterates) | 1.5 | IV.23 |
| I-E3 $C_b(X,Y)$ complete in the sup metric | 1.8 | II.7, III.12 |
| I-E4 Baire category theorem, all forms | 1.10 | III.13 |
| I-E5 Osgood's theorem | 1.15 | III.13 |
| I-E6 Diagonal argument; countable Tychonoff | T2 | III.16 |
| I-E7 Metric Arzelà–Ascoli and its converse | 2.2–2.4 | II.9, III.17, IV.23 |
| I-E8 Ascoli by exhaustion on open $\Omega\subseteq\mathbb R^d$ | 2.5 | II.9 |
| I-E9 Compact sets of functions; integral operators map balls to relatively compact sets | 2.6 | III.17 |
| I-E10 Peano's existence theorem | 2.8 | IV.23 |
| I-E11 Stone–Weierstrass, real and complex | 2.12 | III.18, IV.23, IV.24, IV.25 |
| I-E12 Weierstrass approximation; trigonometric polynomials dense in $C(\mathbb T)$; $C(K)$ separable | 2.13, 2.14 | III.12, III.15, III.18 |
| I-E13 Carathéodory; Lebesgue measure, regularity, uniqueness | 3.6–3.9 | III.16 |
| I-E14 Monotone convergence, Fatou, dominated convergence | 4.3–4.5 | II.10, III, IV |
| I-E15 Differentiation under the integral sign | 4.6 | II.10, IV.19 |
| I-E16 $\Gamma$ on $(0,\infty)$: smooth, $\Gamma(s+1)=s\Gamma(s)$ | 4.7(b) | II.10 |
| I-E17 Tonelli and Fubini | 4.12 | II, III, IV |
| I-E18 The Gaussian integral; Beta–Gamma | 4.14(a), (c) | II.10, III.18, IV.19 |
| I-E19 Convolution on $L^1$ | 4.15 | III.18 |
| I-E20 Hölder, Minkowski, Riesz–Fischer (with a.e. subsequence) | 5.1, 5.2 | III |
| I-E21 Density in $L^p$; continuity of translation; approximate identities | 5.4–5.6 | II.11, III.15, III.18 |
| I-E22 Modes of convergence; Egorov | 5.7, 5.8 | III (optional) |
| I-E23 Hölder gives functionals whose norm is the $L^q$ norm of $g$ | 5.12 | III.16 |
| I-E24 Lebesgue differentiation theorem | 6.3 | III.15, III.18 |
| I-E25 Absolute continuity; the FTC for Lebesgue integrals | 6.8, 6.9 | III.15 |
| I-E26 Hahn and Jordan decompositions; absolutely continuous measures | 6.11–6.13 | III.15, III.16 |

Consumers are written as Book.Chapter with series chapter numbers; for example, II.9 is Book II, Chapter 9.

## 9. Drafting procedure and standing instructions for every agent (all four analysis books)

**Pipeline, per book.** One chapter per drafting session, in order; an editor pass after each part; solutions in batches of 2–3 chapters; an errata pass on each part; final assembly. The exact prompt and attachment list for each session are in `analysis/Analysis-Agent-Prompts-v1.md`.

**Order between books.**
- Book II may start once Book I, Part A is edited (session AI-3).
- Book III needs Book I complete (AI-8) and Book II, Part C (AII-3).
- Book IV needs Books I–III edited.
- Topology numbers may be provisional when a book starts. Editors replace them with confirmed numbers once the topology exports tables exist.

**The ledger.** Each book has a ledger, `Analysis-Through-Problems-N-Ledger-v1.md`, which is the shared memory between sessions. Every drafting, editing and errata agent reads it first and returns an updated copy with:
- **Problem register:** every problem, prerequisite problem and exit, with its number, anchor, label, stars, a one-line statement, and whether it is drafted, edited or reviewed.
- **Definitions register:** each term and where it was first defined.
- **Notation register.**
- **Imports:** each imported result, with its provisional and confirmed numbers.
- **Exports:** each export with its confirmed problem number.
- **Forward references:** each promise ("proved in 15.6") and whether it has been delivered.
- **Choice log.**
- **Changes to the outline:** every deviation from the outline, with a one-line reason.
- **Open questions** for the author.

Solutions agents read the ledger but do not return it. They record errata in their own errata file, which the errata session applies.

**Rules for chapter agents.**
1. Read this section, sections 2–3 of this file, your book's outline (your chapter's entry and sections 1–4 and 6–8), the style guide v3 (sections 3–6 and 10), the ledger, and the finished chapters your chapter depends on.
2. Draft the chapter in the house format. **Statements are guided proofs** (style guide §6): name the construction and the key step.
   - Put a **Bridge** before each ★★★ Core problem, and a **Worked example** where one helps. Use concrete test cases.
   - Every Two proofs problem says what each proof used: completeness, compactness, connectedness, linearity, choice, a metric.
   - Name the pattern (section 3) wherever an argument instantiates one.
3. **Check the mathematics as you write.** For each problem, privately sketch a proof, and make sure every guided step works and every hypothesis is needed or harmless. If the outline's statement is wrong or too weak, fix it and record the change in the ledger.
4. **Every theorem with several hypotheses gets a part asking which are needed**, with a counterexample for each one dropped. Where quantifier order carries the content (uniform continuity, equicontinuity, uniform integrability, absolute continuity), write the quantifiers out and ask what swapping two of them changes.
5. Define every term before use, or point to where it was defined. Use only:
   - earlier problems and the toolkit;
   - the imports in your book's outline and ledger;
   - the reader's background (section 1 of this file).

   Anything else becomes a prerequisite problem. Do not silently redefine a term from an earlier chapter or book.
6. Insert problems where they belong and renumber within your chapter only. Never renumber another chapter. Keep every export at least in the form its outline states.
7. **Do not write solutions.** Produce a short *solutions-needed* list for your chapter, with anything a solutions agent should know: intended proof routes, delicate points, and which parts are designed to fail.
8. Run the checks of style guide §10 on your chapter, and `python3 shared/check.py` if you can: anchors, links, consecutive numbering, stars, Theorem (cited) entries, and no "simply", "clearly" or "it is easy to see".
9. Return three files: `Analysis-Through-Problems-N-ChCC-v1.md` (N the book's roman numeral, CC the two-digit series chapter number), the updated ledger, and `Analysis-Through-Problems-N-ChCC-Notes-v1.md` (the solutions-needed list, outline changes, open questions).
10. Depth matters more than speed; take the space you need.

**Rules for editor agents (one per part).**
- Read the whole part and the ledger.
- Make voice, depth and star calibration uniform across the part. Remove duplicated material, and fill any definition gaps.
- Verify every cross-reference and forward promise. Confirm export numbers in the ledger and publish or extend the book's exports table as the prompt says.
- Replace provisional topology and analysis numbers with confirmed ones wherever the corresponding exports table now exists in the repository.
- Do **not** renumber unless something is genuinely out of place; if you must, write a concordance into the ledger.
- Return the merged part file `Analysis-Through-Problems-N-PartX-v1.md`, the updated ledger, and an editor's report.

**Rules for errata agents.**
- Verify each erratum found by the solutions agents, and reject it with a reason if it is mistaken.
- Apply the valid ones to the part file with the smallest change that keeps the problem correct and well guided, without renumbering. Bring the affected solutions entries into line.
- If an export's statement changes, update the exports table and flag it in the report, because later books cite it.
- Return the corrected part, the corrected solutions files, the updated ledger, and a report saying, for each erratum, whether it was accepted and whether the statement changed.

**Final assembly.**
- Write the front matter (section 4) and back matter, including Imported results, the Pattern atlas, the Notation index and Cited theorems.
- Concatenate the parts into `Analysis-Through-Problems-N-v1.md`. Insert the raw LaTeX line `\part{…}` before each part, and add a Prerequisites line to each Book IV chapter.
- Publish the final `Analysis-N-Exports-v1.md`.
- Concatenate the solutions batches into `Analysis-Through-Problems-N-Hints-and-Solutions-v1.md`.
- Build the book, workbook and solutions PDFs with the style guide pipeline (`shared/build.py`, `shared/header.tex`), using `\doctitleshort{Analysis Through Problems N}`.
- Run all checks and look at sample pages.

## 10. Solutions

Solutions are **not** written by drafting agents. Separate agents write them in batches of 2–3 chapters, in the format of the style guide §7, plus these rules:
- the file starts with `## Chapter C`;
- each entry has a *Hint:* (one to three sentences pointing at the key step) and a condensed *Solution:*, with every key estimate displayed;
- Two proofs entries give *Proof (a):*, *Proof (b):* and *Comparison:*, and Challenge parts get an *Outline:*.

**Coverage:** every ★★ and ★★★ problem, every Two proofs problem, every prerequisite problem and every toolkit problem. A ★ problem may get a one-line note.

A solutions agent that finds a false statement, a missing hypothesis, a guided step that does not work, a misleading hint, an out-of-order use or a clearly wrong star rating **does not paper over it**. It records an erratum in `Analysis-Through-Problems-N-Errata-Sk-v1.md`, with:
- the location and the problem;
- a proposed fix;
- whether the fix changes the statement;
- its confidence (certain, likely, or worth a second look).

It then writes the solution for the corrected statement, marked "(depends on erratum #k)". For every counterexample part, it verifies the counterexample by explicit computation, not by assertion.

## 11. Decisions (settled with the author)

1. **Four books**, with chapters numbered continuously (I: 1–6, II: 7–11, III: 12–18, IV: 19–26).
2. **Full Lebesgue theory** in Book I, Part B, because Book III needs $L^p$.
3. **Book II takes over the author's *Road to Modular Forms* problem list** (`analysis/sources/Road-to-Modular-Forms.pdf`), Parts 0–2. Book IV, Chapters 19–22 continue the road to modular forms.
4. **Topology** comes from *Topology Through Problems* I and II: E1–E15 from Volume I, E16–E22 from Volume II. These are imported by number, not re-proved. *Nets and Filters* is cited by its Topology I numbers.
5. **Part A picks up from the reader's notes**, and closes their open exercises. The reader has proved metric Ascoli twice, so 2.2 is a review problem.
6. **Pipeline:** fresh agents, one chapter per drafting session; separate solutions agents who record errata; an editor and an errata pass per part. Drafting agents never write solutions.
