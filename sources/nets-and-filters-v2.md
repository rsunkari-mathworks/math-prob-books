---
title: 'Nets and Filters'
subtitle: 'A problem-driven workbook in general topology'
---

# Introduction

**What this book is about.** Sequences describe the topology of metric spaces completely, but they do not describe topology in general; Part 1 shows exactly where they fail. There are two standard repairs. *Nets* (Moore and Smith, 1922) keep the picture of a moving point and replace the positive integers by an arbitrary directed set. *Filters* (Cartan, 1937) forget the motion and keep only the record of which sets are eventually entered. The two languages prove the same theorems, and Problem 2.4 makes that statement precise.

The thesis of this book is that **nets are the more intuitive language, but filters are the more fundamental one.** You will prove this in five specific senses.

1. **Filters are intrinsic.** A filter on $X$ is a family of subsets of $X$; it needs no external index set. The filters on $X$ form a set, while the nets in $X$ do not (2.5).
2. **Filters are canonical.** Many different nets produce the same filter, and everything topology can detect about a net is already recorded in its filter (2.2–2.4, 3.1).
3. **Refinement is simpler than subnets.** The literature uses three different definitions of "subnet". All of them are governed by a single relation between filters: inclusion (4.3).
4. **Maximal objects exist directly.** Ultrafilters come straight from Zorn's lemma (5.3). The matching statement for nets, that every net has a universal subnet, is proved by passing through ultrafilters (5.6).
5. **Filters can be points, and can go where topology cannot.** Ultrafilters are the points of the compact space $\beta D$ (Part 6B). Filters are also the natural language of Cauchy completeness and of convergence notions that come from no topology at all (Part 7).

Nets remain valuable. They let you pick witness points, they match how analysts already think (unordered sums in 1.7, Riemann sums in 7.3), and some arguments are more transparent with them. The goal is fluency in both languages, together with a clear understanding of which one carries the structure.

**One theorem, three proofs.** You only appreciate a new method after seeing what it replaces. So many theorems in this book are proved up to three ways: **traditionally** (with open covers, bases and the finite intersection property), **with nets**, and **with filters**. After each set of proofs you are asked what each one needed: a choice of points, a subnet, Zorn's lemma, a product theorem, or nothing at all. Problem E.2 collects the answers into a single ledger.

| Theorem | Traditional | Nets | Filters |
|---|---|---|---|
| Maps into products and initial topologies | 0.1(c) | 3.7(d) | 3.7(b) |
| Continuous images of compact spaces | 0.2(c) | 4.7(b) | 4.7(a) |
| Closed subsets of compact spaces; compact subsets of Hausdorff spaces; closed maps | 0.2, 4.9 | 4.9 | 4.9 |
| Closed projections $X\times K\to X$ | 4.5(c) | 4.5(a) | 4.5(b) |
| $[0,1]$ and $[0,\omega_1]$ are compact | 4.10(a), 4.8(d) | 4.10(c) | 4.10(b), 4.8(e) |
| Tychonoff's theorem | 6.1, 6.2 | 6.4 | 6.3 |
| $\beta D$ is compact | 6.8 (via Tychonoff) | — | 6.7 |
| Uniqueness of continuous extensions | 6.9(c) | 6.9(e) | — |

**Roadmap.**

- **Part 0. Preliminaries.** Product topology, compactness basics, countability, Zorn's lemma, the first uncountable ordinal.
- **Part 1. Sequences miss points.** Nets detect closure and continuity; when sequences suffice; unordered sums.
- **Part 2. The information a net carries.** Tail filters; every filter is a tail filter.
- **Part 3. Topology in filter language.** Neighborhoods, continuity, limits from analysis, closure, separation, products, initial topologies.
- **Part 4. Clustering, subnets, and compactness.** Subnets are refinements; four faces of compactness; closed projections and their converse; classical compactness facts and the compactness of $[0,1]$, each proved three ways.
- **Part 5. Ultrafilters and universal nets.** The dichotomy, the ultrafilter lemma, universal subnets, ultralimits.
- **Part 6. Capstones.** Tychonoff's theorem four ways (tube lemma for finite products, Alexander's subbase lemma, ultrafilters, universal nets) and its converse to choice; the Stone–Čech compactification of a discrete space.
- **Part 7. Beyond topology.** Cauchy filters, Riemann sums, convergence spaces, and a convergence that no topology produces.
- **Epilogue.** The dictionary, a ledger comparing all the multiple proofs, and what each language is for.

