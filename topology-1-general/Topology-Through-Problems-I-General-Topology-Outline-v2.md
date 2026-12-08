# *Topology Through Problems, Volume I: General Topology*: outline and drafting brief (v2)

*For the agents drafting Volume I. This file fixes the scope, structure, every chapter and problem, the integration of* Nets and Filters, *the exports promised to the analysis series, and the drafting procedure. Format, labels, stars, anchors, workbook and build pipeline follow the* Category Theory Through Problems *Style Guide (v3), sections 3–10, except where this file says otherwise. Solutions are written by separate agents (section 10). Agent prompts and attachment lists are in* `Topology-Through-Problems-Agent-Prompts-v1.md`.

**What v2 changed.** v1 planned one book. v2 splits it into **two volumes**:

- **Volume I** (this file) covers general topology: the toolkit and Parts I–III, Chapters 1–16. Chapter and problem numbers are unchanged from v1.
- **Volume II** covers algebraic topology at the level of Hatcher, Chapters 0–4, and the homotopy-theory chapter of Bredon, including Steenrod squares. It has its own outline, `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`. The algebraic exports E16–E22 now belong to Volume II.

---

## 1. What the book is

**Title:** *Topology Through Problems, Volume I: General Topology*. **Subtitle:** *A problem book with nets and filters*. **Edition:** first edition (v1).

**Role in the series.** Volume I is the **canonical home** for point-set topology in the series, which consists of the category theory book, the geometry book, Analysis I–IV, and Topology Volumes I–II. The analysis books import its results by problem number and do not re-prove them; Volume II imports it the same way. It **re-proves** the general topology in *Nets and Filters* (all of it, as Part II) and in *Category Theory Through Problems* (the point-set prerequisites of 12B and 12E, and 12.15), and its introduction contains a mapping table to both (section 7).

**Thesis.** Compactness, convergence and continuity are best understood when one has the right language for them. Sequences suffice for metric spaces and fail in general. Nets and filters repair this, and Part II makes "the right language" precise by proving each theorem in more than one language and comparing the proofs. Parts I and III show what the classical theorems (Urysohn, Tietze, metrization, Ascoli, Stone–Čech) need and what each hypothesis buys.

**Signature devices.** **Three proofs** (traditional, nets, filters), inherited from *Nets and Filters*. **Two proofs** problems elsewhere, in the series format: (a) Traditional, (b) a second method named in the header, (c) Compare. Be honest about where the second proof is worse.

**Reader and background** (from the requirements file):
- The reader has done much of Munkres Chapters 1–4, but has forgotten Urysohn, metrization and most of Munkres Chapter 6.
- They have proved metric Arzelà–Ascoli three ways and know the compact-open topology for compact $X$.
- They are learning nets and filters from *Nets and Filters* and like that book.

Assumed: proofs, sets and functions, real analysis ($\varepsilon$–$\delta$, completeness of $\mathbb R$), metric spaces, elementary linear algebra. Everything else is built as problems; anything that cannot be is a **Theorem (cited)**.

**Size target.** An opening toolkit plus 16 chapters: about 115–125 numbered problems (116 planned), about 1,900–2,200 lines of markdown.
## 2. Conventions (shared with the analysis series; state them in "How to use this book")

- **Compact** does not include Hausdorff. **LCH** means locally compact Hausdorff, with *locally compact* meaning every point has a compact neighborhood.
- A **neighborhood** of $x$ is any set containing an open set containing $x$.
- $\mathbb N=\{1,2,3,\dots\}$.
- **Closed ball:** $\overline B(x,r)=\{y:d(x,y)\le r\}$, which is not the closure of the open ball in general (Problem 1.4).
- **Paths** (used in Volume II, stated here for the record): $\alpha\cdot\beta$ means *$\alpha$ first, then $\beta$*.
- **Choice** is assumed, as Zorn's lemma and the well-ordering theorem; **flag every use**, as *Nets and Filters* does. Keep a list of choice uses in the introduction.
- US spelling. Mathematics in LaTeX with `$...$` and `$$...$$`, standard amsmath/amssymb only.
- "Filter" means proper filter. Subnets follow Kelley's convention (*Nets and Filters*, Part 4).

## 3. Labels, numbering, anchors

As in the style guide, sections 4 and 10: problem headers `**Problem C.N [Label: title] ★★**`, lettered parts as bullets `- **(a)** …`, unnumbered prerequisite problems, anchors `problem-C-N`, `prep-<slug>`, `toolkit-<slug>`, `chapter-N` (`chapter-0` for the toolkit), and `section-9a`, `section-9b`, `section-10b` for lettered sections. **Every problem gets a star rating.**

**Label vocabulary:** the style guide's labels (Core, Transfer, Two proofs, Application, Extension, unlabeled), plus:

| Label | Meaning |
|---|---|
| **Three proofs** | Parts labeled *Traditional*, *Nets*, *Filters* (in any order), followed by a comparison part |
| **Four proofs (I)–(IV)** | Only for Tychonoff, 9.1–9.4: four problems, each giving one proof; 9.4 ends with the comparison |

A part that was marked ★ in *Nets and Filters* (meaning harder) gets the tag `*(Harder.)*`. Challenge prerequisites use `(Challenge ★★★)` as in the style guide.

**Chapter skeleton:** `## Core proof path` (linked bullets plus a **Two proofs:** or **Three proofs:** bullet), then a **Definitions** paragraph, a **Worked example** where useful, and the problems with bridges, background and prerequisite problems. Each chapter ends with an **Exit** problem.

## 4. Structure

**Front matter:**
- **Introduction:** goal; role in the series; Three proofs and Two proofs with a miniature example; labels; difficulty; roadmap by part; running examples; mapping tables to *Nets and Filters* and to the category theory book; list of choice uses; prerequisite index.
- **How to use this book:** background and conventions.
- **Reading routes.**
- **Contents.**

**Back matter:** Cited theorems, Pattern atlas, Notation index, Exports (a short table pointing to `Topology-I-Exports-v1.md`), Further reading.

**Running examples** (traced in the introduction):
1. **The cube $\{0,1\}^I$ and the long line $[0,\omega_1]$:** where sequences fail (4.1, 4.6); compactness three ways (7.8, 7.10); Tychonoff (Ch. 9); non-metrizability (12.1).
2. **$\beta\mathbb N$:** ultrafilters as points (9.6–9.11); Stone–Čech (15.2–15.5); $C(\beta\mathbb N)\cong\ell^\infty$ (15.4).
3. **The Sorgenfrey line:** countability (3.7(c)); normal but with a non-normal square (11.2(d), 11.3); not metrizable (12.2).
4. **The Hilbert cube $[0,1]^{\mathbb N}$:** product convergence (6.6); metrizable (12.1); compact two ways (12.4); the universal home of compact metric spaces (12.2–12.3).
The circle and $\mathbb{RP}^n$ (3.8, 3.9) are introduced here as quotients and cell complexes and become Volume II's running examples.