**Prerequisites.** Real analysis ($\varepsilon$–$\delta$ limits, series) and metric spaces. From point-set topology: open sets, closure, continuity, the product topology, and compactness defined by open covers. Part 0 supplies the rest (ordinals, Zorn's lemma) as problems, and reviews the product and compactness facts we use. Problem 7.5 additionally uses Lebesgue measure on $[0,1]$.

**How to work.** Prove the numbered claims in order; a later problem may use earlier ones. Lettered parts (a), (b), … are steps to be done in order. Problems marked ★ are harder or less scaffolded. On a first pass you may skip ★ problems, **except 4.3 and 5.6, which carry the main argument of the book.** The companion has a hint for every problem, followed by terse solutions. Try each problem before reading its hint.

**Suggested routes.**

- *Full course (about one semester):* everything, with Part 0 assigned as review.
- *Short course (6–8 weeks):* Parts 1–6, omitting 1.7, 2.5, 3.7, 4.6, 4.8, 5.7–5.8, 6.2, 6.5, 6.8, 6.10–6.11. Keep at least one "three proofs" problem from each of Parts 4 and 6 (for example 4.5, 4.10, 6.1 and 6.3–6.4).
- *Self-study:* Part 0 as needed, then in order. After Problem 2.4, use filters as your default language and nets when indexing or selecting points helps.

**Conventions and notation.**

- A *neighborhood* of $x$ is any set containing an open set containing $x$. A map is *continuous* if inverse images of open sets are open. A space is *Hausdorff* if distinct points have disjoint open neighborhoods. Compact spaces need not be Hausdorff.
- $\overline A$ is the closure of $A$, $\mathcal P(X)$ is the set of all subsets of $X$, $\mathbf 1_F$ is the indicator function of $F$, and $\mathbb N=\{1,2,3,\dots\}$.
- **"Filter" always means proper filter** (defined in Part 2). A filter $\mathcal G$ *refines* (or is *finer than*) $\mathcal F$ if $\mathcal F\subseteq\mathcal G$; it is a *strict refinement* if $\mathcal F\subsetneq\mathcal G$.
- Subnets follow Kelley's convention, stated in Part 4.
- We work in ordinary set theory with the axiom of choice, but we flag where choice is used: 0.3, 0.4, 0.5, 1.5, 4.7(b), 5.3, 6.2, 6.3, 7.2.

**The dictionary.** As you work, fill in the middle column, "Filter language", with the filter-side meaning of each net notion. The right-hand column tells you which problem settles each row, and each checkpoint tells you which rows you can now fill in. The completed table is at the end of the companion.

| Net language | Filter language (fill in) | Settled in |
|---|---|---|
| the net $(x_d)_{d\in D}$ | | 2.1 |
| eventually in $B$ | | 2.1 |
| two nets that "do the same thing" | | 2.4 |
| converges to $p$ | | 3.1 |
| the image net $(f(x_d))$ | | 3.2 |
| frequently in $B$ | | 4.1 |
| cluster point | | 4.1 |
| subnet | | 4.3 |
| universal net | | 5.2 |
| every net has a universal subnet | | 5.6 |
| Cauchy net | | 7.1 |

# 0. Preliminaries

*Question.* Which set-theoretic and topological tools will we need, and where exactly does choice enter?

**Set-theoretic tools.** A *partial order* is a reflexive, transitive, antisymmetric relation. A *chain* is a totally ordered subset. **Zorn's lemma** says that if a nonempty partially ordered set has an upper bound for every chain, it has a maximal element. A *well-order* is a total order in which every nonempty subset has a least element. The **well-ordering theorem** says every set admits a well-order. Both are equivalent to the axiom of choice; we assume them.

### Problem 0.1. The product topology

Let $X=\prod_{i\in I}X_i$ with projections $\pi_i$. The product topology is the coarsest one in which every *cylinder* $\pi_i^{-1}(U)$, with $U$ open in $X_i$, is open.

(a) Show that the finite intersections of cylinders form a basis: they are the sets $\prod_i U_i$ with each $U_i$ open and $U_i=X_i$ for all but finitely many $i$.

(b) Show that each $\pi_i$ is continuous.

(c) Show that $g:Z\to X$ is continuous exactly when every $\pi_i\circ g$ is continuous.

### Problem 0.2. Compactness basics

(a) A closed subset of a compact space is compact.

(b) A compact subset of a Hausdorff space is closed.

(c) A continuous image of a compact space is compact.

(d) Let $K$ be compact Hausdorff, $V\subseteq K$ open and $y\in V$. Show that there is an open $O$ with $y\in O\subseteq\overline O\subseteq V$.

### Problem 0.3. Countable unions

Prove that a countable union of countable sets is countable. Identify the choices you make.

### Problem 0.4. A first use of Zorn's lemma

Prove that every vector space has a basis. Check the chain condition carefully, including the empty chain.

### Problem 0.5. The first uncountable ordinal

(a) In a well-ordered set, show that every element other than a greatest one has an immediate successor, and that there is no infinite strictly decreasing sequence.

(b) Let $W$ be an uncountable well-ordered set (one exists by the well-ordering theorem). Construct an uncountable well-ordered set $\Omega$ in which every proper initial segment $\{x\in\Omega:x<w\}$ is countable.

(c) Show that $\Omega$ has no greatest element, and that every countable subset of $\Omega$ has a strict upper bound in $\Omega$ and a supremum in $\Omega$.

We write $[0,\omega_1)$ for $\Omega$, with least element $0$, and $[0,\omega_1]=[0,\omega_1)\cup\{\omega_1\}$, where $\omega_1$ is a new greatest element.

### Problem 0.6. Order topologies

Let $L$ be a totally ordered set with least element $0$. Write $(a,\to)=\{x:x>a\}$ and use the usual interval notation.

(a) Show that $L$ together with all sets $[0,b)$, $(a,b)$ and $(a,\to)$ is a basis for a topology, the *order topology*, and that it is Hausdorff.

(b) Now let $L$ be well-ordered. Show that $\{0\}$ and every $(a,c]$ with $a<c$ are open. Show also that for $c>0$ the sets $(a,c]$ with $a<c$ form a neighborhood base at $c$.

**Checkpoint.** The tools are in place. Note that $[0,\omega_1)$ is "long" in a precise sense: no countable subset reaches its end. This is the feature that sequences cannot see.

# 1. Sequences miss points

*Question.* Can we approach a point by meeting any finite collection of requirements, even if no sequence can do it?

**Definitions.** A *preorder* is a reflexive, transitive relation. A nonempty preordered set $(D,\le)$ is **directed** if any two indices have a common upper bound. A **net** in $X$ is a function $D\to X$, written $(x_d)_{d\in D}$. It is **eventually in** $B$ if some $d_0$ satisfies $x_d\in B$ for every $d\ge d_0$. It **converges** to $p$ if it is eventually in every neighborhood of $p$. A sequence is a net indexed by $\mathbb N$ in its usual order.

**Example.** Order the finite subsets of a set $I$ by inclusion. The union of two finite sets is a common upper bound. This lets a net treat each finite collection of coordinates as a separate requirement.

### Problem 1.1. Where sequences fail

Give $\{0,1\}$ the discrete topology, let $I$ be uncountable, and give $X=\{0,1\}^I$ the product topology. The **support** of $x\in X$ is $\{i:x_i=1\}$. Let $A$ consist of the points of finite support.

(a) Show that the all-ones point $\mathbf 1$ is in $\overline A$.

(b) Show that $\mathbf 1$ is not the limit of any sequence from $A$.

(c) Show that the net $x_F=\mathbf 1_F$, indexed by the finite $F\subseteq I$, converges to $\mathbf 1$.

### Problem 1.2. Nets detect closure

Prove that $p\in\overline A$ exactly when some net in $A$ converges to $p$. For the construction, use the pairs $(U,a)$ with $U$ an open neighborhood of $p$ and $a\in A\cap U$, preordered so that smaller neighborhoods come later. Why use all such pairs rather than choosing one point for each neighborhood?

### Problem 1.3. Nets detect continuity

Prove that $f:X\to Y$ is continuous exactly when, for every $p$, it takes every net converging to $p$ to a net converging to $f(p)$.

### Problem 1.4. A sequence test gives the wrong answer

In the space of 1.1, let $S$ consist of the points of at most countable support.

(a) Show that whenever a sequence from $S$ converges, its limit lies in $S$, but that $S$ is not closed.

(b) Call $U$ **sequentially open** if every sequence converging (in the original topology) to a point of $U$ is eventually in $U$. Prove that the sequentially open sets form a topology, and that $X\setminus S$ is open in it.

(c) Show that the original topology and the sequentially open topology are **different topologies with exactly the same convergent sequences and limits**.

### Problem 1.5. Where sequences suffice

Say $p$ has a *countable neighborhood base* if there are neighborhoods $V_1,V_2,\dots$ of $p$ such that every neighborhood of $p$ contains some $V_n$. Call $f$ *continuous at $p$* if $f^{-1}(W)$ is a neighborhood of $p$ for every neighborhood $W$ of $f(p)$.

(a) Show that a countable neighborhood base can be taken to be decreasing.

(b) If $p$ has a countable neighborhood base, show that $p\in\overline A$ exactly when some sequence in $A$ converges to $p$.

(c) Under the same hypothesis, show that $f$ is continuous at $p$ exactly when $f(x_n)\to f(p)$ for every sequence $x_n\to p$.

(d) Show that every point of a metric space has a countable neighborhood base.

(e) Deduce from 1.1 that the point $\mathbf 1\in\{0,1\}^I$ has no countable neighborhood base when $I$ is uncountable.

### Problem 1.6. A point at the end of a long line

Give $[0,\omega_1]$ its order topology (0.5, 0.6).

(a) Show that $\omega_1\in\overline{[0,\omega_1)}$.

(b) Show that no sequence in $[0,\omega_1)$ converges to $\omega_1$. Deduce that $\omega_1$ has no countable neighborhood base.

(c) Show that the net $(\alpha)_{\alpha\in[0,\omega_1)}$, indexed by $[0,\omega_1)$ itself, converges to $\omega_1$.

### Problem 1.7. Nets in analysis: unordered sums

For a family $(a_i)_{i\in I}$ of real numbers, form the net of finite partial sums $s_F=\sum_{i\in F}a_i$, indexed by finite $F\subseteq I$ under inclusion. The family is **summable** with sum $s$ if this net converges to $s$.

(a) If all $a_i\ge0$, show that the family is summable exactly when $\sup_F s_F<\infty$, and that the sum is then this supremum.

(b) If the family is summable, show that for each $\varepsilon>0$ only finitely many $|a_i|\ge\varepsilon$. Deduce that only countably many $a_i$ are nonzero.

(c) ★ Show that a real family is summable exactly when $(|a_i|)$ is summable.

(d) Show that $\big((-1)^n/n\big)_{n\in\mathbb N}$ is not summable, although the series $\sum(-1)^n/n$ converges.

(e) If $(a_n)_{n\in\mathbb N}$ is summable with sum $s$, show directly that the ordinary series converges to $s$. (In Part 4 language: the sequence of partial sums is a subnet of the net.)

**Checkpoint.** Nets detect every closure point and every continuous map; sequences do so exactly where neighborhood bases are countable. Unordered sums show that nets indexed by finite sets already occur in analysis. Next, isolate the part of a net that the proofs above actually used.

# 2. The information a net carries

*Question.* Two nets can look different and still "do the same thing". What exactly is the thing they do?

**Definitions.** A **filter** on $X$ is a family $\mathcal F$ of subsets of $X$ that contains $X$, does not contain $\varnothing$, is upward closed (if $B\in\mathcal F$ and $B\subseteq C\subseteq X$ then $C\in\mathcal F$), and is closed under finite intersections. (Elsewhere these are called *proper* filters; note that there are no filters on the empty set.) A **filter base** is a nonempty family of nonempty subsets in which any two members contain a third member in their intersection. The **tail** of a net at $d$ is the set $T_d=\{x_e:e\ge d\}$. The **tail filter** of a net consists of the subsets it is eventually in.

**Examples.** For nonempty $B\subseteq X$, the supersets of $B$ form a filter, the *principal filter* of $B$. On an infinite set, the subsets with finite complement form the **cofinite filter**; on $\mathbb N$ it is also called the *Fréchet filter*.

### Problem 2.1. Bases and tails

(a) Prove that the supersets of the members of a filter base form a filter, the smallest one containing the base. We say the base *generates* it.

(b) Show that the tails of a net form a filter base that generates its tail filter.

### Problem 2.2. Same filter, different nets

Compare the sequence $1,1/2,1/3,\ldots$ with the sequence that repeats every term twice.

(a) Show that they have identical tail filters.

(b) For the first sequence, viewed in $\mathbb R$, decide whether each of the following belongs to the tail filter: $(0,1)$; the set $E$ of even-indexed values; and $\mathbb R\setminus E$.

### Problem 2.3. Same limits, different filters

The constant zero sequence and $x_n=1/n$ both converge to $0$ in $\mathbb R$ and have no other limits. Show that their tail filters differ. Explain why "same eventual membership" is a stronger equivalence than "same limits in a fixed topology".

### Problem 2.4. Every filter is exactly a tail filter

For a filter $\mathcal F$, use the pairs $(B,b)$ with $B\in\mathcal F$ and $b\in B$. Preorder them by $(B,b)\le(C,c)$ when $C\subseteq B$, and put $x_{(B,b)}=b$.

(a) Prove that this preorder is directed. Is it a partial order?

(b) Compute the tail at $(B,b)$ **as a set**.

(c) Prove that the tail filter of this net is $\mathcal F$.

(d) Conclude that the filters on $X$ are precisely the tail filters of nets in $X$. Do not claim that the representing net is unique.

### Problem 2.5. ★ A set's worth of nets

(a) Show that every filter on $X$ is the tail filter of a net whose index set is a subset of $\mathcal P(X)\times X$.

(b) Deduce that the classes of nets with equal tail filters correspond bijectively to the filters on $X$, which form a subset of $\mathcal P(\mathcal P(X))$.

(c) Let $X\ne\varnothing$. For an arbitrary nonempty set $S$, preorder $S$ by declaring $s\le t$ for all $s,t$. Use constant nets indexed this way to show that there is no set containing all nets in $X$.

**Checkpoint.** Filters record exactly the eventual-membership behavior of nets, and no more. Fill in the dictionary rows settled by 2.1 and 2.4. Refining this information means adding sets to a filter. How could the topology itself be encoded this way?

# 3. Topology in filter language

**Definitions.** The **neighborhood filter** $\mathcal N(p)$ is the family of all neighborhoods of $p$. A filter $\mathcal F$ **converges** to $p$, written $\mathcal F\to p$, if $\mathcal N(p)\subseteq\mathcal F$. For $f:X\to Y$, the **pushforward** of a filter $\mathcal F$ on $X$ is

$$f_*\mathcal F=\{B\subseteq Y:f^{-1}(B)\in\mathcal F\}.$$

### Problem 3.1. Recover the topology

(a) Verify that $\mathcal N(p)$ is a filter and that it is the smallest filter converging to $p$.

(b) Show that a net converges to $p$ exactly when its tail filter does.

(c) Prove that $U$ is open exactly when $U\in\mathcal N(p)$ for every $p\in U$.

(d) Deduce that the filter convergence relation determines the topology, and that so does the net convergence relation. Contrast this with 1.4(c).

### Problem 3.2. Pushforward and continuity

(a) Show that $f_*\mathcal F$ is a filter, that $(g\circ f)_*=g_*\circ f_*$, and that pushing forward the tail filter of $(x_d)$ gives the tail filter of $(f(x_d))$.

(b) Prove that $f$ is continuous exactly when $\mathcal F\to p$ implies $f_*\mathcal F\to f(p)$. For the reverse implication, use only the filters $\mathcal N(p)$.

### Problem 3.3. Limits in analysis are filter limits

Let $E\subseteq X$ and $a\in\overline{E\setminus\{a\}}$. The **punctured neighborhood filter** of $a$ in $E$ is

$$\mathcal N^*_E(a)=\{B\subseteq E:\ B\supseteq (U\cap E)\setminus\{a\}\text{ for some }U\in\mathcal N(a)\}.$$

For $f:E\to Y$, we read "$\lim_{x\to a}f(x)=L$" as $f_*\mathcal N^*_E(a)\to L$.

(a) Show that $\mathcal N^*_E(a)$ is a filter on $E$, and explain why the hypothesis on $a$ is needed.

(b) For $E\subseteq\mathbb R$ and $Y=\mathbb R$, show that this agrees with the $\varepsilon$–$\delta$ definition. Show that one-sided limits, limits as $x\to+\infty$ (take $X=[-\infty,+\infty]$), and limits of sequences (take $E=\mathbb N$, $a=+\infty$) are all special cases. Which filter on $\mathbb N$ appears in the last case?

(c) Let $f,g:\mathbb R\to\mathbb R$ with $\lim_{x\to a}g(x)=b$ and $\lim_{y\to b}f(y)=L$. Show that $\lim_{x\to a}f(g(x))=L$ when $g_*\mathcal N^*_{\mathbb R}(a)\supseteq\mathcal N^*_{\mathbb R}(b)$, and say what this condition means concretely. Give an example where the conclusion fails without it.

(d) Let $\mathcal F$ be a filter with a countable base, and let $g:X\to Y$. Show that $g_*\mathcal F\to L$ exactly when $g(x_n)\to L$ for every sequence $(x_n)$ whose tail filter refines $\mathcal F$.

(e) Deduce Heine's criterion: if $a$ has a countable neighborhood base, then $\lim_{x\to a}f(x)=L$ exactly when $f(x_n)\to L$ for every sequence in $E\setminus\{a\}$ converging to $a$.

### Problem 3.4. Closure

For $p\in X$ and $A\subseteq X$, prove that the following are equivalent: (i) $p\in\overline A$; (ii) some filter on $X$ contains $A$ and converges to $p$. Construct a base for (ii) from $A$ and the neighborhoods of $p$.

### Problem 3.5. Uniqueness and separation

(a) Prove that $X$ is Hausdorff exactly when no filter converges to two different points. For the reverse direction, if distinct $p,q$ cannot be separated, combine their neighborhood filters into a single filter. Translate the result into a statement about nets.

(b) In the indiscrete topology (only $\varnothing$ and $X$ open), find all limits of all filters.

(c) Give an infinite set the cofinite topology (the open sets are $\varnothing$ and the sets with finite complement). Show that it is T1 (points are closed), and that any sequence of distinct points converges to every point.

### Problem 3.6. Product convergence

For $X=\prod_{i\in I}X_i$, prove that $\mathcal F\to p$ exactly when $(\pi_i)_*\mathcal F\to p_i$ for all $i$. Translate this into a statement about nets. Identify where it matters that basic neighborhoods restrict only *finitely many* coordinates. Then give an example showing that the statement fails for the *box topology* on $\{0,1\}^{\mathbb N}$, whose basic opens are all products $\prod U_i$ of open sets.

### Problem 3.7. Initial topologies

Let $X$ be a set with maps $f_i:X\to Y_i$ into spaces. The **initial topology** is generated by the sets $f_i^{-1}(V)$ with $V$ open: it is the coarsest topology making every $f_i$ continuous.

(a) Prove that $\mathcal F\to p$ in the initial topology exactly when $(f_i)_*\mathcal F\to f_i(p)$ for every $i$.

(b) Use (a) and 3.2 to prove that $g:Z\to X$ is continuous exactly when every $f_i\circ g$ is.

(c) Identify subspaces and products as special cases.

(d) Prove (b) a third time with nets, using 1.3. Compare all three proofs: 0.1(c) (preimages of a subbasis), (b) (filters), and (d) (nets). Which one says most directly *why* the theorem is true?

**Checkpoint.** Neighborhoods, continuity, limits from analysis, closure, separation, products and initial topologies can all be read from filters. Fill in the rows for convergence and image nets. Compactness adds a new relation: *clustering*, which is weaker than convergence.

# 4. Clustering, subnets, and compactness

**Definitions.** A net is **frequently in** $B$ if every tail meets $B$; equivalently, it is not eventually in $X\setminus B$. A **cluster point** of a net is a point whose every neighborhood the net is frequently in. A **cluster point** of a filter $\mathcal F$ is a point whose every neighborhood meets every member of $\mathcal F$.

**Subnets.** We use **Kelley's convention**: $(x_{\phi(e)})_{e\in E}$ is a **subnet** of $(x_d)_{d\in D}$ if $E$ is directed, $\phi:E\to D$, and for each $d\in D$ eventually $\phi(e)\ge d$. We do not require $\phi$ to preserve order. Two other conventions are common. *Willard* requires $\phi$ to be order-preserving with cofinal image. *Aarnes and Andenæs* call a net a subnet when its tail filter refines the original tail filter. Problem 4.3 shows how these compare.

**Example.** In the discrete two-point space, the sequence $0,1,0,1,\ldots$ is frequently in both singletons but eventually in neither.

### Problem 4.1. Clustering is possible refinement

(a) Show that $p$ is a cluster point of a net exactly when it is a cluster point of the net's tail filter.

(b) Prove that $p$ is a cluster point of $\mathcal F$ exactly when $p\in\bigcap_{B\in\mathcal F}\overline B$.

(c) Prove that $p$ is a cluster point of $\mathcal F$ exactly when some filter refining $\mathcal F$ converges to $p$. Build that refinement from the intersections $B\cap U$.

### Problem 4.2. From frequent visits to a convergent subnet

(a) Show that the tail filter of a subnet refines the tail filter of the original net, and that a limit of a subnet is a cluster point of the original net.

(b) Conversely, let $p$ be a cluster point of $(x_d)$. Index a subnet by the triples $(d,U,e)$ with $U$ a neighborhood of $p$, $e\ge d$ and $x_e\in U$. Preorder them by increasing $d$ and shrinking $U$, ignoring $e$, and put $\phi(d,U,e)=e$. Show that this gives a subnet converging to $p$. Does $\phi$ have to preserve order?

### Problem 4.3. ★ Subnets are refinements

Let $(x_d)_{d\in D}$ have tail filter $\mathcal T$, and let $\mathcal G$ be any filter refining $\mathcal T$.

(a) Show that if $B\in\mathcal G$ and $d\in D$, some $e\ge d$ has $x_e\in B$.

(b) Index by the triples $(B,d,e)$ with $B\in\mathcal G$, $e\ge d$ and $x_e\in B$. Preorder them by shrinking $B$ and increasing $d$, and put $\phi(B,d,e)=e$. Show that this defines a subnet and that its tail at $(B,d,e)$ is exactly $B\cap T_d$.

(c) Conclude that **the tail filters of the subnets of a net are exactly the filters refining its tail filter.**

(d) Recover 4.2(b) as a corollary of (c) and 4.1.

(e) Show that every Willard subnet is a Kelley subnet, and every Kelley subnet is an Aarnes–Andenæs subnet. Explain why, up to tail filters, all three conventions produce the same subnets.

(f) A subnet of a sequence need not be a subsequence. Give an example in which $E=\mathbb N$.

### Problem 4.4. Four faces of compactness

A family of subsets has the **finite intersection property** (FIP) if every finite subfamily has nonempty intersection; the intersection of the empty subfamily is $X$. Prove that the following are equivalent for a space $X$:

(i) $X$ is compact;

(ii) every family of closed sets with FIP has nonempty total intersection;

(iii) every filter on $X$ has a cluster point;

(iv) every net in $X$ has a convergent subnet.

Along the way, show that the finite intersections of a family with FIP form a filter base.

### Problem 4.5. Closed projections, three ways

A **closed map** takes closed sets to closed sets. Let $K$ be compact, $C\subseteq X\times K$ closed, and $p\in\overline{\pi_X(C)}$. We want to show $p\in\pi_X(C)$, so that $\pi_X:X\times K\to X$ is closed.

(a) *Net proof.* Index a net of points of $C$ by the pairs $(U,c)$ with $U$ an open neighborhood of $p$ and $c\in C\cap(U\times K)$. Pass to a convergent subnet in the second coordinate, keeping the *same* indices in the first coordinate, and finish.

(b) *Filter proof.* Show that the sets $C\cap(U\times K)$, for $U\in\mathcal N(p)$, form a filter base. Push the resulting filter forward to $K$, take a cluster point $k$, and show directly that $(p,k)\in\overline C=C$.

(c) *Traditional proof.* Prove the **tube lemma**: if $K$ is compact, $x\in X$, and $W\subseteq X\times K$ is open with $\{x\}\times K\subseteq W$, then some open $U\ni x$ has $U\times K\subseteq W$. Use it to show that $X\setminus\pi_X(C)$ is open.

(d) Compare the three proofs. Which one needed a subnet? Which needed product convergence (3.6)? Where does each one use compactness of $K$: through a finite subcover, a convergent subnet, or a cluster point? Which proof is shortest?

### Problem 4.6. ★ The converse: closed projections force compactness

(Kuratowski–Mrówka.) Suppose that $\pi_X:X\times K\to X$ is closed for **every** space $X$. Prove that $K$ is compact. Given a filter $\mathcal F$ on $K$, let $X=K\cup\{\infty\}$ for a new point $\infty$, and declare open every subset of $K$ and every set $B\cup\{\infty\}$ with $B\in\mathcal F$.

(a) Check that this is a topology and that $\infty\in\overline K$.

(b) Let $\Delta=\{(k,k):k\in K\}\subseteq X\times K$. Show that $\infty\in\pi_X(\overline\Delta)$, and deduce that $\mathcal F$ has a cluster point.

(c) Explain why it is natural to phrase this proof with a filter rather than with a net.

### Problem 4.7. Continuous images, three ways

Let $f:X\to Y$ be a continuous surjection with $X$ compact. You proved in 0.2(c) that $Y$ is compact using covers.

(a) *Filter proof.* Prove it with 4.4(iii): for a filter $\mathcal G$ on $Y$, show that the sets $f^{-1}(B)$ with $B\in\mathcal G$ form a filter base on $X$, and push a cluster point forward.

(b) *Net proof.* Prove it with 4.4(iv): lift a net in $Y$ to a net in $X$, take a convergent subnet, and push it forward.

(c) The net proof had to choose a preimage of each term. Where did the filter proof avoid this, and why could it?

### Problem 4.8. Sequentially compact but not compact

A space is *sequentially compact* if every sequence has a convergent subsequence. Use the order topologies from 0.6.

(a) Show that every sequence in $[0,\omega_1)$ has a nondecreasing subsequence.

(b) Show that a nondecreasing sequence in $[0,\omega_1)$ converges to its supremum. Deduce that $[0,\omega_1)$ is sequentially compact.

(c) Show that $[0,\omega_1)$ is not compact.

(d) *Traditional proof.* Show that $[0,\omega_1]$ is compact, using open covers.

(e) *Filter proof.* Prove (d) again with 4.4(iii). For a filter $\mathcal F$ on $[0,\omega_1]$, let $c$ be the least $\alpha$ such that $[0,\alpha]$ meets every member of $\mathcal F$, and show that $c$ is a cluster point. Compare with (d).

(f) In filter language: show that the tails $[\alpha,\omega_1)$ generate a filter on $[0,\omega_1)$ with no cluster point. Show that no sequence has a tail filter refining it. Explain why sequences cannot detect this failure of compactness.

### Problem 4.9. Classical compactness facts, three ways

Problem 0.2 gave traditional proofs of (a) and (b) below. For each of (a), (b) and (c), give a **net proof** using 4.4(iv) and a **filter proof** using 4.4(iii).

(a) A closed subset of a compact space is compact.

(b) A compact subset of a Hausdorff space is closed.

(c) A continuous map from a compact space to a Hausdorff space is closed. Give a traditional proof as well, by combining parts of 0.2.

(d) Deduce that a continuous bijection from a compact space onto a Hausdorff space is a homeomorphism.

(e) The traditional proofs use the Hausdorff property through *disjoint neighborhoods*; the net and filter proofs use it through *unique limits* (3.5). In (c), the net proof needs a net in $C$ whose image tends to a given point. Can you build one without choosing preimages? (Compare 1.2.)

### Problem 4.10. The unit interval, three ways

Each proof below uses the completeness of $\mathbb R$ through one supremum or infimum.

(a) *Traditional proof.* For an open cover of $[0,1]$, let $s$ be the supremum of the $x\in[0,1]$ such that $[0,x]$ is covered by finitely many members. Show that $s=1$ and that $[0,1]$ itself is finitely covered.

(b) *Filter proof.* For a filter $\mathcal F$ on $[0,1]$, let $c$ be the infimum of the $x$ such that $[0,x]$ meets every member of $\mathcal F$. Show that $c$ is a cluster point of $\mathcal F$.

(c) *Net proof.* For a net $(x_d)$ in $[0,1]$, let $c=\inf_d\sup T_d$, the **lim sup** of the net. Show that $c$ is a cluster point of the net.

(d) Compare these three proofs with each other, and with 4.8(d)–(e). Why does the Bolzano–Weierstrass theorem (every sequence in $[0,1]$ has a convergent subsequence) not give compactness directly, without a further metric argument?

**Checkpoint.** Compactness means that every filter has a cluster point, and a refinement can turn a cluster point into a limit. Fill in the rows for "frequently in", "cluster point" and "subnet". What happens to a filter that admits no strict refinement?

# 5. Ultrafilters and universal nets

**Definitions.** An **ultrafilter** is a filter with no strict refinement. A net is an **ultranet** (or **universal net**) if for every $B\subseteq X$ it is eventually in $B$ or eventually in $X\setminus B$. The **principal ultrafilter at** $x$ consists of all subsets containing $x$.

### Problem 5.1. The dichotomy

(a) Prove that a filter $\mathcal U$ is an ultrafilter exactly when, for every $B\subseteq X$, it contains exactly one of $B$ and $X\setminus B$. When a set $B$ is missing from a filter, determine when adding it generates a refinement.

(b) Prove that principal ultrafilters are ultrafilters, and that an ultrafilter containing a finite set is principal.

### Problem 5.2. Pushforwards, ultranets, and limits

(a) Prove that the pushforward of an ultrafilter is an ultrafilter.

(b) Show that a net is an ultranet exactly when its tail filter is an ultrafilter.

(c) Show that every cluster point of an ultrafilter is a limit, in two ways: by refinement (4.1), and by the dichotomy. Translate this into a statement about ultranets.

### Problem 5.3. The ultrafilter lemma

(a) Apply Zorn's lemma to the filters refining a given filter $\mathcal F$, and conclude that $\mathcal F$ is contained in an ultrafilter. Verify the chain condition, including for the empty chain.

(b) Deduce that every infinite set carries an ultrafilter containing its cofinite filter, and that no such ultrafilter is principal.

### Problem 5.4. Ultrafilters see everything

Let $\mathcal F$ be a filter on $X$.

(a) If $B\notin\mathcal F$, show that $\mathcal F\cup\{X\setminus B\}$ is contained in a filter.

(b) Show that $\mathcal F$ is the intersection of all ultrafilters containing it.

(c) Show that $\mathcal F\to p$ exactly when every ultrafilter containing $\mathcal F$ converges to $p$.

(d) Show that $p$ is a cluster point of $\mathcal F$ exactly when some ultrafilter containing $\mathcal F$ converges to $p$.

(e) Deduce that knowing which *ultrafilters* converge to which points determines the topology.

### Problem 5.5. Compactness via ultrafilters

Show that $X$ is compact exactly when every ultrafilter on $X$ converges. Use 4.4 and 5.2 in one direction. For the other, extend an arbitrary filter to an ultrafilter and check that its limit is a cluster point of the original filter.

### Problem 5.6. ★ Every net has a universal subnet

(a) Using 5.3, 4.3 and 5.2, prove that every net has a universal subnet.

(b) Deduce that $X$ is compact exactly when every universal net in $X$ converges.

(c) Try to prove (a) using nets alone, without mentioning filters. Where does the attempt stall? What does this tell you about the relationship between the two languages?

### Problem 5.7. Ultrafilters as two-valued measures

Call $\mu:\mathcal P(X)\to\{0,1\}$ a *two-valued measure* if $\mu(X)=1$ and $\mu(A\cup B)=\mu(A)+\mu(B)$ whenever $A\cap B=\varnothing$.

(a) Show that $\mathcal U\mapsto\mu_{\mathcal U}$, with $\mu_{\mathcal U}(A)=1$ exactly when $A\in\mathcal U$, is a bijection from ultrafilters on $X$ to two-valued measures on $X$.

(b) Which measures correspond to principal ultrafilters? Show that a nonprincipal ultrafilter on $\mathbb N$ gives a measure that is not countably additive.

### Problem 5.8. Ultralimits

Let $\mathcal U$ be a nonprincipal ultrafilter on $\mathbb N$, and let $x=(x_n)$ be a real sequence. Say that $L$ is the **$\mathcal U$-limit** of $x$, written $\lim_{\mathcal U}x_n=L$, if $\{n:|x_n-L|<\varepsilon\}\in\mathcal U$ for every $\varepsilon>0$; equivalently, $x_*\mathcal U\to L$.

(a) Show that every bounded sequence has exactly one $\mathcal U$-limit.

(b) Show that if $x_n\to L$ in the usual sense, then $\lim_{\mathcal U}x_n=L$.

(c) Show that $\lim_{\mathcal U}$ is linear, multiplicative and order-preserving on bounded sequences.

(d) Compute $\lim_{\mathcal U}(-1)^n$ in terms of $\mathcal U$. Is $\lim_{\mathcal U}$ invariant under the shift $x_n\mapsto x_{n+1}$?

(e) ★ For a bounded sequence $x$, show that $c$ is the limit of some subsequence of $x$ exactly when $c=\lim_{\mathcal U}x_n$ for some nonprincipal ultrafilter $\mathcal U$.

**Checkpoint.** Ultrafilters turn compactness from a statement about the *existence* of cluster points into a statement about *limits*. Fill in the rows for universal nets. Note how 5.6 had to borrow from filters. The two capstones use ultrafilters in two different ways.

# 6. Two capstones

## 6A. Products of compact spaces

Tychonoff's theorem is the clearest test of the thesis, so we prove it four ways: two traditional proofs (6.1 for finite products and 6.2 in general), then one with filters (6.3) and one with nets (6.4). Do them in order, so that you meet the hard way first.

### Problem 6.1. Traditional proof I: the tube lemma

(a) Using the tube lemma (4.5(c)), prove that $X\times K$ is compact when $X$ and $K$ are compact.

(b) Deduce by induction that every finite product of compact spaces is compact.

(c) Explain why this argument cannot be extended to infinite products, even countable ones. What is missing?

### Problem 6.2. ★ Traditional proof II: Alexander's subbase lemma

A **subbase** for a topology is a family of open sets whose finite intersections form a basis.

(a) Prove **Alexander's subbase lemma**: if $\mathcal S$ is a subbase and every cover of $X$ by members of $\mathcal S$ has a finite subcover, then $X$ is compact. If $X$ is not compact, use Zorn's lemma to find a maximal open cover with no finite subcover, and show that its members from $\mathcal S$ already cover $X$.

(b) Deduce Tychonoff's theorem by taking the cylinders $\pi_i^{-1}(U)$ as the subbase.

(c) Locate every use of choice in (a) and (b).

### Problem 6.3. Tychonoff's theorem by ultrafilters

Let $(X_i)_{i\in I}$ be any family of compact spaces. Show that $\prod_iX_i$ is compact by starting with **one** ultrafilter on the product. Push it to each coordinate, choose a limit in each factor, and apply 3.6 and 5.5. Deal with empty products and with products that are empty spaces. In what sense does the Hausdorff case remove the need to choose coordinate limits once the ultrafilter is given?

### Problem 6.4. Tychonoff's theorem by universal nets

(a) Prove the theorem again using 5.6 and 4.4(iv): show that every net in the product has a convergent subnet. Where did ultrafilters enter this proof?

(b) Compare all four proofs (6.1–6.4). For each one, say where the maximality principle (Zorn's lemma or the ultrafilter lemma) is used, where coordinates are chosen, and where the finiteness of basic neighborhoods (3.6) or of subbasic intersections is used. In what sense is 6.3 "Alexander's lemma with the Zorn step moved into 5.3"?

### Problem 6.5. ★ Tychonoff's theorem implies the axiom of choice

(Kelley, 1950.) Assume Tychonoff's theorem, but do not use the axiom of choice anywhere else. Let $(X_i)_{i\in I}$ be nonempty sets. Let $Y_i=X_i\cup\{\star_i\}$ for a point $\star_i\notin X_i$ (for instance $\star_i=X_i$ itself), with open sets $\varnothing$, $\{\star_i\}$ and $Y_i$.

(a) Show that each $Y_i$ is compact, that $X_i$ is closed in $Y_i$, and that $\prod_iY_i$ is nonempty without using choice.

(b) Show that the closed sets $\pi_i^{-1}(X_i)$ have FIP, and deduce that $\prod_iX_i\neq\varnothing$.

## 6B. Ultrafilters as points

**Definitions.** A **basis** for a topology is a family of open sets such that every open set is a union of members. A family covering the space, in which the intersection of any two members is a union of members, is a basis for the topology of all such unions. A set is **clopen** if it is both open and closed, and **dense** if its closure is the whole space. An **embedding** is a continuous injection that is a homeomorphism onto its image with the subspace topology.

For a set $D$ with the discrete topology, let $\beta D$ be the set of all ultrafilters on $D$ and put

$$\widehat A=\{\mathcal U\in\beta D:A\in\mathcal U\}\qquad(A\subseteq D).$$

A **Stone–Čech compactification** of a space $X$ is a compact Hausdorff space $\beta X$ with a continuous map $\iota:X\to\beta X$ such that every continuous $f:X\to K$ into a compact Hausdorff space factors as $f=\bar f\circ\iota$ for exactly one continuous $\bar f:\beta X\to K$.

### Problem 6.6. Topology and the original points

(a) Prove that $\widehat A\cap\widehat B=\widehat{A\cap B}$, $\beta D\setminus\widehat A=\widehat{D\setminus A}$, $\widehat D=\beta D$ and $\widehat\varnothing=\varnothing$.

(b) Deduce that the hats form a basis of clopen sets for a topology on $\beta D$, and that $\beta D$ is Hausdorff.

(c) Show that $\iota:D\to\beta D$, sending $d$ to the principal ultrafilter at $d$, is a dense embedding.

### Problem 6.7. An ultrafilter of ultrafilters

Given an ultrafilter $\mathcal W$ on $\beta D$, let $\mathcal U=\{A\subseteq D:\widehat A\in\mathcal W\}$. Show that $\mathcal U$ is an ultrafilter on $D$ and that $\mathcal W\to\mathcal U$ in $\beta D$. Deduce that $\beta D$ is compact. Did you use Tychonoff's theorem?

### Problem 6.8. ★ $\beta D$ inside a cube

Send each $\mathcal U\in\beta D$ to its indicator $\chi_{\mathcal U}\in\{0,1\}^{\mathcal P(D)}$, where $\chi_{\mathcal U}(A)=1$ exactly when $A\in\mathcal U$.

(a) Show that this map is an embedding.

(b) Show that its image consists of the $\chi$ satisfying $\chi(D)=1$, $\chi(A\cap B)=\chi(A)\chi(B)$ and $\chi(D\setminus A)=1-\chi(A)$ for all $A,B$. Deduce that the image is closed.

(c) Deduce the compactness of $\beta D$ from Tychonoff's theorem, and compare with 6.7. Note that the cube is the space of Problem 1.1 with $I=\mathcal P(D)$.

### Problem 6.9. The extension property

Let $f:D\to K$ be any map into a compact Hausdorff space; it is automatically continuous. Define $\bar f(\mathcal U)$ to be the limit of $f_*\mathcal U$.

(a) Explain why this limit exists and is unique.

(b) Using 0.2(d) and the hats $\widehat{f^{-1}(O)}$, show that $\bar f$ is continuous.

(c) Show that $\bar f\circ\iota=f$, and that $\bar f$ is the only continuous map with this property.

(d) Conclude that $(\beta D,\iota)$ is a Stone–Čech compactification of $D$.

(e) Reprove the uniqueness in (c) with nets: show that every point of $\beta D$ is the limit of a net of principal ultrafilters, and use 1.3 and 3.5. Compare this with the traditional density argument in (c).

### Problem 6.10. Compact but not sequentially compact

Write $e_n$ for the principal ultrafilter at $n\in\mathbb N$.

(a) Show that the sequence $(e_n)$ in $\beta\mathbb N$ has no convergent subsequence.

(b) Explain why $(e_n)$ nevertheless has a convergent subnet, and why its limit cannot be any $e_m$. Compare with 4.8: sequential compactness and compactness are independent of each other.

### Problem 6.11. Ultralimits as extensions

(a) For a bounded sequence $x:\mathbb N\to[-M,M]$ and $\mathcal U\in\beta\mathbb N$, show that $\bar x(\mathcal U)=\lim_{\mathcal U}x_n$ when $\mathcal U$ is nonprincipal, in the notation of 5.8 and 6.9.

(b) ★ Show that $x\mapsto\bar x$ is a bijection from bounded real sequences to continuous real functions on $\beta\mathbb N$ that preserves sums and products.

**Checkpoint.** You have used filters in three distinct roles: to encode what nets eventually do, to characterize compactness, and to construct the points of a compact space. The last part shows that filters also reach beyond topology.

# 7. Beyond topology

**Definitions.** In a metric space $(X,\rho)$, the *diameter* of a nonempty set $B$ is $\sup\{\rho(x,y):x,y\in B\}$. A filter is **Cauchy** if it contains sets of arbitrarily small diameter. A net is **Cauchy** if for each $\varepsilon>0$ there is a $d_0$ with $\rho(x_d,x_e)<\varepsilon$ for all $d,e\ge d_0$.

### Problem 7.1. Cauchy filters

(a) Show that a net is Cauchy exactly when its tail filter is.

(b) Show that every convergent filter is Cauchy.

(c) Show that a Cauchy filter with a cluster point $p$ converges to $p$.

### Problem 7.2. Completeness

Prove that the following are equivalent for a metric space: every Cauchy sequence converges; every Cauchy filter converges; every Cauchy net converges. Where do you use choice?

### Problem 7.3. Riemann sums as a net

Let $f:[a,b]\to\mathbb R$ be continuous. A *tagged partition* $P$ consists of points $a=t_0<t_1<\dots<t_n=b$ and tags $s_k\in[t_{k-1},t_k]$, with *Riemann sum* $S(P)=\sum_kf(s_k)(t_k-t_{k-1})$ and *mesh* $\max_k(t_k-t_{k-1})$.

(a) Preorder tagged partitions by $P\le Q$ when every point of $P$ is a point of $Q$, ignoring tags. Show that this preorder is directed but not a partial order.

(b) Show that the net $(S(P))$ is Cauchy, and deduce from 7.2 that it converges. This limit is the Riemann integral.

(c) Preorder tagged partitions instead by $P\le' Q$ when $\operatorname{mesh}(Q)\le\operatorname{mesh}(P)$. Show that this is also directed, and that the resulting net of Riemann sums converges to the same limit.

**Convergence spaces.** A **convergence** on a set $X$ is a relation $\mathcal F\to p$ between filters on $X$ and points of $X$ such that (i) the principal ultrafilter at $p$ converges to $p$, and (ii) if $\mathcal F\to p$ and $\mathcal G$ refines $\mathcal F$, then $\mathcal G\to p$. A convergence is **topological** if it is the filter convergence of some topology.

### Problem 7.4. From convergence to topology

Given a convergence, call $U\subseteq X$ *open* if $U\in\mathcal F$ whenever $\mathcal F\to p$ for some $p\in U$.

(a) Show that the convergence of a topology satisfies (i) and (ii), and also (iii): if $\mathcal F\to p$ and $\mathcal G\to p$, then $\mathcal F\cap\mathcal G\to p$.

(b) Show that the open sets of a convergence form a topology $\tau$, and that $\mathcal F\to p$ implies $\mathcal F\to p$ in $\tau$.

(c) Show that a convergence is topological exactly when it coincides with the convergence of $\tau$, and that $\tau$ is then the only topology producing it. Compare with 1.4 and 3.1.

### Problem 7.5. ★ Almost-everywhere convergence is not topological

This problem uses Lebesgue measure on $[0,1]$.

(a) In any topological space, show that if every subsequence of $(x_n)$ has a further subsequence converging to $x$, then $x_n\to x$.

(b) List the intervals $[k2^{-m},(k+1)2^{-m}]$, for $m\ge0$ and $0\le k<2^m$, in order of $m$ and then $k$, and let $f_n$ be the indicator of the $n$th interval (the "typewriter" sequence). Show that $(f_n(t))$ converges for no $t\in[0,1]$, but that every subsequence of $(f_n)$ has a further subsequence converging to $0$ almost everywhere.

(c) Conclude that there is no topology on the set of measurable functions $[0,1]\to\mathbb R$ whose convergent sequences are exactly the almost-everywhere convergent ones.

**Checkpoint.** Cauchy filters replace Cauchy sequences, Riemann integrals are net limits, and filter convergence makes sense even when no topology produces it. Fill in the last dictionary row.

# Epilogue: what each language is for

### Problem E.1. The dictionary

Complete the dictionary from the introduction. For each row, cite the problem that settles it. Which rows are not just translations? (Look at subnets and universal nets.)

### Problem E.2. The proof ledger

For each theorem in the "three proofs" table of the introduction, and for each proof you gave of it, record which of the following it needed:

1. a choice of points (a choice function, or picking preimages or witnesses);
2. Zorn's lemma or the ultrafilter lemma;
3. a subnet;
4. product convergence (3.6), or a product theorem;
5. the Hausdorff property, and in which form: disjoint neighborhoods or unique limits.

In each row, which proof was shortest? Is there a row where the traditional proof is clearly the best? Is there a row where the net proof is clearly the best?

### Problem E.3. Nets are not redundant

Revisit 2.4. The net constructed there is canonical but unnatural: it is just the filter again, wearing indices. Using examples from this book and your ledger from E.2, write a paragraph on when nets are the better working tool, when the traditional open-cover proof is best, and why filters are nevertheless the underlying structure. Consider at least 1.2, 1.7, 2.5, 4.3, 4.5, 4.6, 4.10, 5.6, 6.2, 6.7 and 7.4.

## References

- Pete L. Clark, [*Convergence*](https://www.mimuw.edu.pl/~mis/AF2/convergence.pdf), especially §§3–6. This workbook uses Clark as a mathematical reference, not as its order of presentation: it moves the net–filter correspondence forward and develops compactness primarily in filter language.
- J. L. Kelley, *General Topology* (1955), Chapter 2, for nets, subnets and universal nets; and "The Tychonoff product theorem implies the axiom of choice", *Fund. Math.* 37 (1950).
- S. Willard, *General Topology* (1970), §§11–12, for the order-preserving subnet convention and filters.
- J. F. Aarnes and P. R. Andenæs, "On nets and filters", *Math. Scand.* 31 (1972), for subnets defined by tail filters.
- J. R. Munkres, *Topology* (2nd ed., 2000), §26 and §37, for the tube lemma and a traditional proof of Tychonoff's theorem; J. W. Alexander, "Ordered sets, complexes and the problem of compactification", *Proc. Nat. Acad. Sci.* 25 (1939), for the subbase lemma.
- N. Bourbaki, *General Topology*, Chapter I, for the filter-first development, and Chapter II for uniform spaces, where Cauchy filters live in general.