**Parts:**
- **Part I. Spaces and maps:** Chapters 1–3.
- **Part II. Nets and filters:** Chapters 4–10, *Nets and Filters* Parts 1–7 and the Epilogue.
- **Part III. Separation, metrization, and function spaces:** Chapters 11–16.

## 5. Chapter-by-chapter outline

Notation in the lists below: **[E*n*]** marks a required export (section 8); *(NF x.y)* and *(CT x.y)* name source problems. The statements given here are the content each problem must carry. Wording, bridges and worked examples are for the drafting agent.

### Opening toolkit. Sets, choice, and well-ordering

State Zorn's lemma and the well-ordering theorem (both assumed). These problems are *Nets and Filters* Part 0's set theory.

- **T1 [A first use of Zorn's lemma] ★**: every vector space has a basis; check the chain condition, including the empty chain. *(NF 0.4)*
- **T2 [Countable unions and where choice enters] ★**: a countable union of countable sets is countable; identify the choices. *(NF 0.3)*
- **T3 [The first uncountable ordinal] ★★**: successors and no infinite decreasing sequences in a well-order; construct $[0,\omega_1)$; no greatest element; countable subsets have strict upper bounds and suprema; define $[0,\omega_1]$. *(NF 0.5)*

### Part I. Spaces and maps

#### Chapter 1. Topologies and continuous maps

**Definitions:** topology, open and closed sets, basis, subbasis, neighborhood, closure, interior, boundary, dense, continuity, homeomorphism, T1, Hausdorff, metric topology, open ball, closed ball.

- **1.1 [Core: bases and subbases] ★**
  - (a) The basis criterion.
  - (b) A subbasis generates a topology through finite intersections; the empty intersection is $X$.
  - (c) Comparing two topologies through their bases.
- **1.2 [Core: closure, interior, boundary] ★**
  - (a) The closure is the intersection of the closed supersets and also the set of points whose every neighborhood meets $A$.
  - (b) Interior and boundary.
  - (c) Closure of a finite union, and the failure for intersections.
  - (d) Dense sets.
- **1.3 [Core: continuity in five forms] ★**
  - (a) Preimages of open sets, of closed sets, of subbasic sets; $f(\overline A)\subseteq\overline{f(A)}$; continuity at every point.
  - (b) A continuous bijection that is not a homeomorphism: $[0,1)\to S^1$.
- **1.4 [Transfer: closed balls and closures of open balls] ★★**
  - (a) $\overline{B(x,r)}\subseteq\overline B(x,r)$.
  - (b) Equality in a normed space.
  - (c) Strict inclusion for the discrete metric, and for $\{0\}\cup[1,2]\subseteq\mathbb R$.
  - (d) Equivalent metrics; $\min(d,1)$ gives the same topology.
- **1.5 [Core: order topologies] ★**
  - (a) The order topology is a Hausdorff topology. *(NF 0.6(a))*
  - (b) The well-ordered case: $\{0\}$ and the intervals $(a,c]$ are open, and they form a neighborhood base at $c$. *(NF 0.6(b))*
  - (c) On $\mathbb R$ the order topology is the metric topology.
- **1.6 [Core: T1 and Hausdorff] ★**
  - (a) Limits of sequences are unique in a Hausdorff space.
  - (b) A finite T1 space is discrete.
  - (c) The cofinite topology is T1 but not Hausdorff.
  - (d) $X$ is Hausdorff iff the diagonal is closed in $X\times X$ (forward reference to the product topology, 2.2).
- **Exit.** Which of the properties in this chapter are preserved by homeomorphisms, which by continuous bijections, and which by neither?

#### Chapter 2. Making new spaces

- **2.1 [Core: initial topologies] ★★** **[E12, first half]**
  - (a) The coarsest topology making a family $f_i:X\to Y_i$ continuous; subbasis $f_i^{-1}(V)$.
  - (b) **Universal property:** $g:Z\to X$ is continuous iff every $f_i\circ g$ is.
  - (c) Transitivity (an initial topology of initial topologies).
  - (d) Subspace and product topologies as special cases; the restriction of a map to a subspace.
  - (e) Forward reference: nets and filters converge iff their images do (6.7) **[E12, second half]**.
- **2.2 [Core: products] ★** *(NF 0.1)*
  - (a) The finite-coordinate basis.
  - (b) The projections are continuous and open.
  - (c) Maps into a product.
  - (d) The box topology compared on $\mathbb R^{\mathbb N}$: the diagonal map $t\mapsto(t,t,\dots)$ is continuous into the product topology but not into the box topology.
  - (e) A product of Hausdorff spaces is Hausdorff; $\overline{\prod A_i}=\prod\overline{A_i}$.
- **2.3 [Core: final topologies and quotients] ★★**
  - (a) The finest topology making a family $Y_i\to X$ continuous, and its universal property.
  - (b) Quotient maps; saturated open sets.
  - (c) Open or closed continuous surjections are quotient maps.
  - (d) Composites of quotient maps are quotient maps, but restrictions to subspaces need not be.
  - (e) Disjoint unions.
- **2.4 [Transfer: quotients that misbehave] ★★**
  - (a) $\mathbb R/\mathbb Q$ is indiscrete.
  - (b) The line with two origins is not Hausdorff, although it is locally homeomorphic to $\mathbb R$.
  - (c) $q\times 1_{\mathbb Q}$ need not be a quotient map. State only, with a pointer to CT 8.8(c) and to 14.3, where it holds for an LCH factor.
- **2.5 [Core: gluing as a pushout] ★★**
  - (a) Adjunction spaces $X\cup_f Y$ along $f:A\to X$ with $A\subseteq Y$ closed.
  - (b) Their universal property.
  - (c) Gluing two copies of $[0,1]$ at an endpoint gives $[0,2]$ (compare CT 4.2(d)).
- **Exit.** Why are initial topologies used for maps *into* a space and final topologies for maps *out of* one? Relate this to the category theory book's limits and colimits.

#### Chapter 3. Connectedness, compactness, countability

- **3.1 [Core: connectedness] ★**
  - (a) Continuous images and closures of connected sets are connected; unions of connected sets sharing a point are connected.
  - (b) Arbitrary products of connected spaces are connected.
  - (c) Intervals in $\mathbb R$ are connected (a supremum argument).
  - (d) The intermediate value theorem.
- **3.2 [Core: components and path components] ★★** **[E13, second half]**
  - (a) Components are closed; path components need not be closed.
  - (b) The topologist's sine curve is connected but not path-connected.
  - (c) **In a locally path-connected space, components are open and equal the path components.**
  - (d) $\pi_0$ as a functor to sets.
- **3.3 [Application: polygonal paths] ★** **[E13, first half]**
  - (a) **An open connected subset of $\mathbb R^n$ (or of a normed space) is polygonally path-connected:** the points reachable by polygonal paths form a set that is open and closed.
  - (b) The same with axis-parallel segments.
- **3.4 [Core: compactness basics] ★** *(NF 0.2)*
  - (a) Closed subsets of compact spaces are compact; compact subsets of Hausdorff spaces are closed; continuous images of compact spaces are compact.
  - (b) A point and a closed set in a compact Hausdorff space have neighborhoods with $y\in O\subseteq\overline O\subseteq V$ *(NF 0.2(d))*.
  - (c) A continuous bijection from a compact space onto a Hausdorff space is a homeomorphism.
  - (d) The extreme value theorem.
- **3.5 [Core: the tube lemma, finite products, Heine–Borel] ★★** This is the traditional proof that Part II revisits (7.5, 7.10, 9.1).
  - (a) The tube lemma.
  - (b) $X\times K$ is compact for compact $X$ and $K$, and so is every finite product.
  - (c) $[0,1]$ is compact, by the supremum argument.
  - (d) Heine–Borel in $\mathbb R^n$.
- **3.6 [Core: compactness in metric spaces] ★★★**
  - (a) The Lebesgue number lemma (compare the CT prerequisite in 12B).
  - (b) Uniform continuity on a compact metric space.
  - (c) For metric spaces, compact $\Leftrightarrow$ sequentially compact $\Leftrightarrow$ complete and totally bounded. Name the choices made.
  - (d) Contrast with 7.8 and 9.10: neither implication holds in general.
- **3.7 [Core: countability axioms] ★★**
  - (a) First and second countability, separability, the Lindelöf property; second countable implies separable and Lindelöf.
  - (b) For metric spaces, these three are equivalent.
  - (c) The Sorgenfrey line is first countable, separable and Lindelöf but not second countable (kept for 11.3).
- **3.8 [Application: recognizing quotients by compactness] ★★**
  - (a) $[0,1]/\{0\sim1\}\cong S^1$.
  - (b) $D^n/S^{n-1}\cong S^n$.
  - (c) The square with opposite sides identified is $\cong S^1\times S^1$.
  - (d) $\mathbb{RP}^n=S^n/\{\pm1\}$ is compact Hausdorff, and $\mathbb{RP}^1\cong S^1$.
  - Use 3.4(c) in each case.
- **3.9 [Core: cell complexes] ★★**
  - (a) Attaching an $n$-cell as a pushout $X\cup_\varphi D^n$, and finite CW complexes.
  - (b) Cell structures on $S^n$ (two cells), $S^1\times S^1$, the closed orientable surface of genus $g$, and $\mathbb{RP}^n$ (one cell in each dimension).
  - (c) A finite CW complex is compact.
  - (d) It is Hausdorff. *(Since the errata pass on Parts I–II, the book's 3.9(e) proves this directly, by attaching cells to a Hausdorff space and inducting on skeleta; 11.8(b) is a second proof.)*
  - (e) Characteristic maps, and the closure of a cell.
- **Exit.** List the properties from Chapters 1–3 that a sequence-based argument proved. Which of those proofs need a metric? Part II asks what replaces sequences when there is no metric.

### Part II. Nets and filters (*Nets and Filters*, integrated)

**Integration rule.** Keep the text, order, examples and thesis of *Nets and Filters* intact: the reader likes this book and is learning from it. The only changes are these:

- (i) renumbering by the table below;
- (ii) house formatting: problem headers, bulleted lettered parts, anchors and stars;
- (iii) *Nets and Filters*' Introduction becomes a section **"Why nets and filters"** at the start of Chapter 4, keeping the five senses, the three-proofs table (renumbered), the dictionary, the suggested short course and the list of choice uses;
- (iv) every Part ends in a "Checkpoint"; keep each one and add a one-line **Exit**;
- (v) the places where Part I already proved something become "recall and compare" (see the edits table).

**Numbering map** (*Nets and Filters* → this book):

| NF | Here | NF | Here | NF | Here |
|---|---|---|---|---|---|
| 0.1 | 2.2 | 2.1–2.5 | 5.1–5.5 | 6.1–6.11 | 9.1–9.11 |
| 0.2 | 3.4 | 3.1–3.7 | 6.1–6.7 | 7.1–7.5 | 10.1–10.5 |
| 0.3 | T2 | 4.1–4.10 | 7.1–7.10 | E.1–E.3 | 10.6–10.8 |
| 0.4 | T1 | 5.1–5.8 | 8.1–8.8 | | |
| 0.5 | T3 | 1.1–1.7 | 4.1–4.7 | | |
| 0.6 | 1.5 | | | | |

So *Nets and Filters* Part $p$ (for $p=1,\dots,7$) becomes Chapter $p+3$ with the same problem order. Every cross-reference inside the text must be renumbered, for example "4.3 and 5.6" → "7.3 and 8.6", "0.2(d)" → "3.4(d)" and "0.5, 0.6" → "T3, 1.5". Check the text by hand after any scripted renumbering: decimals in mathematics could be caught by mistake.

**Chapters:**

| Chapter | Title | Source |
|---|---|---|
| 4 | Sequences miss points | NF Part 1 |
| 5 | The information a net carries | NF Part 2 |
| 6 | Topology in filter language | NF Part 3 |
| 7 | Clustering, subnets, and compactness | NF Part 4 |
| 8 | Ultrafilters and universal nets | NF Part 5 |
| 9 | Tychonoff's theorem and ultrafilters as points | NF Part 6 (sections 9A and 9B) |
| 10 | Beyond topology | NF Part 7, plus section 10B "What each language is for" (the Epilogue, as 10.6–10.8) |

**Labels and stars** (by *Nets and Filters* number; the new number follows from the map):

| NF | Label: title | ★ | | NF | Label: title | ★ |
|---|---|---|---|---|---|---|
| 1.1 | Core: where sequences fail | ★ | | 4.6 | Extension: closed projections force compactness | ★★★ |
| 1.2 | Core: nets detect closure | ★★ | | 4.7 | Three proofs: continuous images | ★★ |
| 1.3 | Core: nets detect continuity | ★ | | 4.8 | Transfer: sequentially compact but not compact | ★★★ |
| 1.4 | Transfer: a sequence test gives the wrong answer | ★★ | | 4.9 | Three proofs: classical compactness facts | ★★ |
| 1.5 | Core: where sequences suffice | ★ | | 4.10 | Three proofs: the unit interval | ★★ |
| 1.6 | Transfer: a point at the end of a long line | ★★ | | 5.1 | Core: the dichotomy | ★ |
| 1.7 | Transfer: unordered sums | ★★ | | 5.2 | Core: pushforwards, ultranets, and limits | ★★ |
| 2.1 | Core: bases and tails | ★ | | 5.3 | Core: the ultrafilter lemma | ★★ |
| 2.2 | Application: same filter, different nets | ★ | | 5.4 | Core: ultrafilters see everything | ★★ |
| 2.3 | Application: same limits, different filters | ★ | | 5.5 | Core: compactness via ultrafilters | ★ |
| 2.4 | Core: every filter is exactly a tail filter | ★★ | | 5.6 | Core: every net has a universal subnet | ★★★ |
| 2.5 | Extension: a set's worth of nets | ★★ (lowered from ★★★ by the author's decision of 2026-12-08, §11 item 7) | | 5.7 | Transfer: ultrafilters as two-valued measures | ★★ |
| 3.1 | Core: recover the topology | ★ | | 5.8 | Transfer: ultralimits | ★★★ |
| 3.2 | Core: pushforward and continuity | ★ | | 6.1 | Four proofs (I): the tube lemma | ★ |
| 3.3 | Transfer: limits in analysis are filter limits | ★★ | | 6.2 | Four proofs (II): Alexander's subbase lemma | ★★★ |
| 3.4 | Core: closure | ★ | | 6.3 | Core and Four proofs (III): ultrafilters | ★★ |
| 3.5 | Core: uniqueness and separation | ★★ | | 6.4 | Four proofs (IV): universal nets | ★★ |
| 3.6 | Core: product convergence | ★★ | | 6.5 | Extension: Tychonoff implies choice | ★★★ |
| 3.7 | Three proofs and Core: initial topologies | ★★ | | 6.6 | Core: topology and the original points | ★ |
| 4.1 | Core: clustering is possible refinement | ★★ | | 6.7 | Core: an ultrafilter of ultrafilters | ★★ |
| 4.2 | Core: from frequent visits to a convergent subnet | ★★ | | 6.8 | Two proofs: $\beta D$ inside a cube | ★★★ |
| 4.3 | Core: subnets are refinements | ★★★ | | 6.9 | Core: the extension property | ★★ |
| 4.4 | Core: four faces of compactness | ★★ | | 6.10 | Transfer: compact but not sequentially compact | ★★ |
| 4.5 | Three proofs: closed projections | ★★ | | 6.11 | Transfer: ultralimits as extensions | ★★★ |
| 7.1 | Core: Cauchy filters | ★ | | 7.4 | Core: from convergence to topology | ★★ |
| 7.2 | Core: completeness | ★★ | | 7.5 | Extension: almost-everywhere convergence is not topological | ★★★ |
| 7.3 | Transfer: Riemann sums as a net | ★★ | | E.1–E.3 | the dictionary ★, the proof ledger ★★, nets are not redundant ★★ | |

**Edits where Part I already proved the traditional result:**

| NF item | New wording |
|---|---|
| 4.5(c) | "Recall the tube lemma (3.5(a)) and use it to show that $X\setminus\pi_X(C)$ is open." |
| 4.10(a) | "Traditional proof: reread 3.5(c)." Keep the comparison. |
| 6.1(a)–(b) | Point back to 3.5(b); the content of 9.1 is the comparison (c). |
| 0.2 references in 4.9 | → 3.4 |

**Exports from Part II:**
- **[E11]** Tychonoff's theorem: 9.3, with 9.1–9.4 as the full set.
- **[E12, second half]** 6.7(a): nets and filters converge in an initial topology iff their images do.
- Cauchy filters (10.1–10.2) feed Chapter 16.

**Core proof path for Part II:** 4.2, 4.3, 4.5, 5.4, 6.1, 6.2, 6.6, 6.7, 7.1, 7.3, 7.4, 8.1–8.3, 8.5, 8.6, 9.3, 9.6, 9.7, 9.9, 10.1, 10.2, 10.4. Keep *Nets and Filters*' instruction that 7.3 and 8.6 (its 4.3 and 5.6) carry the main argument.

### Part III. Separation, metrization, and function spaces

#### Chapter 11. Separation axioms and Urysohn's lemma

**Definitions:** T1, Hausdorff, regular (T1, and points separated from closed sets), normal (T1, and closed sets separated), completely regular (Tychonoff).

- **11.1 [Core: how separation axioms behave] ★★**
  - (a) Subspaces and products of Hausdorff (or regular) spaces are Hausdorff (or regular).
  - (b) $X$ is regular iff every neighborhood of a point contains a closed neighborhood; $X$ is normal iff for every closed $A$ inside an open $U$ there is an open $V$ with $A\subseteq V\subseteq\overline V\subseteq U$.
- **11.2 [Core: which spaces are normal] ★★** **[E1]**
  - (a) **Metric spaces are normal**, by the function $d(x,A)/(d(x,A)+d(x,B))$.
  - (b) **Compact Hausdorff spaces are normal** (CT 12E prerequisite (a)).
  - (c) Regular Lindelöf spaces are normal.
  - (d) Hence the Sorgenfrey line is normal.
- **11.3 [Extension: products need not be normal] ★★★** The Sorgenfrey plane is not normal, by Jones's lemma: in a separable normal space a closed discrete subset $D$ satisfies $2^{|D|}\le2^{\aleph_0}$. Apply this to the antidiagonal. Flag the use of $2^{\mathfrak c}>\mathfrak c$.
- **Bridge:** the dyadic rationals in $[0,1]$, constructed level by level; why only countably many choices are needed.
- **11.4 [Core: Urysohn's lemma] ★★★** **[E2]** In a normal space, disjoint closed sets $A,B$ admit a continuous $f:X\to[0,1]$ with $f=0$ on $A$ and $f=1$ on $B$.
  - (a) The open sets $U_r$, indexed by the dyadic rationals.
  - (b) $f=\inf\{r:x\in U_r\}$.
  - (c) Continuity.
  - (d) Where choice enters (dependent choices).
  - (e) Conversely, Urysohn functions characterize normality.
- **11.5 [Two proofs: Urysohn's lemma for metric spaces] ★★** (a) Traditional: from 11.4. (b) Explicit: the distance formula of 11.2(a). (c) Compare: choice, Lipschitz bounds, and which proof generalizes.
- **11.6 [Core: the Tietze extension theorem] ★★★** **[E4]**
  - (a) The bounded case: a continuous $f:A\to[-1,1]$ on a closed $A$ extends with the same bound, by the $\tfrac13,\tfrac23$ approximation series and uniform convergence.
  - (b) The unbounded case: extend $f:A\to\mathbb R$, via $(-1,1)\cong\mathbb R$ and a correction with an Urysohn function on $g^{-1}(\{\pm1\})$.
  - (c) Tietze characterizes normality.
- **11.7 [Core: completely regular spaces and the cube] ★★**
  - (a) Subspaces and products of completely regular spaces are completely regular; LCH spaces are completely regular (forward reference to 13.3).
  - (b) **Embedding theorem:** a Tychonoff space embeds in $[0,1]^{C(X,[0,1])}$ (CT 12E prerequisite (d)).
  - (c) Completely regular = subspace of a compact Hausdorff space.
- **11.8 [Application: quotients by closed relations] ★★**
  - (a) A quotient of a compact Hausdorff space by a closed equivalence relation is Hausdorff: use normality and the fact that the quotient map is closed.
  - (b) **A second proof, through normality,** that finite CW complexes are Hausdorff (the book's 3.9(e) already proves it directly) and that $\mathbb{RP}^n$ is Hausdorff (compare 3.8(d)). Induct on skeleta: if $X^{k-1}$ is compact Hausdorff, the relation on $X^{k-1}\sqcup\bigsqcup_jD^k$ that attaches the cells is closed (it is built from the graph of $\varphi$ and $(\varphi\times\varphi)^{-1}(\Delta)$), so (a) applies. End with a short comparison with 3.9(e): the direct proof uses only the Hausdorff property of the previous skeleton and the radial geometry of the disk, and works for cells attached to any Hausdorff space; this proof needs compactness (for normality and a closed quotient map) but no geometry, and works for every closed equivalence relation on a compact Hausdorff space. Do not present (b) as completing 3.9; 3.9(e) and 3.8(d) already point here for a second proof (author's decision of 2026-12-08, §11 item 7).
- **Exit.** Which of the separation properties are preserved by continuous closed surjections? (Normality is; the Hausdorff property is not.)

#### Chapter 12. Metrization and paracompactness

- **12.1 [Core: countable products of metric spaces] ★★**
  - (a) $D(x,y)=\sup_n\min(d_n(x_n,y_n),1)/n$ induces the product topology on $\prod_{n\in\mathbb N}X_n$.
  - (b) The Hilbert cube $[0,1]^{\mathbb N}$.
  - (c) Uncountable products of nontrivial spaces are not metrizable (4.5(e)).
- **12.2 [Core: Urysohn's metrization theorem] ★★★** **[E6]** A second countable regular space is metrizable.
  - (a) It is normal (11.2(c)).
  - (b) Countably many Urysohn functions separate points from closed sets: use pairs of basic sets with $\overline{B_n}\subseteq B_m$.
  - (c) The resulting map into $[0,1]^{\mathbb N}$ is an embedding.
- **12.3 [Core: compact metrizable spaces] ★★** **[E6 corollary]**
  - (a) **A compact Hausdorff space is metrizable iff it is second countable.**
  - (b) A Hausdorff continuous image of a compact metric space is metrizable.
  - (c) $\{0,1\}^{\mathbb N}$ and $[0,1]^{\mathbb N}$ are metrizable, but $\{0,1\}^{\mathbb R}$ is not.
- **12.4 [Two proofs: the Hilbert cube is compact] ★★** (a) Tychonoff (9.3). (b) A diagonal argument for sequential compactness, plus 3.6(c). (c) Compare: which proof generalizes to uncountable products, and which uses less choice?
- **12.5 [Core: paracompactness and partitions of unity] ★★★**
  - (a) Locally finite families; paracompact spaces.
  - (b) Paracompact Hausdorff spaces are regular, and then normal.
  - (c) The shrinking lemma.
  - (d) Partitions of unity subordinate to any open cover.
  - (e) Compact spaces and $\mathbb R^n$ are paracompact.
- **12.6 [Extension: every metric space is paracompact (Stone)] ★★★** Use M. E. Rudin's proof, which needs a well-ordering of the cover. Flag the use of choice.
- **Exit.** State the Nagata–Smirnov and Smirnov metrization theorems (not proved; listed in Further reading). Explain why 12.2 suffices for manifolds.

#### Chapter 13. Locally compact Hausdorff spaces

- **13.1 [Core: local compactness] ★★** **[E7, part; E3 lemma]**
  - (a) In a Hausdorff space, local compactness is equivalent to a base of compact neighborhoods at every point.
  - (b) **Open and closed subsets of LCH spaces are LCH.**
  - (c) **Lemma:** if $K\subseteq U$ with $K$ compact and $U$ open, there is an open $V$ with compact closure and $K\subseteq V\subseteq\overline V\subseteq U$.
- **13.2 [Core: the one-point compactification] ★★** **[E7]**
  - (a) **The one-point compactification of an LCH space is compact Hausdorff.**
  - (b) It is unique.
  - (c) $\mathbb R^n\cup\{\infty\}\cong S^n$ by stereographic projection.
  - (d) $\mathbb N\cup\{\infty\}$.
  - (e) $\mathbb Q$ is not locally compact.
  - (f) Proper maps extend.
- **13.3 [Core: Urysohn's lemma, LCH form] ★★** **[E3]** If $K\subseteq U$ with $K$ compact and $U$ open, there is $f\in C_c(X)$ with $0\le f\le1$, $f=1$ on $K$, and $\operatorname{supp}f\subseteq U$ compact. Use 13.1(c) and either 11.4 applied to $\overline V$ or 13.2.
- **13.4 [Core: partitions of unity on a compact set] ★★** **[E5]** If $K\subseteq U_1\cup\dots\cup U_n$ with $K$ compact, there are $h_i\in C_c(X)$ with $0\le h_i\le1$, $\operatorname{supp}h_i\subseteq U_i$, and $\sum h_i=1$ on $K$ (Rudin, *Real and Complex Analysis*, 2.13, as a model).
- **13.5 [Core: exhaustion by compact sets] ★★** **[E8]**
  - (a) A σ-compact LCH space has compact sets $K_1\subseteq\operatorname{int}K_2\subseteq K_2\subseteq\cdots$ with union $X$, and every compact subset lies in some $K_n$ (*hemicompactness*).
  - (b) **The explicit construction for an open $\Omega\subseteq\mathbb R^d$:** $K_n=\{x\in\Omega:|x|\le n,\ \operatorname{dist}(x,\mathbb R^d\setminus\Omega)\ge1/n\}$, with the convention $\operatorname{dist}(x,\varnothing)=+\infty$ when $\Omega=\mathbb R^d$. **Prove that each $K_n$ is compact, $K_n\subseteq\operatorname{int}K_{n+1}$, $\bigcup_nK_n=\Omega$, and every compact subset of $\Omega$ lies in some $K_n$.** Analysis Book I (Problem 2.5) uses this form.
  - (c) **The same construction for an open $\Omega\subseteq\mathbb C$** (that is, $d=2$): $K_n=\{z\in\Omega:|z|\le n,\ \operatorname{dist}(z,\mathbb C\setminus\Omega)\ge1/n\}$. Analysis Book II uses this form.
  - Use a different letter from $n$ for the dimension, as here, so that the index $n$ of $K_n$ stays free.
- **13.6 [Core: the Baire category theorem for LCH spaces] ★★** The complete-metric version belongs to Analysis Book I: cross-reference it. Consequences: $\mathbb Q$ is not $G_\delta$ in $\mathbb R$, and a countable LCH space without isolated points does not exist.
- **Exit.** Contrast 13.3 with 11.4: why does the LCH form not need normality of $X$?

#### Chapter 14. Function spaces and Ascoli's theorem

**Definitions:** the topologies of pointwise convergence, compact convergence (for metric $Y$) and the compact-open topology on $C(X,Y)$; equicontinuity at a point.

- **14.1 [Core: compact-open equals compact convergence] ★★** **[E9, part]**
  - (a) For metric $Y$, the compact-open topology equals the topology of compact convergence (Munkres 46.8).
  - (b) Comparison with the pointwise and uniform topologies.
  - (c) Continuity of composition maps.
- **14.2 [Core: compact convergence is metrizable on hemicompact spaces] ★★** **[E9]** With the $K_n$ of 13.5, the metric $\rho(f,g)=\sum_n2^{-n}\min\bigl(1,\sup_{K_n}|f-g|\bigr)$ induces the topology of compact convergence on $C(\Omega,\mathbb C)$, which equals the compact-open topology. Also: a sequence converges iff it converges uniformly on compact sets.
- **14.3 [Core: evaluation and the exponential law] ★★★**
  - (a) For LCH $X$, evaluation $C(X,Z)\times X\to Z$ is continuous.
  - (b) Currying is a bijection $C(Y\times X,Z)\cong C(Y,C(X,Z))$, natural in $Y$ and $Z$.
  - (c) $q\times1_X$ is a quotient map when $q$ is one and $X$ is LCH (contrast 2.4(c)).
  - Re-proves CT 8.8(d).
- **14.4 [Core: two lemmas on equicontinuity] ★★** **[E10, part]** These are the reader's open exercises.
  - (a) **Lemma A:** the pointwise closure of an equicontinuous family is equicontinuous.
  - (b) **Lemma B:** on an equicontinuous family, the topologies of pointwise and compact convergence agree.
- **14.5 [Core: Ascoli's theorem, general form] ★★★** **[E10]** Munkres 47.1: let $(Y,d)$ be metric and give $C(X,Y)$ the topology of compact convergence. If $\mathcal F$ is equicontinuous and each $\{f(a):f\in\mathcal F\}$ has compact closure, then $\mathcal F$ lies in a compact subspace of $C(X,Y)$. The converse holds when $X$ is LCH.
  - (a) Take the closure in $Y^X$ and apply Tychonoff (9.3).
  - (b) Lemmas A and B.
  - (c) The converse.
  - (d) Locate exactly where the converse uses that $X$ is LCH.
- **14.6 [Two proofs: the metric Ascoli theorem recovered] ★★** For $C(K,Y)$ with $K$ compact metric: (a) the reader's diagonal proof (Analysis Book I keeps it); (b) as a corollary of 14.5 and 12.3; (c) compare the hypotheses used and where total boundedness hides.
- **Exit.** Which hypothesis of 14.5 fails for $\{\sin(nx)\}$ on $[0,\pi]$, and which for $\{x^n\}$ on $[0,1]$?

#### Chapter 15. The Stone–Čech compactification

- **15.1 [Core: compactifications] ★★**
  - (a) Definitions, and comparison of compactifications by maps under $X$.
  - (b) The one-point compactification is the smallest Hausdorff one.
  - (c) $[0,1]$ and $S^1$ as compactifications of $(0,1)$.
- **15.2 [Core: Stone–Čech for Tychonoff spaces] ★★★** **[E14]** For a Tychonoff space $X$:
  - (a) Existence, as the closure of the image in the cube (11.7(b)).
  - (b) The extension property for maps into compact Hausdorff spaces.
  - (c) Uniqueness up to a unique homeomorphism.
  - (d) $\beta$ is left adjoint to the inclusion of compact Hausdorff spaces into Tychonoff spaces.
- **15.3 [Two proofs: the Stone–Čech compactification of a discrete space] ★★** (a) Ultrafilters (9.6–9.9). (b) The cube (15.2). (c) Identify the two constructions by uniqueness; compare the concrete description of points with the generality.
- **15.4 [Core: $C(\beta X)$ and bounded functions] ★★** **[E14]**
  - (a) Restriction is a ring isomorphism $C(\beta X)\cong C_b(X)$.
  - (b) **$C(\beta\mathbb N)\cong\ell^\infty$ as rings** (compare 9.11).
  - (c) Banach limits as a preview for Analysis Book III; state only.
- **15.5 [Transfer: $\beta\mathbb N$ is large] ★★**
  - (a) $\beta\mathbb N\setminus\mathbb N\ne\varnothing$.
  - (b) No nontrivial sequence in $\mathbb N$ converges in $\beta\mathbb N$ (9.10).
  - (c) $\beta\mathbb N$ is not metrizable.
  - (d) $\beta\mathbb N$ is not sequentially compact.
  - (e) $\beta\mathbb R\ne$ any metrizable compactification.
- **Exit.** Compare 15.2 with CT 12.15 and CT 5.10. Which proof gives an adjoint for free?

#### Chapter 16. Uniform spaces

*(Optional but requested by the analysis series, [E15]; follows Bourbaki, Chapter II, and Kelley, Chapter 6.)*

- **16.1 [Core: entourages] ★★**
  - (a) Uniform structures; the induced topology.
  - (b) Uniformly continuous maps.
  - (c) Examples: metric uniformities and the additive uniformity of $\mathbb R$; uniformities from families of pseudometrics.
- **16.2 [Core: uniform continuity on compact sets] ★★** **[E15]**
  - (a) **Metric version first (the reader's doubled-radius proof, Munkres Exercise 27.2):** if $A$ is compact and $A\subseteq U$ is open, then some $\varepsilon$-neighborhood of $A$ lies in $U$.
  - (b) **The uniform version:** if $A$ is compact and $A\subseteq U$ open, there is an entourage $V$ with $V[A]\subseteq U$.
  - (c) Continuous maps from compact uniform spaces are uniformly continuous.
  - (d) A compact Hausdorff space carries exactly one uniformity compatible with its topology.
- **16.3 [Core: Cauchy filters and completeness] ★★**
  - (a) Cauchy filters in uniform spaces, extending 10.1–10.2.
  - (b) Compact implies complete; closed subspaces of complete spaces are complete.
  - (c) Completeness is not a topological property: compare $\mathbb R$ with $(0,1)$.
- **16.4 [Core: uniform convergence and uniform equicontinuity] ★★**
  - (a) The uniformity of uniform convergence on $Y^X$, which is complete if $Y$ is.
  - (b) Equicontinuous versus uniformly equicontinuous families; they coincide on compact $X$.
- **16.5 [Extension: completion] ★★★** (Challenge.)
  - (a) Minimal Cauchy filters.
  - (b) The completion and its universal property for uniformly continuous maps into complete Hausdorff uniform spaces.
  - (c) For metric spaces the construction agrees with the metric completion owned by Analysis Book I.
- **16.6 [Transfer: what the topology cannot see] ★★**
  - (a) Two uniformities on $\mathbb R$ with the same topology.
  - (b) Uniform continuity and Cauchy filters change between them.
- **Exit.** **Theorem (cited)** (Weil; Kelley, *General Topology*, Ch. 6): a topological space is uniformizable iff it is completely regular. Prove the easy direction: uniformizable implies completely regular, via pseudometrics.

## 6. Cited theorems (complete list; everything else is proved)

| Theorem | Used in | Reference |
|---|---|---|
| Zorn's lemma and the well-ordering theorem (as axioms) | Toolkit; flagged uses | any set theory text |
| Uniformizable $\Leftrightarrow$ completely regular (the hard direction) | Exit 16 | Kelley, *General Topology*, Ch. 6 |
| Nagata–Smirnov metrization (mentioned only, not used) | Exit 12 | Munkres, *Topology*, §40 |

Before publishing, check the section numbers in these references against the actual books and correct them if needed.

## 7. Mapping tables for the introduction

**Category theory book → this volume** (this volume re-proves each):

| CT v3 | Here |
|---|---|
| 4.2(a)–(d) (initial and final topologies) | 2.1, 2.3, 2.5 |
| 8.8(d) (compact-open topology, exponential law) | 14.3 |
| 12B prerequisite (Heine–Borel, tube lemma, Lebesgue numbers) | 3.5, 3.6 |
| 12E prerequisites (ultrafilter lemma, Tychonoff, Urysohn, cube embedding) | 8.3, 9.3, 11.4, 11.7 |
| 12.12, 12.15 (ultrafilters and compactness; Stone–Čech) | 8.5, 15.2–15.3 |

The algebraic topology of the category theory book (12B, 12F, 12H) maps to Volume II.

**Nets and Filters → this volume:** the numbering map in Part II.

## 8. Exports to the analysis series (provisional problem numbers)

Volume I owns exports **E1–E15** of `Topology-Book-Requirements-from-Analysis-Series-v1.md`. E16–E22 are owned by Volume II.

The numbers below are **provisional until each part is drafted and edited**. The part editor confirms them in the ledger. The final assembly agent publishes `Topology-I-Exports-v1.md` in the format of the requirements file, section 5: Export, Exact statement as proved, Problem number, Hypotheses actually used, Consumed by. After publication the numbers stay stable; any move needs a concordance.

| Export | Provisional location | Consumed by |
|---|---|---|
| E1 Normality (metric; compact Hausdorff) | 11.2(a), (b) | III.16; used by E2–E4 |
| E2 Urysohn's lemma | 11.4 | used by E3, E4 |
| E3 Urysohn, LCH form, with the $K\subseteq V\subseteq\overline V\subseteq U$ lemma | 13.1(c), 13.3 | I.5, III.16 |
| E4 Tietze, bounded and unbounded | 11.6 | I.2, I.5 |
| E5 Partitions of unity on compact sets, LCH | 13.4 | III.16 |
| E6 Urysohn metrization; compact Hausdorff metrizable iff second countable | 12.2, 12.3(a) | III.16 |
| E7 One-point compactification; open subsets of LCH spaces | 13.2(a), 13.1(b) | III.16 |
| E8 Exhaustion by compacts, explicit for open $\Omega\subseteq\mathbb R^d$ and for open $\Omega\subseteq\mathbb C$ | 13.5(b), (c) | I.2 (Problem 2.5), I.5, II.9 |
| E9 Compact convergence metrizable; equals compact-open | 14.1, 14.2 | II.9 |
| E10 General Ascoli (Munkres 47.1), with Lemmas A and B | 14.4, 14.5 | I.2, II.9 |
| E11 Tychonoff | 9.3 (9.1–9.4) | I.2, III.16 |
| E12 Initial topologies: universal property; nets and filters | 2.1, 6.7 | III.16 |
| E13 Polygonal path-connectedness; components in locally path-connected spaces | 3.3, 3.2(c) | II.7 |
| E14 Stone–Čech for Tychonoff spaces; $C(\beta\mathbb N)\cong\ell^\infty$ | 15.2, 15.4 | III.14 |
| E15 Uniform spaces (definitions, uniform continuity, uniform equicontinuity, Cauchy filters, completion, the entourage lemma) | 16.1–16.5 (lemma: 16.2) | optional |

Every export must be proved **exactly as stated in the requirements file, or stronger**. The bold statements in section 5 are the required wording.

**Analysis Book I imports only E3, E4, E8, E10 and E11.** It cites them as, for example, "Topology I, Problem 13.4 (E3)".

**The *Nets and Filters* numbering map is part of the exports table** (requested by the analysis agent, because Book I cites *Nets and Filters* 1.7 and 7.5, which become 4.7 and 10.5 here). Publication happens in two stages:
1. **Session I-3**, the editor of Parts I–II, publishes the first version of `Topology-I-Exports-v1.md`. It contains the complete old → new map for every *Nets and Filters* problem, from Part 0 to the Epilogue, with any deviation noted. It also contains E11–E13.
2. **Session I-10**, the editor of Part III, extends the same file with E1–E10, E14 and E15.

Both stages keep the map, and its numbers are stable once published.

## 9. Drafting procedure and standing instructions for every agent

**Pipeline.** Agents draft **one chapter per session, in order**; the exception is that Chapters 1–3 together, and Part II, are one session each.

1. Toolkit and Chapters 1–3.
2. Part II (Chapters 4–10).
3. Editor pass on Parts I–II.
4. Chapters 11, 12, 13, 14, 15 and 16, one session each.
5. Editor pass on Part III.
6. Solutions, in batches (section 10).
7. Errata pass on each part.
8. Final assembly: front and back matter, exports table, PDFs.

The exact prompt and attachment list for each session are in `Topology-Through-Problems-Agent-Prompts-v1.md`.

**The ledger.** `Topology-Through-Problems-I-Ledger-v1.md` is the shared memory between sessions. Every drafting, editing and errata agent reads it first. Before finishing, it returns an updated copy with:

- **Problem register:** every problem, prerequisite problem and exit, with its number, anchor, label, stars, a one-line statement, and whether it is drafted, edited or reviewed.
- **Definitions register:** each term and where it was first defined.
- **Notation register.**
- **Forward references:** each promise ("proved in 14.3") and whether it has been delivered.
- **Choice log.**
- **Exports:** each export with its confirmed problem number.
- **Changes to the outline:** every deviation from this file, with a one-line reason.
- **Open questions** for the author.

**Rules for chapter agents.**

1. Read this outline (your chapter's entry, sections 2–3, and this section), the style guide v3 (sections 3–6 and 10), the ledger, and the finished chapters your chapter depends on.
2. Draft the chapter in the house format. **Statements are guided proofs** (style guide §6): name the construction and the key step. Put a **Bridge** before each ★★★ Core problem and a **Worked example** where one helps. Use concrete test cases. Every Two proofs or Three proofs problem says what each proof used: choice, compactness, a metric, functoriality.
3. **Check the mathematics as you write.** For each problem, sketch a proof privately and make sure every guided step works and every hypothesis is needed or harmless. If the outline's statement is wrong or too weak, fix it and record the change in the ledger.
4. Define every term before use, or point to where it was defined. Do not silently redefine a term from an earlier chapter.
5. Insert problems where they belong and renumber within your chapter only. Never renumber another chapter.
6. **Do not write solutions.** Do produce a short *solutions-needed* list for your chapter, with anything a solutions agent should know (intended proof routes, traps).
7. Run the checks of style guide §10 on your chapter: anchors, links, consecutive numbering, stars, Theorem (cited) entries.
8. Return three files: `Topology-Through-Problems-I-ChNN-v1.md` (your chapter; `NN` two digits), the updated ledger, and `Topology-Through-Problems-I-ChNN-Notes-v1.md` (solutions-needed list, outline changes, open questions).

**Rules for editor agents (one per part).** Read the whole part and the ledger. Make voice, depth and star calibration uniform across the part. Remove duplicated material, and fill any definition gaps. Verify every cross-reference and forward promise, and confirm export numbers. Do **not** renumber unless something is genuinely out of place; if you must, write a concordance into the ledger. Return the merged part file `Topology-Through-Problems-I-PartN-v1.md`, the updated ledger, and an editor's report.

**Rules for errata agents.** Apply the errata found by the solutions agents to the part file, without renumbering. Return the corrected part, the updated ledger, and a list of the changes. For each change, say whether the solution was affected.

**Final assembly.**
- Write the front matter (section 4) and back matter, including the Pattern atlas, Notation index and Cited theorems.
- Concatenate the parts into `Topology-Through-Problems-I-v1.md`.
- Publish `Topology-I-Exports-v1.md`.
- Concatenate the solutions batches into `Topology-Through-Problems-I-Hints-and-Solutions-v1.md`.
- Build the book, workbook and solutions PDFs with the style guide pipeline, using `\doctitleshort{Topology Through Problems I}`.
- Run all checks and look at sample pages.

## 10. Solutions

Solutions are **not** written by drafting agents. Separate agents write them in batches of 2–3 chapters, in the format of the style guide §7. Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem.

A solutions agent that finds a false statement, a missing hypothesis or a guided step that does not work **does not paper over it**. It records an erratum: location, problem, proposed fix, and whether the fix changes the statement. These go into `Topology-Through-Problems-I-Errata-Batch-v1.md`.

For Chapters 4–10, the solutions agent **adapts the author's existing *Nets and Filters* companion**, renumbering it by the Part II map and adding entries where the house coverage rule requires them.

## 11. Decisions (settled with the author)

1. **Uniform spaces:** a full chapter (Chapter 16).
2. **Algebraic topology:** moved to Volume II, at the level of Hatcher Chapters 0–4 plus Bredon's homotopy theory and Steenrod squares. Applications sit next to the theory they use, as in Munkres, not as end-of-book capstones.
3. **The Three proofs label:** used throughout Part II; allowed elsewhere when a problem really does give traditional, net and filter proofs.
4. **The *Nets and Filters* companion:** the author has it, and it is adapted for Chapters 4–10.
5. **Standing preference (2026-12-08, applies to every session):** "I want a thorough, clear, precise book that highlights cross-connections. Do not cut material that illustrates an application of a concept, a different viewpoint, or a cross-connection." In practice: when removing duplication, keep the richer version and replace the other with a pointer; add cross-references and short connection remarks where they help the reader; never shorten a guided proof, example or remark merely for brevity.
6. **Decisions on the open questions for Parts I–II (2026-12-08; applied by session I-3D, details in the ledger, §§0, 12, 13):**
   1. 2.4(c): the Challenge proof that $q\times1_{\mathbb Q}$ is not a quotient map stays; no cited theorem.
   2. The empty set is connected (Munkres). The Chapter 3 Definitions say so explicitly and note where it matters: components and path components are nonempty, and $\pi_0(\varnothing)=\varnothing$.
   3. Defined terms are set in **bold** at the point of definition, throughout the book (the *Nets and Filters* style); italics are for emphasis.
   4. Exits keep both shapes: Part I's multi-part ★★ exits, and Part II's one-line exits after the *Nets and Filters* Checkpoints. Each Part II exit names at least one connection, back to Part I or forward to Part III, Volume II or the analysis series, in one line.
   5. The Core-labelled Part II problems 4.1, 5.1, 6.4, 6.5, 7.2 and 8.4 are added to their chapters' Core proof paths, with live links; they are not relabelled.
   6. Part II keeps its extra choice tags, the added lettered parts and the 10A heading.
   7. "Why nets and filters" becomes the Part II opening page, and every part gets a part heading. This is a layout change for final assembly (I-19).
   8. 6.7 is not on the short course's skip list (it is Core and export E12).
   9. 6.6 gains a final part (e) on the Hilbert cube (product convergence), the running example of section 4. "Clearly" stays in 10.7(b), as the original *Nets and Filters* question.
   10. 4.5 keeps the *Nets and Filters* wording, with a pointer to 3.7 for first countability.
7. **Decisions on the open questions of the errata pass on Parts I–II (2026-12-08; applied by the second author-decisions session, details in the ledger, §§0, 9, 12):**
   1. **Choice tags on assumed objects.** No further tags are added. The tag on 8.8's lead stays, because it tells the reader that only the existence of $\mathcal U$ uses choice and that 8.8(a)–(d) are choice-free given $\mathcal U$, which the proof ledger of 10.7 needs. Leads and statements that assume a given ultrafilter (8.7(b), the nonprincipal points of 9B, the Bridge before 8.6) stay untagged.
   2. **11.8(b) is a second proof** that finite CW complexes (and $\mathbb{RP}^n$) are Hausdorff, through normality, with a short comparison with the direct proof of 3.9(e) (section 5, 11.8(b)). The author: "Multiple expositions of the same thing is very instructive!"
   3. **5.5 is ★★**, not ★★★: (a) and (b) are immediate from 5.4, and (c) needs one idea. It stays an Extension problem and stays on the skip list and the short course's omission list.
